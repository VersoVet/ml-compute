# Machine Learning in Production: From Experimented ML Model to System



## Resume


Machine Learning in Production: From Experimented ML Model to System

Production ML pipeline refers to a complete end-to-end workflow of a machine learning product ready for deployment. In recent years, companies have vastly invested in Machine Learning research; developers are developing new tools and technologies to make ML more flexible. Now, we can experience AI in most devices around us, from home appliances to cars. When we want to develop an AI-powered product, it is vital to understand the crucial workflows of the ML. Academic research to develop an ML model and a production ML pipeline are entirely different scenarios. From business problems, data collection to deploying the model is an acutely iterative process. Most of the time, Data scientists and Machine Learning Engineers need to deal with issues like data shift, concept shift, model decay, etc. Sometimes, there are need to change the complete ML architecture or how the features are engineered in the dataset. It will become tedious if someone is working in such an environment and lacks an u

Production Machine Learning Pipelines

From Scenario to Code: Structured Prompting for LLM-Based Unit Test Generation

PDF - Production Machine Learning Pipelines...

Machine learning (ML) is now commonplace, powering data-driven applications in various organizations. Unlike the traditional perception of ML in research, ML production pipelines are complex, with many interlocking analytical components beyond training, whose sub-parts are often run multiple times on overlapping subsets of data. However, there is a lack of quantitative evidence regarding the lifespan, architecture, frequency, and complexity of these pipelines to understand how data management research can be used to make them more efficient, effective, robust, and reproducible. To that end, we analyze the provenance graphs of 3000 production ML pipelines at Google, comprising over 450,000 models trained, spanning a period of over four months, in an effort to understand the complexity and challenges underlying production ML. Our analysis reveals the characteristics, components, and topologies of typical industrystrength ML pipelines at various granularities. Along the way, we introduce a specialized data model for representing and reasoning about repeatedly run components in these ML pipelines, which we call model graphlets. We identify several rich opportunities for optimization, leveraging traditional data management ideas. We show how targeting even one of these opportunities, i.e., identifying and pruning wasted computation that does not translate to model deployment, can reduce wasted computation cost by 50% without compromising the model deployment cadence.

The Machine Learning Pipeline

Integration and Deployment of Model Serving Framework at Production Scale

Towards Efficient Generative Large Language Model Serving: A Survey from Algorithms to Systems

Rethinking Verification for LLM Code Generation: From Generation to Testing

Model based document and report generation for systems engineering


## Methodologie


L'article situe le développement de modèles de machine learning en production à l'intersection du ML et du génie logiciel moderne, en insistant sur le contraste entre les jeux de données statiques utilisés en recherche académique et la nature dynamique, continuellement collectée, des données en contexte réel. Les auteurs soulignent que la performance du modèle en production dépend avant tout de la qualité de la collecte et de l'étiquetage des données, de l'ingénierie des variables et de la validation, plus que du modèle lui-même. Ils rappellent que le développement du modèle ne représente qu'une fraction minime (environ 5%) de l'effort total du cycle de vie ML, le reste étant consacré à la préparation des données, au déploiement et à la maintenance post-déploiement. Le texte identifie enfin la sélection des outils adaptés (proposés par des acteurs comme Google, IBM, Databricks et AWS) comme un défi majeur distinct de la construction du modèle proprement dite.

L'introduction de l'article souligne que l'apprentissage automatique (ML) en production s'inscrit dans des pipelines complexes, bien au-delà de l'étape de formation des modèles. Les systèmes end-to-end comme TFX, MLFlow ou MetaFlow intègrent des étapes de prétraitement, de validation, de déploiement et de suivi de la provenance. L'étude se base sur l'analyse de 3000 pipelines ML en production à Google, révélant des caractéristiques structurelles et des opportunités d'optimisation.


## Synthese


L'article situe le développement de modèles de machine learning en production à l'intersection du ML et du génie logiciel moderne, en insistant sur le contraste entre les jeux de données statiques utilisés en recherche académique et la nature dynamique, continuellement collectée, des données en contexte réel. Les auteurs soulignent que la performance du modèle en production dépend avant tout de la qualité de la collecte et de l'étiquetage des données, de l'ingénierie des variables et de la validation, plus que du modèle lui-même. Ils rappellent que le développement du modèle ne représente qu'une fraction minime (environ 5%) de l'effort total du cycle de vie ML, le reste étant consacré à la préparation des données, au déploiement et à la maintenance post-déploiement. Le texte identifie enfin la sélection des outils adaptés (proposés par des acteurs comme Google, IBM, Databricks et AWS) comme un défi majeur distinct de la construction du modèle proprement dite.

L'introduction de l'article souligne que l'apprentissage automatique (ML) en production s'inscrit dans des pipelines complexes, bien au-delà de l'étape de formation des modèles. Les systèmes end-to-end comme TFX, MLFlow ou MetaFlow intègrent des étapes de prétraitement, de validation, de déploiement et de suivi de la provenance. L'étude se base sur l'analyse de 3000 pipelines ML en production à Google, révélant des caractéristiques structurelles et des opportunités d'optimisation.

L'article situe le développement de modèles de machine learning en production à l'intersection du ML et du génie logiciel moderne, en insistant sur le contraste entre les jeux de données statiques utilisés en recherche académique et la nature dynamique, continuellement collectée, des données en contexte réel. Les auteurs soulignent que la performance du modèle en production dépend avant tout de la qualité de la collecte et de l'étiquetage des données, de l'ingénierie des variables et de la validation, plus que du modèle lui-même. Ils rappellent que le développement du modèle ne représente qu'une fraction minime (environ 5%) de l'effort total du cycle de vie ML, le reste étant consacré à la préparation des données, au déploiement et à la maintenance post-déploiement. Le texte identifie enfin la sélection des outils adaptés (proposés par des acteurs comme Google, IBM, Databricks et AWS) comme un défi majeur distinct de la construction du modèle proprement dite. La conclusion de cet article conceptuel souligne que le déploiement de modèles de Machine Learning et la mise en œuvre de pipelines MLOps constituent des processus itératifs et chronophages, dont la réussite dépend d'une planification rigoureuse à chaque étape, de la compréhension du problème métier jusqu'au monitoring continu en production. Les auteurs estiment que seulement 20 à 25% des pipelines ML parviennent effectivement à délivrer une valeur business tangible, ce qui reflète la difficulté intrinsèque de traduire un modèle expérimental en système opérationnel générateur de valeur. Trois leviers principaux sont identifiés pour améliorer les chances de succès : le recours à des environnements cloud pour faciliter l'automatisation et la collaboration d'équipe, l'adoption d'une approche inspirée du DevOps via l'intégration et la livraison continues (CI/CD), et l'investissement dans le monitoring et l'observabilité afin de détecter la dérive des données (data decay) qui peut dégrader les performances des modèles en conditions réelles. Les principales causes d'échec identifiées sont le désalignement entre les objectifs métier et les objectifs du modèle, les défaillances de validation et de test, ainsi qu'un entraînement de modèle insuffisamment généralisé.

L'introduction de l'article souligne que l'apprentissage automatique (ML) en production s'inscrit dans des pipelines complexes, bien au-delà de l'étape de formation des modèles. Les systèmes end-to-end comme TFX, MLFlow ou MetaFlow intègrent des étapes de prétraitement, de validation, de déploiement et de suivi de la provenance. L'étude se base sur l'analyse de 3000 pipelines ML en production à Google, révélant des caractéristiques structurelles et des opportunités d'optimisation. Cette conclusion souligne que l'étude constitue la première analyse à grande échelle des pipelines ML en production, basée sur des données provenant de Google. Elle met en évidence la complexité élevée de ces pipelines, l'importance des opérations autres que l'entraînement (notamment le prétraitement des données), et identifie des opportunités d'optimisation via des techniques de gestion des données. L'analyse révèle également un problème critique de calcul inutile lié aux modèles non déployés, pour lequel une solution proactive est proposée.


## Insight


methodology: Dans un projet ML de production, les données sont collectées en continu depuis plusieurs systèmes et évoluent constamment, ce qui contraste avec les jeux de données statiques typiques de la recherche académique et impose des réévaluations fréquentes ainsi qu'un entraînement itératif du modèle.

efficacy: Le développement du modèle ne constitue qu'environ 5% de l'ensemble du processus de développement d'un système ML de production, ce qui explique pourquoi le machine learning en production diffère fondamentalement des contextes de recherche académique.


## Raw_Basic_Concepts


eline might start with training a single "production" model, then be augmented over time with more Trainer operators that correspond to "experiment" models (some of which might become production models eventually).


## Quote


Nevertheless, in a real-world ML project, data is collected continuously from several systems and fed to the ML model, where data is dynamic and regularly shifting. That is why it takes frequent assessments and iterative training to perform well in the production environment.

Model performance could be improved by training on a distribution more similar to the evaluation set, and also by producing multiple samples from a model.

The system is implemented as a modular pipeline consisting of preprocessing, retrieval, verification, and correction stages. Experiments use pre-generated LLM responses from benchmark datasets rather than real-time model inference.

Data changes can occur in the real-world ML scenario and can cause model decay. So, continuous monitoring is the key to a successful production machine learning model.

ML in production involves pipelines with many interlocking steps, only one of which is training.


## Raw_Methods


The system is implemented as a modular pipeline consisting of preprocessing, retrieval, verification, and correction stages. Experiments use pre-generated LLM responses from benchmark datasets rather than real-time model inference.


## Conclusion


This is the first large-scale analysis of production ML pipelines, based on a large corpus from Google, demonstrating their high complexity and the importance of operators beyond training (e.g., data preprocessing and analytics) There are several points where data management techniques (e.g., incremental view computation, approximate query answers) can optimize production ML pipelines The problem of wasted computation from trained-but-undeployed models represents a new optimization opportunity that can be addressed with a proactive ML-based prediction approach, saving up to 50% of wasted computation without compromising model freshness