# Policy Distillation for Real-Time Inference in Fronthaul Congestion Control



## Resume


Policy Distillation for Real-Time Inference in Fronthaul Congestion Control

Reinforced Agent: Inference-Time Feedback for Tool-Calling Agents

Coherence-Enhancing Diffusion Filtering


## Conclusion


Policy distillation is a viable method for addressing the real-time inference issue of RL-based congestion control policies for fronthaul networks A baseline RL policy was trained using the Twin-Delayed Deep Deterministic Policy Gradient (TD3) algorithm, then distilled into Decision Trees (DTs) that mimic its behavior DT models translated to C++ code maintain similar performance to TD3 in most scenarios while reducing inference-time by 99%, i.e., from millisecond to sub-microsecond time-scale The sub-microsecond inference-time achieved is enough for enabling DT in high-speed control loops, such as congestion control for fronthaul networks


## Synthese


Cette contribution examine la distillation de politique comme stratégie pour concilier la puissance décisionnelle des réseaux de neurones profonds et les contraintes temporelles strictes (de l'ordre de la microseconde) des boucles de contrôle rencontrées dans les réseaux fronthaul, où le temps d'inférence typique d'un réseau de neurones (millisecondes) s'avère prohibitif. Les auteurs introduisent au préalable les concepts fondamentaux de l'apprentissage par renforcement (RL) et situent leur approche par rapport à la littérature existante sur l'application du RL au contrôle de congestion. Sur le plan méthodologique, un agent TD3 (Twin Delayed Deep Deterministic Policy Gradient) est entraîné au sein d'environnements de simulation représentant le problème d'apprentissage sous-jacent lié au contrôle de congestion fronthaul. La politique ainsi obtenue est ensuite distillée, c'est-à-dire convertie en arbres de décision, dans le but de réduire drastiquement le temps d'inférence tout en préservant les performances de contrôle. À ce stade de l'article, aucun résultat quantitatif n'est encore rapporté, la section des résultats se limitant à annoncer la structure des expériences à venir (réglages d'entraînement du TD3, comparaison des performances et des temps d'inférence entre politique originale et politique distillée, ainsi qu'une comparaison visuelle des politiques).

Cette contribution examine la distillation de politique comme stratégie pour concilier la puissance décisionnelle des réseaux de neurones profonds et les contraintes temporelles strictes (de l'ordre de la microseconde) des boucles de contrôle rencontrées dans les réseaux fronthaul, où le temps d'inférence typique d'un réseau de neurones (millisecondes) s'avère prohibitif. Les auteurs introduisent au préalable les concepts fondamentaux de l'apprentissage par renforcement (RL) et situent leur approche par rapport à la littérature existante sur l'application du RL au contrôle de congestion. Sur le plan méthodologique, un agent TD3 (Twin Delayed Deep Deterministic Policy Gradient) est entraîné au sein d'environnements de simulation représentant le problème d'apprentissage sous-jacent lié au contrôle de congestion fronthaul. La politique ainsi obtenue est ensuite distillée, c'est-à-dire convertie en arbres de décision, dans le but de réduire drastiquement le temps d'inférence tout en préservant les performances de contrôle. À ce stade de l'article, aucun résultat quantitatif n'est encore rapporté, la section des résultats se limitant à annoncer la structure des expériences à venir (réglages d'entraînement du TD3, comparaison des performances et des temps d'inférence entre politique originale et politique distillée, ainsi qu'une comparaison visuelle des politiques). Cette section introduit le protocole expérimental destiné à comparer l'agent TD3 entraîné aux arbres de décision (DTs) obtenus par distillation de politique, en fonction du contrôle de congestion du fronthaul. Les auteurs précisent que l'évaluation portera à la fois sur des indicateurs de performance réseau (utilisation des liens, délai des paquets, équité) et sur le temps d'inférence des politiques testées. Un objectif central de ces expériences est d'évaluer la robustesse du TD3 et des DTs distillés face à des scénarios réseau non rencontrés lors de l'entraînement ou de la distillation. La présentation des résultats suit une structure en trois temps : les paramètres d'entraînement du TD3, puis la performance et le temps d'inférence des politiques distillées, et enfin une comparaison visuelle des politiques obtenues. Ce paragraphe reste introductif et ne rapporte encore aucune donnée chiffrée. Cette conclusion établit que les contraintes de latence imposées par les architectures C-RAN en 5G, combinées à la nécessité économique d'un multiplexage statistique sur des liens non dédiés, rendent les algorithmes classiques de contrôle de congestion peu performants face aux phénomènes de congestion induits par des ordonnanceurs radio agressifs. Bien que les politiques d'apprentissage par renforcement basées sur des réseaux de neurones (TD3) offrent une alternative efficace, leur coût d'inférence élevé peut dépasser les RTT du réseau, limitant leur réactivité à des fenêtres temporelles prédéterminées plutôt qu'à chaque accusé de réception. Les auteurs proposent la distillation de politique pour extraire des arbres de décision (DT) traduisibles en code C++ à partir de la politique TD3 entraînée, réduisant le temps d'inférence de 99 % tout en conservant des performances comparables dans la plupart des scénarios. Les limites identifiées portent sur une capacité de généralisation moindre des DT distillés par rapport à TD3, ainsi que sur une gestion du cycle de vie des politiques rendue plus complexe, ces deux aspects étant envisagés comme pistes de recherche future.


## Methodologie


Cette contribution examine la distillation de politique comme stratégie pour concilier la puissance décisionnelle des réseaux de neurones profonds et les contraintes temporelles strictes (de l'ordre de la microseconde) des boucles de contrôle rencontrées dans les réseaux fronthaul, où le temps d'inférence typique d'un réseau de neurones (millisecondes) s'avère prohibitif. Les auteurs introduisent au préalable les concepts fondamentaux de l'apprentissage par renforcement (RL) et situent leur approche par rapport à la littérature existante sur l'application du RL au contrôle de congestion. Sur le plan méthodologique, un agent TD3 (Twin Delayed Deep Deterministic Policy Gradient) est entraîné au sein d'environnements de simulation représentant le problème d'apprentissage sous-jacent lié au contrôle de congestion fronthaul. La politique ainsi obtenue est ensuite distillée, c'est-à-dire convertie en arbres de décision, dans le but de réduire drastiquement le temps d'inférence tout en préservant les performances de contrôle. À ce stade de l'article, aucun résultat quantitatif n'est encore rapporté, la section des résultats se limitant à annoncer la structure des expériences à venir (réglages d'entraînement du TD3, comparaison des performances et des temps d'inférence entre politique originale et politique distillée, ainsi qu'une comparaison visuelle des politiques).


## Quote


This paper proposed and evaluated the use of policy distillation for dealing with the real-time inference issue. For that, we first trained a baseline RL policy using the Twin-Delayed Deep Deterministic Policy Gradient (TD3) algorithm. Next, we employed policy distillation on TD3 policy to extract Decision Trees (DTs) that mimic its behavior.

To achieve these goals the report outlines a range of strategies which include: Innovative approaches to tackling congestion including; staggering school hours, flexible work hours for and diversified employment bases for all government employees, fare pricing incentives and increased frequency and span of operating hours for public transport services. Ensuring that the majority of infill development occurs around high capacity, high frequency transport corridors and prioritise federal and state funding programs for identified corridors. Agree on a mechanism to conduct congestion charging trials in capital and major cities and undertake comprehensive community education and information programs about congestion charging. Identify minimum service and coverage levels for passenger and active transport networks in regional centres. [...] Incorporate health benefit factors in cost benefit frameworks for all federally funded transport projects and fund and expand initiatives that incorporate healthy and sustainable outcomes in urban planning.

Are there uniform ways to represent and reason about these pipelines? Any opportunities to make these pipelines more efficient, e.g., by leveraging sharing of computation, pruning redundant computation, making more efficient use of system resources, and leveraging incremental view maintenance?


## Resultats


Cette section introduit le protocole expérimental destiné à comparer l'agent TD3 entraîné aux arbres de décision (DTs) obtenus par distillation de politique, en fonction du contrôle de congestion du fronthaul. Les auteurs précisent que l'évaluation portera à la fois sur des indicateurs de performance réseau (utilisation des liens, délai des paquets, équité) et sur le temps d'inférence des politiques testées. Un objectif central de ces expériences est d'évaluer la robustesse du TD3 et des DTs distillés face à des scénarios réseau non rencontrés lors de l'entraînement ou de la distillation. La présentation des résultats suit une structure en trois temps : les paramètres d'entraînement du TD3, puis la performance et le temps d'inférence des politiques distillées, et enfin une comparaison visuelle des politiques obtenues. Ce paragraphe reste introductif et ne rapporte encore aucune donnée chiffrée.


## Insight


methodology: La méthode proposée repose sur l'entraînement d'un agent TD3 en environnement simulé, suivi d'une étape de distillation convertissant la politique neuronale apprise en arbres de décision, dans l'optique de réduire le temps d'inférence pour l'adapter aux boucles de contrôle fronthaul de l'ordre de la microseconde.

background: L'introduction pose les bases conceptuelles de l'apprentissage par renforcement et de ses algorithmes représentatifs, tout en situant brièvement les travaux existants appliquant le RL au contrôle de congestion, ce qui justifie le choix de TD3 comme point de départ de la distillation.

methodology: Face au risque que le temps d'inférence des politiques de RL basées sur des réseaux de neurones dépasse le RTT et empêche une actuation à chaque ACK reçu, les auteurs proposent la distillation de politique comme méthode pour extraire des arbres de décision à moindre complexité d'inférence à partir d'une politique TD3 entraînée.

efficacy: La distillation de la politique TD3 en arbres de décision traduits en code C++ réduit le temps d'inférence de 99 %, le faisant passer de l'échelle de la milliseconde à celle de la sous-microseconde, tout en maintenant des performances comparables à TD3 dans la plupart des scénarios.

limitations: Les principales limites de la méthode de distillation concernent une capacité de généralisation des arbres de décision inférieure à celle de la politique TD3 d'origine, ainsi qu'une complexité accrue de la gestion du cycle de vie des politiques, ce compromis étant présenté comme inhérent aux exigences d'inférence en temps réel.


## Table


Tableau: Deployment-oriented decision matrix for large-small model collaboration in cloud-edge systems.
| Dominant Constraint Preferred Collaboration Strategy | Avoided Risk or Limitation | Representative Metrics |
| --- | --- | --- | --- |
| Strict latency requirement | Edge-first inference, early-exit models, local small-model execution, and split inference with shallow cloud interaction | Frequent cloud queries may cause long-tail delay and unstable response under network congestion | Average latency, P 95 /P 99 latency, deadline miss ratio |
|  | Knowledge distillation, feature | Uploading raw data or |  |
| Limited bandwidth | compression, quantized intermediate representation transfer, and | high-dimensional features can increase communication cost and | MB per inference, uplink/downlink traffic, synchronization frequency |
|  | event-triggered synchronization | expose sensitive information |  |
| High privacy or compliance requirement | Federated learning, federated distillation, privacy-preserving adaptation, secure aggregation, and on-device filtering | Centralized raw-data collection may violate data-locality, privacy, or regulatory constraints | Privacy budget, data exposure level, aggregation cost, communication rounds |
| Weak edge hardware capability | INT8/INT4 quantization, pruning, lightweight adapters, TinyML-style models, and cloud-assisted fallback | Deploying full-size models on edge devices may exceed memory, power, or thermal limits | Model size, peak memory, FLOPs, energy per inference, device utilization |
| Non-stationary local data | Drift detection, continual adaptation, periodic or event-triggered re-distillation, model versioning, and rollback | Static distillation may lead to outdated edge models and semantic inconsistency with the cloud model | Drift score, adaptation frequency, accuracy degradation, recovery time |
| Energy and carbon constraint | Sparse expert activation, adaptive distillation frequency, energy-aware offloading, carbon-aware scheduling, and local caching | Redundant cloud invocation, unnecessary synchronization, or always-on large-model inference may increase energy use | Joules per inference, energy-delay product, carbon cost, cloud invocation ratio |
| Safety-critical or reliability-sensitive tasks | Hybrid local-cloud verification, fail-safe edge models, human-in-the-loop validation, and conservative offloading policies | Unstable offloading or unverified cloud reasoning may reduce robustness in safety-critical scenarios | Failure rate, rollback frequency, confidence score, safety violation rate |


## Discussion


Cette conclusion établit que les contraintes de latence imposées par les architectures C-RAN en 5G, combinées à la nécessité économique d'un multiplexage statistique sur des liens non dédiés, rendent les algorithmes classiques de contrôle de congestion peu performants face aux phénomènes de congestion induits par des ordonnanceurs radio agressifs. Bien que les politiques d'apprentissage par renforcement basées sur des réseaux de neurones (TD3) offrent une alternative efficace, leur coût d'inférence élevé peut dépasser les RTT du réseau, limitant leur réactivité à des fenêtres temporelles prédéterminées plutôt qu'à chaque accusé de réception. Les auteurs proposent la distillation de politique pour extraire des arbres de décision (DT) traduisibles en code C++ à partir de la politique TD3 entraînée, réduisant le temps d'inférence de 99 % tout en conservant des performances comparables dans la plupart des scénarios. Les limites identifiées portent sur une capacité de généralisation moindre des DT distillés par rapport à TD3, ainsi que sur une gestion du cycle de vie des politiques rendue plus complexe, ces deux aspects étant envisagés comme pistes de recherche future.

Cette étude conclut que les dialogues réels médecin–patient constituent des sources de récupération efficaces pour le RAG en question–réponse clinique, l’augmentation par récupération améliorant la lisibilité, l’exactitude et l’ancrage factuel par rapport à la génération directe. La représentation du corpus centrée sur les titres (DB2) s’est révélée particulièrement avantageuse, suggérant que l’organisation des données et la structure des métadonnées pèsent davantage que la seule complexité algorithmique de la récupération. Les pipelines hybrides monostades (Rerank-only et RRF-only) offrent un compromis favorable entre exactitude et latence, tandis que l’enchaînement de plusieurs étapes de récupération introduit du bruit et des délais. À réglages de récupération identiques, GPT-4o présente un meilleur alignement automatique et une latence nettement inférieure (7,6–8,9 s contre 33–37 s), alors que GPT-5 obtient une fluidité perçue légèrement supérieure, illustrant un arbitrage entre efficacité et préférence stylistique.


## Raw_Deployment-Oriented_Model_Compression


Deploying 3D nnU-Net segmentation pipelines in constrained clinical research environments requires reducing both model complexity and inference cost. To address this challenge, we investigated the combined impact of architectural compression through knowledge distillation [5] and inference optimisation through reduced-precision computation.

Deploying 3D nnU-Net segmentation pipelines in constrained clinical research environments requires reducing both model complexity and inference cost. To address this challenge, we investigated the combined impact of architectural compression through knowledge distillation [5] and inference optimisation through reduced-precision computation.


## Raw_Cloud-Edge_Collaborative_Intelligence_Framework


Different constraints lead to different choices. Latency-sensitive systems [64] often need edge-first inference, split inference, caching, or early exits. Bandwidth-limited systems benefit from distillation, feature compression, quantization, and prototype or logit exchange. Privacy-sensitive systems require federated learning, federated distillation, differential privacy, or secure aggregation. Weak edge hardware favors pruning, low-bit quantization, adapters, LoRA-style tuning, or TinyML-style triggers. Non-stationary environments need drift-aware synchronization, re-distillation, and rollback. Energy-or carbon-constrained systems [66] benefit from sparse expert routing, adaptive offloading, and energy-aware scheduling. Thus, the collaboration strategy should follow the dominant deployment constraint.


## Raw_Inference_Optimization_And_Pipeline_Engineering


The pipeline is designed for efficient performance, consistent reproducibility, and adaptability across different computational environments. Inference is conducted in mixed-precision (FP16) mode to reduce system memory usage and improve throughput, enabling faster processing of large clinical datasets. Mixed-precision execution significantly reduces computational overhead while preserving output accuracy, which is critical for batch processing of documents spanning multiple therapeutic classes and drug profiles. To mitigate tensor reinitialization costs, memory buffers are pre-allocated prior to batched inference, allowing for reuse across prompt cycles and reducing memory fragmentation 19 .


## Raw_Dlrm_Pipelines_Data_Preprocessing


We use this key finding to motivate the design of a new data pipeline optimization tool for our cluster users at Netflix. We build a feedback-driven, adaptive tool to optimize data ingestion pipelines that we name InTune. InTune serves as a drop-in replacement for industry-standard optimizers such as tf.data's AUTOTUNE, requiring no large-scale cluster redesigns or workflow disruptions. It can be applied to any data pipeline framework, including tf.data, PyTorch Datasets, and Ray Datasets. At the core of InTune is a reinforcement learning (RL) agent trained on historical job traces and tuned online to understand how to distribute computational resources across the data pipeline. RL provides the adaptability we need to mazimize performance. The idea of a "DL-for-systems-for-DL" loop has recently gained traction in the systems world [35]; InTune provides a complete example of this loop in practice.

We use this key finding to motivate the design of a new data pipeline optimization tool for our cluster users at Netflix. We build a feedback-driven, adaptive tool to optimize data ingestion pipelines that we name InTune. InTune serves as a drop-in replacement for industry-standard optimizers such as tf.data's AUTOTUNE, requiring no large-scale cluster redesigns or workflow disruptions. It can be applied to any data pipeline framework, including tf.data, PyTorch Datasets, and Ray Datasets. At the core of InTune is a reinforcement learning (RL) agent trained on historical job traces and tuned online to understand how to distribute computational resources across the data pipeline. RL provides the adaptability we need to mazimize performance. The idea of a "DL-for-systems-for-DL" loop has recently gained traction in the systems world [35]; InTune provides a complete example of this loop in practice.