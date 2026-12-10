<!-- citekey: zhuang2026linearrag | year: 2026 | pages: 23 -->
<!-- title: LinearRAG: Linear Graph Retrieval Augmented Generation on Large-Scale Corpora -->
<!-- authors: Zhuang, Luyao and Chen, Shengyuan and Xiao, Yilin and Zhou, Huachi and Zhang, Yujing and Chen, Hao and Zhang, Qinggang and Huang, Xiao -->
<!-- venue: Proceedings of the Fourteenth International Conference on Learning Representations (ICLR) -->

# LINEARRAG: LINEAR GRAPH RETRIEVAL AUGMENTED GENERATION ON LARGE-SCALE CORPORA

**Luyao Zhuang**<sup>1</sup> **, Shengyuan Chen**<sup>_∗_1</sup><sup>_∗_</sup> **, Yilin Xiao**<sup>1</sup> **, Huachi Zhou**<sup>1</sup><sup>_†_</sup> **, Yujing Zhang**<sup>1</sup> **Hao Chen**<sup>1</sup> , **Qinggang Zhang**<sup>1</sup><sup>_†_</sup> , **Xiao Huang**<sup>1</sup>

1The Department of Computing, Hong Kong Polytechnic University, Hong Kong SAR _{_ luyao.zhuang,yilin.xiao,yu-jing.zhang _}_ @connect.polyu.hk; huachi.zhou@connect.polyu.hk; sundaychenhao@gmail.com; _{_ sheng-yuan.chen,qinggang.zhang,xiao.huang _}_ @polyu.edu.hk<sup>_†_</sup>

## ABSTRACT

Retrieval-Augmented Generation (RAG) is widely used to mitigate hallucinations of Large Language Models (LLMs) by leveraging external knowledge. While effective for simple queries, traditional RAG systems struggle with large-scale, unstructured corpora where information is fragmented. Recent advances incorporate knowledge graphs to capture relational structures, enabling more comprehensive retrieval for complex, multi-hop reasoning tasks. However, existing graph-based RAG (GraphRAG) methods rely on unstable and costly relation extraction for graph construction, often producing noisy graphs with incorrect or inconsistent relations that degrade retrieval quality. In this paper, we revisit the pipeline of existing GraphRAG systems and propose **<u>Linear</u>** Graph-based **<u>R</u>** <u>etrieval-</u> **<u>A</u>** <u>ugmented</u> **<u>G</u>** <u>eneration (</u> **LinearRAG** ), an efficient framework that enables reliable graph construction and precise passage retrieval. Specifically, LinearRAG constructs a relation-free hierarchical graph, termed Tri-Graph, using only lightweight entity extraction and semantic linking, avoiding unstable relation modeling. This new paradigm of graph construction scales linearly with corpus size and incurs no extra token consumption, providing an economical and reliable indexing of the original passages. For retrieval, LinearRAG adopts a two-stage strategy: (i) relevant entity activation via local semantic bridging, followed by (ii) passage retrieval through global importance aggregation. Extensive experiments on four benchmark datasets demonstrate that LinearRAG significantly outperforms baseline models. Our code and datasets are available at https://github.com/DEEP-PolyU/LinearRAG.

## 1 INTRODUCTION

Retrieval-Augmented Generation (RAG) has emerged as a promising approach to enhance Large Language Models (LLMs) by leveraging external knowledge bases (Gao et al., 2023; Zhou et al., 2025a). However, existing RAG systems struggle with the complexities of large-scale, unstructured corpora in real-world scenarios, where the relevant information is frequently distributed unevenly across heterogeneous documents. The context retrieved by RAG systems is often voluminous, intricate, and lacks clear organization, leading to issues of variability in accuracy and coherence (Sun et al., 2024; Zhang et al., 2024). Although recent advances attempt to manage this by segmenting documents into smaller chunks for efficient indexing (Borgeaud et al., 2022; Izacard et al., 2023; Jiang et al., 2023), this strategy often results in the loss of critical contextual details, impairing retrieval accuracy and reasoning capabilities for complex tasks (Han et al., 2024; Zhang et al., 2025b).

To address this, Graph Retrieval-Augmented Generation (GraphRAG) (Zhang et al., 2025b; Procko & Ochoa, 2024; Xiao et al., 2025a) has recently emerged as a powerful paradigm that leverages external structured graphs to model the hierarchical structure of background knowledge (Han et al., 2024). Specifically, early work, like RAPTOR (Sarthi et al., 2024) and Microsoft’s

> _∗_ Equal contribution.

> _†_ Corresponding author: Qinggang Zhang, Huachi Zhou.

GraphRAG (Edge et al., 2024), organizes knowledge through recursive summarization and community detection with LLM-generated synopses, enabling coarse-to-fine retrieval for comprehensive responses. Building on this, recent approaches, including GFM-RAG (Luo et al., 2025a), G- Retriever (He et al., 2024), and LightRAG (Guo et al., 2024), integrate specialized encoders and objectives, such as query-dependent GNNs, Prize Collecting Steiner Trees, and dual-level indexing, to improve multi-hop generalization, scalability, and efficiency. More recently, HippoRAG (Guti´errez et al., 2024) and its enhancement HippoRAG2 (Guti´errez et al., 2025) draw inspiration from cognitive processes to utilize personalized PageRank for multi-hop retrieval. These strategies significantly improve retrieval precision and contextual depth, enabling LLMs to address complex, multi-hop queries more effectively.

<!-- Start of picture text -->
a) Naive RAG<br>Chunking Encoding Retrieval Generation<br>Corpus Chunks Embeddings Passage Answer<br>b) GraphRAG<br>NER Relation Retrieval Generation<br>Extraction<br>Corpus Entity Knowledge Graph Subgraph Answer<br>c) LinearRAG<br>NER Semantic  Retrieval Generation<br>Linking<br>Corpus Entity Tri-Graph Passage Answer<br><!-- End of picture text -->

Figure 1: Three paradigms of RAG systems.

Despite its conceptual promise and theoretical superiority, recent studies reveal that GraphRAG models frequently underperform even naive RAG approaches on many real-world applications (Han et al., 2025; Zhou et al., 2025c; Zhuang et al., 2025). This performance degradation mainly stems from the poor quality of automatically constructed knowledge graphs. While graph-based retrieval increases recall of relevant knowledge, it concurrently introduces substantial noise and ambiguities into the retrieved contexts, due to errors in graph construction. Specifically, two critical deficiencies undermine graph quality, including (i) local inaccuracy: relation extraction processes exhibit signifi-

cant error rates, resulting in inaccurate semantic relationships between entities. (ii) global inconsistency: the absence of mechanisms to enforce hierarchical consistency and global coherence during extraction leads to structurally fragmented graphs with poor connectivity. These deficiencies collectively manifest as structural conflicts and semantic ambiguity within the knowledge graph, which subsequently corrupt the retrieval and generation processes. Although recent attempts have been made to refine graph quality via bottom-up clustering-based community summarization (Edge et al., 2024; Guti´errez et al., 2025; Wang et al., 2025) or topic modeling (Sarthi et al., 2024) to offer a broader, macro-level view of data, these unsupervised methods are vulnerable to error propagation, where inaccuracies in entity relationships are amplified at higher levels of abstraction.

In this paper, we revisit the pipeline of existing GraphRAG systems and propose **<u>Linear</u>** Graphbased **<u>R</u>** <u>etrieval-</u> **<u>A</u>** <u>ugmented</u> **<u>G</u>** <u>eneration (</u> **LinearRAG** ), a framework that enables efficient, reliable graph construction and precise corpus retrieval with multi-hop reasoning. The core idea of LinearRAG is to simplify the complex relational graph into a linear, easy-to-index view by focusing solely on modeling the semantics between target entities and the underlying text passages. Instead of relying on costly relation extraction, LinearRAG constructs a hierarchical graph from entities, sentences, and passages, using only lightweight entity extraction and semantic linking. On top of this graph, LinearRAG introduces a two-stage passage retrieval technique: ❶ **local semantic bridging for entity activation** , which identifies contextually relevant entities beyond literal matches by propagating semantic similarity in sentences to mine multihop contextual association; and ❷ **global importance aggregation for passage retrieval** , which applies personalized PageRank over the activated subgraph to aggregate passage importance from a holistic perspective. Together, these modules enable LinearRAG to achieve scalable, accurate, and noise-resilient retrieval for complex queries. Our overall contributions are summarized as follows:

- We identify key limitations in existing GraphRAG systems, specifically highlighting how reliance on unstable relation extraction introduces noise and structural inconsistencies. This motivates the design of LinearRAG, a novel framework that enables reliable graph construction and precise passage retrieval while maintaining linear scalability.

- LinearRAG constructs a relation-free hierarchical graph, called Tri-Graph, using only lightweight entity extraction and semantic linking, which avoids the instability of traditional relation modeling and reduces indexing time by over 77%.

- On top of the constructed graph, we design a two-stage retrieval mechanism that combines local semantic bridging for precise entity activation with global importance aggregation for

<!-- Start of picture text -->
Evidence Recall Context Relevance Accuracy<br>80%<br>75.01% 74.57%<br>71.85% 71.41%<br>70%<br>62.87%61.68%<br>60%<br>54.61%55.75% 54.36% 55.04%<br>50%<br>42.64%<br>40% 36.86%<br>30%<br>Vanilla RAG (Top-5) RAPTOR LightRAG HippoRAG<br><!-- End of picture text -->

(a) Retrieval and Generation Performance (%) of vanilla RAG _v.s._ typical GraphRAG baselines.

<!-- Start of picture text -->
Local inaccuracy: Per-triple knowledge quality<br>Einstein did not win the Nobel  Relation (Einstein, won Nobel Prize<br>Prize for his theory of relativity. Extraction for, theory of relativity )<br>Global inconsistency: Inter-triple coherence failures<br>UL is a major subcategory of AI  (AI, subcategory, UL )<br>that focuses on finding patterns<br>in data without labeled examples. ExtractionRelation (AI, subcategory, NLP )<br>AI encompasses several major sub-<br>categories, including NLP and CV. (AI, subcategory, CV )<br><!-- End of picture text -->

(b) Two types of errors in knowledge graphs brought by imperfect relation extraction methods.

Figure 2: **(a) Retrieval and generation rerformance (%) of Vanilla RAG** **_v.s._ GraphRAG Baselines.** Notably, the evaluation on Medical dataset measures GPT-based accuracy, context relevance, and evidence recall across different RAG baselines. **(b) Case study of relation errors in knowledge graph construction** from local inaccuracy and global inconsistency perspectives.

- passage recall. This integrated strategy enables more accurate, noise-resilient, and singlepass multi-hop retrieval.

- We conduct extensive experiments on four benchmark datasets, demonstrating that LinearRAG consistently outperforms state-of-the-art baselines in terms of retrieval quality, generation accuracy, and scalability, validating its practicality for real-world applications.

## 2 PRELIMINARY STUDY

In this section, we conducted a series of preliminary studies to investigate the effect of graphs used in RAG systems. Our findings reveal critical flaws in graph construction that explain the underlying causes of GraphRAG’s frequent underperformance compared to naive RAG in traditional tasks.

### 2.1 PERFORMANCE DEGRADATION IN GRAPHRAG SYSTEMS

GraphRAG models frequently underperform traditional RAG approaches on many real-world tasks. Specifically, our experiments on GraphRAG-Bench (Xiang et al., 2025) demonstrate that while GraphRAG leverages graph structures to enhance recall by retrieving a wider array of potentially relevant passages, this gain is offset by a significant introduction of noisy and ambiguous contextual information. Specifically, GraphRAG methods such as LightRAG and HippoRAG achieve moderate improvements in evidence recall, but exhibit significantly lower context relevance, ranging from 36.86% to 54.61%, compared to Vanilla RAG, which attains 62.87% performance. This suggests that although graph-based retrieval expands the scope of contextual information, it introduces substantial noise that compromises the relevance and reliability of generated answers. For example, in a question-answering task about “climate change impacts”, GraphRAG might retrieve passages related to “economic policies” due to tenuous graph links. In contrast, vanilla RAG preserves tighter alignment with the query context, leading to more accurate and stable outputs.

### 2.2 GRAPH QUALITY AND ERROR ANALYSIS

To diagnose the root cause of performance degradation observed in Figure 2a, we performed a finegrained error analysis on the knowledge graphs used in GraphRAG. Our analysis revealed that this performance degradation stems directly from deficiencies in knowledge graph construction. Traditional GraphRAG pipelines rely on explicit relation extraction to construct relational graphs, which usually introduce errors at two levels: (i) Local Inaccuracies: relation extraction models often produce factually incorrect triples. For example, as shown in Figure 2b, the sentence “Einstein did not win the Nobel Prize for his theory of relativity” may be misrepresented as (Einstein, won Nobel Prize for, theory of relativity), fundamentally altering factual meaning. (ii) Global Inconsistencies: existing relation extraction is performed locally on individual text passages, with no mechanism to validate or reconcile connections across the entire corpus, leading to redundant or contradictory relations. For example, “AI” may be linked to “Unsupervised Learning,” “NLP,” and “CV” as parallel

<!-- Start of picture text -->
I. Offline Construction<br>Chunking Extract by  e Semantic PassageEntity Iter. i EntitiesPost-filtered  ... Passages ...<br>SpaCy Linking<br>Sentence<br>corpusII. Online Retrievalpassage Stage 1. Entity ActivationSentence Entity Tri-Graph Iter. i EntitiesPre-filtered Dynamic Pruning0.8 0.6 0.4 ... 0.1 Activated Entities Aggregation ScoreEntities ...<br>...<br>NER by  Entity Activation via  ...<br>SpaCy Semantic Bridging Semantic Propagation<br>Question Initial Entities Activated Entities SentencesIter. i-1  ... Query Vector<br>Hybrid Initialization for Passage Nodes Stage 2. Passage RetrievalPersonalized PageRank  ... Generation Iter. i-1 EntitiesQ-S RelevanceCalculation  ... Similarity ScoreDPR-based  Passage Vector i<br>Top K passage nodes Answer Entity Activation via  Hybrid Initialization for<br>Semantic Bridging Passage Nodes<br><!-- End of picture text -->

Figure 3: **The overall pipeline of the proposed LinearRAG framework. I. Offline Construction.** Initially, we construct a Tri-graph containing entity, sentence, and passage nodes, with edges connecting entities to sentences and entities to passages. **II. Online Retrieval.** We first activate relevant entities via local semantic bridging on the entity-sentence subgraph while fixing passage nodes, then using the activated entities to aggregate global importance scores, finally, perform passage retrieval via personalized PageRank on the entity-passage subgraph while fixing sentence nodes.

subcategories without hierarchical coherence (e.g., that NLP and CV are subfields of AI, while “Unsupervised Learning” is a technique used within them). This structural ambiguity directly misleads the retrieval process, introducing semantic noise based on these inconsistent connections.

### 2.3 DISCUSSION

The conventional GraphRAG pipeline relies heavily on explicit relation extraction and triple-based knowledge representation. While this approach aims to summarize passages into structured relational forms, it faces two fundamental issues: **First, extracting concise and accurate relational triples is computationally expensive and linguistically challenging.** Relations expressed in natural language are often complex and context-dependent, and often nuanced or compositional to be accurately distilled into atomic triples; for example, the sentence “Rachel reluctantly agreed to go running with Phoebe” cannot be cleanly reduced to a single atomic triple without losing critical semantic nuance. **Second, explicit relation extraction is unnecessary.** Aligned entities, rather than relations, serve as the primary anchors connecting information distributed across passages. The original text preserves relational semantics in full context, which can be interpreted dynamically by large language models during inference, without relying on error-prone extraction.

## 3 THE FRAMEWORK OF LINEARRAG

Preliminary findings indicate that explicit relation extraction is not only computationally expensive but also largely unnecessary. These insights inform our revisit of the design of GraphRAG components, culminating in two central claims: (i) Aligned entities serve as the primary anchors connecting information distributed across passages. (ii) Contextual relations are best preserved within the original passages, eliminating the need for explicit relation extraction.

Motivated by this idea, we introduce a new GraphRAG paradigm as in Figure 3. It constructs a graph that contains three types of nodes: entity nodes, sentence nodes, and passage nodes. Edges connect entities to sentences and entities to passages, represented as two adjacency matrices. Retrieval proceeds in two stages: ❶ **entity activation stage** , where we fix the passage nodes and use local semantic bridging on the entity–sentence subgraph to identify intermediate entities that connect different passages; and ❷ **passage retrieval stage** , where we fix the sentence nodes and apply personalized PageRank on the entity–passage subgraph, exploiting the activated entities in the first stage as seeds for global importance aggregation. This framework exhibits linear scalability in both graph construction and retrieval (detailed analysis in Appendix D), and we refer to it as **LinearRAG** .

### 3.1 TOKEN-FREE GRAPH CONSTRUCTION

We construct a hierarchical graph, called Tri-graph, with multiple granularities that is efficient to maintain and update. Given a corpus with a set of passages _P_ , we first segment each passage into sentences using punctuation (e.g., periods or exclamation marks), obtaining a sentence set _S_ . We then apply lightweight models (e.g., spaCy (Honnibal et al., 2020)) for named entity recognition (NER) to derive an entity set _E_ . The passages, sentences, and entities constitute three types of nodes in the graph, denoted as _Vp_ , _Vs_ , and _Ve_ , respectively.

Edges are constructed according to the following rules: if a passage _pi_ contains an entity _ej_ , we add an edge ( _Vpi, Vej_ ); likewise, if a sentence _si_ mentions an entity _ej_ , we add an edge ( _Vsi, Vej_ ). These relations correspond to two adjacency matrices: the _contain matrix C_ between passages and entities, and the _mention matrix M_ between sentences and entities.

Formally, the contain matrix _C_ is defined as an _|Vp| × |Ve|_ matrix:

<!-- Start of picture text -->
C = [ Cij ] |Vp|×|Ve|, where Cij = ⊮ {pi contains  ej }. (1)<br><!-- End of picture text -->

Here, ⊮ denotes the indicator function, with _Cij_ = 1 if _pi_ contains _ej_ , and _Cij_ = 0 otherwise. Similarly, the mention matrix _M_ is defined as an _|Vs| × |Ve|_ matrix:

<!-- Start of picture text -->
M = [ Mij ] |Vs|×|Ve|, where Mij = ⊮ {si mentions  ej }. (2)<br><!-- End of picture text -->

This design enables efficient graph updates as the corpus grows. When new passages arrive, only those passages undergo sentence segmentation, NER, and edge construction, yielding overall linear complexity. Notably, NER is both precise and efficient compared with OpenIE, and can be performed using lightweight language models (e.g., BERT-based models in spaCy) without incurring LLM token costs. In addition, the adjacency matrices _C_ and _M_ are implemented in sparse form, exploiting their intrinsic sparsity to further reduce memory usage to a linear-scalability. Finally, by retaining the original passages as knowledge carriers, the resulting graph preserves all contextual information, thereby ensuring information-lossless construction.

### 3.2 PASSAGE RETRIEVAL

With the constructed graphs serving as lossless knowledge carriers, the objective becomes identifying the most informative passages effectively. The design of graph-based retrieval is critical, as it must balance precision and recall of relevant context, particularly in the case of multihop queries. We decompose the retrieval process into two stages: a precise entity activation stage via local semantic bridging followed by a passage retrieval stage to recall globally important passages.

### 3.2.1 **FIRST STAGE** : RELEVANT ENTITY ACTIVATION VIA SEMANTIC BRIDGING

Generally, direct entity matching can miss relevant intermediate entities that bridge multihop relations, which are essential for multihop queries. Therefore, it is crucial to identify these latent connectors. However, such intermediate entities cannot be directly mined, and the massive number of entities challenges the precision of identifying them. To tackle this, we propose _relevant entity activation via semantic bridging_ . For an incoming query _q_ , the process is as follows:

**Initial entity activation** that identifies entities contained in the query _q_ and represents their activation in the knowledge graph as a sparse vector. Specifically, we first use SpaCy to extract entities from _q_ , denoted as _Eq_ . Then for each extracted entity, we find the most similar entity in the knowledge graph. The initial activation score of the matched entity is set to its similarity score:

<!-- Start of picture text -->
a q = [ a q,i ] |Ve|× 1 , where a q,i = ⊮ i =arg max ej ∈Ve sim( eq,ej )  ·  sim( eq, ei ) . (3)<br><!-- End of picture text -->

**Query-sentence relevance distribution** that computes the contextual association between the query _q_ and each sentence _si ∈ S_ , where _S_ = _{s_ 1 _, s_ 2 _, . . . , s|S|}_ is the set of sentences in the corpus. Represent these similarities as a vector:

<!-- Start of picture text -->
σq = [ σq,i ] |S|× 1 , where σq,i = sim( q, si ) . (4)<br><!-- End of picture text -->

**Semantic propagation** that propagates the similarities in _σq_ through semantic similarity extraction to activate relevant intermediate entities, enabling the bridging of multihop relations in the

knowledge graph. The entity activation vector **a** _q_ is updated with the weighted aggregation of their associated neighbors in the sentence-entity bipartite graph using the matrix _M_ from equation 2:

<!-- Start of picture text -->
a t q = MAX( M T  ( σq ⊙ ( M a t q − 1 )) ,  a t q − 1 ) , (5)<br><!-- End of picture text -->

where **a**<sup>_t_</sup> _q_<sup>is the activation vector of the entities in the</sup><sup>_tth_iteration of semantic propagation.With a</sup> few iterations, we identify a set of contextually relevant entities that anchors a subgraph in the corpus that aligns with the reasoning structure of the query. This solution mimics the _relation-matching_ process in the GraphRAG algorithms for multi-hop reasoning. Differently, our strategy performs implicit relation matching and does not rely on explicitly constructed relational knowledge graph.

Noteworthy, the vectorized formulation of equation 5 enables _n_ -hop entity activation within only _n_ iterations, where _n_ is generally small ( _≤_ 4). Each iteration involves two MatMul (matrix multiplication) and one MAX operation, which can be efficiently implemented and executed in parallel on popular machine learning platforms. Furthermore, due to the intrinsic sparsity of the matrix _M_ and the activation vector **a**<sup>_t_</sup> _q_<sup>, we can store it in a sparse format to reduce memory consumption, and</sup> reduce computation cost by applying SpMM (sparse matrix multiplication) to replace MatMul.

**Dynamic pruning.** While the above semantic bridging successfully establishes initial associations from query entities to potentially relevant intermediates, it also introduces a major challenge: the exponential growth of the search space as propagation deepens. Without proper control, irrelevant entities may repeatedly serve as new seeds, causing the process to expand combinatorially and drift into semantic regions unrelated to the original query intent. To address this issue, we perform graph pruning that constrains expansion to high-quality semantic paths. Specifically, at each propagation step, we introduce a threshold _δ_ . A newly activated entity is retained for the next iteration only if its relevance score exceeds _δ_ ; otherwise, it is pruned. Moreover, the process terminates automatically once no new entity surpasses the threshold. This adaptive mechanism ensures that propagation proceeds only along the most relevant semantic paths, while dynamically tailoring the iteration range to the complexity of each query.

### 3.2.2 **SECOND STAGE** : PASSAGE RETRIEVAL VIA GLOBAL IMPORTANCE AGGREGATION

In the first stage, relevant entities are extracted via local semantic-bridged subgraph expansion in the sentence-entity graph. These entities are used to initialize importance scores in a passage-entity graph, a bipartite graph where nodes represent passages ( _Vp_ ) and entities ( _Ve_ ), with edges connecting passages to their contained entities based on occurrence. The second stage performs global importance aggregation with hybrid initialization for passage nodes to retrieve important passages using Personalized PageRank (PPR) on the passage-entity graph to compute refined global importance scores for each node _vi ∈ Vp ∪ Ve_ :

<!-- Start of picture text -->
I ( vj )<br>I ( vi ) = (1  − d ) +  d · � (6)<br>deg( vj )<br>vj ∈B ( vi )<br><!-- End of picture text -->

Here, _d_ is the damping factor (typically 0.85), _B_ ( _vi_ ) is the set of nodes linking to _vi_ , and deg( _vj_ ) is the number of outgoing links from node _vj_ . The initial importance score for entity node _vi ∈ Ve_ is set to _I_ ( _vi|vi ∈ Ve_ ) = **a**<sup>(</sup> _q_<sup>_i_),where</sup><sup>**a**</sup> _q_<sup>=(</sup><sup>**a**</sup> _q_<sup>(1)</sup><sup>_,_</sup><sup>**a**(2)</sup> _q_<sup>_, . . ._) is a vector of entity relevance scores for</sup> query _q_ computed in the first stage. For passage nodes _v ∈ Vp_ , the initial importance score is:

<!-- Start of picture text -->
a ( q i ) ·  ln(1 +  Nei )<br>I ( v|v ∈ Vp ) = λ ·  sim( q, v ) + ln 1 + � · Wp, (7)<br>Lei<br>� � ei∈Ea ��<br><!-- End of picture text -->

where sim( _q, v_ ) is the PPR base score capturing similarity between passage _v_ and query _q_ , _Ea_ is the set of activated entities from the first stage, _Nei_ is the occurrence count of entity _ei_ in passage _v_ , _Lei_ is the hierarchical level of entity _ei_ , and _Wp_ is the passage node weight coefficient, _λ_ is a trade-off coefficient. Passages are ranked by their PPR scores _I_ ( _v|v ∈ Vp_ ), and the top- _k_ passages with the highest scores are selected for retrieval.

## 4 EXPERIMENTS

In this section, we conduct comprehensive experiments to verify the effectiveness and efficiency of LinearRAG. Specifically, we aim to answer the following questions. **Q1** (Generation Accuracy):

Table 1: **Result (%) of baselines and LinearRAG on four benchmark datasets in terms of both Contain-Match and GPT-Evaluation Accuracy.** The best result for each dataset is highlighted in **bold** , while the second result is indicated with an underline.

|**Method**|**Hotpo**|**tQA**|**2Wi**|**ki**|**MuSi**|**Que**|**Medical**|
|---|---|---|---|---|---|---|---|
||Contain-Acc.|GPT-Acc.|Contain-Acc.|GPT-Acc.|Contain-Acc.|GPT-Acc.|GPT-Acc.|
|||**_Direct Z_**|**_ero-shot LLM_**|**_Inference_**||||
|llama-8B|31.10|27.30|33.60|16.20|7.40|8.10|27.31|
|llama-13B|24.20|16.80|21.90|10.50|3.30|4.40|28.86|
|GPT-3.5-turbo|33.40|43.20|28.70|31.00|10.30|21.90|45.60|
|GPT-4o-mini|38.90|40.20|36.30|31.40|13.60|15.80|42.10|
||**_V_**|**_anilla Retri_**|**_eval-Augment_**|**_ed-Generati_**|**_on_**|||
|Retrieval (Top-1)|46.30|49.10|36.60|31.70|17.80|21.10|48.01|
|Retrieval (Top-3)|53.00|56.00|44.90|39.70|25.10|27.50|59.07|
|Retrieval (Top-5)|55.70|58.60|48.60|43.00|26.10|29.60|61.68|
|RerankRAG|55.90|59.60|49.30|45.30|26.70|31.80|55.43|
|RCOT|56.30|60.60|49.80|45.30|26.80|30.70|48.69|
||**_Graph-b_**|**_ased Retrie_**|**_val-Augmented_**|**_-Generatio_**|**_n Methods_**|||
|KGP|61.50|60.90|31.60|30.00|25.60|30.10|54.22|
|G-retriever|42.20|40.60|46.60|27.10|14.40|15.50|50.36|
|RAPTOR<br>|55.90|58.30|50.10|42.10|23.30|27.40|55.75|
|E<sup>2</sup>GraphRAG|61.00|63.90|54.30|38.10|23.80|26.20|58.00|
|LightRAG|60.30|59.50|55.20|39.00|27.40|28.60|54.36|
|HippoRAG|57.00|59.30|66.10|59.90|29.30|24.10|55.04|
|GFM-RAG|62.70|65.60|66.80|59.50|29.90|34.60|56.07|
|HippoRAG2|62.90|64.30|62.70|55.00|31.00|35.00|60.77|
|**LinearRAG (Ours)**|**64.30**|**66.50**|**70.20**|**63.70**|**33.90**|**37.00**|**63.72**|

How does LinearRAG perform compared to state-of-the-art GraphRAG methods in terms of generation performance? **Q2** (Efficiency Analysis): How cost-efficient and time-efficient is LinearRAG relative to existing GraphRAG approaches? **Q3** (Ablation Study): What contribution does each component of LinearRAG make to the overall performance? ( Note that for a comprehensive evaluation of LinearRAG, additional experiments on retrieval quality, parameter sensitivity, backbone analysis, large-scale efficiency analysis and case studies are presented in Appendix E.)

### 4.1 EXPERIMENTAL SETTING

**Datasets.** We first evaluate the effectiveness of LinearRAG on three widely-used multi-hop QA datasets and one domain-specific dataset, including HotpotQA (Yang et al., 2018), 2WikiMultiHopQA (2Wiki) (Ho et al., 2020), MuSiQue (Trivedi et al., 2022), and the Medical dataset from GraphRAG-Bench (Xiang et al., 2025). We follow the same evaluation method as HippoRAG, using the same corpus for retrieval and choosing 1,000 questions from each validation set. This setup allows for a fair comparison between different methods. We also test our approach on the domainspecific Medical dataset from GraphRAG-Bench (Xiang et al., 2025), showing that LinearRAG improves both generation results and retrieval quality.

**Baselines.** We categorize all the baselines into three groups: (i) Zero-shot LLM Inference: We evaluate several foundational models including LLaMA3 (8B) and LLaMA3 (13B) (Dubey et al., 2024), as well as GPT-3.5-turbo and GPT-4o-mini (OpenAI, 2023). (ii) We deploy Vanilla RAG methodologies across multiple retrieval configurations (retrieving 1, 3, or 5 top passages), combining semanticbased document retrieval with chain-of-thought reasoning prompts to guide the LLM’s generation process. Additionally, we compare against advanced RAG methods, including RerankRAG, which incorporates a reranking model to refine retrieval results, and IRCOT (Trivedi et al., 2023) for iterative retrieval-reasoning. (iii) State-of-the-art GraphRAG Systems: We compare against leading GraphRAG implementations including KGP (Wang et al., 2024), G-retriever (He et al., 2024), RAPTOR (Sarthi et al., 2024), E<sup>2</sup> GraphRAG (Zhao et al., 2025), LightRAG (Guo et al., 2024), HippoRAG (Guti´errez et al., 2024), GFM-RAG (Luo et al., 2025a), and HippoRAG2 (Guti´errez et al., 2025). Among these, RAPTOR organizes the corpus into a hierarchical tree graph; G-Retriever,

LightRAG, HippoRAG, GFM-RAG, and HippoRAG2 extract triples from passages to build structured graphs; while E<sup>2</sup> GraphRAG integrates both strategies.

**Evaluation Metrics.** We evaluate our method using four metrics across two categories. For endto-end QA performance, following existing work (Wang et al., 2025), we use: 1) Contain-Match Accuracy (Contain-Acc.), which checks if the correct answer appears in the generated response, and 2) GPT-Evaluation Accuracy (GPT-ACC.), an LLM-based metric that assesses whether the predicted answer matches the ground truth. For the Medical dataset, since golden answers consist of lengthy descriptive statements, we only evaluate using GPT-ACC. For retrieval quality assessment, we adopt metrics from GraphRAG-Bench (Xiang et al., 2025): 1) _Context Relevance_ , which measuring semantic alignment between questions and retrieved passages, and 2) _Evidence Recall_ , which evaluating whether the retrieved contents contain all necessary information for the correct answer.

**Implementations.** For consistency in implementation, all algorithms use the same embedding model, _i.e._ , all-mpnet-base-v2 (Xiao et al., 2023)). For the RerankRAG baseline, we employ the bge-reranker-large model for reranking. We set _k_ = 5 for top _k_ retrieval in all methods. All RAG approaches employ the same LLM (GPT-4o-mini) for both generation and evaluation tasks. All experiments are conducted on the hardware configuration detailed in Appendix C.

### 4.2 GENERATION ACCURACY (Q1)

To address Q1, we conduct a comprehensive evaluation of generation performance by comparing various baseline methods with LinearRAG across four benchmark datasets. The detailed experimental results are presented in Table 1. Based on our analysis, we derive the following key observations.

**Obs. 1. RAG significantly enhances zero-shot LLM performance.** Direct prompting of LLMs without external knowledge retrieval yields the poorest performance across all datasets. For instance, advanced models like GPT-4o-mini achieve only 15.80% GPT-based accuracy on the MuSiQue dataset when operating without retrieval augmentation. However, integrating relevant corpus content into prompts substantially improves performance, as Vanilla RAG with top-5 retrieved contexts increases accuracy to 29.60% on the same dataset. Such significant performance enhancement demonstrates the essential nature of RAG mechanisms for information-intensive applications.

**Obs. 2. GraphRAG methods provide crucial context missed by RAG methods for complex reasoning.** While larger _k_ values improve accuracy, even for advanced RAG methods like RerankRAG and IRCOT that incorporate reranking and iterative retrieval modules, the gains diminish at higher values, revealing vanilla RAG’s core limitation in multi-hop reasoning: it tends to overly focus on searching for mentioned entities or keywords within documents, thereby missing logic-related documents essential for the complete reasoning chain. By contrast, methods that model structural dependency in the retrieval consistently perform better. Among them, HippoRAG 2 achieves the best results across most datasets, attaining 62.90% Contain-based accuracy on HotpotQA and 31.00% on MuSiQue datasets.

**Obs. 3. LinearRAG demonstrates superior performance compared to GraphRAG methods, which suffer from sensitivity to constructed graph quality.** Typical GraphRAG methods address semantic misalignment by explicitly structuring knowledge into graphs, but their effectiveness relies heavily on relation extraction. Instead, LinearRAG gets rid of ineffective graph construction and LinearRAG outperforms all baselines by a significant margin across all datasets, empirically. Notably, LinearRAG achieves 63.70% GPT-based accuracy on 2Wiki, around 3.80% absolute improvement over the second best baseline, and boosts Contain-based accuracy to 70.20%.

### 4.3 EFFICIENCY ANALYSIS (Q2)

To better understand the associated efficiency and cost implications, we conduct a dedicated analysis on prompt statistics across different GraphRAG models during the indexing and retrieval stages by comparing their token usage and running time on 2WikiMultiHopQA dataset. The results are presented in Table 2, and we summarize our key observations as follows:

**Obs. 4. Complicated graph construction inevitably brings significant time costs during both the indexing and retrieval stages.** Models such as G-Retriever and LightRAG employ intricate schema definitions, resulting in notably poor efficiency. For instance, LightRAG requires 4,933.22

Table 2: **Efficiency and performance comparison of different GraphRAG methods.** Notably, Accuracy represents the average of Contain-Acc. and GPT-Acc. metrics. Prompt tokens represent input to LLM, and completion tokens represent LLM output. Best results are highlighted in **bold** , and second-best results are underlined.

|**Method**|**T**|**ime (s)**|**Token Co**|**nsumption (**_×_10<sup>6</sup>**)**|**Accuracy**|
|---|---|---|---|---|---|
||Indexing|Retrieval (Avg.)|Prompt|Completion||
|G-retriever|2745.94|11.487|6.05|2.26|36.85|
|RAPTOR|1323.57|0.062|0.81|0.03|46.10|
|E<sup>2</sup>GraphRAG|534.60|**0.053**|0.78|0.08|46.20|
|LightRAG|4933.22|10.963|35.52|51.16|47.10|
|HippoRAG|936.00|1.461|3.05|0.98|63.00|
|GFM-RAG|1202.77|1.211|3.05|0.98|63.20|
|HippoRAG2|1147.01|1.694|4.98|1.22|58.85|
|**LinearRAG (Ours)**|**249.78**|0.093|**0**|**0**|**66.95**|

seconds for indexing and 10.963 seconds for retrieval. These models define entities and keywords within the graph and perform both high-level and low-level retrieval. Consequently, LLMs are overburdened with processing the large volume of content retrieved from these two information sources, which results in higher fees and latency.

**Obs. 5. Reducing LLM token costs does not necessarily have a negative impact on performance.** Complicated prompt construction and completion in G-Retriever and LightRAG fail to deliver consistent performance improvements. For instance, HippoRAG2 uses only 3.05M tokens during prompt construction and 0.98M tokens in the completion stage, while HippoRAG2 consumes 4.98M tokens for prompt construction and 1.22M tokens in completion. Despite these lower token costs, both models outperform G-Retriever and LightRAG.

**Obs. 6. LinearRAG delivers the strongest overall efficiency.** Considering the whole pipeline, LinearRAG is the fastest and introduces zero token usage. While E<sup>2</sup> GraphRAG and RAPTOR are more time-efficient than LinearRAG at the retrieval stage, it comes at the cost of significantly reduced model performance, as it retrieves only directly related documents with the query without considering the structural dependencies in the reasoning chain. In comparison, the lightweight pipeline of LinearRAG avoids LLM calls for both indexing and retrieval, which minimizes latency and eliminates token costs. For deployments that demand strong performance along with speed, scalability, and cost control, LinearRAG is the most practical choice.

### 4.4 ABLATION STUDY (Q3)

**Effect of core components in LinearRAG.** LinearRAG w/o Entity Activation w/o Global Importance Aggregation We conduct systematic ablation studies on the 70% 65.40%63.15% 63.35% 66.95%64.40% 64.20% 63.72%61.69% 61.73% core components of LinearRAG across four 60% datasets. We examine two key modules: ❶ **Rel-** 50% **evant Entity Activation via Semantic Bridg-** 40% 35.45% **ing** , _i.e., w/o Entity Activation_ , which directly 31.65% 32.05% uses the initial entities extracted from the query 30% as activated entities, bypassing relevant entity 20% HotpotQAHotpotQA 2W2w **iki** Mm **ulti** hopqaHopQA Mm **u** siqueSiQue medicalMedical activation via semantic bridging, and moving directly to the passage retrieval stage. ❷ **Pas-** Figure 4: **Ablation study on key modules of Linearsage Retrieval via Global Importance AggreRAG under four different datasets.** The y-axis repre- **gation** , _i.e., w/o Global Importance Aggrega-_ sents the average of GPT-Acc. and Contain-Acc. _tion_ , which skips the global importance and directly uses the scores computed by the entity activation stage to retrieve documents from the corpus, without considering global importance relationships. The experimental results are shown in Figure 4, and we have the following findings.

Figure 4: **Ablation study on key modules of LinearRAG under four different datasets.** The y-axis represents the average of GPT-Acc. and Contain-Acc.

**Obs. 7. Each module of LinearRAG is critical for optimal performance.** The performance gains are primarily attributed to two complementary stages. In the first Stage, LinearRAG identifies contextually relevant entities through semantic similarity propagation, uncovering the hidden logical

relationships in multi-hop questions. In the second Stage, the model uses personalized PageRank algorithms on the activated subgraph to evaluate document importance from a global perspective. These two modules serve different but complementary purposes, allowing LinearRAG to achieve both effective and efficient performance.

**Impact of Pruning Strategies in LinearRAG.** As mentioned in Table 3: **Performance (%) and efficiency comparison of** Sec. 3.2.1, LinearRAG employs a **different pruning strategies on 2Wiki dataset.** “Acc” threshold _δ_ in the entity activation means the average scores of GPT-Acc. and Contain-Acc. stage to prune entity nodes with weak relevance. In this part, we investigate **Method Acc. Avg. Retrieval Time (s)** this strategy by comparing it with **LinearRAG 66.95 0.093** two variants: 1) _w/o pruning_ , which w/o pruning 64.50 0.186 retains all activated entities and uses w. dynamic threshold ( _×_ 0 _._ 5) 65.15 0.123 w. dynamic threshold ( _−_ 0 _._ 1) 65.35 0.095 a fixed number of iterations (e.g., 3 iterations), and 2) _w. dynamic threshold_ , which employs a threshold that decays with the number of iterations to examine the importance of using a fixed threshold. Specifically, we explore two decay schemes: geometric decay ( _×_ 0 _._ 5) and linear decay ( _−_ 0 _._ 1).

**Obs. 8. The fixed threshold pruning strategy in LinearRAG consistently outperforms both no pruning and dynamic threshold approaches.** As shown in Table 3, LinearRAG with fixed threshold _δ_ achieves the best overall performance. The _w/o pruning_ variant suffers significant performance drops, indicating that retaining all weakly-relevant entities introduces noise and hinders reasoning. The dynamic threshold strategies also underperform compared to the fixed threshold, demonstrating that an explicit distance-decaying threshold is unnecessary and potentially harmful because it could prematurely discard valid long-range bridges that are crucial for multi-hop reasoning or introduce more noise, while the selection of the decay factor itself is difficult and may negatively affect the model’s generalization ability across different datasets.

### **Impact of using different LLM**

**as evaluators.** To address the concern regarding potential evaluation bias from relying on a single LLM evaluator, we conduct additional experiments using three different state-of-the-art LLMs: GPT4o-mini (OpenAI, 2023), DeepSeekChat (Bi et al., 2024), and ClaudeHaiku-4.5 and compare LinearRAG against the most advanced baselines (HippoRAG2, GFMRAG, and RAPTOR) across four benchmarks.

Table 4: **Generation accuracy (%) across different LLM evaluators.** Notably, the values represent GPT-Acc.

|**Method**|**LLM Evaluator**|**HotpotQA**|**2Wiki**|**MuSiQue**|**Medical**|
|---|---|---|---|---|---|
||gpt-4o-mini|64.30|55.00|35.00|60.77|
|HippoRAG2|deepseek-chat|69.70|62.30|38.80|64.40|
||claude-haiku-4.5|63.60|58.50|35.60|62.12|
||gpt-4o-mini|65.60|59.60|34.60|56.07|
|GFMRAG|deepseek-chat|70.70|68.10|36.50|60.58|
||claude-haiku-4.5|63.60|64.80|34.30|56.84|
||gpt-4o-mini|58.30|42.10|27.40|55.75|
|RAPTOR|deepseek-chat|62.90|48.60|30.40|58.39|
||claude-haiku-4.5|57.50|44.90|27.00|56.21|
||gpt-4o-mini|**66.50**|**63.70**|**37.00**|**63.72**|
|**LinearRAG**|deepseek-chat|**72.60**|**70.20**|**39.90**|**66.54**|
||claude-haiku-4.5|**65.90**|**66.20**|**36.90**|**64.11**|

### **Obs. 9. LinearRAG consistently outperforms all baseline methods**

**across all three LLM evaluators, demonstrating robustness against evaluation bias.** As shown in Table 4, LinearRAG maintains its performance advantage regardless of which LLM is used as the evaluator. While different evaluators exhibit varying scoring patterns (e.g., DeepSeek-Chat tends to assign higher scores overall compared to Claude-Haiku-4.5), the relative ranking remains consistent.

## 5 CONCLUSION

In this work, we introduce LinearRAG, a novel GraphRAG framework that simplifies graph construction by replacing costly and error-prone relation extraction with lightweight entity extraction. It creates a hierarchical graph encompassing entities, sentences, and passages. Upon this, LinearRAG features a two-stage retrieval mechanism that advances the precision-recall Pareto frontier by jointly leveraging both local and global structural information. Extensive experiments demonstrate that LinearRAG consistently surpasses state-of-the-art baselines in retrieval precision, generation accuracy, and scalability, offering a robust and efficient solution for handling complex queries.

## ETHICS STATEMENT

The first three datasets used in the experiments including HotpotQA, 2WikiMultiHopQA and MuSiQue are widely used datasets. The medical benchmark dataset is built from public resources. Our research strictly adheres to the ICLR Code of Ethics, particularly regarding data privacy, transparency, and responsible computing practices. And there is no participant involved.

## REPRODUCIBILITY STATEMENT

We provide detailed information required to reproduce the main experimental results of the paper, including data splits and hyperparameter configurations. Additionally, for each experiment, we outline the required computational resources, such as memory usage and execution time. All baseline models are sourced from public repositories. Our code and dataset are made available. Besides that, the code and implementation details of our model are available at https: //github.com/DEEP-PolyU/LinearRAG.

## ACKNOWLEDGEMENT

The work described in this paper was fully supported by a grant from the Innovation and Technology Commission of the Hong Kong Special Administrative Region, China (Project No. GHP/391/22).

<!-- References section omitted (353 lines); see original PDF -->
