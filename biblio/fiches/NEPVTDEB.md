# RLlib Flow: Distributed Reinforcement Learning is a Dataflow Problem



## Resume


RLlib Flow: Distributed Reinforcement Learning is a Dataflow Problem

Researchers and practitioners in the field of reinforcement learning (RL) frequently leverage parallel computation, which has led to a plethora of new algorithms and systems in the last few years. In this paper, we re-examine the challenges posed by distributed RL and try to view it through the lens of an old idea: distributed dataflow. We show that viewing RL as a dataflow problem leads to highly composable and performant implementations. We propose RLlib Flow, a hybrid actor-dataflow programming model for distributed RL, and validate its practicality by porting the full suite of algorithms in RLlib, a widely adopted distributed RL library. Concretely, RLlib Flow provides 2-9 code savings in real production code and enables the composition of multi-agent algorithms not possible by end users before. The open-source code is available as part of RLlib at https://github.com/ray-project/ray/tree/master/rllib.

Deep reinforcement learning and its applications in medical imaging and radiation therapy: a survey.

Abstract
                  Reinforcement learning takes sequential decision-making approaches by learning the policy through trial and error based on interaction with the environment. Combining deep learning and reinforcement learning can empower the agent to learn the interactions and the distribution of rewards from state-action pairs to achieve effective and efficient solutions in more complex and dynamic environments. Deep reinforcement learning (DRL) has demonstrated astonishing performance in surpassing the human-level performance in the game domain and many other simulated environments. This paper introduces the basics of reinforcement learning and reviews various categories of DRL algorithms and DRL models developed for medical image analysis and radiation treatment planning optimization. We will also discuss the current challenges of DRL and approaches proposed to make DRL more generalizable and robust in a real-world environment. DRL algorithms, by fostering the designs of the reward function, agents interactions and environment models, can resolve the challenges from scarce and heterogeneous annotated medical image data, which has been a major obstacle to implementing deep learning models in the clinic. DRL is an active research area with enormous potential to improve deep learning applications in medical imaging and radiation therapy planning.

Learning Approaches to Dynamic Workflow Scheduling based on Genetic Programming and Deep Reinforcement Learning

&lt;p&gt;&lt;strong&gt;Dynamic workflow scheduling (DWS) in cloud computing is a critical yet challenging problem, involving assigning numerous workflow tasks to heterogeneous virtual machines under dynamic conditions to optimize cost or makespan. The complexity arises from unpredictable workflow arrivals and patterns, heterogeneous cloud resources, and rapidly evolving environments in workflow and resource status caused by real-time allocation. Among existing approaches, Priority Dispatching Rules (PDRs), are widely adopted for their intuitiveness, real-time efficiency, and ease of implementation. Manually designing effective PDRs is time-consuming, requires substantial domain expertise, and results in fixed structures that cannot adapt to various changes in dynamic environments. To address these limitations, this thesis develops advanced Genetic Programming Hyper-Heuristic (GPHH) and Deep Reinforcement Learning (DRL) approaches to automatically generate effective, generalizable, and


## Synthese


Cette section introductive expose le paradoxe central motivant RLlib Flow : bien que les algorithmes d'apprentissage par renforcement (RL) distribué soient définis à un haut niveau d'abstraction mathématique, leurs implémentations restent ancrées dans le passage de messages bas niveau, ce qui crée une barrière d'entrée élevée pour les praticiens non spécialistes des systèmes distribués. Les bibliothèques existantes (Acme, RLgraph, RLlib, Coach) ne permettent l'exécution des algorithmes que dans des schémas de distribution prédéfinis, limitant la programmabilité et la capacité de personnalisation nécessaires face à la diversité des tâches RL (mono-agent, multi-agent, méta-apprentissage). Les auteurs proposent RLlib Flow, un modèle hybride combinant acteurs et dataflow, inspiré des systèmes de traitement de données en continu, qui expose explicitement des références aux processus acteurs tout en autorisant un passage de messages limité entre eux via des opérateurs de séquencement et de concurrence. Ce modèle vise à concilier généralité, haut niveau d'abstraction et flexibilité de programmation, contrairement aux approches existantes qui doivent sacrifier l'une de ces dimensions.

Cette section introductive expose le paradoxe central motivant RLlib Flow : bien que les algorithmes d'apprentissage par renforcement (RL) distribué soient définis à un haut niveau d'abstraction mathématique, leurs implémentations restent ancrées dans le passage de messages bas niveau, ce qui crée une barrière d'entrée élevée pour les praticiens non spécialistes des systèmes distribués. Les bibliothèques existantes (Acme, RLgraph, RLlib, Coach) ne permettent l'exécution des algorithmes que dans des schémas de distribution prédéfinis, limitant la programmabilité et la capacité de personnalisation nécessaires face à la diversité des tâches RL (mono-agent, multi-agent, méta-apprentissage). Les auteurs proposent RLlib Flow, un modèle hybride combinant acteurs et dataflow, inspiré des systèmes de traitement de données en continu, qui expose explicitement des références aux processus acteurs tout en autorisant un passage de messages limité entre eux via des opérateurs de séquencement et de concurrence. Ce modèle vise à concilier généralité, haut niveau d'abstraction et flexibilité de programmation, contrairement aux approches existantes qui doivent sacrifier l'une de ces dimensions. Les auteurs concluent que RLlib Flow, modèle hybride actor-dataflow implémenté sur le framework distribué Ray, atteint les objectifs de conception fixés en simplifiant la compréhension, le débogage et la personnalisation des algorithmes de RL distribué. Une évaluation expérimentale portant sur le portage de plus de 20 algorithmes RLlib vers ce nouveau modèle montre une performance comparable à des implémentations de référence reposant directement sur des primitives d'acteurs et de RPC de bas niveau, tout en réduisant les lignes de code nécessaires à l'exécution distribuée d'un facteur 2 à 9 dans une bibliothèque de RL en production. Le modèle permet en outre des cas d'usage complexes tels que le multi-agent et le méta-apprentissage, auparavant difficiles à réaliser sans écrire de code système bas niveau. RLlib Flow est distribué en open source au sein du projet RLlib, avec l'ambition de guider la conception des futures bibliothèques de RL distribué.


## Methodologie


Cette section introductive expose le paradoxe central motivant RLlib Flow : bien que les algorithmes d'apprentissage par renforcement (RL) distribué soient définis à un haut niveau d'abstraction mathématique, leurs implémentations restent ancrées dans le passage de messages bas niveau, ce qui crée une barrière d'entrée élevée pour les praticiens non spécialistes des systèmes distribués. Les bibliothèques existantes (Acme, RLgraph, RLlib, Coach) ne permettent l'exécution des algorithmes que dans des schémas de distribution prédéfinis, limitant la programmabilité et la capacité de personnalisation nécessaires face à la diversité des tâches RL (mono-agent, multi-agent, méta-apprentissage). Les auteurs proposent RLlib Flow, un modèle hybride combinant acteurs et dataflow, inspiré des systèmes de traitement de données en continu, qui expose explicitement des références aux processus acteurs tout en autorisant un passage de messages limité entre eux via des opérateurs de séquencement et de concurrence. Ce modèle vise à concilier généralité, haut niveau d'abstraction et flexibilité de programmation, contrairement aux approches existantes qui doivent sacrifier l'une de ces dimensions.


## Conclusion


RLlib Flow, un modèle de programmation hybride actor-dataflow pour le RL distribué, simplifie la compréhension, le débogage et la personnalisation des algorithmes RL distribués RLlib Flow offre une performance comparable aux algorithmes de référence implémentés directement sur des primitives actor/RPC de bas niveau RLlib Flow permet des cas d'usage complexes multi-agents et de meta-learning auparavant impossibles pour les utilisateurs finaux RLlib Flow réduit les lignes de code pour l'exécution distribuée dans une bibliothèque RL de production de 2-9× RLlib Flow est disponible en open source dans le projet RLlib et pourrait informer la conception de futures bibliothèques RL

L'intégration de Git, DVC, Docker, MLflow et Airflow améliore significativement la transparence, la traçabilité et la collaboration dans les workflows de deep learning La reproductibilité en deep learning est compromise par l'initialisation aléatoire, le réglage manuel extensif, une documentation incohérente et l'instabilité logicielle et matérielle Ces défis sont omniprésents dans divers domaines, de l'imagerie médicale au génie logiciel en passant par la télédétection Un écosystème complémentaire d'outils a émergé pour atténuer les problèmes à chaque étape du processus de deep learning, de l'ingestion des données au déploiement du modèle


## Discussion


Les auteurs concluent que RLlib Flow, modèle hybride actor-dataflow implémenté sur le framework distribué Ray, atteint les objectifs de conception fixés en simplifiant la compréhension, le débogage et la personnalisation des algorithmes de RL distribué. Une évaluation expérimentale portant sur le portage de plus de 20 algorithmes RLlib vers ce nouveau modèle montre une performance comparable à des implémentations de référence reposant directement sur des primitives d'acteurs et de RPC de bas niveau, tout en réduisant les lignes de code nécessaires à l'exécution distribuée d'un facteur 2 à 9 dans une bibliothèque de RL en production. Le modèle permet en outre des cas d'usage complexes tels que le multi-agent et le méta-apprentissage, auparavant difficiles à réaliser sans écrire de code système bas niveau. RLlib Flow est distribué en open source au sein du projet RLlib, avec l'ambition de guider la conception des futures bibliothèques de RL distribué.

La discussion des résultats du chapitre 6 confirme que l'intégration de Git, DVC, Docker, MLflow et Airflow au sein d'une architecture computationnelle unifiée améliore de façon significative la transparence, la traçabilité et la collaboration au sein des workflows de deep learning, notamment lors de son application à l'expérience Nexus combinant preuves observationnelles et retours structurés des chercheurs. Ces résultats confirment ainsi les prémisses centrales de la dissertation, tout en révélant des limites pratiques liées à la formation des équipes, à l'onboarding et à l'adaptabilité de la méthode selon les contextes de déploiement. En conclusion, les auteurs rappellent que la reproductibilité en deep learning demeure fragilisée par l'initialisation aléatoire, le réglage manuel intensif, une documentation hétérogène et l'instabilité logicielle et matérielle, des difficultés observées dans des domaines aussi variés que l'imagerie médicale, le génie logiciel ou la télédétection. Face à ces défis, un écosystème d'outils complémentaire aux directives communautaires existantes a émergé pour soutenir chaque étape du pipeline, de l'ingestion des données au déploiement des modèles, dont l'architecture proposée constitue une instanciation concrète et validée empiriquement.


## Quote


Unlike data processing systems, RLlib Flow explicitly exposes references to actor processes participating in the dataflow, permitting limited message passing between them in order to more simply meet the requirements of RL algorithms.

RLlib Flow provides comparable performance to reference algorithms implemented directly on low-level actor and RPC primitives

it is difficult for a library author to provide enough options to cover less common tasks that necessarily alter the distributed pattern of the algorithm (e.g., interleaved training of different distributed algorithms, different replay strategies).


## Insight


methodology: RLlib Flow introduit un modèle de programmation hybride actor-dataflow qui expose explicitement des références aux processus acteurs au sein du dataflow, autorisant un passage de messages limité entre eux via des opérateurs de séquencement et de concurrence dédiés, à la différence des systèmes de traitement de données classiques.

efficacy: Le portage de plus de 20 algorithmes RLlib vers le modèle hybride actor-dataflow RLlib Flow réduit les lignes de code dédiées à l'exécution distribuée d'un facteur 2 à 9, sans modification du code numérique ni perte de fonctionnalité.

reproducibility challenges: En apprentissage profond, la variabilité issue du grand nombre d'hyperparamètres, des volumes de données structurées ou non structurées et des multiples étapes de traitement et d'entraînement complique fortement l'obtention de workflows reproductibles.

background: L'introduction pose les bases conceptuelles de l'apprentissage par renforcement et de ses algorithmes représentatifs, tout en situant brièvement les travaux existants appliquant le RL au contrôle de congestion, ce qui justifie le choix de TD3 comme point de départ de la distillation.

limitations des approches existantes: Les bibliothèques RL distribuées existantes (Acme, RLgraph, RLlib, Coach), bien qu'ayant démontré la généralité de leurs modèles de calcul basés sur des acteurs ou des graphes, contraignent l'exécution des algorithmes à des schémas de distribution prédéfinis, ce qui limite la programmabilité offerte aux utilisateurs finaux.

methodology: RLlib Flow offre une performance comparable à des implémentations d'algorithmes de RL distribué construites directement sur des primitives d'acteurs et de RPC bas niveau, mesurée sur des microbenchmarks ainsi que sur des algorithmes complets tels qu'A3C, IMPALA, Ape-X et PPO multi-agent.

besoins des praticiens: Le développement d'algorithmes RL distribués requiert un degré élevé de flexibilité de programmation, notamment pour personnaliser des composants distribués face à des tâches peu communes (par exemple l'entraînement entrelacé de différents algorithmes distribués ou des stratégies de replay alternatives), un besoin auquel les bibliothèques existantes ne peuvent répondre par de simples options de configuration.


## Raw_Reinforcement_Learning_In_Dir


In recent years, reinforcement learning (RL) has advanced rapidly in decision-making, robotics, and largemodel reasoning [9,41]. However, when applied to dense prediction tasks, the continuous and high-dimensional state and action spaces-particularly in 3D-lead to unstable training, high exploration cost, and substantial memory overhead; this bottleneck is especially pronounced in deformable image registration (DIR).


## Raw_Deep_Equilibrium_Flow_Estimator


Recurrent (Unrolled) Flow (e.g., RAFT)


## Raw_Months_3-4:_Deep_Reinforcement_Learning


The current reinforcement learning component uses tabular Q-Learning. This is useful for a small state space but limited for large repositories. A major future direction is to replace tabular Q-Learning with Deep Q-Networks or policy-gradient methods.


## Raw_Dify_Workflow_Orchestration_And_Human-Machine_Collaboration


rkflow step for a 640 by 640 image. Grounding DINO inference and semantic extraction by Deepseek-R1 form the main sources of latency in the workflow. The latter is enabled only in the dialogue interface mode to generate interpretable descriptions. The system provides an effective balance between interpretability and throughput, which supports flexible configuration for data needs of different scales. The proposed pipeline adopts a strictly sequential design. Only the Qwen3-VL model is deployed locally, while the Grounding DINO and Deepseek-R1 modules are accessed via external APIs. Although network communication latency between modules is not independently profiled, it is implicitly captured in the per-module runtime analysis presented in Table 3, as all API processing and data transformation steps are implemented via explicit code nodes. Furthermore, since only the Qwen3-VL model runs on the local GPU, cross-module GPU memory sharing is not applicable in this deployment.