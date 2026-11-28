# Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference



## Resume


Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference

PDF - A scalable framework for evaluating multiple langu...

Large language models (LLMs) have significantly advanced in recent years, greatly enhancing the capabilities of retrieval-augmented generation (RAG) systems. However, challenges such as semantic similarity, bias/sentiment, and hallucinations persist, especially in domain-specific applications. This paper introducesMultiLLM-Chatbot, a scalable RAG-based benchmarking framework designed to evaluate five popular LLMs GPT-4-Turbo, CLAUDE-3.7-Sonnet, LLAMA-3.3-70B, DeepSeek-R1-Zero, and Gemini-2.0-Flash across five domains: Agriculture, Biology, Economics, Internet of Things (IoT), and Medical. Fifty peer-reviewed research papers (10 per domain) were used to generate 250 standardized queries, resulting in 1,250 model responses. Texts from PDFs were extracted using PyPDF2, segmented to preserve factual coherence, embedded with sentence-transformer models, and indexed in Elasticsearch for efficient retrieval. Each response was analyzed across 4 dimensions: cosine similarity for semantic similarity, VADER sentiment analysis for sentiment detection, TF-IDF scoring, and named entity recognition (NER) for hallucination identification and factual verification. A composite scoring scheme aggregates these metrics to rank model performance. Experimental results show LLAMA-3.3-70B as the overall best-performing model, leading in all 5 domains. The proposed framework is implemented using Colab notebooks, which offer a reproducible, extensive pipeline for domain-specific LLM benchmarking. Through the combination of cross-domain analysis and multi-metric evaluation, this study fills in the gaps in current LLM benchmarking procedures and offers a modular architecture that can be adjusted to new domains and future LLM advancements. The findings inform model selection strategies for researchers and practitioners seeking trustworthy LLM deployment across diverse industrial and scientific sectors.

A scalable framework for evaluating multiple language models through cross-domain generation and hallucination detection.

Large language models (LLMs) have significantly advanced in recent years, greatly enhancing the capabilities of retrieval-augmented generation (RAG) systems. However, challenges such as semantic similarity, bias/sentiment, and hallucinations persist, especially in domain-specific applications. This paper introduces MultiLLM-Chatbot, a scalable RAG-based benchmarking framework designed to evaluate five popular LLMs GPT-4-Turbo, CLAUDE-3.7-Sonnet, LLAMA-3.3-70B, DeepSeek-R1-Zero, and Gemini-2.0-Flash across five domains: Agriculture, Biology, Economics, Internet of Things (IoT), and Medical. Fifty peer-reviewed research papers (10 per domain) were used to generate 250 standardized queries, resulting in 1,250 model responses. Texts from PDFs were extracted using PyPDF2, segmented to preserve factual coherence, embedded with sentence-transformer models, and indexed in Elasticsearch for efficient retrieval. Each response was analyzed across 4 dimensions: cosine similarity for semantic simil


## Raw_Llm-As-A-Judge


A study by Zheng et al. systematically examined this paradigm, showing that strong judges can approximate human preferences (as collected via Chatbot Arena) while also surfacing key failure modes such as position, verbosity, and self-enhancement biases, and proposing mitigations such as balanced-order comparisons and calibration [36]. G-Eval further introduced a form-filling paradigm in which an LLM uses CoT with explicit evaluation steps to produce discrete rubric scores, improving correlation with human judgments for summarization and dialogue generation over baselines [22]. In the aforementioned knowledge-augmented LLM literature, similar findings of good human-LLM alignment are noted [20,7,2,32,33].


## Quote


Fournir un API HTTP pour l'interface d'un chatbot ou d'une évaluation.

Our experiments show that small open-source models can match advanced close-source LLMs like ChatGPT with well-curated data.

Provide the first open-source web demo system that integrates multimodal LLMs to deliver human-aligned review feedback grounded in publicly available OpenReview review datasets for the target venue


## Raw_Proposed_Framework


Our modular architecture is informed by prior works in RAG systems 16,38 and LLM benchmarking 21 , and is specifically tailored for real-world, cross-domain applications in fields such as Agriculture, Biology, Economics, IoT, and Medicine. By enabling transparent, side-by-side model auditing and flexible integration of new models or metrics, the MultiLLM-Chatbot framework aims to offer a more reliable and extensible foundation for future LLM research and deployment.


## Raw_Introduction


LMs for paper review and proposed corresponding potential solutions.

ntial questions regarding the accuracy of LLMs when prompted with domain expert questions involving the generation of code, still remain unanswered. Nonetheless, Bioinformatics communities have been actively working to address challenges regarding the usage of LLMs for expert-domain settings. Tools such as bioMANIA, DrBioRight, Bio-Informatics Agent (BIA) and Auto Bioinformatics Analysis (AutoBA) have been developed to leverage LLMs for assisting with a range of different bioinformatics tasks [11][12][13][14]. Providing a chat-like interface, DrBioRight is a tool which is designed to be able to conduct somewhat standard analyses of omics data using natural language [12]. Although useful, DrBioRight relies on predefined analytic tasks, rendering the tool incompatible with queries which require the usage of something other than the predefined analytic tasks in the database. bioMANIA makes use of a ChatBot generation pipeline, which extracts information about well-documented Python tools


## Raw_Threats_To_Validity


n metrics to assess the performance of models, also further illustrate the limitations of some of the widely used evaluation metrics in the field of LLM. Influence and applications of ChatGPT. ChatGPT's popularity in recent academic research, as evidenced by its large presence in our 395 analyzed papers, emphasizes its escalating influence and acceptance within academia. Researchers' preference for ChatGPT over other LLMs and LLM-based applications since its release can be attributed to its computational efficiency, adaptability to various tasks, and potential cost-effectiveness [212,224,488]. Its applications extend beyond mere code efficiency and debugging, fostering a collaborative era in development. This paradigm shift signifies a broader move towards integrating advanced natural language understanding into conventional coding practices [212,275,369]. By thoughtfully analyzing these dynamics and trends, we can foresee the potential pathways for LLMs and LLM applications like ChatG


## Raw_Report_Generation_And_Communication


thesis [17], while ChatGPT-style systems have been assessed for drafting assistance and patient-oriented explanations [148,149]. Domain-adapted models such as ChatRadio-Valuer [150], RaDialog [151], and in-context alignment strategies [152] aim to improve clinical grounding and multimodal coherence. Fine-tuned LLMs have also been evaluated as proofreading tools capable of flagging reporting errors before sign-off [153]. Emerging agentic AI architectures enabling multi-agent coordination across workflow stages have also been described [154]. Operational considerations highlight three concerns. First, automation bias and alert fatigue may arise when fluent but inaccurate LLM outputs are presented without adequate verification [16,155]. Second, domain shift and limited external validation may reduce performance across different institutional reporting styles or disease distributions [130,133,145]. Third, reliable deployment requires vendor-neutral integration, transparent model provenance


## Raw_Full_Text


ment learning. arXiv preprint arXiv:2303.11366 (2023)
[39] Xia, C.S., Zhang, L.: Conversational automated program repair. arXiv preprint
arXiv:2305.14864 (2023)
[40] Huang, D., Bu, Q., Zhang, J.M., et al.: Agentcoder: Multi-agent based code gen-
eration with iterative testing and optimization. arXiv preprint arXiv:2312.13010
(2023)
[41] Xue, E., Huang, Z., Ji, Y., Wang, H.: Improve: Iterative model pipeline reﬁnement
and optimization leveraging llm agents. arXiv preprint arXiv:2502.18530 (2025)
[42] Bai, H., Kadavath, S., Kundu, S., Askell, A., Kernion, J., Jones, A., Chen, A.,
Goldie, A., Mirhoseini, A., McKinnon, C., et al.: Constitutional AI: Harmlessness
from AI feedback. arXiv preprint arXiv:2212.08073 (2022)
[43] Hart,
R.:
What
AI
Is
The
Best?
Chatbot
Arena
Relies
On
Millions
Of
Votes.
Forbes
coverage
of
Chatbot
Arena
overall
leaders
(GPT-
4o
listed
ﬁrst).
https://www.forbes.com/sites/roberthart/2024/07/18/
what-ai-is-the-best-chatbot-arena-relies-on-millions-of-human-votes/
[44]

233
Lee JM. • Evaluating LLMs in research
www.e-apem.org
specific and detailed is the prompt, the more targeted 
and useful will be the response. Some examples of 
ChatGPT capabilities are listed.
• Generate abstract ideas suitable for pediatric surgery 
conferences based on existing research.
• Assign roles such as medical researcher and medical 
article writer.
• Request in structured document format (JSON for­
mat) rather than free text.
By applying these techniques, scholars can utilize 
LLMs for research idea generation. Through step-by-
step questioning, researchers can expand their thinking 
to develop outlines, establish research directions, syn­
the­size existing research, and conduct preliminary inve­
stiga­tions before beginning main research activities.
LLM is also a powerful tool for helping researchers 
plan their studies. It provides detailed guidance on study 
design elements, including participant selection, samp­
ling strategies, data collection methods, and analytica

Lee JM. • Evaluating LLMs in research
240
www.e-apem.org
potential challenges.
Key considerations include the model's potential for 
generating inaccurate information, inherent biases, 
intellectual property concerns, data privacy risks, limi­
ted access to current information, possible deterioration 
of critical thinking skills through over-reliance, and 
associa­ted ethical challenges.
Future research should address several key directions 
to overcome ChatGPT's limitations and enhance its 
research applications. Technical improvements should 
focus on reducing hallucination, minimizing bias, incor­
porating current information, and increasing model 
explainability. Promising developments in this direction 
include RAG models, which enhance accuracy and 
timeliness by combining current data retrieval with text 
generation.
Ethical considerations require comprehensive AI 
research guidelines and ensuring transparency in AI 
utilization within research contexts, including legal and 
ins


## Raw_Solution_Design


To tackle the aforementioned problem, we propose a multi-agent LLM framework, called OSS-GPT. Our solution involves multiple LLMs that work collaboratively to fulfill the intent I and provide the natural language response R. These LLMs function as a chatbot, providing OSS users with the results of their intents. As shown in Fig. 4.1, OSS-GPT is composed of the following components:

To tackle the aforementioned problem, we propose a multi-agent LLM framework, called OSS-GPT. Our solution involves multiple LLMs that work collaboratively to fulfill the intent I and provide the natural language response R. These LLMs function as a chatbot, providing OSS users with the results of their intents. As shown in Fig. 4.1, OSS-GPT is composed of the following components:


## Raw_Mitigation_During_Rlhf


Leveraging human feedback not only closes the gap between machine-generated content and human preference but also helps LLMs align with


## Table


Tableau: Median and mean rank of chatbot responsesThe median and mean ranks for each chatbot Reviewers were asked to independently rank each chatbot response on a scale of 1-8 on a composite score based on accuracy, helpfulness, directness, clinical reasoning, and quality source citation ChatGPT GPT-4 Bard 1 Bard 2 Bing Llama 2 Perplexity Claude
| Median of Ranks 3.0 | 1.5 | 4.5 | 5.0 | 6.0 | 7.5 | 4.0 | 3.0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mean of Ranks | 3.9 | 2.5 | 4.5 | 4.7 | 6.0 | 6.7 | 4.2 | 3.5 |


## Raw_Figure_4


to do next" guidance can compromise decision quality, even when core concepts are directionally accurate. In contrast, GQS medians were uniformly 4.0 across all models (Table 3), reflecting limited differentiation from this single-item gestalt measure and suggesting a ceiling effect driven by attributes where LLMs are broadly strong (e.g., fluency, organization, and confident tone). This pattern aligns with prior research showing that human preference ratings can diverge from decisionrelevant quality: in one prominent evaluation, lay raters often preferred chatbot responses over physician responses, likely due to conversational completeness and tone rather than formal verifiability or guideline alignment (5,44). Methodologically, our findings emphasize the importance of prioritizing multi-item instruments that operationalize decision-critical elements (e.g., DISCERN/EQIP) rather than relying on global impressions alone when evaluating patient-facing LLM outputs.


## Raw_Metrics


Evaluation is of paramount prominence to the success of LLMs. For ChatHome, we not only hope to inject domain-related knowledge into the model, but also pay attention to the general capabilities of the model after domainization, so our evaluation includes two parts: general capability evaluation and domain capability evaluation.


## Raw_Human-Centered_Ai-Assisted_Terminology_Work_3


For màny users seeking terminologicàl informàtion, querying àn LLM-bàsed chàtbot such às ChàtGPT or Clàude offers pràcticàl àdvàntàges over consulting tràditionàl terminologicàl resources. Users càn provide textuàl or gràphicàl context ànd receive responses tàilored to their needs, ànd they càn àsk follow-up questions for clàrificàtion or àdditionàl detàil. Through retrievàl-àugmented generàtion (RAG), LLMs càn àlso provide up-to-dàte informàtion from the web or other sources. Moreover, they eliminàte the preliminàry step of identifying àn àppropriàte terminologicàl resource, às they càn àddress virtuàlly àny type of query.


## Raw_Literature_Review


meters. Notably, the paper discusses LLMs' unique capabilities as they scale in size, including in-context learning. The authors highlight the significant contributions of LLMs to the AI community and the launch of ChatGPT, a prominent AI chatbot powered by LLMs. The survey is structured around four key aspects of LLMs: pre-training, adaptation tuning, utilization, and capacity evaluation. Additionally, the paper provides insights into available resources for LLMs development and identifies further research and development areas.

meters. Notably, the paper discusses LLMs' unique capabilities as they scale in size, including in-context learning. The authors highlight the significant contributions of LLMs to the AI community and the launch of ChatGPT, a prominent AI chatbot powered by LLMs. The survey is structured around four key aspects of LLMs: pre-training, adaptation tuning, utilization, and capacity evaluation. Additionally, the paper provides insights into available resources for LLMs development and identifies further research and development areas.


## Insight


landscape: Le texte situe ChatGPT (OpenAI, fin 2022) et GPT-4/GPT-4 Vision, ainsi que Bard AI (Google) et Bing Chat (Microsoft), comme exemples représentatifs des LLM largement utilisés au moment de la rédaction.


## Raw_Natural_Language_Processing_(Nlp)


In this study, we locally deploy an open bilingual conversational LLM, Chat-GLM [22,23], and simultaneously integrate a state-of-the-art LLM, ChatGPT [24] via API, into the system to facilitate language comprehension, generation, interaction, and reasoning, as presented in Figure 3. More specifically, we leverage ChatGLM or ChatGPT to perform language understanding upon receiving user requests or input text, select appropriate models based on the intrinsic characteristics and requirements of the given task, execute the language generation with the chosen pre-trained model, and finally, summarize responses in accordance with the outcomes derived from the execution process. For the locally deployed ChatGLM, we apply multiple strategies to optimize model parameters for better performance:


## Raw_Chatbot_Evaluation


Ranking chatbot responses was an effective way to detect statistically significant differences in our experiment, but the reviewers noted the increased time and effort required to do so. It is unproven how well such rankings might approximate the subjective quality of these responses. Future research might measure the "revealed preferences" of end users by making multiple chatbots freely available and monitoring which ones they tend to use more often.


## Raw_V*_Benchmark


Pro obtains better performance than other commerical chatbots such as GPT-4V and is within a few points of the expensive LLM guided visual search solution (SEAL) proposed in (Wu and Xie, 2023). The answer options in each example are randomized so that the correct answer is not always at the same position.


## Synthese


La section METHODS présente le workflow complet du cadre MultiLLM-Chatbot, couvrant la préparation des données, l’intégration des modèles, l’infrastructure de récupération, la génération de réponse et l’évaluation multidimensionnelle. Chaque phase est conçue pour privilégier l’équité, la reproductibilité et la couverture à travers des domaines variés. Le processus est structuré selon une procédure détaillée décrite dans l’algorithme 1. Cette étude propose une évaluation complète de cinq grands modèles de langage (LLMs) – Llama, Gemini, Claude, OpenAI et DeepSeek – à travers cinq domaines critiques : l’agriculture, la biologie, l’économie, l’IoT et la médecine. En utilisant un cadre unifié intégrant des métriques telles que la similarité sémantique, l’analyse de sentiment, la similarité TF-IDF et la reconnaissance d’entités nommées, l’analyse met en évidence les forces et faiblesses spécifiques de chaque modèle. Les résultats montrent que Llama se distingue par sa robustesse et son adaptabilité, tandis que d’autres modèles présentent des performances variables selon les domaines. L’étude souligne l’importance d’une approche multidimensionnelle pour évaluer les LLMs de manière plus précise et fiable.