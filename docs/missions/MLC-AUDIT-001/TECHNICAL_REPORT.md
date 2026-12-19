# MLC-AUDIT-001 — Audit des machines ML du réseau Onyx

**Date** : 2026-12-19  
**Statut** : Lecture seule — aucune modification effectuée

---

## Tableau récapitulatif

| Machine | IP | CPU | Cœurs | RAM | GPU | VRAM | Driver CUDA | Stockage ML | Services ML actifs |
|---------|-----|-----|-------|-----|-----|------|-------------|-------------|-------------------|
| **OnyxTensor** | 10.0.0.73 | Celeron G5905 3.50GHz | 2 (2T) | 16 Go | RTX 3080 + GT 1030 + RTX 4060 + GTX 1050 | 22 Go | 580.196.07 | `/mnt/ml-store` (3.9T, 7%) + `/mnt/bonestore` (914G, 71%) | Ray worker (Docker), MedSAM2 |
| **OnyxSynapse** | 10.0.0.59 | Xeon E5-2640 v2 2.00GHz | 32 (16C/32T) | 62 Go | Aucun | — | — | `/mnt/ml-store` (3.9T, 7%) | 13 skills bone-*, CVAT, Nuclio, SAM, Label Studio |
| **OnyxDendrite** | 10.0.0.13 | Xeon E5-2640 v2 2.00GHz | 32 (16C/32T) | 62 Go | Aucun | — | — | Non monté | Forge, Intent Engine, VectorDB, PyPI |
| **OnyxCortex** | 10.0.0.26 | i7-10700KF 3.80GHz | 16 (8C/16T) | 16 Go | RTX 4070 Super | 12 Go | 580.173.02 | `/mnt/ml-store` (3.9T, 7%) + `/mnt/bonestore` (914G, 71%) + `/data` (1.8T, 42%) | Ray worker, Ollama, bone-3d |

---

## Détail par machine

### OnyxTensor (10.0.0.73) — Rig training overflow

| Composant | Détail |
|-----------|--------|
| **CPU** | Intel Celeron G5905 @ 3.50GHz, 2 cœurs, 1 thread/cœur |
| **RAM** | 16 Go (13 Go disponibles) |
| **GPU 0** | NVIDIA GeForce RTX 3080 — 10 240 MiB VRAM |
| **GPU 1** | NVIDIA GeForce GT 1030 — 2 048 MiB VRAM |
| **GPU 2** | NVIDIA GeForce RTX 4060 — 8 188 MiB VRAM |
| **GPU 3** | NVIDIA GeForce GTX 1050 — 2 048 MiB VRAM |
| **Driver** | 580.196.07 |
| **Stockage** | NFS ml-store 3.9 To (7%), NFS bonestore 914 Go (71%) |
| **Services** | Docker (ray-worker container), MedSAM2 (systemd) |

### OnyxSynapse (10.0.0.59) — Hub skills bone

| Composant | Détail |
|-----------|--------|
| **CPU** | Intel Xeon E5-2640 v2 @ 2.00GHz, 16 cœurs, 2 threads/cœur (32 threads) |
| **RAM** | 62 Go (57 Go disponibles) |
| **GPU** | Aucun |
| **Driver** | N/A |
| **Stockage** | NFS ml-store 3.9 To (7%) |
| **Services Onyx** | bone-annotator, bone-co-learning, bone-metrics, bone-ml, bone-morphometry, bone-pipeline, bone-recognition, bone-rotation, bone-train, bone-training-hub, bone-view, label-generator, report-annotation, visionxr |
| **Docker** | CVAT (ui + server + redis + opa), Nuclio (SAM ViT-H + MedSAM), Label Studio |

### OnyxDendrite (10.0.0.13) — Serveur de développement Forge

| Composant | Détail |
|-----------|--------|
| **CPU** | Intel Xeon E5-2640 v2 @ 2.00GHz, 16 cœurs, 2 threads/cœur (32 threads) |
| **RAM** | 62 Go (40 Go disponibles) |
| **GPU** | Aucun |
| **Driver** | N/A |
| **Stockage ML** | `/mnt/ml-store` non monté |
| **Services** | OnyxForge, Forge Mission Dispatcher, Intent Engine, VectorDB, OnyxPyPI, hello-cloud |

### OnyxCortex (10.0.0.26) — Worker training primary

| Composant | Détail |
|-----------|--------|
| **CPU** | Intel Core i7-10700KF @ 3.80GHz, 8 cœurs, 2 threads/cœur (16 threads) |
| **RAM** | 16 Go (12 Go disponibles) |
| **GPU 0** | NVIDIA GeForce RTX 4070 SUPER — 12 282 MiB VRAM |
| **Driver** | 580.173.02 |
| **Stockage** | NFS ml-store 3.9 To (7%), NFS bonestore 914 Go (71%), local `/data` 1.8 To (42%) |
| **Services** | Docker (ray-worker), Ollama, Ray worker (systemd), bone-3d |

---

## Machines hors scope (non auditées)

| Machine | IP | Rôle | Raison |
|---------|-----|------|--------|
| **OnyxSynth** | 10.0.0.78 | LLM dédié (7× 2060S, Qwen2.5-72B) | Non demandé dans la mission |
| **OnyxSoma** | 10.0.0.44 | Serveur principal (Core, Ray Head) | Non demandé dans la mission |
| **OnyxPoint** | 10.0.0.86 | GROBID dédié (T1000 8 Go) | Non demandé dans la mission |

---

## Notes

1. **OnyxSynapse** n'a pas de GPU — les skills bone-* s'appuient sur les workers Ray (Cortex/Tensor) pour le training GPU via ml-compute.
2. **OnyxDendrite** n'a pas `/mnt/ml-store` monté — c'est le serveur de développement, pas un worker ML.
3. **OnyxCortex** a un driver CUDA légèrement plus ancien (580.173.02 vs 580.196.07 sur Tensor) — les packages NVIDIA sont verrouillés (`apt-mark hold`) pour éviter les mises à jour automatiques qui causaient des instabilités.
4. **MedSAM2** tourne sur Tensor (service systemd) alors que SAM/MedSAM sont aussi présents sur Synapse via Docker/Nuclio — configuration héritée à consolider.
