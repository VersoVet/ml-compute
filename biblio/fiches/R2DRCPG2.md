# Co-design Center for Exascale Machine Learning Technologies (ExaLearn)



## Synthese


L'introduction présente ExaLearn, le Co-design Center for Exascale Machine Learning Technologies, qui mène un processus de co-design ciblant les méthodes d'apprentissage automatique communes aux applications du Exascale Computing Project (ECP), notamment les réseaux de neurones profonds (RNN, CNN, GAN), les méthodes à noyaux et tensorielles, les arbres de décision, les méthodes d'ensemble, les modèles graphiques et l'apprentissage par renforcement. L'équipe collabore directement avec les développeurs de matériel, de logiciels système, de modèles de programmation, d'algorithmes d'apprentissage et d'applications ECP afin d'arbitrer les compromis liés au coût de développement, à la fidélité applicative, à la portabilité des performances, à la scalabilité et à l'efficacité énergétique, avec une attention particulière portée à la vérification, à la validation et à la quantification de l'incertitude. Les quatre objectifs poursuivis sont la réduction du risque de développement logiciel ML pour les équipes applicatives ECP, la production d'implémentations hautement performantes des méthodes d'apprentissage, leur intégration simple et efficace aux applications, et la contribution au co-design d'applications, de logiciels et de matériel exascale. Le Software Toolset produit doit s'appliquer à plusieurs problématiques relevant de la mission du DOE, intégrer une trajectoire vers le calcul exascale, incorporer des connaissances de domaine (notamment l'IA fondée sur la physique), quantifier l'incertitude de façon prédictive, et rester interprétable, reproductible et mathématiquement fondé. Ce cadre se structure autour de quatre classes de problèmes d'apprentissage — modèles de substitution (surrogate models), solveurs inverses, politiques de contrôle et stratégies de conception — chacune étant illustrée par un domaine applicatif distinct.

L'introduction présente ExaLearn, le Co-design Center for Exascale Machine Learning Technologies, qui mène un processus de co-design ciblant les méthodes d'apprentissage automatique communes aux applications du Exascale Computing Project (ECP), notamment les réseaux de neurones profonds (RNN, CNN, GAN), les méthodes à noyaux et tensorielles, les arbres de décision, les méthodes d'ensemble, les modèles graphiques et l'apprentissage par renforcement. L'équipe collabore directement avec les développeurs de matériel, de logiciels système, de modèles de programmation, d'algorithmes d'apprentissage et d'applications ECP afin d'arbitrer les compromis liés au coût de développement, à la fidélité applicative, à la portabilité des performances, à la scalabilité et à l'efficacité énergétique, avec une attention particulière portée à la vérification, à la validation et à la quantification de l'incertitude. Les quatre objectifs poursuivis sont la réduction du risque de développement logiciel ML pour les équipes applicatives ECP, la production d'implémentations hautement performantes des méthodes d'apprentissage, leur intégration simple et efficace aux applications, et la contribution au co-design d'applications, de logiciels et de matériel exascale. Le Software Toolset produit doit s'appliquer à plusieurs problématiques relevant de la mission du DOE, intégrer une trajectoire vers le calcul exascale, incorporer des connaissances de domaine (notamment l'IA fondée sur la physique), quantifier l'incertitude de façon prédictive, et rester interprétable, reproductible et mathématiquement fondé. Ce cadre se structure autour de quatre classes de problèmes d'apprentissage — modèles de substitution (surrogate models), solveurs inverses, politiques de contrôle et stratégies de conception — chacune étant illustrée par un domaine applicatif distinct. Cette section présente les résultats d'un processus de co-design (ExaLearn) appliqué à l'entraînement de classificateurs de profils de Bragg, en s'appuyant sur des données d'entraînement sans bruit de fond, partitionnées en 80% pour l'apprentissage et 20% pour le test, avec normalisation individuelle des échantillons. L'entraînement a été réalisé par descente de gradient stochastique sur des minibatchs équilibrés (30 échantillons par classe, 90 au total) sur 10 000 itérations. Les modèles intégrés (I2 et I3), entraînés sur 27,3K échantillons soit 16% du jeu de données, se sont révélés supérieurs aux modèles class-conditional (C1 et C2) évalués par erreur quadratique moyenne sur des échantillons tétragonaux, trigonaux et cubiques. Le modèle I2, identifié comme le plus performant, a été appliqué avec succès à un profil de Bragg expérimental collecté par le détecteur NOMAD de la Spallation Neutron Source, ses paramètres structuraux prédits ayant été validés par comparaison du diagramme de diffusion calculé via GSAS-II avec le profil expérimental. Les auteurs soulignent que cette évaluation initiale, limitée à trois classes de symétrie sur une portion restreinte de l'espace des paramètres, ouvre la voie à un objectif futur consistant à concevoir des modèles unifiés capables de prédire les paramètres structuraux pour l'ensemble des 14 classes de symétrie au sein d'une tâche prédictive unique, un défi computationnel nécessitant des ressources de calcul à l'échelle exascale. La conclusion de l'article consacré au centre de co-design ExaLearn souligne l'expansion rapide et l'investissement mondial croissant dans la recherche, le développement et le déploiement des méthodes d'intelligence artificielle et d'apprentissage automatique. Face à ce contexte, l'équipe ExaLearn a structuré ses travaux autour de quatre piliers méthodologiques - les modèles de substitution (surrogates), le contrôle, les problèmes inverses et la conception (design) - appliqués à des problèmes représentatifs des applications exascale du DOE (Department of Energy). Si chaque pilier a jusqu'à présent été développé et validé sur un problème représentatif distinct, l'objectif final affiché est l'intégration des quatre approches au sein d'une même application nécessitant simultanément ces quatre types d'apprentissage. Les auteurs identifient plusieurs domaines d'application du DOE susceptibles de bénéficier d'une telle intégration, notamment la fusion par confinement magnétique (tokamak), la conception de moteurs à combustion et celle de parcs éoliens.


## Methodologie


L'introduction présente ExaLearn, le Co-design Center for Exascale Machine Learning Technologies, qui mène un processus de co-design ciblant les méthodes d'apprentissage automatique communes aux applications du Exascale Computing Project (ECP), notamment les réseaux de neurones profonds (RNN, CNN, GAN), les méthodes à noyaux et tensorielles, les arbres de décision, les méthodes d'ensemble, les modèles graphiques et l'apprentissage par renforcement. L'équipe collabore directement avec les développeurs de matériel, de logiciels système, de modèles de programmation, d'algorithmes d'apprentissage et d'applications ECP afin d'arbitrer les compromis liés au coût de développement, à la fidélité applicative, à la portabilité des performances, à la scalabilité et à l'efficacité énergétique, avec une attention particulière portée à la vérification, à la validation et à la quantification de l'incertitude. Les quatre objectifs poursuivis sont la réduction du risque de développement logiciel ML pour les équipes applicatives ECP, la production d'implémentations hautement performantes des méthodes d'apprentissage, leur intégration simple et efficace aux applications, et la contribution au co-design d'applications, de logiciels et de matériel exascale. Le Software Toolset produit doit s'appliquer à plusieurs problématiques relevant de la mission du DOE, intégrer une trajectoire vers le calcul exascale, incorporer des connaissances de domaine (notamment l'IA fondée sur la physique), quantifier l'incertitude de façon prédictive, et rester interprétable, reproductible et mathématiquement fondé. Ce cadre se structure autour de quatre classes de problèmes d'apprentissage — modèles de substitution (surrogate models), solveurs inverses, politiques de contrôle et stratégies de conception — chacune étant illustrée par un domaine applicatif distinct.


## Resume


Co-design Center for Exascale Machine Learning Technologies (ExaLearn)

Rapid growth in data, computational methods, and computing power is driving a remarkable revolution in what variously is termed machine learning (ML), statistical learning, computational learning, and artificial intelligence. In addition to highly visible successes in machine-based natural language translation, playing the game Go, and self-driving cars, these new technologies also have profound implications for computational and experimental science and engineering, as well as for the exascale computing systems that the Department of Energy (DOE) is developing to support those disciplines. Not only do these learning technologies open up exciting opportunities for scientific discovery on exascale systems, they also appear poised to have important implications for the design and use of exascale computers themselves, including high-performance computing (HPC) for ML and ML for HPC. The overarching goal of the ExaLearn co-design project is to provide exascale ML software for use by Exascale Computing Project (ECP) applications, other ECP co-design centers, and DOE experimental facilities and leadership class computing facilities.


## Discussion


La conclusion de l'article consacré au centre de co-design ExaLearn souligne l'expansion rapide et l'investissement mondial croissant dans la recherche, le développement et le déploiement des méthodes d'intelligence artificielle et d'apprentissage automatique. Face à ce contexte, l'équipe ExaLearn a structuré ses travaux autour de quatre piliers méthodologiques - les modèles de substitution (surrogates), le contrôle, les problèmes inverses et la conception (design) - appliqués à des problèmes représentatifs des applications exascale du DOE (Department of Energy). Si chaque pilier a jusqu'à présent été développé et validé sur un problème représentatif distinct, l'objectif final affiché est l'intégration des quatre approches au sein d'une même application nécessitant simultanément ces quatre types d'apprentissage. Les auteurs identifient plusieurs domaines d'application du DOE susceptibles de bénéficier d'une telle intégration, notamment la fusion par confinement magnétique (tokamak), la conception de moteurs à combustion et celle de parcs éoliens.


## Quote


ExaLearn's goals are fourfold: 1) reduce the development risk of ML software for ECP application teams by investigating crucial performance trade-o↵s related to implementation and application of learning methods in science and engineering; 2) produce highperformance implementations of learning methods; 3) enable simple and e cient integration of those methods with applications; and 4) contribute to the co-design of e↵ective exascale applications, software, and hardware.

We designed a data lake and an execution engine to model the machine learning activities, which include feature engineering, model training, and evaluations (Figure 1). Users interact with the ACAI system via a command-line tool and a dashboard.

The proposed model learns a shared subspace to transfer knowledge among different datasets.

The proposed model learns a shared subspace to transfer knowledge among different datasets.

The proposed model learns a shared subspace to transfer knowledge among different datasets.

We opensource the OPENSCHOLAR code, data, model checkpoints, datastores, and SCHOLARQABENCH, along with a public demo, to support and accelerate future research efforts.

We opensource the OPENSCHOLAR code, data, model checkpoints, datastores, and SCHOLARQABENCH, along with a public demo, to support and accelerate future research efforts.


## Insight


methodology: ExaLearn poursuit quatre objectifs complémentaires : réduire le risque de développement logiciel en ML pour les équipes applicatives de l'ECP, produire des implémentations hautement performantes des méthodes d'apprentissage, faciliter leur intégration aux applications, et contribuer au co-design d'applications, de logiciels et de matériel exascale.

software_design_criteria: Le Software Toolset développé par ExaLearn doit s'inscrire directement dans une trajectoire vers le calcul exascale, éviter la duplication des capacités déjà couvertes par des paquets existants, intégrer des connaissances de domaine — notamment via une approche d'IA fondée sur la physique —, quantifier l'incertitude de manière prédictive, et demeurer interprétable, reproductible et mathématiquement fondé.

methodology: COCO-DR combat les décalages de distribution en ZeroDR par un apprentissage contrastif continu en préentraînement et une optimisation distributionnellement robuste implicite en fine-tuning, via la repondération des clusters de requêtes.


## Raw_Reasoning_And_Model_Fine-Tuning_Implementation


to other learning models.


## Conclusion


L'équipe ExaLearn a choisi de concentrer ses efforts sur quatre piliers du ML — surrogates, control, inverse problems, et design — en gardant à l'esprit les applications Exascale du DOE. L'objectif final est de démontrer l'intégration des quatre piliers vers une solution dans un domaine d'application unique nécessitant les quatre types d'apprentissage.


## Raw_Research_Paper_Approaches:


• Specifically-designed modeling languages, e.g. CAMLE.


## Table


Tableau: Selected features for model construction.

Tableau: Quantitative comparison of proposed model training time with other GAN architectures.

Tableau: Quantitative comparison of proposed model training time with other GAN architectures.


## Raw_Prior_Work_On_Distributed_Dl_Training


ms to fill that gap, facilitating rapid iterations of algorithm/hardware co-design for large-scale DL training.

ms to fill that gap, facilitating rapid iterations of algorithm/hardware co-design for large-scale DL training.


## Raw_A._Training


eural network training.

eural network training.


## Raw_Figures_Figure_1


Architecture of the Automated Learning Engine (ALE)


## Resultats


Cette section présente les résultats d'un processus de co-design (ExaLearn) appliqué à l'entraînement de classificateurs de profils de Bragg, en s'appuyant sur des données d'entraînement sans bruit de fond, partitionnées en 80% pour l'apprentissage et 20% pour le test, avec normalisation individuelle des échantillons. L'entraînement a été réalisé par descente de gradient stochastique sur des minibatchs équilibrés (30 échantillons par classe, 90 au total) sur 10 000 itérations. Les modèles intégrés (I2 et I3), entraînés sur 27,3K échantillons soit 16% du jeu de données, se sont révélés supérieurs aux modèles class-conditional (C1 et C2) évalués par erreur quadratique moyenne sur des échantillons tétragonaux, trigonaux et cubiques. Le modèle I2, identifié comme le plus performant, a été appliqué avec succès à un profil de Bragg expérimental collecté par le détecteur NOMAD de la Spallation Neutron Source, ses paramètres structuraux prédits ayant été validés par comparaison du diagramme de diffusion calculé via GSAS-II avec le profil expérimental. Les auteurs soulignent que cette évaluation initiale, limitée à trois classes de symétrie sur une portion restreinte de l'espace des paramètres, ouvre la voie à un objectif futur consistant à concevoir des modèles unifiés capables de prédire les paramètres structuraux pour l'ensemble des 14 classes de symétrie au sein d'une tâche prédictive unique, un défi computationnel nécessitant des ressources de calcul à l'échelle exascale.


## Raw_¨_Hydrophobie


éalisation de certains exercices.


## Raw_Limitations


• Retrospective study design.


## Raw_B_Blind_Sr:_Unknown_Degradation_Kernel


-Implicit modeling with data distribution learning.