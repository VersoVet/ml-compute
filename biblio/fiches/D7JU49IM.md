# Empirical Analysis on CI/CD Pipeline Evolution in Machine Learning Projects



## Resume


Empirical Analysis on CI/CD Pipeline Evolution in Machine Learning Projects

The Machine Learning Pipeline

A Review on Continuous Integration and Continuous Deployment (CI/CD) for Machine Learning

Production Machine Learning Pipelines

Intelligent CI/CD Pipeline Optimization Using Machine Learning-Based DevOps Automation

The rapid evolution of software development practices necessitates sophisticated approaches to Continuous Integration and Continuous Deployment (CI/CD) pipeline optimization. This research article presents a comprehensive framework for intelligent CI/CD pipeline optimization leveraging machine learning (ML) techniques within DevOps automation. We propose an integrated architecture that employs predictive analytics, reinforcement learning, and anomaly detection algorithms to dynamically optimize various pipeline stages, including build, test, deployment, and monitoring. Our framework addresses critical challenges such as resource allocation inefficiencies, prolonged build times, and error detection in dynamic CI/CD environments. Through empirical evaluation on three distinct software projects, we demonstrate significant improvements in deployment frequency (up to 40% increase), reduction in build failures (up to 35% decrease), and optimization of resource utilization (up to 30% improvem

A Tour Through the Deep Learning Pipeline

Deep Learning Pipeline

Figure 1: Machine learning pipeline.

A Lightweight Machine Learning Pipeline for LiDAR-simulation

Design and Optimization of End-To-End Artificial Intelligence and Machine Learning Pipelines in CI/CD-Enabled Cloud Infrastructures

This quantitative study examined the design and optimization of end-to-end artificial intelligence and machine learning (AI/ML) pipelines deployed in CI/CD-enabled cloud infrastructures by evaluating measurable relationships between pipeline engineering maturity and operational outcomes. A total of 214 valid responses from AI/ML, DevOps/Mops, and cloud engineering professionals were analyzed across technology, finance, healthcare, manufacturing, and logistics sectors. Descriptive results showed high maturity in component separation (M = 4.12, SD = 0.63), schema validation (M = 4.18, SD = 0.54), and automated test coverage (M = 4.05, SD = 0.58), while greater variability was observed in dependency complexity (M = 3.41, SD = 0.72) and drift detection (M = 3.78, SD = 0.75). Operational indicators revealed an average training runtime of 142.6 minutes (SD = 38.4), GPU utilization of 81.7% (SD = 6.8), scaling efficiency of 78.3% (SD = 9.5), and inference latency of 84.2 MS (SD = 15.6). Reliability analysis confirmed strong internal consistency across constructs, with Cronbach’s alpha values ranging from 0.83 to 0.91. Regression results indicated that modularity, automation depth, and validation effectiveness significantly reduced pipeline runtime (R² = 0.528), while monitoring readiness, test coverage, and gate pass rate significantly reduced change failure rate (R² = 0.496). Autoscaling responsiveness, caching maturity, and serving optimization significantly improved tail latency stability (R² = 0.551). Cost models showed scaling efficiency and GPU utilization significantly reduced training cost per run (R² = 0.467), while caching maturity reduced inference cost per 1,000 predictions (R² = 0.419). Overall, the findings demonstrated that measurable pipeline optimization outcomes were strongly associated with architectural modularity, CI/CD automation depth, validation rigor, and observability maturity in cloud-native AI/ML delivery systems.

Figure 1: The machine learning pipeline.


## Synthese


Cet article s'appuie sur une méthodologie mixte combinant codage qualitatif manuel d'un échantillon de commits et fouille automatisée de patterns à grande échelle, structurée autour de quatre questions de recherche, afin d'examiner l'évolution des pipelines CI/CD dans les projets de machine learning. L'analyse porte sur un corpus de 508 commits pour l'étude qualitative approfondie, complétée par une analyse de patterns de changement sur 15 634 commits. Les résultats indiquent que 61,8% des commits examinés modifient la politique de build, avec des changements liés à la performance et à la maintenabilité nettement moins fréquents que dans les projets open-source généralistes. L'étude met en évidence des mauvaises pratiques récurrentes, telles que l'inclusion directe de dépendances, l'absence de framework de test standardisé, l'usage de paramètres obsolètes et la dépendance à un langage de build générique, entraînant des modifications superflues des configurations CI/CD.

Cet article s'appuie sur une méthodologie mixte combinant codage qualitatif manuel d'un échantillon de commits et fouille automatisée de patterns à grande échelle, structurée autour de quatre questions de recherche, afin d'examiner l'évolution des pipelines CI/CD dans les projets de machine learning. L'analyse porte sur un corpus de 508 commits pour l'étude qualitative approfondie, complétée par une analyse de patterns de changement sur 15 634 commits. Les résultats indiquent que 61,8% des commits examinés modifient la politique de build, avec des changements liés à la performance et à la maintenabilité nettement moins fréquents que dans les projets open-source généralistes. L'étude met en évidence des mauvaises pratiques récurrentes, telles que l'inclusion directe de dépendances, l'absence de framework de test standardisé, l'usage de paramètres obsolètes et la dépendance à un langage de build générique, entraînant des modifications superflues des configurations CI/CD. Cette étude empirique constitue la première analyse de la co-évolution entre les configurations CI/CD et le code des projets d'apprentissage automatique (ML), combinant un codage qualitatif manuel d'un échantillon de commits avec une fouille de motifs à grande échelle et une analyse de l'expertise des développeurs. Les résultats montrent que 61,8% des commits modifient la politique de build, avec des changements liés à la performance et à la maintenabilité nettement moins fréquents que dans les projets open-source généraux. L'analyse a également révélé plusieurs mauvaises pratiques propres aux développeurs ML, telles que la gestion directe des dépendances dans les fichiers CI/CD, l'usage de paramètres dépréciés et l'absence de frameworks de test standardisés. Enfin, la maintenance des pipelines CI/CD apparaît principalement assurée par des développeurs expérimentés, ce qui suggère une connaissance limitée de ces pratiques au sein de la communauté ML dans son ensemble, et ouvre la voie à des recherches futures sur l'automatisation de l'intégration et de la synchronisation des pipelines CI/CD pour les projets ML.


## Methodologie


Cet article s'appuie sur une méthodologie mixte combinant codage qualitatif manuel d'un échantillon de commits et fouille automatisée de patterns à grande échelle, structurée autour de quatre questions de recherche, afin d'examiner l'évolution des pipelines CI/CD dans les projets de machine learning. L'analyse porte sur un corpus de 508 commits pour l'étude qualitative approfondie, complétée par une analyse de patterns de changement sur 15 634 commits. Les résultats indiquent que 61,8% des commits examinés modifient la politique de build, avec des changements liés à la performance et à la maintenabilité nettement moins fréquents que dans les projets open-source généralistes. L'étude met en évidence des mauvaises pratiques récurrentes, telles que l'inclusion directe de dépendances, l'absence de framework de test standardisé, l'usage de paramètres obsolètes et la dépendance à un langage de build générique, entraînant des modifications superflues des configurations CI/CD.


## Raw_Introduction


emanagement tasks in CI/CD pipelines.

CI/CD pipelines are widely used in modern software development because they enable the rapid delivery of software by automating many stages of the software development lifecycle [1]. However, managing CI/CD pipeline failures remains a costly challenge. CI/CD pipelines are dynamic and frequently updated [1]. Therefore, pipeline resilience patterns, such as retries and circuit breakers [2], cannot automatically detect and respond to all types of failures. In many cases, on-call engineers, who are responsible for monitoring and responding to the CI/CD pipeline, must manually identify root causes and resolve failures [3]- [7].


## Raw_Review_Of_Data_Sources


nced AI models was facilitated by a CI/CD pipeline, allowing for continuous monitoring and real-time feedback throughout the testing and development processes.


## Discussion


Cette étude empirique constitue la première analyse de la co-évolution entre les configurations CI/CD et le code des projets d'apprentissage automatique (ML), combinant un codage qualitatif manuel d'un échantillon de commits avec une fouille de motifs à grande échelle et une analyse de l'expertise des développeurs. Les résultats montrent que 61,8% des commits modifient la politique de build, avec des changements liés à la performance et à la maintenabilité nettement moins fréquents que dans les projets open-source généraux. L'analyse a également révélé plusieurs mauvaises pratiques propres aux développeurs ML, telles que la gestion directe des dépendances dans les fichiers CI/CD, l'usage de paramètres dépréciés et l'absence de frameworks de test standardisés. Enfin, la maintenance des pipelines CI/CD apparaît principalement assurée par des développeurs expérimentés, ce qui suggère une connaissance limitée de ces pratiques au sein de la communauté ML dans son ensemble, et ouvre la voie à des recherches futures sur l'automatisation de l'intégration et de la synchronisation des pipelines CI/CD pour les projets ML.


## Raw_Related_Work


With the rise of AI techniques in software engineering, CI/CD pipelines have increasingly adopted machine learning (ML), deep learning (DL), and LLMs to improve efficiency, reliability, and fault tolerance [19]. In this section, we review prior work from three perspectives: traditional AI methods in CI/CD pipelines, log anomaly detection, and the emerging application of LLMs for failure detection and remediation.

With the rise of AI techniques in software engineering, CI/CD pipelines have increasingly adopted machine learning (ML), deep learning (DL), and LLMs to improve efficiency, reliability, and fault tolerance [19]. In this section, we review prior work from three perspectives: traditional AI methods in CI/CD pipelines, log anomaly detection, and the emerging application of LLMs for failure detection and remediation.


## Conclusion


Le CI/CD constitue une solution holistique aux problèmes rencontrés lors du développement et du déploiement de modèles de machine learning L'automatisation des étapes du cycle de vie ML (prétraitement des données, entraînement des modèles, déploiement, monitoring) permet d'accroître la collaboration, la fréquence de déploiement, ainsi que la qualité et la fiabilité des modèles ML Les meilleures pratiques dans ce domaine comprennent les pipelines de données automatisés, la conteneurisation et le versioning, l'intégration continue et les tests, l'entraînement et l'évaluation automatisés des modèles, le déploiement continu et le monitoring, la collaboration et la documentation, ainsi que la sécurité et la gouvernance Le CI/CD sera un outil essentiel pour la conception et la gestion des modèles ML à mesure que de nouvelles approches émergent en informatique


## Quote


We employed a combination of static and dynamic analysis tools to map the relationships between commits, builds, and deployments in the CI/CD pipeline.

We employed a combination of static and dynamic analysis tools to map the relationships between commits, builds, and deployments in the CI/CD pipeline.