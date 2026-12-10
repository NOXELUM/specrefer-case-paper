<!-- citekey: wang2026graphskill | year: 2026 | pages: 19 -->
<!-- title: GraphSkill: Documentation-Guided Hierarchical Retrieval-Augmented Coding for Complex Graph Reasoning -->
<!-- authors: Wang, Fali and Weng, Chenglin and Zhang, Xianren and Hong, Siyuan and Liu, Hui and Wang, Suhang -->
<!-- venue: arXiv preprint arXiv:2603.06620 -->

# **GRAPHSKILL: Documentation-Guided Hierarchical Retrieval-Augmented Coding for Complex Graph Reasoning**

Fali Wang<sup>*</sup> Chenglin Weng<sup>*</sup> The Pennsylvania State University The Pennsylvania State University University Park, Pennsylvania, USA University Park, Pennsylvania, USA fqw5095@psu.edu cvw5844@psu.edu

Xianren Zhang

The Pennsylvania State University University Park, Pennsylvania, USA xzz5508@psu.edu

Suhang Wang<sup>†</sup> The Pennsylvania State University University Park, Pennsylvania, USA szw494@psu.edu

Siyuan Hong Hui Liu The Pennsylvania State University Michigan State University University Park, Pennsylvania, USA East Lansing, Michigan, USA sjh6636@psu.edu liuhui7@msu.edu

## **1 Introduction**

## **Abstract**

The growing demand for automated graph algorithm reasoning has attracted increasing attention in the large language model (LLM) community. Recent LLM-based graph reasoning methods typically decouple task descriptions from graph data, generate executable code augmented by retrieval from technical documentation, and refine the code through debugging. However, we identify two key limitations in existing approaches: (i) they treat technical documentation as flat text collections and ignore its hierarchical structure, leading to noisy retrieval that degrades code generation quality; and (ii) their debugging mechanisms focus primarily on runtime errors, yet ignore more critical logical errors. To address them, we propose GRAPHSKILL, an _agentic hierarchical retrieval-augmented coding framework_ that exploits the document hierarchy through top-down traversal and early pruning, together with a _self-debugging coding agent_ that iteratively refines code using automatically generated small-scale test cases. To enable comprehensive evaluation of complex graph reasoning, we introduce a new dataset, ComplexGraph, covering small-scale, large-scale, and composite graph reasoning tasks. Extensive experiments demonstrate that our method achieves higher task accuracy and lower inference cost compared to baselines<sup>1</sup> .

Graph algorithmic reasoning tasks play an important role in many real-world applications, including social network analysis [10], transportation systems [14], and communication networks [25], where solutions rely on the explicit structural and relational properties of graphs. Unlike _graph learning_ methods [21, 37, 44, 46], which learn parameterized mappings from graph data distributions into labels for generalization, _graph reasoning_ focuses on deterministic, algorithmic inference over a given graph instance, typically involving multi-step structured operations such as traversal, search, flow computation, or compositional reasoning. Traditionally, these tasks depend on manually designed graph algorithms, which are costly to develop and difficult to adapt as problem complexity increases.

Recently, large language models (LLMs) have enabled automated graph reasoning [9, 11, 16, 38, 39, 47], achieving substantial performance gains. LLM-based automated graph reasoning aims to replace manually implemented graph algorithms with LLMs that interpret task specifications and generate reasoning procedures (e.g., code or natural language reasoning), thereby solving graph problems automatically and reducing reliance on handcrafted algorithms. LLM-based graph reasoning methods can be broadly categorized into two classes: _text-based_ reasoning methods and _code-based_ reasoning methods. Text-based approaches serialize graph structures into natural language and leverage LLMs’ strengths in instruction following and multi-step textual reasoning through advanced prompting strategies, achieving competitive performance on small-scale and structurally simple graph tasks [5, 6, 9, 23, 38]. In contrast, codebased graph reasoning methods exploit LLMs’ coding capabilities to generate executable programs and delegate complex structural reasoning to program execution [4, 11, 16, 39, 47]. Many code-based approaches further incorporate retrieval augmentation to compensate for limited or unreliable algorithmic knowledge in LLMs: they retrieve task-relevant algorithmic knowledge from external technical documentation (such as graph library APIs or algorithm textbooks) using flattened vector-based retrieval methods (e.g., TF-IDF [30]) and use the retrieved content to guide code generation [16, 47].

## **CCS Concepts**

• **Computing methodologies** → **Natural language generation** .

## **Keywords**

Graph Reasoning, LLM, Retrieval-Augmented Generation

#### **ACM Reference Format:**

Fali Wang, Chenglin Weng, Xianren Zhang, Siyuan Hong, Hui Liu, and Suhang Wang. 2026. GRAPHSKILL: Documentation-Guided Hierarchical RetrievalAugmented Coding for Complex Graph Reasoning. In _._ ACM, New York, NY, USA, 19 pages. https://doi.org/XXXXXXX.XXXXXXX

*Both authors contributed equally to this research.

> †Corresponding author.

Despite their promise, existing graph reasoning methods remain insufficient for handling complex graph reasoning tasks. On the one hand, for _structurally complex_ large graphs, text-based reasoning methods face a major bottleneck due to context window limitations, as serializing graph structures into prompts can quickly exceed

1The code is available at https://github.com/FairyFali/GraphSkill.

_Conference’26, X, X, XXX_ 2026. ACM ISBN 978-x-xxxx-xxxx-x/YYYY/MM https://doi.org/XXXXXXX.XXXXXXX

**Table 1: Code-Based Graph Reasoning Comparison (Ret.: retrieval; Hi.: hierarchical; Non-human: no human involvement).**

|**Method**|**Coding**|**Runtime**<br>**Debug**|**Logic**<br>**Debug**|**Ret.**|**Hi.**|**Non-**<br>**Human**|
|---|---|---|---|---|---|---|
|GCODER[2025]|✓|||✓||✓|
|GRAPHTOOL-INST. [2025b]|✓|||||✓|
|GRAPHTEAM[2025]|✓|✓||✓||✓|
|CODEGRAPH[2024]|✓||||||
|PIE [2025]|✓|✓|✓||||
|OURS|✓|✓|✓|✓|✓|✓|

LLM context limits (e.g., a fully connected graph with approximately 180 nodes already surpasses the 160k-token context window of DeepSeek-V3 [17]). Even when large graphs fit within the context window, long-horizon reasoning over lengthy graph representations challenges LLMs’ long-context reasoning capabilities. On the other hand, although code-based methods alleviate the context-window bottleneck by offloading structural reasoning to program execution, they face new difficulties on _semantically complex_ composite graph tasks, which place heavier demands on algorithmic knowledge integration and the retrieval module. Such tasks require using multiple classical graph algorithms and introduce problem-level semantic complexity (e.g., identifying strongly connected components before computing shortest paths under latency constraints in communication networks). While these composite tasks are more practical, they are also more challenging, as they require stronger algorithmic understanding and more accurate retrieval of sufficient task-relevant documents to guide code synthesis.

As the scalability of code-based methods for complex graph reasoning under both structural and semantic complexity, we focus on this paradigm. Tab. 1 summarizes representative code-based methods and highlights two fundamental limitations of existing non-humaninvolved retrieval-based approaches. **First, existing retrieval is brittle under semantic complexity and ignores documentation hierarchy.** For _semantically complex_ composite graph tasks, solving a query often requires retrieving multiple complementary algorithmic documents, placing high demands on semantic retrieval. Most RAGstyle retrievers treat documentation as a flat corpus and rank top- _𝑘_ documents by shallow similarity, which frequently misses compositional intent, leading to low recall at small _𝑘_ and heavy noise at large _𝑘_ . Flat agentic retrieval can improve relevance via LLM screening, but it is costly and slow at scale. In contrast, technical documentation is inherently hierarchical, with coarse grouping at higher levels and precise algorithmic/API details at lower levels, making it well-suited for efficient agentic navigation. Our agentic hierarchical retrieval exploits this structure via top-down traversal and early pruning, achieving coarse-to-fine disambiguation with fewer LLM calls. It improves retrieval F1 from ∼ 28% to 79% and reduces per-task search time from 23 _._ 3s to 9 _._ 1s compared to flat agent retrieval (Fig. 4). **Second, existing methods lack systematic code debugging.** Most approaches, such as GraphTool-Instruction [39] and GCoder [47], rely on oneshot code generation and thus frequently suffer from runtime and logical errors. While GraphTeam [16] introduces compiler-based debugging, it mainly resolves runtime issues. As shown in Fig. 1(a), logical errors account for most failures across models, suggesting that logic-level errors dominate yet remain unaddressed. Motivated by these observations, we pose a novel research question: _How can hierarchical technical documentation be exploited to improve retrieval, and how can LLMs integrate the retrieved knowledge to_

_generate and systematically debug robust code solutions for complex graph reasoning tasks?_

To this end, we propose GRAPHSKILL, a **documentation-guided agentic hierarchical retrieval–augmented coding framework for complex graph reasoning** , consisting of a retrieval agent and a coding agent. To retrieve high-quality documents for complex tasks at low cost, our retrieval agent exploits the hierarchical structure of technical documentation via a _layer-wise agentic retrieval_ algorithm over the document tree. Starting from the root nodes, the retrieval agent traverses the document tree in a top-down manner, retaining only task-relevant nodes and pruning irrelevant branches at higher levels. It then iteratively descends to lower-level nodes until reaching the leaf-level algorithmic entries. The resulting task-relevant entries are then provided to the coding agent as external knowledge. Guided by the retrieved documents, the coding agent integrates a _self-debugging mechanism_ to improve code robustness. Since debugging logical errors typically requires labeled test cases, yet task-specific test cases are rarely available in fully automated settings, the agent autonomously generates small-scale graph test cases with reliable labels. This design leverages the observation that LLMs can solve small graphs reliably when supplied with correct algorithmic guidance (Fig. 1 shows 100% accuracy on graphs with fewer than 10 nodes in our pilot study). The agent then generates candidate code and iteratively debugs and refines it in a code compiler environment until all test cases are passed or the maximum debugging limit is reached. The validated code is finally executed on graph instances to produce final answers. To enable systematic evaluation of complex graph reasoning, we additionally introduce a new dataset, ComplexGraph, capturing both _large-scale structural complexity_ and _problem-level semantic complexity_ , which comprises three variants: ComplexGraph-S (small-scale), ComplexGraph-L (large-scale), and ComplexGraph-C (composite). Experimental results show that text-based reasoning becomes nearly ineffective on our large-scale setting (e.g., DeepSeek-V3 achieves _<_ 15% accuracy), whereas code-based approaches remain effective. Moreover, GRAPHSKILL consistently outperforms retrieval- and debuggingbased coding baselines on composite tasks (e.g., with Qwen-2.5-7B, GRAPHTEAM 56 _._ 7% accuracy vs. OURS 73 _._ 3%), validating the benefits of our hierarchical retrieval and logic-aware self-debugging.

Our **main contributions** are: (i) We identify two key limitations in prior code-based graph reasoning, _flat document retrieval_ and missing _logic-level debugging_ ; (ii) We propose GRAPHSKILL, a documentation-guided agentic framework that unifies hierarchical retrieval with self-debugging code generation for complex graph reasoning; (iii) We introduce a new dataset, ComplexGraph, for controlled evaluation of complex graph reasoning across increasing complexity, comprising small-scale, large-scale, and composite subsets; and (iv) Extensive experiments on GTools and ComplexGraph show that our method improves retrieval quality and code robustness, achieving state-of-the-art performance while maintaining low inference cost compared to agentic flat retrieval.

## **2 Related Work**

**Benchmarking LLMs on Graph Reasoning** Despite the success of LLMs in natural language processing, their ability to perform graph reasoning tasks, such as cycle detection, remains limited. Early

benchmarks, including GraphQA [9] and NLGraph [38], evaluated LLMs on basic graph reasoning and showed that, while LLMs exhibit preliminary graph reasoning capabilities, their performance falls short of ideal levels. Motivated by these findings, subsequent datasets such as GraphWiz [6], GraphInstruct [23], and LLM4DyG [49] expanded task coverage to more complex and dynamic graph reasoning settings. However, existing benchmarks remain limited to small-scale graphs and classic graph algorithmic tasks, and do not evaluate large-scale beyond the context window and composite graph reasoning. To address this gap, we introduce a new dataset, covering small- and large-scale and composite graph reasoning tasks. **LLM-based Graph Reasoning Methods.** Recent work has sought to improve LLMs’ limited performance on graph reasoning tasks, which can be broadly categorized into _text-based_ and _code-based_ paradigms. Text-based methods perform natural language reasoning over text-serialized graph structures using prompting strategies such as chain-of-thought and self-consistency, as studied in Talk-like-aGraph [9] and NLGraph [38], with further enhancement through instruction tuning in GraphWiz [6] and GraphInstruct [23]. Codebased approaches generate and execute graph algorithm code, including CodeGraph [4], and GraphTeam [16]. However, these methods remain limited by context-window constraints and, more critically, by the lack of logic-level debugging. To address these issues, we propose a self-debugging coding framework that produces robust executable programs by leveraging self-generated test cases and iterative, feedback-driven refinement. Appendix A.6.1 for more details. **RAG for Code-based Graph Reasoning** Code-based methods have shown state-of-the-art performance in LLM-based graph reasoning, but approaches that rely solely on LLMs often lack explicit graph algorithm expertise, limiting code quality. Recent retrieval-augmented generation (RAG) approaches retrieve graph knowledge from technical documentation such as NetworkX [12]. For example, methods such as GraphTeam [16] and GCoder [47] treat documentation as a flat corpus and apply semantic similarity–based retrieval. Yet, these methods overlook the inherent hierarchical structure of technical documentation. In contrast, our approach performs agentic hierarchical retrieval over tree-structured documentation through a layer-wise agentic retrieval framework, enabling more effective and efficient retrieval. More detailed related work is discussed in Appendix A.6.2.

## **3 Preliminary**

In this section, we first characterize the technical documentation structure to motivate our agentic retrieval design, then conduct pilot tests on code-based error distributions and the feasibility of selfgenerated test cases, and finally formalize the problem definition.

## **3.1 Technical Documentation**

Technical documentation comprises structured resources written for technical users, describing reusable functions, APIs, and usage guidelines to support efficient software development. Representative examples include NumPy [13], PyTorch [26], and NetworkX [12]. Such documentation is typically organized in a hierarchical directory structure, arranging concepts, modules, and interfaces from coarse to fine granularity, which supports systematic navigation, improves retrieval efficiency, and reduces comprehension overhead. In coding

<!-- Start of picture text -->
100 9.7% 3.2% 6.5% 100 Models<br>19.4% DeepSeek-V3<br>80 32.3% 80 LLaMA-70B<br>Qwen-7B<br>60 60 Subsets<br>Small-scale (S)<br>40 90.3% 77.4% 40 Composite (C)<br>61.3%<br>20 20<br>0<br>0<br>DeepSeek-V3 LLaMA-70B Qwen-7B 2-5 5-10 10-20 20-200 >200<br>Pass Logic Errors Runtime Errors Graph Size<br>(a) (b)<br>Percentage (%) Accuracy (%)<br><!-- End of picture text -->

**Figure 1: (a) Error distribution across various LLMs. (b) Text-based reasoning accuracy (%) across graph scales on ComplexGraph using different LLMs.**

workflows, technical documentation serves as an authoritative reference by specifying function semantics, input–output constraints, and usage examples, thereby improving implementation correctness and reliability. For graph reasoning tasks, the NetworkX [12] provides rich algorithmic interfaces that facilitate robust LLM-generated code. We formalize technical documentation as a tree structure in Sec. 4.1.

## **3.2 Pilot Experiments**

**Error Distribution** . Fig. 1(a) reports the distribution of _directly passed_ cases, _logical errors_ , and _runtime errors_ for zero-shot code generation on ComplexGraph (detailed in Sec. A.3). We define the pass rate as the fraction of cases in which the generated program passes the test suite; logical errors as cases that execute successfully but produce outputs that differ from the ground-truth answers; and the remaining cases as runtime errors. We observe that for the strongest model, DeepSeek-V3.2 [17], all generated codes execute successfully, and all failures are due to logical errors, indicating that logic-level mistakes dominate. For weaker models (LLaMA3.3-70B [8] and Qwen-2.5-7B [1]), fewer than 7% of cases exhibit runtime errors, while most failures are logical errors (19 _._ 4% and 32 _._ 3%, respectively). Notably, logical errors are counted only when execution succeeds, suggesting that their true prevalence may be higher. Overall, _logical errors account for the majority of code failures, motivating the need for a logic-aware debugging mechanism_ . **Feasibility of LLM-Generated Test Labels** . To design an automated _self-debugging_ module tailored to LLM-based graph reasoning, we propose using LLMs to self-generate labeled test cases for logic-level verification and correction. To assess feasibility, we conduct a pilot study evaluating text-based reasoning on randomly generated graphs. Specifically, given a graph task, a graph instance (edge list), and input arguments, we prompt the LLM to directly output the answer via textual reasoning (prompts in Appendix A.1). Results on the small-scale and composite subsets of ComplexGraph, grouped by graph size, are reported in Fig. 1 (b). We observe that (i) on noncomposite tasks with fewer than 10 nodes, all three model scales (7B to 671B) achieve 100% accuracy. On composite tasks, the two larger models also reach 100% accuracy on graphs with fewer than 5 nodes, and even the 7B model achieves 66 _._ 7%. These results suggest that LLMs can reliably label small-scale test cases, supporting automated test-case generation for self-debugging. (ii) As graph size grows, text-based reasoning degrades sharply: for graphs with more than

<!-- Start of picture text -->
Retrieval Technical Test<br>Coding Documentation Cases Root node<br>Execution Task Selection<br>1. retrieve 2.1 pre-set Description Retrieval docs<br>Task  retrieval doc Acc == 100%? Retrieval Agent<br> Description N Program<br>Retrieval   Coding   feedback Y Environment ① ② ③<br>  Agent   Agent  Bipartite Advanced Interface shortest_path()<br>2.2 code 2.4 refine Hierarchy Shortest Paths all_shortest_paths()<br>Executable  2.3 debug Shortest Paths Dense Graphs shortest_path_length()<br>Code Simple Paths A* Algorithm astar_path()<br>Traversal<br>GraphInstances 3. execute EnvironmentProgram Answer Depth First Search Page floyd_warshall()<br>First level Secondary Third-level<br>…<br>… …<br><!-- End of picture text -->

**Figure 2: Overview of the Agentic Hierarchical RetrievalAugmented Self-debugging Coding Framework.**

**Figure 3: The hierarchical retrieval agent workflow.**

200 nodes, accuracy drops to 57%, 27 _._ 2%, and 16 _._ 1% across the three models on the small-scale subset and 0 on the composite subset. This reflects textual reasoning’s limitations under long serialized inputs and long-horizon structural reasoning for large-scale graphs, motivating delegating complex reasoning to executable code.

agentic retrieval with compiler-driven self-debugging code generation, GRAPHSKILL better supports large-scale graph reasoning than text-based reasoning, and improves composite graph reasoning compared to naive one-shot coding with flat retrieval.

## **4.1 Hierarchical Retrieval Agent**

## **3.3 Problem Definition**

**Definition 1** (Retrieval-augmented Graph Reasoning by Coding) **.** Given a task description _𝑞_ , the input consists of a set of graph instances G = { _𝐺_ } _,_ |G| ≥ 1, where each graph _𝐺_ = ( _𝑉, 𝐸_ ) has nodes _𝑉_ = { _𝑣𝑖_ } and edges _𝐸_ = { _𝑒𝑖𝑗_ } with _𝑒𝑖𝑗_ = ( _𝑣𝑖, 𝑣 𝑗,𝑤_ ), and _𝑤_ is the weight only for weighted graphs. An LLM denoted by _𝑓𝜃_ is provided with a technical document collection D = { _𝑑𝑖_ } and an executable environment E. The objective is to retrieve a task-relevant subset D _𝑞_ ⊆D and then augment the LLM to generate executable code _𝑐_ = _𝑓𝜃_ ( _𝑞,_ D _𝑞_ ). The code _𝑐_ is executed on graph _𝐺_ in environment E to produce the answer (output) _𝑎_ = E( _𝑐,𝐺_ ) _,𝐺_ ∈G _._

## **4 Proposed Framework - GRAPHSKILL**

We propose GRAPHSKILL, a technical documentation-guided agentic hierarchical retrieval–augmented self-debugging coding framework for complex graph reasoning. The framework consists of a retrieval agent and a coding agent (Fig. 2). Specifically, given a graph reasoning task, the retrieval agent traverses tree-structured technical documentation to identify task-relevant algorithmic entries. Importantly, for semantically complex composite tasks, the retrieval agent can return a set of accurate and less-noisy complementary functions spanning multiple subalgorithms (e.g., strongly connected components and shortest paths), enabling the coding agent to compose them into a code solution. To mitigate runtime and logical errors in code generation, we equip the coding agent with a self-debugging mechanism. It first autonomously generates labeled test cases, then produces an initial implementation, and iteratively refines the code through interaction with a compiler environment until all test cases pass or a maximum debugging budget is reached. This feedback loop is particularly critical for composite tasks, where the increased complexity often prevents one-shot code generation from being correct. Finally, the validated code is executed on the target graph instances to produce the final answers. By integrating documentation-guided

Prior RAG methods typically treat technical documentation as a flat text corpus and retrieve the top- _𝑘_ documents via vector similarity such as TF-IDF. Such retrieval often relies on keywords or shallow semantic similarity, making it difficult to capture deeper task relevance; as a result, truly critical entries may not appear among the highest-ranked results. To improve recall, they often increase _𝑘_ , which introduces substantial retrieval noise and increases downstream generation cost. A straightforward alternative is to employ an LLM-based agent to filter documents using the LLM’s stronger semantic understanding, but performing document-by-document matching over large corpora incurs high LLM cost and inference latency. To address these issues, we propose a **hierarchical retrieval agent** , as shown in Fig. 3, that performs top-down traversal over treestructured technical documentation, combining task-level semantic understanding with structured navigation. By pruning irrelevant branches early at higher levels, the agent identifies task-relevant entries with only a few LLM queries, enabling cost-efficient retrieval. **Tree-Structured Technical Documentation** We model the technical documentation D as a document tree T = (V _,_ E _,_ S) with maximum depth _𝐿_ . The tree is rooted at a virtual root node _𝑣_<sup>(0)</sup> and expands level by level into _𝐿_ hierarchical layers. The _𝑙_ th layer ( _𝑙_ ∈{0 _, . . . , 𝐿_ }) consists of a set of nodes V<sup>(</sup><sup>_𝑙_)</sup> = { _𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup> }, where layer 0 is a virtual root containing a single node. Each non-leaf node _𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup> is connected to its children in the next layer via edges ( _𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup><sup>_, 𝑣_</sup> _𝑗_<sup>(</sup><sup>_𝑙_+1)</sup> ) ∈E, which represent hyperlinks from the parent node web page to the child node web pages, while leaf nodes correspond to concrete document entries. Each node _𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup> can be a chapter, subsection, or individual article, and is associated with textual content _𝑠𝑖_<sup>(</sup><sup>_𝑙_)</sup> ∈S that may include a chapter description or a function specification (e.g., input– output parameters, and usage examples). This formulation captures the hierarchical structure of technical documentation and provides a coarse-to-fine abstraction that supports structured navigation. **Layer-wise Agentic Retrieval Algorithm** Building on the hierarchical document tree T , we introduce a _Layer-wise Agentic Retrieval_

algorithm, whose overall procedure is summarized in Algo. 1 in Appendix. The core idea is to integrate agent-driven semantic relevance assessment with structured, level-wise traversal of the document hierarchy. Concretely, the retrieval agent R starts from the root node _𝑣_<sup>(0)</sup> (initialize the selected node set D _𝑞_ , Algo. 1, Line 1) and examines its first-layer child nodes V<sup>(1)</sup> . Let C = V<sup>(1)</sup> denote the candidate node set at the current layer. For each node _𝑣𝑖_<sup>(1)</sup> ∈C, the agent evaluates its relevance to the task description _𝑞_ based on the node’s semantics _𝑠𝑖_<sup>(1)</sup> . This relevance filtering operation is formalized as D _𝑞_ = R.select_relevant( _𝑞,_ C) (1) = { _𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup> | R _._ is_relevant( _𝑞,𝑠𝑖_<sup>(</sup><sup>_𝑙_)</sup> ) = Yes _, 𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup> ∈C }

where D _𝑞_ is updated to the set of nodes judged relevant at the current layer. The judgement prompt is shown in Appendix A.1. The algorithm proceeds in a layer-wise manner. At a middle layer _𝑙_ + 1, given the current selected set D _𝑞_ ⊆V<sup>(</sup><sup>_𝑙_)</sup> , the agent collects current-layer candidate child node set

<!-- Start of picture text -->
C = { 𝑣𝑗 ( 𝑙 +1) | 𝑣𝑖 ( 𝑙 ) ∈D 𝑞, ( 𝑣𝑖 ( 𝑙 ) , 𝑣𝑗 ( 𝑙 +1) ) ∈E} . (2)<br><!-- End of picture text -->

The agent then applies the same relevance selection operation in Eq. (1) to C, yielding a new selected set D _𝑞_ ⊆V<sup>(</sup><sup>_𝑙_+1)</sup> at the current layer. This procedure is repeated iteratively for layers _𝑙_ = 0 through _𝐿_ − 1, until the traversal reaches the leaf level (Algo. Lines 2-5). After the termination, the nodes remaining in D _𝑞_ correspond to leaf nodes and thus form a set of selected technical documents. Finally, for precise selection, the retrieval agent performs a global filtering step over these candidates:

<!-- Start of picture text -->
D 𝑞 = R.global_filter( 𝑞,  D 𝑞 ) , (3)<br><!-- End of picture text -->

producing the final retrieved doc subset D _𝑞_ (Algo. Line 6). The global filtering prompt is in Appendix A.1. Compared to static retrieval based on flattened semantic similarity, our approach employs agent-driven relevance assessment to align task semantics with both directory nodes and document entries, improving retrieval quality while avoiding excessive cost and latency by reducing the search space and pruning irrelevant branches at higher levels.

## **4.2 Coding Agent with Self-Debugging**

Given the task-relevant document subset D _𝑞_ , we employ a Coding Agent C to synthesize executable code for solving the graph reasoning task. As shown by the green arrows in Fig. 2, the pipeline consists of four stages: test case generation, code generation, debugging, and code refinement. The latter two stages are performed iteratively. The entire process is supported by an external executable environment E, which enables program execution and the acquisition of feedback. Owing to the inherent complexity of certain tasks (e.g., composite tasks), the initially generated code may exhibit logical errors. To mitigate this, we introduce a _self-debugging mechanism_ in which the Coding Agent self-constructs a set of small-scale test cases with their labels, and then iteratively refines the code by validating it against these test cases until all tests pass or the debugging budget is exhausted. We describe each stage in detail below.

**Test Case Generation** Given the task description _𝑞_ and the retrieved documents D _𝑞_ , the Coding Agent exploits its reasoning capability to generate a set of small-scale graph instances (e.g., graphs with three nodes) and their corresponding labels. This design is motivated by the observation that the agent can reliably produce

correct solutions on small graphs via textual reasoning (recall in Fig.1). Formally, this step is defined as

<!-- Start of picture text -->
(Gtest ,  Atest ) = C.generate_test_cases( 𝑞 ) , (4)<br><!-- End of picture text -->

where Gtest = { _𝑔𝑖_ } is the test graphs and Atest = { _𝑎𝑖_ } is the labels. **Code Generation** The Coding Agent generates an initial version of executable code _𝑐_ conditioned on the task _𝑞_ and the retrieved documents D _𝑞_ :

<!-- Start of picture text -->
𝑐 = C.generate_code( 𝑞,  D 𝑞 ) . (5)<br><!-- End of picture text -->

**Debugging and Refinement** To evaluate code correctness, the generated code _𝑐_ is executed in the environment E on the test graphs Gtest, and the resulting outputs are compared against the reference answers Atest. The test accuracy is defined as

<!-- Start of picture text -->
1<br>Acctest = | Gtest | ∑︁ I�E( 𝑐,𝑔𝑖 ) =  𝑎𝑖 � , (6)<br>( 𝑔𝑖 ,𝑎𝑖 ) ∈(Gtest , Atest )<br><!-- End of picture text -->

where I[·] denotes the indicator function. If Acctest = 1 _._ 0, the code _𝑐_ is considered correct on the test cases and is returned as the final solution. Otherwise, the test cases on which the code fails, together with their expected and actual outputs, are aggregated into a feedback signal _𝐹_ , which is used by the Coding Agent to refine the code:

<!-- Start of picture text -->
𝑐 ← C.refine_code( 𝑞,  D 𝑞,𝑐, 𝐹 ) . (7)<br><!-- End of picture text -->

The debugging and refinement loop is executed for at most _𝑇_ max iterations. If no code attains perfect test accuracy within this budget, we select the version with the highest Acctest across all iterations as the final output. Detailed prompts are provided in Appendix A.1.

## **4.3 Code Execution on Graph Instances**

Upon obtaining a high-quality executable code _𝑐_ , we execute it in the program execution environment E on the input graph set G = { _𝐺𝑖_ }<sup>_𝑛_</sup> _𝑖_ =1<sup>.</sup> Each graph is processed independently, yielding the outputs

<!-- Start of picture text -->
A = {  𝑎𝑖 | 𝑎𝑖 = E( 𝑐,𝐺𝑖 ) , 𝐺𝑖 ∈G } . (8)<br><!-- End of picture text -->

The generated code operates on graphs of arbitrary scale, constrained only by computing resources rather than LLM context size, thereby supporting both small- and large-scale graph reasoning with correctness ensured via explicit program execution. For simplicity, we omit task parameters from the notation and assume they are implicitly included in each _𝐺𝑖_ , as part of the task specification.

## **5 Experiments**

In this section, we evaluate the proposed framework for graph reasoning on two datasets with varying graph scales and complexity, across various-size LLMs, including comparative experiments, ablations, retrieval analysis, key hyperparameter analysis, and case studies.

## **5.1 Experimental Setup**

**Datasets, Metrics, and LLM Backbones.** We conduct experiments on both GTools [39] (including two subsets: GTools-EL for large graphs and GTools-WL for small graphs) and the proposed ComplexGraph datasets below, using NetworkX [12] as the technical documentation. Accuracy is used as the primary evaluation metric. DeepSeek-V3.2 [17] is consistently employed as the retrieval agent, while the coding agent is selected from DeepSeek-V3.2, LLaMA-3.3-70B [8], and Qwen-2.5-7B [1]. The temperature is fixed at 0 _._ 1 all the time. Additional details are provided in Appendix A.5.

**Table 2: Comparative results on ComplexGraph-S and GTools-WL using various coding agent LLM backbones, evaluated with Accuracy. The best result in each column is bolded (except for CodeGraph and PIE, whose coding processes involve human intervention). The Avg. column reports the mean over all values. Baselines: (i) Text-based Reasoning; (ii) Code-based (No Retrieval, No Debugging); (iii) Code-based (Retrieval, No Debugging); (iv) Code-based (Retrieval + Debugging); and (v) Code-based (Human-involved).**

|||Co|mplexGraph-|S||GTools-WL||**Avg.**|
|---|---|---|---|---|---|---|---|---|
||**Method**|**DeepSeek**|**LLaMA-70B**|**Qwen-7B**|**DeepSeek**|**LLaMA-70B**|**Qwen-7B**||
||ZERO-SHOT|67.3|32.3|20.9|68.0|43.5|40.5|45.4|
||FEW-SHOT|64.6|35.0|16.4|78.5|52.0|45.5|48.7|
|(i)|COT|62.3|32.7|20.9|79.0|45.5|29.5|45.0|
||BAG-COT|66.4|24.6|15.5|69.5|36.0|26.5|39.8|
|ii|ZERO-SHOTCODING|81.8|73.2|45.4|88.0|82.5|50.0|70.1|
|()|FEW-SHOTCODING|83.6|69.1|58.6|90.0|82.5|58.0|73.6|
||TFIDF+CODING|94.1|90.0|45.0|80.0|77.5|57.5|74.0|
|(iii)|SENTBERT+CODING|94.1|80.5|50.0|85.0|75.0|45.0|71.6|
||GRAPHTEAM|82.7|79.1|64.6|85.0|75.0|70.0|76.1|
|(iv)|TFIDF+CODEAGENT|94.6|90.5|76.8|90.0|90.0|70.0|85.3|
||SENTBERT+CODEAGENT|93.7|92.3|87.7|90.0|90.0|70.0|87.3|
||CODEGRAPH|94.6|94.6|85.9|90.0|95.0|80.0|90.0|
|(v)|PIE|94.2|94.6|87.2|84.4|90.0|80.0|88.4|
||OURS|**96.4**|**96.4**|**91.8**|**100.0**|**100.0**|**73.5**|**93.0**|

**Table 3: Comparative results on ComplexGraph-L and GTools-EL using various coding agent LLM backbones, evaluated with the Accuracy metric. Best in each column is bolded except for CodeGraph and PIE. (i)–(v) follow the same statements as above Tab. 2.**

|||Co|mplexGraph-|L||GTools-EL||**Avg.**|
|---|---|---|---|---|---|---|---|---|
||**Method**|**DeepSeek**|**LLaMA-70B**|**Qwen-7B**|**DeepSeek**|**LLaMA-70B**|**Qwen-7B**||
||ZERO-SHOT|12.4|3.8|0.0|78.9|42.2|41.1|29.7|
||FEW-SHOT|13.3|2.4|0.0|83.3|62.8|48.3|35.0|
|(i)|COT|11.9|5.7|0.0|84.4|53.9|46.1|33.7|
||BAG-COT|8.6|3.3|0.0|71.7|33.3|24.4|23.6|
|ii|ZERO-SHOTCODING|85.2|66.2|39.1|93.3|94.4|48.3|71.1|
|()|FEW-SHOTCODING|84.7|44.8|48.1|83.3|91.7|64.4|69.5|
|iii|TFIDF+CODING|94.3|89.5|47.6|80.6|72.2|55.6|73.3|
|()|SENTBERT+CODING|94.3|88.1|70.5|91.7|77.8|36.1|76.4|
||GRAPHTEAM|87.6|81.0|70.5|94.4|75.0|77.8|81.1|
|(iv)|TFIDF+CODEAGENT|94.3|94.3|80.0|83.3|91.7|72.2|85.9|
||SENTBERT+CODEAGENT|**99.1**|**99.1**|97.6|94.4|94.4|83.3|94.7|
||CODEGRAPH|99.1|99.1|90.0|100.0|94.4|67.8|91.7|
|(v)|PIE|97.1|96.7|90.0|94.4|100.0|77.8|92.7|
||OURS|**99.1**|**99.1**|**99.1**|**100.0**|**100.0**|**86.1**|**97.2**|

**Baselines.** Baselines are grouped into five categories. (i) **Pure textbased reasoning** methods include ZERO-SHOT, FEW-SHOT, CHAINOF-THOUGHT (COT), and BUILD-A-GRAPH (BAG-COT) [38]. Code-based methods are further categorized by the use of retrieval and debugging: (ii) **No retrieval or debugging** , including ZEROSHOT CODING, which directly prompts the LLM to generate executable code, and FEW-SHOT CODING, which provides a small number of task-irrelevant example code solutions as in-context demonstrations; (iii) **Retrieval without debugging** , including TFIDF+ CODING and SENTBERT+CODING, which augment ZERO-SHOT CODING with document retrieval using TF-IDF [30] and SentenceBERT [29], respectively, but do not perform iterative code correction. (iv) **Retrieval with debugging** , including GRAPHTEAM [16], which leverages LlamaIndex [18] for flattened semantic retrieval and incorporates runtime debugging. We additionally include TFIDF+ CODEAGENT and SENTBERT+CODEAGENT, which use TF-IDF

and Sentence BERT to retrieve top- _𝑘_ documents from flattened documentation and employ the same coding agent with self-debugging as our method. (v) **Human-involved** baselines include CODEGRAPH [4], which relies on manually selected documents, and PIE [11], which depends on manually provided pseudocodes and labeled test cases for debugging. Baseline details are provided in Appendix A.5.3.

## **5.2 The Proposed ComplexGraph Dataset**

We introduce a new synthetic benchmark, ComplexGraph, for evaluating _complex_ graph reasoning under both _structural_ and _semantic_ complexity. ComplexGraph contains three subsets: smallscale ComplexGraph-S with small graphs (3–200 nodes), largescale ComplexGraph-L with large graphs (5k and 10k nodes) to stress scalability beyond context-window limits, and composite ComplexGraph-C consisting of composite tasks that require composing two or three primitive graph algorithms via sequential,

GRAPHSKILL: Documentation-Guided Hierarchical Retrieval-Augmented Coding for Complex Graph Reasoning

**Table 4: Comparative results on ComplexGraph-C.**

||**Method**|**DeepSeek**|**LLaMA-70B**|**Qwen-7B**|
|---|---|---|---|---|
||ZERO-SHOT|43.3|5.6|4.4|
|i|FEW-SHOT|43.3|4.4|2.2|
|()|COT|42.2|2.2|3.3|
||BAG-COT|55.6|0.0|11.1|
|(ii)|ZERO-SHOTCODING|64.4|56.7|6.7|
||FEW-SHOTCODING|78.9|51.1|10.0|
|(iii)|TFIDF+CODING|73.3|66.7|36.7|
||SENTBERT+CODING|73.3|66.7|55.6|
||GRAPHTEAM|76.7|70.0|55.6|
|(iv)|TFIDF+CODEAGENT|84.4|88.9|56.7|
||SENTBERT+CODEAGENT|73.3|88.9|66.7|
||CODEGRAPH|95.6|88.9|66.7|
|(v)|PIE|100.0|92.2|70.0|
||OURS|**95.6**|**96.7**|**73.3**|

parallel, or conditional structures. All graph instances are generated with NetworkX [12], and labels are produced by executing humancrafted reference implementations. Detailed task lists, construction procedures, and statistics are provided in Appendix A.3. From the results, existing “large-graph” benchmarks (e.g., GTools-EL, ≤ 200 nodes) remain within typical LLMs’ context windows and thus do not challenge text-based reasoning (Tab. 3). In contrast, on our truly large-scale graphs, text reasoning degrades sharply, demonstrating that our ComplexGraph introduces meaningful structural complexity. For composite tasks, semantic complexity reveals clear limitations of prior retrieval-plus-coding baselines (e.g., GRAPHTEAM in Tab. 4), while human-curated retrieval and test-case debugging yield much larger gains, highlighting deficiencies in existing retrieval/coding components and validating the necessity of our proposed composite dataset (detailed analysis in Appendix A.4).

## **5.3 Results and Analysis**

Tables 2 and 3 compare our method with a range of baselines on both _small-scale_ and _large-scale_ graph data from two datasets, evaluated across multiple coding-agent LLM backbones. Several key observations emerge. (1) Our method achieves the best performance on both data scales, with average accuracies of 93 _._ 0% (small-scale) and 97 _._ 2% (large-scale). Among methods without human involvement, it significantly outperforms the strongest baseline, SentBERT+CodeAgent, by 5 _._ 7% and 2 _._ 5% on small- and large-scale graphs, respectively. Moreover, our method matches or exceeds human-involved approaches (CodeGraph and PIE) in most settings, demonstrating strong effectiveness for automated graph reasoning. (2) Text-based reasoning baselines are consistently inferior to coding-based methods, with the gap especially pronounced on large-scale graphs. For example, Zero-shot text reasoning achieves only 33 _._ 7% accuracy on large-scale datasets, compared to 71 _._ 1% for Zero-shot coding. This gap highlights the limitations of pure text-based reasoning for large-scale and structurally complex graph tasks, stemming from the inherent difficulty LLMs face in long-horizon, precise structural reasoning, whereas coding-based approaches mitigate this limitation by reasoning at the algorithmic level and delegating complex execution to programs. (3) Comparing categories (ii) and (iii), which differ only in the use of retrieval augmentation, we observe consistent performance gains from retrieval; for example, under the Zero-shot coding setting, incorporating TFIDF-based retrieval improves accuracy by

**Table 5: Ablation study on ComplexGraph.**

|**Setting**|**DeepSeek**|**LLaMA**|**Qwen**|**Avg.**|
|---|---|---|---|---|
|FULL|96.0|96.6|82.6|91.7|
|W/ORETRIEVAL|91.9|81.8|61.2|78.3|
|W/OHIERARCHY|92.5|87.9|68.5|83.0|
|W/ODEBUGGING|94.2|96.0|69.9|86.7|
|W/OTEST CASES|94.2|96.0|73.0|87.7|
|W/ORET+ DEB|86.0|80.8|51.3|72.7|

_Note:_ All values are averaged over the small-scale and composite subsets.

2 _._ 9% on small-scale graphs and 2 _._ 2% on large-scale graphs, indicating that retrieval provides more relevant contextual information for effective code generation. (4) Further improvements arise when incorporating explicit debugging. Compared to category (iii), methods in category (iv) integrate self-debugging and achieve substantial gains; for instance, TFIDF+Coding improves from 74 _._ 0% to 85 _._ 3% on small-scale datasets and from 73 _._ 3% to 85 _._ 9% on large-scale datasets after applying debugging, confirming the effect of leveraging debugging feedback during coding. (5) Within category (iv), GraphTeam underperforms TFIDF+CodeAgent and SentBERT+CodeAgent because it relies primarily on runtime checks (such as runtime and semantic errors) and lacks labeled test-case-based logical verification. This limitation results in performance gaps of up to 11 _._ 2% on small-scale graphs and 13 _._ 6% on large-scale graphs, underscoring the importance of logic-level debugging guided by test cases.

Tab. 4 reports results on _composite_ graph reasoning tasks, which introduce additional semantic complexity at the problem level. The overall trends remain consistent with previous results, with our method achieving the best performance. Notably, small models struggle more on this subset: Qwen-2.5-7B attains an accuracy of 73 _._ 3%, substantially lower than DeepSeek-V3.2 (95 _._ 6%) and LLaMA-3.370B (96 _._ 7%). This gap suggests that composite graph reasoning requires stronger semantic task understanding, where larger models demonstrate clear advantages, thereby challenging the effectiveness of small language models on complex graph reasoning tasks.

## **5.4 Ablation Study**

Tab. 5 reports ablation results on ComplexGraph across different LLM backbones to assess the impact of each component within the GRAPHSKILL. We compare the full GRAPHSKILL with five ablated variants: W/O RETRIEVAL, W/O HIERARCHY (using TF-IDF filtering instead of hierarchical retrieval), W/O DEBUGGING, W/O TEST CASES (debugging without test-case assistance), and W/O DEB + RET. From the results, we observe that (i) both retrieval and self-debugging are critical. Removing retrieval or debugging reduces average accuracy by 13 _._ 4% and 5 _._ 0%, respectively, while removing both leads to a larger drop of 19%, indicating strong complementarity; (ii) removing hierarchical traversal in retrieval alone causes a 8 _._ 7% performance degradation, highlighting its effect in mitigating noisy retrieval; (iii) excluding self-generated test cases in debugging results in an average 4 _._ 0% accuracy drop, confirming their role in correcting code errors. Notably, for larger models (DeepSeek and LLaMA-3-70B), which have few runtime code errors, removing debugging yields a performance drop equal to removing test cases, indicating that their debugging gains primarily stem from labeled test-case–based logical error correction, whereas smaller models (Qwen-2.5-7B) additionally benefit from runtime execution checks.

<!-- Start of picture text -->
R: 87.0 Best Performance<br>P: 70.2<br>80<br>R: 54.2<br>60 P: 58.3<br>TF-IDF<br>Sentence-BERT<br>40 R: 86.4 LlamaIndex<br>R: 68.2 P: 28.8 Retrieval Agent (Flat)<br>P: 22.7<br>R: 54.6 Retrieval Agent (Ours)<br>20 P: 19.7<br>Fastest 0 1<br>10 10<br>Time (seconds)<br>F1 Score (%)<br><!-- End of picture text -->

**Figure 4: Retrieval performance and time on small-scale subset.**

## **5.5 Retrieval Performance Analysis**

Fig. 4 and 7 compare our retrieval method with retrieval baselines on ComplexGraph, evaluating Recall, Precision, F1, and average retrieval time per graph problem (see Appendix A.5.2 for metrics). We observe that (i) our method consistently outperforms all baselines in retrieval quality, with especially large gains in precision, improving from the strongest vector-based baseline 28 _._ 8 to 70 _._ 2, while maintaining high recall. This demonstrates our method’s effectiveness in reducing noisy retrieval results without sacrificing coverage. (ii) These improvements come with increased retrieval cost: vectorbased methods complete in under 1s on average, whereas our method requires approximately 9s, reflecting a clear performance–efficiency trade-off. We argue that this overhead is acceptable for code-based graph reasoning, where a single generated program can be reused across many graph instances. (iii) Compared with a flat retrieval agent that retrieves an initial set of documents via TF-IDF and examines them, our hierarchical retrieval improves performance by enabling agent-guided branch selection to reduce noisy candidates, followed by precise document-level decisions; early branch pruning further narrows the search space and reduces retrieval time.

## **5.6 Hyperparameter Analysis**

Fig. 5 studies the effect of the self-debugging budget _𝑇_ max, which control the number of code updates guided by test-case feedback. We vary _𝑇_ max in {0 _,_ 1 _,_ 2 _,_ 3 _,_ 4 _,_ 5}. The results show that: (i) Increasing _𝑇_ max from 0 to 1 yields a clear and consistent improvement in code generation quality for both large and small models, confirming the effectiveness of self-debugging. (ii) The small model (Qwen-7B) improves steadily as _𝑇_ max increases, from 85% to 99% when _𝑇_ max grows from 1 to 5. In contrast, large models (DeepSeek-V3.2 and LLaMA-70B) benefit mainly from a single self-debugging step, with additional budget yielding negligible gains. This suggests that large models typically converge after one correction, whereas small models require multiple iterations to refine their code. We attribute this difference to variations in coding capability. (iii) With sufficient selfdebugging budget, small models can reach performance comparable to large models, consistent with prior findings on test-time scaling that increased inference-time compute can substantially improve model performance and, in some cases, enable small language models to match or even outperform larger models [2, 32, 35, 36, 43].

**Table 6: Breakdown of Inference Costs per Task (DeepSeek-V3).**

|**Method**|**Retrieval**|**Coding**|**Total**|
|---|---|---|---|
|TFIDF+CODING|∼0|9|9|
|SENTBERT+CODING|∼0|9|9|
|GRAPHTEAM|800<sup>† </sup>/ 0.1|5|∼5|
|OURS|2|2|∼4|

_Note:_ All costs in units of 10<sup>−4</sup> USD.<sup>†</sup> Index building cost (one-time, amortized).

## **5.7 Inference Cost**

Tab. 6 compares the per-task inference cost of our method with traditional vector-retrieval-based approaches (TF-IDF and SentenceBERT) combined with coding, as well as GRAPHTEAM. We decompose the total inference cost into retrieval cost and coding cost. The results show that: (i) TFIDF- and Sentence-BERT–based methods incur negligible retrieval cost but exhibit the highest code generation cost (approximately $9 × 10<sup>−4</sup> per task), as they require a large number of documents to ensure sufficient coverage, substantially increasing the input cost during coding. (ii) GRAPHTEAM adopts higher-quality vector retrieval via LlamaIndex [19] with the OpenAI text-embedding-ada-002 model [24], which reduces the code generation cost (approximately $5 × 10<sup>−4</sup> ). However, the overhead from index construction incurs a substantial upfront cost. (iii) Our method achieves the lowest total inference cost (around $2 × 10<sup>−4</sup> ). Although it incurs a non-negligible retrieval cost, the precise selection of task-relevant documents significantly lowers the code generation cost, effectively amortizing the retrieval overhead.

## **5.8 Case Study**

Fig. 6 presents two cases on the Endpoint-aware Flow task with LLaMA-3-70B. In Case 1, TF-IDF returns only one relevant document alongside substantial noise, whereas our method retrieves all required documents with no irrelevant entries. In Case 2, our selfdebugging mechanism fixes both runtime and logical errors in the generated code, producing a functionally correct implementation.

## **6 Conclusion**

In this study, we identify two core limitations of existing codebased graph reasoning: flat retrieval that is insufficient for handling complex tasks and the lack of debugging mechanisms that address logic-level errors. To address these limitations, we propose

<!-- Start of picture text -->
99.1% 99.1% 99.1% 99.1% 99.1%<br>100<br>99.1% 99.1% 99.1% 99.1% 99.1%<br>95.0%<br>95.0%<br>92.9% 92.9%<br>91.0%<br>89.5% DeepSeek-V3.2<br>85.0% LLaMA-3.3-70B<br>Qwen-2.5-7B<br>82<br>0 1 2 3 4 5<br>Self-debugging budget Tmax<br>Accuracy (%)<br><!-- End of picture text -->

**Figure 5: Sensitivity analysis of the hyper-parameter w.r.t. selfdebugging budget** _𝑇_ max **on ComplexGraph-L.**

<!-- Start of picture text -->
Task Name: Endpoint-aware Flow.<br>Case 1: Retrieval Doc: Maximum flow value; Clustering<br>Ours: TF-IDF:<br>1. Maximum flow value ✅. 1. Maximum flow value ✅.<br>2. Clustering ✅. 2. Build residual network  ❌.<br>3. Edge connectivity ❌.<br>4. Preflow push ❌<br>5. …<br>Case 2: Debugging from Syntax and Logic Errors to Pass.<br>① Runtime Error:<br>from networkx.algorithms.flow import ford_fulkerson debug<br>def endpoint_aware_flow_score(edge_list):<br>    … ImportError: cannot import name ‘ford_fulkerson’ from ‘networkx.algorithms.flow‘❌<br>② Logic Error:  ③ Passed Code:<br>import networkx as nx import networkx as nx<br>def endpoint_aware_flow_score<br>(edge_list): def endpoint_aware_flow_score(edge_list):<br>passed: False … ❌ Passed: True… ✅<br>Captured output: An error occurred:<br>Infinite capacity path, flow unbounded above.<br><!-- End of picture text -->

**Figure 6: Case Study: Retrieval and Debugging.**

   - et al. 2024. The llama 3 herd of models. _arXiv preprint arXiv:2407.21783_ (2024).

- [9] Bahare Fatemi, Jonathan Halcrow, and Bryan Perozzi. 2024. Talk like a Graph: Encoding Graphs for Large Language Models. In _The Twelfth International Conference on Learning Representations_ . https://openreview.net/forum?id=IuXR1CCrSi

- [10] Michelle Girvan and Mark EJ Newman. 2002. Community structure in social and biological networks. _Proceedings of the national academy of sciences_ 99, 12 (2002), 7821–7826.

- [11] Chang Gong, Wanrui Bian, Zhijie Zhang, and Weiguo Zheng. 2025. PseudocodeInjection Magic: Enabling LLMs to Tackle Graph Computational Tasks. arXiv:2501.13731 [cs.CL] https://arxiv.org/abs/2501.13731

- [12] Aric A Hagberg, Daniel A Schult, and Pieter J Swart. 2008. Exploring Network Structure, Dynamics, and Function using NetworkX. In _Proceedings of the Python in Science Conference_ . SciPy, 11–15.

- [13] Charles R Harris, K Jarrod Millman, Stéfan J Van Der Walt, Ralf Gommers, Pauli Virtanen, David Cournapeau, Eric Wieser, Julian Taylor, Sebastian Berg, Nathaniel J Smith, et al. 2020. Array programming with NumPy. _nature_ 585, 7825 (2020), 357–362.

- [14] Peter E Hart, Nils J Nilsson, and Bertram Raphael. 1968. A formal basis for the heuristic determination of minimum cost paths. _IEEE transactions on Systems Science and Cybernetics_ 4, 2 (1968), 100–107.

- [15] Khiem Le, Zhichun Guo, Kaiwen Dong, Xiaobao Huang, Bozhao Nan, Roshni Iyer, Xiangliang Zhang, Olaf Wiest, Wei Wang, and Nitesh V Chawla. 2024. Molx: Enhancing large language models for molecular learning with a multimodal extension. _arXiv preprint arXiv:2406.06777_ (2024).

- [16] Xin Sky Li, Qizhi Chu, Yubin Chen, Yang Liu, Yaoqi Liu, Zekai Yu, Weize Chen, Chen Qian, Chuan Shi, and Cheng Yang. 2025. GraphTeam: Facilitating Large Language Model-based Graph Analysis via Multi-Agent Collaboration. arXiv:2410.18032 [cs.AI] https://arxiv.org/abs/2410.18032

- [17] Aixin Liu, Bei Feng, Bing Xue, Bingxuan Wang, Bochao Wu, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chenyu Zhang, Chong Ruan, et al. 2024. Deepseek-v3 technical report. _arXiv preprint arXiv:2412.19437_ (2024).

- [18] Jerry Liu. 2022. Llama Index. https://github.com/jerryjliu/llama_index Accessed: 2025-11-09.

GRAPHSKILL, a documentation-guided framework that couples hierarchical, agentic retrieval with test-case-driven self-debugging code generation. We also introduce ComplexGraph, a benchmark spanning small-scale, large-scale, and composite graph reasoning. Across GTools and ComplexGraph, GRAPHSKILL consistently improves retrieval quality and task accuracy without incurring much inference cost or latency, with the largest gains on composite tasks.

<!-- References section omitted (82 lines); see original PDF -->

## **A Appendix**

## **A.1 Prompt Design**

#### **Prompt for Relevance Judgment in Eq.** (1)

- You will be provided with a description of a graph task and a dictionary of chapter names along with their descriptions.

#### **User Query**

- {query}

#### **Instructions**

- (1) Determine the most appropriate NetworkX function required to solve the task.

- (2) Based on the selected function, identify the relevant documentation chapters.

- **Available Chapters (key** → **description)**

- {chapter_dict}

Choose unique items from **Available Chapters** that are essential for the given task.

#### **Constraints**

   - Keys must match exactly and are case-sensitive (use the dictionary keys as-is).

   - If fewer than {top_k} eligible keys exist, return as many as exist (≥ 0).

- **Selection Guidelines (apply in order)**

- (1) Direct capability: Prefer chapters whose descriptions indicate functions, algorithms, or APIs that can directly fulfill the query.

- (2) Specificity over breadth: Prefer narrowly scoped chapters targeting the requested operation.

- (3) Disambiguation: When multiple chapters are similar, choose the one most likely to lead to an immediately usable function.

#### **Output Format (Strict)**

   - Return **only** a Python list literal using double quotes, e.g.,

- ["key1", "key2", "key3"]

   - No explanations, no code fences, and no extra text.

   - If nothing fits, return [].

#### _Internal Validation._

- All returned items must be present in the Available Chapters keys.

- All items must be unique.

#### **Prompt for Global Filtering in Eq.** (3)

Determine if the function is helpful for addressing the query. Think about the graph type and read carefully the User Query. Return only one word: Yes or No. If uncertain, answer No. No explanations.

- [49] Zeyang Zhang, Xin Wang, Ziwei Zhang, Haoyang Li, Yijian Qin, and Wenwu Zhu. 2024. LLM4DyG: can large language models solve spatial-temporal problems on dynamic graphs?. In _Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining_ . 4350–4361.

GRAPHSKILL: Documentation-Guided Hierarchical Retrieval-Augmented Coding for Complex Graph Reasoning

#### **Prompt for Test Case Generation in Eq.** (4)

You are a test case generation agent. Generate test cases for evaluating Python programs that solve a graph algorithm task.

#### **Constraints:**

- Do _not_ solve the task.

- Do _not_ include algorithms, reasoning, or hints.

- Use _only_ the task description and graph specification.

- All test cases must be valid and deterministic.

**Requirements:** Each test case must include:

- (1) A concrete graph instance

- (2) All required input parameters

- (3) The expected output

#### **Output format:**

- Return a Python-compatible list of dictionaries with keys "input" and "expected_output".

• Do _not_ include explanations or extra text. **Task description:** {task_description} **Graph specification:** {graph_type_description}

#### **Prompt for Code Generation in Eq.** (5)

You are tasked with implementing a Python function to solve a graph problem.

**Relevant Documentation** The following NetworkX documentation may be helpful for solving this problem:

{docs_section}

- Carefully read the provided NetworkX documentation.

- Pay close attention to parameter names, input types, and return values.

- Handle edge cases such as empty graphs and disconnected components.

- Use try-except blocks to catch errors and return None on failure.

#### **Test Case (for Validation) Input:**

- {Edge List}

{Arguments}

#### **Expected Output:** {Answer}

Test your function using the input above and ensure that it produces the expected output. Print the output to verify correctness. **Your Task** Generate a complete Python function that solves this problem. The implementation should include:

- (1) Necessary imports (e.g., import networkx as nx)

- (2) A clear and well-defined function signature

- (3) Conversion from edge list to a NetworkX graph

- (4) Appropriate NetworkX operations to solve the task

- (5) A return statement with the correct result type

- (6) Robust error handling (returning None on failure)

Provide the implementation in a Python code block.

#### **Task Description**

{question_text}

#### **Graph Properties**

- Type: {directed_text}, {weighted_text}

- **Input**

   - edge_list: A {weighted_text} {directed_text} graph represented as a list of edges.

   - If weighted: each edge is [source, target, weight], where weight is a floating-point value.

   - If unweighted: each edge is [source, target].

   - {args_desc}

#### **Requirements**

- (1) Implement a function that takes an edge-list representation of the graph.

- (2) Convert the edge list into a NetworkX {nx_graph_class} object.

- (3) Use NetworkX functions to solve the task.

- (4) Return the result as specified in the task description.

- (5) Return None if any error occurs during execution.

#### **Important Notes**

#### **Prompt for Code Refinement in Eq.** (6)

The following code failed to produce the correct output for a graph problem.

**Original Task:**

{original_query}

#### **Failed Code**

- {error_code}

Error or Incorrect Output

{error_output} **Test Case**

#### **Input:**

- {test_input_str}

**Expected Output:** {Answer} **Instructions** Analyze the error and provide a corrected version of the code that:

- (1) Fixes any syntax or runtime errors

- (2) Produces the correct output matching the expected result

- (3) Handles edge cases properly

- (4) Returns None if any error occurs

- (5) Tests the corrected implementation using the provided input and prints the output

Provide the corrected implementation in a Python code block.

##### **Retrieval Prompt Variants (Clustering Coefficient Task)**

**Task Name (Formal)** Given a weighted, undirected graph _𝐺_ = { _𝑉, 𝐸_ }, compute the clustering coefficient of a vertex _𝑣_ , which measures the tendency of nodes to form clusters. **Task Name (Alternative)** For a weighted graph _𝐺_ = { _𝑉, 𝐸_ }, determine the clustering coefficient of node _𝑣_ , indicating how many of its neighbors are mutually connected.

**No Task Name (Implicit Intent)** Given a weighted, undirected graph _𝐺_ = { _𝑉, 𝐸_ }, compute a coefficient for node _𝑣_ that quantifies the connectivity among its neighbors.

**Real-World (Context 1)** In a social network where nodes represent people and edge weights denote interaction frequency, compute the local coefficient for person _𝑣_ to measure how tightly their friends are connected.

**Real-World (Context 2)** In an interbank lending network where nodes represent banks and weights indicate exposures, compute local and global coefficients to assess how often a bank’s counterparties are interconnected.

#### **Prompt for Zero-shot Text-based Reasoning Baseline**

#### {task_description}

The graph information {graph_info}. Please answer following {answer_template} WITHOUT any explanation. The output should be a {output_type}. You must return the correct answer, reasoning CAREFULLY.

#### **Prompt for Few-shot Text-based Reasoning Baseline**

{task_description}

You can check the related info to help you reason about the answer:

{prompt_hint}

The graph information {graph_info}. Please answer following {answer_template} WITHOUT any explanation. The output should be a {output_type}. You must return the correct answer, reasoning CAREFULLY.

#### **Prompt for Zero-shot Code-based Reasoning Baseline**

Given the following task description:

{question_text}

Generate a Python function that solves this task for a {weighted_text} {directed_text} graph.

#### **Input**

- edge_list: A {weighted_text}

- {directed_text} graph represented as a list of edges.

- If weighted: each edge is [source, target, weight], where weight is a floating-point value.

### **Algorithm 1** Layer-wise Agentic Retrieval

**Require:** Task _𝑞_ ; document tree T with depth _𝐿_ , Retrieval Agent R **Ensure:** Task-relevant document subset D _𝑞_

- 1: Initialize D _𝑞_ ←{ _𝑣_<sup>(0)</sup> }

2: **for** _𝑙_ = 0 **to** _𝐿_ − 1 **do** 3: C ←{ _𝑣𝑗_<sup>(</sup><sup>_𝑙_+1)</sup> | _𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup> ∈D _𝑞,_ ( _𝑣𝑖_<sup>(</sup><sup>_𝑙_)</sup> _, 𝑣𝑗_<sup>(</sup><sup>_𝑙_+1)</sup> ) ∈E} 4: D _𝑞_ ← R.select_relevant( _𝑞,_ C) _⊲_ See Eq.(1).

- 5: **end for**

- 6: D _𝑞_ ← R.global_filter( _𝑞,_ D _𝑞_ ) 7: **return** D _𝑞_

   - If unweighted: each edge is [source, target].

   - {args_desc}

#### **Output**

- Store the final answer in a variable named result.

- The result must match the expected return type for the given task.

Provide the Python implementation below.

#### **Prompt for Few-shot Code-based Reasoning Baseline**

Given the task description:

{question_text}

Generate a Python function that solves this task for a {weighted_text} {directed_text} graph.

#### **Input**

- edge_list: A {weighted_text} {directed_text} graph represented as a list of edges.

- If weighted: each edge is [source, target, weight], where weight is a floating-point value.

- If unweighted: each edge is [source, target].

- {args_desc}

#### **Output**

- Store the final answer in a variable named result.

- The result must match the expected return type for the given task.

#### **Example**

{few_shot_examples}

Now, solve the task described above following a similar approach. **Your Code:**

## **A.2 Our Algorithm**

Our proposed algorithm is in Algo. 1.

## **A.3 Our Proposed ComplexGraph Dataset**

**ComplexGraph-L(S): A Large(Small)-Scale Graph Reasoning Dataset.** Prior work has proposed many graph reasoning datasets, but they primarily focus on _small-scale graphs_ . For example, GraphQA [9] and NLGraph [38] typically involve graphs with 3–10 nodes,

which can be accommodated by existing LLMs. For example, Qwen7B [1] with an 8k context window supports complete graphs of ∼ 40 nodes, and DeepSeek-V3 [17] with a 160k window supports ∼ 180 nodes. Such settings do not capture the challenges of _largescale graph reasoning_ under long-context abilities and window size limit. To address this gap, we construct ComplexGraph, a synthetic dataset spanning graph sizes from 3 to 10k nodes, including a small-scale subset ComplexGraph-S (graphs with 3–200 nodes) and a large-scale subset ComplexGraph-L (graphs with 5k and 10k nodes). Following [42], we select 14 classical graph algorithm tasks (see Tables 8, 9 in Appendix). Task descriptions are written by graph-domain experts manually, and graph instances are generated using NetworkX [12]. ComplexGraph covers diverse graph types (directed or undirected, weighted or unweighted, cyclic or acyclic, connected or disconnected, and sparse or dense). For each task, we generate only semantically appropriate graph types; for instance, connected component counting is evaluated exclusively on unweighted undirected graphs, as the weights do not affect the result. Edge weights for directed graphs are sampled uniformly from [0 _._ 0 _,_ 10 _._ 0], and task-specific inputs (e.g., source–target pairs) are selected uniformly at random. Labels are generated using humancrafted reference code. A complete example is provided at the end. **ComplexGraph-C: A Composite Graph Reasoning Dataset.** Existing datasets do not provide support for _complex graph reasoning tasks_ . To address this gap, we introduce ComplexGraph-C, a dataset dedicated to _composite graph tasks_ , in which multiple classical graph algorithms are composed into a single task that requires multi-step reasoning. For instance, a composite task may require first performing a topological sort to establish precedence constraints, and subsequently counting the number of paths from a source node to a target node within the reachable subgraph that satisfy these constraints. The construction of ComplexGraph-C consists of three stages. (1) **Subtask selection** : We randomly sample two or three atomic classical graph algorithm tasks from ComplexGraph-S as candidate subtasks. (2) **Task composition and description generation** : The selected subtasks are combined according to a valid task logic. Specifically, given algorithms A and B (or A, B, C), we adopt one of three composition patterns: _sequential composition_ , where algorithm A is executed first and its output serves as an intermediate result for algorithm B; _parallel composition_ , where algorithms A and B are executed concurrently and their outputs are merged via an aggregation operator; and _conditional composition_ , where algorithm A is executed first and, depending on whether its output satisfies a predefined condition, either algorithm B or algorithm C is subsequently executed. Only compositions that are semantically and logically coherent are retained; otherwise, the corresponding task instances are discarded. Natural language descriptions of composite tasks are generated using GPT-5, with the prompt template provided below. (3) **Graph instance and label generation** : Graph instances are directly reused from ComplexGraph-S, while ground-truth labels are obtained by executing human-crafted reference implementations. Detailed statistics of the composite tasks are reported in Table 10. A complete example is provided at the end of the Appendix. Each composite task is described in detail below:

### **Sequential Composition Tasks:**

- (1) **Clustering Coefficient & Shortest Path.** Given an unweighted undirected graph _𝐺_ and two nodes _𝑠_ and _𝑡_ : (1) compute one

   - shortest path _𝑃_ from _𝑠_ to _𝑡_ ; (2) for each node _𝑣_ ∈ _𝑃_ , compute its local clustering coefficient; (3) identify the node on _𝑃_ with the highest clustering coefficient, breaking ties by choosing the node closer to _𝑠_ along the path. The output consists of the selected node together with the clustering coefficients of all nodes on the path.

- (2) **Strongly Connected Components & Diameter.** Given an directed graph _𝐺_ : (1) compute all strongly connected components (SCCs) of _𝐺_ ; (2) for each SCC, construct the induced subgraph and treat it as an undirected graph; (3) compute the diameter of each induced subgraph. The output is the list of diameters for all SCCs.

- (3) **Strongly Connected Components & Maximum Flow.** Given a weighted directed graph _𝐺_ and a fixed sink node _𝑡_ : (1) compute the strongly connected components of _𝐺_ ; (2) for each SCC _𝐶_ , select a representative source node _𝑠𝐶_ (e.g., the node with the smallest ID in _𝐶_ ); (3) compute the maximum flow from _𝑠𝐶_ to _𝑡_ ; (4) compute the local clustering coefficient of _𝑠𝐶_ in the undirected projection of _𝐺_ ; (5) define a score _𝑆𝐶_ = flow( _𝑠𝐶,𝑡_ ) · (1 + clustering( _𝑠𝐶_ )). The output is the SCC with the highest score _𝑆𝐶_ .

### **Parallel Composition Tasks:**

- (4) **Pair Tightness Score.** Given a weighted undirected graph _𝐺_ and two nodes _𝑠_ and _𝑡_ : (1) compute the weighted shortest-path distance _𝑑_ ( _𝑠,𝑡_ ); (2) compute the number of common neighbors of _𝑠_ and _𝑡_ ; (3) compute the local clustering coefficients _𝐶_ ( _𝑠_ ) and _𝐶_ ( _𝑡_ ). These quantities are combined into a tightness score

   - _𝑇_ ( _𝑠,𝑡_ ) = | _𝑁_ common1+ _𝑑_ |+( _𝑠,𝑡_<sup>_𝐶_</sup><sup><u>(</u></sup> )<sup>_𝑠_</sup><sup><u>)+</u></sup> <u>2</u><sup>_𝐶_</sup><sup><u>(</u></sup><sup>_𝑡_</sup><sup><u>)</u></sup> _._ The output is the score _𝑇_ ( _𝑠,𝑡_ ).

- (5) **Shortest Path & Clustering Coefficient (Bridge Hub Identification).** Given an undirected graph _𝐺_ and an integer _𝑘_ : (1) compute the local clustering coefficient _𝐶_ ( _𝑣_ ) for each node _𝑣_ ; (2) compute the average shortest-path distance _𝑑_<sup>¯</sup> ( _𝑣_ ) from _𝑣_ to all other nodes; (3) define a bridge-hub score _𝑆_ ( _𝑣_ ) = (1 − _𝐶_ ( _𝑣_ ))/ _𝑑_<sup>¯</sup> ( _𝑣_ ). The output is the top- _𝑘_ nodes ranked by _𝑆_ ( _𝑣_ ) together with their scores.

- (6) **Maximum Flow & Clustering Coefficient.** Given a weighted directed graph _𝐺_ , a source node _𝑠_ , and a sink node _𝑡_ : (1) compute the maximum flow value _𝐹_ from _𝑠_ to _𝑡_ ; (2) compute the local clustering coefficients _𝐶_ ( _𝑠_ ) and _𝐶_ ( _𝑡_ ) in the undirected projection of _𝐺_ . These results are combined into an endpoint-aware flow score _𝑆_ = _𝐹_ · �1 +<sup>_𝐶_</sup><sup><u>(</u></sup><sup>_𝑠_</sup><sup><u>)+</u></sup> 2<sup>_𝐶_</sup><sup><u>(</u></sup><sup>_𝑡_</sup><sup><u>)</u></sup> � _._ The output is the score _𝑆_ .

**Conditional Composition Tasks**

- (7) **Eulerian Path & Diameter.** Given an unweighted undirected graph _𝐺_ and two nodes _𝑠_ and _𝑡_ : (1) check whether _𝐺_ admits an Eulerian path; (2) if an Eulerian path exists, compute and return the diameter of _𝐺_ ; (3) otherwise, compute the local clustering coefficients of _𝑠_ and _𝑡_ and return the larger one.

- (8) **Graph Connectivity & Component Diameter.** Given an unweighted undirected graph _𝐺_ : (1) check whether _𝐺_ is connected; (2) if _𝐺_ is connected, compute and return its diameter; (3) otherwise, identify the largest connected component (by number of nodes) and compute the diameter of that component only.

- (9) **Strongly Connected Components & Eulerian Path Check.** Given an unweighted directed graph _𝐺_ : (1) check whether _𝐺_ has an Eulerian path; (2) if an Eulerian path exists, return the

number of nodes in the largest strongly connected component; (3) otherwise, return the total number of SCCs.

#### **Prompt for Composite Task Generation**

You are given a set of graph algorithms. Compose them into a single composite graph task following one of the allowed composition patterns (sequential, parallel, or conditional). **Constraints** :

- Output only the final task description. -

- Do not include explanations, algorithms, or solution steps. - Do not reveal intermediate results or execution order. - Ensure the task is logically consistent and self-contained.

- - Clearly specify the required graph type and all necessary inputs. - Define a single, well-formed output.

## **A.4 Necessity of the Proposed ComplexGraph: An Empirical Analysis**

From Tab. 3, we observe that although GTools-EL is labeled as a large-graph benchmark, its graphs contain no more than 200 nodes and thus remain well within the context windows of mainstream LLMs. As a result, this setting places limited pressure on text-based reasoning in terms of context capacity and long-horizon structural inference. First, text-based reasoning does not clearly break down on GTools-EL, and in some cases achieves performance comparable to coding-based methods (e.g., Qwen-7B attains similar accuracy under few-shot text prompting and zero-shot coding). Second, the overall results on GTools-WL and GTools-EL are broadly similar, further suggesting that existing “large-graph” settings are insufficient to meaningfully separate reasoning paradigms by scalability. In contrast, under our truly large-scale graph setting, text-based reasoning degrades drastically: even the strongest model (DeepSeek) achieves only around 10% accuracy, while a 7B model is nearly unable to solve the tasks (close to 0%). This stark contrast indicates that ComplexGraph introduces substantial structural complexity that poses a genuine challenge to existing text-based reasoning approaches and better exposes their scalability limits.

Moreover, Tab. 4 highlights another critical dimension: _problemlevel semantic complexity_ in composite tasks substantially amplifies difficulties in both retrieval and code generation, making naïve retrieval-plus-coding pipelines unreliable. For instance, a representative coding-based baseline, GRAPHTEAM, attains only the suboptimal performance on this setting (DeepSeek: 76 _._ 7% vs. our 95 _._ 6%), indicating that prior methods do not adequately address two key challenges. First, composite tasks require retrieving complementary knowledge across multiple sub-algorithms, which raises the bar for retrieval accuracy and coverage. Second, semantic complexity introduces more risks on logic-level failures, which demand logic-level debugging beyond runtime checks. Controlled comparisons further support this conclusion: holding the coding agent fixed, merely changing the retrieval strategy (TFIDF+CODEAGENT vs. OURS) yields large gains, 11 _._ 2% on DeepSeek and 16 _._ 6% on Qwen. These results show that semantic complexity in composite tasks poses a substantial retrieval challenge to existing coding-based graph reasoning methods. These observations indicates that existing retrieval and

coding components are insufficiently robust to semantic complexity, and supports the necessity of our composite dataset.

## **A.5 Detailed Experimental Setup: Dataset, Metric, and Baseline**

_A.5.1 Datasets._ We conduct experiments on two datasets: both GTools [39] and our proposed ComplexGraph. Below, we describe GTools; ComplexGraph is introduced in detail above. **GTools** [39] is a synthetic graph dataset generated by controlling the number of nodes and the probability of edge formation between node pairs. It provides two variants based on graph scale: WL-Graph (within-limited graphs) and EL-Graph (exceed-limited graphs). We summarize the dataset statistics based on its GitHub repository and use the off-the-shelf test set for evaluation, as in Table 7. GTools test set covers 11 graph reasoning tasks. Each task contains 20 graph instances, with 10 directed and 10 undirected graphs. The original purpose of GTools is to evaluate the ability of LLMs to invoke graph-related tools. Thus, each instance comprises a task description, graph instance, and labeled tool names, tool parameters, and outputs. We use only the task description, graph instance, and output.

**Table 7: Statistics of the GTools dataset. WL denotes small-scale graphs and EL denotes large-scale graphs.**

|**Task Name**<br>|**Instances**|**Nodes**|**Edges**|
|---|---|---|---|
|**GTools-W**<br>|**L (Small-s**<br>|**cale)**<br>||
|Maximum Flow|20|12–39|34–150|
|Shortest Path Length|20|10–38|37–148|
|Topological Sort|10|5–37|7–265|
|Node Existence Check|20|12–40|38–300|
|Edge Existence Check|20|6–38|19–280|
|Cycle Detection|20|14–40|13–400|
|Number of Edges|20|5–40|10–274|
|Number of Nodes|20|8–40|17–269|
|Path Existence Check|20|16–39|31–277|
|Node Degree|20|11–40|32–259|
|Clique Enumeration|10|11–38|24–149|
|**Total (WL)**|**200**|5–40|7–400|
|**GTools-E**|**L (Large-s**|**cale)**||
|Maximum Flow|20|11–51|17–627|
|Shortest Path Length|20|10–88|51–728|
|Node Existence Check|20|12–66|56–921|
|Edge Existence Check|20|12–71|36–988|
|Cycle Detection|20|12–99|11–952|
|Number of Edges|20|5–71|14–818|
|Number of Nodes|20|6–62|20–803|
|Path Existence Check|20|12–97|42–1345|
|Node Degree|20|13–127|53–900|
|**Total (EL)**|**180**|5–127|11–1345|

_A.5.2 Metrics._ **Accuracy for graph reasoning.** We adopt _accuracy_ as the evaluation metric, which measures the proportion of test instances for which the model produces correct predictions. Formally, given a test set D = {( _𝑞𝑖,_ G _𝑖,_ A _𝑖_ )} _𝑖_<sup>_𝑁_</sup> =1<sup>consisting of</sup><sup>_𝑁_tasks,</sup> where _𝑞𝑖_ denotes the task query, G _𝑖_ the corresponding set of graph instances, and A _𝑖_ the set of ground-truth answers, and given the

<!-- Start of picture text -->
Best Performance<br>R: 87.0<br>80 P: 70.2<br>60 R: 82.6P: 59.4<br>TF-IDF<br>40 R: 50.0 R: 50.0 Sentence-BERT<br>P: 20.0 P: 20.0 Retrieval Agent (Flat)<br>Retrieval Agent (Ours)<br>20<br>10 1 Fastest10 0 10 1 10 2<br>Time (seconds)<br>F1 Score (%)<br><!-- End of picture text -->

**Figure 7: Retrieval performance and time on composite subset.**

model predictions A<sup>ˆ</sup> _𝑖_ , the accuracy is defined as

<!-- Start of picture text -->
𝑁 |A 𝑖 |<br>1<br>Accuracy = 𝑁 1 ∑︁ 𝑖 =1 |A 𝑖 | ∑︁ 𝑗 =1 I � A ˆ 𝑖𝑗 = A 𝑖𝑗 � , (9)<br><!-- End of picture text -->

where I(·) is the indicator function that equals 1 if the predicted answer A<sup>ˆ</sup> _𝑖𝑗_ matches the ground-truth answer A _𝑖𝑗_ , and 0 otherwise. **Recall Metric for Retrieval.** Let D denote the set of graph tasks, with |D| = _𝑁_ . For each task _𝑡_ ∈D, let R _𝑡_ be the set of groundtruth required documents, and let H _𝑡_ denote the set of documents retrieved by the model. The per-task recall is defined as

<!-- Start of picture text -->
|H 𝑡 ∩R 𝑡 |<br>, if |R 𝑡 | > 0 ,<br>Recall 𝑡 =  |R 𝑡 | (10)<br>1 , if |R 𝑡 | = 0 ,<br><!-- End of picture text -->

which measures the fraction of required functions that are successfully retrieved for task _𝑡_ . The overall recall is computed as the average of per-task recall scores across all tasks:

<!-- Start of picture text -->
Recall = 1 Recall 𝑡 . (11)<br>𝑁 ∑︁<br>𝑡 ∈D<br><!-- End of picture text -->

**Precision Metric for Retrieval.** For each task _𝑡_ ∈D, the per-task precision is defined as

<!-- Start of picture text -->
|H 𝑡 ∩R 𝑡 |<br>, if |H 𝑡 | > 0 ,<br>Precision 𝑡 =  |H 𝑡 | (12)<br>0 , if |H 𝑡 | = 0 ,<br><!-- End of picture text -->

which measures the fraction of retrieved documents that are relevant for task _𝑡_ . The overall precision is computed as the average of pertask precision scores across all tasks:

<!-- Start of picture text -->
Precision = 1 Precision 𝑡 . (13)<br>𝑁 ∑︁<br>𝑡 ∈D<br><!-- End of picture text -->

**F1 Metric for Retrieval.** For each task _𝑡_ ∈D, the per-task F1 score is defined as the harmonic mean of per-task precision and recall:

<!-- Start of picture text -->
2 · Precision 𝑡 · Recall 𝑡<br>, if Precision 𝑡 + Recall 𝑡 >  0 ,<br>F1 𝑡 =  Precision 𝑡 + Recall 𝑡<br>0 , otherwise .<br><!-- End of picture text -->

<!-- Start of picture text -->
(14)<br><!-- End of picture text -->

The overall F1 score is computed as the average of per-task F1 scores across all tasks:

<!-- Start of picture text -->
F1 = 1 F1 𝑡 . (15)<br>𝑁 ∑︁<br>𝑡 ∈D<br><!-- End of picture text -->

_A.5.3 Baselines._ We categorize the baselines into two main groups: text-based reasoning and code-based reasoning. Due to the diversity of code-based approaches, we further divide them into four subcategories: code-based reasoning without retrieval or debugging, codebased reasoning with retrieval but without debugging, code-based reasoning with both retrieval and debugging, and human-involved code-based reasoning. All baselines use NetworkX [12] as the technical documentation if retrieval is included. We detail each category and the corresponding methods below.

_(i) Text-based reasoning._ Following Talk-like-a-Graph [9], we consider several representative text-based reasoning baselines, including zero-shot prompting (ZERO-SHOT), few-shot in-context learning (FEW-SHOT) [3], chain-of-thought prompting (COT) [41], and the build-a-graph prompt (COT-BAG) [38]. Specifically,

- ZERO-SHOT: The model is provided only with the task description and is asked to directly generate the textual reasoning output, without any task-specific demonstrations.

- FEW-SHOT: A small number of input–output exemplars are included in the prompt to guide the model in performing the task on new inputs.

- COT: The prompt includes step-by-step reasoning exemplars, enabling the model to generate intermediate reasoning chains when solving tasks.

- COT-BAG: This method augments the task description with an explicit instruction, by appending “Let us construct a graph with the nodes and edges first”, to encourage the model to reason over the underlying graph structure explicitly.

- The detailed prompts are provided in Sec. A.1.

_(ii) Code-based reasoning without retrieval or debugging._ This category includes baselines that solve graph reasoning tasks by generating executable code, without employing retrieval augmentation or debugging mechanisms. These methods assess the inherent codegeneration capability of LLMs when applied to graph reasoning tasks. Accordingly, we consider both zero-shot and few-shot coding settings, namely ZERO-SHOT CODING and FEW-SHOT CODING. Specifically,

- ZERO-SHOT CODING: The model is provided only with the task description and is required to directly generate executable code, without any additional guidance or augmentation.

- FEW-SHOT CODING: A small number of input–output exemplars are included in the prompt to guide the model in generating codebased solutions for graph reasoning.

The detailed prompts are provided in Sec. A.1.

_(iii) Code-based reasoning with retrieval but without debugging._ This category comprises baselines that address graph reasoning tasks by generating executable code with retrieval augmentation, but without explicit debugging mechanisms. Methods in this category include TFIDF+CODING, and SENTBERT+CODING. Specifically,

- TFIDF+CODING: This retrieves relevant documentation using TF-IDF indexing [30] and conditions the LLM on the retrieved top-k results for code generation.

- SENTBERT+CODING: This performs retrieval using SentenceBERT embeddings [29] to obtain semantically relevant top-k documentation, which is then used to guide code generation.

_(iv) Code-based reasoning with both retrieval and debugging._ This category includes baselines that solve graph reasoning tasks by generating executable code with both retrieval augmentation and debugging mechanisms. Representative methods in this category include GRAPHTEAM [16], TFIDF+CODEAGENT, and SENTBERT+CODEAGENT. Specifically,

- GRAPHTEAM [16]: This method employs LlamaIndex [18] for document retrieval and integrates a coding agent that performs debugging through interaction with a compiler environment for correcting runtime errors.

- TFIDF+CODEAGENT: This uses TF-IDF indexing [30] for document retrieval and adopts the same coding agent as our method for code generation and debugging.

- SENTBERT+CODEAGENT: This performs retrieval using SentenceBERT embeddings [29] and likewise employs the same coding agent as our method for code generation and debugging.

_(v) Human-involved code-based reasoning._ This category includes existing methods that rely on explicit human involvement during inference or prompt construction. Owing to their dependence on human-provided guidance, we refer to them as _human-involved codebased reasoning_ methods. Representative approaches in this category include CODEGRAPH [4] and PIE [11]. Specifically,

- CODEGRAPH [4]: This method relies on human-selected, taskspecific input–output code exemplars to guide graph reasoning, without a debugging mechanism. We provide the ground-truth functions in the technical documentation to support this setup.

- PIE [11]: This approach assumes that LLMs are proficient in code generation, and therefore supplies task-specific pseudocode along with human-provided test cases to facilitate debugging.

## **A.6 Detailed Related Work**

_A.6.1 LLM-based Graph Reasoning._ **Benchmarking LLMs on Graph Reasoning.** Despite the remarkable success of LLMs in natural language processing tasks, their capabilities on graphstructured problems are important, particularly in the context of artificial general intelligence. A substantial body of prior work has investigated this challenge from the perspective of _LLM-based graph learning_ , which focuses on learning parameterized mapping functions over graph-structured data, from structural features to labels, to minimize expected risk and achieve generalization to unseen graph samples. Such methods typically target classical graph learning tasks, including node classification [7, 33], knowledge graph reasoning [22], and molecular learning [15]. Under this paradigm, LLMs primarily rely on capturing statistical patterns from data distributions, rather than performing explicit structural reasoning over graphs. In contrast, _LLM-based graph reasoning_ aims to produce correct solutions through multi-step reasoning processes carried out by LLMs themselves over graph algorithm tasks, such as shortest paths or cycle check. The correct solutions to such tasks can be derived from a sequence of explicit graph algorithmic operations. Several studies refer to these problems as _graph computation tasks_ [6, 34, 47] to emphasize their well-defined algorithmic and executable semantics, whereas we adopt the term _graph reasoning tasks_ to highlight the role of LLMs in directly performing structural reasoning and decision-making over graph structures. Early benchmarks such as GraphQA [9] and NLGraph [38] were among the first to evaluate

LLMs on graph reasoning tasks, including edge existence, node degree computation, cycle detection, shortest path, and tasks partially computable by graph neural networks. Their empirical results demonstrate that, while LLMs exhibit preliminary graph reasoning capabilities, their performance still falls short of ideal levels. Motivated by these observations, subsequent work has proposed more systematic and comprehensive benchmarks and datasets for graph reasoning, including GraphWiz [6], GraphInstruct [23], GraphWild [47], GTools [39], GraphArena [34], and LLM4DyG [49]. Among them, GraphWiz evaluates graph reasoning problems of varying complexity, including NP-complete tasks; GraphInstruct comprises 21 graph analysis tasks spanning node-level, node-pair-level, and graph-level reasoning; and LLM4DyG focuses on dynamic graph reasoning involving temporal and spatial information. However, existing benchmarks are largely restricted to small-scale graphs and single canonical tasks, and do not systematically evaluate LLMs’ ability to perform large-scale graph reasoning when graph sizes exceed the context window, nor complex reasoning that composes multiple graph tasks. To address this gap, we introduce a new graph reasoning dataset spanning multiple graph scales, which includes both simple and composite graph reasoning tasks. This dataset enables a more comprehensive assessment of LLMs in large-scale and complex graph reasoning.

**LLM-based Graph Reasoning Methods.** Due to the unsatisfactory performance of LLMs on graph reasoning tasks, a growing body of recent work has sought to enhance their graph reasoning capabilities [4–6, 11, 16, 23, 27, 33, 39, 47]. From the perspective of output reasoning execution, existing approaches can be broadly categorized into two categories: text-based graph reasoning, which solves graph reasoning tasks through natural language reasoning over graph structures serialized in textual form within the prompt; and code-based graph reasoning, which generates code and executes it to realize graph algorithmic computation. _(1) Text-based graph reasoning._ This paradigm relies on LLMs’ ability to analyze text-serialized graph structures and typically employs various prompting strategies for natural language reasoning. For example, Talk-like-a-Graph [9] and NLGraph [38] systematically evaluate the effectiveness of standard textual instructions under different prompting settings, including zero-shot, few-shot, chain-of-thought [41], and self-consistency [40], for graph reasoning tasks. NLGraph further introduces Build-a-Graph, which explicitly requires LLMs to output a conceptual representation of the graph to enhance structural awareness, as well as Algorithmic Prompting, which provides algorithmic hints within prompts to facilitate reasoning. However, such purely text-based prompting approaches are constrained by the limited capacity of LLMs for deep algorithmic understanding and structured derivation, often resulting in suboptimal performance. To mitigate these limitations, several works incorporate instruction tuning to enhance graph reasoning ability. For instance, GraphWiz [6] leverages instruction data optimized via direct preference optimization to guide LLMs toward more appropriate reasoning paths for graph computation tasks; GraphInstruct [23] proposes GraphLM, which applies LoRA fine-tuning with final-answer prediction as the optimization objective to improve graph understanding, and further introduces GraphLM+, which jointly optimizes key tokens in multistep reasoning and the final answer to enhance graph reasoning

performance; GraphLLM [5] compresses graphs into structured continuous vector prefixes aligned with the LLM representation space through fine-tuning, enabling the model to access a global graph summary at each attention layer. Nevertheless, prior studies indicate that instruction tuning exhibits limited transferability in graph reasoning tasks [48], making robust generalization across different graph tasks challenging. _(2) Code-based graph reasoning._ This paradigm equips LLMs with graph algorithmic capabilities through code generation and execution, without requiring explicit step-by-step natural language reasoning. For example, CodeGraph [4] generates graph algorithm code using a small set of exemplars and obtains answers by executing the code with a program interpreter; GCoder [47] further retrieves relevant implementation templates from a code repository based on embedding similarity to improve generalization; GraphTeam [16] employs a multi-agent collaboration framework, in which a search agent retrieves relevant documents and prior experience via semantic retrieval, and a coding agent is responsible for code generation and compilation verification. However, both these text-based and code-based approaches still require serializing graph data into prompts. As the graph size grows beyond the LLM’s context window, these methods become increasingly infeasible, thereby severely limiting their effectiveness in large-scale graph reasoning scenarios. To overcome the context window bottleneck, a small number of recent studies have begun to explore a _task–graph decoupling paradigm_ , in which prompts contain only task descriptions while graph data is processed externally through generated code. GraphTool-Instruction [39] explicitly includes a complete set of graph tool descriptions in the prompt to guide LLMs in generating tool-invoking code; however, this approach relies on manually constructed tool sets and requires enumerating all tool descriptions within the prompt, limiting its scalability to large tool collections. PIE [11] guides code generation by injecting expert-level pseudocode derived from recent research papers and uses test cases to debug and select the optimal implementation, but it heavily depends on human-provided taskspecific pseudocode, which restricts its practicality. Based on these, we propose a code-based reasoning paradigm that decouples task descriptions from graph data and introduces a retrieval-augmented LLM-based agent framework to enable scalable graph reasoning beyond context window and human-involving constraints.

documents and integrates these results to improve answer accuracy. Recent work has adapted agentic RAG to graph reasoning, including GraphTeam [16]. They propose a code-based approach to solve graph reasoning problems with knowledge retrieval from external documentation. However, they do not consider the hierarchical structure of technical documentation. On the other hand, our proposed framework bridges this gap by utilizing a layer-wise agentic retrieval framework for efficient localization.

_A.6.2 Agents in RAG._ Autonomous agents are introduced by agentic RAG to enable dynamical retrieval and iterative refinement, which eliminates the constraint of static workflows in regular RAG. Specifically, an agentic RAG system utilizes an agent to decompose tasks, adaptively retrieve external knowledge, synthesize intermediate results, and iteratively performs refinement until a valid result is obtained. For example, Ravuru et al. propose to use agentic RAG for time series analysis with a hierarchical-agent framework. CRAG [45] utilizes an evaluator to assess the quality of retrieved resources and perform corresponding actions based on the results. Considering the constraint-rich nature of structured documentation which requires explicit retrieval planning and iterative refinement, some work has proposed to utilize agentic RAG on structured documentation to enhance the reasoning and retrieval accuracy. For instance, GeAR [31] integrates base retrievals with a graph expansion mechanism and proposes a multi-step retrieval framework. Similarly, HM-RAG [20] provides parallel retrieval results from vector, graph, and web-based

**Table 8: Overview of graph reasoning tasks in the small-scale ComplexGraph-S.**

|**Task**|**Task Type**|**#Examples**|**#Nodes**|**#Edges**|
|---|---|---|---|---|
|Graph Connectivity Check (GCC)|Traversal-Based Reasoning|674|2–200|1–19,701|
|Connected Components Counting (CCC)|Traversal-Based Reasoning|674|2–200|1–19,701|
|Strongly Connected Components Counting (SCCC)|Traversal-Based Reasoning|550|4–200|2–18,336|
|Shortest Path (SP)|Traversal-Based Reasoning|1,472|2–200|1–19,503|
|Eulerian Path Check (EPC)|Graph Property Detection|1,224|2–200|1–18,336|
|Graph Bipartiteness (GB)|Graph Property Detection|1,224|2–200|1–18,336|
|Graph Diameter (GD)|Graph Property Detection|457|2–200|1–19,701|
|Regularity Check (RC)|Graph Property Detection|1,224|2–200|1–19,701|
|Distance Regularity Check (DRC)|Graph Property Detection|1,226|3–200|2–19,900|
|Maximum Flow (MF)|Combinatorial Optimization|1,450|2–200|1–19,503|
|Maximum Clique (MC)|Combinatorial Optimization|674|2–200|1–19,701|
|Maximum Independent Set (MIS)|Combinatorial Optimization|674|2–200|1–19,701|
|Clustering Coefficient (CC)|Neighborhood / Structural Analysis|1,117|13–200|14–19,701|
|Common Neighbors (CN)|Neighborhood / Structural Analysis|224|16–200|11–19,701|

**Table 9: Overview of graph reasoning tasks in the large-scale ComplexGraph-L.**

|**Task**|**Task Type**|**#Examples**|**#Nodes**|**#Edges**|
|---|---|---|---|---|
|Graph Connectivity Check (GCC)|Traversal-Based Reasoning|45|200–8,000|5,400–301,158|
|Connected Components Counting (CCC)|Traversal-Based Reasoning|45|200–8,000|5,400–301,158|
|Strongly Connected Components Counting (SCCC)|Traversal-Based Reasoning|45|200–8,000|5,400–315,966|
|Shortest Path (SP)|Traversal-Based Reasoning|54|200–8,000|5,400–284,468|
|Eulerian Path Check (EPC)|Graph Property Detection|90|200–8,000|5,400–315,966|
|Graph Bipartiteness (GB)|Graph Property Detection|90|200–8,000|5,400–315,966|
|Graph Diameter (GD)|Graph Property Detection|40|200–8,000|10,462–301,158|
|Regularity Check (RC)|Graph Property Detection|90|200–8,000|5,400–315,966|
|Distance Regularity Check (DRC)|Graph Property Detection|45|200–8,000|5,400–301,158|
|Maximum Flow (MF)|Combinatorial Optimization|55|200–8,000|5,400–284,468|
|Maximum Independent Set (MIS)|Combinatorial Optimization|20|200–1,800|10,462–301,158|
|Clustering Coefficient (CC)|Neighborhood / Structural Analysis|108|200–8,000|10,190–315,966|
|Common Neighbors (CN)|Neighborhood / Structural Analysis|17|200–1,800|12,807–301,158|

**Table 10: Overview of composite graph reasoning tasks in ComplexGraph-C, including their algorithmic types, and example counts.**

|**Task Name**|**Type**|**#Examples**|**#Nodes**|**#Edges**|**Primitive Tasks**|
|---|---|---|---|---|---|
|Clustering–Shortest Path|Sequential|572|2–200|1–19,701|Shortest Path; Clustering Coefficient|
|SCC–Diameter|Sequential|550|4–200|2–18,336|Strongly Connected Components; Graph Diameter|
|CC-Flow-Clustering|Sequential|94|2–200|1–19,701|Connected Components; Maximum Flow; Clustering Coefficient|
|Pair Tightness Score|Parallel|339|3–200|1–18,915|Shortest Path; Common Neighbors; Clustering Coefficient|
|Bridge Hub Identification|Parallel|674|2–200|1–19,701|Clustering Coefficient; Shortest Path|
|Endpoint-Aware Flow|Parallel|131|8–198|5–19,503|Maximum Flow; Clustering Coefficient|
|Eulerian Path–Diameter|Conditional|333|2–200|1–19,701|Eulerian Path Check; Graph Diameter; Clustering Coefficient|
|Connectivity–Component|Conditional|674|2–200|1–19,701|Graph Connectivity Check; Connected Components; Graph Diameter|
|Diameter||||||
|SCC–Eulerian Check|Conditional|550|4–200|2–18,336|Eulerian Path Check; Strongly Connected Components|

#### **ComplexGraph-S and -L Data Example (Shortest Path)**

**Task Description:** You are given a directed, weighted graph represented by an edge list, where each edge is a triple ( _𝑢, 𝑣, 𝑤_ ) indicating a directed connection from node _𝑢_ to node _𝑣_ with weight _𝑤_ . Given a source node _source_ and a target node _target_ , your task is to compute the shortest path from _source_ to _target_ . The shortest path is defined as a path that minimizes the sum of edge weights among all possible directed paths connecting the two nodes in the graph. Return only the length of the shortest path as a floating-point value. **Edge List:** {(3 _,_ 4 _,_ 5 _._ 7) _,_ (3 _,_ 1 _,_ 6 _._ 5) _,_ (3 _,_ 6 _,_ 5 _._ 5) _,_ (3 _,_ 5 _,_ 5 _._ 2) _,_ (3 _,_ 0 _,_ 8 _._ 1) _,_ (3 _,_ 2 _,_ 2 _._ 6) _, . . ._ } **Arguments:** _source_ = 3, _target_ = 5 **Answer:** 7 _._ 3

#### **ComplexGraph-C Data Example (SCC–Eulerian Check)**

**Task Description** : You are given a directed, unweighted graph and are asked to compute a _structural complexity score_ based on two properties of the graph: the existence of an Eulerian path and the structure of its strongly connected components. The graph is provided as an edge list, which is a sequence of ordered pairs ( _𝑢, 𝑣_ ), where each pair represents a directed edge from node _𝑢_ to node _𝑣_ . An _Eulerian path_ is defined as a directed trail that traverses every edge of the graph exactly once. A _strongly connected component_ (SCC) is a maximal set of nodes such that for any two nodes _𝑎_ and _𝑏_ in the set, there exists a directed path from _𝑎_ to _𝑏_ and from _𝑏_ to _𝑎_ . If the graph admits an Eulerian path, the structural complexity score is defined as the number of nodes in the largest strongly connected component. Otherwise, the score is defined as the total number of strongly connected components in the graph. Return the resulting structural complexity score as an integer. **Edge List:** { (0 _,_ 1) _,_ (0 _,_ 2) _,_ (0 _,_ 3) _,_ (0 _,_ 4) _, . . ._ } **Arguments:** None **Answer:** 32
