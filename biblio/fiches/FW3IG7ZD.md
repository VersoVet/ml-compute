# Scalable transcriptomics analysis with Dask: applications in data science and machine learning.



## Resume


Scalable transcriptomics analysis with Dask: applications in data science and machine learning.

<h4>Background</h4>Gene expression studies are an important tool in biological and biomedical research. The signal carried in expression profiles helps derive signatures for the prediction, diagnosis and prognosis of different diseases. Data science and specifically machine learning have many applications in gene expression analysis. However, as the dimensionality of genomics datasets grows, scalable solutions become necessary.<h4>Methods</h4>In this paper we review the main steps and bottlenecks in machine learning pipelines, as well as the main concepts behind scalable data science including those of concurrent and parallel programming. We discuss the benefits of the Dask framework and how it can be integrated with the Python scientific environment to perform data analysis in computational biology and bioinformatics.<h4>Results</h4>This review illustrates the role of Dask for boosting data science applications in different case studies. Detailed documentation and code on these proced

Computational Strategies for Scalable Genomics Analysis.

The revolution in next-generation DNA sequencing technologies is leading to explosive data growth in genomics, posing a significant challenge to the computing infrastructure and software algorithms for genomics analysis. Various big data technologies have been explored to scale up/out current bioinformatics solutions to mine the big genomics data. In this review, we survey some of these exciting developments in the applications of parallel distributed computing and special hardware to genomics. We comment on the pros and cons of each strategy in the context of ease of development, robustness, scalability, and efficiency. Although this review is written for an audience from the genomics and bioinformatics fields, it may also be informative for the audience of computer science with interests in genomics applications.

Toward Training and Assessing Reproducible Data  Analysis in Data Science Education

Deep Learning and Data Labeling for Medical Applications

System Design for AI Engineering: Adaptive Architectures for Real-World Scalable AI Applications

Applications of Machine Learning and Deep Learning Models in Brain Imaging Analysis


## Insight


scalability: Dask clone les API des bibliothèques scientifiques Python couramment utilisées, ce qui facilite une adoption rapide et permet un calcul multi-cœur et hors mémoire (out-of-core) pour l'analyse de données transcriptomiques à grande échelle.

methodology: Le protocole expérimental compare Dask et SPE sur deux cas d'usage transcriptomiques (prédiction de phénotype à partir de données bulk et prétraitement de données single-cell RNA-seq), avec un code source intégralement publié pour assurer la reproductibilité des résultats.

methodology: Les auteurs comparent les frameworks Dask et SPE sur un pipeline ML de bout en bout pour la prédiction de phénotype à partir de données transcriptomiques bulk (cancer et synthétiques) ainsi que sur le prétraitement de données single-cell RNA-seq, dans des conditions matérielles contrôlées sur une seule machine.

accessibility: En rendant les méthodes de machine learning accessibles sans expertise technique poussée, CancerDiscover ouvre la voie à des applications diversifiées telles que l'identification de biomarqueurs, la prédiction de réponse aux traitements et la classification tissulaire, y compris pour des cohortes de taille modeste.


## Conclusion


Dask est un outil flexible et polyvalent, utilisable seul ou en support d'autres frameworks, facilitant l'analyse de données à grande échelle grâce à des fonctionnalités de calcul multi-cœur et out-of-core En clonant l'API de bibliothèques Python scientifiques couramment utilisées, Dask permet une adoption rapide et transparente Bien que l'étude se soit concentrée sur les méthodes de shallow learning, Dask peut aussi s'interfacer avec des bibliothèques Python de Deep Learning À travers plusieurs exemples d'application, Dask peut améliorer la performance de l'analyse de données transcriptomiques et étendre le calcul au-delà des limites habituelles Les frameworks comme Dask deviendront un élément essentiel de la boîte à outils du data scientist computationnel, allégeant le fardeau de l'implémentation technique La dimensionnalité du dataset et la complexité de l'apprentissage sont les deux déterminants majeurs de la configuration de l'analyse Il existe des scénarios différents où SPE et Dask peuvent être appliqués pour surmonter des limitations et améliorer la performance des modèles ML selon la taille des données et l'optimisation d'hyper-paramètres


## Discussion


La discussion identifie la dimensionnalité du jeu de données et la complexité d'apprentissage comme déterminants majeurs du choix d'une stratégie de calcul, distinguant trois scénarios de taille de données (mémoire suffisante, mémoire étendue par disque, ou dépassement des capacités d'une seule machine) pour lesquels Dask ou des moteurs standards (SPE) peuvent être combinés de manière flexible, y compris via un prétraitement Dask suivi d'un passage à SPE lorsque les données réduites tiennent en mémoire. La conclusion resitue ces résultats dans le contexte de l'explosion des données transcriptomiques issues de cohortes et de projets à grande échelle (GTEx, TCGA, Geuvadis, ENCODE, Roadmap Epigenomics), qui rend le machine learning indispensable mais gourmand en ressources de calcul haute performance souvent indisponibles. Dask est présenté comme un outil flexible, capable de calcul multi-cœur et hors mémoire, dont la compatibilité API avec les bibliothèques scientifiques Python classiques facilite son adoption, y compris en interface avec des bibliothèques de deep learning. Les auteurs concluent que des frameworks comme Dask permettront de démocratiser l'analyse de données transcriptomiques à grande échelle en allégeant la charge d'implémentation technique.


## Quote


It facilitates scalable data analysis with multi-core and out-of-core computation functionalities. By cloning the API of commonly used scientific Python libraries, Dask makes its adoption rapid and seamless.

we benchmark and compare the performance of the Dask and SPE frameworks in two scenarios: (i) an end-to-end ML pipeline for phenotype prediction from cancer and synthetic bulk transcriptomic data, with and without hyper-parameter optimization; (ii) in the preprocessing single-cell RNA-seq data.

Promouvoir l'interopérabilité des données génomiques et transcriptomiques pour des comparaisons évolutives.

Le benchmark compare les performances des frameworks Dask et SPE dans deux scénarios : un pipeline ML de bout en bout pour la prédiction de phénotype à partir de données transcriptomiques bulk (cancer et synthétiques), avec et sans optimisation des hyperparamètres, et le prétraitement de données single-cell RNA-seq.

The source code for processing the data and performing all analyses can be found at: https://github.com/martaccmoreno/gexp-ml-dask.

L'étude de cas Dask sur AWS EMR démontre concrètement que les charges de travail ML distribuées peuvent être optimisées pour réduire significativement temps et coût tout en maintenant, voire améliorant, la précision du modèle

For future work, we are investigating scalability issues when applying our techniques to large databases.

For future work, we are investigating scalability issues when applying our techniques to large databases.


## Resultats


Cette section présente une évaluation comparative des performances des frameworks Dask et SPE (Single Program Execution / approche non distribuée) sur deux cas d'usage représentatifs de l'analyse transcriptomique à grande échelle. Le premier scénario concerne un pipeline d'apprentissage automatique complet pour la prédiction de phénotype à partir de données de transcriptomique bulk, issues à la fois de jeux de données sur le cancer et de données synthétiques, évalué avec et sans étape d'optimisation des hyperparamètres. Le second scénario porte sur le prétraitement de données de RNA-seq en cellule unique (single-cell RNA-seq). L'ensemble des tests a été réalisé sur une machine unique (Ubuntu 20.04.2 LTS, 16 Go de RAM, processeur multi-cœur à huit threads, SSD de 500 Go), et Dask a été déployé via son ordonnanceur Distributed selon deux configurations distinctes afin d'isoler l'effet du parallélisme par threads de celui par processus : Distributed Threads (DT), avec un unique worker ayant accès aux huit threads, et Distributed Processes (DP), avec quatre workers disposant chacun de deux threads.


## Synthese


Cette section méthodologique précise que l'ensemble du code source utilisé pour le traitement des données et la conduite des analyses est mis à disposition publiquement sur un dépôt GitHub dédié, garantissant ainsi la reproductibilité du benchmark. L'étude compare les performances des frameworks Dask et SPE (Single Point Execution, ou infrastructure de référence non distribuée) selon deux scénarios applicatifs distincts : un pipeline d'apprentissage automatique de bout en bout visant la prédiction de phénotype à partir de données transcriptomiques bulk (issues de jeux de données oncologiques et synthétiques), et une tâche de prétraitement de données de séquençage ARN en cellule unique (single-cell RNA-seq). Le premier scénario est évalué à la fois avec et sans étape d'optimisation des hyperparamètres, afin d'examiner l'impact de cette dernière sur les performances comparatives des deux frameworks. Par ailleurs, deux configurations de déploiement de Dask Distributed sont testées, désignées DT et DP, permettant de dissocier l'effet du parallélisme par threads de celui du parallélisme par processus sur les performances observées. Cette section présente une évaluation comparative des performances des frameworks Dask et SPE (Single Program Execution / approche non distribuée) sur deux cas d'usage représentatifs de l'analyse transcriptomique à grande échelle. Le premier scénario concerne un pipeline d'apprentissage automatique complet pour la prédiction de phénotype à partir de données de transcriptomique bulk, issues à la fois de jeux de données sur le cancer et de données synthétiques, évalué avec et sans étape d'optimisation des hyperparamètres. Le second scénario porte sur le prétraitement de données de RNA-seq en cellule unique (single-cell RNA-seq). L'ensemble des tests a été réalisé sur une machine unique (Ubuntu 20.04.2 LTS, 16 Go de RAM, processeur multi-cœur à huit threads, SSD de 500 Go), et Dask a été déployé via son ordonnanceur Distributed selon deux configurations distinctes afin d'isoler l'effet du parallélisme par threads de celui par processus : Distributed Threads (DT), avec un unique worker ayant accès aux huit threads, et Distributed Processes (DP), avec quatre workers disposant chacun de deux threads. La discussion identifie la dimensionnalité du jeu de données et la complexité d'apprentissage comme déterminants majeurs du choix d'une stratégie de calcul, distinguant trois scénarios de taille de données (mémoire suffisante, mémoire étendue par disque, ou dépassement des capacités d'une seule machine) pour lesquels Dask ou des moteurs standards (SPE) peuvent être combinés de manière flexible, y compris via un prétraitement Dask suivi d'un passage à SPE lorsque les données réduites tiennent en mémoire. La conclusion resitue ces résultats dans le contexte de l'explosion des données transcriptomiques issues de cohortes et de projets à grande échelle (GTEx, TCGA, Geuvadis, ENCODE, Roadmap Epigenomics), qui rend le machine learning indispensable mais gourmand en ressources de calcul haute performance souvent indisponibles. Dask est présenté comme un outil flexible, capable de calcul multi-cœur et hors mémoire, dont la compatibilité API avec les bibliothèques scientifiques Python classiques facilite son adoption, y compris en interface avec des bibliothèques de deep learning. Les auteurs concluent que des frameworks comme Dask permettront de démocratiser l'analyse de données transcriptomiques à grande échelle en allégeant la charge d'implémentation technique.

Cette section méthodologique précise que l'ensemble du code source utilisé pour le traitement des données et la conduite des analyses est mis à disposition publiquement sur un dépôt GitHub dédié, garantissant ainsi la reproductibilité du benchmark. L'étude compare les performances des frameworks Dask et SPE (Single Point Execution, ou infrastructure de référence non distribuée) selon deux scénarios applicatifs distincts : un pipeline d'apprentissage automatique de bout en bout visant la prédiction de phénotype à partir de données transcriptomiques bulk (issues de jeux de données oncologiques et synthétiques), et une tâche de prétraitement de données de séquençage ARN en cellule unique (single-cell RNA-seq). Le premier scénario est évalué à la fois avec et sans étape d'optimisation des hyperparamètres, afin d'examiner l'impact de cette dernière sur les performances comparatives des deux frameworks. Par ailleurs, deux configurations de déploiement de Dask Distributed sont testées, désignées DT et DP, permettant de dissocier l'effet du parallélisme par threads de celui du parallélisme par processus sur les performances observées.


## Raw_Applications


Additional use cases include large-scale extraction of scientific methods, datasets, and taskspowering impact analyses at the dataset or method level (e.g., h-indices) (Färber et al., 2021a) and enabling mining of hyperparameter usage patterns at scale (Saier et al., 2024).

Additional use cases include large-scale extraction of scientific methods, datasets, and taskspowering impact analyses at the dataset or method level (e.g., h-indices) (Färber et al., 2021a) and enabling mining of hyperparameter usage patterns at scale (Saier et al., 2024).


## Raw_Gan-Based_Image-To-Image_Translation_In_Medical_Imaging


GAN-based models have since been widely adopted for medical synthesis, augmentation and domain adaptation tasks, including data augmentation approaches such as DAGAN [9]. Applications range from skin lesion generation [3,29] and brain tumour augmentation [4,33] to pixel-level domain transfer [34] and unsupervised cross-modal representation learning [35][36][37].


## Raw_Discussion


ntly used for machine learning and will be made open-source at the time of publication.


## Raw_Conclusion


For future work, we are investigating scalability issues when applying our techniques to large databases.


## Raw_Comparing_Experiments


rtance in applications such as medical image segmentation.


## Methodologie


Cette section méthodologique précise que l'ensemble du code source utilisé pour le traitement des données et la conduite des analyses est mis à disposition publiquement sur un dépôt GitHub dédié, garantissant ainsi la reproductibilité du benchmark. L'étude compare les performances des frameworks Dask et SPE (Single Point Execution, ou infrastructure de référence non distribuée) selon deux scénarios applicatifs distincts : un pipeline d'apprentissage automatique de bout en bout visant la prédiction de phénotype à partir de données transcriptomiques bulk (issues de jeux de données oncologiques et synthétiques), et une tâche de prétraitement de données de séquençage ARN en cellule unique (single-cell RNA-seq). Le premier scénario est évalué à la fois avec et sans étape d'optimisation des hyperparamètres, afin d'examiner l'impact de cette dernière sur les performances comparatives des deux frameworks. Par ailleurs, deux configurations de déploiement de Dask Distributed sont testées, désignées DT et DP, permettant de dissocier l'effet du parallélisme par threads de celui du parallélisme par processus sur les performances observées.