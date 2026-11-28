# Model Serving Infrastructure



## Resume


Model Serving Infrastructure

MODEL DEPLOYMENT AND SERVING

Model Deployment and Serving, explores the essential processes and architectural considerations involved in transitioning machine learning models from development environments to real-world production systems. While building accurate models is a critical step, delivering reliable predictions to end users requires robust deployment strategies, scalable infrastructure, and efficient serving mechanisms. This chapter provides a comprehensive understanding of how trained models are operationalized to generate real-time or batch predictions in diverse application settings.
 
The chapter begins by outlining deployment paradigms, including on-premise deployment, cloud-based deployment, edge deployment, and hybrid architectures. It discusses various serving methods such as RESTful APIs, microservices, containerization, serverless computing, and model-as-a-service (MaaS) platforms. Emphasis is placed on tools and frameworks that support deployment pipelines, continuous integration and continuous

Model Training Infrastructure

Integration and Deployment of Model Serving Framework at Production Scale

ML Observability Infrastructure

Biomechanical Computer Models

Feature Engineering Infrastructure

Practice-based research networks, part I: clinical laboratories to generate and translate research findings into effective patient care

CONTEXT: To improve patient care, athletic training clinicians and researchers should work together to translate research findings into clinical practice. Problems with patient care observed in clinical practice should be translated into research frameworks, where they can be studied. Practice-based research networks (PBRNs) provide a compelling model for linking clinicians and researchers so they can conduct translational research to improve patient care.
OBJECTIVE: To describe (1) the translational research model, (2) practice-based research as a mechanism for translating research findings into clinical practice, (3) the PBRN model and infrastructure, (4) the research potential using the PBRN model, and (5) protection of human participants in PBRN research.
DESCRIPTION: Translational research is the process of transforming research findings into health behavior that ultimately serves the public and attempts to bridge the gap between research and clinical practice. Practice-based research represents the final step in the translational research continuum and describes research conducted by providers in clinical practices. The PBRNs are characterized by an organizational framework that transcends a single site or study and serves as the clinical research "laboratory" for conducting comparative-effectiveness studies using patient-oriented measures. The PBRN approach to research has many benefits, including enhanced generalizability of results, pooling of resources, rapid patient recruitment, and collaborative opportunities. However, multisite research also brings challenges related to the protection of human participants and institutional review board oversight. CLINICAL AND RESEARCH ADVANTAGES: Athletic training studies frequently include relatively few participants and, consequently, are able to detect only large effects. The incidence of injury at a single site is sufficiently low that gathering enough data to adequately power a treatment study may take many years. Collaborative efforts across diverse clinical practice environments can yield larger patient samples to overcome the limitations inherent in single-site research efforts.

Standardized Reporting Systems

The Machine Learning Pipeline

Model based document and report generation for systems engineering


## Raw_Introduction


afety checking, and task progression monitoring models, which should also be considered in the serving system design. Second, action model inference latency should not be the sole optimization objective. For example, a robot factory may aim to maximize productivity, measured as total action throughput across robots, while satisfying the latency service-level objectives (SLOs) of all required model components. ROSA: efficient, reliable, and model-agnostic RFM serving. In this paper, we rethink the robot-factory serving problem through three questions: (a) what requirements arise from the robotics perspective, (b) how should serving systems be designed to satisfy these requirements, and (c) what optimization objectives should guide scheduling decisions? We argue that future RFM serving systems for robot factories should be built around three core principles, regardless of the specific models they serve: Principle 1: server-scale, shared RFM serving infrastructure. While conventional depl

available foundation models.

performance of our proposed model.

As an example, TFX [16] includes pipeline steps that perform different flavors of data analysis and transformation, or of dataand model-validation, both before and after the training step. The topology of the corresponding graph can be complicated. For instance, model chaining (where a model is used to generate data for another model) is becoming increasingly common, introducing model-to-model dependencies in the same pipeline. And there is the step of deploying a model after training, in a scalable serving infrastructure. Moreover, production ML pipelines often work continuously, with periodic retraining and deployment as fresh data becomes available. Overall, the steps across these pipelines interact in complex ways, and their compound effects might be hard to predict or debug, necessitating the management of provenance across them. Provenance management is one of the key value adds of endto-end ML platforms like TFX [15], MLFlow [52] or MetaFlow [2]. While there is anecdotal evidenc

We present our latest multimodal models from the Gemini line: Gemini 1.5 Pro and Gemini 1.5 Flash. They are members of Gemini 1.5, a new family of highly-capable multimodal models which incorporates our latest innovations in sparse and dense scaling as well as major advances in training, distillation and serving infrastructure that allow it to push the boundary of efficiency, reasoning, planning, multi-linguality, function calling and long-context performance. Gemini 1.5 models are built to handle extremely long contexts; they have the ability to recall and reason over fine-grained information from up to at least 10M tokens. This scale is unprecedented among contemporary large language models (LLMs), and enables the processing of long-form mixed-modality inputs including entire collections of documents, multiple hours of video, and almost five days long of audio.


## Insight


implications: L'article vise explicitement à susciter un débat communautaire sur les exigences des futurs outils de model serving, plutôt qu'à imposer une solution technique définitive.
La conclusion de l'article, citée textuellement dans la section originale, formule explicitement l'intention des auteurs : renforcer l'importance de la recherche et du développement sur les systèmes d'inférence ML et encourager un débat sur les exigences souhaitées pour la prochaine génération d'outils de déploiement de pipelines prédictifs. Cette posture délibérément ouverte et programmatique distingue l'article des publications techniques classiques visant à démontrer la supériorité d'une solution spécifique. Elle positionne le travail comme un point de départ pour la communauté de recherche en systèmes ML (MLOps, model serving, infrastructure ML), invitant à des contributions futures qui viendraient valider, réfuter ou affiner empiriquement les neuf desiderata proposés. Cette approche est cohérente avec le contexte de 2022, période où le domaine du model serving à grande échelle était encore en pleine structuration, sans consensus établi sur les meilleures pratiques architecturales.


## Quote


We argue that future RFM serving systems for robot factories should be built around three core principles, regardless of the specific models they serve: Principle 1: server-scale, shared RFM serving infrastructure.

We introduce ROSA, a model-agnostic RFM serving system built around three design principles: (1) shared server-scale infrastructure for higher inference performance and efficiency, (2) robotics-aware programming abstractions and system design for multi-model orchestration, and (3) factory-objective-driven scheduling to optimize factory-level productivity.


## Raw_Testing


Kubernetes Service Utilized as the infrastructure layer for hosting of model endpoints.


## Raw_Implementation_And_Deployment_Infrastructure


Figure 3 shows production deployment architecture of the proposed system. The system is deployed in seven layers of client access, CDN/edge caching, load-balanced application processing, extensive monitoring infrastructure, autonomous microservice, distributed data tier with replication and caching, to long-term storage with backup functionality. This architecture will give 99.7% uptime by using redundancy at each layer. Custom vector database is horizontally scaled and distributed on several nodes. Embedding shard index sharding stores embeddings in multiple shards according to document collection allowing parallel shard searching with result merging. The shares are replicated to two fault tolerant nodes. Index updates are executed using write-ahead logging, which guarantees consistency when multiple modifications are in progress. NVIDIA Triton Inference Server using TensorRT-optimized models has been used in model serving. Dynamic batching combines parallel requests to enhance the us


## Raw_Conclusion


Robotics foundation models are making general-purpose robots increasingly plausible for industrial deployments. We introduce ROSA, a model-agnostic RFM serving system built around three design principles: (1) shared server-scale infrastructure for higher inference performance and efficiency, (2) robotics-aware programming abstractions and system design for multi-model orchestration, and (3) factory-objectivedriven scheduling to optimize factory-level productivity. Our evaluation shows that shared GPU-pool serving improves robot-factory productivity over shared and dedicated serving baselines by 2.44× and 12.06×, respectively, while satisfying latency SLOs. While the field is evolving rapidly, we believe these design principles are general enough to accommodate future model changes, thus providing a solid foundation for future RFM serving system designs.


## Discussion


Les auteurs interprètent l'ensemble de leurs neuf desiderata comme pouvant être unifiés sous le principe de la data-centricité, qu'ils présentent comme le modèle de conception global ('overarching design pattern') optimal pour la conception des futurs systèmes de model serving ML. Cette interprétation s'inscrit en comparaison implicite avec les architectures actuelles dominées par l'orientation microservices, jugées moins adaptées à la nature intrinsèquement centrée sur les données du processus d'inférence que le paradigme alternatif du flow-based programming. Sur le plan pratique, les implications concernent directement la conception des futures plateformes MLOps et d'infrastructure ML, notamment via la recommandation du multimodel serving avec overcommit de ressources pour réduire les coûts opérationnels à grande échelle. La limite principale de cette discussion réside dans son caractère programmatique et non validé empiriquement : les auteurs ne fournissent aucune démonstration quantitative comparant la performance effective d'une architecture data-centrique/FBP par rapport aux architectures microservices existantes, laissant cette validation aux travaux futurs que l'article appelle explicitement de ses vœux.


## Raw_Gpu_Resources


Evaluation. We evaluate ROSA on both a real Franka Panda robot and synthetic multi-robot workloads replaying real robot observations. On eight NVIDIA H200 GPUs with up to 64 virtual robots, ROSA improves productivity by up to 12.06× over dedicated serving baselines that allocate either one GPU per robot or one GPU per model per robot. Even compared with shared-server baselines that use the same serving infrastructure but do not use the ROSA scheduler, ROSA improves SLO-qualified factory action throughput by up to 2.44×. Ablations show that these gains come from scheduler decisions including request-rate control, resource allocation across model components, and profiling-guided batching. In summary, our work presents an early effort toward efficient RFM serving and makes three main contributions:


## Table


Tableau: Model performance using different classifiers.


## Raw_Public_Health:_Prediction_Of_U.S._Covid-19_Hospitalizations


locations between different models.


## Raw_Models_And_Infrastructure


All four agents use the open-weight Llama-3.1-8B-Instant [33] model served via the Groq Cloud inference endpoint. Embeddings use BAAI/bge-small-en-v1.5 (Sentence-Transformers). Sparse retrieval is implemented with rank_bm25 0.2. Orchestration is a thin custom Python loop with strict JSON I/O and schema validation; no agent framework dependency is required. The retrieval, audit, and synthesis components have no GPU dependency and can be hosted on-premise alongside an institution's existing infrastructure, which is a deliberate design choice rather than a constraint: it keeps protected health information inside the institutional boundary and confines external calls to the LLM endpoint, which can itself be swapped for an on-premise open-weight deployment without code changes.


## Raw_Full_Text


tting to promote goal-
concordant care during a COVID-19 surge.
Expanded and streamlined access to hospice services in the ambulatory
setting, close collaboration with palliative care, and integration across
outpatient, inpatient, and emergency department settings are critical.
This outpatient Advance Care Planning intervention and collaborative
hospice initiative can serve as a model for other hospital centers during a
COVID-19 surge or other future public health crisis, threatening to
overwhelm our medical infrastructure.
A MEDICAL STUDENT-RUN TELEHEALTH PRIMARY CARE
CLINIC DURING THE COVID-19 PANDEMIC: PERSPECTIVES
FROM NEW YORK CITY IN MAINTAINING CARE FOR THE
UNDERSERVED.
JGIM
S381