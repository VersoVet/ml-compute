# ROSA: A Robotics Foundation Model Serving System for Robot Factories



## Resume


ROSA: A Robotics Foundation Model Serving System for Robot Factories

Robotics foundation models (RFMs) are making general-purpose robots increasingly practical for factory deployments. While RFM serving systems are central to this vision, existing systems are largely shaped by a single-robot, single-model assumption: inference is treated as an edge-computing problem handled by an on-robot or dedicated nearby GPU, and the serving objective is to minimize the latency of a single action model. In this paper, we propose ROSA, an RFM serving system for robot factories designed around three key principles. First, ROSA adopts shared GPU-pool serving, allowing a fleet of robots to access powerful server-class GPUs over the network in order to improve inference performance, battery duration, and GPU utilization. Second, ROSA provides a robotics-aware programming abstraction and system design that supports multi-model pipelines, per-task performance requirements, and failure handling. Third, ROSA uses factory-objective-driven scheduling to maximize SLO-qualified


## Raw_Conclusion


Robotics foundation models are making general-purpose robots increasingly plausible for industrial deployments. We introduce ROSA, a model-agnostic RFM serving system built around three design principles: (1) shared server-scale infrastructure for higher inference performance and efficiency, (2) robotics-aware programming abstractions and system design for multi-model orchestration, and (3) factory-objectivedriven scheduling to optimize factory-level productivity. Our evaluation shows that shared GPU-pool serving improves robot-factory productivity over shared and dedicated serving baselines by 2.44× and 12.06×, respectively, while satisfying latency SLOs. While the field is evolving rapidly, we believe these design principles are general enough to accommodate future model changes, thus providing a solid foundation for future RFM serving system designs.


## Raw_Rosa:_Efficient_Serving_For_Robot_Factories


We present ROSA, a server-scale, GPU-pool-based RFM serving system for robot factories. As shown in Figure 2, a fleet of robots sends inference requests to a shared GPU cluster, which uses ROSA scheduler to determine optimal serving strategies. In this section, we formalize the robot-factory serving problem, motivate centralized cluster-scale serving, introduce the declarative programming abstraction, present ROSA scheduling mechanisms, and finally describe the system implementation.


## Methodologie


ROSA est présenté comme un système de service de modèles fondamentaux de robotique (RFM) conçu pour les usines robotisées, mettant l'accent sur l'inférence partagée à grande échelle, l'optimisation de la productivité et la prise en charge de multiples modèles. L'article identifie deux idées fausses courantes concernant le service RFM et propose trois principes clés pour les systèmes futurs, notamment l'utilisation d'une infrastructure partagée de GPU, l'extension de la durée d'opération des robots et l'optimisation des objectifs de service au-delà de la latence.


## Synthese


ROSA est présenté comme un système de service de modèles fondamentaux de robotique (RFM) conçu pour les usines robotisées, mettant l'accent sur l'inférence partagée à grande échelle, l'optimisation de la productivité et la prise en charge de multiples modèles. L'article identifie deux idées fausses courantes concernant le service RFM et propose trois principes clés pour les systèmes futurs, notamment l'utilisation d'une infrastructure partagée de GPU, l'extension de la durée d'opération des robots et l'optimisation des objectifs de service au-delà de la latence.

ROSA est présenté comme un système de service de modèles fondamentaux de robotique (RFM) conçu pour les usines robotisées, mettant l'accent sur l'inférence partagée à grande échelle, l'optimisation de la productivité et la prise en charge de multiples modèles. L'article identifie deux idées fausses courantes concernant le service RFM et propose trois principes clés pour les systèmes futurs, notamment l'utilisation d'une infrastructure partagée de GPU, l'extension de la durée d'opération des robots et l'optimisation des objectifs de service au-delà de la latence. L'article conclut que les modèles fondamentaux de robotique rendent les robots polyvalents de plus en plus viables pour les déploiements industriels. ROSA, un système de service RFM indépendant du modèle, repose sur trois principes de conception : une infrastructure partagée pour une meilleure performance d'inférence, des abstractions et conceptions système adaptées à la robotique, et un ordonnancement orienté objectifs d'usine. Les évaluations expérimentales montrent que ROSA améliore la productivité des usines robotisées de manière significative par rapport aux systèmes partagés et dédiés. Les auteurs soulignent que ces principes sont suffisamment généraux pour s'adapter aux évolutions futures des modèles.


## Raw_Gpu_Resources


• We design and implement ROSA, a server-scale, modelagnostic RFM serving system shared across robots. ROSA provides (1) a declarative task interface for specifying model composition, SLOs, safety fallbacks, and retry policies, and

Design and implementation. To materialize these principles, we build ROSA, a RFM serving system for robot factories, as shown in Figure 2. To plan for a serving schedule, the scheduler takesa as input (1) a declarative task configuration that specifies the robot fleet, model components, prompts, SLOs, and fallback policies, and (2) the available GPU resources and profiling information for each model [31] as the distributed serving orchestrator and supports various model-specific inference runtime such as vLLM [23], PyTorch, or JAX.

• We evaluate ROSA on both real robots and large-scale simulated workloads, showing that it can satisfy various robotics serving requirements while improving serving efficiency. 1 In this paper, the term fleet refers to the set of robots rather than servers.

Evaluation. We evaluate ROSA on both a real Franka Panda robot and synthetic multi-robot workloads replaying real robot observations. On eight NVIDIA H200 GPUs with up to 64 virtual robots, ROSA improves productivity by up to 12.06× over dedicated serving baselines that allocate either one GPU per robot or one GPU per model per robot. Even compared with shared-server baselines that use the same serving infrastructure but do not use the ROSA scheduler, ROSA improves SLO-qualified factory action throughput by up to 2.44×. Ablations show that these gains come from scheduler decisions including request-rate control, resource allocation across model components, and profiling-guided batching. In summary, our work presents an early effort toward efficient RFM serving and makes three main contributions:


## Discussion


L'article conclut que les modèles fondamentaux de robotique rendent les robots polyvalents de plus en plus viables pour les déploiements industriels. ROSA, un système de service RFM indépendant du modèle, repose sur trois principes de conception : une infrastructure partagée pour une meilleure performance d'inférence, des abstractions et conceptions système adaptées à la robotique, et un ordonnancement orienté objectifs d'usine. Les évaluations expérimentales montrent que ROSA améliore la productivité des usines robotisées de manière significative par rapport aux systèmes partagés et dédiés. Les auteurs soulignent que ces principes sont suffisamment généraux pour s'adapter aux évolutions futures des modèles.


## Quote


We introduce ROSA, a model-agnostic RFM serving system built around three design principles: (1) shared server-scale infrastructure for higher inference performance and efficiency, (2) robotics-aware programming abstractions and system design for multi-model orchestration, and (3) factory-objective-driven scheduling to optimize factory-level productivity.


## Insight


methodology: ROSA repose sur trois principes de conception : infrastructure partagée, abstractions adaptées à la robotique, et ordonnancement orienté objectifs d'usine.

future_relevance: Les principes de conception de ROSA sont jugés suffisamment généraux pour s'adapter aux évolutions futures des modèles fondamentaux de robotique.

methodology: ROSA vise à optimiser la productivité des usines robotisées en partageant une infrastructure de GPU centralisée, permettant un meilleur usage des ressources de calcul et une réduction de la latence d'inférence.

methodology: ROSA est évalué à la fois sur des robots Franka Panda et via des charges de travail synthétiques, permettant de valider à la fois la fonctionnalité du système et son échelle dans des environnements proches des usines robotisées.


## Raw_Evaluation


In this section, we show that ROSA significantly improves factory productivity compared to various inference systems, break down the contribution of each scheduling decision, and validate that ROSA can run end-to-end on real robots.


## Raw_Introduction


afety checking, and task progression monitoring models, which should also be considered in the serving system design. Second, action model inference latency should not be the sole optimization objective. For example, a robot factory may aim to maximize productivity, measured as total action throughput across robots, while satisfying the latency service-level objectives (SLOs) of all required model components. ROSA: efficient, reliable, and model-agnostic RFM serving. In this paper, we rethink the robot-factory serving problem through three questions: (a) what requirements arise from the robotics perspective, (b) how should serving systems be designed to satisfy these requirements, and (c) what optimization objectives should guide scheduling decisions? We argue that future RFM serving systems for robot factories should be built around three core principles, regardless of the specific models they serve: Principle 1: server-scale, shared RFM serving infrastructure. While conventional depl

available foundation models.


## Raw_Abstract


To capture the performance and safety requirements specified in §3.1, ROSA provides a declarative programming interface for describing the factory serving workload. Figure 3 shows an example of this interface. The descriptor first declares the server cluster and robot fleet used by the deployment (lines 1-12). It then specifies the robot tasks to be served, where each task descriptor includes attributes including model composition, performance requirements, safety violation handling, and task retry policy. We now elaborate these attributes. Model composition. A task descriptor first specifies the set of model components required by the task. For example, the simple pick-and-place task (line 15) uses only two components: a System 1 action model and a task-progression monitor. In contrast, product inspection (line 42) requires a more complex pipeline, adding a System 2 planner and a safety checker.

e.g., three retries, the system halts execution and requests human intervention (line 48). Since ROSA targets robot-factory deployments, the scheduler makes several workload and serving assumptions. First, the expected workload is known before serving starts: the number of robots, task specifications, available GPUs, per-component SLOs, and the constant system1/system2 invocation ratio are provided by the declarative configuration. This allows ROSA to compute a static serving schedule that maximizes factory throughput for long-running workloads. Second, given the known workloads, the scheduler can leverage the profiling data for each model. Third, we assume typical synchronous execution, where System 1 inference is interleaved with action execution (Figure 4) rather than overlapped with it, because asynchronous execution can reduce task accuracy when predictions are generated from stale observations [3,9,34,39]. Fourth, as many robots share the GPU pool, each model receives enough agg


## Raw_End-To-End_Performance


Compared to shared-server baselines, ROSA achieves substantially higher factory productivity especially when the workload has more robots (Figure 6). The effect is clearest on P4. With 8 robots, the baselines achieve slightly higher throughput: 29.5 qualified actions/s for equal partitioning compared with 23.9 actions/s for ROSA. This is because the GPUs are not yet saturated, so issuing requests without a rate limit does not lead to enough queueing to violate the SLO, while ROSA conservatively caps the request rate using the scheduler's P99-safe prediction. As the robot count increases to 32, however, both baselines, without scheduler-predicted rate limiting, produce zero SLO-qualified actions because their System 1 SLO meet rate drops to 0%, whereas ROSA still achieves 89.4 qualified actions/s with a 99.9% SLO meet rate.

Compared to dedicated serving baselines, ROSA achieves up to 12.06× higher factory productivity than the best dedicated configuration (Figure 7). This is due to the limited number of robots supported by these dedicated serving systems. For example, with 8 GPUs, a one-GPU-per-robot baseline can support at most 8 robots even when multiple model components share the same GPU, while a one-GPUper-model baseline supports only up to 2 robots for the four-component P4 pipeline. By contrast, ROSA uses the same GPU pool to serve many more robots while still satisfying latency and invocation constraints. As a result, on P4, ROSA reaches 89.4 qualified actions/s with 32 robots, while one-GPU-per-model serving reaches only 7.4 qualified actions/s with 2 robots; the one-GPU-per-robot baseline does not produce an SLO-qualified P4 operating point in our sweep. Heterogeneous workloads. Figure 8 evaluates multiple-task workloads where robots working on different task classes share the same serving clust

The benefit of ROSA also grows as the pipeline has more model components when static resource allocation becomes insufficient. At 32 robots, ROSA improves qualified throughput by 1.23× over the best shared-server baseline on P2, from 87.1 to 106.9 qualified actions/s. For the more complex P3 and P4 pipelines at the same robot count, the shared-server baselines collapse to zero qualified throughput, while ROSA sustains 106.9 and 89.4 qualified actions/s, respectively.


## Conclusion


ROS A est un système de service pour les RFMs qui améliore significativement la productivité des usines robotisées. L’architecture partagée de ROS A permet une meilleure utilisation des GPU et une plus grande efficacité énergétique. Les principes de conception de ROS A (infrastructure partagée, abstraction robotique, scheduling orienté usine) sont généralisables et adaptés aux évolutions futures des modèles RFMs.


## Raw_Rfm_Serving_Problem_Formulation


Robot factory serving scenario. A robot factory consists of a fleet of robots controlled by a shared set of robotics foundation models. These robots may perform either the same task or different tasks, and each task may require a different composition of RFMs, such as System 1 action models, System 2 planning models, safety models, and task-monitor models. Each task also specifies its own prompts and performance requirements, including latency and throughput targets. In this setting, the goal of the RFM serving system is twofold. Basic serving requirements. First, the system must satisfy the serving requirements of each robot by (1) deploying the required model composition and (2) meeting the associated performance constraints. For example, a simple pick-andplace task may require only a System 1 action model and a task-monitor model, while a long-horizon assembly task may additionally require periodic System 2 planning as well as a safety model that runs at 2 Hz with a 500 ms latency c


## Raw_Adaptation_To_Future_Workloads


RFMs are evolving rapidly, so it is important to distinguish enduring system design principles from implementation choices that may change over time. We expect the three design principles in ROSA-shared server-scale serving, a roboticsaware programming abstraction, and factory-objective-driven scheduling -to remain broadly applicable. However, the exact model composition and scheduling algorithm can evolve. For example, future robot pipelines may not use exactly the four components in our current implementation, but they still need a programming abstraction that specifies model components, invocation patterns, SLOs, and fallback behaviors, as described in §3.3. Besides, future workloads may have more dynamic request patterns, such as adaptive System 2 invocation or irregular monitor checks, thus ROSA may need a different solver strategy or a more dynamic scheduling mechanism.


## Raw_Admission_Control_And_Fault_Tolerance


ROSA supports two paths for admitting new robots into the serving system. The first path performs placement-preserving admission. Here, the scheduler keeps the current model placement fixed and checks whether the new robot can be routed to existing servers, possibly with updated batching and per-robot action rates, without violating the SLOs of either the new robot or the existing robots sharing those servers. If this check succeeds, ROSA admits the robot and updates only the affected routing and rate assignments, avoiding a full system restart. The second path performs global rescheduling. If placementpreserving admission fails, or if it would lead to poor efficiency, the ROSA scheduler recomputes the full schedule, including model placement, routing, batching, and action rates. This path can achieve better efficiency but may require model migration and coordinated routing updates, causing higher overhead.


## Raw_Rosa_Implementation


ROSA uses Ray Serve [31] to manage distributed serving. Each node hosts a gateway that receives inference requests from robot clients and routes them to the model replicas selected by the scheduler. Ray is also responsible for launching, monitoring, and restarting the per-model serving runtimes on the assigned servers. The runtime backend is model-dependent: autoregressive VLM components, such as System 2, safety, and monitor models, are served with vLLM, while System 1 action models are served with PyTorch or JAX depending on the model family. This design keeps the serving runtime modular: adding a new model backend only requires wrapping it as a Ray-managed service. The scheduler is implemented in Python and uses OR-Tools to solve the ILP subproblems.


## Raw_Rosa_Scheduler


Among feasible schedules, ROSA optimizes factory-level productivity rather than individual request latency. For a homogeneous fleet, all robots execute the same task and have the same value weight, so the scheduler searches for a shared action rate f , where f r = f for all robots r ∈ R, and maximizes factory action throughput, i.e., max ∑ r∈R f r . For a heterogeneous fleet, robots are grouped by task class c; class c contains K c robots, receives action rate f c , and has value weight v c .