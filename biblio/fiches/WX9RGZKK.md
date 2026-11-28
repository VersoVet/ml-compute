# ShuffleInfer: Disaggregate LLM Inference for Mixed Downstream Workloads



## Resume


ShuffleInfer: Disaggregate LLM Inference for Mixed Downstream Workloads

Transformer-based large language model (LLM) inference serving is now the backbone of many cloud services. LLM inference consists of a prefill phase and a decode phase. However, existing LLM deployment practices often overlook the distinct characteristics of these phases, leading to significant interference. To mitigate interference, our insight is to carefully schedule and group inference requests based on their characteristics. We realize this idea in ShuffleInfer through three pillars. First, it partitions prompts into fixed-size chunks so that the accelerator always runs close to its computation-saturated limit. Second, it disaggregates prefill and decode instances so each can run independently. Finally, it uses a smart two-level scheduling algorithm augmented with predicted resource usage to avoid decode scheduling hotspots. Results show that ShuffleInfer improves time-to-first-token (TTFT), job completion time (JCT), and inference efficiency in terms of performance per dollar by a large margin, e.g., it uses 38% less resources all the while lowering average TTFT and average JCT by 97% and 47%, respectively.

Machine Learning Experiment Management With MLFlow

<jats:p/>

RLlib Flow: Distributed Reinforcement Learning is a Dataflow Problem

Researchers and practitioners in the field of reinforcement learning (RL) frequently leverage parallel computation, which has led to a plethora of new algorithms and systems in the last few years. In this paper, we re-examine the challenges posed by distributed RL and try to view it through the lens of an old idea: distributed dataflow. We show that viewing RL as a dataflow problem leads to highly composable and performant implementations. We propose RLlib Flow, a hybrid actor-dataflow programming model for distributed RL, and validate its practicality by porting the full suite of algorithms in RLlib, a widely adopted distributed RL library. Concretely, RLlib Flow provides 2-9 code savings in real production code and enables the composition of multi-agent algorithms not possible by end users before. The open-source code is available as part of RLlib at https://github.com/ray-project/ray/tree/master/rllib.

LLM-Based Generation of Low-Code Development Platforms


## Raw_Future_Work


ne-tuning for the specific downstream tasks.

ne-tuning for the specific downstream tasks.


## Raw_Methods


ing the data useful for downstream visual tasks.


## Raw_Using_Sam_2_As_The_Backbone


on downstream tasks, especially when annotated data is scarce.

on downstream tasks, especially when annotated data is scarce.


## Quote


This design enables standardized output, section-level reproducibility, and interoperability across multiple LLMs without retraining 28 .

In this architecture, a structured three-step workflow comprising initial LLM assessment, function calling to invoke specialized open-source deep learning tools, [24,25] and LLM reflection integrating tool outputs anchors predictions in deterministic, reproducible measurements while preserving the model's capacity for high-level clinical reasoning.

In this architecture, a structured three-step workflow comprising initial LLM assessment, function calling to invoke specialized open-source deep learning tools, [24,25] and LLM reflection integrating tool outputs anchors predictions in deterministic, reproducible measurements while preserving the model's capacity for high-level clinical reasoning.


## Raw_Local_Task


The LLM generator is prompted to synthesize data.

The LLM generator is prompted to synthesize data.


## Synthese


Cette section introductive expose le paradoxe central motivant RLlib Flow : bien que les algorithmes d'apprentissage par renforcement (RL) distribué soient définis à un haut niveau d'abstraction mathématique, leurs implémentations restent ancrées dans le passage de messages bas niveau, ce qui crée une barrière d'entrée élevée pour les praticiens non spécialistes des systèmes distribués. Les bibliothèques existantes (Acme, RLgraph, RLlib, Coach) ne permettent l'exécution des algorithmes que dans des schémas de distribution prédéfinis, limitant la programmabilité et la capacité de personnalisation nécessaires face à la diversité des tâches RL (mono-agent, multi-agent, méta-apprentissage). Les auteurs proposent RLlib Flow, un modèle hybride combinant acteurs et dataflow, inspiré des systèmes de traitement de données en continu, qui expose explicitement des références aux processus acteurs tout en autorisant un passage de messages limité entre eux via des opérateurs de séquencement et de concurrence. Ce modèle vise à concilier généralité, haut niveau d'abstraction et flexibilité de programmation, contrairement aux approches existantes qui doivent sacrifier l'une de ces dimensions.


## Methodologie


Cette section introductive expose le paradoxe central motivant RLlib Flow : bien que les algorithmes d'apprentissage par renforcement (RL) distribué soient définis à un haut niveau d'abstraction mathématique, leurs implémentations restent ancrées dans le passage de messages bas niveau, ce qui crée une barrière d'entrée élevée pour les praticiens non spécialistes des systèmes distribués. Les bibliothèques existantes (Acme, RLgraph, RLlib, Coach) ne permettent l'exécution des algorithmes que dans des schémas de distribution prédéfinis, limitant la programmabilité et la capacité de personnalisation nécessaires face à la diversité des tâches RL (mono-agent, multi-agent, méta-apprentissage). Les auteurs proposent RLlib Flow, un modèle hybride combinant acteurs et dataflow, inspiré des systèmes de traitement de données en continu, qui expose explicitement des références aux processus acteurs tout en autorisant un passage de messages limité entre eux via des opérateurs de séquencement et de concurrence. Ce modèle vise à concilier généralité, haut niveau d'abstraction et flexibilité de programmation, contrairement aux approches existantes qui doivent sacrifier l'une de ces dimensions.


## Raw_Input


icantly enhance the segmentation performance of SAM2 in downstream tasks.

icantly enhance the segmentation performance of SAM2 in downstream tasks.


## Raw_Discussion


to clinical workflows.


## Raw_Deep_Equilibrium_Flow_Estimator


Recurrent (Unrolled) Flow (e.g., RAFT)


## Raw_Chapter_6


Anomaly Mitigation with XAI and LLMs

Anomaly Mitigation with XAI and LLMs


## Raw_Data_Pipeline_Optimizers


Meta's Data PreProcessing Service [54] tackles a similar problem to ours -online data ingestion pipelines for large-scale DLRM training. Their work primarily focuses on understanding performance issues in Meta's cluster, and describing their "disaggregated data service" approach. The idea of the service is to place replicas of the data ingestion pipeline on additional, separate CPU servers, which feed the trainer machine the data samples over the network. The opportunity to scale beyond trainer machine CPUs is attractive, but adopting this approach requires significant cluster redesigns, altering user workflows, and creating new machine scheduling schemes. In addition, replicating the entire pipeline over multiple machines can be wasteful if the bottleneck is only at a single processing stage. By contrast, our work focuses on maximizing the effectiveness of CPUs already present on the trainer machine, so that no alterations to the user workflow or cluster setup are necessary. In theory

Meta's Data PreProcessing Service [54] tackles a similar problem to ours -online data ingestion pipelines for large-scale DLRM training. Their work primarily focuses on understanding performance issues in Meta's cluster, and describing their "disaggregated data service" approach. The idea of the service is to place replicas of the data ingestion pipeline on additional, separate CPU servers, which feed the trainer machine the data samples over the network. The opportunity to scale beyond trainer machine CPUs is attractive, but adopting this approach requires significant cluster redesigns, altering user workflows, and creating new machine scheduling schemes. In addition, replicating the entire pipeline over multiple machines can be wasteful if the bottleneck is only at a single processing stage. By contrast, our work focuses on maximizing the effectiveness of CPUs already present on the trainer machine, so that no alterations to the user workflow or cluster setup are necessary. In theory


## Table


Tableau: Categorized evaluation datasets used in evaluating LLMs.

Tableau: Categorized evaluation datasets used in evaluating LLMs.


## Raw_B._Natural_Language_Processing


At the opposite end of the computational spectrum, Large Language Models (LLMs) such as GPT-2 represent the highperformance workloads typical of cloud-scale accelerators. The workload consists of a standard Transformer architecture configured with a fixed sequence length and a causal attention mask. For the hardware architecture, we use Fuse-Max [30] as a recent architecture that can easily be modeled in Stream [39]. A possible HDA representation is shown in Figure 7. This architecture is composed of a large array of Multiply-Accumulate (MAC) elements designed as an outputstationary dataflow accelerator and a large vector array. Both arrays' memories are linked together and they can access a large on-chip buffer that can interact with an off-chip memory. As the architecture consists of two distinct cores, an outputstationary dataflow core and a SIMD core, we primarily employ pipeline parallelism to enable efficient operand transfer and overlap computation between them. We evaluate the

At the opposite end of the computational spectrum, Large Language Models (LLMs) such as GPT-2 represent the highperformance workloads typical of cloud-scale accelerators. The workload consists of a standard Transformer architecture configured with a fixed sequence length and a causal attention mask. For the hardware architecture, we use Fuse-Max [30] as a recent architecture that can easily be modeled in Stream [39]. A possible HDA representation is shown in Figure 7. This architecture is composed of a large array of Multiply-Accumulate (MAC) elements designed as an outputstationary dataflow accelerator and a large vector array. Both arrays' memories are linked together and they can access a large on-chip buffer that can interact with an off-chip memory. As the architecture consists of two distinct cores, an outputstationary dataflow core and a SIMD core, we primarily employ pipeline parallelism to enable efficient operand transfer and overlap computation between them. We evaluate the


## Raw_Long-Context_Attention_And_Kv_Compression


Longformer and BigBird reduce quadratic attention by imposing local and global sparse patterns [15], [16]. StreamingLLM identifies attention sinks that stabilize autoregressive streaming generation [17]. FlashAttention improves exact attention by reducing memory traffic rather than changing the attention distribution [18]. KVcompression methods such as H2O, SnapKV, and PyramidKV reduce the memory footprint of autoregressive generation by selecting or reallocating cached entries [19]- [21]. AutoCompressor converts previous segments into summary vectors used as soft prompts [22][23][24][25][26]. These works are essential background, but MDLM inference has a distinct challenge: all positions are repeatedly denoised under bidirectional attention, so a cache or sparse mask designed for causal decoding does not directly solve the reverse-step cost. UASD-DLM follows the inference-wrapper philosophy of SW-SpeedDLM while adding uncertainty-aware scheduling.