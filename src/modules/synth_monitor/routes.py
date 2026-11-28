"""Routes for OnyxSynth slot monitoring."""

from typing import Any

from fastapi import APIRouter, HTTPException

from src.modules.synth_monitor import service

router = APIRouter()


@router.get("/slots", tags=["synth"])
async def get_synth_slots() -> dict[str, Any]:
    """Get enriched status of all OnyxSynth LLM slots.

    Returns progress metrics, speed estimation, ETA, and caller identity
    for each llama.cpp slot.

    Returns:
        Dict with synth_url, total_slots, active_slots, and enriched slot list.
    """
    try:
        return await service.get_slots_status()
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"OnyxSynth unreachable: {e}")
