# MLC-AUDIT-001 — Handoff

## Mission
Audit court des machines ML disponibles sur le réseau Onyx (lecture seule).

## Livrables
- `docs/missions/MLC-AUDIT-001/TECHNICAL_REPORT.md` — Rapport technique complet avec tableaux récapitulatifs

## Résumé
4 machines auditées, toutes accessibles :
- **OnyxTensor** (10.0.0.73) : 4 GPU (22 Go VRAM), 16 Go RAM, Ray worker Docker
- **OnyxSynapse** (10.0.0.59) : pas de GPU, 62 Go RAM, 13 skills bone-* + CVAT/Nuclio/SAM
- **OnyxDendrite** (10.0.0.13) : pas de GPU, 62 Go RAM, Forge + dev
- **OnyxCortex** (10.0.0.26) : 1 GPU (12 Go VRAM), 16 Go RAM, Ray worker primary + Ollama

## Points d'attention
1. MedSAM2 sur Tensor ET SAM/MedSAM sur Synapse (Nuclio) — doublon à clarifier
2. Driver CUDA divergent entre Cortex (580.173) et Tensor (580.196)
3. ml-store non monté sur Dendrite

## Machines non auditées (hors scope)
OnyxSynth (.78), OnyxSoma (.44), OnyxPoint (.86) — non demandées dans la mission.
