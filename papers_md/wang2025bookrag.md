<!-- citekey: wang2025bookrag | year: 2025 | pages: 20 -->
<!-- title: BookRAG: A Hierarchical Structure-Aware Index-Based Approach for Retrieval-Augmented Generation on Complex Documents -->
<!-- authors: Wang, Shu and Zhou, Yingli and Fang, Yixiang -->
<!-- venue: arXiv preprint arXiv:2512.03413 -->

# **BookRAG: A Hierarchical Structure-aware Index-based Approach for Retrieval-Augmented Generation on Complex Documents**

Shu Wang Yingli Zhou The Chinese University of Hong The Chinese University of Hong Kong, Shenzhen Kong, Shenzhen shuwang3@link.cuhk.edu.cn yinglizhou@link.cuhk.edu.cn

Yixiang Fang The Chinese University of Hong Kong, Shenzhen fangyixiang@cuhk.edu.cn

## **Abstract**

As an effective method to boost the performance of Large Language Models (LLMs) on the question answering (QA) task, RetrievalAugmented Generation (RAG), which queries highly relevant information from external complex documents, has attracted tremendous attention from both industry and academia. Existing RAG approaches often focus on general documents, and they overlook the fact that many real-world documents (such as books, booklets, handbooks, etc.) have a hierarchical structure, which organizes their content from different granularity levels, leading to poor performance for the QA task. To address these limitations, we introduce BookRAG, a novel RAG approach targeted for documents with a hierarchical structure, which exploits logical hierarchies and traces entity relations to query the highly relevant information. Specifically, we build a novel index structure, called BookIndex, by extracting a hierarchical tree from the document, which serves as the role of its table of contents, using a graph to capture the intricate relationships between entities, and mapping entities to tree nodes. Leveraging the BookIndex, we then propose an agent-based query method inspired by the Information Foraging Theory, which dynamically classifies queries and employs a tailored retrieval workflow. Extensive experiments on three widely adopted benchmarks demonstrate that BookRAG achieves state-of-the-art performance, significantly outperforming baselines in both retrieval recall and QA accuracy while maintaining competitive efficiency.

**Figure 1: Comparison of existing methods and BookRAG for complex document QA.**

• **Prior works.** The existing RAG approaches for documentlevel QA generally fall into two paradigms, as illustrated in Figure 1. The first paradigm relies on OCR (Optical Character Recognition) to convert the document into plain text, after which any text-based RAG method can be directly applied. Among text-based RAG methods, state-of-the-art approaches increasingly adopt _graph-based RAG_ [6, 62, 66], where graph data serves as an external knowledge source because it captures rich semantic information and the relational structure between entities. As shown in Table 1, two representative methods are GraphRAG [16] and RAPTOR [45]. Specifically, GraphRAG first constructs a knowledge graph (KG) from the textual corpus, and then applies the Leiden community detection algorithm [51] to obtain hierarchical clusters. Summaries are generated for each community, providing a comprehensive, global overview of the entire corpus. RAPTOR builds a recursive tree structure by iteratively clustering document chunks and summarizing them at each level, enabling the model to capture both fine-grained and high-level semantic information across the corpus.

## **1 Introduction**

Large Language Models (LLMs) such as Qwen 3 [60] and Gemini 2.5 [13] have revolutionized the Question Answering (QA) system [15, 61, 65]. The industry has increasingly adopted LLMs to build QA systems that assist users and reduce manual effort in many applications [65, 67], such as financial auditing [29, 37], legal compliance [8], and scientific discovery [56]. However, directly relying on LLMs may lead to missing domain knowledge and generating outdated or unsupported information. To address these issues, Retrieval-Augmented Generation (RAG) has been widely adopted [17, 22] by retrieving relevant domain knowledge from external sources and using it to guide the LLM during response generation. On the other hand, in real-world enterprise scenarios, domain knowledge is often stored in long-form documents, such as technical handbooks, API reference manuals, and operational guidebooks [49]. A notable feature of such documents is that they follow the structure of books, characterized by intricate layouts and rigorous logical hierarchies (e.g., explicit tables of contents, nested chapters, and multi-level sections). In this paper, we aim to design an effective RAG system for QA over long and highly structured documents.

In contrast, the second paradigm, _layout-aware segmentation_ [5, 52], first parses the document into structured blocks that preserve the original layout and information of the document, such as paragraphs, tables, figures, or equations. By doing so, it not only avoids the fixed chunk size used in the first paradigm, which often leads

**Table 1: Comparison of representative methods and our BookRAG.**

|**Type**|**Representative**<br>**Method**|**Core Feature**|**Multi-hop**<br>**Reasoning**|**Document**<br>**Parsing**|**Query**<br>**Workflow**|
|---|---|---|---|---|---|
|Ghbd|RAPTOR [45]|Recursive summarization|||Static|
|rap-ase|GraphRAG [16]|Global community detection|||Static|
||MM-Vanilla|Multi-modal retrieval|||Static|
|Layout segmented|DocETL [47]|LLM-based document processing pipeline|||Manual|
|**Doc-Native**|**BookRAG (Ours)**|Structure-award Index & Agent-based retrieval|||Dynamic|

to fragmented information, but also retains document-native structural information. These blocks often exhibit multimodal characteristics, and a typical approach is to apply multimodal retrieval to obtain relevant content for answering queries. Recently, a state-ofthe-art method in this category, DocETL [47], provides a declarative interface that allows users to manually define LLM-based processing pipelines to analyze the retrieved blocks. These pipelines consist of LLM-powered operations combined with task-specific optimizations.

• **Limitations of existing works.** However, these methods suffer from two fundamental limitations ( **L** for short): **L1: Failure to capture the deep connection of document structure and semantics.** Text-based approaches cannot capture the structural layout of the document, resulting in the loss of important relationships stored in the hierarchical blocks, such as tables nested within a specific section. While layout-segmented methods preserve document structure, they cannot capture the relationships between different blocks in the document, which limits their capability for multi-hop reasoning across these blocks and ultimately affects their overall performance. **L2: Static of query workflows.** In real-world QA scenarios, user queries are highly heterogeneous, ranging from simple keyword lookups to complex multi-hop questions that require synthesizing evidence scattered across different parts of the document. Applying a uniform strategy, such as static or manually predefined workflows, to diverse needs is inefficient; for example, complex queries often require question decomposition, whereas simple queries do not.

• **Our technical contributions.** To bridge this gap, we introduce **BookRAG** , the first retrieval-augmented generation method built upon a document-native **BookIndex** , designed to document QA tasks. Specifically, to capture the deep connection of the relation in the document, BookIndex organizes information through two complementary structures. First, to preserve the document’s native logical hierarchy, we organize the parsed content blocks into a hierarchical tree structure, which serves as the role of its table of contents. Second, to capture the intricate relations within these blocks, we construct a KG containing fine-grained entities. Finally, we unify these two structures by mapping the KG entities to their corresponding tree nodes.

However, effective multi-hop reasoning on the graph relies on a high-quality KG [62, 66], which is often compromised by entity ambiguity (e.g., distinct entities with names like “LLM” and “Large Language Model”). To address this, we propose a novel gradient-based entity resolution method that analyzes the similarity distribution of

candidate entities. By identifying sharp drops in similarity scores, we can efficiently distinguish and merge coreferent entities, thereby ensuring graph connectivity and enhancing reasoning capabilities.

Building upon the BookIndex, we address the static of query workflows ( **L2** ) by implementing an **agent-based retrieval** . Specifically, our agent first classifies user queries based on their intent and complexity, and then dynamically generates tailored retrieval workflows. Grounded in _Information Foraging Theory_ [42], our retrieval process mimics foraging by using _Selector_ to narrow down the search space via information scents and _Reasoner_ to locate highly relevant evidence.

We conduct extensive experiments on three widely adopted datasets to validate the effectiveness and efficiency of our BookRAG, comparing it against several state-of-the-art baselines. The experimental results demonstrate that BookRAG consistently achieves superior performance in both retrieval recall and QA accuracy across all datasets. Furthermore, our detailed analysis validates the critical contributions of our key features, such as the high-quality KG and the agent-based retrieval mechanism.

We summarize our contributions as:

- We introduce **BookRAG** , a novel method that constructs a document-native _BookIndex_ by integrating a hierarchical tree of document layout blocks with a KG storing finegrained entity relations.

- We propose an **Agent-based Retrieval** approach inspired by Information Foraging Theory, which dynamically classifies queries and configures optimal retrieval workflows to locate highly relevant evidence within documents.

- Extensive experiments on multiple benchmarks show that _BookRAG_ significantly outperforms existing baselines, attaining state-of-the-art performance in solving complex document QA tasks while maintaining competitive efficiency.

**Outline.** We review related work in Section 2. Section 3 introduces the problem formulation, IFT, and RAG workflow. In Section 4, we present the structure of our BookIndex and its construction. Section 5 presents our agent-based retrieval, elaborating on the query classification and operators used in the structured execution of BookRAG. We present the experimental results and detailed analysis in Section 6, and conclude the paper in Section 7.

## **2 Related Work**

In this section, we review the related works, including LLM in document analysis and the modern representative RAG approaches.

BookRAG: A Hierarchical Structure-aware Index-based Approach for Retrieval-Augmented Generation on Complex Documents

• **LLM in document analysis.** Recent advances in LLMs have offered opportunities to leverage LLMs in document data analysis. Due to the robust semantic reasoning capabilities of LLMs, there is an increasing number of works focusing on transferring unstructured documents (e.g., HTML, PDFs, and raw text) into structured formats, such as relational tables [1, 7, 25, 38]. For example, Evaporate [1] utilizes LLMs to synthesize extraction code, enabling cost-effective conversion of semi-structured web documents into structured databases without heavy manual annotation. In addition, several LLM-based document analysis systems have been proposed to equip standard data pipelines with semantic understanding [28, 40, 47, 53]. For instance, LOTUS [40] extends the relational model with semantic operators, allowing users to execute SQL-like queries with LLM-powered predicates (e.g., filter, join) over unstructured text corpora. Similarly, DocETL [47] introduces an agentic framework to optimize complex information extraction tasks. Furthermore, another line of research proposes to directly analyze or parse documents by viewing the document pages as images, thereby preserving critical layout and visual information [26, 31, 54].

• **RAG approaches.** RAG has been proven to excel in many tasks, including open-ended question answering [24, 48], programming context [9, 10], SQL rewrite [30, 50], and data cleaning [35, 36, 43]. The naive RAG technique relies on retrieving query-relevant contexts from external knowledge bases to mitigate the “hallucination” of LLMs. Recently, many RAG approaches [16, 18, 19, 21, 27, 32, 32, 45, 55, 58, 66] have adopted graph structures to organize the information and relationships within documents, achieving improved overall retrieval performance. For more details, please refer to the recent survey of graph-based RAG methods [41]. Besides, the Agentic RAG paradigm has been widely studied, employing autonomous agents to dynamically orchestrate and refine the RAG pipeline, thus significantly boosting the reasoning robustness and generation fidelity [2, 23, 59].

## **3 Preliminaries**

This section formalizes the research problem of complex document QA, introduces the foundational Information Foraging Theory (IFT), and briefly reviews the general workflow of RAG systems

## **3.1 Problem Formulation**

We study the problem of Question Answering (QA) over complex documents, which aims to answer user queries based on long-form documents [5, 11, 33]. Formally, a document _𝐷_ is represented as a sequence of _𝑁_ pages, _𝐷_ = { _𝑃𝑖_ } _𝑖_<sup>_𝑁_</sup> =1<sup>. These pages collectively contain</sup> a sequence of content blocks B = { _𝑏 𝑗_ }<sup>_𝑀_</sup> _𝑗_ =1<sup>,whereeachblock</sup><sup>_𝑏𝑗_</sup> represents a distinct element (e.g., text segment, section header, table, or image) organized within a logical chapter hierarchy. Given a user query _𝑞_ , the goal is to generate an accurate answer _𝐴_ , ideally grounded in a specific set of evidence blocks _𝐸_ ⊂B. The task is formulated as developing a method S that maps the structured document and the query to the final answer:

_𝐴_ = S( _𝐷,𝑞_ ) (1)

where S should navigate both the sequential page content and the logical hierarchy of _𝐷_ to synthesize the response.

## **3.2 Information Foraging Theory**

Information Foraging Theory (IFT) [42] provides a framework for understanding information access as a process analogous to animal foraging. It suggests that users follow cues, known as **information scent** (e.g., keywords or icons), to navigate between clusters of content, known as **information patches** (e.g., sections in handbooks). The goal is to maximize the rate of valuable information gain while minimizing effort, guiding the decision to either stay within a patch or seek a new one.

Consider experts seeking a solution to a specific problem within a large technical handbook. They first extract key terms related to the problem, which act as information scent. This scent guides them to navigate towards one or more promising sections (the information patches). Within these patches, they analyze the diverse content to extract the precise knowledge required to formulate a final answer

## **3.3 RAG workflow**

Retrieval-Augmented Generation (RAG) systems typically operate in a two-phase framework [6, 16, 41]. In the **Offline Indexing** phase, unstructured corpus data is organized into a structured index, which can take various forms such as vector databases or KG [66]. Subsequently, in the **Online Retrieval** phase, the system retrieves relevant components (e.g., text chunks or subgraphs) based on the user query _𝑞_ to inform the LLM’s generation. However, these general workflows often treat the index as a structure derived purely from content, potentially detaching it from the document’s original logical hierarchy. In contrast, our approach seeks to deeply integrate these retrieval structures with the document’s native tree topology.

## **4 BookIndex**

This section introduces our proposed **BookIndex** , a hierarchical structure-aware index designed to capture both the explicit logical hierarchy and the intricate entity relations within complex documents. We first formally define the structure of the BookIndex ( _𝐵_ ). Subsequently, we elaborate on the sequential, two-stage construction process: (1) **Tree Construction** , which parses the document’s layout to establish a hierarchical nodes, each categorized by type; and (2) **Graph Construction** , which extracts fine-grained entity knowledge from the tree nodes and refines it through a novel gradient-based entity resolution method.

## **4.1 Overview of BookIndex**

We formally define our **BookIndex** as a triplet _𝐵_ = ( _𝑇,𝐺, 𝑀_ ). Here, _𝑇_ = ( _𝑁, 𝐸𝑇_ ) represents a _Tree_ structure where _𝑁_ is the set of nodes derived from the document’s explicit logical hierarchy (e.g., titles, sections, tables), and _𝐸𝑇_ denotes their nesting relationships. _𝐺_ = ( _𝑉, 𝐸𝐺_ ) is a _Knowledge Graph_ that captures fine-grained entities ( _𝑉_ ) and their relations ( _𝐸𝐺_ ) scattered throughout the document. Finally, _𝑀_ : _𝑉_ →P( _𝑁_ ) is the _Graph-Tree Link (GT-Link)_ , which links each entity in _𝑉_ to the set of specific tree nodes in _𝑁_ from which it was extracted. These links are crucial for capturing the intricate, cross-sectional relations within the document. The hierarchical tree nodes in _𝑇_ serve as the document’s native _information patches_ , providing structured contexts for information seeking. Meanwhile, the entities and relations in _𝐺_ , connected via _𝑀_ , act as the rich

**Figure 2: The BookIndex Construction process. This phase includes Tree Construction, derived from Layout Parsing and Section Filtering, and Graph Construction, which involves KG Construction and Gradient-based Entity Resolution.**

_information scent_ that guides navigation between and within these patches.

Figure 2 provides an example of our BookIndex. The Tree component, positioned at the top, organizes the document into a hierarchical structure, where content blocks such as text, tables, and images serve as leaf nodes nested within section nodes. The Graph component is composed of entities and relations extracted from these nodes. The GT-Link, illustrated by the blue dotted lines, explicitly connects these entities back to their corresponding tree nodes, thereby grounding the semantic entities within the document’s logical hierarchy.

## **4.2 Tree Construction**

The first stage transforms the raw document into a structured hierarchical tree _𝑇_ . This involves two key steps: robust layout parsing and intelligent section filtering.

_4.2.1 Layout Parsing._ The Layout Parsing phase processes the input document _𝐷_ (a collection of pages) using layout analysis and recognition models. This step identifies, extracts, and organizes diverse blocks (e.g., text, tables, images) from the document pages. The output is a sequence of primitive blocks, B = { _𝑏_ 1 _,𝑏_ 2 _,_ · · · _,𝑏𝑘_ }, where each block _𝑏𝑖_ = ( _𝑐𝑖,𝜏𝑖, 𝑓𝑖_ ) is defined as a triplet. Here, _𝑐𝑖_ is the raw content (e.g., text, image data), _𝜏𝑖_ is the initial layout-based type (e.g., Title, Text, Table, Image), and _𝑓𝑖_ is a vector of associated layout features (e.g., “FontSize”, bounding box).

_4.2.2 Section Filtering._ Next, the Section Filtering phase processes this initial sequence to identify the document’s logically hierarchical structure. Layout Parsing identifies blocks as Title but does not assign their hierarchical level. Therefore, we select the candidate subset Btitle ⊂B (where _𝜏𝑖_ = Title) for an LLM-based analysis. To handle extremely long documents, this analysis is performed in batches, where each batch retains a contextual window of high-level

section information (with _𝑙_ = 1 as the root). The LLM analyzes the content _𝑐𝑖_ and layout features _𝑓𝑖_ of the candidates to determine two key properties: their actual hierarchical level _𝑙𝑖_ ∈{1 _,_ 2 _, ..._ } and final node type _𝜏𝑖_<sup>′(e.g., re-classifying an erroneous Title as Text if its</sup> level is “None”). This step is crucial for preserving the document’s logical hierarchy by correcting blocks erroneously parsed as Title, such as descriptive text within images or borderless table headers.

Finally, the definitive tree _𝑇_ = ( _𝑁, 𝐸𝑇_ ) is constructed. The node set _𝑁_ is composed of all blocks from the filtering and re-classification process, where each node _𝑛_ ∈ _𝑁_ retains its content ( _𝑐𝑖_ ) and its final node type ( _𝜏𝑖_<sup>′) (e.g., Text, Section, Table, and Image). The edge</sup> set _𝐸𝑇_ , representing the parent-child nesting relationships, is then established. Parent-child relationships are inferred by sequentially traversing the nodes, using both the determined hierarchical levels ( _𝑙𝑖_ ) of Section nodes and the overall document order to assemble the complete tree structure.

As an example shown in Figure 2, the _Layout Parsing_ phase identifies diverse blocks, typing them as Title, Text, Table, and Image. During the _Section Filtering_ phase, the Title candidates (e.g., "Method", "Experiment", and "MOE Layer") are analyzed by the LLM. The blocks “Method” and “Experiment” (both with “FontSize: 14”) are correctly identified as Section nodes at “Level: 2”. Conversely, the “MOE Layer” block (“FontSize: 20”), which was erroneously tagged as Title by the parser, is re-classified by the LLM as a Text node with “Level: None”. This correction is crucial for preserving the document’s logical hierarchy. Following this process, all filtered and classified nodes are assembled into the final tree structure based on their determined levels and document order.

## **4.3 Graph Construction**

Once the tree _𝑇_ is established, we proceed to populate the Knowledge Graph _𝐺_ by extracting and refining entities from the tree nodes.

BookRAG: A Hierarchical Structure-aware Index-based Approach for Retrieval-Augmented Generation on Complex Documents

|**A**|**lgorithm 1:**Gradient-based entity resolution|
|---|---|
||**Input:**KG_𝐺_, New entity_𝑣𝑛_, Rerank model R, Entity vector<br>database_𝐷𝐵_, Vector search number_𝑡𝑜𝑝_𝑘_, threshold of<br>gradient_𝑔_|
||// Vector Search _𝑡𝑜𝑝_𝑘_relevant entities in _𝐷𝐵_.|
|**1**|_𝐸𝑐_←Search(_𝐷𝐵, 𝑣𝑛,𝑡𝑜𝑝_𝑘_);|
|**2**|S ←R(_𝐸𝑐, 𝑣𝑛_);|
||// Sort all candidate entities by rerank scores.|
|**3**|Sort(_𝐸𝑐,_S);|
|**4**|_𝑠𝑐𝑜𝑟𝑒_←S[0],_𝑆𝑒𝑙_←_𝐸𝑐_[0];|
||// Gradient select similar entities.|
|**5 **|**for**_each remain entity 𝑣𝑐_∈_𝐸𝑐_\ {_𝐸𝑐_[0]} **do**<br>|
|**6**|**if** S[_𝑣𝑐_] _> 𝑠𝑐𝑜𝑟𝑒_/_𝑔_**then**|
|**7**|_𝑆𝑒𝑙_←_𝑆𝑒𝑙_∪{_𝑣𝑐_},_𝑠𝑐𝑜𝑟𝑒_←S[_𝑣𝑐_];|
|**8**|**else**break;|
||// Merge entity or add new entity.|
|**9 **|**if** _length(𝑆𝑒𝑙)_=_length(𝐸𝑐)_**then**|
|**10**|_𝐺_←AddNewEntity(_𝐺, 𝑣𝑛_),_𝐷𝐵_←AddNew(_𝐷𝐵, 𝑣𝑛_);|
|**11 **|<br> **else**<br>|
|**12**|**if** _length(𝑆𝑒𝑙)_=1**then**_𝑣𝑠𝑒𝑙_←_𝑆𝑒𝑙_[0];|
|**13**|**else**_𝑣𝑠𝑒𝑙_←LLMSelect(_𝑆𝑒𝑙_);|
|**14**<br>**15 **|_𝐺_←MergeEntity(_𝐺, 𝑣𝑛, 𝑣𝑠𝑒𝑙_),_𝐷𝐵_←Update(_𝐷𝐵, 𝑣𝑠𝑒𝑙, 𝑣𝑛_);<br> **return**_𝐺, 𝐷𝐵_;|

_4.3.1 KG Construction._ We iterate each node _𝑛𝑖_ ∈ _𝑁_ from the previously constructed tree _𝑇_ . For each node _𝑛𝑖_ , we extract a subgraph _𝑔𝑖_ = ( _𝑉𝑖, 𝐸𝑅𝑖_ ) based on its content _𝑐𝑖_ and final node type _𝜏𝑖_<sup>′.</sup> This extraction is modality-dependent: if the node is text-only, an LLM is prompted to extract entities and relations, while for nodes containing visual elements (e.g., _𝜏𝑖_<sup>′=Image), a Vision Language</sup> Model (VLM) is employed to extract visual knowledge. Crucially, for every entity _𝑣_ ∈ _𝑉𝑖_ extracted, its origin tree node _𝑛𝑖_ is recorded, which is vital for constructing the final mapping _𝑀_ .

Furthermore, to preserve structural semantics for specific logical types (e.g., Table, Formula), our process first creates a distinct, typed entity (e.g., _𝑣_ table representing the table itself). The other extracted entities from the specific node’s content are linked to this primary vertex. For Table nodes specifically, row and column headers are also explicitly extracted as distinct entities and linked to _𝑣_ table via a “ContainedIn” relationship.

_4.3.2 Gradient-based Entity Resolution._ As shown in the literature [62, 66], a well-constructed KG is essential for document question answering. A common challenge in the extraction process is that the same conceptual entity is often fragmented into multiple distinct entities due to abbreviations, co-references, or its varied occurrences across different document sections. This necessitates a robust Entity Resolution (ER) process, which identifies and merges these fragmented entities to refine the raw KG.

However, conventional ER methods are computationally expensive. They are often designed for batch processing across multiple data sources (commonly referred to as dirty ER), aiming to ensure accurate entity resolution by finding all possible matching pairs [12]. This process typically requires finding the transitive closure of all detected matches. That is, to definitively merge multiple entities (e.g., A, B, and C) as the same concept, the system must ideally compare all possible pairs (“A-B”, “A-C”, and “B-C”) to confirm their equivalence. This can lead to a quadratic ( _𝑂_ ( _𝑛_<sup>2</sup> ))

number of pairwise comparisons, a process that becomes prohibitively slow and computationally expensive when relying on LLMs for high-accuracy judgments.

To address this, we employ a gradient-based ER method, operating on a single document (simplified as the clean ER), which performs ER incrementally as each new entity _𝑣𝑛_ is extracted. This transforms the quadratic batch problem into a simpler, repeated lookup task: determining where the single new entity _𝑣𝑛_ fits among the already-processed entities in the database. This incremental process yields two distinct, observable scoring patterns when _𝑣𝑛_ is reranked against its _𝑡𝑜𝑝_  𝑘_ most relevant candidates:

- _Case A: New Entity._ If _𝑣𝑛_ is a new conceptual entity, its relevance scores against all existing entities will be uniformly low, showing no significant gradient or discriminative pattern.

- _Case B: Existing Entity._ If _𝑣𝑛_ is an alias of an existing entity, its scores will show a high relevance to the true match (or a small set of equivalent aliases). Due to the reranker’s inherent discriminative limitations, this initial high-relevance set might occasionally contain multiple similar entities. This high-relevance set is then typically followed by a **sharp decline** (a large “gradient”) before transitioning to a **gradual slope** of irrelevant entities.

Our Gradient-based ER algorithm is designed precisely to detect this sharp decline (characteristic of Case B), allowing us to efficiently isolate the high-relevance set. Subsequently, an LLM is utilized for finer-grained distinction when multiple similar entities are identified within this set, differentiating it from the “no gradient” scenario (Case A) without quadratic comparisons.

Algorithm 1 shows the above entity resolution process. For a new entity _𝑣𝑛_ , we first retrieve its _𝑡𝑜𝑝_  𝑘_ candidates _𝐸𝑐_ from the vector database _𝐷𝐵_ , which are then reranked by R against _𝑣𝑛_ and sorted based on their scores S (Lines 1-3). We initialize the selection set _𝑆𝑒𝑙_ with the top-scoring candidate _𝐸𝑐_ [0] and set the initial score to S[0] (Line 4). We then iterate through the remaining sorted candidates (Lines 5-8). The core logic checks if the current score S[ _𝑣𝑐_ ] is still within the gradient threshold _𝑔_ of the previous score (i.e., S[ _𝑣𝑐_ ] _>_ score/ _𝑔_ ). If the score drop is gentle (passes the check), the candidate _𝑣𝑐_ is added to _𝑆𝑒𝑙_ , and score is updated (Lines 7-8); otherwise, the loop breaks (Line 8) as soon as a sharp score drop is detected. Finally, the algorithm makes its decision (Lines 9-14). If the selection set _𝑆𝑒𝑙_ is identical to _𝐸𝑐_ , this indicates that all candidates passed the gradient check. This corresponds to _Case A_ , where the scores lacked discriminative power (i.e., _𝑣𝑛_ is equally dissimilar to all candidates), so _𝑣𝑛_ is added as a new entity (Line 9-10). Conversely, if a gradient was found (i.e., _𝑙𝑒𝑛𝑔𝑡ℎ_ ( _𝑆𝑒𝑙_ ) _< 𝑙𝑒𝑛𝑔𝑡ℎ_ ( _𝐸𝑐_ )), this signals _Case B_ . We then select the canonical entity _𝑣𝑠𝑒𝑙_ from _𝑆𝑒𝑙_ , using an LLM (Line 13) if the reranker identifies multiple aliases, and merge _𝑣𝑛_ with it (Lines 12-14). The updated _𝐺_ and _𝐷𝐵_ are then returned (Line 15).

For instance, considering the example in Figure 2, when the new entity _𝑒_ 9 is processed, it is first compared with existing entities in the KG. As depicted in the similarity curve (orange line), _𝑒_ 9 shows high similarity with _𝑒_ 7, followed by a sharp decline in similarity with other entities like _𝑒_ 6, _𝑒_ 8, and _𝑒_ 5. Our gradient-based selection process identifies _𝑒_ 7 as the unique, high-confidence match

for _𝑒_ 9. Consequently, _𝑒_ 9 is merged with _𝑒_ 7, enriching the KG with consolidated information as shown in the final merged entity _𝑒_ 7<sup>′.</sup>

**Graph-Tree Link (GT-Link).** The GT-Link _𝑀_ is formalized to complete the BookIndex _𝐵_ = ( _𝑇,𝐺, 𝑀_ ). As described in the _KG Construction_ phase, the origin tree node _𝑛𝑖_ is recorded for every newly extracted entity _𝑣𝑖_ . GT-Link is then refined during entity resolution: when an entity _𝑣𝑛_ is merged into a canonical entity _𝑣𝑠𝑒𝑙_ , the origin node set of _𝑣𝑠𝑒𝑙_ is updated to include all origin nodes previously associated with _𝑣𝑛_ . This aggregation process creates the final mapping _𝑀_ : _𝑉_ →P( _𝑁_ ), which bi-directionally links the entities in _𝐺_ to the set of their structural locations (nodes) in _𝑇_ .

## **5 Agent-based Retrieval**

Real-world document queries are often complex, necessitating operations like modal type filtering, semantic selection, and multi-hop reasoning. To address this, we propose an agent-based approach in BookRAG, which intelligently plans and executes operations on the BookIndex. We first introduce the overall workflow and present two core mechanisms: **Agent-based Planning** , which formulates the strategy, and the **Structured Execution** , which includes the retrieval process under the principles of IFT and generation.

**Figure 3: The general workflow of agent-based retrieval in BookRAG, which contains agent-based planning, retrieval, and generation processes.**

**3. Generation Process.** Finally, all retrieved information enters the generation stage for _Analysis & Merging_ . This stage synthesizes these (often fragmented) pieces of evidence, performs final analysis, and formulates a coherent response.

## **5.1 Overall Workflow**

The overall workflow of agent-based retrieval, illustrated in Figure 3, follows a three-stage pipeline designed to address users’ queries systematically.

**1. Agent-based Planning.** BookRAG first performs _Classification & Plan_ . This stage aims to distinguish simple keyword-based queries from reasoning questions that require decomposition and analysis. For instance, a query like “How does Transformer differ from RNNs in handling long-range dependencies?” cannot be solved by retrieving from a single keyword. Therefore, the planning stage first performs **query classification** . Based on this classification and a predefined set of operators designed for the BookIndex, it generates a specific **operators plan** that effectively guides the retrieval and generation strategies.

**2. Retrieval Process.** Guided by the operator plan, the retrieval process executes _Scent/Filter-based Retrieval_ . This stage navigates the BookIndex _𝐵_ = ( _𝑇,𝐺, 𝑀_ ), either utilizing a **scent-based retrieval principle** (e.g., following relevant entities in _𝐺_ ) to find information, or employing various filters (e.g., modal type) to refine the selection. After reasoning, BookRAG gets the retrieval set of highly relevant information blocks from the BookIndex.

## **5.2 Agent-based Planning**

The planning stage is the core of BookRAG, designed to intelligently navigate our BookIndex _𝐵_ = ( _𝑇,𝐺, 𝑀_ ). To support flexible retrieval, we define four types of operators: Formulator, Selector, Reasoner, and Synthesizer. These operators can be arbitrarily combined to form tailored execution pipelines, each with adjustable parameters. BookRAG dynamically configures and assembles these operators to adapt to the specific requirements of different query categories. This process involves two sequential steps: first, the agent performs _Query Classification_ to determine the appropriate solution strategy, then generates a specific _Operator Plan_ .

• **Query Classification** . To enable agent strategy selection, we focus on three representative query categories defined by their intrinsic complexity and operational demands (Table 2): _Single-hop_ , _Multi-hop_ , and _Global Aggregation_ . This classification is crucial because each category requires a different solution strategy. For instance, a _Single-hop_ query typically requires a single piece of information retrieved via a _Scent-based Retrieval_ operation. In contrast, a _Global Aggregation_ query often necessitates analyzing content under multiple filtering conditions, usually involving a sequence

**Table 2: Three common query categories addressed in BookRAG.**

|Query Category|Description|Core Task|Example Query|
|---|---|---|---|
|**Single-hop**|Queries with a single, distinct<br>information target.|**Scent-based Retrieval**: Retrieve content<br>related to a specific entity or section.|_What is the definition of_<br>_Information Scent?_|
|**Multi-hop**|Queries that require synthesizing<br>information from multiple blocks, often<br>by decomposing into sub-problems.|**Decomposing & Merging**: Decompose<br>into sub-problems, retrieve for each, and<br>synthesize the final answer.|_How does Transformer differ_<br>_from RNNs in handling_<br>_long-range dependencies?_|
|**Global**|Queries that require filtering across the|**Filter & Aggregation**: Apply filters across|_How many figures related to_|
|**Aggregation**|entire document and performing<br>calculations.|the document & perform aggregation<br>operations (e.g., Count, Sum).|_IFT are in Section 4?_|

BookRAG: A Hierarchical Structure-aware Index-based Approach for Retrieval-Augmented Generation on Complex Documents

**Figure 4: The BookRAG Operator Library and an Execution Example from MMLongBench dataset: (a) a visual depiction of the four operator types (Formulator, Selector, Reasoner, and Synthesizer) and (b) an execution trace for a “Single-hop” query, demonstrating the agent-based planning and step-by-step operator execution.**

of _Filter & Aggregation_ operations across various parts of the document. Furthermore, BookRAG is designed to be extensible, allowing for the resolution of a broader range of query types by integrating additional operators.

• **BookIndex Operators** . To execute the strategies identified by classification, we designed a set of operators (O) tailored for the BookIndex _𝐵_ = ( _𝑇,𝐺, 𝑀_ ). These operators, visually depicted in Figure 4(a) and detailed in Table 3, define the set of operations the agent can employ for diverse query categories. We group them into four types, which we describe in sequence:

❶ _Formulator._ These are LLM-based operators that prepare the query for execution. This category includes Decompose, which breaks a _Complex_ query into a set of simpler, actionable sub-queries _𝑄𝑠_ . It also includes Extract, which employs an LLM to identify key entities _𝐸𝑞_ from the query text and link them to corresponding entities in the KG, _𝐺_ :

<!-- Start of picture text -->
𝑄𝑠 = LLM( 𝑃𝐷𝑒𝑐,𝑞 ) = { 𝑞 1 ,𝑞 2 , . . . ,𝑞𝑘 } (2)<br><!-- End of picture text -->

<!-- Start of picture text -->
𝐸𝑞 = LLM( 𝑃𝐸𝑥𝑡,𝑞 ) = { 𝑒 1 ,𝑒 2 , . . . ,𝑒𝑚 } (3)<br><!-- End of picture text -->

In contrast, Select_by_Entity and Select_by_Section target contiguous document segments by retrieving subtrees rooted at specific section nodes. This process first identifies a set of target section nodes _𝑆_ target ⊂ _𝑁_ at a specified depth, where _𝑆_ target consists of sections either linked to entities _𝐸𝑞_ via the _GT-Link 𝑀_ or selected by the LLM. It then retrieves all descendants of these targets to form the selected node set _𝑁𝑠_ :

<!-- Start of picture text -->
𝑁𝑠 = � Subtree( 𝑠 ) (5)<br>𝑠 ∈ 𝑆 target<br><!-- End of picture text -->

❸ _Reasoner._ These operators analyze and refine selected tree nodes. Graph_Reasoning performs multi-hop inference on a subgraph _𝐺_<sup>′</sup> ( _𝑉_<sup>′</sup> _, 𝐸_<sup>′</sup> ) (extracted from selected nodes _𝑁𝑠_ ) starting from entity _𝑒_ . Starting from the retrieved entities, it computes an entity importance vector _𝐼𝐺_ ∈ R<sup>|</sup><sup>_𝑉_′|</sup> over the subgraph _𝐺_<sup>′</sup> using the PageRank algorithm [20]. These entity scores are then mapped to the tree nodes via the GT-Link matrix _𝑀_ to derive the final tree node importance scores vector _𝑆𝐺_ ∈ R<sup>|</sup><sup>_𝑁𝑠_|</sup> :

<!-- Start of picture text -->
𝐼𝐺 = PageRank( 𝐺 ′ ,𝑒 ) (6)<br><!-- End of picture text -->

Here, _𝑞_ is the original user query, while _𝑃𝐷𝑒𝑐_ and _𝑃𝐸𝑥𝑡_ represent the prompts used to guide the LLM for the decomposition and extraction tasks, respectively.

❷ _Selector._ These operators filter or select specific content ranges from the BookIndex. Filter_Modal and Filter_Range directly apply the explicit constraints _𝐶_ (e.g., modal types, page ranges) generated during the plan. Operating on the _Tree 𝑇_ = ( _𝑁, 𝐸𝑇_ ), these operators produce a filtered subset _𝑁𝑓_ where the predicate _𝐶_ ( _𝑛_ ) holds true for each node:

<!-- Start of picture text -->
𝑁𝑓 = { 𝑛 ∈ 𝑁 |  𝐶 ( 𝑛 )} (4)<br><!-- End of picture text -->

<!-- Start of picture text -->
𝑆𝐺 =  𝐼𝐺 ×  𝑀 (7)<br><!-- End of picture text -->

Text_Ranker evaluates the semantic relevance of the tree node’s content to the query _𝑞_ , assigning a relevance score _𝑆𝑇_ to each node. Skyline_Ranker employs the Skyline operator to filter nodes based on these multiple criteria (e.g., _𝑆𝐺_ and _𝑆𝑇_ ), retaining only those nodes that are not dominated by any others in terms of the specified scoring dimensions.

❹ _Synthesizer._ These operators are responsible for content generation. Map performs analysis on specific retrieved information segments to generate partial responses. Reduce synthesizes a final

coherent answer by aggregating information from multiple sources, such as partial answers or a collection of retrieved evidence.

• **Operator Plan** . After classifying the query ( _𝑞_ ) into its category ( _𝑐_ ), the agent’s final task is to generate an executable plan _𝑃_ . This plan is a specific sequence of operators ⟨ _𝑜_ 1 _, . . . ,𝑜𝑛_ ⟩ selected from our library O with parameters dynamically instantiated based on _𝑞_ . This process is formulated as:

<!-- Start of picture text -->
𝑃 = AgentPlan ( 𝑞,𝑐,  O) (8)<br><!-- End of picture text -->

The plan follows a structured workflow tailored to each category:

- _Single-hop_ : The agent first attempts to Extract an entity. If successful, it executes a “scent-based” selection; otherwise, it falls back to a section-based strategy. Both paths then proceed to standard reasoning and generation, denoted as _𝑃_ std.

<!-- Start of picture text -->
success<br>Extract −−−−−→ Select_by_Entity → 𝑃 std<br>𝑃 s = fail (9)<br>�Extract −−→ Select_by_Section → 𝑃 std<br><!-- End of picture text -->

_𝑃_ std = (Graph ∥ Text) → Skyline → Reduce (10)

   - _Complex_ : The agent first decomposes the problem, applies the Single-hop workflow _𝑃_ s to each sub-problem, and finally synthesizes the results.

      - _𝑃_ complex = Decompose → _𝑃_ s → Map → Reduce (11)

   - _Global Aggregation_ : The workflow involves applying a sequence of filters followed by synthesis.

- _𝑃_ global = �(Filter_Modal | Filter_Range) → Map → Reduce (12) Here, the symbol<sup>�</sup> denotes the nested composition of filters, applying either a modal or range filter at each step.

the Selector operators mirror the act of “navigating to information patches,” narrowing the vast document space down to relevant scopes. Subsequently, the Reasoner operators perform “sensemaking within patches,” where they analyze and refine the information within these focused scopes. Finally, the Synthesizer generates the answer based on the processed evidence. This design minimizes the cost of attention by ensuring computational resources are focused solely on high-value data patches.

_Scent/Filter-based Retrieval._ The execution begins by narrowing the scope. Aligning with IFT, Selector operators identify relevant “patches” by following “information scents” (e.g., key entities in question) or applying explicit filter constraints. This process reduces the full node set _𝑁_ to a focused node subset _𝑁𝑠_ :

<!-- Start of picture text -->
𝑁𝑠 = Selector( 𝑁,  paramssel) (13)<br><!-- End of picture text -->

This pre-selection minimizes noise and ensures that subsequent reasoning is applied only to highly relevant contexts, optimizing the foraging cost. Subsequently, within this focused scope, Reasoner operators evaluate nodes using multiple dimensions, such as graph topology and semantic relevance. We then employ the Skyline_Ranker to get the final retrieval set. Unlike fixed top- _𝑘_ retrieval, the Skyline operator retains the _Pareto frontier_ of nodes, retaining nodes that are valuable in at least one dimension while discarding dominated ones:

<!-- Start of picture text -->
𝑁𝑅 = Skyline_Ranker({ 𝑆𝐺 ( 𝑛 ) ,𝑆𝑇 ( 𝑛 ) |  𝑛 ∈ 𝑁𝑠 }) (14)<br><!-- End of picture text -->

_Analysis & Merging Generation._ In the final stage, the Synthesizer operator generates the coherent answer by aggregating the refined evidence:

<!-- Start of picture text -->
𝐴 = Synthesizer( 𝑞, 𝑁𝑅 ) (15)<br><!-- End of picture text -->

## **5.3 Structured Execution**

Following the planning stage, BookRAG executes the generated workflow _𝑃_ . This execution phase embodies the cognitive principles of Information Foraging Theory (IFT), effectively translating abstract textual queries into concrete operations. Specifically,

The Map operator performs fine-grained analysis on individual evidence blocks or sub-problems (from Decompose) to generate intermediate insights. The Reduce operator then aggregates these partial results, such as answers to decomposed sub-queries or statistical counts from a global filter, to construct the final response.

**Table 3: Operators utilized in our BookRAG, categorized by their function.**

|**Operator**|**Type**|**Description**|**Parameters**|
|---|---|---|---|
|Decompose<br>Extract|Formulator<br>Formulator|Decompose a complex query into simpler, actionable sub-queries.<br>Identify and extract key entities from the query (links to_𝐺_).|(Self-contained)<br>(Self-contained)|
|Filter_Modal<br>Filter_Range<br>Select_by_Entity<br>Select_by_Section|Selector<br>Selector<br>Selector<br>Selector|Filter retrieved nodes by their modal type (e.g., Table, Figure).<br>Filter nodes based on a specified range (e.g., pages, section).<br>Selects all tree nodes (_𝑁_) in sections linked to a given entity (_𝑉_).<br>Uses an LLM to select relevant sections and selects all tree nodes<br>(_𝑁_) within them.|modal_type: str<br>range: (start, end)<br>entity_name: str<br>query: str, sections:<br>List[str]|
|Graph_Reasoning|Reasoner|Performs multi-hop reasoning on subgraph (_𝐺_<sup>′</sup>) and score tree<br>nodes (_𝑁_) using graph importance and GT-links.|start_entity: str,<br>subgraph: _𝐺_<sup>′</sup>|
|Text_Reasoning|Reasoner|Rerank retrieved tree nodes (_𝑁_) based on the relevance.|query: str|
|Skyline_Ranker|Reasoner|Rerank nodes based on multiple criteria.|criteria: List[str]|
|Map<br>Reduce|Synthesizer<br>Synthesizer|Uses partially retrieved information to generate a partial answer.<br>Synthesizes the final answer from partial information or all<br>sub-problem answers.|(Input: List[str])<br>(Input: List[str])|

BookRAG: A Hierarchical Structure-aware Index-based Approach for Retrieval-Augmented Generation on Complex Documents

This separation ensures that the system can handle both detailed content extraction and high-level reasoning synthesis effectively.

To illustrate this end-to-end process, Figure 4(b) presents an execution trace for a “Single-hop” query: “What is the type of _car_ in the _Ranking Prompt_ example?”. In the planning phase, the agent classifies the query and generates a specific workflow. Subsequently, it identifies key entities (e.g., “car”) via Extract, retrieves relevant nodes via Select_by_Entity, refines them through reasoning and Skyline filtering, and finally synthesizes the answer using Reduce.

## **6 Experiments**

In our experiments, we evaluate BookRAG against several strong baseline methods, with an in-depth comparison of their efficiency and accuracy on document QA tasks.

## **6.1 Setup**

**Table 4: Datasets used in our experiments. EM and F1 denote Exact Match and F1-score, respectively.**

|Dataset|MMLongBench|M3DocVQA|Qasper|
|---|---|---|---|
|Questions|669|633|640|
|Documents|85|500|192|
|Avg. Pages|42.16|8.52|10.95|
|Avg. Images|25.92|3.51|3.43|
|Tokens|2,816,155|3,553,774|2,265,349|
|Metrics|EM, F1|EM, F1|Accuracy, F1|

_Datasets & Question Synthesis._ We use three widely adopted benchmarking datasets for complex document QA tasks: MMLongBench [33], M3DocVQA [11], and Qasper [14]. MMLongBench is a comprehensive benchmark designed to evaluate QA capabilities on long-form documents, covering diverse categories such as guidebooks, financial reports, and industry files. M3DocVQA is an open-domain benchmark designed to test RAG systems on a diverse collection of HTML-type documents sourced from Wikipedia pages<sup>1</sup> . Qasper is a QA dataset focused on scientific papers, where questions require retrieving evidence from the entire document. We filtered the datasets to remove documents with low clarity or incoherent structures. To address the scarcity of global-level questions in the original benchmarks, we synthesize additional QA pairs by having an LLM generate global questions from selected document elements (e.g., tables or figures). These questions are then answered and meticulously refined by human annotators via an outsourcing process, with this additional QA pairs constituting less than 20% of our final QA pairs. The statistics of these datasets are presented in Table 4.

_Metrics._ We adhere to the official metrics specified by each dataset for QA. Our primary evaluation relies on Exact Match (EM), accuracy, and token-based F1-score. To assess efficiency, we also measure time cost and token usage during the response phase. Additionally, for methods including PDF parsing, we also evaluate retrieval recall. To establish the ground truth for this, we manually label the specific PDF blocks (e.g., texts, titles, tables, images, and

1https://www.wikipedia.org/

formulas) required to answer each question. This labeling process is guided by the metadata of ground-truth evidence provided in each dataset; we filter candidate blocks using the given modality (all datasets), page numbers (MMLongBench), and evidence statements (Qasper). Any blocks that remained non-unique after this filtering process are manually annotated. In cases where a PDF parsing error made the ground-truth item unavailable, the retrieval recall for that query is recorded as 0.

_Baselines._ Our experiments consider three model configurations:

- **Conventional RAG:** These methods are the most common pipeline for document analysis, where the raw text is first extracted and then chunked into segments of a specified size. We select strong and widely used retrieval models: BM25 [44] and Vanilla RAG. We also implement Layout+Vanilla, a variant that uses document layout analysis for semantic chunking.

- **Graph-based RAG:** These methods first extract textual content from documents and then leverage graph data during retrieval. We select RAPTOR [45] and GraphRAG [16]. Specifically, GraphRAG has two versions: GraphRAG-Global and GraphRAG-Local, which employ global and local search methods, respectively.

- **Layout segmented RAG:** This category encompasses methods that utilize layout analysis to segment document content into discrete structural units. We include: MM-Vanilla, which utilizes multi-modal embeddings for visual and textual content; a tree-based method inspired by PageIndex [39], denoted as TreeTraverse, where an LLM navigates the document’s tree structure; DocETL [47], a declarative system for complex document processing; and GraphRanker, a graphbased method extended from HippoRAG [19] that applies Personalized PageRank [20] to rank the relevant nodes.

_Implementation details._ For a fair comparison, both BookRAG and all baseline methods are powered by a unified set of state-of-theart (SOTA) and widely adopted backbone models from the Qwen family [4, 60, 63, 64]. We employ MinerU [52] for robust document layout parsing. We set the threshold of gradient _𝑔_ as 0 _._ 6, and more details are provided in the appendix of our technical report [57]. Our source code, prompts, and detailed configurations are available at github.com/sam234990/BookRAG.

## **6.2 Overall results**

In this section, we present a comprehensive evaluation of BookRAG, analyzing its complex QA performance, retrieval effectiveness, and query efficiency compared to state-of-the-art baselines.

• **QA Performance of BookRAG** . We compare the QA performance of BookRAG against three categories of baselines, as shown in Table 5. The results indicate that BookRAG achieves state-of-the-art performance across all datasets, substantially outperforming the top-performing baseline by 18.0% in Exact Match on M3DocVQA. Layout + Vanilla consistently outperforms Vanilla RAG, confirming that layout parsing preserves essential structural information for better retrieval. Besides, the suboptimal results of Tree-Traverse and GraphRanker highlight the limitations of relying solely on hierarchical navigation or graph-based reasoning, which

**Table 5: Performance comparison of different methods across various datasets for solving complex document QA tasks. The best and second-best results are marked in bold and underlined, respectively.**

|Baseline Type|Method<br>MMLongB|ench<br>M3DocVQA<br>Qa|sper|
|---|---|---|---|
||(Exact Match)|(F1-score)<br>(Exact Match)<br>(F1-score)<br>(Accuracy)|(F1-score)|
||BM25<br>18.3|20.2<br>34.6<br>37.8<br>38.1|42.5|
|Conventional RAG|Vanilla RAG<br>16.5<br>|18.0<br>36.5<br>40.2<br>40.6|44.4|
||Layout + Vanilla<br>18.1|19.8<br>36.9<br>40.2<br>40.7|44.6|
||RAPTOR<br>21.3|21.8<br>34.3<br>37.3<br>39.4|44.1|
|Graph-based RAG|GraphRAG-Local<br>7.7|8.5<br>23.7<br>25.6<br>35.9|39.2|
||GraphRAG-Global<br>5.3|5.6<br>20.2<br>22.0<br>24.0|24.1|
||MM-Vanilla<br>6.8|8.4<br>25.1<br>27.7<br>27.9|29.3|
|Lt td RA|G<br>Tree-Traverse<br>12.7|14.4<br>33.3<br>36.2<br>27.3|32.1|
|ayou segmene|<br>GraphRanker<br>21.2|22.7<br>43.0<br>47.8<br>32.9|37.6|
||DocETL<br>27.5|28.6<br>40.9<br>43.3<br>42.3|50.4|
|**Our proposed**|**BookRAG**<br>**43.8**|**44.9**<br>**61.0**<br>**66.2**<br>**55.2**|**61.1**|
|n miss cross-sectional|context or drift into irrelevant scopes.|BM25<br>Vanilla RAG<br>Layo|ut + Vanilla|
|ontrast, BookRAG’s su|periority stems from the synergy of its|RAPTOR<br>GraphRAG-Local<br>Graph|RAG-Global|
|fied Tree-Graph BookI|i  ndex and Agent-based Planning. By ef-|MM-Vanilla<br>Tree-Traverse<br>Gra|phRanker|
|ively classifying queri  i  l<br>BookRAG overcomes l<br>l|es and configuring optimal workflows,<br>imitations of context fragmentation and<br>l|DocETL<br>BookRAG<br><sup>5</sup><br>||
|ic query workflow wit<br>ence retrieval and acc|l hin existing baselines, ensuring precise<br>urate generation.|10<sup>4</sup><br>10<br>**e (s)**<br>10<sup>7</sup><br>10<sup>8</sup><br>**n (M)**||
|**le 6: Retrieval reca**<br>**hods. The best and **<br>**d and underlined, re**|**ll comparison among layout-based**<br> **second-best results are marked in**<br>**spectively.**|Query Time<br>10<sup>2</sup><br>10<sup>3</sup><br>**tim**<br> <br>10<sup>5</sup><br>10<sup>6</sup><br>**toke**<br>(a) MMLongBench|Token cost|
|ethod<br>MM|LongBench<br>M3DocVQA<br>Qasper|10<sup>5</sup><br>**)**<br><br>**)**||
|ayout + Vanilla|26.3<br>33.8<br>33.5|10<sup>4</sup><br>**e (s**<br>10<sup>7</sup><br>**n (M**||
|M-Vanilla|7.5<br>19.7<br>14.9|**tim**<br>10<sup>6</sup><br>**ke**||
|ree-Traverse<br>raphRanker|11.2<br>19.5<br>14.5<br>26.4<br>44.5<br>28.6|Query Time<br>10<sup>3</sup><br> <br>10<sup>5</sup><br>**to**<br>|Token cost|
|**ookRAG**|**57.6**<br>**71.2**<br>**63.5**|(b) M3DocVQA||
|**Retrieval performa**<br>al design, we evaluate<br>r layout-based baseline<br>erimental results demo<br>ecall across all dataset<br>i|**nce of BookRAG.**To validate our re-<br>the retrieval recall of BookRAG against<br>s on the ground-truth layout blocks. The<br>nstrate that BookRAG achieves the high-<br>s, notably reaching 71.2% on M3DocVQA<br>i|Query Time<br>10<sup>3</sup><br>10<sup>4</sup><br>**time (s)**<br> <br>10<sup>6</sup><br>10<sup>7</sup><br>**token (M)**<br>(c) Qasper|Token cost|

often miss cross-sectional context or drift into irrelevant scopes. In contrast, BookRAG’s superiority stems from the synergy of its unified Tree-Graph BookIndex and Agent-based Planning. By effectively classifying queries and configuring optimal workflows, our BookRAG overcomes limitations of context fragmentation and static query workflow within existing baselines, ensuring precise evidence retrieval and accurate generation.

**Table 6: Retrieval recall comparison among layout-based methods. The best and second-best results are marked in bold and underlined, respectively.**

|Method|MMLongBench|M3DocVQA|Qasper|
|---|---|---|---|
|Layout + Vanilla|26.3|33.8|33.5|
|MM-Vanilla|7.5|19.7|14.9|
|Tree-Traverse|11.2|19.5|14.5|
|GraphRanker|26.4|44.5|28.6|
|**BookRAG**|**57.6**|**71.2**|**63.5**|

• **Retrieval performance of BookRAG.** To validate our retrieval design, we evaluate the retrieval recall of BookRAG against other layout-based baselines on the ground-truth layout blocks. The experimental results demonstrate that BookRAG achieves the highest recall across all datasets, notably reaching 71.2% on M3DocVQA and significantly outperforming the next best baseline (GraphRanker, max 44.5%). This performance advantage stems from our IFT-inspired **Selector** → **Reasoner** workflow: the Agent-based Planning first classifies the query, enabling the Selector to narrow the search to a precise _information patch_ , followed by the Reasoner’s analysis. Crucially, after the Skyline_Ranker process, the average number of retained nodes is 9.87, 6.86, and 8.6 across the three datasets, which is comparable to the standard top- _𝑘_ ( _𝑘_ = 10) setting, ensuring high-quality retrieval without inflating the candidate size.

**Figure 5: Comparison of query efficiency.**

RAG approaches generally exhibit lower latency and token usage due to the absence of VLM processing for images, BookRAG maintains a balanced efficiency among multi-modal methods. In terms of token usage, BookRAG reduces consumption by an order of magnitude compared to the strongest baseline, DocETL. Notably, on the MMLongBench dataset, DocETL consumes over 53 million tokens, whereas BookRAG requires less than 5 million. Regarding the query latency, our method also achieves a speedup of up to 2× compared to DocETL.

• **Efficiency of BookRAG.** We further evaluate the efficiency in terms of query time and token consumption, as illustrated in Figure 5. Overall, BookRAG maintains time and token costs comparable to existing Graph-based RAG methods. While purely text-based

BookRAG: A Hierarchical Structure-aware Index-based Approach for Retrieval-Augmented Generation on Complex Documents

## **6.3 Detailed Analysis**

In this section, we provide a more in-depth examination of our BookRAG. We first conduct an ablation study to validate the contribution of each component, followed by an experiment on the impact of gradient-based ER and QA performance across different query types. Furthermore, we perform a comprehensive error analysis, compare the effectiveness of our entity resolution method, and present a case study.

• **Ablation study.** To evaluate the contribution of each core component in BookRAG, we design several variants by removing specific components:

- w/o Gradient ER: Replaces the gradient-based entity resolution with a Basic ER by merging the same-name entities.

- w/o Planning: Removes the Agent-based Planning, defaulting to a static, standard workflow for all queries.

- w/o Selector: Removes the Selector operators, forcing Reasoners to score all candidate nodes.

- w/o Graph_Reasoning: Removes the Graph_Reasoning operator. Consequently, the Skyline_Ranker is also disabled as scoring becomes single-dimensional.

- w/o Text_Reasoning: Removes the Text_Reasoning operator. Similarly, the Skyline_Ranker is disabled, relying solely on graph-based scores.

**Table 7: Comparing the QA performance of different variants of BookRAG. EM and F1 denote Exact Match and F1-score, respectively.**

|Method variants|MMLo|ngBench|Qaspe|r|
|---|---|---|---|---|
||EM|F1|Accuracy|F1|
|BookRAG (Full)|43.8|44.9|55.2|61.1|
|w/o gradient ER|40.1|42.8|48.9|57.3|
|w/o Planning|30.8|33.2|40.9|48.5|
|w/oSelector|42.5|43.1|52.5|59.1|
|w/oGraph_Reasoning|39.8|41.5|51.4|58.4|
|w/oText_Reasoning|39.0|40.3|47.2|52.5|

<!-- Start of picture text -->
Basic Gradient-based ER<br>1 . 5 1327 3.6E-3 14.8 169 1 . 5 531 5.4e-3 15.0 106<br>1 1<br>0 . 5 0 . 5<br>(a) MMLongBench (b) Qasper<br># Entity Density Diameter # CC # Entity Density Diameter # CC<br>Ratio<br><!-- End of picture text -->

**Figure 6: Comparison of graph statistics. Values are normalized to the Basic setting (Baseline=1.0). Absolute values for Basic are annotated. Note that density values are abbreviated (e.g., 3.6E-3 denotes** 3 _._ 6 × 10<sup>−3</sup> **).**

of our Gradient-based ER against a Basic KG construction. The Basic setting employs simple exact name matching for entity merging, which is standard practice in many graph-based methods. Figure 6 presents the comparative results, normalizing the metrics (Entity count, Density, Diameter of the Largest Connected Component, and Number of Connected Components) against the Basic baseline. The results demonstrate that our Gradient-based ER significantly optimizes KG. Specifically, it reduces the number of entities (by 12%) while substantially boosting graph density (by over 20% across datasets). This structural shift indicates that our ER module effectively identifies the same conceptual entities that possess different names. Consequently, the resulting graphs are more compact and cohesive, as evidenced by the reduced diameter and fewer connected components, which mitigates graph fragmentation and facilitates better connectivity for graph reasoning.

<!-- Start of picture text -->
EM / Accuracy F1-score<br>80 80<br>50 50<br>20 20<br>Single Multi Global Single Multi Global<br>(a) MMLongBench (b) Qasper<br>Score Score<br><!-- End of picture text -->

The first variant evaluates the impact of KG quality on retrieval performance. The second and third variants assess the necessity of our Agent-based Planning and IFT-inspired selection mechanism, respectively. Finally, the last two variants validate the effectiveness of our multi-dimensional reasoning and dynamic Skyline filtering strategy. As shown in Table 7, the performance degradation across all variants confirms the essential role of each module in BookRAG. Specifically, the performance drop in the _w/o Gradient ER_ variant highlights the critical role of a high-quality, connectivity-rich KG in supporting effective reasoning. Removing the _Planning_ mechanism results in the most significant performance loss, confirming that a static workflow is insufficient for handling diverse types of queries. The _w/o Selector_ variant, while maintaining competitive accuracy, incurs a prohibitive computational cost ( _>_ 2× tokens on Qasper), validating the efficiency of our IFT-inspired "narrow-then-reason" strategy.

- **Impact of Gradient-based Entity Resolution.** To evaluate

- the quality of our constructed KG, we compare the graph statistics

**Figure 7: QA performance breakdown by different query types (Single-hop, Multi-hop, and Global). The blue bars represent Exact Match (EM) for MMLongBench and Accuracy for Qasper, while the red bars represent the F1-score.**

• **QA performance under different query types.** Figure 7 breaks down the performance of BookRAG across Single-hop, Multihop, and Global aggregation query types. We observe that Multihop queries generally present a greater challenge compared to Single-hop ones, resulting in a slight performance decrease. This trend reflects the inherent difficulty of retrieving and reasoning over disjoint pieces of evidence. It further validates our agent-based planning strategy, which handles different query types separately.

• **Error Response analysis.** To diagnose the performance bottlenecks of BookRAG, we conduct a fine-grained error analysis on 200 sampled queries from each dataset, tracing the error propagation as shown in Figure 9. We categorize failures into four types: PDF Parsing, Plan, Retrieval, and Generation errors. The results

BookRAG response of different query types

**Single-hop Case from Qasper** _Question:_ What is the reward model for the reinforcement learning approach? _Human-written answer:_ Reward 1 for successfully completing the task, with a discount by the number of turns, and reward 0 when fail. _Evidence:_ We defined the reward as being 1 for successfully completing the task, and 0 otherwise. A discount of 0 _._ 95 </>

**Agent-based Planning:** This is a single-hop query. Here is the Select operator: Extract={"entity_name": "reinforcement learning (rl)", "entity_type":"METHOD_OR_TECHNIQUE"}

**Process:** The Select_by_Entity operator identifies relevant sub-trees (e.g., “Introduction”, “Related work”), pruning the reasoning space from 134 to 24 nodes. Subsequent Graph_Reasoning, Text_Reasoning, and Skyline_Ranker operate on this focused scope to retrieve 8 nodes for the final response. **Output** : The reward model for the reinforcement learning approach is based on a **binary reward system that evaluates the success or failure of dialog interactions.** </> 1 for successfully completing a task. </> 0 for failing </> using a **discount factor of 0.95** </>

### **Multi-hop Case from Qasper**

_Question:_ What is the difference in performance between the interpretable system (e.g., vectors and cosine distance) and LSTM with ELMo system? _Human-written answer:_ Accuracy of best interpretible system was 0.3945 while accuracy of LSTM-ELMo net was 0.6818. _Evidence 1:_ The experimental results are presented in Table 1. Diacritic swapping showed a remarkably poor performance </> _Evidence 2:_ Test results for all the methods used. The loss measure is cross-entropy </>

**Agent-based Planning:** This is a multi-hop query. Here is the Decompose operator:

Sub_question 1: "What is the performance metric of the interpretable system (e.g., vectors and cosine distance)?" Sub_question 2: "What is the performance metric of the LSTM with ELMo system?"

**Process:** BookRAG applies the single-hop workflow for each sub-question and generates the partial answers as follows: Answer 1: "Summary:\n- Performance Metric: Accuracy (0.3945) and </>" Answer 2: "The performance metric of the LSTM with ELMo system (LSTM-ELMo net) is as follows:\n Accuracy: 0.6818 </>" **Output** : The interpretable system (using vector distance and cosine distance) **has an accuracy of 0.3945** , while the LSTM with ELMo system **has an accuracy of 0.6818** . The difference in accuracy between the two systems is 0.6818 - 0.3945 = 0.2873. </>

### **Global Aggregation Case from MMLongBench**

_Question:_ How many charts are shown in the first 10 pages of the document? _Human-written answer:_ 5

**Agent-based Planning:** This is a global query. Here are filter operators:

1. Filter_Range={"filter_type": page, "filter_range":"1-10"} 2. Filter_Modal={"filter_type": image}

**Process:** Applying filter operators retrieves images nodes from pages [3 _,_ 5 _,_ 6 _,_ 8 _,_ 9]. Map analyzes each image, and Reduce synthesizes the final output. **Output** : Based on my analysis of the document, I found **5 items** that answer the question. </>

**Figure 8: Case study of responses across different query types from MMLongBench and Qasper. CYAN TEXT highlights correct content generated by BookRAG. GRAY TEXT describes the internal process, and </> marks omitted irrelevant parts.**

identify Retrieval Error as the dominant failure mode, followed by Generation Error, reflecting the persistent challenge of locating and synthesizing multimodal evidence. Regarding Plan Error, our qualitative analysis reveals a specific failure pattern: the planner tends to over-decompose detailed single-hop queries into unnecessary multi-hop sub-tasks. This fragmentation leads to disjointed retrieval paths, effectively preventing the model from synthesizing a cohesive final answer from the scattered sub-responses.

• **Case study.** Figure 8 illustrates BookRAG’s answering workflow across Single-hop, Multi-hop, and Global queries. The results demonstrate that by leveraging specific operators (Select, Decompose, and Filter), BookRAG effectively prunes search spaces. For example, in the Single-hop case, the reasoning space is significantly reduced from 134 to 24 nodes. This capability allows the system to efficiently isolate relevant evidence from noise, ensuring precise answer generation.

<!-- Start of picture text -->
(a) MMLongBench (b) Qasper<br><!-- End of picture text -->

**Figure 9: Error analysis on 200 sampled queries from MMLongBench and Qasper datasets.**

## **7 Conclusion**

In this paper, we propose BookRAG, a novel method built upon Book Index, a document-native, structured Tree-Graph index specifically designed to capture the intricate relations of structural documents. By employing an agent-based method to dynamically configure

BookRAG: A Hierarchical Structure-aware Index-based Approach for Retrieval-Augmented Generation on Complex Documents

retrieval and reasoning operators, our approach achieves state-ofthe-art performance on multiple benchmarks, demonstrating significant superiority over existing baselines in both retrieval precision and answer accuracy. In the future, we will explore an integrated document-native database system that supports data formatting, knowledge extraction, and intelligent querying.

<!-- References section omitted (277 lines); see original PDF -->
