<!-- citekey: moore2026dotrag | year: 2026 | pages: 12 -->
<!-- title: DOTRAG: Retrieval-Time Reasoning Along Paths -->
<!-- authors: Moore, Larnell and Deng, Naihao and Mihalcea, Rada and Jahanbakhsh, Farnaz -->
<!-- venue: arXiv preprint arXiv:2605.18760 -->

# **DotRAG: Retrieval-Time Reasoning Along Relational Paths**

Larnell Moore Naihao Deng Rada Mihalcea Farnaz Jahanbakhsh University of Michigan University of Michigan University of Michigan University of Michigan USA USA USA USA

## **Abstract**

Graph Retrieval-Augmented Generation (GraphRAG) faces significant challenges in complex relational retrieval tasks, particularly in densely connected knowledge graphs where the number of possible paths grows rapidly with reasoning depth. Existing GraphRAG retrieval algorithms either rely on rigid, predefined heuristics to identify relevant graph context or employ costly LLM-based reasoning to guide graph traversal. To address these limitations, we propose DotRAG, a lightweight, training-free GraphRAG retrieval algorithm that uses large language model (LLM) reasoning to narrow the search space and recover task-relevant relational paths. During indexing, DotRAG constructs an entity-relation knowledge graph, generates a graph-wide overview summarizing its contents, and leverages graph reachability indexing to avoid expensive online graph traversals. At query time, the LLM uses this overview to identify promising graph regions and hypothesizes relationship sequences connecting graph information to the query. The LLM then performs targeted relational searches, using graph constraints to restrict the candidate pool progressively. On MetaQA 2-hop queries, DotRAG achieves 97.78% retrieval recall and 51.27% F1, compared to the best baseline scores of 34.74% and 6.33%, respectively. On STaRK-MAG, DotRAG achieves 85.07% recall on 2-hop queries while demonstrating greater computational efficiency than reasoning-based GraphRAG baselines, with 12.2× lower retrieval latency than HopRAG.

## **CCS Concepts**

• **Information systems** → **Language models** ; **Specialized information retrieval** .

## **Keywords**

Graph Retrieval-Augmented Generation, graph retrieval, relational reasoning, knowledge graphs, large language models

## **1 Introduction**

Retrieval-Augmented Generation (RAG) grounds large language models (LLMs) to external knowledge [13, 16]. Recent work has leveraged graphs (GraphRAG) to enhance the retrieval process [8, 17, 22, 35]. However, most existing GraphRAG retrieval methods rely on predefined heuristics, typically based on semantic similarity, graph-topological properties such as node degree, or combinations of these signals [1, 3, 6, 9]. These heuristics struggle with complex relational queries that require retrieving specific sequences of relations connecting entities [4, 14, 19, 31]. This challenge becomes more pronounced in densely connected knowledge graphs, where the number of possible relational paths grows combinatorially with reasoning depth, making it increasingly difficult to

identify the paths needed to retrieve the correct evidence for a query [2, 18, 22, 28].

Consequently, heuristic-driven retrieval can introduce two key failure modes in complex relational tasks: _(i) retrieving irrelevant entities and relationships_ , which introduces noise into the model’s context and complicates downstream reasoning [1, 5, 11], or _(ii) failing to retrieve necessary evidence_ , leaving the model without the information required to answer a query, even when that information exists in the graph [4, 32, 34].

To move away from predefined traversal rules, some GraphRAG retrieval algorithms incorporate LLM reasoning directly into retrieval decisions, allowing the model to determine which graph regions to explore, which relationships to follow, and what context to retrieve. However, these approaches face two key limitations _(i) as graph size and connectivity increase_ , the number of retrieval decisions can grow substantially, limiting scalability to large knowledge graphs; and _(ii) the high latency of LLM reasoning_ makes repeated retrieval decisions computationally expensive and often impractical.

To address these challenges, we introduce DotRAG, a lightweight, training-free GraphRAG retrieval algorithm designed to recover task-relevant relational paths from knowledge graphs. During offline indexing, DotRAG builds an entity-relation knowledge graph and generates two complementary information sources to support retrieval. First, it generates a global overview that summarizes the graph’s contents, informing the LLM at inference time what information the graph contains. Second, it constructs a graph reachability index that records the shortest-hop distances between entities, telling the LLM which types of entities are reachable and at what distances. At query time, the LLM uses this information to decide which graph regions to explore and how to constrain the search to find task-relevant relational paths progressively. Thus, DotRAG keeps the search task-focused, reduces the number of LLM calls needed for graph exploration by grounding retrieval decisions in the knowledge base, and avoids costly online graph traversals by precomputing structural information in the reachability index.

We evaluate DotRAG on STaRK[29] and MetaQA[33], two challenging relational retrieval benchmarks. A common limitation explicitly acknowledged in prior GraphRAG evaluations is the lack of reliable ground truth for directly assessing retrieval effectiveness, leading many studies to rely on downstream answer quality and LLM-as-a-Judge, which can introduce subjective judgments and model-dependent biases [1, 3, 6]. We use these two benchmarks to ensure that all methods are evaluated on the same knowledge graphs, including any existing graph-construction errors, naturallanguage queries, and ground-truth answer entities. Both contain graphs derived from automatic extraction pipelines from unstructured data and include realistic GraphRAG noise, such as duplicate entities, mislabeled entities, and other extraction errors. This enables reproducible and fair comparisons that isolate retrieval

algorithm performance from differences in graph construction and downstream answer generation.

Our results show that DotRAG substantially improves multi-hop retrieval effectiveness, achieving 97.78% recall and 51.27% F1 on MetaQA 2-hop queries and 85.07% recall on STaRK-MAG 2-hop queries. These retrieval gains translate into stronger downstream answer quality, with DotRAG achieving the highest answer recall and F1 across all evaluated settings, demonstrating its effectiveness in recovering task-relevant relational evidence that LLMs can successfully utilize. In summary, our contributions are:

- (1) Our key contribution is we introduce a novel LLM-guided relational retrieval algorithm that performs localized semantic searches directly over graph relationships, progressively constraining the search space rather than allowing irrelevant candidates from the global graph to compete.

- (2) We introduce two complementary graph indexing mechanisms: a compressed global graph overview that provides prior knowledge of the graph’s contents and relational structure, and a precomputed reachability map that enables targeted retrieval without exhaustive graph exploration or beam search.

- (3) We provide interpretable relational retrieval through structured, logically connected traversal paths that expose how retrieved evidence relates to the query, making retrieval decisions traceable and explainable.

- (4) We establish a large-scale relational retrieval evaluation on STaRK and MetaQA. Our largest evaluation graph contains 88,815 entities and 486,616 relationships, exceeding the largest graph evaluated in HopRAG by approximately 119% in nodes and 183% in edges.

- (5) We demonstrate that DotRAG substantially improves multihop retrieval effectiveness and downstream answer quality across MetaQA and STaRK, achieving the highest 2-hop retrieval F1 across all evaluated datasets and the highest answer recall and F1 across all evaluated settings.

## **2 Related Works**

As illustrated in Figure 1, we distinguish LLM reasoning used during retrieval from reasoning used for final answer generation. Based on the degree of LLM control over retrieval decisions, existing RAG methods can be categorized into three paradigms: Retrieve-ThenGenerate, Reason-Retrieve-Generate, and Reason-In-Retrieval-ThenGenerate. These paradigms correspond to three levels of LLM control over retrieval, namely no retrieval control, input-level control, and algorithm-level control, respectively.

_Retrieve-Then-Generate._ In this paradigm, retrieval operates without explicit LLM reasoning guiding its decisions. As depicted, the user’s original query is passed directly to the retrieval algorithm without invoking an LLM before or during retrieval. The algorithm identifies relevant context from the knowledge source, which is then provided to an LLM for final answer generation. Classic RAG approaches fall under this paradigm [16], commonly employing lexical or semantic retrieval methods such as BM25 [23] and dense vector search [13]. While these methods enable efficient and scalable retrieval, a known limitation is that their effectiveness tends

<!-- Start of picture text -->
Retrieve-Then-Generate<br>Input Context<br>Query hub smart_toy<br>Graph Algorithm Generate<br>Reason-Retrieve-Generate<br>Input Refined Input Context<br>Query s hub smart_toy<br>Graph Algorithm Generate<br>Reason-In-Retrieval-Then-Generate<br>Graph Algorithm<br>Input Context<br>Query s<br>hub smart_toy<br>LLM selects graph context<br>Generate<br><!-- End of picture text -->

**Figure 1: Comparison of retrieval paradigms in GraphRAG.**

to decline as reasoning complexity increases, particularly for multihop queries [21, 24, 25, 27].

_Reason-Retrieve-Generate._ To address Retrieve-Then-Generate’s limitations, prior work uses LLM reasoning to refine the inputs provided to retrieval algorithms. In these approaches, the LLM does not make graph traversal decisions; instead, it reformulates the query and passes it to an existing retrieval algorithm. This may occur in a single step [20, 30] or iteratively, where the LLM submits a query, examines the retrieved results, and formulates follow-up queries to retrieve additional information [12, 27, 31]. However, the LLM does not control the retrieval algorithm’s internal decisions about which evidence is relevant or which graph regions and relationships should be explored. For example, LightRAG [6] and PathRAG [1] use an LLM to transform the original query into keywords, which they then provide as input to their graph retrieval algorithms, while the algorithms independently determine which evidence to retrieve.

_Reason-In-Retrieval-Then-Generate._ Reason-In-Retrieval approaches incorporate LLM reasoning directly into the graph retrieval process, allowing the LLM to decide which graph regions to explore, which relationships to follow, and which evidence to retrieve [7, 10, 26]. For example, HopRAG [19] iteratively uses LLM reasoning during graph traversal to evaluate candidate relationships, select which edges to follow, and progressively retrieve relevant passages across multiple hops through a retrieve-reason-prune mechanism. A key limitation of these approaches is that they often incur substantial computational overhead due to repeated LLM calls during retrieval, increasing latency and cost [15, 18, 19].

<!-- Start of picture text -->
Graph-structured Indexing<br>1. Knowledge Graph 2. Global Description Generation 3. Index Neighbors By Hop & Type<br>Available Entity Types Example: Elon Musk’s Reachability Map<br>    PERSON, Impact, Org, Product<br>Emissions EVs    Rockets    Waste Elon Musk<br>Tesla SpaceX Sample Entities of Each Type<br>Hop 1 Hop 2 Hop 3<br>Altman Elon Musk Jeff Bezos Global Overview Altman, Jeff BezosPERSON ORG PRODUCT IMPACT<br>This graph appears to show  Tesla, SpaceX, OpenAI EVs, Rockets Emissions, Waste<br>OpenAI entrepreneurs and the impact of<br>their companies and products on<br>society at large.<br><!-- End of picture text -->

**Figure 2: Overview of DotRAG’s offline graph-structured indexing. A global graph overview is generated by summarizing sampled entities from each type, while a reachability map indexes entities by hop distance and type to support efficient, structurally constrained retrieval.**

In contrast, DotRAG is a training-free Reason-In-Retrieval-ThenGenerate approach that combines LLM-guided retrieval decisions with graph-structural constraints to enable targeted relational path retrieval. By leveraging offline graph indexing, DotRAG provides the LLM with prior knowledge of the graph’s contents and structure, while progressively restricting semantic search to structurally relevant candidates. This enables informed decisions about which relational paths to explore and when to stop, reducing unnecessary exploration and computational overhead.

## **3 Problem Formulation**

Following Guo et al. [6], we represent knowledge as an undirected entity-relation graph _𝐺_ = (E _,_ R), where E denotes entities and R denotes relationships between them. Given a natural language query _𝑞_ , the goal is to retrieve a set of task-relevant relational paths P _𝑞_ = { _𝑝_ 1 _, 𝑝_ 2 _, . . . , 𝑝𝑘_ }, where each path _𝑝𝑖_ represents an ordered sequence of relationships connecting entities in _𝐺_ .

The retrieval objective is to maximize coverage of relevant relational paths while minimizing irrelevant information introduced into the retrieved context. Additionally, we aim to minimize the computational overhead associated with path search and LLM reasoning, enabling the method to scale across graphs of varying sizes.

## **4 DotRAG**

We introduce DotRAG consisting of two main components of offline graph indexing (§4.1) and a retrieval algorithm (§4.2) that leverages these components.

## **4.1 Graph-Structured Indexing**

We introduce indexing mechanisms that give the retriever prior knowledge of the graph’s contents and relational structure through a compressed global overview of the graph and a precomputed reachability map.

_Global Graph Overview._ To reduce reasoning and exploration during retrieval, we generate a compact overview of the graph’s contents and structure. As illustrated in Figure 2, after graph construction, we sample entities from each predefined type and use an LLM to summarize the patterns observed within each type. The

LLM then synthesizes these type-level summaries into a global graph overview, providing prior knowledge to guide retrieval decisions. This process requires only |T | + 1 LLM calls, where T denotes the set of entity types, regardless of graph size.

_Reachability Map._ Complementing the global overview, we also introduce a reachability map during graph indexing. The reachability map serves two purposes: enabling structurally constrained semantic search and avoiding repeated graph traversal during retrieval.

To construct the map, we perform bounded breadth-first search (BFS) offline from every entity and record the entities appearing at each hop up to a fixed radius _𝐻_ . For an entity _𝑒_ ∈E, we denote the entities appearing at hop _ℎ_ as N _ℎ_ ( _𝑒_ ). We further organize these sets according to the predefined entity types:

### N _ℎ,𝑡_ ( _𝑒_ ) = { _𝑣_ ∈N _ℎ_ ( _𝑒_ ) | _𝑡_ ∈ _𝜏_ ( _𝑣_ )} _,_

where _𝜏_ ( _𝑣_ ) denotes the type assignments of entity _𝑣_ .

To illustrate the reachability map’s usefulness, consider the example in Figure 2. The map for _Elon Musk_ organizes neighboring entities by both hop distance and entity type. At the first hop, it records reachable people, such as _Altman_ and _Jeff Bezos_ , and organizations, such as _Tesla_ , _SpaceX_ , and _OpenAI_ . At the second hop, it records reachable products, including _EVs_ and _Rockets_ . At the third hop, it records impacts, including _Emissions_ and _Waste_ . Consequently, the lookup

index[( _Elon Musk,_ 2 _,_ Product)] = { _EVs, Rockets_ }

directly returns the product entities located two hops from _Elon Musk_ .

In most GraphRAG approaches, semantic retrieval operates over a global embedding space. However, global retrieval can introduce noise by allowing globally dominant but irrelevant entities to enter the retrieved context. DotRAG instead uses the reachability map to first constrain the candidate set by anchor entity, hop distance, and entity type, and then performs semantic search only over the resulting set rather than over the entire graph. In the example above, a search for products related to _Elon Musk_ is therefore restricted to the two-hop product candidates { _EVs, Rockets_ } before they are semantically ranked.

<!-- Start of picture text -->
Retrieval Algorithm  →  Query: “How does Elon Musk promote sustainability?”<br>1. Trajectory Discovery 2.  Rank Trajectories Then Search 3.  Review Paths Then Stop or Resume<br>Elon Musk ----T1 Preview--- ----Retrieved 2-Hop Paths---<br>1: Elon worked with Altman ----T2’s Next Hop---- Elon Musk->Tesla->EVs<br>2: Elon is a rival of  Bezos  Hop 2 Options: [Product,Person] Elon Musk->SpaceX-> Rockets<br>PERSON ORG LLM’s Choice: Product 3rd Hop Options: [Impact]<br>----First Hop Trajectories--- ----T2’s Hop-Specific Queries----   Continue? Yes.<br>T1: Elon Musk->PERSON<br>IMPACT PRODUCT T2: Elon Musk->ORG Hop 1: Elon companies   Next Type: Impact<br>Hop 2: Elon company products   Hop 3: Sustainability<br>----Constrained Searches----<br>Suppose the anchor is  Elon Musk . First,  ----T2 Preview--- index[“Elon”, 1, ORG] ----Retrieved 3-Hop Paths---<br>we enumerate all of his first hop  1: Elon is the CEO of Tesla     index[“Elon”, 2, PRODUCT] Elon Musk->Tesla->EVs->Emissions<br>entity-type trajectories. 2: Elon founded SpaceX Elon Musk->SpaceX-> Rockets->Waste<br>Rank 1<br>Rank 2<br><!-- End of picture text -->

**Figure 3: Overview of DotRAG’s retrieval algorithm.**

The reachability map also avoids performing a new breadth-first search or exhaustively enumerating paths during each query. Once constructed, it supports constant-time lookup of the reachable set associated with an entity, hop distance, and entity type. Enumerating its contents requires _𝑂_ (|N _ℎ,𝑡_ ( _𝑒_ )|) time, compared with the _𝑂_ (|E|+|R|) worst-case cost of performing a new BFS at query time. Thus, the reachability map introduces a deliberate space–time tradeoff: precomputing bounded reachability for every entity requires _𝑂_ ( _𝐻_ |E|<sup>2</sup> ) storage in the worst case, but shifts graph exploration from inference time to the offline indexing stage.

## **4.2 Retrieval Algorithm**

DotRAG’s retrieval algorithm proceeds in four key stages: _trajectory discovery_ , _trajectory ranking_ , _relational path search_ , and _relational path ranking_ . The discovery phase deterministically identifies query-relevant seed entities and constructs graph-supported retrieval options. The LLM then ranks these options from most to least promising. Relational path search extends the highest-ranked options through coordinated semantic searches. Finally, relational path ranking orders the recovered evidence and selects the paths that fit within the final token budget.

A key design principle of DotRAG is to restrict LLM reasoning to selecting among graph-supported options and coordinating search. This avoids the computational and latency overhead of requiring excessive LLM calls to explore the graph.

_Trajectory Discovery._ To initiate graph search, DotRAG begins by performing a global semantic search over the graph to find seed entities relevant to the query _𝑞_ . It retrieves the top _𝑘_ entities, with _𝑘_ specifying the semantic-search budget. From these seeds, entities whose names are directly mentioned in the query are prioritized as candidate anchors. If none satisfy this condition, DotRAG selects the top _𝑘𝑎_ semantically ranked seeds as candidate anchors.

For each candidate anchor, DotRAG uses the reachability map to enumerate the entity types available at the first hop. As illustrated in Figure 3, the first-hop types reachable from _Elon Musk_ are Person and Organization. These produce the trajectories _Elon Musk_ → _Person_ and _Elon Musk_ → _Organization_ .

More generally, the graph-supported first-hop trajectories rooted at candidate anchor _𝑒_ are

<!-- Start of picture text -->
Π( 𝑒 ) = �( 𝑒,𝑡 ) �� N1 ,𝑡 ( 𝑒 ) ≠ ∅� .<br><!-- End of picture text -->

Each trajectory therefore represents a first-hop entity type that is reachable from the candidate anchor.

Because entity types can be broad, their labels alone may provide insufficient information about the content available along a trajectory. We therefore introduce a _preview_ mechanism that retrieves the _𝑘𝑝_ first-hop relationships most semantically relevant to the query for each trajectory. These previews provide concrete examples of relationships matching the trajectory’s first-hop structure and help the LLM determine which trajectories to prioritize.

_Trajectory Ranking._ After trajectory discovery, the LLM globally ranks the candidate anchors according to their relevance to the query. Given up to _𝑘𝑎_ candidate anchors

<!-- Start of picture text -->
A = { 𝑒 1 , . . . ,𝑒𝑚 } , 𝑚 ≤ 𝑘𝑎,<br><!-- End of picture text -->

it assigns each anchor a unique global rank

<!-- Start of picture text -->
𝛼 : A →{1 , . . . ,𝑚 } ,<br><!-- End of picture text -->

where _𝛼_ ( _𝑒_ ) = 1 denotes the highest-priority anchor and _𝛼_ ( _𝑒_ ) = _𝑚_ denotes the lowest-priority anchor among the _𝑚_ candidates.

For each anchor _𝑒_ , a separate LLM call then reads the query, the global graph overview, the available entity types, and the relationship previews associated with its trajectories

<!-- Start of picture text -->
Π( 𝑒 ) = { 𝜋 1 , . . . , 𝜋𝑝 } .<br><!-- End of picture text -->

It assigns each trajectory a unique local rank

<!-- Start of picture text -->
𝜌𝑒 : Π( 𝑒 ) →{1 , . . . , 𝑝 } ,<br><!-- End of picture text -->

where _𝜌𝑒_ ( _𝜋_ ) = 1 denotes the most promising trajectory and _𝜌𝑒_ ( _𝜋_ ) = _𝑝_ denotes the least promising trajectory for that anchor.

Each anchor–trajectory pair is therefore prioritized using

<!-- Start of picture text -->
Priority( 𝑒, 𝜋 ) = � 𝛼 ( 𝑒 ) , 𝜌𝑒 ( 𝜋 ) � ,<br><!-- End of picture text -->

with global anchor rank considered first and local trajectory rank second. DotRAG retains the top _𝑘𝜋_ trajectories for each anchor, orders the remaining pairs by this priority, and sends the top _𝑘𝜏_ pairs to relational path search. Their priorities are later inherited by the paths recovered from them.

_Relational Path Search._ Relational path search begins from the top _𝑘𝜏_ anchor–trajectory pairs retained by the preceding stage. For each retained first-hop trajectory ( _𝑒,𝑡_ 1), DotRAG uses the reachability map to enumerate the entity types that are structurally available as second-hop continuations. These options are computed over the complete first-hop type frontier and therefore represent possible continuations rather than guaranteeing that each will remain reachable after first-hop semantic filtering.

The LLM generates a semantic query for _𝑡_ 1 and selects one or more continuation types, generating a corresponding semantic query for each selection. In Figure 3, it searches for “Elon companies” over the first-hop organizations and then searches for “Elon company products” over the product entities structurally reachable two hops from _Elon Musk_ .

At each hop, DotRAG uses the reachability map to progressively constrain the search to relationships that extend the current frontier toward the selected entity type. Let F _ℎ_ −1 contain the endpoints retained from the previous hop, beginning with F0 = { _𝑒_ } for anchor _𝑒_ . For each selected type and semantic-query pair ( _𝑡ℎ,𝑞ℎ_ ), the retained relationships are

<!-- Start of picture text -->
Next ℎ (F ℎ −1) = TopK 𝑘𝑠 sim( 𝑞ℎ,𝑑𝑟 ) .<br>𝑟 =( 𝑢,𝑣 )∈R<br>𝑢 ∈F ℎ −1<br>𝑣 ∈N ℎ,𝑡ℎ ( 𝑒 )<br><!-- End of picture text -->

The function retains the _𝑘𝑠_ candidate relationships whose descriptions _𝑑𝑟_ are most similar to _𝑞ℎ_ . Each retained relationship extends the path ending at _𝑢_ , and its endpoint becomes part of the frontier for the next hop. Consequently, a continuation type that is structurally available before first-hop retrieval contributes no evidence if it is no longer reachable from the retained frontier. At subsequent hops, the available continuation types are recomputed from the latest retained frontier.

In Figure 3, the first-hop search is restricted to organizations connected to _Elon Musk_ . The retrieved organizations then form the frontier for the product search, which is restricted to products reachable through them. This produces connected paths such as _Elon Musk_ → _Tesla_ → _EVs_ and _Elon Musk_ → _SpaceX_ → _Rockets_ .

After each search round, the LLM reviews the evidence recovered at every available depth and the entity types available at the next hop. Its operational choices are

<!-- Start of picture text -->
Decision ℎ ∈ .<br>� ContinueStop(Hpreferred( 𝑡ℎ +1) ,𝑞, ℎ +1) �<br><!-- End of picture text -->

When stopping, Hpreferred records the completed hop depths that the LLM considers most relevant to the query. When continuing, the LLM selects an available next-hop type _𝑡ℎ_ +1 and generates its semantic query _𝑞ℎ_ +1. If the search reaches the maximum depth _𝐻_ , the LLM performs a final evidence review and identifies the completed hop depths that should receive priority before retrieval terminates.

In the figure, the two-hop results suggest that further evidence about Impact may be useful. The LLM can therefore select Impact, generate another query, and extend the search to produce paths such as _Elon Musk_ → _Tesla_ → _EVs_ → _Emissions_ .

_Relational Path Ranking._ Once relational path search concludes, DotRAG combines the paths recovered from all surviving trajectories and removes exact duplicates. Paths are ordered first by the priority inherited from their originating trajectory and then by the evidence preferences produced during retrieval. For a path _𝑝_ = ( _𝑟_ 1 _, . . . ,𝑟ℎ_ ), its cumulative semantic relevance is

<!-- Start of picture text -->
ℎ<br>𝑠 ( 𝑝 ) = ∑︁ sim( 𝑞 𝑗,𝑑𝑟 𝑗 ) ,<br>𝑗 =1<br><!-- End of picture text -->

where _𝑞 𝑗_ is the semantic query used at hop _𝑗_ and _𝑑𝑟 𝑗_ is the description of the relationship retrieved at that hop. This score orders paths that share the same trajectory and evidence priorities.

The ranked paths are added to the final context until the token budget is reached. Entities and relationships already introduced by a higher-ranked path are not counted again, allowing overlapping paths to share evidence without unnecessarily consuming the budget. Evidence from non-preferred hop depths remains eligible when space is available.

## **5 Experiments**

We evaluate DotRAG on relational retrieval benchmarks spanning varying graph scales and query complexities, addressing four research questions: (RQ1) How effectively does DotRAG retrieve relevant evidence across different reasoning depths and graph scales? (RQ2) How do retrieval improvements translate into downstream answer quality? (RQ3) How do DotRAG’s components and backbone LLM affect retrieval performance? (RQ4) What are DotRAG’s computational costs and scalability trade-offs?

## **5.1 Datasets**

Our evaluation uses MetaQA, STaRK-MAG, and STaRK-Prime, which provide natural-language queries, densely connected knowledge graphs, and ground-truth answer entities. MetaQA is a movie knowledge graph connecting movies, actors, directors, years, ratings, and tags through relationships such as acting, directing, and release information. STaRK-MAG is an academic knowledge graph connecting research papers, authors, institutions, and fields of study through authorship, citation, and affiliation relationships. STaRKPrime is a biomedical knowledge graph connecting diseases, drugs, genes, proteins, and biological pathways through biomedical relationships. We adapt MetaQA’s complete knowledge graph to our GraphRAG setting, while evaluating STaRK-MAG and STaRK-Prime using subgraphs of their respective knowledge graphs. We provide dataset statistics, preprocessing details, and graph statistics in appendix B, appendix C, and Table 9, respectively.

## **5.2 Evaluation Metrics**

We evaluate retrieval across four dimensions: retrieval accuracy, structural relevance, computational efficiency, and downstream answer quality. To measure retrieval accuracy, we use Recall, Precision, and F1 to assess how well retrieved entities match ground-truth answers. The MetaQA and STaRK benchmarks provide anchor entities, ground-truth answer entities, and annotated hop distances for each question, but do not annotate ground-truth relational paths. To avoid penalizing path-based retrieval algorithms for potentially relevant intermediate entities, we exclude non-answer entities lying

Larnell Moore, Naihao Deng, Rada Mihalcea, and Farnaz Jahanbakhsh

on anchor-to-answer paths within each question’s specified hop distance from retrieval precision calculations. To assess structural relevance, we introduce Golden Proximity (GP), which measures the proportion of structurally relevant intermediate entities recovered during retrieval. This metric proxies the retrieval algorithm’s effectiveness at exploring structurally relevant graph regions by measuring its coverage of intermediate entities along anchor-toanswer paths. To assess computational efficiency, we also track the number of LLM calls made during retrieval for each query. Finally, we evaluate downstream answer quality using Answer Recall and F1, comparing the LLM’s generated answers against the complete ground-truth answer set. We provide formal definitions in Appendix D.1.

## **5.3 Baselines**

Following Chen et al. [1], Guo et al. [6], we use GPT-4o-mini as the backbone LLM for all methods, with a uniform retrieval budget of 10,000 tokens. We select representative baselines from each retrieval paradigm: BM25 and vector similarity search (VSS) for Retrieve-Then-Generate, LightRAG and PathRAG for ReasonRetrieve-Generate, and HopRAG for Reason-In-Retrieval-ThenGenerate. Baseline configurations are provided in Appendix D.

## **5.4 Retrieval Effectiveness (RQ1)**

As shown in Table 1 and our expanded Table 3 in our appendix, DotRAG achieves the highest F1 across MetaQA hop settings and substantially improves Recall on multi-hop queries. On single-hop queries, most methods achieve high Recall, while reasoning-inretrieval methods attain higher F1, suggesting greater selectivity in retrieved evidence. However, on two-hop queries, all baselines experience substantial declines in Recall, whereas DotRAG maintains its performance. Our Golden Proximity (GP) evaluation dimension reveals that although BM25, VSS, and LightRAG successfully retrieve entities within the intended anchor–answer boundary, they struggle to recover the actual answers. In contrast, DotRAG effectively translates focused graph exploration into higher Recall and F1.

Additionally, on three-hop queries, identifying relevant graph regions becomes increasingly difficult, yet DotRAG achieves the highest golden proximity scores, Recall, and F1. Moreover, DotRAG consistently outperforms HopRAG across all hop settings while requiring substantially fewer LLM calls, demonstrating more effective and efficient retrieval-time reasoning.

Additionally, we evaluate DotRAG and the baselines on STaRKMAG and STaRK-Prime, which provide more realistic and heterogeneous graph settings. Similar to MetaQA, reasoning-in-retrieval methods achieve the strongest F1 scores, with differences becoming more pronounced on two-hop queries. On STaRK-MAG, DotRAG achieves the highest two-hop Recall and F1. Although BM25 achieves a higher golden proximity score, DotRAG is more effective at translating relevant graph exploration into answer retrieval.

STaRK-Prime presents a greater challenge across all methods. Unlike STaRK-MAG, which focuses on academic publications, STaRKPrime contains biomedical knowledge with specialized terminology, diverse entity types, and complex relational queries. Retrieval performance declines substantially, with VSS achieving the highest

|**Method**|**1-h**|**op**||**2-hop**||
|---|---|---|---|---|---|
||**Recall**|**F1**|**Recall**|**F1**|**GP**|
|_MetaQA_||||||
|BM25|97.32|4.44|17.01|0.72|**99.44**|
|VSS|**99.02**|4.26|34.74|2.08|96.59|
|LightRAG|95.77|2.04|34.22|1.74|91.89|
|PathRAG|66.20|1.86|33.15|1.17|46.67|
|HopRAG (20%)|83.25|12.69|31.82|6.33|52.57|
|**DotRAGours**|97.56|**14.39**|**97.78**|**51.27**|96.41|
|_STaRK-MAG_||||||
|BM25|**95.77**|10.74|63.84|3.96|**92.44**|
|VSS|93.47|10.31|77.75|4.98|63.17|
|LightRAG|75.64|8.20|67.45|4.32|49.54|
|PathRAG|PCE|PCE|PCE|PCE|PCE|
|HopRAG (30%)|88.78|**19.93**|64.37|11.85|14.68|
|**DotRAGours**|89.33|18.02|**85.07**|**15.75**|80.73|
|_STaRK-Prime_||||||
|BM25|67.25|4.81|38.48|2.68|19.80|
|VSS|**78.26**|8.49|**54.24**|4.27|22.52|
|LightRAG|69.76|5.57|44.55|3.05|**25.12**|
|PathRAG|PCE|PCE|PCE|PCE|PCE|
|HopRAG (30%)|77.13|**18.94**|53.38|10.50|20.75|
|**DotRAGours**|56.71|9.68|48.52|**12.23**|21.96|
|**Table 1: Retrieval**|**recall, **|**F1, and **|**GP on M**|**etaQA, S**|**TaRK-**|
|**MAG, and STaRK**<br>**retrieval budget of**<br>**per dataset are in**<br>**pRAG results are a**<br>**to its slow speed.**<br>**Expense.**|**-Prime.**<br>**10,000 t**<br>**bold an**<br>**veraged**<br>**PCE de**|**We evalu**<br>**okens on**<br>**d second-**<br>**over 100**<br>**notes Pro**|**ate each**<br>**gpt-4o-m**<br>**best are **<br>**questions**<br>**hibitive**|**method**<br>**ini. Best**<br>**underline**<br>**per data**<br>**Computa**|**with a**<br>**results**<br>**d**<br>**. Ho-**<br>**set due**<br>**tional**|

Recall and DotRAG achieving the highest two-hop F1. These results suggest that accurately interpreting domain-specific relational requirements may limit retrieval effectiveness, a dependency we investigate further in our backbone analysis.

Notably, PathRAG encounters prohibitive computational expense on both STaRK datasets, exceeding 20 minutes per query. This behavior stems from its enumeration of candidate relational paths, whose number can grow combinatorially in densely connected graphs. This limitation is one of the motivating examples for DotRAG’s use of precomputed reachability information to constrain graph exploration without expensive online path enumeration.

## **5.5 Downstream Answer Quality (RQ2)**

Although a retrieval algorithm may retrieve more correct answer entities, we argue the LLM may not necessarily recognize or include them in its generated response. We therefore measure downstream performance to quantify how effectively the LLM utilizes retrieved information to produce correct answers. For this experiment, we select the best-performing retrieval algorithm from each paradigm: VSS, LightRAG, and DotRAG. We then provide our backbone LLM with the retrieved context and ask it to return a list of answer entities, which we use to compute answer-level recall, precision, and

F1. We compare these scores with the retrieval algorithm’s raw recall, precision, and F1 to assess how much the LLM recognized the retrieved answers. Across all settings, we find that DotRAG consistently preserves more of its retrieval advantage in downstream answer generation compared to the baselines. On MetaQA 1-hop, STaRK-MAG 1-hop, and STaRK-Prime 1-hop, VSS achieves the highest retrieval recall, yet its answer-level recall drops to 67.08%, 63.92%, and 37.35%, respectively. This suggests that retrieving more correct entities does not necessarily translate into better answer generation, as irrelevant or distracting surrounding context may hinder the LLM’s ability to identify correct answers. Thus, high retrieval recall does not guarantee high answer recall. Another notable finding is that answer-level F1 substantially exceeds retrieval F1 across all settings, suggesting that the LLM effectively filters out irrelevant retrieved entities when generating its answers, albeit at the cost of reduced recall.

## **5.6 Ablation study (RQ3)**

We conduct five ablation experiments to assess the contributions of DotRAG’s key design components in Table 7. First, we replace all LLM-guided retrieval decisions with random decisions, eliminating LLM calls during retrieval and effectively transforming DotRAG into a retrieve-then-reason approach. Second, we remove the graphwide description to evaluate its role in grounding the LLM’s retrieval decisions in the graph’s knowledge. Third, we remove the entity and relationship samples provided before traversal decisions to examine their influence on the LLM’s ability to select relevant routes. Fourth, we remove the graph-reachability constraints from semantic search to investigate whether constrained search reduces noise introduced by globally prominent but irrelevant entities. Finally, we evaluate DotRAG using different backbone LLMs to examine whether its retrieval effectiveness generalizes across models.

_Random Choices._ We replace all LLM-guided retrieval decisions with random choices, reuse the initial query instead of generating new search queries, and randomly determine when to terminate retrieval. Despite removing LLM reasoning entirely, DotRAG achieves competitive recall on MetaQA 1-hop and outperforms all baselines on MetaQA 2-hop in both recall and F1. Notably, it achieves 47.81% recall and 21.05% F1 on MetaQA 2-hop without making any LLM calls. These results suggest that DotRAG’s underlying retrieval design is effective even without LLM guidance, as its graph traversal mechanisms can narrow the search space and expose relevant answer entities despite random decision-making. However, this effectiveness diminishes as retrieval complexity increases. On MetaQA 3-hop, recall and F1 drop sharply to 13.90% and 3.09%, respectively. Similarly, on STaRK-Prime, performance deteriorates from 1-hop to 2-hop queries. These results suggest that while DotRAG’s underlying retrieval design can identify relevant graph regions without LLM guidance, reasoning becomes increasingly important for navigating longer, more complex retrieval paths.

_No Global Context._ During initial graph indexing, a graph-wide description is generated to provide a general overview of the graph and a comprehensive summary of each entity type, grounding the LLM in the graph’s knowledge to support informed retrieval decisions. We find that removing the graph-wide context has a small and

inconsistent impact on retrieval performance. Notably, its removal results in a nearly 7-percentage-point drop in recall on STaRK-Prime 2-hop, while producing only modest changes across the remaining settings. Although the graph-wide description provides the LLM with a broader understanding of the graph’s structure and contents, these results suggest that local graph information plays a more substantial role in guiding retrieval decisions than the global graph description.

_No Preview._ Before the LLM ranks anchor–trajectory pairs or generates follow-up search queries, each branch provides samples of relationship descriptions semantically similar to the current or previous query to support informed graph exploration. In this experiment, we replace all previews with the text "No Preview" to examine their influence on local retrieval decisions. Our results suggest that the effectiveness of previews is dataset-dependent. On STaRK-Prime, removing previews reduces recall by approximately 8–9 percentage points across both hop settings, with F1 also declining. This suggests that entity types and biomedical terminology alone may provide insufficient context for the LLM to make informed traversal decisions. On MetaQA and STaRK-MAG, removing previews reduces 1-hop recall by 3.39 and 8.57 percentage points, respectively. However, 2-hop recall improves substantially on STaRK-MAG, while MetaQA exhibits a slight improvement at 3 hops. These findings suggest that previews can help guide local retrieval decisions, but their effectiveness depends on the characteristics of the underlying knowledge graph and the retrieval depth.

_No Constrained Search._ In this experiment, we remove the constrained semantic search component from DotRAG. In our standard design, constrained search restricts retrieval candidates to entities of a specified type and hop distance, preventing semantically similar but structurally irrelevant entities from being retrieved. Without these constraints, semantic search operates over the global embedding space, where relevant candidates compete with entities across the entire graph. We also remove the requirement that newly retrieved entities must be reachable from the preceding retrieval trajectory. Our results show that removing constrained search substantially degrades retrieval performance across all datasets and hop settings. Notably, on MetaQA 2-hop, recall drops from 97.78% to 36.18%, while F1 decreases from 51.27% to 3.45%. These findings highlight constrained semantic search as a critical component of DotRAG, demonstrating the importance of incorporating graph structure into semantic retrieval to prevent irrelevant entities from dominating search results.

_Model Sensitivity._ We further evaluate DotRAG using GPT-4.1 and Mistral 3.2 24B-Instruct as alternative backbone LLMs to investigate how retrieval performance varies across models and whether DotRAG’s effectiveness depends on the reasoning capabilities of the underlying LLM in Table 6. We find that GPT-4.1 generally achieves the highest recall and F1, suggesting that DotRAG benefits from stronger backbone models. Interestingly, Mistral also performs competitively in most evaluated settings, but its performance can deteriorate sharply as reasoning complexity increases, approaching that of random retrieval decisions. These findings suggest that while DotRAG generalizes across backbone models, its effectiveness

|**Dataset**||**Dot**|**RAG**|||**V**|**SS**|||**Ligh**|**tRAG**||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
||**Ret. R**|**Ret. F1**|**Ans. R**|**Ans. F1**|**Ret. R**|**Ret. F1**|**Ans. R**|**Ans. F1**|**Ret. R**|**Ret. F1**|**Ans. R**|**Ans. F1**|
|_MetaQA_|||||||||||||
|1-hop|97.56|14.39|86.11|82.52|99.02|4.26|67.08|63.25|95.77|2.04|74.87|69.14|
|2-hop|97.78|51.27|85.94|83.94|34.74|2.08|19.78|19.96|34.22|1.74|35.24|30.48|
|3-hop|63.48|21.19|44.70|45.46|38.15|5.15|14.16|13.40|37.31|4.06|19.21|19.19|
|_STaRK-M_|_AG_||||||||||||
|1-hop|89.33|18.02|71.69|65.86|93.47|10.31|63.92|58.74|75.64|8.20|34.51|35.73|
|2-hop|85.07|15.75|68.91|61.07|77.75|4.98|36.36|29.16|67.45|4.32|25.23|23.41|
|_STaRK-Pr_|_ime_||||||||||||
|1-hop|56.71|9.68|39.80|35.59|78.26|8.49|37.35|32.23|69.76|5.57|24.25|22.30|
|2-hop|48.52|12.23|37.55|33.50|54.24|4.27|26.98|23.25|44.55|3.05|18.68|17.27|

**Table 2: Retrieval and answer quality across MetaQA, STaRK-MAG, and STaRK-Prime. Retrieval recall (Ret. R) and F1 (Ret. F1) are the original retrieval results for each method against the complete gold answer set. Answer recall (Ans. R) and F1 (Ans. F1) evaluate the entities subsequently identified by GPT-4o-mini against the same complete gold answer set. Entities designated as intermediates, but not answers, are excluded from scoring.**

on more complex retrieval tasks remains sensitive to the reasoning capabilities of the underlying LLM.

on both STaRK datasets. This suggests that DotRAG’s retrieval design avoids the computational explosion associated with extensive online graph traversal, allowing it to incorporate retrieval-time reasoning while maintaining manageable computational costs.

## **5.7 Scalability and Cost Analysis (RQ4)**

To evaluate the computational efficiency and scalability of DotRAG, we compare its retrieval cost against the baselines, including the number of LLM calls, latency, and associated token expenses in Table 5 and 8. We also examine DotRAG’s performance across knowledge graphs of varying sizes and structural complexity.

Our results show that DotRAG is substantially more computationally efficient than HopRAG, with both methods following the reason-in-retrieval-then-generate paradigm. For instance, on STaRK-MAG, DotRAG costs $3.99 per 1,000 queries compared to $11.21 for HopRAG, representing approximately a 64% reduction in cost. Similar trends are observed across the remaining datasets, demonstrating that DotRAG achieves lower computational costs while incorporating LLM reasoning during retrieval.

Furthermore, we evaluate DotRAG across knowledge graphs containing approximately 40K–89K entities and 110K–487K relationships. Despite the size and structural complexity of these graphs, DotRAG maintains strong retrieval effectiveness while requiring relatively few LLM calls per query. These results demonstrate DotRAG’s ability to operate efficiently on large, densely connected knowledge graphs without incurring excessive computational overhead.

We also observe that DotRAG achieves relatively low retrieval latency for a reason-in-retrieval-then-generate method. On STaRKMAG, HopRAG requires an average of 156.87 seconds per query, compared to just 12.91 seconds for DotRAG. Despite incorporating LLM reasoning during retrieval, DotRAG maintains latency within the same order of magnitude as LightRAG and PathRAG on MetaQA. Furthermore, DotRAG remains practical on denser knowledge graphs, where PathRAG exceeds 20 minutes per query

## **6 Conclusion**

In this work, we introduced DotRAG, a training-free GraphRAG retrieval algorithm that incorporates LLM reasoning directly into graph retrieval. DotRAG combines a global graph overview with precomputed reachability information to guide the exploration of task-relevant relational paths while constraining semantic search to structurally relevant candidates. Experiments on MetaQA and STaRK demonstrate substantial improvements in multi-hop retrieval effectiveness and downstream answer quality compared to existing retrieval paradigms. Our results further show that DotRAG achieves these gains with significantly lower computational overhead than HopRAG. Overall, these findings highlight the importance of combining LLM-guided retrieval decisions with graphstructural constraints for effective and efficient relational retrieval.

<!-- References section omitted (244 lines); see original PDF -->
