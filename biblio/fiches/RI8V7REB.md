# MLOps for Machine Learning Model Lifecycle Automation - A Systematic Literature Review



## Resume


MLOps for Machine Learning Model Lifecycle Automation - A Systematic Literature Review

While research on techniques for developing Machine Learning models is well established, methods for automating their deployment remain relatively new. Building upon existing knowledge from DevOps, the discipline of MLOps has emerged to support techniques categorized into Experimentation, Deployment, and Monitoring, creating pipelines that automate tasks and allow better integration of the development environment with the production one. The Experimentation category encompasses activities such as data preparation and model development, the deployment category addresses the challenges of publishing the model in the productive environment, and the monitoring stage covers the needs to monitor and ensure quality throughout the entire lifecycle of Machine Learning models. This publication describes a systematic literature review from 131 papers in the scientific databases Elsevier Scopus, ACM Digital Library, IEEE Xplore, MDPI, Springer, and Google Scholar in peerreviewed publications relat

MLOps Mastery: Streamlining Machine Learning Lifecycle Management

Introduction to MLOps

MLHOps: Machine Learning for Healthcare Operations

Adaptive Federated Data Science & MLOps Architecture: A Comprehensive Framework for Distributed Machine Learning Systems

Advancing the Machine Learning Workflow: A Comprehensive Analysis of Auto Machine Learning (Auto-Ml) Techniques and Future Investigations


## Raw_Mlops


MLOps (Machine Learning Operation) aims to streamline the ML model development and reduce the AI application maintenance cost. Many MLOps systems have been proposed for both data-centric AI and model-centric AI [39]. From a data-centric view, labeling tools (e.g., labelme [41]), data cleaning tools (e.g., ActiveClean [26]), data drift monitors and many others, can all be regarded as MLOps systems. From a model-centric view, there are model store systems [48], model continuous integration [54,38] tools, training platforms [24], and deployment platforms [8], etc. Different from these systems, ALaaS is designed specifically for executing human-involved AL tasks more efficiently.

MLOps (Machine Learning Operation) aims to streamline the ML model development and reduce the AI application maintenance cost. Many MLOps systems have been proposed for both data-centric AI and model-centric AI [39]. From a data-centric view, labeling tools (e.g., labelme [41]), data cleaning tools (e.g., ActiveClean [26]), data drift monitors and many others, can all be regarded as MLOps systems. From a model-centric view, there are model store systems [48], model continuous integration [54,38] tools, training platforms [24], and deployment platforms [8], etc. Different from these systems, ALaaS is designed specifically for executing human-involved AL tasks more efficiently.

Although MLOps is a relatively new field, important work and progress have been made. While some researchers focus on properly defining MLOps and providing an overview of its concepts and best practices [16,30,32], others investigate the challenges faced in ML systems operationalization. Tamburri highlights in [31] the limited attention given to MLOps within academia and the lack of data engineering skills in academia as well as in industry. Renggli et al. [25] and Granlund et al. [7] extend on this and show that one massive problem in MLOps is data management. This is mostly due to the strong dependency between model performance and data quality. The cloud architecture center of Google proposes in [2] how to automate ML workflows. They classify MLOps into three different levels: MLOps Level 0 that refers to classical ML pipelines with no CI, no CD and manually operated workflows totally disconnected from the ML system, MLOps Level 1 in which data validation, model validation, continuo

Although MLOps is a relatively new field, important work and progress have been made. While some researchers focus on properly defining MLOps and providing an overview of its concepts and best practices [16,30,32], others investigate the challenges faced in ML systems operationalization. Tamburri highlights in [31] the limited attention given to MLOps within academia and the lack of data engineering skills in academia as well as in industry. Renggli et al. [25] and Granlund et al. [7] extend on this and show that one massive problem in MLOps is data management. This is mostly due to the strong dependency between model performance and data quality. The cloud architecture center of Google proposes in [2] how to automate ML workflows. They classify MLOps into three different levels: MLOps Level 0 that refers to classical ML pipelines with no CI, no CD and manually operated workflows totally disconnected from the ML system, MLOps Level 1 in which data validation, model validation, continuo


## Raw_Automl_And_Meta-Learning


While it is clear that AutoML can be combined with MLOps to enable high level automation in the ML development lifecycle [2,30], exploring the output of this combination for meta-learning seems not to be investigated. The information acquired during the continuous monitoring stages appears not to be widely researched in combination with AutoML or meta-learning.

While it is clear that AutoML can be combined with MLOps to enable high level automation in the ML development lifecycle [2,30], exploring the output of this combination for meta-learning seems not to be investigated. The information acquired during the continuous monitoring stages appears not to be widely researched in combination with AutoML or meta-learning.


## Quote


MLOps leverage automated experiment tracking, hyperparameter tuning, and continuous integration, enhancing workflow efficiency, reliability, reproducibility, and scalability

Through automation of ML lifecycle stages from data preprocessing and model training to deployment and monitoring, organization can boost collaboration, increate frequency of deployment and at the same time, improve the quality and reliability of its ML models.

L'intégration de la modélisation ontologique des métadonnées avec l'outillage MLOps automatisé permet de créer des identités numériques vérifiables pour les modèles d'IA et les jeux de données


## Insight


methodology: Le framework MLOps proposé, structuré selon la méthodologie CRISP-ML(Q), automatise l'intégralité du cycle de vie du modèle de deep learning pour la prédiction de crises d'épilepsie, de la préparation des données EEG jusqu'au déploiement et à la surveillance en production.


## Discussion


Les auteurs soulignent que l'intégration de la modélisation ontologique des métadonnées avec l'outillage MLOps automatisé constitue une approche standardisée et machine-interprétable répondant à la demande croissante de transparence et de responsabilité dans le cycle de vie des modèles d'IA en santé. Cette démarche s'inscrit dans une perspective de conformité réglementaire et vise à faciliter l'adoption clinique de l'IA en renforçant la confiance des parties prenantes.

La conclusion de cet article de synthèse technique souligne que l'écosystème managé de Google Cloud Platform (Vertex AI, Dataflow, BigQuery, Cloud Run) permet de couvrir l'intégralité du cycle de vie des systèmes de machine learning en production, du déploiement initial à la surveillance continue et au réentraînement automatique. Les auteurs insistent sur le fait que la détection automatisée du data drift et du concept drift, couplée à des pipelines de réentraînement déclenchés par des signaux de dérive ou des seuils de performance, permet de corriger la dégradation des modèles avant qu'elle n'affecte significativement l'activité métier, notamment via des mécanismes de validation humaine pour les secteurs réglementés. La sécurité (mTLS, VPC Service Controls, chiffrement) et l'optimisation des coûts (autoscaling intelligent) sont présentées comme des composantes indissociables de la viabilité économique de ces architectures. Une étude de cas industrielle appliquée au pronostic de durée de vie d'huile moteur pour véhicules connectés illustre concrètement ces bénéfices, avec des gains mesurés en réduction des pannes, des coûts de maintenance et des interventions inutiles. Les auteurs concluent que cette approche end-to-end du MLOps facilite l'adoption de solutions d'IA fiables et gérables dans des secteurs variés tels que l'automobile, la finance, la santé et le commerce de détail.