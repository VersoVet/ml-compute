# Llumnix: Dynamic Scheduling for Large Language Model Serving



## Resume


Llumnix: Dynamic Scheduling for Large Language Model Serving

Large language models: a survey of their development, capabilities, and applications

LVIS: A Dataset for Large Vocabulary Instance Segmentation

Large Language Models: A Survey

Intelligent LLM Orchestration: Advanced Mixture of Experts Routing for Large Language Model Systems

Towards Efficient Generative Large Language Model Serving: A Survey from Algorithms to Systems

Turbulence: Systematically and Automatically Testing Instruction-Tuned Large Language Models for Code

Frameworks for Large Language Model Serving in HPC Environments

Document-Level Machine Translation with Large Language Models

A Review on Large Language Models: Architectures, Applications, Taxonomies, Open Issues and Challenges

Efficient Memory Management for Large Language Model Serving with PagedAttention

MM-LLMs: Recent Advances in MultiModal Large Language Models

A Comprehensive Overview of Large Language Models


## Methodologie


Cet article présente Llumnix, un système d'ordonnancement dynamique pour le service (serving) de grands modèles de langage (LLM), motivé par la diversité croissante des applications et des exigences de latence associées à des modèles de plus en plus task-agnostic et capables de traiter des séquences toujours plus longues. Les auteurs soulignent que la nature autorégressive de l'inférence LLM, décomposée en phases de prefill et de decode, ainsi que la nécessité de gérer dynamiquement le KV cache via des techniques comme PagedAttention, complexifient l'ordonnancement des requêtes et peuvent entraîner des files d'attente ou des préemptions lorsque la mémoire GPU devient insuffisante. Pour évaluer Llumnix, les auteurs ont conduit des expériences sur un cluster de 16 GPU NVIDIA A10, avec les modèles LLaMA-7B et LLaMA-30B, en utilisant des traces synthétiques de 10 000 requêtes construites à partir de jeux de données réels de conversations (ShareGPT, BurstGPT) et de distributions de longueurs en loi de puissance simulant des charges de travail à longue traîne. Llumnix a été comparé à trois approches de référence (dispatching round-robin, INFaaS++ et Llumnix-base) selon des métriques de latence end-to-end, de prefill et de decode, en moyenne et au 99e percentile.


## Synthese


Cet article présente Llumnix, un système d'ordonnancement dynamique pour le service (serving) de grands modèles de langage (LLM), motivé par la diversité croissante des applications et des exigences de latence associées à des modèles de plus en plus task-agnostic et capables de traiter des séquences toujours plus longues. Les auteurs soulignent que la nature autorégressive de l'inférence LLM, décomposée en phases de prefill et de decode, ainsi que la nécessité de gérer dynamiquement le KV cache via des techniques comme PagedAttention, complexifient l'ordonnancement des requêtes et peuvent entraîner des files d'attente ou des préemptions lorsque la mémoire GPU devient insuffisante. Pour évaluer Llumnix, les auteurs ont conduit des expériences sur un cluster de 16 GPU NVIDIA A10, avec les modèles LLaMA-7B et LLaMA-30B, en utilisant des traces synthétiques de 10 000 requêtes construites à partir de jeux de données réels de conversations (ShareGPT, BurstGPT) et de distributions de longueurs en loi de puissance simulant des charges de travail à longue traîne. Llumnix a été comparé à trois approches de référence (dispatching round-robin, INFaaS++ et Llumnix-base) selon des métriques de latence end-to-end, de prefill et de decode, en moyenne et au 99e percentile.

Cet article présente Llumnix, un système d'ordonnancement dynamique pour le service (serving) de grands modèles de langage (LLM), motivé par la diversité croissante des applications et des exigences de latence associées à des modèles de plus en plus task-agnostic et capables de traiter des séquences toujours plus longues. Les auteurs soulignent que la nature autorégressive de l'inférence LLM, décomposée en phases de prefill et de decode, ainsi que la nécessité de gérer dynamiquement le KV cache via des techniques comme PagedAttention, complexifient l'ordonnancement des requêtes et peuvent entraîner des files d'attente ou des préemptions lorsque la mémoire GPU devient insuffisante. Pour évaluer Llumnix, les auteurs ont conduit des expériences sur un cluster de 16 GPU NVIDIA A10, avec les modèles LLaMA-7B et LLaMA-30B, en utilisant des traces synthétiques de 10 000 requêtes construites à partir de jeux de données réels de conversations (ShareGPT, BurstGPT) et de distributions de longueurs en loi de puissance simulant des charges de travail à longue traîne. Llumnix a été comparé à trois approches de référence (dispatching round-robin, INFaaS++ et Llumnix-base) selon des métriques de latence end-to-end, de prefill et de decode, en moyenne et au 99e percentile. La conclusion de l'article présente Llumnix comme une réalisation concrète de la vision consistant à concevoir le serving des grands modèles de langage (LLM) selon les principes des systèmes d'exploitation de type Unix, motivée par les similitudes entre LLM et OS modernes en termes d'universalité, de multi-tenance et de dynamisme. Les auteurs transposent des abstractions classiques des systèmes d'exploitation — isolation, gestion des priorités et changement de contexte — au domaine du serving LLM, ce dernier étant implémenté via la migration de requêtes d'inférence et une reprogrammation dynamique et continue des requêtes. L'évaluation expérimentale, réalisée sur un testbed GPU dédié à partir de traces synthétisées issues de conversations réelles et de distributions de longueur en loi de puissance (N=10000), démontre que Llumnix réduit les latences de queue d'un ordre de grandeur par rapport aux systèmes de serving LLM de référence, accélère les requêtes de haute priorité jusqu'à 1,5× et génère jusqu'à 36% d'économies de coût sans dégrader les latences de queue par rapport à l'état de l'art. Ces résultats positionnent Llumnix comme une nouvelle approche du serving de LLM, combinant efficacité, économie de coûts et support de SLOs différenciés.


## Discussion


La conclusion de l'article présente Llumnix comme une réalisation concrète de la vision consistant à concevoir le serving des grands modèles de langage (LLM) selon les principes des systèmes d'exploitation de type Unix, motivée par les similitudes entre LLM et OS modernes en termes d'universalité, de multi-tenance et de dynamisme. Les auteurs transposent des abstractions classiques des systèmes d'exploitation — isolation, gestion des priorités et changement de contexte — au domaine du serving LLM, ce dernier étant implémenté via la migration de requêtes d'inférence et une reprogrammation dynamique et continue des requêtes. L'évaluation expérimentale, réalisée sur un testbed GPU dédié à partir de traces synthétisées issues de conversations réelles et de distributions de longueur en loi de puissance (N=10000), démontre que Llumnix réduit les latences de queue d'un ordre de grandeur par rapport aux systèmes de serving LLM de référence, accélère les requêtes de haute priorité jusqu'à 1,5× et génère jusqu'à 36% d'économies de coût sans dégrader les latences de queue par rapport à l'état de l'art. Ces résultats positionnent Llumnix comme une nouvelle approche du serving de LLM, combinant efficacité, économie de coûts et support de SLOs différenciés.


## Quote


locally hosted large language model

Llumnix delivers better latency, cost efficiency, and support for differentiated SLOs, pointing to a new way of LLM serving.

Llumnix delivers better latency, cost efficiency, and support for differentiated SLOs, pointing to a new way of LLM serving.


## Raw_Large_Language_Model_Usage_Documentation


Large language models were used specifically for: