# Optimizing Large-Scale ML Training using Cloud-based Distributed Computing



## Resume


Optimizing Large-Scale ML Training using Cloud-based Distributed Computing

Accelerated Cloud for Artificial Intelligence (ACAI)

Training an effective Machine learning (ML) model is an iterative process that requires effort in multiple dimensions. Vertically, a single pipeline typically includes an initial ETL (Extract, Transform, Load) of raw datasets, a model training stage, and an evaluation stage where the practitioners obtain statistics of the model performance. Horizontally, many such pipelines may be required to find the best model within a search space of model configurations. Many practitioners resort to maintaining logs manually and writing simple glue code to automate the workflow. However, carrying out this process on the cloud is not a trivial task in terms of resource provisioning, data management, and bookkeeping of job histories to make sure the results are reproducible. We propose an end-to-end cloud-based machine learning platform, Accelerated Cloud for AI (ACAI), to help improve the productivity of ML practitioners. ACAI achieves this goal by enabling cloud-based storage of indexed, labeled, a

Cloud-Native Machine Learning Models for Intelligent Workload Orchestration in ERP Systems

COMET: A Comprehensive Cluster Design Methodology for Distributed Deep Learning Training

Modern Deep Learning (DL) models have grown to sizes requiring massive clusters of specialized, high-end nodes to train. Designing such clusters to maximize both performance and utilization--to amortize their steep cost--is a challenging task requiring careful balance of compute, memory, and network resources. Moreover, a plethora of each model's tuning knobs drastically affect the performance, with optimal values often depending on the underlying cluster's characteristics, which necessitates a complex cluster-workload co-design process. To facilitate the design space exploration of such massive DL training clusters, we introduce COMET, a holistic cluster design methodology and workflow to jointly study the impact of parallelization strategies and key cluster resource provisioning on the performance of distributed DL training. We develop a step-by-step process to establish a reusable and flexible methodology, and demonstrate its application with case studies of training large models on

Evaluating Large Language Models Trained on Code

Towards Efficient Synchronous Federated Training: A Survey on System Optimization Strategies

The increasing demand for privacy-preserving collaborative learning has given rise to a new computing paradigm called federated learning (FL), in which clients collaboratively train a machine learning (ML) model without revealing their private training data. Given an acceptable level of privacy guarantee, the goal of FL is to minimize the time-to-accuracy of model training. Compared with distributed ML in data centers, there are four distinct challenges to achieving short time-to-accuracy in FL training, namely the lack of information for optimization, the tradeoff between statistical and system utility, client heterogeneity, and large configuration space. In this paper, we survey recent works in addressing these challenges and present them following a typical training workflow through three phases: client selection, configuration, and reporting. We also review system works including measurement studies and benchmarking tools that aim to support FL developers.

Model Training Infrastructure


## Conclusion


L'amélioration de l'infrastructure cloud pour l'entraînement ML à grande échelle nécessite une combinaison d'amélioration des performances, de méthodes soucieuses des coûts, et d'allocation intelligente des ressources Le choix de types d'instances appropriés (GPU ou TPU), l'utilisation de services managés comme AWS SageMaker ou Azure Machine Learning, et l'optimisation des stratégies d'auto-scaling sont essentiels pour équilibrer performance et coût L'étude de cas Dask sur AWS EMR démontre concrètement que les charges de travail ML distribuées peuvent être optimisées pour réduire significativement temps et coût tout en maintenant, voire améliorant, la précision du modèle Le futur de l'entraînement ML basé sur le cloud impliquera davantage de spécialisation matérielle (AWS Inferentia, NVIDIA H100, TPUs Google), d'automatisation via l'analyse prédictive pour l'allocation dynamique des ressources, d'entraînement ML serverless, et de systèmes d'apprentissage fédéré préservant la confidentialité


## Synthese


L'objectif principal de cet article est d'investiguer les meilleures façons de concevoir des environnements d'entraînement de machine learning cloud-natifs sur Azure, GCP et AWS, en s'appuyant sur des systèmes de calcul distribué tels qu'Apache Spark, Dask et Ray pour gérer de grandes quantités de données et accélérer les temps d'entraînement. Ce travail est motivé par la tension croissante, dans les organisations déployant du ML à grande échelle, entre le besoin de puissance de calcul et les contraintes budgétaires imposées par les architectures cloud. Les auteurs cherchent spécifiquement à démontrer, via l'utilisation d'instances spot, d'auto-scaling et de stratégies de stockage optimisées, qu'il est possible de concilier performance de calcul et maîtrise des coûts, hypothèse qu'ils testent concrètement à travers une étude de cas de détection de fraude financière utilisant Dask sur AWS EMR.

Cet article, publié en 2022 dans l'International Journal of Artificial Intelligence Data Science and Machine Learning, se présente comme un article de revue combiné à une étude de cas technique et investigue comment concevoir et optimiser des environnements d'entraînement de machine learning à grande échelle natifs du cloud (Azure, GCP, AWS) en s'appuyant sur des systèmes de calcul distribué (Apache Spark, Dask, Ray) tout en maîtrisant les coûts d'infrastructure. L'objectif est de démontrer, à travers une étude de cas concrète, comment les instances spot, l'auto-scaling et le stockage optimisé permettent d'équilibrer capacité de calcul et contraintes budgétaires dans des pipelines ML distribués. La méthode repose sur la description détaillée de la migration de l'entraînement d'un modèle de détection de fraude financière, chez une organisation de services financiers non nommée, d'une instance unique volumineuse vers un cluster Dask distribué à 10 nœuds sur AWS EMR, utilisant des instances EC2 R5.4xlarge pour les workers Dask (choisies pour leur ratio mémoire/cœur optimal), un stockage des données sur Amazon S3 via EMRFS, une ingestion par AWS Kinesis, un traitement par Dask DataFrame et Dask-ML (régression logistique et XGBoost), et une inférence en temps réel via AWS SageMaker. Les résultats principaux montrent une réduction du temps d'entraînement de 9 heures à moins de 2 heures, soit une diminution de 80%, ainsi qu'une réduction de 65% des coûts de calcul grâce à l'utilisation d'instances EC2 Spot par rapport aux instances On-Demand. Ce gain de rapidité a permis un réentraînement plus fréquent du modèle, ce qui a amélioré la détection de fraude de 15% par rapport à un traitement par lots classique, tandis que l'inférence en temps réel via SageMaker permet de bloquer des transactions suspectes en quelques millisecondes. Les auteurs soulignent également que les instances Spot peuvent, de manière générale, réduire les coûts de calcul jusqu'à 90% pour les charges de travail tolérantes aux pannes, ce qui constitue un argument fort en faveur de leur adoption dans les architectures ML distribuées. L'article ne rapporte cependant aucune donnée statistique formelle (pas d'intervalles de confiance, ni de valeurs p), les résultats chiffrés provenant d'une étude de cas unique et non d'une expérimentation contrôlée reproductible. Les conclusions insistent sur la nécessité de combiner performance, méthodes soucieuses des coûts et allocation intelligente des ressources, notamment via le choix d'instances appropriées (GPU/TPU), l'usage de services managés (SageMaker, Azure ML) et l'optimisation des stratégies d'auto-scaling. Sur le plan des implications pratiques, l'article propose des recommandations concrètes pour les architectes cloud, data scientists et ingénieurs ML souhaitant construire des pipelines d'entraînement ML scalables et économiquement viables. Sa principale limite méthodologique réside dans le caractère non contrôlé et non répliqué de l'étude de cas, qui ne permet pas de généraliser statistiquement les gains observés (80% de réduction de temps, 65% de réduction de coûts, 15% d'amélioration de détection) à d'autres contextes ou charges de travail.

L'opérationnalisation des modèles de machine learning demeure l'un des principaux obstacles à leur adoption industrielle, une part importante des initiatives de data science ne parvenant jamais en production en raison de lacunes d'infrastructure, de défis organisationnels et de la complexité du maintien de la performance des modèles dans le temps. Au-delà du développement algorithmique, le déploiement de systèmes de ML implique de gérer la configuration, les dépendances aux données, l'infrastructure de service des modèles, ainsi qu'une surveillance continue permettant de détecter les défaillances en environnement de production. La performance des modèles se dégrade typiquement avec le temps sous l'effet de changements dans le comportement des utilisateurs, de l'usure de capteurs ou de fluctuations de marché, ce qui impose une supervision constante, un réentraînement automatisé et une observabilité opérationnelle pour maintenir une performance stable dans un environnement dynamique. Google Cloud Platform propose un ensemble de services managés (Vertex AI, Cloud Run, Cloud Functions, BigQuery, Dataflow, Cloud Logging) qui, combinés, constituent un écosystème MLOps complet couvrant le déploiement, la surveillance, le réentraînement et la gouvernance des modèles de bout en bout. Cet article présente une architecture à l'échelle de la production pour le déploiement de modèles ML sur GCP, ainsi que les pratiques d'intégration et de livraison continues, les stratégies de surveillance automatisée et les bonnes pratiques d'observabilité et de gestion du cycle de vie du ML.


## Raw_Prior_Work_On_Distributed_Dl_Training


DL training accelerator design. A vast body of prior work focuses on optimizing the individual accelerator node (GPU or custom accelerator) [8], [9], [29], [33], [51], [52], [63]. However, node design in isolation does not capture clusterscale effects during distributed training and can lead to resource imbalance and cluster under-utilization. Maximizing clusterwide performance and utilization requires a holistic design approach that jointly considers the impact of compute, network, memory, and workload parallelization strategy. [64], [69]. Memory system impact on training. Memory system design and optimizations play a crucial role in the overall performance and efficiency of a distributed training cluster, as well as the cluster size required to train a given large model. Prior works such as Checkmate [24], ZeRO-DP [53], ZeRO-Offload [59], and ZeRO-Infinity [54] focus on reducing the per-node memory footprint required to train large DL models.

DL training accelerator design. A vast body of prior work focuses on optimizing the individual accelerator node (GPU or custom accelerator) [8], [9], [29], [33], [51], [52], [63]. However, node design in isolation does not capture clusterscale effects during distributed training and can lead to resource imbalance and cluster under-utilization. Maximizing clusterwide performance and utilization requires a holistic design approach that jointly considers the impact of compute, network, memory, and workload parallelization strategy. [64], [69]. Memory system impact on training. Memory system design and optimizations play a crucial role in the overall performance and efficiency of a distributed training cluster, as well as the cluster size required to train a given large model. Prior works such as Checkmate [24], ZeRO-DP [53], ZeRO-Offload [59], and ZeRO-Infinity [54] focus on reducing the per-node memory footprint required to train large DL models.

ms to fill that gap, facilitating rapid iterations of algorithm/hardware co-design for large-scale DL training.

ms to fill that gap, facilitating rapid iterations of algorithm/hardware co-design for large-scale DL training.


## Raw_Related_Work_A._Automatic_Image_Annotation


and large-scale image datasets for training process.


## Discussion


Les auteurs interprètent ces résultats comme la preuve que l'optimisation des architectures ML cloud-natives ne requiert pas de compromis strict entre performance, coût et précision, mais peut au contraire produire des gains simultanés sur ces trois dimensions grâce à une combinaison judicieuse de calcul distribué, d'instances spot, d'auto-scaling et de services managés comme AWS SageMaker ou Azure Machine Learning. Cette position s'inscrit dans la littérature existante sur l'optimisation cloud pour le ML, en insistant particulièrement sur l'articulation entre frameworks de calcul distribué (Spark, Dask, Ray) et stratégies de gestion des coûts (instances spot, auto-scaling), un axe moins souvent traité de manière intégrée dans les travaux antérieurs centrés soit sur la performance pure, soit sur la seule réduction des coûts. Sur le plan pratique, l'article propose des recommandations concrètes et actionnables pour les architectes cloud, data scientists et ingénieurs ML souhaitant construire des pipelines d'entraînement ML scalables et économiquement viables, notamment via le choix d'instances appropriées (GPU/TPU) et l'usage de services managés. La principale limite de cette discussion réside dans le fait que la généralisation des gains observés (80%, 65%, 15%, jusqu'à 90%) repose sur une seule étude de cas non contrôlée, sans réplication ni validation statistique, ce qui invite à une interprétation prudente de la portée de ces résultats pour d'autres contextes ou secteurs d'activité que la détection de fraude financière.


## Quote


This is achieved by implementing a training strategy that prioritizes a highly varied multi-modal training set over volume of data.

L'étude de cas Dask sur AWS EMR démontre concrètement que les charges de travail ML distribuées peuvent être optimisées pour réduire significativement temps et coût tout en maintenant, voire améliorant, la précision du modèle

Four distinct challenges to achieving short time-to-accuracy in FL training compared with distributed ML in data centers: lack of information for optimization, tradeoff between statistical and system utility, client heterogeneity, and large configuration space

the training data quality and quantity accumulate over an iterative data-centric workflow. When the training set becomes considerable in size, certain model-centric concepts, such as AutoML or nnUNet, can be employed to further improve performance.


## Raw_Challenges_In_Llms


• Computational resources and efficiency [93]: Training and running LLMs require enormous computational power, memory, and energy. Models with hundreds of billions of parameters can only be trained on large GPU clusters with optimized distributed training frameworks. Even inference for large-scale deployment can be costly, motivating research into model compression, quantization, and parameter-efficient fine-tuning strategies like LoRA or adapters.

• Computational resources and efficiency [93]: Training and running LLMs require enormous computational power, memory, and energy. Models with hundreds of billions of parameters can only be trained on large GPU clusters with optimized distributed training frameworks. Even inference for large-scale deployment can be costly, motivating research into model compression, quantization, and parameter-efficient fine-tuning strategies like LoRA or adapters.


## Insight


novelty: L'article se distingue par sa focalisation pratique sur l'articulation entre calcul distribué (Dask, Spark, Ray), instances spot et auto-scaling pour optimiser conjointement performance et coût des pipelines ML cloud.
L'originalité de cet article réside dans son approche intégrative, qui ne se contente pas de présenter les technologies de calcul distribué (Apache Spark, Dask, Ray) de manière isolée, mais les articule explicitement avec des stratégies d'optimisation économique du cloud telles que les instances spot, l'auto-scaling et le choix judicieux des types de stockage. Cette approche transversale répond à un besoin concret des architectes cloud, data scientists et ingénieurs ML confrontés à l'arbitrage entre rapidité d'entraînement et maîtrise budgétaire, un enjeu de plus en plus critique à mesure que les volumes de données et la complexité des modèles augmentent. La contribution pratique principale est la démonstration, via l'étude de cas Dask/AWS EMR pour la détection de fraude, que ces optimisations ne sont pas mutuellement exclusives : il est possible de réduire simultanément le temps d'entraînement (80%), les coûts (65%) et d'améliorer la précision du modèle (15%), contredisant l'idée reçue d'un compromis strict entre coût et performance. Cette démonstration empirique, bien que limitée à un seul cas, constitue un argument de plaidoyer fort en faveur de l'adoption de ces architectures pour d'autres cas d'usage ML à grande échelle.


## Raw_Introduction


Optimizing a cluster for distributed DL training requires keen understanding of key model characteristics, training strategies, and hardware components. Maximizing efficiency not only requires carefully balancing the cluster's compute, memory, and network characteristics, but also adjusting the model's parallelization strategy to best suit those underlying hardware resources. Therefore, a holistic, end-to-end methodology is needed to analyze and understand the impact of different system components and training strategies on each cluster's DL training performance and efficiency.

Optimizing a cluster for distributed DL training requires keen understanding of key model characteristics, training strategies, and hardware components. Maximizing efficiency not only requires carefully balancing the cluster's compute, memory, and network characteristics, but also adjusting the model's parallelization strategy to best suit those underlying hardware resources. Therefore, a holistic, end-to-end methodology is needed to analyze and understand the impact of different system components and training strategies on each cluster's DL training performance and efficiency.


## Raw_A._Machine_Learning_Training_At_Facebook


ormancecost efficiency. Distributed Training System Overview. Ever-increasing sizes of deep learning recommendation models, particularly embedding tables, introduce significant system design challenges. This large memory capacity requirement, coupled with high throughput training performance demand, motivate atscale distributed training system solutions. Figure 4 gives an overview for the distributed training system used for deep learning recommendation models in Facebook's production environment on CPU servers.

ormancecost efficiency. Distributed Training System Overview. Ever-increasing sizes of deep learning recommendation models, particularly embedding tables, introduce significant system design challenges. This large memory capacity requirement, coupled with high throughput training performance demand, motivate atscale distributed training system solutions. Figure 4 gives an overview for the distributed training system used for deep learning recommendation models in Facebook's production environment on CPU servers.


## Methodologie


L'opérationnalisation des modèles de machine learning demeure l'un des principaux obstacles à leur adoption industrielle, une part importante des initiatives de data science ne parvenant jamais en production en raison de lacunes d'infrastructure, de défis organisationnels et de la complexité du maintien de la performance des modèles dans le temps. Au-delà du développement algorithmique, le déploiement de systèmes de ML implique de gérer la configuration, les dépendances aux données, l'infrastructure de service des modèles, ainsi qu'une surveillance continue permettant de détecter les défaillances en environnement de production. La performance des modèles se dégrade typiquement avec le temps sous l'effet de changements dans le comportement des utilisateurs, de l'usure de capteurs ou de fluctuations de marché, ce qui impose une supervision constante, un réentraînement automatisé et une observabilité opérationnelle pour maintenir une performance stable dans un environnement dynamique. Google Cloud Platform propose un ensemble de services managés (Vertex AI, Cloud Run, Cloud Functions, BigQuery, Dataflow, Cloud Logging) qui, combinés, constituent un écosystème MLOps complet couvrant le déploiement, la surveillance, le réentraînement et la gouvernance des modèles de bout en bout. Cet article présente une architecture à l'échelle de la production pour le déploiement de modèles ML sur GCP, ainsi que les pratiques d'intégration et de livraison continues, les stratégies de surveillance automatisée et les bonnes pratiques d'observabilité et de gestion du cycle de vie du ML.