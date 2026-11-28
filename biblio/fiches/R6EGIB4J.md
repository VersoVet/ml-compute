# Trueno: A Cross-Platform Machine Learning Model Serving Framework in Heterogeneous Edge Systems



## Resume


Trueno: A Cross-Platform Machine Learning Model Serving Framework in Heterogeneous Edge Systems

Mélange: Cost Efficient Large Language Model Serving by Exploiting GPU Heterogeneity

Building Scalable Quality Assurance Frameworks for Reliable Training Data Across Frontier Artificial Intelligence Model Development

MONET: Modeling and Optimization of neural NEtwork Training from Edge to Data Centers

While hardware-software co-design has significantly improved the efficiency of neural network inference, modeling the training phase remains a critical yet underexplored challenge. Training workloads impose distinct constraints, particularly regarding memory footprint and backpropagation complexity, which existing inference-focused tools fail to capture. This paper introduces MONET, a framework designed to model the training of neural networks on heterogeneous dataflow accelerators. MONET builds upon Stream, an experimentally verified framework that that models the inference of neural networks on heterogeneous dataflow accelerators with layer fusion. Using MONET, we explore the design space of ResNet-18 and a small GPT-2, demonstrating the framework's capability to model training workflows and find better hardware architectures. We then further examine problems that become more complex in neural network training due to the larger design space, such as determining the best layer-fusion

Toward Reproducible Machine Learning in Enterprise Platforms: A Governance Framework for MLOps Standardization Across Distributed Data Pipelines


## Raw_Large_Mllms_Used_For_Visual_Assistance


And in work [54] Edge-MultiAI framework is specially crafted to manage the multi-tenancy for latency-sensitive deep learning models running in edge computing environments. Its primary goal is the optimization of the resource utilization to enable co-execution of multiple AI operations with little latency in varied system setups.


## Quote


techniques hand-crafted (Harris corner, template matching, active shape models (ASM), Hough transform, canny edge detection, region growing, GMM, point distribution models) et architectures de deep learning (CNN 3D, U-Net, FCN, FU-Net, DeconvNet, random forest de régression par vote).

Cloud-side large models provide broader knowledge and stronger reasoning. Edge-side small models provide low latency and local adaptation. Their complementary roles make large-small model collaboration important for cloud-edge systems.

This paper proposed an enhanced system design framework for AI engineering, enabling scalable, reliable, and ethical AI applications. By integrating advanced data pipelines, distributed training, hybrid cloud-edge architectures, and MLOps practices, the framework supports diverse use cases

Emerging approaches, including edge-cloud integration and machine learning-based architectures, have been appeared in niche use cases.


## Table


Tableau: Model performance using different classifiers.

Tableau: employed ensemble learning techniques to reduce model variance and enhance classification robustness. Xie et al

Tableau: Representative studies on resource scheduling and elastic offloading in Cloud-Edge collaborative intelligence.
| Reference | Research Objective | Methodology/ Framework | Optimization Target | Relation to Cloud-Edge | Key Contributions and Limitations |
| --- | --- | --- | --- | --- | --- |
| Yuan et al. [73] | Cost-aware hybrid offloading | Partial and cost-minimized computation partitioning | Total cost and latency reduction | Adds economic cost modeling to offloading design | Provides a cost-efficient baseline for hybrid scheduling. |
| Wang et al. [80] | Energy-minimized partial offloading | Joint optimization of split ratio, power, and CPU frequency | Energy use under delay constraints | Cloud-assisted vehicular edge system | Shows dynamic energy-delay balance; focuses on vehicular settings. |
| Zheng et al. [43] | Computation-aware inference offloading | Semantic communication-assisted DNN partitioning | Latency reduction with retained accuracy | Cloud-edge hierarchical DNN inference | Uses semantic compression to improve communication efficiency. |
| Younis et al. [81] | Approximate computing-based offloading | Convex optimization for energy-latency trade-off | Power efficiency with bounded accuracy loss | Energy-limited edge nodes | Provides a mathematical formulation; lacks dynamic workload adaptation. |
| Bi et al. [82] | Cost-minimized offloading and association | Multi-user hybrid optimization of offloading and association | Global cost minimization and fairness | Hybrid cloud-edge architecture | Links user association with task offloading and improves resource balance. |
| Fan et al. [83] | Cooperative MEC resource control | Queue-aware scheduling and power allocation | Delay reduction and throughput improvement | Multi-agent cooperative edge nodes | Achieves bounded latency through dynamic scheduling; uses single-layer coordination. |
| Yang et al. [84] | Multi-objective resource scheduling | PPO-based deep reinforcement learning framework | Joint energy and latency reduction | Task scheduling in MEC architecture | Learns adaptive energy-delay trade-offs; has high training overhead. |
| Shao et al. [85] | Task-oriented communication | Information Bottleneck-based encoding | Rate-accuracy trade-off | Semantic-aware edge inference framework | Connects computation and communication; assumes stable channels. |


## Raw_)_Applications_Of_Llms_Using_Various_Dnn_Models


Shen et al., [94] present a self-regulating edge artificial intelligence system that utilizes a deep neural network to autonomously plan, and adjust itself to fulfill the needs of users. The proposed system uses a hierarchical design known as cloud-edge-client, where the primary language model is located in the cloud. By leveraging the robust capabilities of GPT in language comprehension, and code creation, in this study, they introduce a methodology that effectively handles edge AI models to meet users' requirements while automatically generating new codes for training new models through edge federated learning.

Shen et al., [94] present a self-regulating edge artificial intelligence system that utilizes a deep neural network to autonomously plan, and adjust itself to fulfill the needs of users. The proposed system uses a hierarchical design known as cloud-edge-client, where the primary language model is located in the cloud. By leveraging the robust capabilities of GPT in language comprehension, and code creation, in this study, they introduce a methodology that effectively handles edge AI models to meet users' requirements while automatically generating new codes for training new models through edge federated learning.


## Raw_A._Image_Classification


For computer vision applications, ResNet is a wellestablished architecture commonly employed as a backbone for tasks such as image classification and semantic segmentation. Comparable convolutional neural network (CNN) architectures have also demonstrated efficacy for edge training in MCUNetv3 [38]. In this part, we focus on a ResNet18 model deployed on an Edge TPU platform, as depicted in Figure 4. We select a base ResNet18 and we model its latency and energy cost on a standard CIFAR-10 image size that is (3,32,32).

For computer vision applications, ResNet is a wellestablished architecture commonly employed as a backbone for tasks such as image classification and semantic segmentation. Comparable convolutional neural network (CNN) architectures have also demonstrated efficacy for edge training in MCUNetv3 [38]. In this part, we focus on a ResNet18 model deployed on an Edge TPU platform, as depicted in Figure 4. We select a base ResNet18 and we model its latency and energy cost on a standard CIFAR-10 image size that is (3,32,32).


## Raw_Introduction


Cloud-edge intelligence offers a practical setting for this gap. Edge devices are close to data sources. They can support fast sensing, local inference, and timely response. Yet small edge models usually lack global semantic reasoning and cross-domain generalization. Cloud-side large models provide broader knowledge and stronger reasoning. Edge-side small models provide low latency and local adaptation. Their complementary roles make large-small model collaboration important for cloud-edge systems [2].


## Raw_Cognitive_And_Semantic_Synergy


[104] develop a system framework for serving MoE models at the edge. It optimizes expert caching, activation, and offloading. This improves computation-communication trade-offs. However, adaptation is mainly driven by hardware conditions. Agent supervision could add semantic relevance and long-term intent. This would move expert placement beyond system metrics. Guo et al. [105] use MoE modules as lightweight adapters. This supports continual vision-language adaptation with low parameter overhead. Yet uncontrolled expert growth may create redundancy and delay. Zhang et al. [106] propose ACL for edge-cloud collaborative learning. It partitions tasks and tunes resources for large language model services. ACL improves latency and energy trade-offs. Still, it lacks a unified semantic interface between reasoning and runtime orchestration.


## Raw_Existing_Frameworks_And_Their_Gaps


Several existing paradigms are closely related to this topic. Edge AI, Federated AI, and Tiny Machine Learning (TinyML) have improved latency, energy efficiency, and privacy protection. Still, they mainly focus on systems or resources. They do not fully support model-level synergy between cloud-side large models and edge-side small models. In particular, they offer limited support for knowledge continuity, semantic alignment, and lifecycle co-evolution across tiers.

Edge AI mainly studies computation offloading and resource-aware inference. Fine-grained Deep Neural Network (DNN) partitioning [22] and dynamic model scaling [23] can reduce latency under changing workloads. Other offloading frameworks [24][25][26] improve execution efficiency and system welfare. However, these methods often treat models as computational workloads. They focus on where inference should run. They pay less attention to how knowledge is shared or updated across cloud and edge. As a result, cross-tier learning remains fragmented and sensitive to model drift.


## Raw_Effect_Of_Cpu-Gpu_Placement


Multi-modal. We leverage selection and join operators to enable cross-modal data fusion by integrating image recognition and text reasoning models along with window functions applied to the data inputs. Figure 13a shows strong adaptability by assigning heterogeneous devices (e.g., GPU for image models and CPU for lightweight text models) to different sub-tasks. This device-aware execution enables global latency minimization, validating the effectiveness of our model in complex, heterogeneous inference scenarios.

Multi-modal. We leverage selection and join operators to enable cross-modal data fusion by integrating image recognition and text reasoning models along with window functions applied to the data inputs. Figure 13a shows strong adaptability by assigning heterogeneous devices (e.g., GPU for image models and CPU for lightweight text models) to different sub-tasks. This device-aware execution enables global latency minimization, validating the effectiveness of our model in complex, heterogeneous inference scenarios.


## Raw_Full_Text


hine Learning Techniques
Markov Random Field
Incorporates spatial
context, robust
segmentation
Designing MRF and
defining appropriate
potential functions can
be challenging, high
computational cost
Not specified
Calcified plaque
detection
Random Forest
Captures non-linear
relationships, handles
high-dimensional data
well, provides feature
importance insights
May overfit with noisy
data, less interpretable
than simpler models
Not specified
Identifying specific
morphological
structures within vessel
walls
Deep Learning Techniques
Non-UNet—Scale
Mutualized Perception
Preserves
complementary
information from
adjacent scales,
distinguishes objects
with similar local
features
Complex architecture,
may require large
amounts of data for
training
Not specified
Vessel boundary
segmentation
Non-UNet—CSDN
Efficient segmentation,
treats shallow and deep
networks separately for
high accuracy and
efficiency
Complex architecture,
may require large
amounts of data for
training
Not specified
Real-time s