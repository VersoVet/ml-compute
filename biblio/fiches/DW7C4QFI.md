# Feature Engineering Infrastructure



## Resume


Feature Engineering Infrastructure

Model Training Infrastructure

Model Serving Infrastructure

The Role of Data Engineering in Enabling Machine Learning and Artificial Intelligence

Machine learning (ML) and artificial intelligence (AI) systems depend heavily on high-quality, structured data to function effectively. Data engineering plays a fundamental role in creating, managing, and optimizing the pipelines and infrastructure that allow for the seamless flow of data across various stages of the ML/AI workflow. This includes the critical tasks of data ingestion, cleaning, preprocessing, and feature engineering, which ensure that the raw data is transformed into a form suitable for model training. Without solid data engineering practices, AI/ML models are prone to inaccuracies, scalability issues, and poor performance. A robust data engineering foundation is vital for enabling the development of efficient models that can scale and produce reliable results over time. This article investigates the essential role of data engineering in ensuring the success of ML/AI systems. It highlights key data engineering practices such as automation of data pipelines, efficient data storage, and management techniques that ensure data quality and reliability. The study also delves into the impact of modern architecture, including cloud-based solutions and automation tools, which help in reducing human intervention and improving the speed of model deployment. Through the examination of real-world case studies, the paper demonstrates how well-executed data engineering practices lead to faster, more accurate model development, lower operational costs, and improved scalability. Ultimately, the article emphasizes that data engineering is indispensable for organizations aiming to unlock the full potential of their AI and ML initiatives, driving innovation and competitive advantage.

ML Observability Infrastructure

Towards Accountability for Machine Learning Datasets: Practices from Software Engineering and Infrastructure

PDF - LabelBOT: A Human-in-the-Loop Classification Assis...

In marine science and engineering, growing volumes of imaging data are used in exploration and monitoring. The process of manual annotation of this data (i.e. marking and describing objects of interest with labels), to extract quantitative data or to collect many examples for AI applications, is a very time-consuming task and requires a high level of expert experience to achieve annotations of sufficient quality and consistency. To address this challenge, we introduce LabelBOT, a human-in-the-loop classification annotation assistant that supports and accelerates the annotation process by providing relevant, real-time label suggestions. Rather than replacing human annotators, LabelBOT functions as a collaborative tool to reduce repetitive work, benefiting both experts and non-experts. LabelBOT operates on 384-dimensional feature vectors extracted using the DINOv2 self-supervised model and performs classification through cosine similarity-based Approximate-Nearest Neighbors (ANN) using the Hierarchical Navigable Small World (HNSW) index for fast sub-second vector search. The system has been evaluated on two expert-annotated datasets: a marine fish imagery dataset (OBSEA) and an industrial dataset from visual marine inspections (Marine Infrastructure). It achieves 61% Top-1 and 90% Top-3 accuracy on OBSEA, and 71% Top-1 and 92% Top-3 accuracy on the Marine Infrastructure dataset. LabelBOT is fully integrated into the BIIGLE image annotation platform utilizing ONNX-runtime, for fast and efficient browser-based feature vector generation. Its responsive user interface offers immediate classification suggestions accelerating the workflow without disrupting the user's control.

Performance Engineering for Microservices

PDF - Explaining Code Risk in OSS: Towards LLM-Generated...

Open Source Software (OSS) has become a very important and crucial infrastructure worldwide because of the value it provides. OSS typically depends on contributions from developers across diverse backgrounds and levels of experience. Making safe changes, such as fixing a bug or implementing a new feature, can be challenging, especially in object-oriented systems where components are interdependent. Static analysis and defect-prediction tools produce metrics (e.g., complexity, coupling) that flag potentially fault-prone components, but these signals are often hard for contributors new or unfamiliar with the codebase to interpret. Large Language Models (LLMs) have shown strong performance on software engineering tasks such as code summarization and documentation generation. Building on this progress, we investigate whether LLMs can translate faultprediction metrics into clear, human-readable risk explanations and actionable guidance to help OSS contributors plan and review code modifications. We outline explanation types that an LLM-generated assistant could provide (descriptive, contextual, and actionable explanations). We also outline our next steps to assess usefulness through a task-based study with OSS contributors, comparing metric-only baselines to LLM-generated explanations on decision quality, time-to-completion, and error rates.

A deep learning pipeline for semantic facade segmentation

The Geometry of Distribution Shift: Topological and Information-Theoretic Invariants for Detecting Regime Change

Abstract:
This book develops an integrated framework for studying distribution shift as a geometric, statistical, and governance problem rather than as a narrow failure of model fit. The manuscript argues that regime change becomes intelligible when shifts are represented through invariants that preserve structural information across domains, scales, and decision settings. Topological summaries identify persistent relational features of data manifolds, while information-theoretic quantities characterise uncertainty, dependence, and irreversibility under evolving environments. Together these tools support a research programme in which explanation, causal reasoning, prediction, and operational deployment are evaluated through common design principles: explicit assumptions, robust validation, reproducibility, and public accountability. Across five chapters, the text develops conceptual foundations, causal and explanatory modeling strategies, predictive machine learning workflows, scalable analytics infrastructures, and sectoral applications linked to governance and policy. The resulting manuscript is intended for researchers designing shift-aware studies, practitioners building trustworthy analytical systems, and policymakers assessing the institutional consequences of automated decisions under uncertainty. By treating regime change as a measurable transformation in geometry, information, and action, the book offers a coherent basis for developing models, metrics, protocols, and governance instruments that remain useful when real-world conditions cease to resemble the past.
Keywords
distribution shift, regime change, topology, information theory, invariants, causal inference, statistical modeling, machine learning, generalization, uncertainty quantification, trustworthiness, big data engineering, reproducibility, MLOps, scalable analytics, governance, policy evaluation, domain adaptation

FeAture Explorer (FAE): A tool for developing and comparing radiomics models.

In radiomics studies, researchers usually need to develop a supervised machine learning model to map image features onto the clinical conclusion. A classical machine learning pipeline consists of several steps, including normalization, feature selection, and classification. It is often tedious to find an optimal pipeline with appropriate combinations. We designed an open-source software package named FeAture Explorer (FAE). It was programmed with Python and used NumPy, pandas, and scikit-learning modules. FAE can be used to extract image features, preprocess the feature matrix, develop different models automatically, and evaluate them with common clinical statistics. FAE features a user-friendly graphical user interface that can be used by radiologists and researchers to build many different pipelines, and to compare their results visually. To prove the effectiveness of FAE, we developed a candidate model to classify the clinical-significant prostate cancer (CS PCa) and non-CS PCa usin


## Raw_Full_Text


sing to analytics and deployment. It supports flexible, maintainable, and scalable data science pipelines. 
The DSI stack aligns with the Double Diamond design model (https://www.designcouncil.org.uk/our-resources/the-double-diamond/). Lower layers 
focus on “Doing the right things”—data gathering and integration—, while upper layers emphasize “Doing things right”—curation, iteration, deployment. 
(B) Visualization of the roles and involvement of data scientists versus data engineers across the DSI stack. While data scientists are predominantly 
active in the human-oriented, upper layers of feature engineering, model development, and deployment, data engineers are primarily engaged in the 
machine-oriented, foundational layers involving warehousing, compute, and toolchains. This panel highlights the complementary skill sets necessary 
for an effective and robust data science infrastructure.

erates
nearly cost-free region proposals in a fully learnable manner.
Feature Pyramid Network (FPN) [39] is another devel-
opment within this family of methods, designed to enhance
object detection across multiple scales by constructing a
multi-level feature representation. Instead of relying solely
on the deepest layers of a convolutional backbone, where
semantic information is rich but spatial resolution is poor,
FPN introduces a top-down pathway with lateral connections.
This structure combines high-level semantic features with
lower-level spatial details, generating a set of feature maps
at different resolutions. By doing so, FPN enables detectors
to effectively recognize both small and large objects. It was
typically integrated into architectures such as R-CNN, where
it contributed to substantial improvements in detection
performance.
Although two-stage methods achieve high detection accu-
racy, and despite efforts to reduce their computational burden,
their architectural complexi


## Raw_High-Level_Architecture


The ZSM framework features a closed-control loop for managing 6G services, as illustrated in Fig. 6 As shown in Fig. 6.1, the design of the NMS consists of three stages: (i) Monitoring System (MS), the MS collects KPIs from the 6G infrastructure, including network latency, packet loss, and resource usage metrics. These KPIs are essential for the Anomaly Detection Engines (ADEs) to identify anomalies; (ii) ADEs, the ADEs use AI to detect anomalies and XAI to provide numerical explanations. Each ADE focuses on specific anomalies, such as QoS issues or security threats, and uses XAI to explain feature contributions; (iii) Analytics Engine (AE), the AE processes outputs from the ADEs, using an LLM to reason about predictions and explanations. It provides comprehensive explanations for root causes and suggests actions. If ZSM is enabled, the LLM can autonomously execute these actions without human intervention.

The ZSM framework features a closed-control loop for managing 6G services, as illustrated in Fig. 6 As shown in Fig. 6.1, the design of the NMS consists of three stages: (i) Monitoring System (MS), the MS collects KPIs from the 6G infrastructure, including network latency, packet loss, and resource usage metrics. These KPIs are essential for the Anomaly Detection Engines (ADEs) to identify anomalies; (ii) ADEs, the ADEs use AI to detect anomalies and XAI to provide numerical explanations. Each ADE focuses on specific anomalies, such as QoS issues or security threats, and uses XAI to explain feature contributions; (iii) Analytics Engine (AE), the AE processes outputs from the ADEs, using an LLM to reason about predictions and explanations. It provides comprehensive explanations for root causes and suggests actions. If ZSM is enabled, the LLM can autonomously execute these actions without human intervention.


## Raw_Financing_Data_Pipeline


(1) sector filtering to retain infrastructure-relevant records;


## Table


Tableau: Association between Motivation and Requirement. The motivation and requirement association matrix reveals structured request patterns. Development Delivery strongly associates with Documentation Improvement (d ij = 13.01, χ 2 ij = 130.91, log OR(HA) = 3.27) and Infrastructure Optimization (d ij = 7.68), suggesting demand for clearer guides and stable infrastructure. Model Adaptation concentrates on Integration Requirement (d ij = 10.9), reflecting demand for connections to diverse model providers and vendor APIs. Framework level results show consistent design-related patterns: in AutoGen, Model Adaptation strongly associates with Integration Requirement (d ij = 8.26), aligning with dialogue-centered multi agent collaboration; in CrewAI, Development Delivery strongly associates with Documentation Improvement (d ij = 9.75), suggesting stronger demand for engineering guidance. Our findings show that agent framework quality assurance should jointly consider failure causes, symptoms, developer requests, and lifecycle stages. Findings 1 and 2 reveal semantic interface faults and silent functional failures. Findings 3, 4, and 7 highlight execution centered concentration and stage specific patterns. Findings 5, 6 and 8 show that developer requests offer structured signals for framework evolution. These results suggest the following implications. Framework Maintainers. Findings 1 and 4 show that API, configuration, parsing, and serialization causes dominate many failures and vary across lifecycle stages. Maintainers should prioritize stable interface contracts, clearer configuration diagnostics, provider compatibility checks, and robust handling of states and structured outputs. Findings 5 and 6 further suggest that requests for orchestration expressiveness, development delivery, model adaptation, tool ecosystem support, and feature enhancement should guide framework evolution. Framework Users. Findings 1 and 2 indicate that many failures occur at API, configuration, schema, state, and output boundaries, and often appear as incorrect or missing results rather than crashes. Users should check API versions, provider settings, tool schemas, serialized states, and execution traces, and validate tool calls, state transitions, structured outputs, and final results. Testing Researchers. Findings 1, 2, and 4 suggest testing beyond crash centered and tensor level techniques. API issues motivate version aware API sequence testing; parsing errors motivate mutation of JSON objects, tool call payloads, and schema constrained responses; serialization errors motivate round trip state testing; incorrect functionality motivates execution trace replay and semantic output validation; and misconfiguration motivates configuration mutation with diagnostic and graceful failure oracles.
| Association across Lifecycle Stages. Mapping motivations |
| --- |
| and requirements onto lifecycle stages reveals stage-specific |
| request signatures. In Agent Initialization, Documentation |
| Improvement shows a strong association (d ij = 6.95, |
| χ 2 ij = 41.12, log OR(HA) = 1.95), suggesting demand |
| for configuration guides and quickstart materials during |
| environment, credential, dependency, and initial agent setup. |
| Other stage associations provide useful but more tentative |
| signals because some stage-level cells contain limited samples. |
| Evolution associates with Development Delivery (d ij = 4.33, |
| χ 2 ij = 14.82, log OR(HA) = 1.36), suggesting that requests |
| tend to emphasize delivery efficiency and engineering conti- |
| nuity during migration, updates, and long-term adaptation. |
| Finding 8: Developer facing requests exhibit structured |
| associations among motivations, requirements, and |
| lifecycle stages. Development Delivery aligns with |
| documentation and infrastructure needs, while Model |
| Adaptation aligns with integration needs. These patterns |
| suggest that framework maintenance should organize fea- |
| ture requests by motivation, requirement type, and lifecycle |
| context rather than treating them as isolated backlog items. |
| V. DISCUSSION |
| A. Implications |

Tableau: Association between Motivation and Requirement. The motivation and requirement association matrix reveals structured request patterns. Development Delivery strongly associates with Documentation Improvement (d ij = 13.01, χ 2 ij = 130.91, log OR(HA) = 3.27) and Infrastructure Optimization (d ij = 7.68), suggesting demand for clearer guides and stable infrastructure. Model Adaptation concentrates on Integration Requirement (d ij = 10.9), reflecting demand for connections to diverse model providers and vendor APIs. Framework level results show consistent design-related patterns: in AutoGen, Model Adaptation strongly associates with Integration Requirement (d ij = 8.26), aligning with dialogue-centered multi agent collaboration; in CrewAI, Development Delivery strongly associates with Documentation Improvement (d ij = 9.75), suggesting stronger demand for engineering guidance. Our findings show that agent framework quality assurance should jointly consider failure causes, symptoms, developer requests, and lifecycle stages. Findings 1 and 2 reveal semantic interface faults and silent functional failures. Findings 3, 4, and 7 highlight execution centered concentration and stage specific patterns. Findings 5, 6 and 8 show that developer requests offer structured signals for framework evolution. These results suggest the following implications. Framework Maintainers. Findings 1 and 4 show that API, configuration, parsing, and serialization causes dominate many failures and vary across lifecycle stages. Maintainers should prioritize stable interface contracts, clearer configuration diagnostics, provider compatibility checks, and robust handling of states and structured outputs. Findings 5 and 6 further suggest that requests for orchestration expressiveness, development delivery, model adaptation, tool ecosystem support, and feature enhancement should guide framework evolution. Framework Users. Findings 1 and 2 indicate that many failures occur at API, configuration, schema, state, and output boundaries, and often appear as incorrect or missing results rather than crashes. Users should check API versions, provider settings, tool schemas, serialized states, and execution traces, and validate tool calls, state transitions, structured outputs, and final results. Testing Researchers. Findings 1, 2, and 4 suggest testing beyond crash centered and tensor level techniques. API issues motivate version aware API sequence testing; parsing errors motivate mutation of JSON objects, tool call payloads, and schema constrained responses; serialization errors motivate round trip state testing; incorrect functionality motivates execution trace replay and semantic output validation; and misconfiguration motivates configuration mutation with diagnostic and graceful failure oracles.
| Association across Lifecycle Stages. Mapping motivations |
| --- |
| and requirements onto lifecycle stages reveals stage-specific |
| request signatures. In Agent Initialization, Documentation |
| Improvement shows a strong association (d ij = 6.95, |
| χ 2 ij = 41.12, log OR(HA) = 1.95), suggesting demand |
| for configuration guides and quickstart materials during |
| environment, credential, dependency, and initial agent setup. |
| Other stage associations provide useful but more tentative |
| signals because some stage-level cells contain limited samples. |
| Evolution associates with Development Delivery (d ij = 4.33, |
| χ 2 ij = 14.82, log OR(HA) = 1.36), suggesting that requests |
| tend to emphasize delivery efficiency and engineering conti- |
| nuity during migration, updates, and long-term adaptation. |
| Finding 8: Developer facing requests exhibit structured |
| associations among motivations, requirements, and |
| lifecycle stages. Development Delivery aligns with |
| documentation and infrastructure needs, while Model |
| Adaptation aligns with integration needs. These patterns |
| suggest that framework maintenance should organize fea- |
| ture requests by motivation, requirement type, and lifecycle |
| context rather than treating them as isolated backlog items. |
| V. DISCUSSION |
| A. Implications |


## Quote


We employed a feature engineering technique to extract and select the most important features from the IMUs' acceleration and angular velocity data to enhance the models' performance.

we introduce multiple innovative network structures, including the Frequency Domain Similarity-Gated Selection Vision Transformer and the Mixed-Scale Frequency Domain Feedforward Network. These structures leverage gating operations, parameter matrices, and frequency domain fusion methods to effectively integrate shallow and deep information


## Raw_Image_Discovery_Infrastructure


The API offers JSON responses, which is the standard for modern APIs, is straight forward to consume by the UI, has the advantage of human readability and is also the best fit for our Solr-backed infrastructure. As the API gains traction and users require other formats, new response types can be evaluated and provided. The approach used to create the data model for the Annotation and Image Markup project [20] has been applied to PhIS. The implementation is in Java and the query functionality is primarily via Solr. Solr is built upon Lucene [19], which is an open source indexing and search engine. Lucenebased technology powers a number of existing image repositories, e.g., OMERO and Yale Image Finder both use Lucene to search for images. The authors have experience of using Solr to build image repositories from their work on the IMPC portal. Solr offers fast, flexible, robust, open source search solutions with scaling options such as Solr cloud. Through a varied array of features Solr e


## Raw_Interpretation


features to assess hypotheses about functional integration.


## Insight


methodology: Les modules de feature engineering exploitent les capacités de calcul distribué d'Apache Spark pour transformer les données brutes en variables analytiques exploitables par les algorithmes d'apprentissage automatique, tout en maintenant une traçabilité complète (lineage) de l'ensemble des transformations appliquées.

methodology: Le pipeline proposé associe un FCN léger agissant comme pré-processeur entraînable, qui normalise les images d'entrée, à un FC-ResNet profond de plus de 100 couches réalisant un raffinement itératif de la segmentation.


## Raw_Comparison_Between_Mi_And_Research_Software_For_Artifacts


• EURISE (European Research Infrastructure Software Engineers') Network Technical Reference (Thiel, 2020),