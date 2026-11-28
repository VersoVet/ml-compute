"""OnyxSynth slot monitor — enriched view of llama.cpp slots.

Fetches raw /slots from OnyxSynth, computes progress metrics,
reads Redis for caller identity and speed history.
"""

import asyncio
import json
import logging
import time
from typing import Any

import httpx
import redis.asyncio as aioredis

from src.config import CONFIG

logger = logging.getLogger(__name__)

SYNTH_URL = CONFIG.get("synth", {}).get("url", "http://10.0.0.78:8080")
REDIS_URL = CONFIG.get("synth", {}).get("redis_url", "redis://10.0.0.44:6379")
SNAPSHOT_INTERVAL = 30
SPEED_HISTORY_TTL = 300

_redis: aioredis.Redis | None = None
_snapshot_task: asyncio.Task[None] | None = None
_stop_event: asyncio.Event | None = None


async def _get_redis() -> aioredis.Redis:
    """Get or create Redis connection."""
    global _redis  # noqa: PLW0603
    if _redis is None:
        _redis = aioredis.from_url(REDIS_URL, decode_responses=True)
    return _redis


async def fetch_raw_slots() -> list[dict[str, Any]]:
    """Fetch raw /slots from OnyxSynth llama.cpp.

    Returns:
        List of raw slot dicts from llama.cpp.
    """
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{SYNTH_URL}/slots", timeout=5.0)
        r.raise_for_status()
        return r.json()


def _enrich_slot(raw: dict[str, Any]) -> dict[str, Any]:
    """Compute progress metrics from a raw llama.cpp slot.

    Args:
        raw: Raw slot dict from /slots endpoint.

    Returns:
        Enriched slot dict with progress metrics.
    """
    active = raw.get("is_processing", False)
    slot_id = raw.get("id", 0)
    params = raw.get("params", {})
    nt = raw.get("next_token", [{}])
    tok = nt[0] if isinstance(nt, list) and nt else nt if isinstance(nt, dict) else {}

    prompt_tokens = raw.get("n_prompt_tokens", 0)
    prompt_processed = raw.get("n_prompt_tokens_processed", 0)
    prompt_cached = raw.get("n_prompt_tokens_cache", 0)
    generated = tok.get("n_decoded", 0)
    remaining = tok.get("n_remain", 0)
    if remaining < 0:
        remaining = 0

    total = generated + remaining
    progress_pct = round(generated / total * 100, 1) if total > 0 else 0.0

    if not active:
        phase = "idle"
    elif prompt_processed < prompt_tokens and generated == 0:
        phase = "prompt_eval"
    else:
        phase = "generating"

    return {
        "id": slot_id,
        "active": active,
        "phase": phase,
        "id_task": raw.get("id_task"),
        "prompt_tokens": prompt_tokens,
        "prompt_processed": prompt_processed,
        "prompt_cached": prompt_cached,
        "generated": generated,
        "remaining": remaining,
        "progress_pct": progress_pct,
        "temperature": round(params.get("temperature", 0.0), 2),
        "max_tokens": params.get("max_tokens", 0),
        "speed_tok_s": None,
        "eta_seconds": None,
        "eta_human": None,
        "caller": None,
    }


async def _read_speed(slot_id: int) -> float | None:
    """Compute speed from stored snapshots.

    Args:
        slot_id: Slot index.

    Returns:
        Tokens per second or None.
    """
    try:
        r = await _get_redis()
        raw = await r.lrange(f"synth:slot:{slot_id}:history", 0, 1)
        if len(raw) < 2:
            return None
        newest = json.loads(raw[0])
        older = json.loads(raw[1])
        dt = newest["ts"] - older["ts"]
        dtok = newest["generated"] - older["generated"]
        if dt > 0 and dtok > 0:
            return round(dtok / dt, 2)
    except Exception as e:
        logger.debug("Redis speed read failed: %s", e)
    return None


def _format_eta(seconds: float | None) -> str | None:
    """Format ETA as human-readable string."""
    if seconds is None or seconds <= 0:
        return None
    if seconds < 60:
        return f"~{int(seconds)}s"
    if seconds < 3600:
        return f"~{int(seconds / 60)}min"
    h = int(seconds / 3600)
    m = int((seconds % 3600) / 60)
    return f"~{h}h{m:02d}"


async def _read_all_pending_callers() -> list[dict[str, Any]]:
    """Read all pending caller keys from Redis.

    Returns:
        List of caller dicts sorted by started_at descending.
    """
    callers: list[dict[str, Any]] = []
    try:
        r = await _get_redis()
        cursor = "0"
        while True:
            cursor, keys = await r.scan(cursor=cursor, match="synth:caller:pending:*", count=50)
            for key in keys:
                raw = await r.get(key)
                if raw:
                    try:
                        callers.append(json.loads(raw))
                    except (json.JSONDecodeError, TypeError):
                        pass
            if cursor == "0" or cursor == 0:
                break
        callers.sort(key=lambda c: c.get("started_at", ""), reverse=True)
    except Exception as e:
        logger.debug("Redis pending callers read failed: %s", e)
    return callers


async def get_slots_status() -> dict[str, Any]:
    """Get enriched status of all OnyxSynth slots.

    Returns:
        Dict with synth_url, total_slots, active_slots, and enriched slot list.
    """
    raw_slots = await fetch_raw_slots()
    enriched = []
    pending_callers = await _read_all_pending_callers()
    assigned_callers: set[int] = set()

    for raw in raw_slots:
        slot = _enrich_slot(raw)

        # Speed from snapshots
        if slot["active"]:
            speed = await _read_speed(slot["id"])
            slot["speed_tok_s"] = speed
            if speed and speed > 0 and slot["remaining"] > 0:
                eta = slot["remaining"] / speed
                slot["eta_seconds"] = round(eta)
                slot["eta_human"] = _format_eta(eta)

        # Caller: try exact task_id match first, then assign from pending pool
        caller = None
        if slot["active"] and slot["id_task"] is not None:
            try:
                r = await _get_redis()
                data = await r.get(f"synth:caller:{slot['id_task']}")
                if data:
                    caller = json.loads(data)
            except Exception:
                pass
        if caller is None and slot["active"] and pending_callers:
            for idx, pc in enumerate(pending_callers):
                if idx not in assigned_callers:
                    caller = pc
                    assigned_callers.add(idx)
                    break
        slot["caller"] = caller

        enriched.append(slot)

    active = sum(1 for s in enriched if s["active"])
    return {
        "synth_url": SYNTH_URL,
        "total_slots": len(enriched),
        "active_slots": active,
        "slots": enriched,
    }


async def _snapshot_loop(stop: asyncio.Event) -> None:
    """Background loop storing slot snapshots for speed calculation."""
    logger.info("Synth snapshot loop started (every %ds)", SNAPSHOT_INTERVAL)
    while not stop.is_set():
        try:
            raw_slots = await fetch_raw_slots()
            r = await _get_redis()
            for raw in raw_slots:
                slot = _enrich_slot(raw)
                if not slot["active"]:
                    continue
                entry = json.dumps(
                    {
                        "ts": time.time(),
                        "generated": slot["generated"],
                        "prompt_processed": slot["prompt_processed"],
                    }
                )
                key = f"synth:slot:{slot['id']}:history"
                await r.lpush(key, entry)
                await r.ltrim(key, 0, 9)
                await r.expire(key, SPEED_HISTORY_TTL)
        except Exception as e:
            logger.debug("Snapshot error: %s", e)

        try:
            await asyncio.wait_for(stop.wait(), timeout=SNAPSHOT_INTERVAL)
            break
        except TimeoutError:
            pass
    logger.info("Synth snapshot loop stopped")


async def start_monitor() -> None:
    """Start the background snapshot loop."""
    global _snapshot_task, _stop_event  # noqa: PLW0603
    _stop_event = asyncio.Event()
    _snapshot_task = asyncio.create_task(_snapshot_loop(_stop_event))


async def stop_monitor() -> None:
    """Stop the background snapshot loop and close Redis."""
    global _snapshot_task, _stop_event, _redis  # noqa: PLW0603
    if _stop_event:
        _stop_event.set()
    if _snapshot_task:
        try:
            await asyncio.wait_for(_snapshot_task, timeout=10.0)
        except TimeoutError:
            _snapshot_task.cancel()
        _snapshot_task = None
    _stop_event = None
    if _redis:
        await _redis.aclose()
        _redis = None
