# Model Training Infrastructure



## Resume


Model Training Infrastructure

Model Serving Infrastructure

Figure 3: The pipeline of training machine learning models.

Feature Engineering Infrastructure

ML Observability Infrastructure

Building Scalable Quality Assurance Frameworks for Reliable Training Data Across Frontier Artificial Intelligence Model Development

Production Machine Learning Pipelines

Optimizing Large-Scale ML Training using Cloud-based Distributed Computing

Training language models to follow instructions with human feedback


## Raw_Data_Overview


Training Dataset Gemini 1.5 models are trained on a variety of multimodal and multilingual data. Refer to Section 4 (Training Infrastructure and Dataset).


## Raw_Conclusion


Important challenges continue to loom for training deep learning recommendation models as the memory capacity requirement for embedding tables grow into multiple terabytes. Furthermore, training requires high volumes of data to ensure the model quality. The need for high throughput coupled with high accuracy is driving the industry to design and customize specialized hardware architectures for training. We present the next-generation scale-out Zion platform to address this need. The design space characterization and analysis presented in this paper with Facebook's production-scale deep learning recommendation models can be used to guide the design of training infrastructures. We hope the insights will enable further research across the entire system stack, from the design of training algorithms to next-generation training infrastructure development and optimization.

Important challenges continue to loom for training deep learning recommendation models as the memory capacity requirement for embedding tables grow into multiple terabytes. Furthermore, training requires high volumes of data to ensure the model quality. The need for high throughput coupled with high accuracy is driving the industry to design and customize specialized hardware architectures for training. We present the next-generation scale-out Zion platform to address this need. The design space characterization and analysis presented in this paper with Facebook's production-scale deep learning recommendation models can be used to guide the design of training infrastructures. We hope the insights will enable further research across the entire system stack, from the design of training algorithms to next-generation training infrastructure development and optimization.


## Raw_A._Architectural_Layers


Infrastructure. Foundational base of the application, provides resources for training and inference tasks execution, orchestrating both local and remote computing environments depending on client needs. Local hardware processes and stores data that remain within the organization. A Data Manager module ingests datasets into OsteoCAD and preserves trained models in a Registry; it also routes data to compute nodes for model training and retrieves the resulting models and outputs. When local hardware is constrained (e.g., a scarcity of GPUs for training large models), the organization can connect to remote environments via a Security Controller. This component establishes secure SSH tunnels for data exchange. Note that we are currently integrating more robust data exchange strategies into OsteoCAD to further enhance privacy and security, building on methods we have previously tested [20]. Remote resources operate as a Secure Sandbox equipped with an in-memory store, avoiding persistent loc

Infrastructure. Foundational base of the application, provides resources for training and inference tasks execution, orchestrating both local and remote computing environments depending on client needs. Local hardware processes and stores data that remain within the organization. A Data Manager module ingests datasets into OsteoCAD and preserves trained models in a Registry; it also routes data to compute nodes for model training and retrieves the resulting models and outputs. When local hardware is constrained (e.g., a scarcity of GPUs for training large models), the organization can connect to remote environments via a Security Controller. This component establishes secure SSH tunnels for data exchange. Note that we are currently integrating more robust data exchange strategies into OsteoCAD to further enhance privacy and security, building on methods we have previously tested [20]. Remote resources operate as a Secure Sandbox equipped with an in-memory store, avoiding persistent loc


## Raw_Future_Outlook


VLA and RL-VLA closed-loop training will push simulation platforms from evaluation tools toward model optimization infrastructure. Models execute tasks in simulation, the platform records failures and generates supplemental data, and models improve through offline training or online reinforcement learning. As this process matures, simulation platforms will become deeply embedded in training and capability iteration.

VLA and RL-VLA closed-loop training will push simulation platforms from evaluation tools toward model optimization infrastructure. Models execute tasks in simulation, the platform records failures and generates supplemental data, and models improve through offline training or online reinforcement learning. As this process matures, simulation platforms will become deeply embedded in training and capability iteration.


## Raw_Related_Work_A._Automatic_Image_Annotation


and large-scale image datasets for training process.


## Table


Tableau: Quantitative comparison of proposed model training time with other GAN architectures.

Tableau: Quantitative comparison of proposed model training time with other GAN architectures.

Tableau: chapter answers how the platform continuously improves data, models, and environments during use. For cloud-native embodied simulation infrastructure, value should not stop at one task execution, one data collection, or one model evaluation. It should form a closed-loop iteration mechanism among data, models, and environments. Through this mechanism, the platform discovers failure samples and capability boundaries from model execution, converts failures into new training data and evaluation tasks, and continuously drives the joint evolution of model capability, task coverage, and environment complexity.The core process is model evaluation, failure analysis, task resampling, data augmentation, model training, and reevaluation. A model executes standardized simulation tasks while the platform records trajectories, environment states, model inputs and outputs, logs, and metrics. The platform classifies successful, failed, abnormal, and boundary samples and attributes failures structurally. Based on attribution, it generates similar tasks, perturbed tasks, recovery tasks, and harder tasks for datasets or benchmark expansion. After retraining or policy optimization, the model is evaluated again to validate improvement.Error attribution is key to the closed loop. Embodied model failures are often caused by multiple factors, including perception, language understanding, task planning, action control, physical interaction, and environment generalization. If the platform records only success or failure, it cannot guide data augmentation or model optimization.The platform should build attribution across multiple dimensions. Perception errors include incorrect recognition of objects, positions, poses, spatial relations, or states, often caused by occlusion, reflective materials, or sensor noise. Language understanding errors include misunderstanding task instructions, constraints, target objects, or action order. Planning errors occur when the model understands the goal but fails to generate reasonable intermediate steps or subgoals, especially in long-horizon, multi-object, and open-ended tasks. Control errors include unstable, discontinuous, illegal, or non-executable actions, such as joint limit violations, abnormal end-effector poses, excessive motion, or control-frequency mismatch. Contact and physical interaction errors include bad contact point selection, wrong gripper timing, excessive collision, object slipping, or insufficient force. Environment generalization errors occur when models work in familiar scenes but fail under new objects, layouts, lighting, materials, or initial states.The platform should use logs, state changes, action sequences, collision events, object pose changes, task progress, and key frames for automatic or semi-automatic attribution. Early systems can combine rules and human labels; later systems can introduce model-assisted clustering, label prediction, and similar-case retrieval.Targeted augmentation converts failure samples into model improvement resources. Unlike generic random augmentation, it should be generated around real model weaknesses, long-tail scenarios, and boundary states.For perception errors, the platform can generate viewpoint perturbations, lighting perturbations, occlusions, material changes, background changes, and camera noise. For language errors, it can generate alternative expressions for the same task, including attribute changes, spatial relationship changes, target substitutions, ordering constraints, and negative constraints. For planning errors, it can generate multi-stage tasks, explicit-subgoal tasks, long-dependency tasks, and optional-path tasks, while recording decomposition and intermediate states. For control errors, it can collect smoother demonstrations with clearer control boundaries and more stable frequencies, while retaining illegal actions, failed actions, and recovery actions. For contact failures, it can generate trajectories with varied object shapes, contact positions, friction parameters, and grasp poses, covering grasp failure, slip recovery, realignment, and retry.
| 8.2 Targeted Data Augmentation |
| --- |
| Failure data itself is valuable. The platform should systematically preserve failed trajectories, corrective |
| trajectories, and recovery trajectories, not only successful ones. For RL-VLA, reinforcement learning policies, |
| and closed-loop control models, failures can support reward modeling, policy improvement, error recovery, |
| and safety constraint learning. |
| 8.1 Error Attribution |

Tableau: chapter answers how the platform continuously improves data, models, and environments during use. For cloud-native embodied simulation infrastructure, value should not stop at one task execution, one data collection, or one model evaluation. It should form a closed-loop iteration mechanism among data, models, and environments. Through this mechanism, the platform discovers failure samples and capability boundaries from model execution, converts failures into new training data and evaluation tasks, and continuously drives the joint evolution of model capability, task coverage, and environment complexity.The core process is model evaluation, failure analysis, task resampling, data augmentation, model training, and reevaluation. A model executes standardized simulation tasks while the platform records trajectories, environment states, model inputs and outputs, logs, and metrics. The platform classifies successful, failed, abnormal, and boundary samples and attributes failures structurally. Based on attribution, it generates similar tasks, perturbed tasks, recovery tasks, and harder tasks for datasets or benchmark expansion. After retraining or policy optimization, the model is evaluated again to validate improvement.Error attribution is key to the closed loop. Embodied model failures are often caused by multiple factors, including perception, language understanding, task planning, action control, physical interaction, and environment generalization. If the platform records only success or failure, it cannot guide data augmentation or model optimization.The platform should build attribution across multiple dimensions. Perception errors include incorrect recognition of objects, positions, poses, spatial relations, or states, often caused by occlusion, reflective materials, or sensor noise. Language understanding errors include misunderstanding task instructions, constraints, target objects, or action order. Planning errors occur when the model understands the goal but fails to generate reasonable intermediate steps or subgoals, especially in long-horizon, multi-object, and open-ended tasks. Control errors include unstable, discontinuous, illegal, or non-executable actions, such as joint limit violations, abnormal end-effector poses, excessive motion, or control-frequency mismatch. Contact and physical interaction errors include bad contact point selection, wrong gripper timing, excessive collision, object slipping, or insufficient force. Environment generalization errors occur when models work in familiar scenes but fail under new objects, layouts, lighting, materials, or initial states.The platform should use logs, state changes, action sequences, collision events, object pose changes, task progress, and key frames for automatic or semi-automatic attribution. Early systems can combine rules and human labels; later systems can introduce model-assisted clustering, label prediction, and similar-case retrieval.Targeted augmentation converts failure samples into model improvement resources. Unlike generic random augmentation, it should be generated around real model weaknesses, long-tail scenarios, and boundary states.For perception errors, the platform can generate viewpoint perturbations, lighting perturbations, occlusions, material changes, background changes, and camera noise. For language errors, it can generate alternative expressions for the same task, including attribute changes, spatial relationship changes, target substitutions, ordering constraints, and negative constraints. For planning errors, it can generate multi-stage tasks, explicit-subgoal tasks, long-dependency tasks, and optional-path tasks, while recording decomposition and intermediate states. For control errors, it can collect smoother demonstrations with clearer control boundaries and more stable frequencies, while retaining illegal actions, failed actions, and recovery actions. For contact failures, it can generate trajectories with varied object shapes, contact positions, friction parameters, and grasp poses, covering grasp failure, slip recovery, realignment, and retry.
| 8.2 Targeted Data Augmentation |
| --- |
| Failure data itself is valuable. The platform should systematically preserve failed trajectories, corrective |
| trajectories, and recovery trajectories, not only successful ones. For RL-VLA, reinforcement learning policies, |
| and closed-loop control models, failures can support reward modeling, policy improvement, error recovery, |
| and safety constraint learning. |
| 8.1 Error Attribution |


## Conclusion


A pre-established machine learning and data science platform was successfully used to facilitate the conversion of a MATLAB-based virtual patient model. HPC infrastructure was used to parallelise the original model in order to generate synthetic data that was later used to train ML-based surrogate models. Hyperparameter tuning, taking advantage of parallelisation, improved model performance. The resulting surrogate model performance closely mimics the performance of the original model, with a massive improvement in the speed with which results are generated. Algorithmic finetuning of models using parallel computing can efficiently uncover parameter combinations that would otherwise require a long process of trial and error. CNNs consistently performed better than fully connected ANNs, reaching lower MAE values in shorter training periods, making the convolutional approach more resource-efficient. Asynchronous HyperBand is a more capable and efficient scheduler than the original HyperBand, minimising stragglers and computation time. PBT prioritises uncovering more effective approaches through parameter perturbations over resource efficiency, at a computational overhead judged too great for this research. All trained models show high prediction accuracy for the four output parameters (R2 > 0.90), though PaO2 prediction was consistently lower. The surrogate model reduces computational overhead compared to the NPS due to eliminating nested calculation and equilibration loops, while offering benefits such as reduced data breach exposure risk, no need for specialised closed-source software, portability, and non-exposure of model inner workings. This work offers a glimpse into the clinical applications of virtual patient simulators as real-time diagnostic support tools for clinicians and ICU personnel, especially where early warning can improve patient outcomes.


## Raw_Model_Initialization


The models are trained from a random initialization.


## Raw_Introduction


As an example, TFX [16] includes pipeline steps that perform different flavors of data analysis and transformation, or of dataand model-validation, both before and after the training step. The topology of the corresponding graph can be complicated. For instance, model chaining (where a model is used to generate data for another model) is becoming increasingly common, introducing model-to-model dependencies in the same pipeline. And there is the step of deploying a model after training, in a scalable serving infrastructure. Moreover, production ML pipelines often work continuously, with periodic retraining and deployment as fresh data becomes available. Overall, the steps across these pipelines interact in complex ways, and their compound effects might be hard to predict or debug, necessitating the management of provenance across them. Provenance management is one of the key value adds of endto-end ML platforms like TFX [15], MLFlow [52] or MetaFlow [2]. While there is anecdotal evidenc

available foundation models.


## Raw_Technology_Trends


Embodied simulation is evolving from a single physical simulation tool into systematic infrastructure for largescale model training, data production, standardized evaluation, and closed-loop optimization. Major trends include automated environment generation, large-scale parallel simulation, world-model-assisted simulation, VLA/RL-VLA closed-loop training, and cloud simulation services.

Embodied simulation is evolving from a single physical simulation tool into systematic infrastructure for largescale model training, data production, standardized evaluation, and closed-loop optimization. Major trends include automated environment generation, large-scale parallel simulation, world-model-assisted simulation, VLA/RL-VLA closed-loop training, and cloud simulation services.


## Quote


A summary of the datasets used for model training and evaluation is provided in Table 1.

The design space characterization and analysis presented in this paper with Facebook's production-scale deep learning recommendation models can be used to guide the design of training infrastructures. We hope the insights will enable further research across the entire system stack, from the design of training algorithms to next-generation training infrastructure development and optimization.

The design space characterization and analysis presented in this paper with Facebook's production-scale deep learning recommendation models can be used to guide the design of training infrastructures. We hope the insights will enable further research across the entire system stack, from the design of training algorithms to next-generation training infrastructure development and optimization.