# MODEL DEPLOYMENT AND SERVING



## Resume


MODEL DEPLOYMENT AND SERVING

Model Deployment and Serving, explores the essential processes and architectural considerations involved in transitioning machine learning models from development environments to real-world production systems. While building accurate models is a critical step, delivering reliable predictions to end users requires robust deployment strategies, scalable infrastructure, and efficient serving mechanisms. This chapter provides a comprehensive understanding of how trained models are operationalized to generate real-time or batch predictions in diverse application settings.
 
The chapter begins by outlining deployment paradigms, including on-premise deployment, cloud-based deployment, edge deployment, and hybrid architectures. It discusses various serving methods such as RESTful APIs, microservices, containerization, serverless computing, and model-as-a-service (MaaS) platforms. Emphasis is placed on tools and frameworks that support deployment pipelines, continuous integration and continuous

Integration and Deployment of Model Serving Framework at Production Scale

Model Serving Infrastructure

ROSA: A Robotics Foundation Model Serving System for Robot Factories

Robotics foundation models (RFMs) are making general-purpose robots increasingly practical for factory deployments. While RFM serving systems are central to this vision, existing systems are largely shaped by a single-robot, single-model assumption: inference is treated as an edge-computing problem handled by an on-robot or dedicated nearby GPU, and the serving objective is to minimize the latency of a single action model. In this paper, we propose ROSA, an RFM serving system for robot factories designed around three key principles. First, ROSA adopts shared GPU-pool serving, allowing a fleet of robots to access powerful server-class GPUs over the network in order to improve inference performance, battery duration, and GPU utilization. Second, ROSA provides a robotics-aware programming abstraction and system design that supports multi-model pipelines, per-task performance requirements, and failure handling. Third, ROSA uses factory-objective-driven scheduling to maximize SLO-qualified

Prediction-Serving Systems

This installment of Research for Practice features a curated selection from Dan Crankshaw and Joey Gonzalez, who provide an overview of machine learning serving systems. What happens when we wish to actually deploy a machine learning model to production, and how do we serve predictions with high accuracy and high computational efficiency? Dan and Joey’s selection provides a thoughtful selection of cutting-edge techniques spanning database-level integration, video processing, and prediction middleware. Given the explosion of interest in machine learning and its increasing impact on seemingly every application vertical, it’s possible that systems such as these will become as commonplace as relational databases are today


## Synthese


Ce chapitre de l'ouvrage IIP Series, intitulé « Model Deployment and Serving » et publié en 2026, propose une synthèse narrative et pédagogique consacrée à l'opérationnalisation des modèles de machine learning entraînés en vue de générer des prédictions en temps réel ou en mode batch dans des contextes applicatifs variés. Il ne s'agit pas d'une étude empirique avec population de patients ou de participants humains, mais d'un chapitre conceptuel qui structure la littérature technique existante, notamment en s'appuyant sur les travaux fondateurs de Sculley et al. concernant la dette technique cachée des systèmes de machine learning. L'objectif poursuivi est d'offrir une compréhension exhaustive des paradigmes de déploiement — sur site (on-premise), dans le cloud, en périphérie (edge) et selon des architectures hybrides — ainsi que des méthodes de service telles que les API RESTful, les microservices, la conteneurisation, le calcul serverless et les plateformes de type Model-as-a-Service (MaaS). La méthodologie adoptée est celle d'une revue de synthèse illustrée par une étude de cas conceptuelle portant sur la détection de fraude en ligne, permettant d'ancrer les principes théoriques dans un scénario opérationnel concret. Sur le plan des résultats principaux, le chapitre établit que le déploiement de modèles ne constitue pas un événement ponctuel mais un cycle de vie continu englobant l'entraînement, le packaging, le déploiement en environnement de staging puis de production, le monitoring, la détection de dérive (drift) et le retraining périodique. Trois modes principaux d'inférence sont identifiés et caractérisés selon leurs contraintes de latence et de coût respectives : le traitement batch, le traitement en ligne (temps réel) et le traitement en streaming. Le déploiement en périphérie est présenté comme pertinent lorsque la latence doit être extrêmement faible, lorsque la connectivité réseau est peu fiable, ou lorsque des contraintes réglementaires de confidentialité des données l'imposent, sous réserve d'appliquer des techniques d'optimisation telles que la quantisation, le pruning et la distillation de modèles pour compenser les ressources matérielles limitées des dispositifs edge. L'architecture de service des modèles est décrite comme suivant une trajectoire de maturation organisationnelle typique, passant d'un service monolithique embarqué à un microservice de service de modèle dédié, puis à une architecture fondée sur un magasin de features (feature store) à mesure que l'organisation gagne en maturité technique. Les considérations techniques clés abordées incluent la scalabilité, l'optimisation de la latence, l'équilibrage de charge, la tolérance aux pannes, la sécurité et la protection des données, ainsi que des stratégies de déploiement sécurisées telles que le déploiement bleu-vert (blue-green), les versions canari (canary releases) et les tests A/B. Les limites principales de ce travail résident dans sa nature non empirique — l'absence de données quantitatives originales (pas de valeurs chiffrées, d'intervalles de confiance ou de p-values au sens statistique classique) et son caractère synthétique/pédagogique plutôt que celui d'une recherche primaire testant des hypothèses. Les implications pratiques sont néanmoins substantielles pour les praticiens du MLOps, puisque le chapitre conclut qu'un système ML de niveau production doit impérativement garantir reproductibilité, scalabilité, observabilité et sécurité tout au long d'un cycle de vie itératif et non figé.


## Raw_Introduction


Eliminating 50% of the wasted computation that does not lead to model deployment (Section 5). As an immediate consequence of (and evidence for the value of) our analysis, we identify a significant optimization opportunity involving preemptively skipping pipeline executions. Overall, there are many wasteful graphlets that neither deploy models to serve applications nor help warmstart subsequent model training. We show that such graphlets have significant resource costs. Moreover, we show that the root causes for the wasteful graphlets are varied; hence, it is difficult to come up with simple heuristic strategies to identify them. Instead, we leverage the dataset at hand and develop an ML-based solution-we train a model that uses the current state of the pipeline to predict whether the graphlet run will result in a deployed model, without even running it. The model achieves high accuracy and allows us to save up to 50% of wasted computation, without compromising graphlet runs that deploy

As an example, TFX [16] includes pipeline steps that perform different flavors of data analysis and transformation, or of dataand model-validation, both before and after the training step. The topology of the corresponding graph can be complicated. For instance, model chaining (where a model is used to generate data for another model) is becoming increasingly common, introducing model-to-model dependencies in the same pipeline. And there is the step of deploying a model after training, in a scalable serving infrastructure. Moreover, production ML pipelines often work continuously, with periodic retraining and deployment as fresh data becomes available. Overall, the steps across these pipelines interact in complex ways, and their compound effects might be hard to predict or debug, necessitating the management of provenance across them. Provenance management is one of the key value adds of endto-end ML platforms like TFX [15], MLFlow [52] or MetaFlow [2]. While there is anecdotal evidenc

performance of our proposed model.

eliable and confident assessment of model performance.

e input data used for consecutive model updates have large overlaps but also significant differences in data distribution, underlining the need to cope with data and concept drift, (d) models in each pipeline are updated 7 times per day on average, with a substantial fraction (1.12%) of pipelines updating models over 100 times a day(!), giving rise to potential instability that requires special care, (e) only one in four model retrainings results in model deployment, with the three undeployed model updates representing wasted computation, discussed more later. While our results stem from analyzing production ML pipelines at Google, due to the commonalities between TFX and other end-to-end ML platforms, as well as the adoption of TFX in other large organizations [30], we expect our findings to generalize to other production use cases and thus be of general interest. Additionally, we hope our approach to analyzing this complex corpus can serve as inspiration for studying other corpora of

eliable and confident assessment of model performance.

available foundation models.

Misconception 1: robotics foundation model serving is strictly an edge computing problem. The prevailing deployment paradigm couples each robot with an onboard System-on-Chip (SoC) or a dedicated GPU server. However, one SoC per robot is not only expensive but also provides limited performance because robot platforms often have tight power and thermal budgets [17]. Offloading inference to a dedicated GPU server leads to better performance [19], but this one-to-one serving paradigm still under-utilizes GPUs: a GPU serving only one robot cannot exploit inter-robot request batching, and in the common synchronous inference setting [6,8], the GPU remains idle while waiting for the robot to finish executing the current action and issue the next inference request. Misconception 2: the main serving objective is to minimize inference latency for a single action model. First, reliable robotic task execution often requires additional models beyond action prediction, such as high-level planning, s


## Quote


We identify 133 distinctive challenge topics in ML asset management, which we subsequently group into 16 macro-topics... The most frequently discussed macro-topics are software environment and dependency (18.89%), model deployment and serving (10.59%), and model creation and training (9%).


## Raw_Related_Work


3 Proposed task and model


## Raw_Task_Execution_Accuracy


real-world deployment.


## Raw_Definitions_And_Scope_Of_Large-Small_Model_Collaboration


In this survey, a large model refers to a high-capacity foundation model or task-general model. It is usually deployed in the cloud or on powerful edge servers. Such models often contain billions, tens of billions, or even hundreds of billions of parameters. They provide global semantic reasoning, cross-domain generalization, multimodal understanding, and long-term knowledge abstraction. Typical examples include large language models, vision-language models, large vision transformers, and multimodal foundation models [13,14]. Thus, large models mainly serve as sources of high-level reasoning and general knowledge.


## Raw_Train_&_Inference


al deployment of such models in real-time applications.


## Raw_Conclusion


Robotics foundation models are making general-purpose robots increasingly plausible for industrial deployments. We introduce ROSA, a model-agnostic RFM serving system built around three design principles: (1) shared server-scale infrastructure for higher inference performance and efficiency, (2) robotics-aware programming abstractions and system design for multi-model orchestration, and (3) factory-objectivedriven scheduling to optimize factory-level productivity. Our evaluation shows that shared GPU-pool serving improves robot-factory productivity over shared and dedicated serving baselines by 2.44× and 12.06×, respectively, while satisfying latency SLOs. While the field is evolving rapidly, we believe these design principles are general enough to accommodate future model changes, thus providing a solid foundation for future RFM serving system designs.


## Raw_Discussion


discrimination, calibration, and model fit.


## Raw_Public_Health:_Prediction_Of_U.S._Covid-19_Hospitalizations


locations between different models.


## Table


Tableau: Hardware-aware definition of large and small models in cloud-edge collaboration. The thresholds are indicative rather than absolute, since practical deployability depends on parameter count, FLOPs, memory footprint, quantization precision, latency budget, and hardware support.
| Model Category | Indicative Scale | Typical Deployment Tier Representative Hardware | Main Deployment Constraints |
| --- | --- | --- | --- | --- |
| Cloud-side large foundation model | Tens to hundreds of billions of parameters, e.g., >70 B parameters | Cloud data center or powerful edge cloud | GPU clusters, cloud accelerators, or high-memory AI servers | High memory demand, high serving cost, high energy consumption, and data transfer overhead |
| Edge-server large or medium model | Several billion to tens of billions of parameters, often quantized or sparsely activated | Edge server, industrial gateway, or regional edge cloud | Edge GPUs, server-grade NPUs, or AI acceleration cards | Limited memory, latency constraints, model loading cost, and scheduling overhead |
|  | Usually below a few billion |  |  |  |
| Lightweight small model | parameters, e.g., <3 B parameters, or larger models compressed by pruning, distillation, or INT8/INT4 | Edge device, mobile device, robot, vehicle, or smart camera | Jetson-class GPUs, mobile NPUs, embedded AI chips, or industrial controllers | Real-time latency, power budget, activation memory, thermal limits, and local adaptation capability |
|  | quantization |  |  |  |
| Tiny or embedded model | Millions to hundreds of millions of parameters, depending on the task and hardware | End device, sensor node, microcontroller, or low-power IoT device | Microcontrollers, TinyML platforms, low-power DSPs, or lightweight NPUs | Extremely limited memory, intermittent connectivity, battery lifetime, and simplified model update mechanisms |


## Raw_Case_Study


hen evaluating the models.


## Raw_Rfm_Serving_Problem_Formulation


Robot factory serving scenario. A robot factory consists of a fleet of robots controlled by a shared set of robotics foundation models. These robots may perform either the same task or different tasks, and each task may require a different composition of RFMs, such as System 1 action models, System 2 planning models, safety models, and task-monitor models. Each task also specifies its own prompts and performance requirements, including latency and throughput targets. In this setting, the goal of the RFM serving system is twofold. Basic serving requirements. First, the system must satisfy the serving requirements of each robot by (1) deploying the required model composition and (2) meeting the associated performance constraints. For example, a simple pick-andplace task may require only a System 1 action model and a task-monitor model, while a long-horizon assembly task may additionally require periodic System 2 planning as well as a safety model that runs at 2 Hz with a 500 ms latency c


## Raw_Objective_Comparison_And_Analysis_Of_Different_Algorithms


lly relevant evaluation of the model's performance.

lly relevant evaluation of the model's performance.


## Raw_Mlops


On the other hand, in addition to normal source code, ML systems bring two new components: data and model, which are code-independent and therefore maintained separately from the code. This leads to the creation of pipelines to perform the complete processing. As a result, a novel concept specific to MLOps named Continuous Training (CT) emerges, which involves automatically retraining and serving the models. Furthermore, the CI and CD concepts in MLOps differ from those in DevOps in that CI does not only include integrating new code and components but also new data, models and pipelines, and CD does not deploy a single software package, but a complete ML training and/or serving pipeline. Additionally, continuous monitoring, i.e., automatically monitoring the IT system to detect potential problems such as compliance issues and security threads and address them, is extended in MLOps by monitoring production data and model performance metrics. This enables real-time understanding of model

On the other hand, in addition to normal source code, ML systems bring two new components: data and model, which are code-independent and therefore maintained separately from the code. This leads to the creation of pipelines to perform the complete processing. As a result, a novel concept specific to MLOps named Continuous Training (CT) emerges, which involves automatically retraining and serving the models. Furthermore, the CI and CD concepts in MLOps differ from those in DevOps in that CI does not only include integrating new code and components but also new data, models and pipelines, and CD does not deploy a single software package, but a complete ML training and/or serving pipeline. Additionally, continuous monitoring, i.e., automatically monitoring the IT system to detect potential problems such as compliance issues and security threads and address them, is extended in MLOps by monitoring production data and model performance metrics. This enables real-time understanding of model