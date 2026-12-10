<!-- citekey: huang2025hierarchical | year: 2025 | pages: 17 -->
<!-- title: Retrieval-Augmented Generation with Hierarchical Knowledge -->
<!-- authors: Huang, Haoyu and Huang, Yongfeng and Junjie, Yang and Pan, Zhenyu and Chen, Yongqiang and Ma, Kaili and Chen, Hongzhi and Cheng, James -->
<!-- venue: Proceedings of the Findings of the Association for Computational Linguistics: EMNLP 2025 -->

# **Retrieval-Augmented Generation with Hierarchical Knowledge**

**Haoyu Huang**<sup>1</sup><sup>_,_2*</sup> **, Yongfeng Huang**<sup>2*</sup> **, Junjie Yang**<sup>2</sup> **, Zhenyu Pan**<sup>1</sup><sup>_,_2</sup> **, Yongqiang Chen**<sup>1</sup> **Kaili Ma**<sup>1</sup> **, Hongzhi Chen**<sup>1</sup> **, James Cheng**<sup>2</sup>

1KASMA.ai

2CSE, The Chinese University of Hong Kong

{haoyuhuang,zhenyupan,yqchen,klma,chenhongzhi}@kasma.ai

{haoyuhuang,zhenyupan,1155215805}@link.cuhk.edu.hk

{yfhuang22,jcheng}@cse.cuhk.edu.hk

## **Abstract**

Graph-based Retrieval-Augmented Generation (RAG) methods have significantly enhanced the performance of large language models (LLMs) in domain-specific tasks. However, existing RAG methods do not adequately utilize the naturally inherent hierarchical knowledge in human cognition, which limits the capabilities of RAG systems. In this paper, we introduce a new RAG approach, called HiRAG, which utilizes hierarchical knowledge to enhance the semantic understanding and structure capturing capabilities of RAG systems in the indexing and retrieval processes. Our extensive experiments demonstrate that HiRAG achieves significant performance improvements over the state-of-the-art baseline methods. The code of our proposed method is available at https://github.com/hhy-huang/HiRAG.

## **1 Introduction**

Retrieval Augmented Generation (RAG) (Gao et al., 2023; Lewis et al., 2020; Fan et al., 2024) has been introduced to enhance the capabilities of LLMs in domain-specific or knowledge-intensive tasks. Naive RAG methods retrieve text chunks that are relevant to a query, which serve as references for LLMs to generate responses, thus helping address the problem of "Hallucination" (Zhang et al., 2023; Tang and Yang, 2024). However, naive RAG methods usually overlook the relationships among entities in the retrieved text chunks. To address this issue, RAG systems with graph structures were proposed (Edge et al., 2024; Liang et al., 2024; Zhang et al., 2025; Peng et al., 2024a), which construct knowledge graphs (KGs) to model relationships between entities in the input documents. Although existing RAG systems integrating graph structures have demonstrated outstanding performance on various tasks, they still have some serious

> *Equal contribution. This research was conducted at kasma.ai.

limitations. GraphRAG (Edge et al., 2024) introduces communities in indexing using the Leiden algorithm (Traag et al., 2019), but the communities only capture the structural proximity of the entities in the KG. KAG (Liang et al., 2024) indexes with a hierarchical representation of information and knowledge, but their hierarchical structure relies too much on manual annotation and requires a lot of human domain knowledge, which renders their method not scalable to general tasks. LightRAG (Guo et al., 2024) utilizes a dual-level retrieval approach to obtain local and global knowledge as the contexts for a query, but it ignores the **knowledge gap** between local and global knowledge, that is, local knowledge represented by the retrieved individual entities (i.e., entity-specific details) may not be semantically related to the global knowledge represented in the retrieved community summaries (i.e., broader, aggregated summaries), as these individual entities may not be a part of the retrieved communities for a query.

We highlight two critical challenges in existing RAG systems that integrate graph structures: **(1) distant structural relationship between semantically similar entities** and **(2) knowledge gap between local and global knowledge** . We illustrate them using a real example from a public dataset, as shown in Figure 1.

Challenge (1) occurs because existing methods over-rely on source documents, often resulting in constructing a knowledge graph (KG) with many entities that are not structurally proximate in the KG even though they share semantically similar attributes. For example, in Figure 1, although the entities "BIG DATA" and "RECOMMENDATION SYSTEM" share semantic relevance under the concept of "DATA MINING", their distant structural relationship in the KG reflects a corpus-driven disconnect. These inconsistencies between semantic relevance and structural proximity are systemic in KGs, undermining their utility in RAG systems

<!-- Start of picture text -->
Global<br>The Apache Spark and MLlib ecosystem is a<br>comprehensive framework designed for large-<br>scale data processing and machine learning<br>tasks. It includes a variety of components such<br>as Spark Streaming, Spark SQL, and MLlib.<br>Retrieve<br>Knowledge Gap<br>Q: Please introduce Amazon.<br>Local Answer<br>Layer-0 "AMAZON AWS": ..."AMAZON RING": ... Amazon is primarily knownfor its expansive e-commerce<br>Layer-1 "JEFF BEZOS": ... platform, founded by Jeff<br>"ANDY JASSY": ... Bezos, which sells cloud<br> ... computing services ... ❌<br><!-- End of picture text -->

Figure 1: The challenges faced by existing RAG systems: (1) Distant structural relationship between semantically similar entities. (2) Knowledge gap between local and global knowledge.

### where contextual coherence is critical.

Challenge (2) occurs as existing methods (Guo et al., 2024; Edge et al., 2024) typically retrieve context either from global or local perspectives but fail to address the inherent disparity between these knowledge layers. Consider the query "Please introduce Amazon" in Figure 1, where global context emphasizes Amazon’s involvement in technological domains like big data and cloud computing, but local context retrieves entities directly linked to Amazon (e.g., subsidiaries, leadership). When these two knowledge layers are fed into LLMs as the contexts of a query without contextual alignment, LLMs may struggle to reconcile their distinct scopes, leading to disjointed reasoning, incomplete answers, or even contradictory outputs. For instance, an LLM might conflate Amazon’s role as a cloud provider (global) with its e-commerce operations (local), resulting in incoherent or factually inconsistent responses as the red words shown in the case. This underscores the need for new methods that bridge hierarchical knowledge layers to ensure cohesive reasoning in RAG systems.

To address these challenges, we propose **Retrieval-Augmented Generation with Hierarchical Knowledge (HiRAG)** , which integrates hierarchical knowledge into the indexing and retrieval processes. Hierarchical knowledge (Sarrafzadeh and Lank, 2017) is a natural concept in both graph structure and human cognition, yet it has been overlooked in existing approaches. Specifically, to address Challenge (1), we introduce **Indexing with Hierarchical Knowledge (HiIndex)** . Rather than simply constructing a flat KG, we index a KG hierarchically layer by layer. Each entity (or node) in a higher layer summarizes a cluster of entities in the lower layer, which can enhance

the connectivity between semantically similar entities. For example, in Figure 1, the inclusion of the summary entity "DATA MINING" strengthens the connection between "BIG DATA" and "RECOMMENDATION SYSTEM". To address Challenge (2), we propose **Retrieval with Hierarchical Knowledge (HiRetrieval)** . HiRetrieval effectively bridges local knowledge of entity descriptions to global knowledge of communities, thus resolving knowledge layer disparities. It provides a threelevel context comprising the global level, the bridge level, and the local level knowledge to an LLM, enabling the LLM to generate more comprehensive and precise responses.

In summary, we make the following main contributions:

- We identify and address two critical challenges in graph-based RAG systems: distant structural relationships between semantically similar entities and the knowledge gap between local and global information.

- We propose HiRAG, which introduces unsupervised hierarchical indexing and a novel bridging mechanism for effective knowledge integration, significantly advancing the stateof-the-art in RAG systems.

- Extensive experiments demonstrate both the effectiveness and efficiency of our approach, with comprehensive ablation studies validating the contribution of each component.

## **2 Related Work**

In this section, we discuss recent research concerning graph-augmented LLMs, specifically RAG

methods with graph structures. GNN-RAG (Mavromatis and Karypis, 2024) employs GNN-based reasoning to retrieve query-related entities. Then they find the shortest path between the retrieved entities and candidate answer entities to construct reasoning paths. LightRAG (Guo et al., 2024) integrates a dual-level retrieval method with graph-enhanced text indexing. They also decrease the computational costs and speed up the adjustment process. GRAG (Hu et al., 2024) leverages a soft pruning approach to minimize the influence of irrelevant entities in retrieved subgraphs. It also implements prompt tuning to help LLMs comprehend textual and topological information in subgraphs by incorporating graph soft prompts. StructRAG (Li et al., 2024) identifies the most suitable structure for each task, transforms the initial documents into this organized structure, and subsequently generates responses according to the established structure. Microsoft GraphRAG (Edge et al., 2024) first retrieves related communities and then let the LLM generate the response with the retrieved communities. They also answer a query with global search and local search. KAG (Liang et al., 2024) introduces a professional domain knowledge service framework and employs knowledge alignment using conceptual semantic reasoning to mitigate the noise issue in OpenIE. KAG also constructs domain expert knowledge using human-annotated schemas. ReG (Zou et al., 2025) uses LLMs to refine weak supervision signals to align retrievers in fine-grained graph-based RAG systems.

## **3 Preliminary and Definitions**

In this section, we give a general formulation of an RAG system with graph structure referring to the definitions in Guo et al. (2024) and Peng et al. (2024b).

In an RAG framework _M_ as shown in Equation 1, LLM is the generation module, _R_ represents the retrieval module, _φ_ denotes the graph indexer, and _ψ_ refers to the graph retriever:

<!-- Start of picture text -->
M  = (LLM , R ( φ, ψ )) . (1)<br><!-- End of picture text -->

When we answer a query, the answer we get from an RAG system is represented by _a_<sup>_∗_</sup> , which can be formulated as

<!-- Start of picture text -->
a ∗ =  arg  max a∈A M ( a|q, G ) , (2)<br><!-- End of picture text -->

<!-- Start of picture text -->
G =  φ ( D ) =  { ( h, r, t ) |h, t ∈V, r ∈E}, (3)<br><!-- End of picture text -->

where _M_ ( _a|q, G_ ) is the target distribution with a graph retriever _ψ_ ( _G|q, G_ ) and a generator LLM( _a|q, G_ ), and _A_ is the set of possible responses. The graph database _G_ is constructed from the original external database _D_ . We utilize the total probability formula to decompose _M_ ( _a|q, G_ ), which can be expressed as

<!-- Start of picture text -->
M ( a|q, G ) = � LLM( a|q, G )  · ψ ( G|q, G ) . (4)<br>G∈G<br><!-- End of picture text -->

Most of the time, we only need to retrieve the most relevant subgraph _G_ from the external graph database _G_ . Therefore, here we can approximate _M_ ( _a|q, G_ ) as follows:

<!-- Start of picture text -->
M ( a|q, G )  ≈ LLM( a|q, G ∗ )  · ψ ( G ∗ |q, G ) , (5)<br><!-- End of picture text -->

where _G_<sup>_∗_</sup> denotes the optimal subgraph we retrieve from the external graph database _G_ . What we finally want is to get a better generated answer _a_<sup>_∗_</sup> .

## **4 The HiRAG Framework**

HiRAG consists of the two modules, HiIndex and HiRetrieval, as shown in Figure 2. In the HiIndex module, we construct a hierarchical KG with different knowledge granularity in different layers. The summary entities in a higher layer represent more coarse-grained, high-level knowledge but they can enhance the connectivity between semantically similar entities in a lower layer. In the HiRetrieval module, we select the most relevant entities from each retrieved community and find the shortest path to connect them, which serve as the bridge-level knowledge to connect the knowledge at both local and global levels. Then an LLM will generate responses with these three-level knowledge as the context.

### **4.1 Indexing with Hierarchical Knowledge**

In the HiIndex module, we index the input documents as a hierarchical KG. First, we employ the entity-centric triple extraction to construct a basic KG _G_ 0 following (Carta et al., 2023). Specifically, we split the input documents into text chunks with some overlaps. These chunks will be fed into the LLM with well-designed prompts to extract entities _V_ 0 first. Then the LLM will generate relations (or edges) _E_ 0 between pairs of the extracted entities based on the information of the corresponding text chunks. The basic KG can be represented as

<!-- Start of picture text -->
G 0 =  { ( h, r, t ) |h, t ∈V 0 , r ∈E 0 }. (6)<br><!-- End of picture text -->

<!-- Start of picture text -->
Layer[i+1]<br>Meta Summary Entities<br>x k<br>Summary Entities Summarization by LLM Layer[i]<br>Normal Entities GMM Clustering Layer[i-1]<br>Documents HiIndex: Indexing with Hierarchical Knowledge<br>Communities Global Community Report<br>Query Reasoning PathsKey Entity Bridge Reasoning Paths Generation by LLM<br>x k<br>Flatten KG Local<br>Key Entity<br>Descriptions<br>HiRetrieval: Retrieval with Hierarchical Knowledge<br><!-- End of picture text -->

Figure 2: The overall architecture of the HiRAG framework.

The basic KG is also the 0-th layer of our hierarchical KG. We denote the set of entities (nodes) in the _i_ -th layer as _Li_ where _L_ 0 = _V_ 0. To construct the _i_ -th layer of the hierarchical KG, for _i ≥_ 1, we first fetch the embeddings of the entities in the ( _i −_ 1)-th layer of the hierarchical KG, which is denoted as

<!-- Start of picture text -->
Zi− 1 =  { Embedding( v ) |v ∈Li− 1 }, (7)<br><!-- End of picture text -->

where Embedding( _v_ ) is the embedding of an entity _v_ . Then we employ Gaussian Mixture Models (GMMs) to conduct semantical clustering on _Li−_ 1 based on _Zi−_ 1, following the method described in RAPTOR (Sarthi et al., 2024). We obtain a set of clusters as

to generate the summary entities. Here, _X_ is a small set of general concepts such as "organization", "person", "location", "event", "technology", etc., that are generated by LLM. For example, the meta summary "technology" could guide the LLM to generate summary entities such as "big data" and "AI". Note that conceptually _X_ is added as the top layer in Figure 2, but _X_ is actually not part of the hierarchical KG.

After generating the summary entities and relations in the i-th layer, we update the KG as follows:

<!-- Start of picture text -->
Ei =  Ei− 1  ∪E{i− 1 ,i}, (9)<br><!-- End of picture text -->

<!-- Start of picture text -->
Vi =  Vi− 1  ∪Li, (10)<br><!-- End of picture text -->

<!-- Start of picture text -->
Ci− 1 = GMM( Li− 1 , Zi− 1) =  {S 1 , . . . , Sc}, (8)<br><!-- End of picture text -->

where _∀x, y ∈_ [1 _, c_ ], _|Sx ∩Sy| ≥_ 0 and �1 _≤x≤c_<sup>_Sx_=</sup><sup>_Li−_1.After clustering with GMMs,</sup> the descriptions of the entities in each cluster in _Ci−_ 1 are fed into the LLM to generate a set of summary entities for the _i_ -th layer. Thus, the set of summary entities in the _i_ -th layer, i.e., _Li_ , is the union of the sets of summary entities generated from all clusters in _Ci−_ 1. Then, we create the relations between entities in _Li−_ 1 and entities in _Li_ , denoted as _E{i−_ 1 _,i}_ , by connecting the entities in each cluster _S ∈Ci−_ 1 to the corresponding summary entities in _Li_ that are generated from the entities in _S_ .

To generate summary entities in _Li_ , we use a set of meta summary entities _X_ to guide the LLM

<!-- Start of picture text -->
Gi =  { ( h, r, t ) |h, t ∈Vi, r ∈Ei}. (11)<br><!-- End of picture text -->

We repeat the above process for each layer from the 1st layer to the _k_ -th layer. We will discuss how to choose the parameter _k_ in Section 5. Also note that there is no relation between the summary entities in each layer except the 0-th layer (i.e., the basic KG).

We also employ the Leiden algorithm (Traag et al., 2019) to compute a set of communities _P_ from the hierarchical KG. Each community may contain entities from multiple layers and an entity may appear in multiple communities. For each community _p ∈P_ , we generate an interpretable semantic report using LLMs. Unlike existing methods such as GraphRAG (Edge et al., 2024) and

LightRAG (Guo et al., 2024), which identify communities based solely on direct structural proximity in a basic KG, our hierarchical KG introduces multi-resolution semantic aggregation. Higherlayer entities in our KG act as semantic hubs that abstract clusters of semantically related entities regardless of their distance from each other in a lower layer. For example, while a flat KG might separate "cardiologist" and "neurologist" nodes due to limited direct connections, their hierarchical abstraction as "medical specialists" in upper layers enables joint community membership. The hierarchical structure thus provides dual connectivity enhancement: structural cohesion through localized lower-layer connections and semantic bridging via higher-layer abstractions. This dual mechanism ensures our communities reflect both explicit relational patterns and implicit conceptual relationships, yielding more comprehensive knowledge groupings than structure-only approaches.

### **4.2 Retrieval with Hierarchical Knowledge**

We now discuss how we retrieve hierarchical knowledge to address the knowledge gap issue. Based on the hierarchical KG _Gk_ constructed in Section 4.1, we retrieve three-level knowledge at both local and global levels, as well as the bridging knowledge that connects them.

To retrieve local-level knowledge, we extract the top- _n_ most relevant entities _V_<sup>ˆ</sup> as shown in Equation 12, where Sim( _q, v_ ) is a function that measures the semantic similarity between a user query _q_ and an entity _v_ in the hierarchical KG _Gk_ . We set _n_ to 20 as default.

<!-- Start of picture text -->
V ˆ = TopN( {v ∈Vk| Sim( q, v ) }, n ) . (12)<br><!-- End of picture text -->

To access global-level knowledge related to a query, we find the communities _P_<sup>ˆ</sup> _⊂P_ that are connected to the retrieved entities as described in Equation 13, where _P_ is computed during indexing in Section 4.1. Then the community reports of these communities are retrieved, which represent coarsegrained knowledge relevant to the user’s query.

<!-- Start of picture text -->
P ˆ = � {p|p ∩ V̸ ˆ =  ∅}. (13)<br>p∈P<br><!-- End of picture text -->

To bridge the knowledge gap between the retrieved local-level and global-level knowledge, we also find a set of reasoning paths _R_ connecting the retrieved communities. Specifically, from each community, we select the top- _m_ query-related key en-

tities and collect them into _V_<sup>ˆ</sup> _P_ ˆ, as shown in Equation 14. The set of reasoning paths _R_ is defined as the set of shortest paths between each pair of key entities according to their order in _V_<sup>ˆ</sup> _P_ ˆ, as shown in Equation 15. Based on _R_ , we construct a subgraph _R_ ˆ as described in Equation 16. Here, _R_ ˆ collects a set of triples from the KG that connect the knowledge in the local entities and the knowledge in the global communities.

<!-- Start of picture text -->
V ˆ P  ˆ = � TopN( {v ∈ p| Sim( q, v ) }, m ) , (14)<br>p∈P ˆ<br><!-- End of picture text -->

<!-- Start of picture text -->
R  = � ShortestPath Gk ( V ˆ P  ˆ[ i ] , V ˆ P  ˆ[ i +1]) ,<br>i∈ [1 ,|V ˆ  ˆ P |− 1]<br><!-- End of picture text -->

<!-- Start of picture text -->
(15)<br><!-- End of picture text -->

<!-- Start of picture text -->
R ˆ =  { ( h, r, t )  ∈Gk|h, t ∈R}. (16)<br><!-- End of picture text -->

After retrieving the three-level hierarchical knowledge, i.e., local-level descriptions of the individual entities in _V_<sup>ˆ</sup> , global-level community reports of the communities in _P_<sup>ˆ</sup> , and bridge-level descriptions of the triples in _R_<sup>ˆ</sup> , we feed them as the context to the LLM to generate a comprehensive answer to the query. We also provide the detailed procedures of HiRAG with pseudocodes in Appendix C.

### **4.3 Why is HiRAG effective?**

HiRAG’s efficacy stems from its hierarchical architecture, HiIndex (i.e., hierarchical KG) and HiRetrieval (i.e., three-level knowledge retrieval), which directly mitigates the limitations outlined in Challenges (1) and (2) as described in Section 1.

**Addressing Challenge (1):** The hierarchical knowledge graph _Gk_ introduces summary entities in its higher layers, creating shortcuts between entities that are distantly located in lower layers. This design bridges semantically related concepts efficiently, bypassing the need for exhaustive traversal of fine-grained relationships in the KG.

**Resolving Challenge (2):** HiRetrieval constructs reasoning paths by linking the top- _n_ entities most semantically relevant to a query with their associated communities. These paths represent the shortest connections between localized entity descriptions and global community-level insights, ensuring that both granular details and broader contextual knowledge inform the reasoning process.

**Synthesis:** By integrating (i) semantically similar entities via hierarchical shortcuts, (ii) global community contexts, and (iii) optimized pathways connecting local and global knowledge, HiRAG

generates comprehensive, context-aware answers to user queries.

## **5 Experimental Evaluation**

We report the performance evaluation results of HiRAG in this section.

**Baseline Methods.** We compared HiRAG with state-of-the-art and popular baseline RAG methods. **NaiveRAG** (Gao et al., 2022, 2023) splits original documents into chunks and retrieves relevant text chunks through vector search. **GraphRAG** (Edge et al., 2024) utilizes communities and we use the local search mode in our experiments as it retrieves community reports as global knowledge, while their global search mode is known to be too costly and does not use local entity descriptions. **LightRAG** (Guo et al., 2024) uses both global and local knowledge to answer a query. **FastGraphRAG** (Circlemind, 2024) integrates KG and personalized PageRank as proposed in HippoRAG (Gutiérrez et al., 2024). **KAG** (Liang et al., 2024) integrates structured reasoning of KG with LLMs and employs mutual indexing and logicalform-guided reasoning to enhance professional domain knowledge services.

**Datasets and Queries.** We used four datasets from the UltraDomain benchmark (Qian et al., 2024), which is designed to evaluate RAG systems across diverse applications, focusing on longcontext tasks and high-level queries in specialized domains. We used Mix, CS, Legal, and Agriculture datasets like in LightRAG (Guo et al., 2024). We also used the benchmark queries provided in UltraDomain for each of the four datasets. The statistics of these datasets are given in Appendix A.

**LLM.** We employed DeepSeek-V3 (DeepSeekAI et al., 2024) as the LLM for information extraction, entity summarization, and answer generation in HiRAG and other baseline methods. We utilized GLM-4-Plus (GLM et al., 2024) as the embedding model for vector search and semantic clustering because DeepSeek-V3 does not provide an accessible embedding model.

### **5.1 Overall Performance Comparison**

**Evaluation Details.** Our experiments followed the evaluation methods of recent work (Edge et al., 2024; Guo et al., 2024) by employing a powerful LLM to conduct multi-dimensional comparison. We used the **win rate** to compare different methods, which indicates the percentage of instances that

a method generates higher-quality answers compared to another method as judged by the LLM. We utilized GPT-4o (Achiam et al., 2023) as the evaluation model to judge which method generates a superior answer for each query for the following four dimensions: (1) **Comprehensiveness** : how thoroughly does the answer address the question, covering all relevant aspects and details? (2) **Empowerment** : how effectively does the answer provide actionable insights or solutions that empower the user to take meaningful steps? (3) **Diversity** : how well does the answer incorporate a variety of perspectives, approaches, or solutions to the problem? (4) **Overall** : how does the answer perform overall, considering comprehensiveness, empowerment, diversity, and any other relevant factors? For a fair comparison, we also alternated the order of the answers generated by each pair of methods in the prompts and calculated the overall win rates of each method.

**Evaluation Results.** We present the win rates of HiRAG and five baseline methods in Table 1. HiRAG consistently outperforms existing approaches across all four datasets and four evaluation dimensions in the majority of cases. Key insights derived from the results are summarized below.

_Graph structure enhances RAG systems:_ NaiveRAG exhibits inferior performance compared to methods integrating graph structures, primarily due to its inability to model relationships between entities in retrieved components. Furthermore, its context processing is constrained by the token limitations of LLMs, highlighting the importance of structured knowledge representation for robust retrieval and reasoning.

_Global knowledge improves answer quality:_ Approaches incorporating global knowledge (GraphRAG, LightRAG, KAG, HiRAG) significantly surpass FastGraphRAG, which relies on local knowledge via personalized PageRank. Answers generated without global context lack depth and diversity, underscoring the necessity of holistic knowledge integration for comprehensive responses.

_HiRAG’s superior performance:_ Among graphenhanced RAG systems, HiRAG achieves the highest performance across all datasets (spanning diverse domains) and evaluation dimensions. This superiority stems primarily from two innovations: (1) HiIndex which enhances connections between remote but semantically similar entities in the hierarchical KG, and (2) HiRetrieval which effectively

Table 1: Win rates (%) of HiRAG, its two variants (for ablation study), and baseline methods.

||**Mix**||**CS**||**Legal**||**Agricultu**|**re**|
|---|---|---|---|---|---|---|---|---|
||NaiveRAG|**HiRAG**|NaiveRAG|**HiRAG**|NaiveRAG|**HiRAG**|NaiveRAG|**HiRAG**|
|Comprehensiveness|16.6%|83.4%|30.0%|70.0%|32.5%|67.5%|34.0%|66.0%|
|Empowerment|11.6%|88.4%|29.0%|71.0%|25.0%|75.0%|31.0%|69.0%|
|Diversity|12.7%|87.3%|14.5%|85.5%|22.0%|78.0%|21.0%|79.0%|
|Overall|12.4%|87.6%|26.5%|73.5%|25.5%|74.5%|28.5%|71.5%|
||GraphRAG|**HiRAG**|GraphRAG|**HiRAG**|GraphRAG|**HiRAG**|GraphRAG|**HiRAG**|
|Comprehensiveness|42.1%|57.9%|40.5%|59.5%|48.5%|51.5%|49.0%|51.0%|
|Empowerment|35.1%|64.9%|38.5%|61.5%|43.5%|56.5%|48.5%|51.5%|
|Diversity|40.5%|59.5%|30.5%|69.5%|47.0%|53.0%|45.5%|54.5%|
|Overall|35.9%|64.1%|36.0%|64.0%|45.5%|54.5%|46.0%|54.0%|
||LightRAG|**HiRAG**|LightRAG|**HiRAG**|LightRAG|**HiRAG**|LightRAG|**HiRAG**|
|Comprehensiveness|36.8%|63.2%|44.5%|55.5%|49.0%|51.0%|38.5%|61.5%|
|Empowerment|34.9%|65.1%|41.5%|58.5%|43.5%|56.5%|36.5%|63.5%|
|Diversity|34.1%|65.9%|33.0%|67.0%|63.0%|37.0%|37.5%|62.5%|
|Overall|34.1%|65.9%|41.0%|59.0%|48.0%|52.0%|38.5%|61.5%|
||FastGraphRAG|**HiRAG**|FastGraphRAG|**HiRAG**|FastGraphRAG|**HiRAG**|FastGraphRAG|**HiRAG**|
|Comprehensiveness|0.8%|99.2%|0.0%|100.0%|1.0%|99.0%|0.0%|100.0%|
|Empowerment|0.8%|99.2%|0.0%|100.0%|0.0%|100.0%|0.0%|100.0%|
|Diversity|0.8%|99.2%|0.5%|99.5%|1.5%|98.5%|0.0%|100.0%|
|Overall|0.8%|99.2%|0.0%|100.0%|0.0%|100.0%|0.0%|100.0%|
||KAG|**HiRAG**|KAG|**HiRAG**|KAG|**HiRAG**|KAG|**HiRAG**|
|Comprehensiveness|2.3%|97.7%|1.0%|99.0%|16.5%|83.5%|5.0%|99.5%|
|Empowerment|3.5%|96.5%|4.5%|95.5%|9.0%|91.0%|5.0%|99.5%|
|Diversity|3.8%|96.2%|5.0%|95.0%|11.0%|89.0%|3.5%|96.5%|
|Overall|2.3%|97.7%|1.5%|98.5%|8.5%|91.5%|0.0%|100.0%|
||w/o HiIndex|**HiRAG**|w/o HiIndex|**HiRAG**|w/o HiIndex|**HiRAG**|w/o HiIndex|**HiRAG**|
|Comprehensiveness|46.7%|53.3%|44.2%|55.8%|49.0%|51.0%|50.5%|49.5%|
|Empowerment|43.2%|56.8%|38.8%|61.2%|47.5%|52.5%|50.5%|49.5%|
|Diversity|40.5%|59.5%|40.0%|60.0%|48.0%|52.0%|48.5%|51.5%|
|Overall|42.4%|57.6%|40.0%|60.0%|46.5%|53.5%|48.0%|52.0%|
||w/o Bridge|**HiRAG**|w/o Bridge|**HiRAG**|w/o Bridge|**HiRAG**|w/o Bridge|**HiRAG**|
|Comprehensiveness|49.2%|50.8%|46.5%|53.5%|49.5%|50.5%|47.0%|53.0%|
|Empowerment|44.2%|55.8%|43.0%|57.0%|38.5%|61.5%|41.0%|59.0%|
|Diversity|44.6%|55.4%|44.0%|56.0%|43.5%|56.5%|46.0%|54.0%|
|Overall|47.3%|52.7%|42.5%|57.5%|44.0%|56.0%|42.0%|58.0%|

bridges global knowledge with localized context to optimize relevance and coherence.

### **5.2 Hierarchical KG vs. Flat KG**

To evaluate the significance of the hierarchical KG, we replace the hierarchical KG with a flat KG (or a basic KG), denoted by **w/o HiIndex** as reported in Table 1. Compared with HiRAG, the win rates of **w/o HiIndex** drop in almost all cases and quite significantly in at least half of the cases. This ablation study thus shows that the hierarchical indexing plays an important role in the quality of answer generation, since the connectivity among semantically similar entities is enhanced with the hierarchical KG, with which related entities can be grouped together both from structural and semantical perspectives.

From Table 1, we also observe that the win rates of **w/o HiIndex** are better or comparable to those of GraphRAG and LightRAG when compared with HiRAG. This suggests that our three-level knowledge retrieval method, i.e., HiRetrieval, is effective even applied on a flat KG, because GraphRAG and LightRAG also index on a flat KG but they only use the local entity descriptions and global community reports, while **w/o HiIndex** uses an additional bridge-level knowledge.

### **5.3 HiRetrieval vs. Gapped Knowledge**

To show the effectiveness of HiRetrieval, we also created another variant of HiRAG without using the bridge-level knowledge, denoted by **w/o Bridge** in Table 1. The result shows that without the bridgelayer knowledge, the win rates drop significantly

<!-- Start of picture text -->
Community Report<br>The Apache  Spark and MLlib ecosystem is a comprehensive<br>framework designed for large-scale data processing and<br>Bridge Descriptions<br>machine learning tasks .  It includes a variety of components<br>such as Spark  Streaming,  Spark  SQL, and MLlib...<br>1.  AWS  account is required to use  Spark on  Amazon<br>EC2, showing a dependency relationship.<br>2.  SPARK  can be run on  Amazon \'s Elastic MapReduce<br>service using custom bootstrap action scripts.<br>3.  Amazon  is one of the companies that developed open Generation by LLM<br>source technologies to handle  big data . "<br><SEP>" Amazon  is one of the companies that developed Entity<br>open source technologies to handle big data . " Descriptions Answer<br>... " AMAZON AWS " : ... Amazon , founded by  Jeff Bezos ,<br>" AMAZON RING": ... not only serves as a marketplace,<br>" JEFF BEZOS ": ... but also drives global tech with  big<br>"ANDY JASSY": ... data , machine learning , and  cloud<br> ... infrastructure solutions...<br><!-- End of picture text -->

Figure 3: Answer to the query in Figure 1 with additional bridge-level knowledge.

||**Mix**|**CS**|**Legal**|**Agriculture**|
|---|---|---|---|---|
||Recall (%)|Recall (%)|Recall (%)|Recall (%)|
|Global|38.61|48.96|53.44|50.75|
|Local|83.07|81.88|78.13|64.47|

Table 2: The average knowledge coverage of bridgelevel descriptions over global- and local-level knowledge across four datasets.

across all datasets and evaluation dimensions, because there is knowledge gap between the locallevel and global-level knowledge as discussed in Section 1. We also report the knowledge coverage of bridge-level descriptions over global- and local-level knowledge in Table 2 and Appendix G, which further proofs both local- and global-level knowledge are well connected in the bridge-level descriptions.

**Case Study.** Figure 3 shows the three-level knowledge used as the context to an LLM to answer the query in Figure 1. The bridge-level knowledge contains entity descriptions from different communities, as shown by the different colors in Figure 3, which helps the LLM correctly answer the question about Amazon’s role as an e-commerce and cloud provider.

### **5.4 Determining the Number of Layers**

One important thing in HiIndex is to determine the number of layers, _k_ , for the hierarchical KG, which should be determined dynamically according to the quality of clusters in each layer. We stop building another layer when the majority of the clusters consist of only a small number of entities, meaning that the entities can no longer be effectively grouped together. To measure that, we introduce the notion of **cluster sparsity** _CSi_ , as inspired by

<!-- Start of picture text -->
100<br>75<br>Sparsity<br>50<br>Change Rate<br>25<br>0<br>0 2 4 6 8<br>Layer<br>Cluster Sparsity (%)<br><!-- End of picture text -->

Figure 4: Cluster sparsity _CSi_ and change rate from _CSi_ to _CSi_ +1, where the shadow areas represent the value ranges of the four datasets and the blue/pink lines are the respective average values.

graph sparsity, to measure the quality of clusters in the _i_ -th layer as described in Equation 17.

<!-- Start of picture text -->
� S∈Ci |S| ( |S| − 1)<br>CSi = 1  − . (17)<br>|Li| ( |Li| − 1)<br><!-- End of picture text -->

The more the clusters in _Ci_ have a small number of entities, the larger is _CSi_ , where the worst case is when each cluster contains only one entity (i.e., _CSi_ = 1). Figure 4 shows that as we have more layers, the cluster sparsity increases and then stabilizes. We also plot the change rate from _CSi_ to _CSi_ +1, which shows that there is little or no more change after constructing a certain number of layers. We set a threshold _ϵ_ = 5% and stop constructing another layer when the change rate of cluster sparsity is lower than _ϵ_ because the cluster quality has little or no improvement after that.

### **5.5 Efficiency and Costs Analysis**

To evaluate the efficiency and costs of HiRAG, we also report the token costs, the number of API calls, and the time costs of indexing and retrieval of HiRAG and the baselines in Table 3. For indexing,

|||Token|Cost|API|Calls|Time|Cost (s)|
|---|---|---|---|---|---|---|---|
|Dataset|Method|Indexing|Retrieval|Indexing|Retrieval|Indexing|Retrieval|
||GraphRAG|8,507,697|0.00|2,666|1.00|6,696|0.70|
|**Mi**|LightRAG|3,849,030|357.76|1,160|2.00|3,342|3.06|
|**x**|KAG|6,440,668|110,532.00|831|9.17|8,530|58.47|
||HiRAG|21,898,765|0.00|6,790|1.00|17,208|0.85|
||GraphRAG|27,506,689|0.00|8,649|1.00|19,255|0.98|
|**CS**|LightRAG|12,638,997|353.37|3,799|2.00|14,307|4.97|
||KAG|7,358,717|89,746.00|2,190|6.29|14,837|46.37|
||HiRAG|56,042,906|0.00|16,535|1.00|44,994|1.17|
||GraphRAG|51,168,359|0.00|13,560|1.00|30,065|1.12|
|**Ll**|LightRAG|30,299,958|353.77|9,442|2.00|21,505|5.44|
|**ega**|KAG|18,431,706|97,683.00|4,980|7.82|29,191|51.26|
||HiRAG|106,427,778|0.00|27,224|1.00|115,232|2.04|
||GraphRAG|27,974,472|0.00|8,669|1.00|20,362|1.17|
|**Ail**|LightRAG|12,031,096|354.62|3,694|2.00|13,550|5.64|
|**grcuture**|KAG|7,513,424|93,217.00|2,358|6.83|22,557|49.57|
||HiRAG|96,080,883|0.00|22,736|1.00|50,920|1.76|

Table 3: Comparisons in terms of tokens, API calls and time cost across four datasets.

we record the total costs of the entire indexing process. For retrieval, we calculate the average costs per query during the retrieval process, which could reflect the performance while the methods are deployed online.

Although HiRAG needs more time and resources to conduct indexing for better performance, we remark that indexing is offline and the total cost is only about 7.55 USD for the Mix dataset using DeepSeek-V3. In terms of retrieval, unlike KAG and LightRAG, HiRAG does not cost any tokens for retrieval. Therefore, HiRAG is more efficient for online retrieval.

reduce the indexing time. Secondly, the retrieval module requires more sophisticated query-aware ranking mechanisms. Currently, our HiRetrieval module relies solely on LLM-generated weights for relation ranking, which may affect query relevance. In the future, we will research for more effective ranking mechanisms to further improve the retrieval quality. Besides, we can also incorporate causality into HiRAG to enhance reasoning capabilities of LLMs (Liu et al., 2024; Chen et al., 2022).

<!-- References section omitted (78 lines); see original PDF -->

## **Appendix**

## **A Experimental Datasets**

|**Dataset**|**Mix**|**CS**|**Legal**|**Agriculture**|
|---|---|---|---|---|
|# of Documents|61|10|94|12|
|# of Tokens|625948|2210894|5279400|2028496|

Table 4: Statistics of datasets.

Table 4 presents the statistical characteristics of the experimental datasets, where all documents were consistently tokenized using Byte Pair Encoding (BPE) tokenizer "cl100k_base".

## **B Evaluations with Objective Metrics**

||2WikiMu|ltiHopQA|Hotpo|tQA|
|---|---|---|---|---|
|Method|EM (%)|F1 (%)|EM (%)|F1 (%)|
|NaiveRAG|15.60|25.64|21.60|40.19|
|GraphRAG|22.50|27.49|31.70|42.74|
|LightRAG|16.50|40.95|25.00|43.20|
|FastGraphRAG|20.80|44.81|35.00|49.56|
|HiRAG|**46.20**|**60.06**|**37.00**|**52.29**|

Table 5: QA performances of HiRAG and other baseline methods with EM and F1 scores.

To objectively evaluate the QA performance of HiRAG and the baseline methods, we leverage two established metrics: exact match ( **EM** ) and **F1** scores, applied to the generated answers. We perform systematic evaluations using GPT-4o-mini on two multi-hop QA datasets: **HotpotQA** (Yang et al., 2018) and **2WikiMultiHopQA** (Ho et al., 2020). For a consistent comparison with previous

work, we follow the settings of HippoRAG (Gutiérrez et al., 2024), obtaining 1,000 queries from each validation set. We did not present the results of KAG because, despite our efforts to implement it, we were unable to make it fully work on this benchmark.

Compared with the metric of win rates, the performances with EM and F1 scores can indicate HiRAG’s ability to achieve correctness. Given that the RAG system has access to richer contexts, it tends to produce more comprehensive responses. Nevertheless, while comprehensiveness, empowerment, and diversity are important qualities for the generated answers, correctness is equally essential. As illustrated in Table 5, HiRAG is also capable of generating more accurate answers compared to the baseline methods.

## **C Implementation Details of HiRAG**

We give a more detailed and formulated expression of hierarchical indexing (HiIndex) and hierarchical retrieval (HiRetrieval). As described in Algorithm 1, the hierarchical knowledge graph is constructed iteratively. The number of clustered layers depends on the rate of change in the cluster sparsity at each layer. As shown in Algorithm 2, we retrieve knowledge of three layers (local layer, global layer, and bridge layer) as contexts for LLM to generate more comprehensive and accurate answers.

## **D The Clustering Coefficients of HiIndex**

- **Algorithm 1:** HiIndex **Input:** Basic knowledge graph _G_ 0 extracted by the LLM; Predefined threshold _ϵ_ ;

- **Output:** Hierarchical knowledge graph _Gk_ ; 1: _L_ 0 _←V_ 0; 2: _Z_ 0 _←{_ Embedding( _v_ ) _|v ∈L_ 0 _}_ ; 3: _i ←_ 1; 4: **while** True **do** 5: _/*Perform semantical clustering*/_ 6: _Ci−_ 1 _←_ GMM( _Gi−_ 1 _, Zi−_ 1); 7: _/*Calculate cluster sparsity*/_ <u>�</u> _S∈Ci−_ <u>1</u><sup>_|S|_(</sup><sup>_|S|−_1)</sup>

- 8: _CSi ←_ 1 _− |Li−_ 1 _|_ ( _|Li−_ 1 _|−_ 1)<sup>;</sup> 9: **if** change rate of _CSi ≤ ϵ_ **then**

- 10: _i ← i −_ 1; 11: break; 12: **end if** 13: _/*Generate summary entities and relations*/_

- 14: _Li ←{}_ ; 15: _E{i−_ 1 _,i} ←{}_ ; 16: **for** _Sx_ in _Ci−_ 1 **do** 17: _L, E ←_ LLM( _Sx, X_ ); 18: _Li ←Li ∪L_ ; 19: _E{i−_ 1 _,i} ←E{i−_ 1 _,i} ∪E_ ; 20: **end for** 21: _Zi_ = _{_ Embedding( _v_ ) _|v ∈Li}_ ; 22: _/*Update KG*/_ 23: _Ei ←Ei−_ 1 _∪E{i−_ 1 _,i}_ ; 24: _Vi ←Vi−_ 1 _∪Li_ ; 25: _Gi ←{_ ( _h, r, t_ ) _|h, t ∈Vi, r ∈Ei}_ 26: _i ← i_ + 1;

27: **end while**

28: _k ← i_ ;

<!-- Start of picture text -->
GraphRAG<br>0.06<br>LightRAG<br>HiRAG<br>0.04<br>0.02<br>0.00<br>Mix CS Legal Agriculure<br>Dataset<br>Clustering Coefficient<br><!-- End of picture text -->

Figure 5: Comparisons between the clustering coefficients of GraphRAG, LightRAG and HiRAG across four datasets.

We calculate and compare the clustering coefficients of GraphRAG, LightRAG and HiRAG in Figure 5. HiRAG shows a higher clustering coefficient than other baseline methods, which means that more entities in the hierarchical KG constructed by the HiIndex module tend to cluster together. And this is also the reason why the HiIndex module can

29: _Gk ←{_ ( _h, r, t_ ) _|h, t ∈Vk, r ∈Ek}_ ;

improve the performance of RAG systems.

## **E A Simple Case of Hierarchical KG**

As shown in Figure 6, we fix the issues mentioned in Section 1 with a hierarchical KG. This case demonstrates that the GMMs clustered semantically similar entities "BIG DATA" and "RECOMMENDATION SYSTEM" together. The LLM summarizes "DISTRIBUTED COMPUTING" as their shared summary entities in the next layer. As a consequence, the connections between these related entities can be enhanced from a semantic perspective.

### **Algorithm 2:** HiRetrieval

- **Input:** The hierarchical knowledge graph _Gk_ ; The detected community set _P_ in _Gk_ ; The number of retrieved entities _n_ ; The number of selected key entities _m_ in each retrieved community;

- **Output:** The generated answer _a_ ;

- 1: _/*The local-layer knowledge context*/_

- 2: _V_<sup>ˆ</sup> _←_ TopN( _{v ∈Vk|_ Sim( _v, q_ ) _}, n_ );

- 3: _/*The global-layer knowledge context*/_ 4: _P_<sup>ˆ</sup> _←_<sup>�</sup> _p∈P_<sup>_{p|p ∩V̸_ˆ=</sup><sup>_ϕ}_;</sup>

- 5: _R ←{}_<sup>ˆ</sup> ;

- 6: _V_<sup>ˆ</sup> _P_ ˆ _←{}_ ;

- 7: _/*Select key entities*/_

- 8: **for** _p_ in _P_<sup>ˆ</sup> **do**

- 9: _V_ ˆ _P_ ˆ _← V_ ˆ _P_ ˆ _∪_ TopN( _{v ∈ p|_ Sim( _v, q_ ) _}, m_ );

- 10: **end for**

- 11: _/*Find the reasoning path*/_

- 12: **for** _i_ in [1 _, |V_<sup>ˆ</sup> _P_ ˆ _| −_ 1] **do**

- 13: _R ←R∪_ ShortestPath _Gk_ ( _V_<sup>ˆ</sup> _P_ ˆ[ _i_ ] _, V_<sup>ˆ</sup> _P_ ˆ[ _i_ +1]);

Figure 6: The shortest path with hierarchical KG between the entities in the case mentioned in the introduction.

shown in Table 2, the results demonstrate that our bridge-level retrieval effectively captures a significant portion of both entity-level and communitylevel information, providing empirical support for the method’s effectiveness. Here, the recall indicates that the percentage of global-level info or local-level info that is captured in the bridge-level context.

- 14: **end for**

- 15: _/*The bridge-layer knowledge context*/_

- 16: _R ←{_<sup>ˆ</sup> ( _h, r, t_ ) _∈Gk|h, t ∈R}_ ;

- 17: _/*Generate the answer*/_

- 18: _a ←_ LLM( _q, V_<sup>ˆ</sup> _, R,_<sup>ˆ</sup> _P_<sup>ˆ</sup> );

## **F Cross Validation for LLM as a Judge**

Although our LLM-based evaluation approach for the query-focused summarization task is a common practice in the performance evaluation by existing graph RAG methods (Es et al., 2024; Guo et al., 2024; Edge et al., 2024), we also conducted cross-verification using **Qwen-turbo** and **Claude3.5-sonnet** as the LLM judge to further make our experimental results more convincing. As shown in Table 6, the results consistently demonstrate HiRAG’s superiority over all the other graph RAG methods compared, confirming that our conclusions remain stable even when neutralizing LLM evaluator-specific biases. To reduce the cost, we report the results on the Mix dataset while the results on the other datasets follow a similar pattern.

## **G Knowledge Coverage of Bridge-Level Descriptions**

To further validate that both local- and global-level knowledge are well connected in the bridge-level descriptions, we counted the average token-level recall ratio of local- and global-level context in the bridge-level context across four datasets. As

## **H Prompt Templates used in HiRAG**

### **H.1 Prompt Templates for Entity Extraction**

As shown in Figure 7, we used that prompt template to extract entities from text chunks. We also give three examples to guide the LLM to extract entities with higher accuracy.

### **H.2 Prompt Templates for Entity Extraction**

As shown in Figure 7, we used that prompt template to extract entities from text chunks. We also give three examples to guide the LLM to extract entities with higher accuracy.

### **H.3 Prompt Templates for Relation Extraction**

As shown in Figure 8, we extract relations from the entities extracted earlier and the corresponding text chunks. Then we can get the triples in the basic knowledge graph, which is also the 0-th layer of the hierarchical knowledge graph.

### **H.4 Prompt Templates for Entity Summarization**

As shown in Figure 9, we generate summary entities in each layer of the hierarchical knowledge graph. We will not only let the LLM generate the summary entities from the previous layer, but also let it generate the relations between the entities of these two layers. These relations will clarify the reasons for summarizing these entities.

||**GPT-4o**||**Claude-3.5-s**|**onnet**|**Qwen-tur**|**bo**|
|---|---|---|---|---|---|---|
||NaiveRAG|**HiRAG**|NaiveRAG|**HiRAG**|NaiveRAG|**HiRAG**|
|Comprehensiveness|16.6%|83.4%|13.0%|87.0%|13.6%|86.4%|
|Empowerment|11.6%|88.4%|10.0%|90.0%|12.7%|87.3%|
|Diversity|12.7%|87.3%|28.0%|72.0%|18.2%|81.8%|
|Overall|12.4%|87.6%|11.0%|89.0%|12.7%|87.3%|
||GraphRAG|**HiRAG**|GraphRAG|**HiRAG**|GraphRAG|**HiRAG**|
|Comprehensiveness|42.1%|57.9%|39.1%|60.9%|32.4%|67.6%|
|Empowerment|35.1%|64.9%|31.8%|68.2%|33.3%|66.7%|
|Diversity|40.5%|59.5%|48.2%|51.8%|40.7%|59.3%|
|Overall|35.9%|64.1%|32.7%|67.3%|32.4%|67.6%|
||LightRAG|**HiRAG**|LightRAG|**HiRAG**|LightRAG|**HiRAG**|
|Comprehensiveness|36.8%|63.2%|36.4%|63.6%|35.5%|64.5%|
|Empowerment|34.9%|65.1%|31.8%|68.2%|35.5%|64.5%|
|Diversity|34.1%|65.9%|40.1%|59.1%|39.1%|60.9%|
|Overall|34.1%|65.9%|33.6%|66.4%|35.5%|64.5%|
||FastGraphRAG|**HiRAG**|FastGraphRAG|**HiRAG**|FastGraphRAG|**HiRAG**|
|Comprehensiveness|0.8%|99.2%|0.0%|100.0%|0.8%|99.2%|
|Empowerment|0.8%|99.2%|0.0%|100.0%|0.8%|99.2%|
|Diversity|0.8%|99.2%|0.9%|99.1%|0.8%|99.2%|
|Overall|0.8%|99.2%|0.0%|100.0%|0.8%|99.2%|
||KAG|**HiRAG**|KAG|**HiRAG**|KAG|**HiRAG**|
|Comprehensiveness|2.3%|97.7%|1.8%|98.2%|3.6%|96.4%|
|Empowerment|3.5%|96.5%|2.7%|97.3%|5.5%|94.5%|
|Diversity|3.8%|96.2%|12.7%|87.3%|10.9%|89.1%|
|Overall|2.3%|97.7%|1.8%|98.2%|3.6%|96.4%|

Table 6: Win rates (%) of HiRAG and baseline methods on four tasks with three different powerful LLMs as the evaluator.

### **H.5 Prompt Templates for RAG Evaluation**

In terms of the prompt templates we use to conduct evaluations, we utilize the same prompt design as

that in LightRAG. The prompt will let the LLM generate both evaluation results and the reasons in JSON format to ensure clarity and accuracy.

|Entity Extraction<br>-Goal-<br>Given a text document that is potentially relevant to a list of entity types, identify all entities of those types.|
|---|
|-Steps-<br>1. Identify all entities. For each identified entity, extract the following information:<br>- entity_name: Name of the entity, capitalized<br>- entity_type: One of the following types: [{entity_types}], normal_entity means that doesn’t belong to any other types.<br>- entity_description: Comprehensive description of the entity’s attributes and activities<br>Format each entity as|
|("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>)<br>Return output in English as a single list of all the entities identified in step 1. Use **{record_delimiter}** as the list<br>delimiter.<br>3. When finished, output {completion_delimiter}|
|######################<br>-Examples-<br>######################<br>Example 1:<br>Entity_types: [person, technology, mission, organization, location]<br>Text:|
|while Alex clenched his jaw, the buzz of frustration dull against the backdrop of Taylor’s authoritarian certainty. It was<br>this competitive undercurrent that kept him alert, the sense that his and Jordan’s shared commitment to discovery was an<br>unspoken rebellion against Cruz’s narrowing vision of control and order.|
|Then Taylor did something unexpected. They paused beside Jordan and, for a moment, observed the device with something akin<br>to reverence. “If this tech can be understood. . . ” Taylor said, their voice quieter, “It could change the game for us.<br>For all of us.”|
|The underlying dismissal earlier seemed to falter, replaced by a glimpse of reluctant respect for the gravity of what lay<br>in their hands. Jordan looked up, and for a fleeting heartbeat, their eyes locked with Taylor’s, a wordless clash of wills<br>softening into an uneasy truce.<br>It was a small transformation, barely perceptible, but one that Alex noted with an inward nod. They had all been brought<br>here by different paths<br>######################<br>Output:<br>("entity"{tuple_delimiter}Alex{tuple_delimiter}person{tuple_delimiter}Alex is a character who experiences frustration and<br>is observant of the dynamics among other characters.){record_delimiter}<br>("entity"{tuple_delimiter}Taylor{tuple_delimiter}person{tuple_delimiter}Taylor is portrayed with authoritarian certainty<br>and shows a moment of reverence towards a device, indicating a change in perspective.){record_delimiter}<br>("entity"{tuple_delimiter}Jordan{tuple_delimiter}person{tuple_delimiter}Jordan shares a commitment to discovery and has a<br>significant interaction with Taylor regarding a device.){record_delimiter}<br>("entity"{tuple_delimiter}Cruz{tuple_delimiter}person{tuple_delimiter}Cruz is associated with a vision of control and<br>order, influencing the dynamics among other characters.){record_delimiter}<br>("entity"{tuple_delimiter}The Device{tuple_delimiter}technology{tuple_delimiter}The Device is central to the story, with<br>potential game-changing implications, and is revered by Taylor.){record_delimiter}<br>######################<br>Example 2:<br>. . .<br>######################<br>Example 3:|
|. . .<br>######################<br>-Real Data-<br>######################<br>Entity_types: {entity_types}<br>Text: {input_text}<br>######################<br>Output:|

Figure 7: The prompt template designed to extract entities from text chunks.

Relation Extraction

-GoalGiven a text document that is potentially relevant to a list of entities, identify all relationships among the given identified entities. -Steps1. From the entities given by user, identify all pairs of (source_entity, target_entity) that are *clearly related* to each other. For each pair of related entities, extract the following information: - source_entity: name of the source entity, as identified in step 1 - target_entity: name of the target entity, as identified in step 1 - relationship_description: explanation as to why you think the source entity and the target entity are related to each other - relationship_strength: a numeric score indicating strength of the relationship between the source entity and target entity Format each relationship as ("relationship"{tuple_delimiter}<source_entity>{tuple_delimiter}<target_entity>{tuple_delimiter}< relationship_description>{tuple_delimiter}<relationship_strength>) 2. Return output in English as a single list of all the entities and relationships identified in steps 1 and 2. Use **{record_delimiter}** as the list delimiter. 3. When finished, output {completion_delimiter} ###################### -Examples###################### Example 1: Entities: ["Alex", "Taylor", "Jordan", "Cruz", "The Device"] Text:

while Alex clenched his jaw, the buzz of frustration dull against the backdrop of Taylor’s authoritarian certainty. It was this competitive undercurrent that kept him alert, the sense that his and Jordan’s shared commitment to discovery was an unspoken rebellion against Cruz’s narrowing vision of control and order.

Then Taylor did something unexpected. They paused beside Jordan and, for a moment, observed the device with something akin to reverence. “If this tech can be understood. . . ” Taylor said, their voice quieter, “It could change the game for us. For all of us.”

The underlying dismissal earlier seemed to falter, replaced by a glimpse of reluctant respect for the gravity of what lay in their hands. Jordan looked up, and for a fleeting heartbeat, their eyes locked with Taylor’s, a wordless clash of wills softening into an uneasy truce.

It was a small transformation, barely perceptible, but one that Alex noted with an inward nod. They had all been brought here by different paths ###################### Output: ("relationship"{tuple_delimiter}Alex{tuple_delimiter}Taylor{tuple_delimiter}Alex is affected by Taylor’s authoritarian certainty and observes changes in Taylor’s attitude towards the device.{tuple_delimiter}7){record_delimiter} ("relationship"{tuple_delimiter}Alex{tuple_delimiter}Jordan{tuple_delimiter}Alex and Jordan share a commitment to discovery, which contrasts with Cruz’s vision.{tuple_delimiter}6){record_delimiter}

("relationship"{tuple_delimiter}Taylor{tuple_delimiter}Jordan{tuple_delimiter}Taylor and Jordan interact directly regarding the device, leading to a moment of mutual respect and an uneasy truce.{tuple_delimiter}8){record_delimiter} ("relationship"{tuple_delimiter}Jordan{tuple_delimiter}Cruz{tuple_delimiter}Jordan’s commitment to discovery is in rebellion against Cruz’s vision of control and order.{tuple_delimiter}5){record_delimiter}

("relationship"{tuple_delimiter}Taylor{tuple_delimiter}The Device{tuple_delimiter}Taylor shows reverence towards the device, indicating its importance and potential impact.{tuple_delimiter}9){completion_delimiter} ###################### . . . ###################### . . . ###################### -Real Data###################### Entities: {entities} Text: {input_text} ###################### Output:

Figure 8: The prompt template designed to extract relations from entities and text chunks.

Summary Entity and Relation Extraction

-GoalYou are tasked with analyzing a set of entity descriptions and a given list of meta attributes. Your goal is to summarize at least one attribute entity for the entity set in the given entity descriptions. And the summarized attribute entity must match the type of at least one meta attribute in the given meta attribute list (e.g., if a meta attribute is "company", the attribute entity could be "Amazon" or "Meta", which is a kind of meta attribute "company"). And it should be directly relevant to the entities described in the entity description set. The relationship between the entity set and the generated attribute entity should be clear and logical.

-Steps1. Identify at least one attribute entity for the given entity description list. For each attribute entity, extract the following information:

- entity_name: Name of the entity, capitalized

- entity_type: One of the following types: [{meta_attribute_list}], normal_entity means that doesn’t belong to any other

- types.

- entity_description: Comprehensive description of the entity’s attributes and activities

- Format each entity as

("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>)

2. From each given entity, identify all pairs of (source_entity, target_entity) that are *clearly related* to the summary entities identified in step 1. And there should be no relations between the summary entities. For each pair of related entities, extract the following information:

- source_entity: name of the source entity, as given in entity list

- target_entity: name of the target entity, as identified in step 1

- relationship_description: explanation as to why you think the source entity and the target entity are related to each other - relationship_strength: a numeric score indicating strength of the relationship between the source entity and target entity Format each relationship as ("relationship"{tuple_delimiter}<source_entity>{tuple_delimiter}<target_entity>{tuple_delimiter}< relationship_description>{tuple_delimiter}<relationship_strength>)

3. Return output in English as a single list of all the entities and relationships identified in steps 1 and 2. Use **{record_delimiter}** as the list delimiter.

4. When finished, output {completion_delimiter}

###################### -Examples###################### Example 1: Input: Meta summary entity list: ["company", "location"] Entity description list: [("Instagram", "Instagram is a software developed by Meta, which captures and shares the world’s moments. Follow friends and family to see what they’re up to, and discover accounts from all over the world that are sharing things you love."), ("Facebook", "Facebook is a social networking platform launched in 2004 that allows users to connect, share updates, and engage with communities. Owned by Meta, it is one of the largest social media platforms globally, offering tools for communication, business, and advertising."), ("WhatsApp", "WhatsApp Messenger: A messaging app of Meta for simple, reliable, and secure communication. Connect with friends and family, send messages, make voice and video calls, share media, and stay in touch with loved ones, no matter where they are")] ####### Output:

("entity"tuple_delimiter"Meta"tuple_delimiter"company"tuple_delimiter"Meta, formerly known as Facebook, Inc., is an American multinational technology conglomerate. It is known for its various online social media services."){record_delimiter} ("relationship"tuple_delimiter"Instagram"tuple_delimiter"Meta"tuple_delimiter"Instagram is a software developed by Meta."tuple_delimiter8.5){record_delimiter} ("relationship"tuple_delimiter"Facebook"tuple_delimiter"Meta"tuple_delimiter"Facebook is owned by Meta."tuple_delimiter9.0){record_delimiter} ("relationship"tuple_delimiter"WhatsApp"tuple_delimiter"Meta"tuple_delimiter"WhatsApp Messenger is a messaging app of Meta."tuple_delimiter8.0){record_delimiter} ###################### Example 2: . . . ###################### Example 3: . . . ###################### -Real Data###################### Input: Meta summary entity list: {meta_attribute_list} Entity description list: {entity_description_list} ####### Output:

Figure 9: The prompt template designed to generate summary entities and the corresponding relations.
