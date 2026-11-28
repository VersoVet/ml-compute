# Designing a Kubernetes Operator for Machine Learning Applications



## Resume


Designing a Kubernetes Operator for Machine Learning Applications

The Machine Learning Pipeline

A Lightweight Machine Learning Pipeline for LiDAR-simulation

Production Machine Learning Pipelines

Machine learning for aerial image labeling

Intelligence Orchestration

Composable machine learning pipeline for fast deployment with neural architecture search

Deploying neural networks in real-time, low-latency, and power-constrained environments, such as high-speed imaging systems, requires efficient hardware-aware machine learning workflows. This thesis presents a composable framework designed to automate and accelerate the design, evaluation, and deployment of optimized neural network models for FPGA-based inference. The architecture is implemented using a modular, containerized approach, where each stage of the machine learning lifecycle is encapsulated within dedicated Docker containers. These are orchestrated using Kubernetes, supporting horizontal scalability and efficient parallel experimentation across diverse environments. The pipeline integrates QKeras for model pruning and precision tuning, HLS4ML for high-level synthesis (HLS), and Vivado for hardware compilation and resource reporting. The system aims to minimize latency and power consumption while maintaining accuracy, making it ideal for real-time applications. A specific use

End-to-End MLOps Pipeline on Kubernetes for Scalable Healthcare Applications

Deep Lake: a Lakehouse for Deep Learning

Deep Learning Pipeline

Deep Learning and Data Labeling for Medical Applications

MLHOps: Machine Learning for Healthcare Operations


## Raw_Conclusion


In this study, we utilized the Deep Operator Network (DeepONet) to solve stiff problems, with a focus on challenging chemical kinetics equations. The primary objective is to discover a solution propagator for time advancement that could exceed chemistry time scales by several orders of magnitude. We accomplished this by employing Deep-ONet, as well as its extensions, including the newly proposed Partition-of-Unity-based DeepONet and an autoencoderintegrated DeepONet. The neural operator-based approach has several advantages, with one of the most significant being the ability to train DeepONet offline, and later this model can be employed to approximate the solution for any arbitrary time advancements. In the first two examples, we solved the ROBERS problem, which includes three species, and the POLLU problem with 20 species and 25 reactions, and the operator was examined for its ability to extrapolate in the out-of-distribution zone. The results obtained show the accuracy of the DeepON


## Raw_Kubernetes


Kubernetes [43] is a system used to configure, deploy and manage containers. Interaction with the system is done through files named manifests declaring a state of the application. Kubernetes then either deploy or modify the system so that it matches the description. Kubernetes shares a good part of configurations options contained in Compose but adds its own structures on top of them. Kubernetes' more abstract and particular concepts are sometimes substituted to Compose concepts that are relatively close to the real network entities. For instance, opening passage from the outside to a particular service in Compose is done through the "Port" keyword in the service description. In Kubernetes a particular object named service will act as an intermediary. Kubernetes has the ability to define interior and exterior interfaces with ports but can also manage the routing of endpoints through a specific object called Ingress. Requests going though the Ingress resource are routed to undetermined

Kubernetes [43] is a system used to configure, deploy and manage containers. Interaction with the system is done through files named manifests declaring a state of the application. Kubernetes then either deploy or modify the system so that it matches the description. Kubernetes shares a good part of configurations options contained in Compose but adds its own structures on top of them. Kubernetes' more abstract and particular concepts are sometimes substituted to Compose concepts that are relatively close to the real network entities. For instance, opening passage from the outside to a particular service in Compose is done through the "Port" keyword in the service description. In Kubernetes a particular object named service will act as an intermediary. Kubernetes has the ability to define interior and exterior interfaces with ports but can also manage the routing of endpoints through a specific object called Ingress. Requests going though the Ingress resource are routed to undetermined


## Raw_A._Training


eural network training.

eural network training.


## Raw_Testing


Machine Learning Utilized for experimentation, log management, artifact management and as the interface for Azure Kubernetes-hosted model endpoints.

This enables a level of elasticity within the system: model endpoints can be created and destroyed dynamically, and a system "state" can be maintained, where state can be seen as the number of active endpoints (currently performing inference) and readied endpoints (endpoints that are available for inbound connections but idle). This state is maintained via two "levers": internally to Kubernetes, where extra model replica pods are created when there is additional load into the system, and at an infrastructure level, where extra nodes (virtual machines) can be allocated to Kubernetes, thus leading to capacity of: available endpoints ≈ node pool count * ( total node resources single instance utilisation )


## Raw_Studied_Microservice_Adls_:_Toolboxes


its features such as service discovery, network communication and isolation or security features. It also adds functionalities on the system such as scaling. Kubernetes' files, known as manifests, are intended to be used to interact with a Kubernetes running system that manages resources, taking away the infrastructural concern of deciding where and how to set up the modifications, from the user. Setting up the Kubernetes system has a relatively high initial cost but once its done the infrastructure is made completely abstract. What is left for the user to do is simply to describe what it desires and transmit it to the Kubernetes interface that will take the appropriate measures to make so that the real state of the running application match the description. Kubernetes is often refered as an orchestrator, which is appropriate if we think of orchestration as dealing "with how different services are composed into a coherent whole" [3]. Kubernetes fits that broad and blurry definition by

its features such as service discovery, network communication and isolation or security features. It also adds functionalities on the system such as scaling. Kubernetes' files, known as manifests, are intended to be used to interact with a Kubernetes running system that manages resources, taking away the infrastructural concern of deciding where and how to set up the modifications, from the user. Setting up the Kubernetes system has a relatively high initial cost but once its done the infrastructure is made completely abstract. What is left for the user to do is simply to describe what it desires and transmit it to the Kubernetes interface that will take the appropriate measures to make so that the real state of the running application match the description. Kubernetes is often refered as an orchestrator, which is appropriate if we think of orchestration as dealing "with how different services are composed into a coherent whole" [3]. Kubernetes fits that broad and blurry definition by


## Raw_Operator_Based_Frameworks


To establish an accurate description of reacting flows, detailed chemical kinetic models with a large number of chemical species must be incorporated, resulting in a complex and stiff system of ODEs and PDEs. This section will examine three methodologies for building a surrogate solution operator that is accurate and effective for chemical processes and interactions with fluid dynamics that involve several scales and significant nonlinearity. In the first methodology, all TC state variables are learned to map to the same states in advance using a neural operator called DeepONet [12]. In the second, we proposed a Partition-of-Unity (PoU)-based DeepONet method, where the evolving basis of the trunk net satisfies the property of PoU. Finally, in the third methodology, a compact latent representation of the chemical kinetics model is created using an autoencoder, and this representation is used to train the neural operator to improve the kinetics model over time. Details of the three metho


## Raw_J_Practical_Guidelines


Interpreting outputs.

Interpreting outputs.


## Raw_Services


in microservices have brought orchestrating components e.g. Kubernetes.

in microservices have brought orchestrating components e.g. Kubernetes.


## Raw_Cuda:


-cuBLAS: Optimized linear algebra library for matrix operations.

-cuBLAS: Optimized linear algebra library for matrix operations.


## Raw_Behavior,_Analysis_And_Evaluation


n mitigated by creating behaviors as modules of Concerns that are sometimes affected by default but can always be deactivated. We are confident that if done carefully work on this aspect of the language can bring many benefits while keeping its generality and openness to specific systems and future evolutions. Static analysis leading to architecture evaluation, positive suggestions and mistakes corrections are realistic expectations but another major domain of application would be operation management through implication of online rules for orchestrators such as Kubernetes controllers.

n mitigated by creating behaviors as modules of Concerns that are sometimes affected by default but can always be deactivated. We are confident that if done carefully work on this aspect of the language can bring many benefits while keeping its generality and openness to specific systems and future evolutions. Static analysis leading to architecture evaluation, positive suggestions and mistakes corrections are realistic expectations but another major domain of application would be operation management through implication of online rules for orchestrators such as Kubernetes controllers.