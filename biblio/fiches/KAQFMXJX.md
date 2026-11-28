# Mélange: Cost Efficient Large Language Model Serving by Exploiting GPU Heterogeneity



## Resume


Mélange: Cost Efficient Large Language Model Serving by Exploiting GPU Heterogeneity

Large language models: a survey of their development, capabilities, and applications

Frameworks for Large Language Model Serving in HPC Environments

Evaluating Large Language Models in Class-Level Code Generation

Towards Efficient Generative Large Language Model Serving: A Survey from Algorithms to Systems

Large Language Models: A Survey


## Conclusion


Mélange dérive avec succès l'allocation GPU à coût minimal pour un service LLM donné en tenant compte conjointement de la taille des requêtes, du taux de requêtes et du SLO, atteignant des réductions de coût substantielles (jusqu'à 77%) par rapport à des stratégies à GPU unique. L'hétérogénéité des GPU constitue une opportunité réelle et exploitable d'efficacité de coût pour le service de LLM, mais cette opportunité dépend fortement des caractéristiques spécifiques du service. Mélange est conçu comme un composant flexible destiné à s'intégrer dans un système de service plus large, mais ne traite pas lui-même des défis de déploiement tels que l'indisponibilité de GPU ou l'autoscaling pour des taux et distributions de requêtes dynamiques.


## Synthese


L'introduction de cet article motive Mélange, un système d'allocation de GPU visant à réduire le coût du service d'inférence LLM en exploitant l'hétérogénéité matérielle des GPU. Les auteurs observent que le coût élevé du déploiement des LLM tient à la nécessité d'accélérateurs matériels coûteux, alors que la littérature antérieure s'est surtout concentrée sur l'optimisation du débit d'inférence plutôt que sur le choix du type de GPU le plus rentable. L'analyse identifie trois caractéristiques de service déterminant conjointement l'efficacité de coût des GPU (mesurée en tokens traités par dollar, T/$) : la taille des requêtes, le taux de requêtes et l'objectif de niveau de service (SLO) en latence. Sur cette base, les auteurs proposent Mélange, un cadre formulé comme un problème de bin packing sensible au coût et résolu via un programme linéaire en nombres entiers (ILP), capable de déterminer automatiquement l'allocation multi-GPU minimisant le coût tout en respectant le SLO. La conclusion de l'article circonscrit la portée de Mélange en précisant qu'il s'agit d'un outil de décision d'allocation de GPU pour une distribution de charge et un taux de requêtes fixés, sans traiter les enjeux complémentaires que sont l'indisponibilité de GPU ou l'autoscaling face à des taux de requêtes et des distributions de taille dynamiques. Les auteurs positionnent explicitement Mélange comme un composant destiné à être intégré dans un système de service plus large qui gérerait ces défis opérationnels supplémentaires. Ils reconnaissent également que, compte tenu du grand nombre de configurations de déploiement possibles pour les LLM (quantification et compression, prefill désagrégé, décodage spéculatif), l'évaluation empirique présentée n'est pas exhaustive vis-à-vis de chacune de ces configurations. Les auteurs estiment néanmoins que le cadre formel de Mélange, fondé sur un programme linéaire en nombres entiers de bin packing sensible au coût, conserve une flexibilité suffisante pour s'étendre à ces différents contextes.

L'introduction de cet article motive Mélange, un système d'allocation de GPU visant à réduire le coût du service d'inférence LLM en exploitant l'hétérogénéité matérielle des GPU. Les auteurs observent que le coût élevé du déploiement des LLM tient à la nécessité d'accélérateurs matériels coûteux, alors que la littérature antérieure s'est surtout concentrée sur l'optimisation du débit d'inférence plutôt que sur le choix du type de GPU le plus rentable. L'analyse identifie trois caractéristiques de service déterminant conjointement l'efficacité de coût des GPU (mesurée en tokens traités par dollar, T/$) : la taille des requêtes, le taux de requêtes et l'objectif de niveau de service (SLO) en latence. Sur cette base, les auteurs proposent Mélange, un cadre formulé comme un problème de bin packing sensible au coût et résolu via un programme linéaire en nombres entiers (ILP), capable de déterminer automatiquement l'allocation multi-GPU minimisant le coût tout en respectant le SLO.


## Methodologie


L'introduction de cet article motive Mélange, un système d'allocation de GPU visant à réduire le coût du service d'inférence LLM en exploitant l'hétérogénéité matérielle des GPU. Les auteurs observent que le coût élevé du déploiement des LLM tient à la nécessité d'accélérateurs matériels coûteux, alors que la littérature antérieure s'est surtout concentrée sur l'optimisation du débit d'inférence plutôt que sur le choix du type de GPU le plus rentable. L'analyse identifie trois caractéristiques de service déterminant conjointement l'efficacité de coût des GPU (mesurée en tokens traités par dollar, T/$) : la taille des requêtes, le taux de requêtes et l'objectif de niveau de service (SLO) en latence. Sur cette base, les auteurs proposent Mélange, un cadre formulé comme un problème de bin packing sensible au coût et résolu via un programme linéaire en nombres entiers (ILP), capable de déterminer automatiquement l'allocation multi-GPU minimisant le coût tout en respectant le SLO.


## Quote


to the best of our knowledge, Mélange is the first GPU allocation framework that utilizes multiple GPU types for LLM serving

Mélange derives the optimal GPU allocation for a fixed workload distribution and request rate, but does not address other deployment challenges such as GPU unavailability or autoscaling for dynamic request rates and size distributions.

We formulate the problem as an integer linear program (ILP) and efficiently solve with an off-the-shelf solver ( 3 ). Upon solution, Mélange produces the GPU allocation that can serve the LLM service at minimal cost while adhering to the service SLO

locally hosted large language model


## Insight


methodology: Mélange est présenté comme le premier cadre d'allocation de GPU pour le service de LLM à exploiter simultanément plusieurs types de GPU, avec une architecture reposant sur un profilage hors ligne unique des performances GPU suivi d'une résolution ILP pour la sélection d'allocation.

efficacy: Mélange, formulé comme un problème de bin packing sensible au coût et résolu par programmation linéaire en nombres entiers (ILP), réduit les coûts de déploiement jusqu'à 77% en contexte conversationnel, 33% en contexte document et 51% en contexte mixte, comparativement à un déploiement mono-GPU.

limitations méthodologiques: Mélange détermine l'allocation de GPU optimale pour une distribution de charge de travail et un taux de requêtes fixés, mais ne couvre pas des défis de déploiement connexes tels que l'indisponibilité de GPU ou l'autoscaling face à des taux de requêtes et des distributions de taille dynamiques.

efficacy: L'entraînement multi-GPU du Heart Language Model sur des données ECG montre un speedup sous-linéaire, atteignant 1,6x avec 2 GPU et 1,9x avec 4 GPU par rapport à une configuration mono-GPU.

methodology: L'efficacité de coût des GPU pour le service de LLM dépend conjointement de trois caractéristiques du service : la taille des requêtes, le taux de requêtes et l'objectif de niveau de service (SLO) en latence, ce qui justifie une allocation hétérogène plutôt qu'un GPU unique.

efficacy: Les GPU constituent désormais le principal outil d'accélération du calcul à usage général en ML/DL, offrant un parallélisme massif à un coût inférieur à celui des clusters CPU haute performance traditionnels.

scalability: Le passage à l'échelle du nombre de GPU pour l'entraînement d'un modèle de langage basé sur des signaux ECG produit un speedup sous-linéaire, atteignant 1,6× avec deux GPU et 1,9× avec quatre GPU, bien en deçà du speedup linéaire théorique de 4×.


## Discussion


La conclusion de l'article circonscrit la portée de Mélange en précisant qu'il s'agit d'un outil de décision d'allocation de GPU pour une distribution de charge et un taux de requêtes fixés, sans traiter les enjeux complémentaires que sont l'indisponibilité de GPU ou l'autoscaling face à des taux de requêtes et des distributions de taille dynamiques. Les auteurs positionnent explicitement Mélange comme un composant destiné à être intégré dans un système de service plus large qui gérerait ces défis opérationnels supplémentaires. Ils reconnaissent également que, compte tenu du grand nombre de configurations de déploiement possibles pour les LLM (quantification et compression, prefill désagrégé, décodage spéculatif), l'évaluation empirique présentée n'est pas exhaustive vis-à-vis de chacune de ces configurations. Les auteurs estiment néanmoins que le cadre formel de Mélange, fondé sur un programme linéaire en nombres entiers de bin packing sensible au coût, conserve une flexibilité suffisante pour s'étendre à ces différents contextes.


## Resultats


L'analyse révèle que les GPU dominent désormais l'accélération du calcul ML/DL à moindre coût, tandis que les bibliothèques Big Data comme Spark MLlib restent encore en évolution. La scalabilité du DL à grande échelle est contrainte par la mémoire GPU (verticalement) et la latence réseau (horizontalement), et Python s'impose comme le langage de référence du domaine en 2018.