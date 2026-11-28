# Multiple-UAV Reinforcement Learning Algorithm Based on Improved PPO in Ray Framework



## Resume


Multiple-UAV Reinforcement Learning Algorithm Based on Improved PPO in Ray Framework

Distributed multi-agent collaborative decision-making technology is the key to general artificial intelligence. This paper takes the self-developed Unity3D collaborative combat environment as the test scenario, setting a task that requires heterogeneous unmanned aerial vehicles (UAVs) to perform a distributed decision-making and complete cooperation task. Aiming at the problem of the traditional proximal policy optimization (PPO) algorithm’s poor performance in the field of complex multi-agent collaboration scenarios based on the distributed training framework Ray, the Critic network in the PPO algorithm is improved to learn a centralized value function, and the muti-agent proximal policy optimization (MAPPO) algorithm is proposed. At the same time, the inheritance training method based on course learning is adopted to improve the generalization performance of the algorithm. In the experiment, MAPPO can obtain the highest average accumulate reward compared with other algorithms and can complete the task goal with the fewest steps after convergence, which fully demonstrates that the MAPPO algorithm outperforms the state-of-the-art.

Boost the Performance of Model Training with the Ray Framework for Emerging AI Applications

Deep Learning Based Crack Detection MLOps Pipeline using Incremental Learning

An Introduction to the Ray AI Libraries

An Image Preprocessing and Enhancement Framework for Robust Missile Detection Using YOLOv8

Multi-landmark environment analysis with reinforcement learning for pelvic abnormality detection and quantification


## Quote


First, we align LLMs with established surface-level text structures (cf. Figure 1) by leveraging an external LLM to guide or evaluate generation within a Proximal Policy Optimization (PPO) framework (Schulman et al. 2017) under a Reinforcement Learning from AI Feedback (RLAIF) paradigm (Bai et al. 2022).

Using YOLOv5, the algorithm was trained and evaluated based on key performance metrics, including the PR curve, mAP, Precision, Recall, and F1 score.

Ray automatically allocates resources and concurrently executes MSA tools on CPUs, model runs, and model relaxation on a distinct GPU.


## Raw_References


he focus of unmanned aerial vehicle (UAV) path planning includes challenging tasks such as obstacle avoidance and efficient target reaching in complex environments. Building upon these fundamental challenges, an additional need exists for agents that can handle diverse missions like round-trip navigation without requiring retraining for each specific task. In our study, we present a path planning method using reinforcement learning (RL) for a fully controllable UAV agent. We combine goal-conditioned RL and curriculum learning to enable agents to progressively master increasingly complex missions, from single-target reaching to round-trip navigation.

he focus of unmanned aerial vehicle (UAV) path planning includes challenging tasks such as obstacle avoidance and efficient target reaching in complex environments. Building upon these fundamental challenges, an additional need exists for agents that can handle diverse missions like round-trip navigation without requiring retraining for each specific task. In our study, we present a path planning method using reinforcement learning (RL) for a fully controllable UAV agent. We combine goal-conditioned RL and curriculum learning to enable agents to progressively master increasingly complex missions, from single-target reaching to round-trip navigation.

CL can facilitate learning and training in the CARLA [68] simulator and target search for UAV swarms. Anzalone etal. [55] aim to learn an end-to-end urban driving policy for the CARLA driving simulator by combining the PPO algorithm with CL. In their approach, the RL phase is divided into several stages of increasing difficulty, so that the agent is guided to learn a better driving policy. The curriculum-based agent is evaluated using different metrics, cities, weather conditions, and traffic scenarios. Furthermore, Brunnbauer etal. [63] develop a multi-agent, scenario-based AD training and evaluation framework for the CARLA simulator. The results show that the proposed approach is practical for multi-agent learning and can generate auto-curricula from scenario descriptions. In a similar vein, Xiao etal. [62] use a UAV swarm for target search in disaster management scenarios. An adaptive embedded curriculum can adjust the difficulty of the task based on the success rate achieved in tra

CL can facilitate learning and training in the CARLA [68] simulator and target search for UAV swarms. Anzalone etal. [55] aim to learn an end-to-end urban driving policy for the CARLA driving simulator by combining the PPO algorithm with CL. In their approach, the RL phase is divided into several stages of increasing difficulty, so that the agent is guided to learn a better driving policy. The curriculum-based agent is evaluated using different metrics, cities, weather conditions, and traffic scenarios. Furthermore, Brunnbauer etal. [63] develop a multi-agent, scenario-based AD training and evaluation framework for the CARLA simulator. The results show that the proposed approach is practical for multi-agent learning and can generate auto-curricula from scenario descriptions. In a similar vein, Xiao etal. [62] use a UAV swarm for target search in disaster management scenarios. An adaptive embedded curriculum can adjust the difficulty of the task based on the success rate achieved in tra

Objective ML Technique Scenario [42] assist the UAV in obstacle avoidance. DRL Navigation / UAV [43] improve the agent's learning ability and performance. DRL Intelligence / AV [44] tackle sparse reward and low learning efficiency. RL Exploration / AUV [45] facilitate mapless obstacle avoidance. DRL Navigation / UAV swarm [46] improve the learning performance of RL DRL AD [47] mitigate in-flight UAV anomalies by using semi-supervised SVM AL Anomaly detection / UAV [48] develop a new path planning framework for AL AL Path planning / Semantic mapping [49] detect unknown network attacks in the UAV network. AL IDS / UAV [35] facilitate manual labeling of large-scale surveillance data. AL VTR / ITS [50] learn the decentralized flocking and obstacle avoidance policy CL Obstacle avoidance / UAV swarm [51] reduce the required training time and improve agent performance CL AD [52] enable mission planning for controlling a UAV ML Mission planning / UAV [53] address 3D object detection in AV AL O

Objective ML Technique Scenario [42] assist the UAV in obstacle avoidance. DRL Navigation / UAV [43] improve the agent's learning ability and performance. DRL Intelligence / AV [44] tackle sparse reward and low learning efficiency. RL Exploration / AUV [45] facilitate mapless obstacle avoidance. DRL Navigation / UAV swarm [46] improve the learning performance of RL DRL AD [47] mitigate in-flight UAV anomalies by using semi-supervised SVM AL Anomaly detection / UAV [48] develop a new path planning framework for AL AL Path planning / Semantic mapping [49] detect unknown network attacks in the UAV network. AL IDS / UAV [35] facilitate manual labeling of large-scale surveillance data. AL VTR / ITS [50] learn the decentralized flocking and obstacle avoidance policy CL Obstacle avoidance / UAV swarm [51] reduce the required training time and improve agent performance CL AD [52] enable mission planning for controlling a UAV ML Mission planning / UAV [53] address 3D object detection in AV AL O

Automatic CL approach in conjunction with the Twin Delayed Deterministic Policy Gradient (TD3) that breaks down UAV landing control into a series of simpler subtasks, and learns the landing tasks under different conditions of UGV motions and wind interference. Table IV summarizes the above findings. Traditional MARL setups face with performance issue when scaling up the number of agents. Curriculum learning facilitates the management of complex UAV swarm tasks, such as collision avoidance, flocking, and navigation, by gradually increasing the complexity of training scenarios. By applying curriculum learning, MARL scalability is improved but also effectively enhancing system performance in large-scale deployments. CL combined with multi-agent DRL improves learning efficiency, scalability, and the ability of UAVs to achieve safe and coordinated flight in complex environments.

Automatic CL approach in conjunction with the Twin Delayed Deterministic Policy Gradient (TD3) that breaks down UAV landing control into a series of simpler subtasks, and learns the landing tasks under different conditions of UGV motions and wind interference. Table IV summarizes the above findings. Traditional MARL setups face with performance issue when scaling up the number of agents. Curriculum learning facilitates the management of complex UAV swarm tasks, such as collision avoidance, flocking, and navigation, by gradually increasing the complexity of training scenarios. By applying curriculum learning, MARL scalability is improved but also effectively enhancing system performance in large-scale deployments. CL combined with multi-agent DRL improves learning efficiency, scalability, and the ability of UAVs to achieve safe and coordinated flight in complex environments.


## Discussion


Les auteurs proposent une approche d’alignement par apprentissage par renforcement (PPO) qui combine deux modèles de récompense — l’un portant sur la fluidité de surface, l’autre sur la structure discursive globale — afin de produire des textes longs plus clairs et plus cohérents, surpassant des baselines RLHF. Les expériences d’évaluation (jugement GPT-4O sur essais, n=1000 prompts ; summarization GOVREPORT) indiquent que l’alignement structurel dépasse systématiquement le modèle d’instruction de base et la baseline RLHF_OA, l’alignement au niveau graphe (SA_G) apportant les gains les plus marqués. L’alignement séquentiel en deux étapes (SA_S→G, SA_G→S) améliore légèrement la qualité des essais, mais les gains restent marginaux au regard du coût computationnel additionnel. Sur le plan méthodologique, l’évaluateur de structure textuelle (QWEN2-72B-INSTRUCT-AWQ, servi via SGLang) et le scoring discursif au niveau graphe (motifs RST et classificateur Longformer, enrichi de 5K générations négatives) ont été intégrés en ligne dans un pipeline TRL/PPO ; les modèles de politique convergent vers l’optimisation de la récompense après environ 7K épisodes.


## Raw_B._Motion_Synthesis_Policy


The policy is trained with Proximal Policy Optimization (PPO) algorithm [24] using a reward function designed to align the ground-projected forward speed of the robot's base v fwd and yaw rate ψ with their commanded values:


## Methodologie


Le design retenu est celui d'un framework logiciel open-source combinant Project Chrono (moteur physique multi-corps haute-fidélité) et Ray (calcul distribué), exposé via une interface Gymnasium standardisée; chaque instance de simulation est encapsulée dans un acteur Ray indépendant, orchestré par un processus pilote central assurant la synchronisation via ray.get, avec un hyperparamètre n_s contrôlant la fréquence de communication. L'évaluation repose sur deux études de cas computationnelles sans population humaine ou animale. La première (locomotion quadrupède) entraîne une politique PPO (bibliothèque RSL-RL) de suivi de vitesse commandée, avec observation en R^45, action en R^12 (12 cibles de position articulaire, 3 par jambe), réseaux acteur-critique MLP [512, 256, 128] à activation ELU, comparant n_env ∈ {1, 8, 16}; une expérience de transfert additionnelle affine la politique vers un terrain déformable CRM (taux d'apprentissage 10^-5, clip parameter 0.02, KL désiré 0.001, norme de gradient maximale 0.5, pas de temps interne 5×10^-4 s). La seconde étude de cas (atterrisseur planétaire, système multi-corps à 25 éléments) applique une optimisation bayésienne via Optuna et l'échantillonneur TPE sur trois paramètres de conception θ = {f_y, β, α_2}, minimisant une fonction de coût combinant décélération maximale du centre de masse et fraction d'énergie potentielle dissipée, évaluée sur terrain rigide et terrain déformable CRM selon quatre configurations de parallélisme. Les outcomes primaires sont l'efficacité d'apprentissage/optimisation en temps réel (wall-clock time) et la qualité de la solution obtenue (récompense, erreur de suivi MSE, coût de conception J(θ)), comparés entre niveaux de parallélisme croissants.


## Insight


primary_outcomes: L'augmentation du nombre d'environnements parallèles (n_env = 1, 8, 16) améliore significativement l'efficacité d'apprentissage en temps réel pour la locomotion quadrupède, n_env=16 convergeant le plus rapidement vers la récompense la plus élevée.
Dans l'étude de cas de locomotion quadrupède, l'entraînement PPO (via RSL-RL) d'une politique de suivi de vitesse commandée, opérant sur un espace d'observation en R^45 et un espace d'action en R^12 (cibles de position articulaire pour 3 articulations par jambe) avec des réseaux acteur-critique MLP [512, 256, 128] à activations ELU, a été comparé pour trois niveaux de parallélisme (n_env ∈ {1, 8, 16}). Les résultats montrent une relation monotone entre le degré de parallélisme et l'efficacité d'apprentissage en temps réel (wall-clock), la configuration n_env=16 atteignant la récompense la plus élevée dans le délai le plus court parmi les trois configurations testées. Ce résultat démontre empiriquement que la distribution des instances de simulation sur plusieurs acteurs Ray permet de collecter davantage d'expérience par unité de temps physique, sans que l'article ne rapporte cependant de valeurs numériques précises de récompense ni d'intervalles de confiance statistiques associés à ces comparaisons.


## Raw_Annotation_Selection


Architecture. The model has two image encoders [27,37] in parallel branches, one for the frame f i and one for the mask M t f * . The extracted embeddings from each encoder are then concatenated and fed into two linear layers. The first layer has L outputs (possible annotation types), while the second layer has one output for the RL value. Training. Following its success in several other tasks [50,52], we use Proximal Policy Optimization [63] (PPO) to train our model. At training, we use the simulated masks described in Sec. 3.2. At each iteration t, we use f * and its corresponding mask M t f * to play the annotation selection game and train our agent. We perform multiple environment steps and the process terminates when we reach the maximum steps or the type of drawing a mask is selected. Video Ranking. When EVA-VOS is used to annotate a collection of videos, similar to active learning, we use the predicted value pv of our RL agent to estimate the improvement of each annotation at ea


## Raw_Mimic


Although adversarial motion prior methods use discriminators to enforce motion realisim, DeepMimic (Peng et al., 2018) presents a deep reinforcement learning framework for physics-based character animation that combines motion imitation objectives with taskspecific goals without the use of discriminators. The framework enables simulated characters to learn robust control policies that can reproduce a wide range of motion clips while adapting to environmental variations and accomplishing user-specified objectives. The state-features include character body configuration (link positions, rotations, and velocities) in the local coordinate frame, while the action space includes the target joint positions. The inputs to the model are reference motion capture clips (humans, animals, and key framed). The policy/neural network outputs joint positions, which are fed to PD controllers. PPO is used with reference state initialization and early termination to stabilize training. The rewards consist


## Conclusion


A tailored active learning framework for drone classification in the radio-frequency domain was presented, addressing limited labeled data and high annotation costs in antidrone systems. The iterative expert-in-the-loop process enables post-hoc inspection of selected samples, facilitating identification of potential labeling inconsistencies from earlier annotation stages. By integrating expert knowledge into an iterative sample-selection process, the methodology enables efficient training of a YOLO-based detector while reducing labeling requirements. Experimental evaluation on the VTI_USRP_DroneSET dataset demonstrated that the active learning approach achieves detection performance comparable to conventional supervised learning as measured by the mAP50-95 metric. Equivalent accuracy was attained using only 25% of the labeled samples, and an optimal training duration of 80 epochs was identified, resulting in significant reductions in annotation effort, computational time, and energy consumption. Real-time testing with the USRP NI-2954 receiver confirmed the robustness and operational viability of the proposed framework in detecting and classifying single and multiple drone scenarios, as well as correctly identifying the absence of drone RF signals. This work represents one of the first systematic investigations of active learning for RF-based drone classification under real measurement conditions. The proposed framework offers a scalable, data-efficient, and cost-effective solution for next-generation antidrone systems.


## Raw_4_Details_Of_Rlhf_Training


Our initial RLHF experiments showed regressions on public NLP datasets, such as SQuADv2 and DROP, and we mitigate the regressions by mixing in pretraining gradients during PPO training. We use 8 times more pretraining examples than the number of the RL training episodes. The pretraining data is randomly drawn from the dataset used to train the GPT-3 models. For each minibatch, we compute the PPO gradients and pretraining gradients in consecutive steps and accumulate them both into the gradient buffers. We multiply the pretraining gradients by a coefficient, γ = 27.8 (see Equation 2), to control the relative strength of gradients from PPO and pretraining distributions.

Our initial RLHF experiments showed regressions on public NLP datasets, such as SQuADv2 and DROP, and we mitigate the regressions by mixing in pretraining gradients during PPO training. We use 8 times more pretraining examples than the number of the RL training episodes. The pretraining data is randomly drawn from the dataset used to train the GPT-3 models. For each minibatch, we compute the PPO gradients and pretraining gradients in consecutive steps and accumulate them both into the gradient buffers. We multiply the pretraining gradients by a coefficient, γ = 27.8 (see Equation 2), to control the relative strength of gradients from PPO and pretraining distributions.