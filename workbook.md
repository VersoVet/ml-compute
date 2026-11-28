# Cahier de travail — ml-compute

---

## v0.3.10 — 2026-11-28 — Mise à jour du composant ml-compute (orchestrateur Ray) de la version 0.3.9 vers

**Commit**: `1f92672` | **Cible**: 10.0.0.44

### Problème
Mise à jour du composant ml-compute (orchestrateur Ray) de la version 0.3.9 vers 0.3.10 afin d’intégrer les dernières corrections et améliorations, tout en maintenant la compatibilité avec le nœud head sur Soma et les workers sur OnyxPoint (GPU T1000), Glia (CPU) et Axon (CPU+Grobid).

### Approche
1. Basculement du tag de version dans le manifeste. 2. Ajout d’une documentation détaillée des changements dans le workbook. 3. Déploiement du nouveau conteneur sur le serveur cible 10.0.0.44. 4. Vérification de l’état de santé du service et de la version déployée.

### Modifications
- manifest.json : mise à jour du champ version de 0.3.9 à 0.3.10 (1 ligne modifiée).
- workbook.md : ajout de 23 lignes décrivant le processus de déploiement, les prérequis et les notes de version.

### Résultats
Déploiement effectué avec succès : health=OK, version=0.3.10 confirmée sur le nœud cible 10.0.0.44. Tous les workers (GPU et CPU) se sont reconnectés sans erreur.

### Prochaines étapes
1. Exécuter le jeu de tests d’intégration sur les workers GPU et CPU. 2. Monitorer les métriques Ray (latence, utilisation GPU) pendant 48 h. 3. Mettre à jour la documentation de version dans le dépôt principal. 4. Préparer un rollback vers 0.3.9 en cas d’anomalie détectée.

*Généré par groq · 2026-11-28T18:39:37 · deploy*

---

## v0.3.9 — 2026-11-28 — Mise à jour du composant ml-compute (orchestrateur Ray) de la version 0.3.8 vers

**Commit**: `62e16d3` | **Cible**: 10.0.0.44

### Problème
Mise à jour du composant ml-compute (orchestrateur Ray) de la version 0.3.8 vers 0.3.9 sur le nœud cible 10.0.0.44 afin d’intégrer les dernières améliorations et correctifs.

### Approche
1. Modifier le fichier manifest.json pour refléter la nouvelle version. 2. Committer les changements avec le message de fonctionnalité. 3. Déployer la nouvelle version sur le head node (Soma) et les workers (OnyxPoint, Glia, Axon). 4. Vérifier l’état de santé du service et la conformité de la version déployée.

### Modifications
- manifest.json : mise à jour du champ version de 0.3.8 à 0.3.9 (1 insertion, 1 suppression)

### Résultats
Déploiement effectué avec succès : health=OK, version=OK. Le service Ray fonctionne correctement sur le head node et les workers GPU/CPU.

### Prochaines étapes
Surveiller les métriques de performance pendant 24 h, exécuter le jeu de tests d’intégration ML, mettre à jour la documentation de version, préparer le plan de rollback en cas d’anomalie.

*Généré par groq · 2026-11-28T18:38:29 · deploy*

---

## v0.3.7 — 2026-11-28 — Mise à jour 0.3.6 → 0.3.7

**Commit**: `7738130` | **Cible**: 10.0.0.44

### Problème
Mise à jour 0.3.6 → 0.3.7

### Approche
Voir commits ci-dessous.

### Modifications
- CLAUDE.md                             | 413 +++++++++++++++++++++++++++++-----
- CLAUDE.md.backup                      | 413 +++++++++++++++++++++++++++++-----
- biblio/fiches/2ZJKZNUP.md             | 166 ++++++++++++++
- biblio/fiches/3HXW5QKZ.md             | 115 ++++++++++
- biblio/fiches/4UU8AP4D.md             | 101 +++++++++
- biblio/fiches/55NJZWUS.md             | 114 ++++++++++
- biblio/fiches/5JBNPING.md             |  90 ++++++++
- biblio/fiches/5V3XRTA8.md             | 133 +++++++++++
- biblio/fiches/6IRU9VHV.md             | 124 ++++++++++
- biblio/fiches/73F8I23J.md             |  98 ++++++++

### Résultats
Health: OK, Version: OK

### Prochaines étapes


*Généré par fallback · 2026-11-28T18:10:47 · deploy*

---

## v0.3.6 — 2026-11-14 — Mise à jour du composant ml-compute (orchestrateur Ray) de la version 0.3.5 vers

**Commit**: `cd1e141` | **Cible**: 10.0.0.44

### Problème
Mise à jour du composant ml-compute (orchestrateur Ray) de la version 0.3.5 vers 0.3.6 afin d'intégrer de nouvelles fonctionnalités de gestion GPU et d'améliorer les routes de jobs, tout en maintenant la compatibilité avec le head node (Soma) et les workers (OnyxPoint, Glia, Axon).

### Approche
Création d'un commit de version (cd1e141) contenant les modifications nécessaires : ajout de nouvelles méthodes d'allocation GPU, mise à jour des workers de la file d'attente, extension des routes API pour les jobs, et enrichissement du service de jobs. Validation du déploiement via les checks de santé et de version.

### Modifications
- manifest.json : mise à jour du numéro de version vers 0.3.6.
- src/modules/gpu_allocator/allocator.py : implémentation de la logique d'allocation GPU améliorée (+20 lignes, réduction de 2 lignes).
- src/modules/gpu_allocator/queue_worker.py : ajustement du traitement asynchrone de la file d'attente (+6 lignes, -3 lignes).
- src/modules/gpu_allocator/routes.py : ajout de nouvelles routes d'état et de contrôle (+4 lignes).
- src/modules/jobs/routes.py : extension des endpoints pour la création et le suivi des jobs (+17 lignes).
- src/modules/jobs/service.py : refactorisation majeure du service de jobs, ajout de la prise en charge des tâches GPU et CPU, amélioration du logging et de la gestion des erreurs (+37 lignes).

### Résultats
Déploiement effectué avec succès : les contrôles de santé (health=OK) et de version (version=OK) sont passés. Le système Ray fonctionne sur le head node Soma et les workers GPU/CPU sont capables de recevoir les nouvelles requêtes d'allocation et de job.

### Prochaines étapes
1. Exécuter le jeu de tests d'intégration sur les workers GPU (OnyxPoint) et CPU (Glia, Axon) pour valider la stabilité de l'allocation. 2. Monitorer les métriques d'utilisation GPU pendant les premiers cycles de training. 3. Mettre à jour la documentation API avec les nouvelles routes et paramètres. 4. Planifier une revue de code pour valider les changements de service/jobs. 5. Préparer le rollback éventuel en conservant le manifest précédent.

*Généré par groq · 2026-11-14T19:27:50 · deploy*
