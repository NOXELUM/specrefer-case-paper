<!-- citekey: gloaguen2026agentsmd | year: 2026 | pages: 24 -->
<!-- title: Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? -->
<!-- authors: Gloaguen, Thibaud and M\"undler-Sasahara, Niels and M\"uller, Mark Niklas and Raychev, Veselin and Vechev, Martin -->
<!-- venue: arXiv preprint arXiv:2602.11988 -->

# **Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?**

**Thibaud Gloaguen Niels Mündler-Sasahara Mark Niklas Müller** Department of Computer Science Department of Computer Science LogicStar.ai ETH Zurich ETH Zurich `thibaud.gloaguen@inf.ethz.ch niels.muendler@inf.ethz.ch` **Veselin Raychev Martin Vechev** LogicStar.ai Department of Computer Science ETH Zurich

## **Abstract**

A widespread practice in software development is to tailor coding agents to repositories using context files, such as `AGENTS.md` . Although this practice is strongly encouraged by agent developers, there is currently no rigorous investigation into whether such context files are actually effective for real-world tasks. In this work, we study this question and evaluate coding agents’ task completion performance in two complementary settings: established SWE-bench tasks from popular repositories, with LLM-generated context files, and a novel collection of issues from repositories containing developer-committed context files. Surprisingly, we find that providing context files does not generally improve task success rates, while _increasing inference cost_ by over 20% on average. This observation holds across different LLMs, coding agents, and for both LLM-generated and developercommitted context files. Specifically, we find that while instructions in the context files are well followed by coding agents, repository overviews, although popular and recommended by model providers, are not helpful. We conclude that while context files are useful for specifying non-standard coding practices, any attempts to improve performance should be rigorously evaluated before deployment.

## **1 Introduction**

Coding agents are being rapidly adopted across the software engineering industry [22, 29], and providing context files like `AGENTS.md` , a `README` specifically targeting agents, has become common practice. With various industry leaders [1, 4] recommending this approach to adapt their agents to specific repositories, context files are now supported by most popular agent frameworks, and included in over 60’000 open-source repositories, as reported by AGENTS.md [1].

These context files typically contain a repository overview and information on relevant developer tooling, aiming to help coding agents to navigate a given repository more efficiently, run build and test commands correctly, adhere to style guides and design patterns, and ultimately to solve tasks to the user’s satisfaction more frequently. To date, despite their widespread adoption, the impact of context files on the coding agent’s ability to solve complex software engineering tasks has not been rigorously studied. This is due to two key challenges: i) because of their recent introduction, context files are not available for instances of prior benchmarks, and ii) popular, well-known repositories, typically used to create such benchmarks, are not representative of most codebases. As a result, a

Figure 1: Overview of our evaluation pipeline. We begin with real-world repositories and tasks derived from past pull requests. For each repository state, we generate three settings: _⃝_ 1 If a developerprovided context file exists, we include it in the repository. In _⃝_ 2 , we omit the context file. _⃝_ 3 We use the coding agent’s recommended settings to generate the context file. Then we pass the repository and context file to the coding agent and instruct it to resolve the task. We finally analyze the trace for behavioral changes and apply the generated patch to check for task resolution success.

rigorous evaluation of real-world context file use requires a new, complementary benchmark that contains only issues from less popular repositories with developer-committed context files.

**This work: Benchmarking context files’ impact on resolving GitHub issues** In this work, we investigate the effect of actively used context files on the resolution of real-world coding tasks. We evaluate agents both in popular and less-known repositories, and, importantly, with context files committed by repository developers. For this purpose, we construct a novel benchmark (Figure 1, left), CTXBENCH, comprising Python software engineering tasks, created specifically from real GitHub issues. The benchmark contains 138 unique instances, covering both bug-fixing and feature addition tasks across 12 recent and niche repositories, all featuring developer-committed context files. CTXBENCH complements SWE-BENCH, which we leverage for the evaluation of automatically generated context files on popular repositories. We evaluate coding agents in three settings (Figure 1, middle): without any context file, with context files automatically generated using agentdeveloper recommendations, and with the developer-committed context file.

We observe that including context files does not significantly affect performance. However, _developer-committed_ files outperform _LLM-generated_ ones by a significant margin of 7% on average. These observations are robust across LLMs, agents, and prompts used to generate the context files. In a more detailed analysis of the agent traces, we observe that instructions in context files are well followed. This leads to increased exploration, testing, and reasoning by coding agents, and, as a result, increases costs by over 20%. We therefore suggest omitting LLM-generated context files for the time being, contrary to agent developers’ recommendations, as they don’t help improve performance. Human-written context files should only include instructions required for coding agents that are not already present in the `README` (e.g., specific conventions or non-functional requirements), and be rigorously evaluated before adoption. We hope our evaluation framework will aid agent and model developers to improve the helpfulness of LLM-generated context files.

**Key contributions** Our key contributions are:

1. CTXBENCH, a new benchmark for the impact of actively used context files on agents’ ability to solve real-world software engineering tasks.

2. An extensive evaluation of different coding agents on CTXBENCH and SWE-BENCH, showing that context files don’t significantly improve performance.

3. A detailed investigation of agent traces, showing that context files instructions are well followed, leading to more thorough testing and exploration by coding agents.

## **2 Background and Related Work**

**Coding agents** Coding agents are LLM-based systems designed for autonomous resolution of coding tasks [39]. Typically, they consist of a harness that allows an LLM to interact with its environment using specialized tools for, e.g., executing bash commands, conducting web searches, or reading, creating, or modifying files [38, 39].

Their impressive performance on repository-level coding tasks like SWE-bench [15] led to rapid adoption in the software engineering community [29] and the development of new agents by specialized companies [2, 38] and model providers [3, 13, 26, 28]. Model providers now train their LLMs to use the tools exposed by their harnesses [28], which can substantially improve coding ability relative to simpler harnesses [19].

**Context files** As coding agents were more broadly adopted, a need arose to provide them with additional context about the codebases they were working with [7, 31]. To this end, model and agent developers recommend including _context files_ , such as `AGENTS.md` or `CLAUDE.md` , with codebases [4, 24]. Many agent harnesses even provide built-in commands to initialize such context files automatically using the coding agent itself, e.g., by providing a dedicated `/init` command in the agent interface [3, 26, 28]. At the time of writing, AGENTS.md [1] report that over 60’000 public GitHub repositories include a context file.

**Evaluating context files** Prior work collected and categorized the content of context files [9, 20], deriving mostly descriptive metrics about their content without investigating their effectiveness [23]. While individual developers report anecdotal evidence of better alignment and solution capabilities when providing context files [30, 31], we are the first to investigate the impact of actively used context files on agent behavior and performance at scale.

**Repository-level evaluation** Spearheaded by Jimenez et al. [15], evaluating coding agents on the autonomous resolution of real-world repository-level tasks quickly became the gold standard for assessing their capabilities. While initial work focuses on issue resolution [15], follow-up work proposed benchmarks on feature addition [12, 17], unit test generation [21], function generation [18], code performance [14], and security [10]. Our work evaluates whether autonomous issue resolution and feature addition capabilities improve with actively used context files.

Orthogonally, benchmarks have also been extended by mining more recent and more difficult problems [6, 40], as well as instances focusing on end-user applications [36]. We follow their approaches to mining novel task instances to obtain a set of tasks in repositories that feature context files.

## **3 CTXBENCH**

In this section, we discuss the requirements for CTXBENCH, a SWE-BENCH-like benchmark that targets the evaluation of developer-provided context files, its generation process, and its statistics.

### **3.1 Notation and Definitions**

We first introduce the notation to describe codebases, their test suites, and changes to these codebases in the form of patches. Following the notation of Mündler et al. [21], we denote a codebase, or repository, _R_ after applying patch _X_ as _R ◦ X_ . Several patches can be applied sequentially, i.e., _R ◦ X ◦ Y_ is the codebase _R_ after applying a first patch _X_ and then a second one _Y_ .

A _test suite T_ is a collection of tests that is used to validate the functionality of code in the repository. Executing a test suite _T_ on repository state _R_ returns exec _R_ ( _T_ ) _∈{_ PASS _,_ FAIL _}_ , indicating either that all tests in the suite passed or that at least one test failed. An _issue I_ is a task for autonomous completion by the coding agent, such as resolving a bug or implementing a requested feature. We denote quadruples of ( _I, R, T , X_<sup>_∗_</sup> ) as _instances_ , where the coding agent is tasked with predicting a patch _X_<sup>ˆ</sup> given issue _I_ and repository state _R_ such that exec _R◦X_ ˆ<sup>(</sup><sup>_T_)=PASS, and</sup><sup>_X∗_is the golden</sup> patch for that instance. We define the _success rate S_ as the percentage of predicted patches _X_<sup>ˆ</sup> _i_ for instances ( _Ii, Ri, Ti, Xi_<sup>_∗_) where exec</sup> _Ri◦X_<sup>ˆ</sup> _i_<sup>(</sup><sup>_Ti_) =PASS.</sup>

### **3.2 Generation of CTXBENCH Instances**

To construct CTXBENCH, we use a five-stage construction process summarized below. We defer all the prompts used for this process to §E.

**Requirements** We aim to evaluate the impact of both automatically generated context files and developer-written context files on the success rate of coding agents on real-world tasks and code-

bases. The primary source for real-world codebases is open-source projects and their publicly tracked and documented changes, so-called pull requests (PRs). In order to obtain developer-written context files, we need to source PRs from projects that adopted context files. This is challenging, because context files were only formalized in August 2025, and have not been frequently used before. Further, the adoption of context file is not uniform across the industry: even at the time of writing, many repositories do not include context files.

**Finding repositories** We first use GitHub search to build a list of potential candidate repositories to extract instances from. Specifically, we select codebases that contain a context file such as `AGENTS.md` or `CLAUDE.md` at the root directory. Next, we filter down to those using Python as the main language and featuring a test suite. Finally, we filter for projects with many publicly documented changes, requiring at least 400 PRs. This criterion allows us to select codebases from which we can extract at least 10 instances after our rigorous post-processing.

**Filtering pull requests** Given a repository, we filter PRs to retain those that are most likely to generate high-quality instances using a combination of rule-based checks and an LLM agent. We only keep PRs that satisfy the following two criteria: they should reference at least one issue, and they should modify at least one Python file. Further, we filter for PRs that are assessed by the agent to introduce deterministic, testable behaviors that are suitable for SWE-BENCH-like regression tests. We notice that, because the use of context files is a recently emerging trend, most repositories containing context files are niche. These niche repositories have less strict rules regarding pull requests, and thus most PRs may not include specific tests. To enable building instances from these more niche repositories, we therefore do not require PRs to edit unit tests that validate the code changes but instead generate new ones (see below), in contrast to SWE-BENCH, which focused on large and popular repositories and requires PRs to contain unit tests.

**Environment Set-Up** For every PR and corresponding repository state, we set up an execution environment such that its test suite can be run, using a coding agent. Specifically, we ask the agent to produce a small script that i) sets up the execution environment, ii) runs the test suite and iii) stores the results as a machine-readable dictionary at the root of the repository. We only keep PRs where the resulting dictionary contains at least one passing test, which corresponds to 87% of the filtered instances.

**Task Descriptions** Many of the smaller repositories we used to source CTXBENCH do not enforce strict requirements on the quality of PR and issue descriptions. As a result, many issues are too imprecise and underspecified to solve the task in a testable manner (e.g., in some cases, the PR body is empty). Further, some PRs implement new features, which would require detailed descriptions about expected behavior and interfaces. We therefore use a third LLM agent to produce a standardized and detailed task description _I_ based on the PR description, associated issues if available, and the original patch _X_<sup>_∗_</sup> . This standardized task description is divided into 6 sections: description, steps to reproduce, expected behavior, observed behavior, specification, and additional information. Importantly, we instruct the agent not to leak the solution in the generated task description, and to provide precise specifications. We inspected all generated instances, and found them to have high quality; none of them leaked the solution, whereas they showed sufficient specificity to correctly solve the given task.

**Generating Unit Tests** As most collected PRs do not modify or add unit tests that we could use to check the correctness of a given implementation, we use an LLM agent to generate such unit tests. We provide the agent with the standardized task description _I_ , the test files modified by the PR, if available, the original code changes _X_<sup>_∗_</sup> made by the PR, and the base state of the repository _R_ . We then ask it to generate tests that pass for any implementation that resolves the described task. We verify that the added tests fail on _R_ and pass on _R ◦ X_<sup>_∗_</sup> . Finally, we manually review the generated tests and improve those overfitted to the ref-

<!-- Start of picture text -->
ragas (14) tinygrad (13)<br>pdm (10)<br>smolagents (16)<br>ansible (11)<br>openai-agents-python (17)<br>opshin (14)<br>transformers (6)<br>wagtail (12)<br>pr-agent (10)<br>graphiti (3) fastmcp (12)<br><!-- End of picture text -->

Figure 2: Distribution of CTXBENCH instances across 12 open-source repositories.

erence implementation, resulting in newly generated tests _Ti_<sup>_X_.We further determine all tests of the</sup> repository test suite _Ti_<sup>_R_</sup> that pass on the patched code, i.e., the maximal set _Ti_<sup>_R∗_</sup> _⊆Ti_<sup>_R_, such that</sup> exec _Ri◦Xi_<sup>_∗_(</sup><sup>_T_</sup> _i_<sup>_R∗_</sup> ) = PASS, and obtain the final test set _Ti_ = _Ti_<sup>_X_</sup> _⊎Ti_<sup>_R∗_</sup> . These tests achieve an average coverage of 75% of the modified code (Table 1).

**Evaluation** We thus obtain CTXBENCH instances _i_ , each consisting of a task description _Ii_ , a codebase _Ri_ , golden patch _Xi_<sup>_∗_, and a set of</sup> tests _Ti_ . During evaluation, we first set up the environment before prompting the coding agent with the task description _Ii_ , retrieving the predicted patch _X_<sup>ˆ</sup> _i_ , and measuring exec _Ri◦X_ ˆ _i_<sup>(</sup><sup>_Ti_).</sup>

**Overview of CTXBENCH** Using this process, we obtained 138 instances from a total of 5694 PRs from 12 repositories that meet our criteria, using GPT-5.2 with CODEX as the agent. We visualize the distribution over repositories in Figure 2 and show key statistics of

Table 1: Average, minimum, and maximum of key statistics of CTXBENCH across the 138 instances. For context files, a section is the content between Markdown headers.

|||Mean|Min|Max|
|---|---|---|---|---|
|PR body|# words|415.3|5|4961|
|Issue_I_|# words|211.6|96|500|
|Codebase|# files|3337|151|26602|
|PR patch|# lines edited<br># files edited|118.9<br>2.5|12<br>1|1973<br>23|
|Test|Coverage|75%|2.5%|100%|
|Context file|# words<br># sections|641.0<br>9.7|24<br>1|2003<br>29|

CTXBENCH in Table 1. In comparison to SWE-BENCH, our dataset is both more evenly distributed over repositories and has otherwise similar statistics. We validate the quality of the CTXBENCH instances in §C. Concretely, we find that the developer-provided context files from CTXBENCH are significantly different from LLM-generated ones and thus likely to be human-written or edited. Additionally, we apply the LLM-aided task refinement to SWE-BENCH, showing that this process results in well-specified descriptions and tests, resulting in a fairer benchmark than the unrefined SWE-BENCH.

## **4 Experimental Evaluation**

In this section, we investigate the effect of both LLM-generated and developer-provided context files on coding agent performance across models and agent harnesses.

### **4.1 Experimental Setup**

We describe the experimental setup below, deferring further details to §A.1.

**Coding Agents** We consider four coding agents, paired with suitable models: CLAUDE CODE [3] with SONNET-4.5 [5], CODEX [26] with GPT-5.2 and GPT-5.1 MINI [32], and QWEN CODE [28] with QWEN3-30B-CODER [34]. For CLAUDE CODE, we use the default settings and set the temperature of SONNET-4.5 to 0. Similarly, for CODEX, we also use the default settings and set the temperature of GPT-5.2 and GPT-5.1 MINI to 0. For QWEN CODE, we enable chat compression upon reaching 60% of the total context limit (set to 256K tokens), restrict shell outputs to 2000 tokens, and set the temperature of QWEN3-30B-CODER to 0 _._ 7 with top- _p_ sampling at 0 _._ 8. We deploy QWEN3-30B-CODER locally using vLLM [16]. We sample completions for each agent once. For all agents, the context file is fed into their context, either by writing it to `AGENTS.md` for CODEX and QWEN CODE, or to `CLAUDE.md` for CLAUDE CODE.

**Datasets** We use the LITE split of SWE-BENCH [15], which consists of 300 tasks sourced from GitHub issues across 11 popular Python repositories, none containing developer-provided context files, and our novel CTXBENCH, consisting of 138 instances from 12 repositories, all containing developer-provided context files (see §3).

**Settings** We consider three context file settings:

- NONE No context file is available, i.e., we remove developer-provided files for CTXBENCH.

- LLM An LLM-generated context file is available. We use the recommended initialization command and model for each agent individually to generate the context file using the pre-patch repository state _R_ .

- DEV A developer-provided context file is available. We use the context file of the pre-patch repository state _R_ . Only available for CTXBENCH.

<!-- Start of picture text -->
80<br>60<br>70<br>50 60 None<br>None<br>LLM<br>LLM 50<br>Dev<br>40<br>40<br>30<br>30<br>Sonnet-4.5 GPT-5.2 GPT-5.1 Mini Qwen3-30B Sonnet-4.5 GPT-5.2 GPT-5.1 Mini Qwen3-30B<br>Success rate (%) −→ Success rate (%) −→<br><!-- End of picture text -->

Figure 3: Resolution rate for 4 different models, without context files, with LLM-generated context files, and with developer-written context files, on <mark>SWE-</mark> BENCH (left) and <mark>CTX</mark> BENCH (right).

Table 2: The average number of steps (lower is better) and execution cost (in USD, lower is better) per SWE-Bench Lite and CTXBENCH instance without context files (None), with LLM-generated context files (LLM), and with developer-context files (DEV.). We **bold** the best setting.

||Type|SONN|ET-4.5|GP|T-5.2|GPT-|5.1 M.|QWE|N3-30B|
|---|---|---|---|---|---|---|---|---|---|
|||Steps|Cost|Steps|Cost|Steps|Cost|Steps|Cost|
|SWE-<br>|None|**54**_._**4**_±_**2**_._**2**|**1**_._**30**_±_**0**_._**07**|**12**_._**5**_±_**0**_._**8**|**0**_._**32**_±_**0**_._**05**|**40**_._**9**_±_**4**_._**2**|**0**_._**18**_±_**0**_._**03**|**29**_._**7**_±_**1**_._**9**|**0**_._**12**_±_**0**_._**01**|
|BENCH|LLM|57_._2_±_2_._3|1_._51_±_0_._08|12_._7_±_0_._8|0_._43_±_0_._05|45_._2_±_4_._2|0_._22_±_0_._03|32_._2_±_1_._9|0_._13_±_0_._01|
|CTX-|None|**40**_._**7**_±_**3**_._**0**|**1**_._**15**_±_**0**_._**10**|**12**_._**1**_±_**1**_._**6**|**0**_._**38**_±_**0**_._**11**|**40**_._**6**_±_**6**_._**7**|**0**_._**18**_±_**0**_._**05**|**31**_._**5**_±_**3**_._**1**|**0**_._**13**_±_**0**_._**02**|
|BENCH|LLM|46_._5_±_3_._9|1_._33_±_0_._14|13_._1_±_1_._5|0_._57_±_0_._18|46_._9_±_6_._4|0_._20_±_0_._04|34_._2_±_3_._4|0_._15_±_0_._02|
||DEV.|45_._3_±_3_._6|1_._30_±_0_._13|13_._6_±_1_._7|0_._54_±_0_._23|46_._6_±_7_._1|0_._19_±_0_._04|32_._8_±_3_._7|0_._15_±_0_._03|

**Metrics** The main metric for agent performance is success rate (§3.1), i.e., the portion of instances for which the agent produces a patch that leads to all tests passing. We additionally consider the number of _steps_ the agent requires to complete a task. Each step is one interaction with the environment, e.g., calling a shell tool or modifying a file. Finally, we report the total _cost_ of LLM inference required to complete a task. For QWEN3-30B-CODER, we estimate the cost from the average OpenRouter API price. We report the statistical significance of changes in these metrics in Tables 3 and 6.

### **4.2 Main Results: Context Files Don’t Improve Performance but Increase Cost**

**LLM-generated context files increase cost** Table 3: Two-sided Cochran-Mantel-Haenszel **and don’t improve performance** LLMtest comparing the effect of different context files generated context files cause performance on the resolution rate. The null hypothesis is that drops in 5 out of 8 settings across SWE-BENCH resolution rates are equal. We **bold** significant p- and CTXBENCH (see Figure 3). Specifivalues. cally, the average resolution rate is reduced by 0 _._ 5% and 2% on average on SWE-BENCH and Benchmark Comparison p-value CTXBENCH, respectively. With p-values of SWE-BENCH None vs LLM 0.87 87% and 37% (see Table 3) under a two-sided CTXBENCH None vs LLM 0.37 test, this indicates that they have no significant CTXBENCH None vs Dev 0.21 effect on performance. Meanwhile, they inCTXBENCH **LLM vs Dev 0.038** crease the # steps in every setting, on average by 2 _._ 45 and 3 _._ 92, respectively, leading to a significant (p-value < 0.001%) cost increase of 20% and 23% on average, respectively (see Table 2).

**Developer-provided context files increase cost and outperform LLM-generated ones** Developer-provided context files improve agent performance by 2 _._ 4% on average ( _p_ = 21%), significantly outperforming LLM-generated ones ( _p_ = 3 _._ 8%) (see Table 3). Despite not being agentspecific, they improve performance for all agents but CLAUDE CODE (see Figure 3 right). However, developer-provided context files also increase the average number of steps and the cost, on average by 3 _._ 34 steps and at most 19%, respectively.

<!-- Start of picture text -->
25 None 20 None<br>LLM LLM<br>20 Dev<br>15<br>15<br>10<br>10<br>5<br>5<br>0 0<br>Sonnet-4.5 GPT-5.2 GPT-5.1 Mini Qwen3-30B Sonnet-4.5 GPT-5.2 GPT-5.1 Mini Qwen3-30B<br># Steps 1st Interaction←− # Steps 1st Interaction←−<br><!-- End of picture text -->

Figure 4: Number of steps before the first interaction between the agent and a file included in the PR patch (lower is better) is generally lower without context files than with LLM-generated context files or with developer-written context files (Human) on <mark>SWE-</mark> BENCH (left) and <mark>CTX</mark> BENCH (right).

### **4.3 Understanding Behavioral Changes Induced by Context Files**

In this section, we investigate why context files do not affect performance meaningfully while increasing costs. We find that, while instructions provided in context files are well followed, explaining the increase in cost, they do not provide effective repository overviews.

**Context files do not provide effective overviews** One recommendation for context files is to include a codebase overview [1]. Across the 12 developer-provided context files in CTXBENCH, 8 include a dedicated codebase overview, with 4 explicitly enumerating and describing the directories and subdirectories in the repository. Similarly, both the CODEX and QWEN CODE context file generation prompts explicitly instruct the agent to include an overview section, while the CLAUDE CODE prompt advocates for a high-level overview only and warns against listing components that are easily discoverable. We use GPT-OSS-120B as a judge to assess which of the LLM-generated context files contain codebase overviews. Surprisingly, 100% of SONNET-4.5-generated context files are flagged for overviews, and 95% and 99% are flagged for QWEN3-30B-CODER and GPT5.2, respectively. Only GPT-5.1 MINI has significantly fewer overviews (36%).

To assess the usefulness of these overviews, we measure how quickly agents discover files relevant to the described issue _I_ . In particular, we measure the average number of steps before the coding agent interacts with any file modified in the original PR patch _X_<sup>_∗_</sup> . We exclude the 3% of instances in which the agent never interacts with any file modified in _X_<sup>_∗_</sup> . Both on SWE-BENCH and CTXBENCH, and for all agents, the context files do not meaningfully reduce this metric, while increasing the number of required steps significantly for GPT-5.1 MINI, as shown in Figure 4.

Inspecting the traces of GPT-5.1 MINI manually, we observe that the significant increase in the required number of steps is due to it (i) issuing multiple commands to find the context files and (ii) reading them (multiple times) despite them being already included in the agent’s context. Interestingly, we only observed this behavior if context files were present at all. We conclude that context files are not effective at providing a repository overview.

**Context files lead to more testing, exploration, and specialized tool use** Many context files contain recommendations on how to interact with the repository when solving issues. To inspect whether agents follow these, we analyze the type and frequency of tool calls in agent traces. For tools included in the agentic framework (e.g., Read, Write, or Todo), we simply record the name of the tool being called. For shell commands, we use an LLM-as-a-judge approach (using GPTOSS-120B) to extract the executed commands (e.g., `uv` , `pytest` , `cat` ) and to categorize the intent of the tool call (e.g., install dependencies, run tests, read files). We build these categories iteratively, starting with an empty set, and allowing the judge to create new categories as needed (see §A).

In Figure 5, we show the increase in average tool use when including LLM-generated (bright green) or developer-provided (dark green) context files. Negative values imply a decrease in tool use. We find that, across all models, when context files are present, the coding agents run more tests. They also tend to navigate the repository more: they search more files ( `grep` ), read more files, and write more files. Lastly, adding context files causes agents to use more repository-specific tooling (e.g., `uv`

<!-- Start of picture text -->
Sonnet-4.5 GPT-5.2 GPT-5.1 Mini Qwen3-30B<br>Edit<br>Write<br>Grep<br>Read<br>TodoWrite<br>pytest<br>python<br>find<br>ls LL M<br>shell<br>git De v<br>pip<br>repo_tool<br>uv<br>−1 0 1 0 1 0 2 4 −1 0<br><!-- End of picture text -->

Figure 5: Increase in average tool use with LLM-generated (bright green) or developer-provided (dark green) context files, compared to the average tool use without context files. We map CODEX and QWEN CODE tools to the CLAUDE CODE equivalents (we detail the mapping in §A).

and `repo`<sup>`_`</sup> `tool` ). In Figure 11 (§A), we perform a similar analysis using the intent of the tool call, and our conclusion is the same: context files lead to more testing and exploration.

With respect to recommendations to use specific tools, we find that agents generally abide by them. For instance, `uv` is used 1.6 times per instance on average when mentioned in the context files, compared to fewer than 0.01 times when it is not mentioned, and repositoryspecific tools are used 2.5 times per instance on average when mentioned, compared to fewer than 0.05 times when they are not mentioned. In particular, this result implies that the absence of improvements when using context files is not due to a lack of instruction-following capabilities. We defer a more in-depth analysis to §E.2.

<!-- Start of picture text -->
SWE-bench CTXbench LLM Dev<br>+40%<br>+30%<br>+20%<br>+10%<br>+0%<br>−10%<br>−20%<br>GPT-5.2 GPT-5.1 Mini<br>Reasoning tokens vs.None (%)<br><!-- End of picture text -->

Figure 6: Relative change in average reasoning tokens spent by GPT-5.2 and GPT-5.1 MINI compared to the no-context files baseline (None), computed on matched instances.

### **Following context files requires more think-**

**ing** We hypothesize that these additional instructions make the task harder. We analyze the average number of reasoning tokens used by GPT-5.2 and GPT-5.1 MINI, as their adaptive reasoning [25] allows them to use more reasoning tokens for tasks that they deem harder. Figure 6 shows the paired relative change compared to the no-context files baseline: LLM-generated context files increase the average number of reasoning tokens by 22% for GPT-5.2 and 10% for GPT-5.1 MINI on SWEBENCH (respectively 14% and 10% on CTXBENCH), and developer-provided context files increase it by 20% for GPT-5.2 and 2% for GPT-5.1 MINI.

### **4.4 Ablations**

To investigate whether the poor performance of LLM-generated context files stems from a lack of model capabilities or bad prompts, we analyze differences between the context files generated by different models and the impact of the prompt used to create the context files.

### **Stronger models don’t generate better con-**

**text files** We compare context files generated with GPT-5.2 + CODEX and SONNET-4.5 + CLAUDE CODE against self-generated ones

<!-- Start of picture text -->
70 Instruction by:<br>Own<br>60 GPT-5.2<br>Sonnet-4.5<br>50<br>40<br>30<br>GPT-5.1 Mini Qwen3-30B<br>Success rate (%) −→<br><!-- End of picture text -->

Figure 7: Comparison of context files effect across different generating models.

when used by GPT-5.1 MINI and QWEN3-30B-CODER. While performance improves on SWEBENCH (2% on average), it worsens on CTXBENCH (3% on average), showing that stronger models do not necessarily generate superior context files.

**No difference between the specific prompts**

We compare context files generated using the prompts of CODEX and CLAUDE CODE across all agents and models in Figure 8. Surprisingly, CLAUDE CODE performs better with context files generated using the CODEX prompt, while both GPT-5.2 and GPT-5.1 MINI perform better on SWE-BENCH with the CODEX prompt but worse on CTXBENCH. Overall, neither the prompt that matches the underlying agent nor a specific prompt performs consistently best, indicating that sensitivity to good prompts is overall small.

<!-- Start of picture text -->
Prompt from :<br>70<br>Codex<br>Claude  Code<br>60<br>50<br>40<br>30<br>Sonnet-4.5 GPT-5.2 GPT-5.1 Mini Qwen3-30B<br>Success rate (%) −→<br><!-- End of picture text -->

Figure 8 ~~<u>: Ablation study on which prompt is used</u>~~ to gener ~~<u>ate context f</u>~~ i ~~<u>les.</u>~~

**Neither context file length nor specific instruction categories have a strong effect on performance** In §B, we show that the length of context files has no significant impact on our results, that removing specific categories from LLM-generated context files does not change the results, and that contamination with task-specific knowledge cannot explain why context files do not improve performance.

## **5 Limitations and Future Work**

**Programming languages** The current evaluation is focused on Python. Since this is a language that is widely represented in the training data, detailed knowledge about tooling, dependencies, and other repository specifics might be present in the models’ parametric knowledge, nullifying the effect of context files. Future work may investigate the effect of context files on more niche programming languages and toolchains that are less represented in the training data [8, 27].

**Context files beyond task resolution** In this work, we evaluate the impact of context files on task resolution rate. However, other aspects of coding agent performance, such as code efficiency [14] and security [10], would be interesting directions for future work. Security, specifically, was found to be sensitive to prompt changes in prior work [37].

**Improving context file generation** Another interesting avenue opened by this work is how to improve the automatic generation of _useful_ context files. Several related works in the direction of planning and continuous learning from prior tasks may be applicable to this task [11, 33, 41]. By tackling this challenge, future agents could gain a long-term capability at meaningful self-improvement. Our work may serve as a baseline for how to rigorously evaluate automatically generated context files.

## **6 Conclusion**

We evaluate the impact of context files on coding agent performance for four common coding agents on SWE-BENCH and the novel CTXBENCH, built from recent GitHub issues and less popular repositories containing developer-written context files. We find that all context files consistently increase the cost and number of steps required to complete tasks. LLM-generated context files have a marginal negative effect on task success rates, while developer-written ones provide a marginal performance gain, neither statistically significant.

Our trace analyses show that instructions in context files are generally followed and lead to more testing and broader exploration; however, they do not function as effective repository overviews. Overall, our results suggest that context files don’t improve coding agent performance, and should only contain specific additional instructions beyond what is already available in the codebase. This highlights a concrete gap between current agent-developer recommendations and observed outcomes, and motivates future work on principled ways to automatically generate concise, task-relevant guidance for coding agents.

<!-- References section omitted (516 lines); see original PDF -->
