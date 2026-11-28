# An empirical study of challenges in machine learning asset management



## Resume


An empirical study of challenges in machine learning asset management

Challenges of Artificial Intelligence and Machine Learning in Diagnostic Radiology

Challenges in Deploying Machine Learning: A Survey of Case Studies

In recent years, machine learning has transitioned from a field of academic research interest to a field capable of solving real-world business problems. However, the deployment of machine learning models in production systems can present a number of issues and concerns. This survey reviews published reports of deploying machine learning solutions in a variety of use cases, industries, and applications and extracts practical considerations corresponding to stages of the machine learning deployment workflow. By mapping found challenges to the steps of the machine learning deployment workflow, we show that practitioners face issues at each stage of the deployment process. The goal of this article is to lay out a research agenda to explore approaches addressing these challenges.

The Machine Learning Pipeline

Towards Accountability for Machine Learning Datasets: Practices from Software Engineering and Infrastructure

Advances and Challenges of Machine Learning in Brain Medical Imaging Data Analysis


## Insight


key findings: L'analyse a permis d'identifier 133 topics de défis distincts en gestion d'assets ML, regroupés en 16 macro-topics, dont les plus prévalents concernent l'environnement logiciel et les dépendances (18,89%), le déploiement et le service des modèles (10,59%) et la création et l'entraînement des modèles (9%).

research gap: Avant cette étude, la littérature sur la gestion des assets ML manquait d'une analyse comparative complète des outils, d'un examen approfondi des difficultés rencontrées par les utilisateurs et d'une évaluation des solutions existantes, justifiant le recours à une étude empirique du point de vue des utilisateurs d'outils.

methodology: L'étude s'appuie sur un corpus de 15065 posts de questions-réponses collectés sur plusieurs forums de développeurs, classifiés en types problem et knowledge, puis analysés via la technique de modélisation de topics BERTopic afin d'en extraire les défis (RQ1, RQ3) et les solutions associées (RQ2) en gestion d'assets ML.

limitations: Les défis identifiés concernent la fiabilité des systèmes dans les tâches ancrées dans le réel (grounded tasks), le coût computationnel sur du matériel à ressources limitées, ainsi que l'évaluation rigoureuse de l'interaction homme-robot sur le long terme.


## Synthese


Cette étude empirique porte sur la gestion des assets en apprentissage automatique (ML), un domaine où les outils logiciels traditionnels comme Git se révèlent insuffisants pour suivre des artefacts spécifiques au ML tels que les architectures de modèles, les hyperparamètres et les découpages de données. Malgré l'émergence d'outils dédiés issus à la fois du monde académique (CANDLE, DLHub, MLflow, ModelDB, entre autres) et de l'industrie (Aim, ClearML, DVC, Kedro, Polyaxon), la littérature existante manque d'une analyse transversale des outils et d'une évaluation des solutions du point de vue des utilisateurs. Pour combler ce manque, les auteurs ont mené une étude en plusieurs étapes portant sur un corpus de 15065 posts issus de forums de discussion pour développeurs (Stack Overflow, GitHub, forums spécifiques aux outils), en combinant classification des posts (problem vs. knowledge), modélisation de topics via BERTopic, et regroupement manuel en macro-topics. Cette approche par méthodes mixtes constitue, selon les auteurs, la première exploration systématique des défis rencontrés par les praticiens du ML dans l'adoption d'outils de gestion d'assets. L'étude identifie 133 topics de défis distincts regroupés en 16 macro-topics, les plus fréquemment discutés étant l'environnement logiciel et les dépendances (18,89%), le déploiement et le service des modèles (10,59%), ainsi que la création et l'entraînement des modèles (9%).

Cette étude empirique porte sur la gestion des assets en apprentissage automatique (ML), un domaine où les outils logiciels traditionnels comme Git se révèlent insuffisants pour suivre des artefacts spécifiques au ML tels que les architectures de modèles, les hyperparamètres et les découpages de données. Malgré l'émergence d'outils dédiés issus à la fois du monde académique (CANDLE, DLHub, MLflow, ModelDB, entre autres) et de l'industrie (Aim, ClearML, DVC, Kedro, Polyaxon), la littérature existante manque d'une analyse transversale des outils et d'une évaluation des solutions du point de vue des utilisateurs. Pour combler ce manque, les auteurs ont mené une étude en plusieurs étapes portant sur un corpus de 15065 posts issus de forums de discussion pour développeurs (Stack Overflow, GitHub, forums spécifiques aux outils), en combinant classification des posts (problem vs. knowledge), modélisation de topics via BERTopic, et regroupement manuel en macro-topics. Cette approche par méthodes mixtes constitue, selon les auteurs, la première exploration systématique des défis rencontrés par les praticiens du ML dans l'adoption d'outils de gestion d'assets. L'étude identifie 133 topics de défis distincts regroupés en 16 macro-topics, les plus fréquemment discutés étant l'environnement logiciel et les dépendances (18,89%), le déploiement et le service des modèles (10,59%), ainsi que la création et l'entraînement des modèles (9%). Dans le cadre de la RQ3, les auteurs comparent les discussions relatives à la gestion des assets de machine learning sur trois catégories de forums de développeurs : Stack Overflow, les forums spécifiques à des dépôts (repository-specific) et les forums spécifiques à des outils (tool-specific). L'analyse repose sur un corpus de 15 065 posts de type question-réponse, préalablement classifiés selon deux types d'inquiry (problem et knowledge) puis regroupés en macro-topics via une extraction de topics par BERTopic suivie d'un regroupement manuel. La comparaison est menée en trois temps : un examen des métriques générales de prévalence sur l'ensemble des forums, une analyse différenciée selon le type d'inquiry propre à chaque forum, puis une comparaison des macro-topics entre forums. Cette démarche progressive permet de mettre en évidence les points communs et les spécificités de chaque plateforme dans le traitement des enjeux liés à la gestion des assets ML. L'étude, fondée sur l'analyse de 15065 Q&A posts issus de forums de développeurs (dépôts spécifiques, Stack Overflow, forums spécifiques à des outils), montre que la gestion de l'environnement logiciel (Ĉ06) constitue le macro-topic le plus prévalent dans l'ensemble des forums étudiés, tandis que le déploiement de modèles (Ĉ09) et le développement de modèles (Ĉ10) occupent des rangs variables selon la source. Des tests du Chi-carré par paires, ajustés via la procédure de Benjamini-Hochberg pour contrôler le taux de fausses découvertes, confirment des différences statistiquement significatives dans la distribution des macro-topics entre forums, bien que les valeurs de V de Cramér (0,132 à 0,177) indiquent une association pratique faible. Les auteurs concluent que quatre axes de recherche future méritent une attention particulière : l'approfondissement des macro-topics les plus fréquents, l'étude des dynamiques entre requêtes de type problème et de type connaissance, l'exploration du lien entre 16 macro-topics partageant les mêmes intitulés pour les défis et les solutions, et l'analyse des associations entre différents types de foundation models et les défis spécifiques au FMOps.

Cette revue critique examine l'apprentissage actif (active learning, AL) moderne en tant que problème d'allocation raisonnée de la supervision humaine plutôt que comme un simple catalogue d'heuristiques de requête, dans un contexte où la disponibilité de jeux de données annotés de haute qualité demeure un goulot d'étranglement coûteux pour l'IA. Les auteurs constatent que la diversification méthodologique du domaine (uncertainty sampling, query-by-committee, expected error reduction, approches bayésiennes, core-set, sélection adversariale, stratégies sensibles au coût et au shift) s'est accompagnée d'une fragmentation des cadres d'évaluation à travers les granularités de supervision et les domaines d'application, rendant les gains rapportés sensibles aux graines aléatoires, aux budgets, à la composition des lots et au déséquilibre des classes. Plutôt que de proposer une nouvelle méthode algorithmique, l'article développe une taxonomie à quatre axes — logique d'acquisition, granularité de supervision, régime opérationnel et réalisme de l'évaluation — et articule cette synthèse autour du concept d'IA digne de confiance, où les politiques de requête déterminent quelles parties de la distribution des données reçoivent l'attention, l'expertise et la vérification humaines. La contribution est ainsi explicitement intégrative et analytique, complétant les revues antérieures centrées sur les principes classiques ou les architectures d'AL profond par une lecture orientée fiabilité, robustesse, équité, transparence, supervision humaine, sécurité et redevabilité. Cette revue conclut que l'apprentissage actif (AL) moderne doit être repensé non pas comme un ensemble d'heuristiques fondées sur l'incertitude, mais comme un cadre plus large d'allocation de la supervision humaine sous contraintes pratiques. Pour structurer ce champ hétérogène, les auteurs proposent une taxonomie à quatre axes — logique d'acquisition, granularité de la supervision, régime opérationnel, et réalisme de l'évaluation — qui permet d'expliquer pourquoi des méthodes apparemment similaires diffèrent fortement en termes de coûts, de workflows et de robustesse des gains rapportés. La synthèse montre que les gains d'efficacité de l'AL sont conditionnels plutôt qu'automatiques, dépendant de la qualité de l'estimation d'incertitude, du contrôle de la redondance, du réalisme de la modélisation des coûts et de la robustesse face au déséquilibre ou au décalage de distribution. Les auteurs appellent ainsi à traiter l'AL comme un problème d'optimisation multi-objectifs intégrant informativité, couverture, coût, robustesse, équité et compatibilité opérationnelle, plutôt que comme une simple optimisation de score d'acquisition.

Cette revue critique examine l'apprentissage actif (active learning, AL) moderne en tant que problème d'allocation raisonnée de la supervision humaine plutôt que comme un simple catalogue d'heuristiques de requête, dans un contexte où la disponibilité de jeux de données annotés de haute qualité demeure un goulot d'étranglement coûteux pour l'IA. Les auteurs constatent que la diversification méthodologique du domaine (uncertainty sampling, query-by-committee, expected error reduction, approches bayésiennes, core-set, sélection adversariale, stratégies sensibles au coût et au shift) s'est accompagnée d'une fragmentation des cadres d'évaluation à travers les granularités de supervision et les domaines d'application, rendant les gains rapportés sensibles aux graines aléatoires, aux budgets, à la composition des lots et au déséquilibre des classes. Plutôt que de proposer une nouvelle méthode algorithmique, l'article développe une taxonomie à quatre axes — logique d'acquisition, granularité de supervision, régime opérationnel et réalisme de l'évaluation — et articule cette synthèse autour du concept d'IA digne de confiance, où les politiques de requête déterminent quelles parties de la distribution des données reçoivent l'attention, l'expertise et la vérification humaines. La contribution est ainsi explicitement intégrative et analytique, complétant les revues antérieures centrées sur les principes classiques ou les architectures d'AL profond par une lecture orientée fiabilité, robustesse, équité, transparence, supervision humaine, sécurité et redevabilité.


## Methodologie


Cette étude empirique porte sur la gestion des assets en apprentissage automatique (ML), un domaine où les outils logiciels traditionnels comme Git se révèlent insuffisants pour suivre des artefacts spécifiques au ML tels que les architectures de modèles, les hyperparamètres et les découpages de données. Malgré l'émergence d'outils dédiés issus à la fois du monde académique (CANDLE, DLHub, MLflow, ModelDB, entre autres) et de l'industrie (Aim, ClearML, DVC, Kedro, Polyaxon), la littérature existante manque d'une analyse transversale des outils et d'une évaluation des solutions du point de vue des utilisateurs. Pour combler ce manque, les auteurs ont mené une étude en plusieurs étapes portant sur un corpus de 15065 posts issus de forums de discussion pour développeurs (Stack Overflow, GitHub, forums spécifiques aux outils), en combinant classification des posts (problem vs. knowledge), modélisation de topics via BERTopic, et regroupement manuel en macro-topics. Cette approche par méthodes mixtes constitue, selon les auteurs, la première exploration systématique des défis rencontrés par les praticiens du ML dans l'adoption d'outils de gestion d'assets. L'étude identifie 133 topics de défis distincts regroupés en 16 macro-topics, les plus fréquemment discutés étant l'environnement logiciel et les dépendances (18,89%), le déploiement et le service des modèles (10,59%), ainsi que la création et l'entraînement des modèles (9%).

Cette revue critique examine l'apprentissage actif (active learning, AL) moderne en tant que problème d'allocation raisonnée de la supervision humaine plutôt que comme un simple catalogue d'heuristiques de requête, dans un contexte où la disponibilité de jeux de données annotés de haute qualité demeure un goulot d'étranglement coûteux pour l'IA. Les auteurs constatent que la diversification méthodologique du domaine (uncertainty sampling, query-by-committee, expected error reduction, approches bayésiennes, core-set, sélection adversariale, stratégies sensibles au coût et au shift) s'est accompagnée d'une fragmentation des cadres d'évaluation à travers les granularités de supervision et les domaines d'application, rendant les gains rapportés sensibles aux graines aléatoires, aux budgets, à la composition des lots et au déséquilibre des classes. Plutôt que de proposer une nouvelle méthode algorithmique, l'article développe une taxonomie à quatre axes — logique d'acquisition, granularité de supervision, régime opérationnel et réalisme de l'évaluation — et articule cette synthèse autour du concept d'IA digne de confiance, où les politiques de requête déterminent quelles parties de la distribution des données reçoivent l'attention, l'expertise et la vérification humaines. La contribution est ainsi explicitement intégrative et analytique, complétant les revues antérieures centrées sur les principes classiques ou les architectures d'AL profond par une lecture orientée fiabilité, robustesse, équité, transparence, supervision humaine, sécurité et redevabilité.


## Quote


We identify 133 distinctive challenge topics in ML asset management, which we subsequently group into 16 macro-topics... The most frequently discussed macro-topics are software environment and dependency (18.89%), model deployment and serving (10.59%), and model creation and training (9%).

There are numerous challenges to such learning due to data properties (e.g., imbalanced or non-identically distributed data at different clients), privacy (embodied in various attacks), hardware heterogeneity, etc.

a good example are Gaussian processes, where aML-approaches (e.g., standard kernel machines) struggle on function extrapolation problems which are trivial for human learners


## Conclusion


Environmental management (Ĉ06) is the most prevalent macro-topic across all discussion forums, reinforcing that software environment and dependency management are the primary macro-topics in ML asset management. The distribution of macro-topics differs significantly between forums (repository-specific, Stack Overflow, tool-specific), though the practical effect size (Cramér's V between 0.132 and 0.177) is weak, meaning each forum has a unique but not drastically distinct pattern of discussion. ML practitioners should adapt their discussions to align with the distinct characteristics and preferences of each forum's audience. The study provides a comprehensive landscape of prevalent challenges and solutions in ML asset management using a mixed-method approach with BERTopic, identifying key concerns like software environment/dependency management and model training/deployment. The tools studied accommodate a wide spectrum of ML models, from statistical models to deep neural networks, making the insights valuable to a diverse audience. Problem inquiries are more prevalent than knowledge inquiries in ML asset management, aligning with findings in the service mesh domain but diverging from general software engineering domain trends. 16 macro-topics share the same names for both challenges and solutions, indicating a significant link between challenges encountered and solutions applied in asset management. Four promising research directions are proposed: (1) focusing on issues in the most prevalent macro-topics, (2) analyzing dynamics of problem vs. knowledge inquiries, (3) studying the challenge-solution overlap over time, and (4) exploring associations between foundation model (FM) types and challenge topics, particularly regarding the trend toward local deployment in FMOps.


## Raw_Functional_Validation


nsistency problems in the model.

nsistency problems in the model.


## Raw_A._Data_Set_Evolution_And_Distribution_Of_Objects


The above observations suggest two interesting learning problems that depend on the number of available training samples N.


## Resultats


Dans le cadre de la RQ3, les auteurs comparent les discussions relatives à la gestion des assets de machine learning sur trois catégories de forums de développeurs : Stack Overflow, les forums spécifiques à des dépôts (repository-specific) et les forums spécifiques à des outils (tool-specific). L'analyse repose sur un corpus de 15 065 posts de type question-réponse, préalablement classifiés selon deux types d'inquiry (problem et knowledge) puis regroupés en macro-topics via une extraction de topics par BERTopic suivie d'un regroupement manuel. La comparaison est menée en trois temps : un examen des métriques générales de prévalence sur l'ensemble des forums, une analyse différenciée selon le type d'inquiry propre à chaque forum, puis une comparaison des macro-topics entre forums. Cette démarche progressive permet de mettre en évidence les points communs et les spécificités de chaque plateforme dans le traitement des enjeux liés à la gestion des assets ML.


## Raw_Large_Language_Models


Significant technical challenges exist in deploying large language models for real-world assistive applications. Traditional implementations of MLLMs often depend on cloud services and require high computational power. This dependence can lead to issues such as reliance on network connectivity, latency in responses, and concerns regarding privacy. To overcome these limitations, it is important to adopt an intelligent approach that balances performance with computational efficiency. Isaac et al. [32] developed a framework for optimizing resources by dynamically assigning queries to different models based on a cost-performance analysis. This system uses the Win Prediction Model, which finds the probability of one LLM dominating another less capable model for a particular query asked by the user.


## Discussion


Les résultats conceptuels de ce chapitre s'inscrivent dans la continuité directe des travaux fondateurs de Sculley et al. [1] sur la dette technique cachée des systèmes de machine learning, en insistant sur le fait que la complexité du déploiement dépasse largement l'entraînement du modèle lui-même pour englober l'ensemble de l'écosystème opérationnel qui l'entoure. L'implication pratique majeure pour les équipes MLOps est que la réussite d'un déploiement doit être évaluée à l'aune de quatre exigences conjointes — reproductibilité, scalabilité, observabilité et sécurité — plutôt qu'à la seule performance prédictive du modèle. La comparaison implicite entre paradigmes de déploiement (on-premise, cloud, edge, hybride) offre un cadre décisionnel utile mais nécessairement générique, dont l'application concrète requiert une adaptation aux contraintes spécifiques de chaque organisation. La principale limite de ce chapitre demeure son caractère non empirique, qui ne permet pas de quantifier statistiquement les bénéfices comparés des différentes architectures ou stratégies de déploiement décrites, et son ancrage sur une unique étude de cas conceptuelle (fraude en ligne) qui restreint la portée de généralisation des enseignements à d'autres domaines applicatifs.


## Raw_Introduction


Reproducibility is a critical challenge in artificial intelligence (AI) and machine learning (ML) research, essential for ensuring the reliability and trustworthiness of published findings [1] [2]. Inconsistent replication of results across implementations or codebases can hinder scientific progress and undermine confidence in research outcomes [3]. Studies reveal that a significant portion of published AI research suffers from reproducibility issues, with substantial discrepancies between the methodology described in papers and the codebases provided [4]. As experiments and data processing in ML become more complex, even minor discrepancies in code or parameter settings can lead to substantial deviations in results, making verification both difficult and time-consuming [5].


## Raw_Research_Challenges


The problem is divided into the following research challenges.

The problem is divided into the following research challenges.