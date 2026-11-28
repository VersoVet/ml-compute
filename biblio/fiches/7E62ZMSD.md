# Computational Strategies for Scalable Genomics Analysis.



## Resume


Computational Strategies for Scalable Genomics Analysis.

The revolution in next-generation DNA sequencing technologies is leading to explosive data growth in genomics, posing a significant challenge to the computing infrastructure and software algorithms for genomics analysis. Various big data technologies have been explored to scale up/out current bioinformatics solutions to mine the big genomics data. In this review, we survey some of these exciting developments in the applications of parallel distributed computing and special hardware to genomics. We comment on the pros and cons of each strategy in the context of ease of development, robustness, scalability, and efficiency. Although this review is written for an audience from the genomics and bioinformatics fields, it may also be informative for the audience of computer science with interests in genomics applications.

Reproducible Research for Large-Scale Data Analysis

High-performance neural population dynamics modeling enabled by scalable computational infrastructure.

Reproducible Data Analysis Pipelines for Precision Medicine

<jats:title>Abstract</jats:title>
                Precision medicine brings the promise of more precise diagnosis and individualized therapeutic strategies from analyzing a cancer’s genomic signature. Technologies such as high-throughput sequencing enable cheaper data collection at higher speed, but rely on modern data analysis platforms to extract knowledge from these high dimensional datasets. Since this is a rapidly advancing field, new diagnoses and therapies often require tailoring of the analysis. These pipelines are therefore developed iteratively, continuously modifying analysis parameters before arriving at the final results. To enable reproducible results it is important to record all these modifications and decisions made during the analysis process.
                
                  We built a system,
                  <jats:monospace>walrus</jats:monospace>
                  , to support reproducible analyses for iteratively developed analysis pipelines. The approach is b

Reproducible Research Data and Software


## Raw_Ai_Paradigms_And_Their_Broader_Applications_In_The_Field_Of_Engineering_And_Technology_Management


-level scalability of agentic AI systems.


## Raw_Full_Text


d domain adaptation strategies.

sation des outils de génétique
computationnelle développés au cours de ma thèse.
318

Software Development for Compu-
tational Biology and Bioinformatics. Genome
Biology [en ligne]. Vol. 5, no. 10, R80 [visité
le 2025-05-23]. ISSN 1474-760X. Disp. à l’adr.
DOI: 10.1186/gb-2004-5-10-r80.
LANGE, K., 1997. Mathematical and Statistical
Methods for Genetic Analysis [en ligne]. New
York : Springer [visité le 2025-04-16]. ISBN
978-0-387-94909-3.
MÄKINEN, V.-P. et al., 2005. High-Throughput
Pedigree Drawing. European Journal of Hu-
man Genetics [en ligne]. Vol. 13, no. 8, p. 987–
989 [visité le 2024-08-26].
ISSN 1476-5438.
Disp. à l’adr. DOI: 10.1038/sj.ejhg.5201430.
OTT, J. et al., 2015. Genetic Linkage Analysis in
the Age of Whole-Genome Sequencing. Nature
reviews. Genetics [en ligne]. Vol. 16, no. 5,
p. 275–284 [visité le 2024-12-04]. ISSN 1471-
0056. Disp. à l’adr. DOI: 10.1038/nrg3908.
QIAO, D. et al., 2017.
Gene-Based Segregation
Method
for
Identifying
Rare
Variants
in
Family-Based Sequencing Studies.
Genetic
Epidemiology [en ligne]. Vol. 41, no. 4, p. 309–
319 [visité l


## Discussion


La conclusion de cet article de revue rappelle que les stratégies de mise à l'échelle pour l'analyse génomique présentées dans l'article — architecture multicœur à mémoire partagée, matériel spécialisé (FPGA/GPU/TPU), calcul HPC multi-nœuds, calcul en nuage (Hadoop/Spark) et conteneurisation (Docker/Kubernetes) — sont évaluées selon quatre critères : facilité de développement, robustesse, scalabilité et efficacité. Les auteurs soulignent qu'aucune approche unique n'est optimale et qu'une combinaison de stratégies est souvent nécessaire, par exemple l'usage d'un nœud unique pour le développement suivi d'un déploiement HPC pour la production à grande échelle, avec un possible débordement ('spillover') vers le cloud en cas de dépassement des capacités sur site. Ils insistent également sur le fait que les pipelines d'analyse génomique sont des systèmes séquentiels-parallèles complexes composés de multiples outils bioinformatiques à degrés de parallélisme variables, la scalabilité globale étant limitée par l'étape la moins scalable, et le gain de performance étant borné par la loi d'Amdahl dans les systèmes parallèles et distribués. Enfin, le calcul serverless ('Function-as-a-Service') est identifié comme une tendance émergente prometteuse, permettant de s'affranchir de la gestion d'infrastructure et offrant facilité d'usage, scalabilité instantanée et rentabilité, ce qui laisse présager un recours croissant des développeurs aux écosystèmes cloud commerciaux (AWS Lambda, Microsoft Azure, Google Cloud Functions) pour déployer des workflows bioinformatiques complexes sous forme de micro-services.


## Synthese


Cette revue narrative examine les stratégies computationnelles permettant de faire évoluer l'analyse de données génomiques face à la croissance exponentielle des volumes générés par les technologies de séquençage de nouvelle génération (NGS), qui ont connu des gains de capacité de 100 à 1000 fois en dix ans. Les auteurs soulignent que les données génomiques massives présentent une cinquième caractéristique, l'« U » pour non-structuration, s'ajoutant aux quatre « V » classiques du big data (volume, variété, vélocité, véracité), et que ces propriétés s'amplifient à chaque étape du pipeline analytique. Cinq grandes familles de solutions de mise à l'échelle sont analysées comparativement selon quatre critères — facilité de développement, robustesse, scalabilité et efficacité — allant de l'architecture multicœur à mémoire partagée jusqu'au calcul en nuage et à la conteneurisation. Les résultats indiquent qu'aucune approche unique n'est optimale en toutes circonstances, les auteurs recommandant des stratégies hybrides combinant plusieurs paradigmes selon l'échelle du problème, tout en identifiant le calcul serverless comme une tendance émergente prometteuse pour la bioinformatique. La conclusion de cet article de revue rappelle que les stratégies de mise à l'échelle pour l'analyse génomique présentées dans l'article — architecture multicœur à mémoire partagée, matériel spécialisé (FPGA/GPU/TPU), calcul HPC multi-nœuds, calcul en nuage (Hadoop/Spark) et conteneurisation (Docker/Kubernetes) — sont évaluées selon quatre critères : facilité de développement, robustesse, scalabilité et efficacité. Les auteurs soulignent qu'aucune approche unique n'est optimale et qu'une combinaison de stratégies est souvent nécessaire, par exemple l'usage d'un nœud unique pour le développement suivi d'un déploiement HPC pour la production à grande échelle, avec un possible débordement ('spillover') vers le cloud en cas de dépassement des capacités sur site. Ils insistent également sur le fait que les pipelines d'analyse génomique sont des systèmes séquentiels-parallèles complexes composés de multiples outils bioinformatiques à degrés de parallélisme variables, la scalabilité globale étant limitée par l'étape la moins scalable, et le gain de performance étant borné par la loi d'Amdahl dans les systèmes parallèles et distribués. Enfin, le calcul serverless ('Function-as-a-Service') est identifié comme une tendance émergente prometteuse, permettant de s'affranchir de la gestion d'infrastructure et offrant facilité d'usage, scalabilité instantanée et rentabilité, ce qui laisse présager un recours croissant des développeurs aux écosystèmes cloud commerciaux (AWS Lambda, Microsoft Azure, Google Cloud Functions) pour déployer des workflows bioinformatiques complexes sous forme de micro-services.

Cette revue narrative examine les stratégies computationnelles permettant de faire évoluer l'analyse de données génomiques face à la croissance exponentielle des volumes générés par les technologies de séquençage de nouvelle génération (NGS), qui ont connu des gains de capacité de 100 à 1000 fois en dix ans. Les auteurs soulignent que les données génomiques massives présentent une cinquième caractéristique, l'« U » pour non-structuration, s'ajoutant aux quatre « V » classiques du big data (volume, variété, vélocité, véracité), et que ces propriétés s'amplifient à chaque étape du pipeline analytique. Cinq grandes familles de solutions de mise à l'échelle sont analysées comparativement selon quatre critères — facilité de développement, robustesse, scalabilité et efficacité — allant de l'architecture multicœur à mémoire partagée jusqu'au calcul en nuage et à la conteneurisation. Les résultats indiquent qu'aucune approche unique n'est optimale en toutes circonstances, les auteurs recommandant des stratégies hybrides combinant plusieurs paradigmes selon l'échelle du problème, tout en identifiant le calcul serverless comme une tendance émergente prometteuse pour la bioinformatique.


## Raw_Loading_Condition


adjunctive strategies.


## Quote


The proposed collaborative optimization method.

The methodology underpinning this research is designed to address the challenges of building an intelligent, scalable semantic search engine for academic journals.

We believe that scaling up the proposed algorithm to a large number of categories would be one of interesting future research direction (e.g., semantic segmentation on 7.6K categories in ImageNet dataset using segmentation annotations from 20 PASCAL VOC categories).

For future work, we are investigating scalability issues when applying our techniques to large databases.

For future work, we are investigating scalability issues when applying our techniques to large databases.

The proposed algorithms are robust to different types of data distributions

The genetic algorithm was run with a population of 200 individuals for 78 variables and 50 individuals for 12 variables.


## Raw_Main


One way to make reproducibility assessments scalable is to automate the reanalysis itself.


## Methodologie


Cette revue narrative examine les stratégies computationnelles permettant de faire évoluer l'analyse de données génomiques face à la croissance exponentielle des volumes générés par les technologies de séquençage de nouvelle génération (NGS), qui ont connu des gains de capacité de 100 à 1000 fois en dix ans. Les auteurs soulignent que les données génomiques massives présentent une cinquième caractéristique, l'« U » pour non-structuration, s'ajoutant aux quatre « V » classiques du big data (volume, variété, vélocité, véracité), et que ces propriétés s'amplifient à chaque étape du pipeline analytique. Cinq grandes familles de solutions de mise à l'échelle sont analysées comparativement selon quatre critères — facilité de développement, robustesse, scalabilité et efficacité — allant de l'architecture multicœur à mémoire partagée jusqu'au calcul en nuage et à la conteneurisation. Les résultats indiquent qu'aucune approche unique n'est optimale en toutes circonstances, les auteurs recommandant des stratégies hybrides combinant plusieurs paradigmes selon l'échelle du problème, tout en identifiant le calcul serverless comme une tendance émergente prometteuse pour la bioinformatique.


## Raw_Introduction


rection algorithms can be applied.

Select samples close to the current decision boundary, which belongs to exploitative methods.


## Raw_Settings_For_Genetic_Algorithm_And_Adalead_In_Panel_Optimization_Benchmark


In this study, we employed a genetic algorithm (GA) to conduct a benchmark experiment for panel optimization. Based on the search range under different plex variables, we initialized the GA algorithm's parameters, setting the population size to 200 for 78 variables and 50 for 12 variables, the crossover probability to 0.7 for 78 variables and 0.8 for 12 variables, the mutation probability to 0.1 for 78 variables and 0.2 for 12 variables, and the number of iterations to 100. Similar to other benchmark algorithms, we used the compute_loss function to evaluate each newly generated individual, aiming to identify the one with the lowest score. The experimental results show that the genetic algorithm performs well in this type of optimization task and converges to the minimum value quickly.


## Raw_Conclusion


For future work, we are investigating scalability issues when applying our techniques to large databases.


## Raw_Generation_C1(Gptideagptimp_)_C2(Gptideapimp_)_C3(Pideagptimp_)_C4(Pideapimp_)_Mixed


Table 7: Combinations of generation approach and strategies.


## Raw_Microphysiological_Systems


Computational/In silico models


## Raw_Application_On_Craniofacial_Cbct_Images


Table 1: Suggested parameter values of the proposed algorithm

Table 1: Suggested parameter values of the proposed algorithm