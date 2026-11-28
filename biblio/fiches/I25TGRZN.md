# Decentralized Real-Time Anomaly Detection in Cyber-Physical Production Systems under Industry Constraints.



## Resume


Decentralized Real-Time Anomaly Detection in Cyber-Physical Production Systems under Industry Constraints.

Anomaly detection is essential for realizing modern and secure cyber-physical production systems. By detecting anomalies, there is the possibility to recognize, react early, and in the best case, fix the anomaly to prevent the rise or the carryover of a failure throughout the entire manufacture. While current centralized methods demonstrate good detection abilities, they do not consider the limitations of industrial setups. To address all these constraints, in this study, we introduce an unsupervised, decentralized, and real-time process anomaly detection concept for cyber-physical production systems. We employ several 1D convolutional autoencoders in a sliding window approach to achieve adequate prediction performance and fulfill real-time requirements. To increase the flexibility and meet communication interface and processing constraints in typical cyber-physical production systems, we decentralize the execution of the anomaly detection into each separate cyber-physical system. The

Panda: Unsupervised Pelvic Anomaly Detection for Real-Time MR Imaging

Female pelvic diseases remain an under researched area characterized by often delayed diagnosis. While pelvic MRI offers superior soft-tissue contrast for diagnosis and image-guided procedures, real-time anomaly detection remains challenging due to physiological motion, tissue deformation, and instrument artifacts. Existing supervised approaches are impractical, as adverse events are rare, heterogeneous, and difficult to annotate. We present a Dinomaly-based unsupervised anomaly detection framework adapted for pelvic MRI that learns normative representations from healthy cases and flags deviations without requiring labels. Our approach leverages a frozen DINOv3 Vision Transformer encoder combined with a noisy MLP bottleneck and Linear Attention decoder to prevent identity mapping while maintaining computational efficiency. Anomalies are localized via per-token cosine distance between encoder and decoder representations, yielding spatial anomaly maps that provide immediate feedback at t

PDF - Agentic and LLM-Based Multimodal Anomaly Detection...

Anomaly detection is crucial in maintaining the safety, reliability, and optimal performance of complex systems across diverse domains, such as industrial manufacturing, cybersecurity, and autonomous systems. While conventional methods typically handle single data modalities, recently, there has been an increase in the application of multimodal detection in dynamic real-world environments. This paper presents a comprehensive review of recent research at the intersection of agentic artificial intelligence and large languagebased multimodal anomaly detection. We systematically analyze and categorize existing studies based on the agent architecture, reasoning capabilities, tool integration, and modality scope. The main contribution of this work is a novel taxonomy that unifies agentic and multimodal anomaly detection methods, alongside benchmark datasets, evaluation methods, key challenges, and mitigation strategies. Furthermore, we identify major open issues, including data alignment, scalability, reliability, explainability, and evaluation standardization. Finally, we outline future research directions, with a particular emphasis on trustworthy autonomous agents, efficient multimodal fusion, human-in-the-loop systems, and real-world deployment in safety-critical applications.

Agentic and LLM-Based Multimodal Anomaly Detection: Architectures, Challenges, and Prospects.

Anomaly detection is crucial in maintaining the safety, reliability, and optimal performance of complex systems across diverse domains, such as industrial manufacturing, cybersecurity, and autonomous systems. While conventional methods typically handle single data modalities, recently, there has been an increase in the application of multimodal detection in dynamic real-world environments. This paper presents a comprehensive review of recent research at the intersection of agentic artificial intelligence and large language-based multimodal anomaly detection. We systematically analyze and categorize existing studies based on the agent architecture, reasoning capabilities, tool integration, and modality scope. The main contribution of this work is a novel taxonomy that unifies agentic and multimodal anomaly detection methods, alongside benchmark datasets, evaluation methods, key challenges, and mitigation strategies. Furthermore, we identify major open issues, including data alignment, s


## Synthese


Cette étude valide expérimentalement un concept de détection d'anomalies en temps réel, décentralisé et non supervisé, appliqué à un système de production cyber-physique (CPPS) réel, en le confrontant aux exigences industrielles définies dans l'énoncé du problème. L'approche repose exclusivement sur des données de processus régulières issues des capteurs et actionneurs de chaque CPS, sans nécessiter de données anomales, d'ingénierie de caractéristiques manuelle ni d'expertise préalable, le modèle étant généré et ajusté de façon entièrement automatisée via un fichier de configuration. La méthode s'appuie sur des technologies de communication industrielles standard et externalise les tâches computationnellement intensives vers une unité de traitement backend, ce qui permet de contourner les contraintes de ressources propres à chaque CPS. Dans le dispositif expérimental, le processus simulé n'a pas dépassé une consommation mémoire de 350 Mo ni une charge CPU de 12 %, démontrant la faisabilité de l'approche sous des contraintes matérielles réalistes. Sur la base de ces résultats expérimentaux, le concept proposé satisfait l'ensemble des exigences industrielles définies dans la section consacrée à l'énoncé du problème.

Cette étude valide expérimentalement un concept de détection d'anomalies en temps réel, décentralisé et non supervisé, appliqué à un système de production cyber-physique (CPPS) réel, en le confrontant aux exigences industrielles définies dans l'énoncé du problème. L'approche repose exclusivement sur des données de processus régulières issues des capteurs et actionneurs de chaque CPS, sans nécessiter de données anomales, d'ingénierie de caractéristiques manuelle ni d'expertise préalable, le modèle étant généré et ajusté de façon entièrement automatisée via un fichier de configuration. La méthode s'appuie sur des technologies de communication industrielles standard et externalise les tâches computationnellement intensives vers une unité de traitement backend, ce qui permet de contourner les contraintes de ressources propres à chaque CPS. Dans le dispositif expérimental, le processus simulé n'a pas dépassé une consommation mémoire de 350 Mo ni une charge CPU de 12 %, démontrant la faisabilité de l'approche sous des contraintes matérielles réalistes. Sur la base de ces résultats expérimentaux, le concept proposé satisfait l'ensemble des exigences industrielles définies dans la section consacrée à l'énoncé du problème. La conclusion de cet article établit qu'un concept de détection d'anomalies décentralisé, non supervisé et en temps réel a été appliqué avec succès dans un système cyber-physique de production (CPPS) industriel réel, permettant de détecter les anomalies dans l'ensemble des processus séparés de chaque système cyber-physique (CPS) sans qu'aucune unité de calcul supplémentaire ne soit nécessaire. Le modèle est généré et ajusté de manière entièrement automatisée, sans requérir de connaissance experte préalable sur les données anormales, et les contraintes de faisabilité en environnement industriel ont été respectées, avec une consommation mémoire maximale de 350 Mo et une charge CPU maximale de 12 %. Les auteurs reconnaissent toutefois plusieurs limites: la validation a été menée sur un seul CPPS avec un nombre restreint de CPS, la sélection du modèle repose uniquement sur deux paramètres (la valeur de perte et la structure du modèle résultant) sans garantir le choix du meilleur modèle, et certaines anomalies de processus (par exemple un changement du nombre global de conteneurs par rapport au processus appris) demeurent indétectables par l'approche actuelle. Les pistes de recherche future incluent l'extension à davantage de CPS et de scénarios, l'adaptation aux contraintes matérielles et logicielles réelles des CPS, l'amélioration des méthodes d'évaluation et de sélection des modèles, ainsi que l'enrichissement de la sortie de détection avec des informations contextuelles supplémentaires pour l'opérateur.

La détection d'anomalies s'impose comme un enjeu majeur pour la fiabilité, la sécurité et la performance de systèmes complexes dans des domaines variés tels que l'industrie manufacturière, la finance, la santé, la cybersécurité et les systèmes autonomes. Alors que les approches conventionnelles et les méthodes d'apprentissage profond reposent généralement sur une modalité unique et un profil de normalité fixe, l'augmentation de la complexité et du volume des données a favorisé l'émergence de la détection d'anomalies multimodale, qui fusionne des sources hétérogènes (image, audio, thermique, capteurs 3D) pour améliorer la robustesse de détection. Parallèlement, l'essor de l'IA agentique introduit des systèmes autonomes capables de raisonner, planifier et utiliser des outils, notamment via des agents fondés sur des grands modèles de langage (LLM), qui intègrent contexte, raisonnement en chaîne de pensée et interrogation de sources multiples pour affiner les critères d'anomalie. Sur le plan méthodologique, les approches de fusion multimodale se distinguent selon le niveau auquel les modalités sont combinées (fusion précoce, intermédiaire ou tardive) et selon l'opération de combinaison employée. Cette synthèse s'appuie sur une revue systématique de la littérature qui propose une taxonomie unifiée des méthodes de détection d'anomalies agentique et multimodale, tout en identifiant des défis ouverts majeurs : alignement des données, scalabilité, fiabilité, explicabilité et standardisation de l'évaluation.

La détection d'anomalies s'impose comme un enjeu majeur pour la fiabilité, la sécurité et la performance de systèmes complexes dans des domaines variés tels que l'industrie manufacturière, la finance, la santé, la cybersécurité et les systèmes autonomes. Alors que les approches conventionnelles et les méthodes d'apprentissage profond reposent généralement sur une modalité unique et un profil de normalité fixe, l'augmentation de la complexité et du volume des données a favorisé l'émergence de la détection d'anomalies multimodale, qui fusionne des sources hétérogènes (image, audio, thermique, capteurs 3D) pour améliorer la robustesse de détection. Parallèlement, l'essor de l'IA agentique introduit des systèmes autonomes capables de raisonner, planifier et utiliser des outils, notamment via des agents fondés sur des grands modèles de langage (LLM), qui intègrent contexte, raisonnement en chaîne de pensée et interrogation de sources multiples pour affiner les critères d'anomalie. Sur le plan méthodologique, les approches de fusion multimodale se distinguent selon le niveau auquel les modalités sont combinées (fusion précoce, intermédiaire ou tardive) et selon l'opération de combinaison employée. Cette synthèse s'appuie sur une revue systématique de la littérature qui propose une taxonomie unifiée des méthodes de détection d'anomalies agentique et multimodale, tout en identifiant des défis ouverts majeurs : alignement des données, scalabilité, fiabilité, explicabilité et standardisation de l'évaluation. Cette revue conclut que la détection d'anomalies connaît une transition majeure, passant de méthodes unimodales et statiques vers des architectures combinant fusion multimodale et raisonnement agentique, afin de répondre à la complexité et à l'hétérogénéité croissantes des environnements réels. Les auteurs proposent une taxonomie originale classant les systèmes de détection d'anomalies agentiques selon leur architecture, leurs capacités de raisonnement et l'étendue de leurs modalités, tout en recensant les benchmarks, outils et jeux de données structurant ce champ émergent. Plusieurs défis persistants sont identifiés, notamment l'alignement des données entre modalités, la scalabilité, la fiabilité, l'explicabilité et l'absence de standards d'évaluation communs. Les auteurs recommandent que les recherches futures se concentrent sur des stratégies de fusion adaptatives, une conception d'agents ancrée dans la théorie, ainsi que des déploiements sécurisés et explicables, afin de fonder la prochaine génération de systèmes de détection à la fois perceptuellement riches et autonomes.


## Methodologie


Cette étude valide expérimentalement un concept de détection d'anomalies en temps réel, décentralisé et non supervisé, appliqué à un système de production cyber-physique (CPPS) réel, en le confrontant aux exigences industrielles définies dans l'énoncé du problème. L'approche repose exclusivement sur des données de processus régulières issues des capteurs et actionneurs de chaque CPS, sans nécessiter de données anomales, d'ingénierie de caractéristiques manuelle ni d'expertise préalable, le modèle étant généré et ajusté de façon entièrement automatisée via un fichier de configuration. La méthode s'appuie sur des technologies de communication industrielles standard et externalise les tâches computationnellement intensives vers une unité de traitement backend, ce qui permet de contourner les contraintes de ressources propres à chaque CPS. Dans le dispositif expérimental, le processus simulé n'a pas dépassé une consommation mémoire de 350 Mo ni une charge CPU de 12 %, démontrant la faisabilité de l'approche sous des contraintes matérielles réalistes. Sur la base de ces résultats expérimentaux, le concept proposé satisfait l'ensemble des exigences industrielles définies dans la section consacrée à l'énoncé du problème.

La détection d'anomalies s'impose comme un enjeu majeur pour la fiabilité, la sécurité et la performance de systèmes complexes dans des domaines variés tels que l'industrie manufacturière, la finance, la santé, la cybersécurité et les systèmes autonomes. Alors que les approches conventionnelles et les méthodes d'apprentissage profond reposent généralement sur une modalité unique et un profil de normalité fixe, l'augmentation de la complexité et du volume des données a favorisé l'émergence de la détection d'anomalies multimodale, qui fusionne des sources hétérogènes (image, audio, thermique, capteurs 3D) pour améliorer la robustesse de détection. Parallèlement, l'essor de l'IA agentique introduit des systèmes autonomes capables de raisonner, planifier et utiliser des outils, notamment via des agents fondés sur des grands modèles de langage (LLM), qui intègrent contexte, raisonnement en chaîne de pensée et interrogation de sources multiples pour affiner les critères d'anomalie. Sur le plan méthodologique, les approches de fusion multimodale se distinguent selon le niveau auquel les modalités sont combinées (fusion précoce, intermédiaire ou tardive) et selon l'opération de combinaison employée. Cette synthèse s'appuie sur une revue systématique de la littérature qui propose une taxonomie unifiée des méthodes de détection d'anomalies agentique et multimodale, tout en identifiant des défis ouverts majeurs : alignement des données, scalabilité, fiabilité, explicabilité et standardisation de l'évaluation.


## Conclusion


The paper presents a fast and decentralized anomaly detection concept for CPPS that is configurable and feasible under the limitations of commonly used CPPSs in industrial environments. Decentralization removes the need for additional computational units, and the generated models allow fast, performant integration with anomaly detection executed and evaluated immediately during production. The model is generated and tuned in a fully automated fashion with no expert knowledge about anomalous data needed. Overall, the experiments show that each model achieves stable and accurate results, presenting a promising approach for decentralized and fast anomaly detection in CPPSs under industry constraints.


## Discussion


La conclusion de cet article établit qu'un concept de détection d'anomalies décentralisé, non supervisé et en temps réel a été appliqué avec succès dans un système cyber-physique de production (CPPS) industriel réel, permettant de détecter les anomalies dans l'ensemble des processus séparés de chaque système cyber-physique (CPS) sans qu'aucune unité de calcul supplémentaire ne soit nécessaire. Le modèle est généré et ajusté de manière entièrement automatisée, sans requérir de connaissance experte préalable sur les données anormales, et les contraintes de faisabilité en environnement industriel ont été respectées, avec une consommation mémoire maximale de 350 Mo et une charge CPU maximale de 12 %. Les auteurs reconnaissent toutefois plusieurs limites: la validation a été menée sur un seul CPPS avec un nombre restreint de CPS, la sélection du modèle repose uniquement sur deux paramètres (la valeur de perte et la structure du modèle résultant) sans garantir le choix du meilleur modèle, et certaines anomalies de processus (par exemple un changement du nombre global de conteneurs par rapport au processus appris) demeurent indétectables par l'approche actuelle. Les pistes de recherche future incluent l'extension à davantage de CPS et de scénarios, l'adaptation aux contraintes matérielles et logicielles réelles des CPS, l'amélioration des méthodes d'évaluation et de sélection des modèles, ainsi que l'enrichissement de la sortie de détection avec des informations contextuelles supplémentaires pour l'opérateur.


## Insight


efficacy: Le concept décentralisé de détection d'anomalies non supervisée en temps réel a été validé avec succès sur un CPPS industriel réel, détectant les anomalies dans tous les processus distincts de chaque système cyber-physique sans nécessiter d'infrastructure de calcul additionnelle.

limitations: Bien que performant sur des données hors ligne, l'algorithme proposé nécessite un développement supplémentaire avant de pouvoir être appliqué à la détection d'anomalie en temps réel dans les architectures microservice.


## Quote


The concept is configurable and feasible to apply anomaly detection in different use cases under the limitations of commonly used CPPSs in industrial environments.

Modern systems often have heterogeneous sensors (e.g., image, audio, thermal, etc.), and fusing their information can improve robustness [25,26]. Lin et al. [27] present unsupervised industrial anomaly detection that integrates RGB images with 3D scans and yields much better performance than either alone.

By outsourcing the process-intensive tasks to the processing unit backend, the concept enables the application of anomaly detection for the CPPS, even with the processing limitation and constraints of each CPS. In our experimental setup, the simulated process reaches a maximum consumption of 350MB while not exceeding a maximum of 12% CPU load.


## Raw_Introduction


Anomaly detection is becoming increasingly crucial in ensuring the reliability, security, and optimal performance of complex systems across a wide range of domains. From industrial manufacturing [1,2] and financial services [3] to healthcare [4], cybersecurity [5][6][7][8][9], and autonomous systems [10], the early identification of abnormal patterns plays a vital role in preventing costly failures, supporting timely decision-making, and mitigating risks. At its core, anomaly detection involves identifying data patterns that deviate from expected or normal behavior [11,12]. These anomalies often signify critical events or faults; for instance, unusual network traffic may suggest a cyberattack [5,13], aberrant sensor readings could indicate impending equipment failure [14,15], and outlier financial transactions might reveal fraudulent activity [16,17]. Because anomalies typically represent rare but significant occurrences, anomaly detection has been extensively studied in the past few y

. [27] present unsupervised industrial anomaly detection that integrates RGB images with 3D scans and yields much better performance than either alone. Similarly, Li et al. [28] introduce MulSen-AD, a multi-sensor anomaly dataset that unifies RGB cameras, laser scans, and infrared thermography. Other domains show analogous trends: in robotics, for example, anomaly detectors now combine proprioceptive signals (forces, motions) with visual language models to capture both mechanical and environmental failures [29]. In surveillance, the fusion of video and audio cues has been explored to capture anomalies that are invisible in vision alone. In general, modern anomaly detection increasingly relies on multimodal inputs to capture complex anomalies that single sensors might miss [28].


## Raw_Real-Time_Inference_And_Scalability


For several practical applications (e.g., security monitoring, autonomous driving), anomaly detection must operate under strict latency and throughput constraints. Complex agent frameworks can be computationally expensive, limiting their real-time use. Recent work has highlighted that detectors often involve very large networks, which are not suitable for cost-effective real-time applications [116]. A promising future direction is model compression and efficiency enhancement. Techniques such as knowledge distillation have demonstrated the ability to transfer anomaly detection capabilities from a heavy teacher model to a lightweight student, achieving similar accuracy with dramatically fewer parameters. Future work should explore dynamic model cascades, online model adaptation for data streams, and hardware-friendly implementations (e.g., via model quantization or edge computing) to ensure scalability.


## Table


Tableau: Input variables used for anomaly detection and their physical interpretation.

Tableau: Key challenges in multimodal/agentic anomaly detection and prospective research directions.
| Challenge | Current Solution | Future Directions |
| --- | --- | --- |
|  |  | Advanced conditional generation |
| Data scarcity | Synthetic anomaly generation via GANs/diffusion, data augmentation | (text/prompts), hybrid GAN-diffusion approaches, |
|  |  | few-shot simulation |
| Modality alignment | Cross-modal embeddings (CLIP, contrastive losses), feature fusion layers | Unified multimodal representations (transformers), dynamic fusion strategies, multimodal foundation models |
| LLM domain mismatch | Prompt engineering, few-shot normal exemplars, rule-based prompting | Domain-adapted LLMs, hybrid neuro-symbolic systems, anomaly-aware fine-tuning |
|  | Knowledge distillation (LLM to | Model compression, efficient LLM |
| Real-time operation and scalability | lightweight student), fast/slow | architectures, adaptive |
|  | pipelines | inference scheduling |
|  |  | Comprehensive multimodal AD |
| Benchmarking and evaluation | Emerging datasets (MMAD, AnoVox) | benchmarks and metrics, |
|  |  | standardized anomaly taxonomies |
| Theoretical foundations | Ad hoc frameworks (e.g., graph models for multi-agent systems) | Formal analysis of LLM-agent behavior, robustness theory, multi-agent anomaly theory |
| 6.1. Data Scarcity |  |


## Raw_•


Design and implementation of a prioritized IoT architecture that enables reliable near-real-time monitoring under constrained energy and bandwidth conditions. • Application of an unsupervised anomaly detection strategy leveraging differential temperature features (∆T) to identify abnormal operating conditions without labeled data.


## Raw_Discussion


reported for anomaly-aware monitoring in safety-critical applications [54].


## Raw_Multimodal_Datasets_And_Benchmarks


c and multimodal anomaly detection systems provide robust anomaly detection, their deployment faces challenges, including heterogeneous data fusion, data scarcity, and high inference costs [110]. LLM-based agentic pipelines compound these issues with added complexity surrounding agent coordination, trust, and security [41]. This section outlines key challenges, solutions, and future research directions. Table 7, presents a summary of main challenges in multimodal/agentic anomaly detection and prospective research directions. Anomalies are inherently rare, leading to severe data imbalances and the scarcity of labeled examples for training. This scarcity impedes the learning of robust detectors and often biases models toward the abundant normal patterns. A promising solution to such a problem is synthetic anomaly generation using generative models. Early approaches employed GANs to perturb or reconstruct normal data, thereby creating pseudo-anomalies that enrich the training distribution


## Raw_Ai-Based_Anomaly_Detection_Method


Table 7 lists the input variables employed in the anomaly detection process along with their physical interpretation. In addition to absolute temperature measurements, derived quantities such as the temperature difference between contact and ambient conditions (∆T) were included. The use of ∆T provides a quantitative means to decouple localized thermal effects from global environmental temperature variations and reduces sensitivity to transient contact-pressure changes or purely mechanical artifacts.


## Raw_Multimodal_Augmentation


Multimodal generative frameworks augment anomaly detection pipelines by simulating rare or hard-to-label anomalies using domain knowledge and conditional generation. https://doi.org/10.3390/s26082330


## Raw_Contact_Temperature


Importantly, anomalous detections were required to exhibit temporal persistence and physical coherence with the system state, such as consistency with motion or stationary phases, rather than appearing as isolated spikes. This criterion further mitigates the influence of momentary contact-mechanics artifacts and supports the interpretation of detected events as genuine thermal anomalies.