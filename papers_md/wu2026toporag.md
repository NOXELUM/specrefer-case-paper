<!-- citekey: wu2026toporag | year: 2026 | pages: 12 -->
<!-- title: TopoRAG: Graph-Based RAG via Topology-Aware Approximate Nearest Neighbor Search -->
<!-- authors: Wu, Tianhao and Luo, Siqiang -->
<!-- venue: Proceedings of the Findings of the Association for Computational Linguistics: ACL 2026 -->

# **TopoRAG: Graph-based RAG via Topology-aware Approximate Nearest Neighbor Search**

**Tianhao Wu and Siqiang Luo**<sup>*</sup> Nanyang Technological University, Singapore tianhao.wu@ntu.edu.sg, siqiang.luo@ntu.edu.sg

## **Abstract**

Retrieval-augmented generation (RAG) has become a core technique for improving the factuality and reasoning ability of large language models. Recent efforts extend RAG with graphstructured knowledge, enhancing retrieval to capture relational context beyond isolated text chunks. However, many graph-based RAG systems rely on a two-stage pipeline: (i) classical approximate nearest neighbor (ANN) search to identify top- _k_ entities in the embedding space, (ii) heuristic neighbor expansion which augments the retrieved set by traversing immediate neighbors. This design underutilizes graph topology during retrieval and often introduces noisy or high-degree neighbors, leading to suboptimal evidence selection. In this paper, we propose TopoRAG, a retrieval framework that directly integrates structural constraints into ANN search via a diameter-constrained formulation. By selecting entities whose induced subgraph satisfies a diameter bound, TopoRAG enables topology-aware and noise-controlled graph retrieval. Experiments show that our approach consistently improves precision and significantly reduces context redundancy compared to existing methods.

## **1 Introduction**

Retrieval-augmented generation (RAG) enhances large language models (LLMs) with external knowledge (Lewis et al., 2020; Gao et al., 2023; Fan et al., 2024; Chen et al., 2024). By retrieving relevant information from a large corpus and conditioning the generation process on retrieved evidence, RAG significantly improves reasoning, trustworthiness, and interpretability across a variety of tasks such as question answering (He et al., 2024; Xu et al., 2024), dialogue (Wang et al., 2024), and scientific discovery (Lála et al., 2023). However, classical RAG systems typically rely on vectorbased retrieval over unstructured document collec-

*Corresponding author.

<!-- Start of picture text -->
Query Prompt<br>LLM<br>Corpus Graph Generation<br>Retrieval<br>Answer<br><!-- End of picture text -->

Figure 1: Overview of Graph-based RAG.

tions, which is difficult to capture the rich relationships among entities and facts that naturally form graph-structured knowledge. To address this limitation, recent studies have explored graph-based RAG frameworks (Edge et al., 2024; Guo et al., 2024; Zhu et al., 2025; Zhou et al., 2025), enabling retrieval and reasoning to exploit both textual and structural contexts. As illustrated in Figure 1, graph-based RAG first transforms the corpus into a graph where entities are represented as nodes and semantic or relational links form the edges. At query time, the system retrieves graph information relevant to the user query, such as nodes, edges, subgraphs, or their associated textual data. The retrieved graph context is then combined with the query as part of the prompt, enabling the LLM to produce more grounded and context-aware responses. This graph-enhanced paradigm offers better expressiveness than vanilla RAG, supporting relational reasoning and multi-hop connections.

Despite these advantages, existing graph-based RAG pipelines still exhibit several limitations. Many current methods (Edge et al., 2024; Guo et al., 2024) first perform classical approximate nearest neighbor (ANN) search (Liu et al., 2004; Li et al., 2019) to obtain the top- _k_ entities purely in the embedding space, and then heuristically expand these entities to include their neighbors in the pre-constructed graph. This two-stage retrieval strategy fails to integrate graph structure during the initial search, leading to suboptimal entity selection and redundant expansion. The naive neighbor

<!-- Start of picture text -->
Query ANN Search Top-𝑘 Entities Query Topology-aware<br>ANN Search<br>Query<br>Embedding<br>Stage 1<br>Noisy Entities<br>Hub Entity<br>Neighbor<br>Expansion<br>Cohesive<br>Retrieved Entities<br>Entity Subgraph<br>Stage 2<br>(a) Vanilla Graph-based RAG (b) TopoRAG<br><!-- End of picture text -->

Figure 2: Frameworks of Existing Graph-based RAG and TopoRAG.

expansion often introduces noisy or high-degree (“hub”) nodes that weaken semantic relevance and reduce precision, as has been empirically noted in the earlier literature (Guo et al., 2025). As a result, the retrieval process becomes both computationally inefficient and structurally inconsistent, highlighting the limitations of current neighbor expansion pipelines and the need for more principled, structure-aware retrieval strategies.

To tackle these limitations, we formulate a new retrieval problem that incorporates explicit structural constraints into the ANN search process. Specifically, we aim to retrieve a set of entities whose induced subgraph satisfies a diameter bound, ensuring that the selected evidence is both semantically relevant and topologically coherent. Building on this formulation, we develop a diameterconstrained approximate nearest neighbor search framework that jointly reasons over embedding similarity and graph structure. This integrated design avoids the inefficiency of post-hoc expansion while preventing the inclusion of noisy or hub nodes, providing a principled alternative to existing neighbor expansion pipelines. Moreover, our framework is fully plug-and-play: it can operate directly on any pre-constructed graph derived from the corpus without requiring changes to the upstream graph-building pipeline.

Figure 2 compares our framework (dubbed as TopoRAG) with the classic graph-based RAG pipeline. In Figure 2(a), vanilla graph-based RAG follows a two-stage pipeline: Stage 1 performs embedding-only ANN search to retrieve the top- _k_ nearest entities for semantic information extraction, and Stage 2 applies a neighbor expansion over the graph for structural information extraction. Since

the semantic retrieval and structural reasoning are decoupled, this design often retrieves an entity set that is neither semantically coherent nor topologically consistent. More specifically, neighbor expansion often introduces two types of problematic entities. (i) Noisy entities have weak semantic correlation with the query, offering little useful evidence to the LLM; including them in the prompt not only adds irrelevant information but also increases token consumption. (ii) Hub entities exhibit high node degrees and are connected to a large number of unrelated documents. When such hubs are expanded, the retrieval process tends to pull in many extraneous documents, leading to oversized contexts that can mislead the LLM. In contrast, Figure 2(b) illustrates our topology-aware retrieval framework, which conducts a single-stage ANN search that directly incorporates graph structure. Instead of expanding after retrieval, our method jointly evaluates embedding similarity and graph topology during search, enabling the model to directly obtain a cohesive entity subgraph without introducing noisy or high-degree nodes.

Furthermore, to enhance the practical effectiveness of our framework, we incorporate several complementary optimizations. First, we augment the graph by leveraging strong entity co-occurrence within text chunks, thereby enriching structural connectivity beyond the corpus-derived links. Second, for complex or multi-faceted queries, we decompose the input into meaningful sub-queries and perform retrieval for each component to ensure broader and more robust coverage. Third, we adopt a hybrid retrieval strategy that complements entitylevel search with chunk-level retrieval, providing additional textual evidence when entity signals are

sparse or incomplete.

Our method achieves consistent performance gains across multiple QA benchmarks, outperforming both vanilla RAG and recent graph-based approaches. It delivers higher accuracy and recall on multi-hop reasoning tasks and shows markedly improved generation quality on narrative datasets. In contrast to retrieval pipelines that rely on post-hoc neighbor expansion, our unified retrieval design remains both effective and scalable.

Our contributions are summarized as follows:

- We introduce the first formulation of topologyaware ANN search for graph-based RAG, enabling retrieval to jointly consider embedding similarity and graph structure.

- We develop an efficient algorithm that directly retrieves a coherent, diameter-bounded subgraph, avoiding noisy or hub-dominated neighbor expansion and enabling structureaware retrieval in a single stage.

- We conduct extensive experiments across multiple QA benchmarks, demonstrating substantial improvements over both vanilla RAG and recent graph-based retrieval methods.

## **2 Related Work**

In this section, we review prior work on graphbased retrieval methods, cohensive subgraph mining, and approximate nearest neighbor search.

### **2.1 Graph-based RAG**

Graph-based RAG methods (Cao et al., 2024; Zhou et al., 2025) extend traditional retrieval-augmented generation by fusing the structure of knowledge graphs or document graphs into the RAG pipeline. Early works, such as (Lewis et al., 2020; Guu et al., 2020), rely on flat retrieval of textual chunks without considering inter-chunk relations. More recent methods, such as GraphRAG (Edge et al., 2024), HippoRAG (Jimenez Gutierrez et al., 2024), RAPTOR (Sarthi et al., 2024), and LightRAG (Guo et al., 2024), explicitly model the relationships between entities or chunks as graph edges, and perform multi-hop reasoning over the graph to enhance context selection. ArchRAG (Wang et al., 2025a) introduces an attributed community-based hierarchical retrieval framework that leverages graph structure at multi-levels of abstraction. Recent advances have also explored more learned or optimization-driven graph retrieval strategies. For

example, GFM-RAG (Luo et al., 2025) introduces a learned multi-hop retrieval framework based on a graph foundation model, while AGRAG (Wang et al., 2025b) formulates graph reasoning as an optimization problem over subgraph generation. These approaches highlight the benefit of incorporating graph connectivity into retrieval, which motivates our study on graph-structured embeddings.

### **2.2 Cohesive Subgraph Mining**

Cohesive subgraph mining (Wang et al., 2008; Moser et al., 2009) studies how to identify structurally compact or densely connected subgraphs under explicit graph-theoretic constraints. Representative formulations include _k_ -core (Kong et al., 2019), _k_ -truss (Cohen, 2008), and clique relaxation (Balasundaram and Pajouh, 2013). These methods are primarily developed for graph mining and community discovery (Lanciano et al., 2024; Fang et al., 2019) on a given graph, where the goal is to retrieve subgraphs satisfying certain structural properties. They do not explicitly model embedding similarity or query-conditioned retrieval, and therefore cannot be directly used for graphstructured retrieval over embedding spaces.

### **2.3 Approximate Nearest Neighbor Search**

Approximate nearest neighbor (ANN) search is widely used for fast retrieval in high-dimensional embedding spaces (Li et al., 2019). Classic ANN methods are typically grouped into three representative categories: (i) partition-based methods, such as IVF (Moffat and Zobel, 1996) and LSH (Indyk and Motwani, 1998); (ii) graph-based methods, including NN-Descent (Dong et al., 2011), HNSW (Malkov and Yashunin, 2018), NSG (Fu et al., 2019), RNN-Descent (Ono and Matsui, 2023), MIRAGE (Voruganti and Özsu, 2025), and other proximity graphs (Yang et al., 2024); and (iii) quantization-based methods, such as PQ (Jegou et al., 2010), LSQ (Martinez et al., 2018), RabitQ (Gao et al., 2025), and SAQ (Li et al., 2025). These methods efficiently retrieve vectors similar to a query, but generally do not take graph structure into account, and therefore cannot be directly applied to diameter-bounded ANN search.

## **3 Topology-aware Framework**

We now introduce our topology-aware framework, called TopoRAG, built on diameter-constrained ANN retrieval.

### **3.1 Overview**

Our framework consists of an offline indexing stage and an online retrieval stage.

**Offline Indexing.** We begin by constructing an entity graph from the corpus and augmenting it with additional edges derived from entity co-occurrence within text chunks, which enriches the structural connectivity and improves downstream retrieval coherence. Moreover, we index the text chunks themselves to support flexible chunk-level retrieval. These components form a unified graph–text indexing structure that is compatible with any existing corpus-to-graph construction pipeline.

**Online Retrieval.** Given an input query, we first decompose complex queries into several focused sub-queries to ensure adequate coverage. For each sub-query, we perform _diameter-constrained approximate nearest neighbor search_ , which retrieves a coherent set of entities whose induced subgraph satisfies a predefined diameter bound. This step forms the core of our framework, enabling retrieval that jointly reflects embedding similarity and graph topology. The retrieved entities are then mapped to their associated text chunks, and we optionally supplement them with chunk-level retrieval to create a hybrid evidence set that combines entity-level precision with broader textual coverage. This integrated process yields structurally consistent, noisecontrolled retrieval results while avoiding the pitfalls of neighbor expansion pipelines.

### **3.2 Problem Definition**

We now introduce a novel retrieval formulation termed the diameter-constrained ANN search.

Given a graph-structured database _G_ = ( _V, E_ ), where each node _vi ∈V_ has an embedding vector **h** _i ∈_ R<sup>_d_</sup> , and a query embedding **h** _q_ , we aim to find a subset of nodes _Sq ⊆V_ of fixed size _k_ that are semantically close to the query while forming a subgraph with bounded diameter.

Formally, the Diameter-Constrained Nearest Neighbor Search (DC-NNS) can be stated as:

<!-- Start of picture text -->
max<br>S⊆V Φ( q, S )<br>s.t. |S|  =  k, (1)<br>diam( G [ S ])  ≤ D,<br><!-- End of picture text -->

where Φ( _q, S_ ) measures semantic relevance between query and selected nodes (e.g., average or sum of cosine similarities), and diam( _G_ [ _S_ ]) is the

diameter of the subgraph induced by _S_ . Intuitively, this problem retrieves the _k_ most relevant nodes that are tightly connected in _G_ , enforcing locality and coherence of the retrieved subgraph.

**Discussion.** The DC-NNS problem can be seen as a generalization of several classical retrieval tasks. If the query embedding exactly matches the embedding of a node in the graph, the problem reduces to identifying a local community around that node. On the other hand, if the graph structure is ignored, the problem reduces to the classical approximate nearest neighbor search in the embedding space. This shows that our formulation naturally interpolates between purely semantic retrieval and graphstructured community detection. Nevertheless, as we will show, the problem is NP-hard, making exact solutions intractable and motivating the need for efficient approximation algorithms.

**NP-hardness.** We now show that the above problem is NP-hard even under simplified conditions.

**Theorem 1.** _The diameter-constrained nearest neighbor search is NP-hard, even when the semantic relevance term_ Φ( _q, S_ ) _is replaced by a simple additive weight function w_ : _V →_ R _≥_ 0 _and the query embedding_ **h** _q is fixed._

_Proof._ We reduce from the MAXIMUM WEIGHT CLIQUE problem, which is NP-hard.

An instance of MAXIMUM WEIGHT CLIQUE consists of an undirected graph _G_<sup>_′_</sup> = ( _V_<sup>_′_</sup> _, E_<sup>_′_</sup> ) and node weights _w_<sup>_′_</sup> : _V_<sup>_′_</sup> _→_ R _≥_ 0. The goal is to find a clique _C ⊆V_<sup>_′_</sup> maximizing<sup>�</sup> _v∈C_<sup>_w′_(</sup><sup>_v_).</sup>

Given such an instance, we construct an instance of diameter-constrained nearest neighbor search as follows: let _G_ = _G_<sup>_′_</sup> , let _w_ = _w_<sup>_′_</sup> , fix the query embedding **h** _q_ arbitrarily, and set the diameter bound _D_ = 1. We define the simplified relevance as Φ( _q, S_ ) =<sup>�</sup> _v∈S_<sup>_w_(</sup><sup>_v_).</sup>

We claim that a subset _S ⊆ V_ satisfies diam( _G_ [ _S_ ]) _≤_ 1 if and only if _S_ is a clique in _G_ . Indeed, diam( _G_ [ _S_ ]) _≤_ 1 means every pair of distinct nodes in _S_ has graph distance 1, i.e., every pair is connected by an edge; this is exactly the definition of a clique. Conversely, any clique has induced diameter 1.

Therefore, maximizing Φ( _q, S_ ) subject to diam( _G_ [ _S_ ]) _≤_ 1 is equivalent to finding a maximum-weight clique in _G_<sup>_′_</sup> . Since MAXIMUM WEIGHT CLIQUE is NP-hard, the DC-NNS problem is NP-hard.

Thus, exact solutions are computationally intractable for large-scale retrieval and we next propose efficient approximate methods for DC-NNS.

### **3.3 Algorithm**

In this section, we propose two retrieval algorithms under the diameter-constrained setting: a post-filter approach and an in-filter approach. The post-filter algorithm performs standard ANN retrieval first, and then selects a subset of nodes that satisfy the diameter constraint in a separate post-processing step. In contrast, the in-filter algorithm integrates the diameter constraint directly into the retrieval process, selecting nodes that satisfy both semantic relevance and graph connectivity during the search.

**Post-filter Algorithm.** The post-filter algorithm consists of two main steps.

**ANN Retrieval:** Given a query embedding **h** _q_ , retrieve a candidate set _Cq_ of _k_<sup>_′_</sup> nearest neighbors from the embedding database using any standard ANN search method (e.g., HNSW, IVF, PQ). That is, _Cq_ = ANNS( **h** _q, k_<sup>_′_</sup> ), where _k_<sup>_′_</sup> _≥ k_ is an oversampling factor to ensure sufficient candidates for the subsequent subgraph selection.

**Diameter-Constrained Subgraph Selection:** From the candidate set _Cq_ , select a subset _Sq ⊆Cq_ of size _k_ such that the induced subgraph _G_ [ _Sq_ ] satisfies diam( _G_ [ _Sq_ ]) _≤ D_ . This can be formulated as a combinatorial selection problem, which is approximately solved by a greedy strategy: iteratively add nodes from _Cq_ that minimally increase the subgraph diameter, until _|Sq|_ = _k_ .

Algorithm 1 shows the pseudo-code of the postfilter Diameter-Constrained ANN Search (DCANNS) approach. This approach leverages existing ANN techniques for efficient candidate retrieval and enforces the diameter constraint in a post-processing step. This post-filtering strategy is plug-and-play and can be easily combined with existing ANN methods without modifying the index. However, it may discard structurally important nodes and requires careful tuning of the oversampling factor _k_<sup>_′_</sup> . If _k_<sup>_′_</sup> is set too small, the ANN stage may fail to retrieve enough structurally compatible candidates, making it impossible to select _k_ entities that satisfy the required diameter constraint. Conversely, choosing a large _k_<sup>_′_</sup> substantially increases the size of the candidate pool, forcing the postfilter step to examine many irrelevant or infeasible entities and resulting in significant computational overhead. This motivates a more integrated in-filter

<!-- Start of picture text -->
Algorithm 1:  Post-filter DC-ANNS<br>Input: Graph  G = ( V, E ), node<br>embeddings  { h i} , query  h q , subset<br>size  k , diameter bound  D ,<br>oversampling factor  k ′<br>Output: Subset  Sq ⊆V with  |Sq|  =  k  and<br>diam( G [ Sq ])  ≤ D<br>1 Cq ← ANNS( h q, k ′ ) // Retrieve<br>candidate set via ANN<br>2 Sq ←{}<br>3 while  |Sq| < k  do<br>4 v ∗ ← argmin diam( G [ Sq ∪{v} ])<br>v∈Cq\Sq<br>5<br>if  diam( G [ Sq ∪{v ∗ } ])  ≤ D  then<br>6<br>Sq ←Sq ∪{v ∗ }<br>7 else<br>8 Remove  v ∗ from  Cq<br>9 return  Sq<br><!-- End of picture text -->

### design, as described next.

**In-filter Algorithm.** To address the aforementioned issues, we now introduce an in-filter approach that enforces structural constraints directly during ANN search.

To avoid computing all pairwise distances when enforcing the diameter constraint, we first exploit a simple yet effective relationship between radius and diameter. Intuitively, if all nodes in a candidate set _C_ lie within distance _D/_ 2 from some center node _x_ , then any two nodes in _C_ are at distance at most _D_ . This yields a _radius-based sufficient condition_ for satisfying the diameter constraint.

**Lemma 1.** _Let G_ = ( _V, E_ ) _be an undirected graph with shortest-path distance dG_ ( _·, ·_ ) _, and let C ⊆V be a candidate set of nodes. Suppose there exists a node x ∈C such that_

<!-- Start of picture text -->
dG ( x, v )  ≤ D ∀v ∈C.<br>2 ,<br><!-- End of picture text -->

_Then the induced subgraph on C satisfies the diameter constraint, i.e.,_

<!-- Start of picture text -->
diam( C ) = u,w max ∈C dG ( u, w ) ≤ D.<br><!-- End of picture text -->

_Proof._ See Appendix A.

The lemma provides a fast acceptance test: Once we find a center _x_ such that all nodes in _C_ lie inside its _D/_ 2-neighborhood, the diameter constraint is guaranteed to hold and we do not need to compute all pairwise distances.

To obtain a practical pruning strategy, we adopt a multi-center radius test as a heuristic filter. Instead of assuming that the candidate set admits a single center with radius at most _D/_ 2, we progressively enforce radius consistency with respect to multiple randomly selected centers. Concretely, we randomly select _R_ temporary centers from the current candidate set. For each center _x_ , we remove nodes _v_ that violate the radius test, i.e., _dG_ ( _x, v_ ) _> D/_ 2. After iterating over all centers, any remaining node is within distance _D/_ 2 of all selected centers. By Lemma 1, using any of these centers as _x_ , the induced subgraph over the remaining nodes has diameter at most _D_ .

We further refine the in-filter procedure with a replacement-based heuristic. When the candidate set reaches its capacity, we first apply a necessary rejection test: a new node is considered for insertion only if it lies within distance _D_ of at least one existing node, as formalized in Lemma 2.

**Lemma 2.** _Let G_ = ( _V, E_ ) _be an undirected graph with shortest-path distance dG_ ( _·, ·_ ) _. Let S ⊆V be a nonempty node set and let v ∈V \ S. If_

<!-- Start of picture text -->
dG ( v, u )  > D, ∀ u ∈S,<br><!-- End of picture text -->

_then we have_ diam( _G_ [ _S ∪{v}_ ]) _> D._

_Proof._ See Appendix A.

We then attempt to replace a non-articulation node with the largest semantic distance to the query, and explicitly verify the diameter constraint after replacement. This strategy preserves structural connectivity while allowing the candidate set to adaptively incorporate semantically stronger nodes. More details can be found in Appendix B.

### **3.4 Optimization**

We further introduce several optimizations to enhance the robustness and coverage of the topologyaware retrieval framework.

**Graph Augmentation via Entity Co-occurrence.** Given the original entity graph _G_ = ( _V, E_ ), we augment its edge set using co-occurrence information extracted from text chunks. For each chunk _c_ with entity set _E_ ( _c_ ) = _{e_ 1 _, e_ 2 _, . . . , em}_ , we add undirected edges between all entity pairs:

( _ei, ej_ ) _∈ E_ co for all _ei, ej ∈E_ ( _c_ ) _, i̸_ = _j._

Optionally, we assign co-occurrence weights _wij_ = freq( _ei, ej_ ), where freq( _ei, ej_ ) counts the number of chunks in which _ei_ and _ej_ co-occur. The augmented graph is _G_<sup>_′_</sup> = ( _V, E ∪ E_ co).

|Dataset|MultiHop-RAG|HotpotQA|NarrativeQA|
|---|---|---|---|
|Passages|609|9,221|1,572|
|Tokens|1,426,396|1,284,956|121,152,448|
|Nodes|23,353|37,436|650,571|
|Edges|30,716|30,758|679,426|
|Questions|2,556|1,000|43,304|

Table 1: Datasets.

**Query Decomposition into Sub-queries.** For complex user queries _Q_ , we decompose the input into multiple focused sub-queries _{q_ 1 _, q_ 2 _, . . . , qr}_ . Each sub-query is encoded independently **h** _qi_ = _f_ enc( _qi_ ). We then perform diameter-constrained ANN search for each sub-query:

_Si_ = DC-ANNS( _G_<sup>_′_</sup> _,_ **h** _qi, k, D_ ) _,_ and aggregate all retrieved entities: _S_ =<sup>�</sup><sup>_r_</sup> _i_ =1<sup>_Si_.</sup>

**Hybrid Retrieval over Entities and Chunks.** To complement entity-level retrieval, we additionally retrieve relevant text chunks. For each sub-query _qi_ , we compute similarity scores: score( _c, qi_ ) = _⟨_ **h** _qi,_ **h** _c⟩_ , and obtain the top- _kc_ relevant chunks. The final evidence set combines entity-derived and chunk-derived content:

<!-- Start of picture text -->
kc<br>X = � chunk( e ) ∪ � Ci.<br>e∈S i =1<br><!-- End of picture text -->

## **4 Experiments**

We now evaluate TopoRAG against RAG baselines across multiple QA benchmarks.

### **4.1 Setting**

**Datasets.** We evaluate TopoRAG on three QA benchmarks commonly used in prior research (Ji et al., 2023; Shinn et al., 2023; Zhou et al., 2025; Wang et al., 2025a). Specifically, we adopt MultiHop-RAG (Tang and Yang, 2024), HotpotQA (Yang et al., 2018), and NarrativeQA (Koˇcisky et al.` , 2018). The detailed dataset statistics are summarized in Table 1.

**Baselines.** We compare TopoRAG with a broad set of baselines commonly used in recent studies (Zhou et al., 2025; Wang et al., 2025a). These methods are selected as they are representative of current state-of-the-art retrieval and graphbased RAG approaches. As a retrieval-only baseline, we include **Vanilla RAG** , which performs vector-based nearest neighbor search over chunk embeddings. For graph-based systems, following (Wang et al., 2025a), we evaluate representative methods including **RAPTOR** (Sarthi et al.,

|Method|MultiHop|-RAG|Hotpot|QA||NarrativeQ|A|
|---|---|---|---|---|---|---|---|
||Accuracy|Recall|Accuracy|Recall|BLEU-1|METEOR|ROUGE-L F1|
|Vanilla RAG|54.7|19.5|51.0|55.7|2.3|5.4|3.2|
|RAPTOR|59.9|27.6|OOT|OOT|5.7|12.2|9.3|
|HippoRAG|39.4|19.6|50.8|56.5|2.4|5.3|2.9|
|LightRAG|46.1|25.5|39.2|45.8|4.2|8.4|6.3|
|LGraphRAG|40.6|23.3|29.2|36.0|4.1|3.5|3.8|
|GGraphRAG|46.4|27.9|33.1|43.0|OOT|OOT|OOT|
|ArchRAG|58.2|27.1|53.9|56.5|11.2|18.5|17.6|
|**Ours**|**61.2**|**28.3**|**61.0**|**63.3**|**14.5**|**25.4**|**23.7**|

Table 2: Performance comparison of different methods across various datasets. OOT: Not finished within 24 hours.

|Method|MultiHo|p-RAG|Hotpo|tQA|
|---|---|---|---|---|
||Time (s)|Tokens|Time (s)|Tokens|
|Vanilla RAG|2.4|3.6K|1.1|0.65K|
|RAPTOR|3.2|3.2K|OOT|OOT|
|HippoRAG|3.5|3.3K|2.3|0.72K|
|LightRAG|19.3|5.8K|13.9|3.1K|
|LGraphRAG|3.0|6.1K|2.7|4.8K|
|GGraphRAG|36.9|9.3K|34.5|9.0K|
|ArchRAG|2.58|6.0K|2.05|6.3K|
|**Ours**|1.88|4.8K|1.68|5.5K|

Table 3: Time and token costs of different methods.

2024), **HippoRAG** (Jimenez Gutierrez et al., 2024), **LightRAG** (Guo et al., 2024), **LGraphRAG** and **GGraphRAG** (Edge et al., 2024), and **ArchRAG** (Wang et al., 2025a). GGraphRAG conducts global community-level retrieval, whereas LGraphRAG performs local search.

**Metrics & Implementation.** For the first two QA datasets (MultiHop-RAG and HotpotQA), we follow prior work (Wang et al., 2025a) and evaluate performance using **Accuracy** and **Recall** based on whether the generated answer contains the gold evidence rather than requiring an exact match. For NarrativeQA, we use its official generation metrics: **BLEU-1** , **METEOR** , and **ROUGE-L F1** , which measure lexical overlap and semantic coverage.

All baseline methods and our system use **GPT3.5-turbo** as the default LLM and **text-embeddingsmall** as the embedding model. To ensure fairness, each method is required to complete both index construction and query execution within 24 hours.

### **4.2 Experimental Results**

We now present the empirical results of TopoRAG across multiple QA benchmarks, comparing it against (Graph-based) RAG baselines.

**Main Results.** As shown in Table 2, across all datasets, TopoRAG achieves consistently strong performance. On multi-hop QA benchmarks

|Method|Time (s/query)|Tokens|Accuracy (%)|
|---|---|---|---|
|Post-filter<br>i|2.02|**4.5K**|59.8|
|In-filter<br>i|**1.88**|4.8K|**61.2**|
|In-filter w/o pruning|2.30|4.8K|60.5|

Table 4: Comparison among post-filter, in-filter, and in-filter without pruning.

(MultiHop-RAG and HotpotQA), TopoRAG obtains the highest Accuracy and Recall, outperforming both retrieval-only baselines and graphbased RAG methods such as RAPTOR, LightRAG, and ArchRAG. Note that RAPTOR fails to complete on HotpotQA within 24 hours due to the high computational cost of its GMM-based text chunk clustering. On NarrativeQA, which requires deeper long-context semantic understanding, TopoRAG achieves clear improvements in BLEU1, METEOR, and ROUGE-L F1, surpassing the strongest baseline (ArchRAG) by a large margin. GGraphRAG is marked as OOT on NarrativeQA due to excessive community-level overhead.

The underlying reason is that embedding-only ANN retrieval often produces fragmented subgraphs because embedding similarity does not necessarily align with graph connectivity (Kim et al., 2025). Such fragmentation limits semantic and inferential coherence. By enforcing structural constraints during retrieval, TopoRAG directly retrieves cohesive subgraphs, leading to more reliable downstream generation.

In terms of efficiency, TopoRAG maintains competitive retrieval latency and token usage. The results are reported in Table 3. While previous methods such as LightRAG and GGraphRAG, incur high computational overhead due to multi-stage graph traversal, TopoRAG achieves comparable or lower runtime on both MultiHop-RAG and HotpotQA. It also produces shorter prompts than most graph-based systems, reflecting the benefit of retrieving structurally coherent subgraphs without noisy or hub-induced expansion.

<!-- Start of picture text -->
ArchRAG TopoRAG ArchRAG+chunk TopoRAG+chunk<br>66 7 1e6<br>64 6<br>62<br>5<br>60<br>4<br>58<br>3<br>56<br>2<br>(a) Accuracy. (b) Token number.<br>Tokens<br>Accuracy (%)<br><!-- End of picture text -->

Figure 3: Experimental results of TopoRAG and ArchRAG on the MultiHopRAG dataset.

|Method|Time (s/query)|Tokens|Accuracy (%)|
|---|---|---|---|
|Ours|2.51|5.8K|64.1|
|w/o query decomp.|1.62|4.6K|60.5|
|w/o graph augment.|1.55|4.2K|57.6|
|w/o chunk|1.88|4.8K|61.2|

Table 5: Comparison among optimizations.

**Ablation Study.** We conduct a series of ablation studies on different datasets, evaluating the impact of modifying modules within our framework. Figure 3 compares the performance of TopoRAG and ArchRAG with and without the additional chunk-level retrieval module. Without chunk-level retrieval, TopoRAG already surpasses ArchRAG in accuracy while maintaining competitive query time and substantially lower token usage. This confirms that our topology-aware retrieval is effective and provides a more efficient alternative to vanilla graph-based RAG pipelines.

We then evaluate a variant of each method, denoted as +chunk, which augments entity-level retrieval with an extra retrieval step performed over chunk embeddings. This component allows the model to access multi-granularity contextual evidence rather than relying solely on entities.

As shown in Figure 3, the +chunk module brings additional gains for both methods, but the improvements are particularly pronounced for TopoRAG. The TopoRAG+chunk configuration achieves the highest accuracy while still preserving a favorable token consumption. These results demonstrate that chunk-level retrieval complements our diameterconstrained entity retrieval by providing richer context, thereby enhancing multi-hop reasoning.

We further perform module-level ablations to isolate the contribution of our other design components. Table 4 examines different retrieval

<!-- Start of picture text -->
ArchRAG Accuracy ArchRAG Time<br>TopoRAG Accuracy TopoRAG Time<br>2.6<br>62<br>60 2.4<br>58<br>2.2<br>56<br>2.0<br>54<br>52 1.8<br>50<br>5 10 15<br>k<br>(a) Effectiveness with different  k .<br>62<br>61<br>60<br>59<br>58<br>57<br>56<br>55<br>(b) TopoRAG accuracy with different  D .<br>Hotpot DHotpot =2 DHotpot =3 DMultiHop =4 MultiHop D=2MultiHop D=3 D=4<br>Accuracy (%) Time (s/query)<br>Accuracy (%)<br><!-- End of picture text -->

Figure 4: Experimental results of TopoRAG and ArchRAG with different parameters.

pipelines (post-filter, in-filter, and in-filter without pruning), highlighting the importance of performing diameter-constrained filtering within the entity graph. Table 5 presents additional ablations on three optimization modules of TopoRAG, including query decomposition, graph augmentation, and chunk-level retrieval. Together, these results demonstrate that each component contributes to the overall efficiency and accuracy of the framework.

**Parameter Sensitivity Analysis.** In addition to the module-level ablations, we investigate the sensitivity of TopoRAG to two key hyperparameters in the retrieval process. Figure 4(a) shows the effect of varying the number of ANN candidates _k_ . Increasing _k_ consistently improves accuracy for both TopoRAG and ArchRAG, as a larger candidate pool provides more relevant context for downstream reasoning. However, larger _k_ also leads to longer inference time and higher token consumption. Across all values of _k_ , TopoRAG achieves higher accuracy than ArchRAG, indicating that the effectiveness of its structure-aware filtering.

Figure 4(b) evaluates the diameter threshold used in our diameter-constrained ANN search. In prac-

tice, _D_ is treated as a small hyperparameter controlling the structural tightness of the retrieved subgraph, and can be selected according to the typical hop length of multi-hop reasoning in the target graph (e.g., 2–3 hops in knowledge graphs). Increasing the allowable diameter enlarges the feasible subgraph and provides richer multi-hop evidence, leading to higher accuracy across datasets. However, an excessively large diameter leads to subgraphs that are less cohesive and the retrieved evidence becomes overly broad, which may introduce noise and negatively impact retrieval quality.

## **5 Conclusion**

In this work, we presented TopoRAG, a structureaware retrieval framework centered on a novel diameter-constrained ANN formulation. By enforcing topological coherence during retrieval, TopoRAG avoids noisy expansion and retrieves semantically meaningful subgraphs more effectively. Extensive experiments and ablations show that this design consistently improves QA performance while maintaining competitive efficiency. Our results underscore the value of integrating explicit graph-topological constraints into retrieval, paving the way for more principled and reliable graph-based RAG systems.

- Yukun Cao, Zengyi Gao, Zhiyang Li, Xike Xie, S Kevin Zhou, and Jianliang Xu. 2024. LEGO-GraphRAG: Modularizing graph-based retrieval-augmented generation for design space exploration. _arXiv preprint arXiv:2411.05844_ .

- Jiawei Chen, Hongyu Lin, Xianpei Han, and Le Sun. 2024. Benchmarking large language models in retrieval-augmented generation. In _Proceedings of the AAAI Conference on Artificial Intelligence_ , volume 38, pages 17754–17762.

- Jonathan Cohen. 2008. Trusses: Cohesive subgraphs for social network analysis. _National Security Agency Technical Report_ , 16(3.1):1–29.

- Wei Dong, Charikar Moses, and Kai Li. 2011. Efficient k-nearest neighbor graph construction for generic similarity measures. In _Proceedings of the 20th International Conference on World Wide Web_ , pages 577–586.

- Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, Dasha Metropolitansky, Robert Osazuwa Ness, and Jonathan Larson. 2024. From local to global: A graph RAG approach to query-focused summarization. _arXiv preprint arXiv:2404.16130_ .

- Wenqi Fan, Yujuan Ding, Liangbo Ning, Shijie Wang, Hengyun Li, Dawei Yin, Tat-Seng Chua, and Qing Li. 2024. A survey on RAG meeting LLMs: Towards retrieval-augmented large language models. In _Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining_ , pages 6491–6501.

## **Limitations**

Our framework focuses on retrieving compact, diameter-bounded subgraphs, which is effective for QA tasks but may not fully capture long-range or global dependencies required by broader reasoning settings. Additionally, TopoRAG currently does not support dynamically constructed graphs, as it relies on a pre-constructed entity graph.

## **Acknowledgments**

This research / project is supported by the National Research Foundation, Singapore, under its Frontier Competitive Research Programme (NRF-F-CRP2024-0005). Any opinions, findings and conclusions or recommendations expressed in this material are those of the author(s) and do not reflect the views of National Research Foundation, Singapore.

<!-- References section omitted (158 lines); see original PDF -->
