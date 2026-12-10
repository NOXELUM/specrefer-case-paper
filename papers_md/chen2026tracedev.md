<!-- citekey: chen2026tracedev | year: 2026 | pages: 24 -->
<!-- title: TraceDev: A Traceability-Driven Multi-agent Framework for Requirement-to-Code Development -->
<!-- authors: Chen, Mingyu and Zhang, Yakun and Xie, Zihao and Luo, Yixing and Xu, Jinrui and Gao, Cuiyun and Zhao, Kaiqi and Ye, Yunming -->
<!-- venue: Proceedings of the ACM on Software Engineering -->

# **TraceDev: A Traceability-Driven Multi-agent Framework for Requirement-to-Code Development**

MINGYU CHEN<sup>†</sup> , Harbin Institute of Technology, Shenzhen, China YAKUN ZHANG<sup>†∗</sup> , Harbin Institute of Technology, Shenzhen, China ZIHAO XIE, Harbin Institute of Technology, Shenzhen, China YIXING LUO, Beijing Institute of Control Engineering, Beijing, China JINRUI XU, Harbin Institute of Technology, Shenzhen, China CUIYUN GAO, Harbin Institute of Technology, Shenzhen, China KAIQI ZHAO, Harbin Institute of Technology, Shenzhen, China YUNMING YE, Harbin Institute of Technology, Shenzhen, China

In modern software development, the rapid advancement of Large Language Models (LLMs) has made the end-to-end transformation of Natural Language Requirements (NLRs) into executable repository-level code increasingly feasible. However, existing approaches typically rely on simplified instructions (e.g., singlesentence descriptions), failing to reflect complex software development scenarios. Moreover, they lack explicit requirement traceability mechanisms, making it difficult to precisely align and validate generated code against original requirements. To address these limitations, we propose TraceDev, a multi-agent framework for automated software development grounded in use cases that contain multiple functional points and complex semantics. TraceDev employs five role-specific agents, including a Requirement Refiner, Designer, Developer, Tester, and Validator. Notably, the Validator Agent constructs and maintains a heterogeneous traceability graph that links requirements, design models, and code artifacts for interacting with the preceding four agents. The traceability graph maintains consistency across various artifacts and serves as a structured context for efficient memory management, supporting reliable repository-level code generation. We evaluate TraceDev on two widely used datasets (including 125 use cases) compared with two state-of-the-art approaches. On the ETOUR dataset, TraceDev achieves a success rate of 53.63%, outperforming baseline approaches by up to 186.63%. A similar trend is observed on the SMOS dataset, where TraceDev attains a success rate of 56.82%, exceeding baseline approaches by up to 340.80%. These results demonstrate the effectiveness of TraceDev in repository-level code generation from requirements.

CCS Concepts: • **Software and its engineering** → _Software development techniques_ ; • **Computing methodologies** → _Artificial intelligence_ .

Additional Key Words and Phrases: Large language models, Multi-agent, Code Generation

∗Corresponding author; † Equal contribution.

Authors’ Contact Information: Mingyu Chen, 220110123@stu.hit.edu.cn, Harbin Institute of Technology, Shenzhen, Guangdong, China; Yakun Zhang, zhangyk@hit.edu.cn, Harbin Institute of Technology, Shenzhen, Shenzhen Key Laboratory of Internet Information Collaboration and State Key Laboratory of Novel Software Technology, Nanjing University, Nanjing, China; Zihao Xie, 25s151153@stu.hit.edu.cn, Harbin Institute of Technology, Shenzhen, Shenzhen Key Laboratory of Internet Information Collaboration, Guangdong, China; Yixing Luo, luoyi_xing@126.com, Beijing Institute of Control Engineering, Beijing, China; Jinrui Xu, 220111026@stu.hit.edu.cn, Harbin Institute of Technology, Shenzhen, Guangdong, China; Cuiyun Gao, gaocuiyun@hit.edu.cn, Harbin Institute of Technology, Shenzhen, Guangdong, China; Kaiqi Zhao, zhaokaiqi@hit.edu.cn, Harbin Institute of Technology, Shenzhen, Shenzhen Key Laboratory of Internet Information Collaboration, Guangdong, China; Yunming Ye, yeyunming@hit.edu.cn, Harbin Institute of Technology, Shenzhen, Shenzhen Key Laboratory of Internet Information Collaboration, Guangdong, China.

This work is licensed under a Creative Commons Attribution 4.0 International License.

© 2026 Copyright held by the owner/author(s). ACM 2994-970X/2026/10-ARTISSTA080

https://doi.org/10.1145/3832171

### **ACM Reference Format:**

Mingyu Chen, Yakun Zhang, Zihao Xie, Yixing Luo, Jinrui Xu, Cuiyun Gao, Kaiqi Zhao, and Yunming Ye. 2026. TraceDev: A Traceability-Driven Multi-agent Framework for Requirement-to-Code Development. _Proc. ACM Softw. Eng._ 3, ISSTA, Article ISSTA080 (October 2026), 24 pages. https://doi.org/10.1145/3832171

## **1 Introduction**

With the increasing complexity of modern software systems, traditional software development faces significant challenges [13, 43, 53, 55]. The long chain from requirements analysis and system design to coding and testing is not only time-consuming but also error-prone [60]. In recent years, the rapid development of Large Language Models (LLMs), represented by Gemini [2] and DeepSeek [27], has brought a revolutionary paradigm shift to the field of software engineering [12, 14, 24, 32, 59]. These techniques make the vision of “Requirements as Code” increasingly feasible [60]. Consequently, the focus of both industry and academia is shifting from simple code completion to higher-level tasks (i.e., the end-to-end transformation of Natural Language Requirements (NLRs) into _repository-level code generation_ ) [10, 30, 38, 47, 58].

Existing studies mainly focus on building automated frameworks based on multi-agent collaboration [30, 47], in which different agents play different roles and collaborate to simulate the entire Software Development Life Cycle (SDLC). While these studies have demonstrated progress in the end-to-end transformation of Natural Language Requirements (NLRs) into repository-level code, they still face the following two limitations.

**_1) Simplified Development Scenarios._** In real-world software development, requirements are typically documented in a structured and fine-grained form, among which use cases are one of the most prevalent formats for requirements specification. An empirical study surveying requirement specifications across 12 companies finds that 33% of interviewees adopt use cases as requirement specifications, demonstrating the widespread application of use cases in real-world software projects [21]. Such requirements described in use cases typically contain _multiple functional points and rich semantic constraints_ . However, existing studies mainly focus on development scenarios with simple semantics and structures, such as code generation based on single-sentence natural language instructions or incomplete code snippets (e.g., HumanEval [10] and MBPP [5]). _These research scenarios differ substantially from real-world requirements in terms of task complexity._

**_2) Absence of Traceability._** During the development and maintenance of software systems, there are numerous software artifacts (e.g., requirements, design models, and source code) that need to be managed [23]. Traceability allows requirements to be traced to related design models and code, facilitating a clear understanding of artifact relationships and improving software maintainability [60]. Existing studies rarely consider the critical role of traceability throughout the Software Development Life Cycle. _Without traceability, semantic deviations and functional omissions may arise during cross-stage transformations of various artifacts_ , such as requirements, design models, and code implementations. This undermines the completeness, reliability and maintainability of code generation in complex development scenarios.

**Our work.** To address the preceding two limitations, we propose TraceDev, a novel **Trace** abilitydriven multi-agent Framework for requirements-to-code **Dev** elopment. Specifically, TraceDev distinguishes itself from existing studies through two key features: **_1) Suitable for complex development scenarios._** TraceDev is specifically designed for complex development scenarios, leveraging use cases composed of multiple function points as requirements rather than simple descriptions. It achieves repository-level code generation<sup>1</sup> by comprehending the full scope of the use case, rather than generating isolated functions. **_2) Traceability Graph construction_**

1Repository-level code generation in this paper refers to generating a system-level implementation for a complete use-case, consisting of multiple collaborating code files.

**_and utilization._** TraceDev constructs a heterogeneous traceability graph linking requirements, design models, and code artifacts during the development process. The traceability graph enables automated detection of unimplemented or incorrectly implemented requirements, _supporting reliable repository-level code generation in complex development scenarios_ . Meanwhile, it also serves as a structured context for managing software artifacts, _providing an efficient memory management mechanism for Multi-Agent Systems_ .

To support the preceding two features, TraceDev adopts a multi-agent framework composed of role-specific agents. It employs five agents: Requirement Refiner, Designer, Developer, Tester, and Validator, which are responsible for requirement refinement, design modeling, code implementation, testing, and requirement traceability, respectively. These agents work together to simulate the Software Development Life Cycle (SDLC). In particular, the Validator Agent constructs and maintains a traceability graph to preserve consistency across various artifacts. It also provides an efficient shared memory for all agents to support continuous validation and iterative refinement.

To comprehensively assess the effectiveness of TraceDev, we evaluate TraceDev using two widely adopted datasets in the Requirement Engineering (RE) domain, i.e., ETOUR and SMOS [9], which include 125 use cases. We compare TraceDev with two state-of-the-art approaches, ChatDev [47] and MetaGPT [30]. The evaluation covers three complementary dimensions: automatic evaluation, human evaluation, and code-level statistical analysis. For automatic evaluation, two metrics are used: _semantic-coverage rate_ , which measures the coverage of semantic implementation, and _success rate_ , which measures the functional correctness of implementation. The experimental results show that TraceDev is effective in the end-to-end transformation of Natural Language Requirements (NLRs) into repository-level code. On the ETOUR dataset, TraceDev attains a semantic-coverage rate of 71.72%, surpassing ChatDev by 51.66% and MetaGPT by 75.14%, and a success rate of 53.63%, exceeding ChatDev by 129.19% and MetaGPT by 186.64%. A similar trend is observed on the SMOS dataset, where TraceDev achieves a success rate of 56.82%, surpassing the baselines by up to 340.80%. The main contributions of our work are summarized as follows:

- To the best of our knowledge, this work is the first to introduce the traceability graph into code generation. The traceability graph maintains consistency across various software artifacts and serves as a structured context for efficient memory management. Furthermore, our work focuses on complex development scenarios, where requirements are described in use cases with multiple functional points and rich semantic constraints.

- We propose TraceDev, a traceability-driven multi-agent framework with five specialized roles: Requirement Refiner, Designer, Developer, Tester, and Validator. These agents collaboratively automate the Software Development Life Cycle. Notably, the Validator Agent maintains a traceability graph and interacts with the other agents, supporting consistency validation and efficient memory management throughout the development process.

- We evaluated TraceDev on two representative datasets. Experimental results demonstrate that TraceDev outperforms the state-of-the-art baseline approaches, effectively generating high-quality repository-level code based on requirements.

## **2 Motivational Example**

In this section, we use ETOUR, an electronic tourism system, as a motivating example to illustrate the characteristics of requirements in complex development scenarios and the challenges arising from the absence of requirement traceability in software development.

## **2.1 Inadequacy of Existing Benchmarks for Complex Development Scenarios**

In the ETOUR system, requirements are documented in the form of use cases. Figure 1(a) presents a representative use case from the ETOUR system, namely ModifyCulturalHeritage. This use case is described in a structured and fine-grained form, consisting of a participating actor, entry conditions, a detailed flow of events, exit conditions, and quality requirements. A single use case contains multiple functional points and rich semantic constraints. Such use cases are prevalent in complex development scenarios because they provide a structured format for precisely representing functions, flows, and constraints [1].

However, existing approaches mainly focus on simplified development scenarios[30, 47]. As illustrated in Figure 1(b), current state-of-the-art approaches are evaluated on benchmarks that typically feature simple and coarse-grained inputs. For instance, ChatDev [47] introduces the SRDD (Software Requirement Description Dataset) benchmark, which consists of task-oriented software requirement descriptions. An example from the SRDD benchmark is Enemy_Eliminator, described as: “An action game where the player must eliminate a wave of incoming enemy forces using their shooting skills”. Similarly, MetaGPT [30] is evaluated on the SoftwareDev benchmark, which mainly contains simplified software development requirements (e.g., Create a Snake Game). In addition, public benchmarks such as HumanEval [10] and MBPP [5] mainly consist of function-level programming tasks, with each task covering only a single functionality.

Both simplified requirement descriptions, such as SRDD and SoftwareDev, as well as programming tasks like HumanEval and MBPP, focus only on single functionalities or coarse-grained tasks. However, these simplified tasks are insufficient to reflect the nature of requirements in complex development scenarios. **Consequently, there is an urgent need to develop approaches capable of handling complex development scenarios with real-world requirements (e.g., comprehensive and lengthy use cases).**

## **2.2 Absence of Requirement Traceability**

Figure 1(c) presents code generated by ChatDev [47] using Gemini-2.5-Flash [17], based on the use case example from the ETOUR dataset shown in Figure 1(a). Although the generated code appears to follow the main execution flow, it fails to fully cover all specified requirements. For instance, the entry condition “The agency has logged in” is omitted in the implementation. This observation indicates that existing LLM-based agents fail to ensure requirement completeness.

The root cause of this issue lies in the absence of requirement traceability throughout the generation process. As shown in Figure 1(d), when requirement traceability is absent, the generated code cannot be reliably traced back to individual requirements, making it difficult to detect missing or incorrectly implemented requirements. Especially during cross-stage transformations among heterogeneous software artifacts such as requirements, design, and code, semantic deviations or functional omissions are prone to occur, thereby severely undermining the completeness and correctness of the implementation. In contrast, when requirement traceability is maintained, each requirement can be systematically traced and verified against the generated code, enabling the identification of missing or incorrect implementations and supporting targeted refinement.

**Therefore, it is essential to establish requirement traceability to ensure completeness, correctness, and reliability in real-world software development.**

## **3 TraceDev**

In this section, we propose TraceDev, a traceability-driven multi-agent framework that enables end-to-end repository-level code generation from Natural Language Requirements (NLRs) described in use cases. We first present the overview of TraceDev and then describe its details.

Proc. ACM Softw. Eng., Vol. 3, No. ISSTA, Article ISSTA080. Publication date: October 2026.

<!-- Start of picture text -->
Use case name: ModifyCulturalHeritage  SRDD from ChatDev<br>Description: Change data of a cultural object in the system.  Task Name: Enemy_Eliminator<br>Participating Actor: initialization Agency Operator  Task Prompt: An action game where the player must eliminate a wave<br>Entry Operator conditions: The agency has logged .  of incoming enemy forces using their shooting skills.<br>Flow of events User System:<br>1. View the list of cultural goods as a result of the ...... SoftwareDev from MetaGPT<br>2. Load the data of the cultural and displays the form for editing.  Task Name: Snake game<br>// Step3 – 4 omitted for brevity......<br>5. Confirm the operation.  Task Prompt: Create  a snake game.<br>6. Stores the modified data of the cultural.  HumanEval / MBPP<br>Exit conditions: The notification system has been changing ......<br>Interruption of the connection to the server ETOUR.  def is_prime(n):<br>Quality requirements: """Return true if a given number is prime, and<br>The system requirements blocks of input controls in the form once ...... false otherwise."""<br>(a) A Use Case Example from ETOUR (b) Benchmarks Used by ChatDev and MetaGPT<br>ModifyCulturalObjectApp.java Without traceability, How to detect?<br>private void setupLayout() { ❌ Missing Requirement<br>// Step 1: Set up the form layout.<br>} Requirements Design Code<br>private void selectedItemChanged() {<br>// Step 2: Load the data of the selected cultural object.<br>} Req-1<br>code<br>private void submitChanges() { The agency has logged<br>// Step 3: Collect data from the form. functional omission<br>// Step 5: User confirmed the operation<br>// Step 6: Stores the modified using the service.<br>} Req-2 code<br>CulturalObjectService.java Load the data<br>public void updateCulturalObject(CulturalObject semantic deviation<br>culturalObject) {<br>// Step 4: Verify the data entered.<br>// ... omitted for brevity... Req-3 code<br>} Verify the data entered<br>(c) Code Generated by ChatDev (Gemini-2.5-Flash) (d) Effect of Requirement Traceability<br><!-- End of picture text -->

Fig. 1. The motivation example.

## **3.1 Overview**

As illustrated in Figure 2, TraceDev takes a use case as input, which describes the system’s behavior under various conditions in response to requests from a user [33]. TraceDev simulates the Software Development Life Cycle by leveraging multiple LLM-based agents. These agents collaboratively transform the refined use case into a series of software artifacts through specialized roles, including a **Requirement Refiner** for eliminating terminology inconsistency and semantic ambiguity in use case, a **Designer** for generating class and sequence diagrams, a **Developer** for code generation, a **Tester** for test case construction and execution, and a **Validator** for maintaining the traceability graph to assess consistency and completeness across different artifacts.

Through the multi-agent collaboration, TraceDev automates the end-to-end software development process, encompassing requirement refinement, system design, code generation, and testing. It iteratively enhances the reliability of artifacts through test execution and the maintenance of a traceability graph, ultimately supporting more automated and reliable software development

## **3.2 Requirement Refiner Agent**

In TraceDev, the Requirement Refiner Agent is responsible for resolving terminological inconsistencies and semantic ambiguities in original use cases. As illustrated in Figure 2, it acts as a preprocessor that takes original use cases as input and produces refined use cases with unified terminology and explicit semantics.

We analyze ETOUR and SMOS, two widely recognized datasets in the requirements domain, and identify **_the following challenges_** :

<!-- Start of picture text -->
Refined Use Case Designer Requirement Refiner<br>Name: ------------------<br>Description: -----------Actors: ----------------- <UseCaseFile> ::= ----------------<br>Use Case Entry Conditions: ----Flow of Events: ------Exit Conditions: ------Quality: ---------------- Class Diagram Sequence Diagram Refined CaseUse  Use CaseOriginal <Header> ::= ”UsecaseName:”----------------“Description:”--------------------“Actors:” ----------------------------------------------------------------<br>Design Quality Formal Syntactic<br>Models Report Constraint<br>Validator<br>Traceability Graph Formal Check<br>Refined Use Case<br>Requirement Designer Traceability Graph Maintain Name: ------------------Description: -----------Actors: -----------------Entry Conditions: ----Flow of Events: ------Exit Conditions: ------Quality: ---------------- Refined CaseUse  Refined Use CaseName: ------------------Description: -----------Actors: -----------------Entry Conditions: ----Flow of Events: ------Exit Conditions: ------Quality: ----------------<br>Refiner<br>link missing link<br>Validate Class Sequence  Tester<br>Diagram Diagram Verified Refined Use Case<br>Code Name: ------------------<br>Validator VerifiedOutput QualityReport Code Description: -----------Actors: -----------------Entry Conditions: ----Flow of Events: ------Exit Conditions: ------Quality: ---------------- Code<br>Verified Generated Quality<br>Design Models Code Report<br>Error<br>Developer Report CommandPreset GeneratedCommand<br>Developer Tester Resolve<br>Class Diagram Sequence Diagram Code Error Execution Test Cases<br><!-- End of picture text -->

Fig. 2. An overview of TraceDev.

- **Challenge 1: Terminology Inconsistency.** Although the use case specification proposed by Alistair Cockburn has been widely recognized as a standard [16], real-world software systems commonly exhibit variations in the naming of core use case terminology (e.g., names, actors, preconditions, and main flows). As illustrated in Figure 3, when describing the main execution flow, SMOS uses Events Sequence, whereas ETOUR uses Flow of Events. Similarly, actor fields are labeled as Actors by SMOS and Participating Actor by ETOUR, respectively. Such terminology inconsistencies limit the applicability of automated tools, particularly when requirements are extracted from a use case as nodes using terminology-based rules or regular expressions.

- **Challenge 2: Semantic Ambiguity.** Even if terminology is aligned, a more severe issue lies in the ambiguity of natural language descriptions. As illustrated in Figure 3, in the Login use case from SMOS , Step 1 states, “Check that username and password have length ≥ 5...”. This sentence omits the acting subject, making it ambiguous whether the validation is performed by the system or by the user. Similarly, in the ETOUR, Step 1

- “View the list of CulturalHeritage...” lacks an explicit subject (implicitly the actor). Without resolving these ambiguities, the downstream Designer Agent might incorrectly assign responsibilities (e.g., generating system operations within user classes), leading to logical errors in the generated class diagrams and sequence diagrams.

To address the two challenges, the Refiner Agent performs the following two key mechanisms. **(1) Schema Alignment and Subject Inference.** As illustrated in Figure 3, a formal syntactic constraint based on Alistair Cockburn’s detailed use case specification [16] is injected into the LLM prompt. Guided by this constraint, the LLM performs two tasks in the refinement process. First, it interprets the semantics of the original use case and normalizes the terminology into a standardized schema. For example, terminologies such as "Entry Operator Conditions" or "Preconditions" are unified into "Entry Conditions". Second, the LLM infers missing subjects from contextual

<!-- Start of picture text -->
Use case name: DeleteCulturalHeritage<br>Description: Delete a cultural object in the system.  ETOUR Name: Actors: Loginregistered user SMOS<br>Participating Actor: initialization Agency Operator<br>Description: allows a user to log in to the system<br>Entry Operator conditions: The agency has logged.  Preconditions:<br>Flow of events User System:<br>The user is not logged in to the system, the user has username and<br>1 View the list of CulturalHeritage as a result of the use case……<br>password fills out and submits the form for the login<br>// Step2 – 3omitted for brevity......<br>4 Delete the cultural choice.  Events sequence User System<br>1. Check that username and password have length> = 5 ……<br>Exit conditions: The system shall notify the successful elimination of the<br>cultural.  // Step2 omitted for brevity......<br>3. If the search was successful, the user is logged in to the system<br>// …… omitted for brevity ...... Postconditions:<br>Quality requirements: The system requirements blocks of input controls on<br>• The system displays the registered user workspace<br>receipt of confirmation of cancellation to avoid multiple submissions before<br>• Interruption of the connection to the SMOS server<br>the end of the operation.<br>You are Requirement Refiner, an intelligent agent specialized in refining software requirements into a formal use case format.<br># Task<br>Given a Formal Syntactic Constraint and an original use case description, your job is to refine the use case so that it strictly follows the constraint.<br># Instructions<br>1. Strictly follow the Formal Syntactic Constraint for all output<br>2. ...... 5*)+60 )7 %89:2*8+8/0 %872/8* <=8/0<br># Input<br>## Formal Syntactic Constraint<br><UseCaseFile>               ::= <Header> <EntryBlock> <MainFlowBlock> <ExitBlock> <QualityBlock><br><Header>                      ::= "UsecaseName:" <Verb> <NounPhrase> <NewLine><br>"Description: The goal of this use case is to allow" <ActorName> "to" <Action> <Entity> "in order to" <BusinessValue><br><NewLine><br>"Actors:" <ActorName> <NewLine><br><EntryBlock>                 ::= "Entry Conditions:" <NewLine> <StateList><br><StateList>                   ::= <StateCondition> { <NewLine> <StateCondition> }<br><StateCondition>  ::= <Entity> "IS" <State> | <Entity> "HAS" <Attribute> Formal Syntactic Constraint<br><MainFlowBlock>  ::= "Flow of Events:" <NewLine> <InteractionSequence><br><InteractionSequence> ::= <InteractionStep> +<br><InteractionStep>        ::= <StepID> "." <Description><br><ExitBlock>  ::= "Exit Conditions:" <NewLine> <ExitList><br><ExitList>   ::= <Description> { <NewLine> <Description> }<br><QualityBlock>              ::= "Quality Requirement:" <NewLine> <Description><br>## Original Use Case<br><!-- End of picture text -->

Fig. 3. A comparison of ETour and SMOS use cases, along with the Requirement Refiner Agent’s prompt that contains a formal syntactic constraint.

information and rewrites sentences into atomic ⟨Subject + Verb + Object⟩ forms. For example, “Check that...” is transformed into “The system checks that...”. By performing schema normalization and subject inference during use case refinement, the Requirement Refiner Agent ensures that the refined use cases are both semantically consistent and grammatically complete.

**(2) Iterative Formal Verification.** The Refiner Agent employs a syntactic parser to automatically check whether the refined use case satisfies the predefined Formal Syntactic Constraint. If a violation is detected, a feedback loop is initiated to prompt the LLM to regenerate until the output passes the formal check. This mechanism ensures that only structurally valid and unambiguous use cases are passed to downstream agents.

By introducing the Requirement Refiner Agent, we effectively bridge terminological gaps between projects and eliminate semantic ambiguities, ensuring that the downstream Designer Agent can perform modeling based on precise and unambiguous requirements.

## **3.3 Designer Agent**

As illustrated in Figure 2, in TraceDev, the Designer Agent takes the refined use case as input and generates design models, including class diagrams and sequence diagrams.

In real-world software development, software design constitutes a bridge between the requirements and the implementation [56]. Directly converting natural language requirements into programming code often results in code that is poorly structured and difficult to maintain. To address the challenge, we introduce a Designer Agent, which allows TraceDev to establish the architectural skeleton and interaction logic before delving into implementation details. By decoupling structural

ISSTA080:8 Mingyu Chen, Yakun Zhang, Zihao Xie, Yixing Luo, Jinrui Xu, Cuiyun Gao, Kaiqi Zhao, and Yunming Ye

Fig. 4. A class diagram generated by TraceDev using Gemini-2.5-Flash. Due to space limitations, only a subset of the diagram is shown. The diagram is based on the use case from Figure 3.

Fig. 5. A sequence diagram generated by TraceDev using Gemini-2.5-Flash. Due to space limitations, only a subset of the diagram is shown. The sequence diagram is based on the use case from Figure 3.

**Algorithm 1:** Collaborative Code Generation and Verification Process

<!-- Start of picture text -->
Input : Refined Use Case U, Design Artifacts D (Class and Sequence Diagrams),<br>Maximum retry limit  𝐾<br>Output: Verified Executable Code C 𝑓𝑖𝑛𝑎𝑙<br>1 Initialize retry counter  𝑖𝑡𝑒𝑟 ← 0;<br>2 C ← GenerateCode(D);<br>3 T ← GenerateTests(U ,  C , );<br>4 𝑖𝑡𝑒𝑟 ← 0;<br>5 while  𝑖𝑡𝑒𝑟 < 𝐾 do<br>6 𝑝𝑎𝑠𝑠,  L 𝑙𝑜𝑔 ← Execute(C ,  T , );<br>7 if  𝑠𝑡𝑎𝑡𝑢𝑠 =  𝑡𝑟𝑢𝑒 then<br>// All tests passed return  C<br>8 F ← Extract failure information from L 𝑙𝑜𝑔 ;<br>9 C ← SelfCorrect(C ,  F ,  D , ,) 𝑖𝑡𝑒𝑟 ← 𝑖𝑡𝑒𝑟 + 1;<br>10 return  C // Return latest version with warning if max retries reached<br><!-- End of picture text -->

definition from code implementation, the Designer Agent can specialize in capturing the structure and interactions of the system, improving the modularity and maintainability of the system.

To provide a complete description of the system’s structure and behavior, the Designer Agent generates two complementary UML diagrams in PlantUML code:

- **Class Diagram:** As illustrated in Figure 4, a class diagram defines the static architecture of the system. The LLM analyzes noun phrases within the use case to identify Classes, Attributes, and Methods, as well as Inheritance and Association Relationships. This ensures that the generated code adheres to object-oriented structural principles.

- **Sequence Diagram:** As illustrated in Figure 5, a sequence diagram depicts the runtime interactions between objects. The LLM analyzes the flow of events in the use case and derives ordered interactions and message flows, thereby ensuring that the designed architectural behavior aligns with the intended execution order of the use case logic.

The Designer Agent bridges the abstraction gap between natural language requirements and code, enabling the LLM to establish a clear architectural skeleton and interaction logic in advance, thereby improving the modularity, structure, and maintainability of the generated code.

## **3.4 Developer & Tester Agents**

As illustrated in Figure 2 and Algorithm 1, after the Designer Agent produces design artifacts, the Developer Agent is responsible for code implementation, while the Tester Agent is responsible for test case generation and execution. Based on the execution results, the two agents collaboratively perform feedback-driven self-correction.

**Code Generation Based on Design Artifacts** . The Developer Agent takes the class diagrams and sequence diagrams in PlantUML code produced by the Designer Agent as input. These design artifacts are then injected into the prompt, guiding the LLM to generate code whose static structure and dynamic behavior are consistent with the provided UML models (Line 2 in Algorithm 1).

**Test Case Generation and Execution.** Following code generation, the Tester Agent takes the refined use case and the generated code as input and injects them into a prompt for the LLM. Based on this input, the LLM generates unit test cases that cover both main execution paths and exception handling scenarios. Subsequently, using LLM-generated command lines combined with manually preset commands, the Tester Agent automatically compiles the generated code and executes the test cases (Line 2 & 6 in Algorithm 1).

**Self-Correction via Feedback Loop.** Following test execution, if any failures are observed, the Tester Agent extracts execution feedback, including error messages and test outcomes (Line 9 in Algorithm 1). This feedback is forwarded to the Developer Agent, which regenerates corrected code (Line 10 in Algorithm 1). This feedback loop iterates with a predefined maximum number of retries to prevent unbounded correction (Line 5 in Algorithm 1).

## **3.5 Validator Agent**

In the software development life cycle simulated by TraceDev, the Refiner, Designer, and Developer Agents sequentially produce diverse artifacts, including refined use cases, design models, and code. However, semantic deviations or functional omissions can easily arise during cross-stage transformations of these heterogeneous artifacts. To address this challenge, the Validator Agent is introduced to construct a traceability graph to maintain the completeness and consistency of the end-to-end development process. As shown in Figure 2, the Validator Agent constructs a heterogeneous **traceability graph** that links the refined use cases from the Requirement Refiner Agent, the design models from the Designer Agent, and the generated code from the Developer Agent.

The traceability graph enables automatic identification of missing links, where requirements lack relevant design elements or design elements lack concrete code implementations. Meanwhile, it also serves as a structured context for managing software artifacts. _Consequently, the traceability graph serves as a robust foundation for large-scale code generation and an efficient memory management mechanism for Multi-Agent Systems._ Based on this graph, the Validator Agent identifies inconsistencies between artifacts, generates a quality report, and passes targeted feedback to the Designer or Developer Agents, thereby guiding iterative refinement.

_3.5.1 Traceability Graph._ We first introduce how the traceability graph is constructed and then highlight its key benefits in repository-level code generation.

**Traceability Graph Construction.** To assess traceability completeness, the Validator Agent constructs a graph over heterogeneous software artifacts. The construction process of the traceability graph is detailed in Algorithm 2. Figure 6 presents a traceability graph generated by TraceDev using Gemini-2.5-Flash based on the ETOUR use case from Figure 3. Formally, the traceability graph is defined as a directed graph _𝐺_ = ( _𝑉, 𝐸_ ), where the node set _𝑉_ represents artifact entities, and the edge set _𝐸_ represents traceability links.

Specifically, the node set _𝑉_ is composed of three subsets extracted from different lifecycle stages. For requirements (U), we employ regular expressions to parse the refined use cases to

ISSTA080:10 Mingyu Chen, Yakun Zhang, Zihao Xie, Yixing Luo, Jinrui Xu, Cuiyun Gao, Kaiqi Zhao, and Yunming Ye

<!-- Start of picture text -->
Algorithm 2:  Traceability Graph Construction<br>input:  Refined Use Case U, Design Models D, Generated Code C<br>output:  Traceability Graph G( 𝑉, 𝐸 )<br>1 𝑉𝑟𝑒𝑞 ← ExtractNodes(U) // Actors, Entry/Exit Conditions, Steps in Flow of Events and<br>Quality Requirement<br>2 𝑉𝑑𝑒𝑠𝑖𝑔𝑛 ← ExtractNodes(D) // Classes, Methods, Relations, Messages<br>3 𝑉𝑐𝑜𝑑𝑒 ← ExtractNodes(C) // Code Files<br>4 Initialize G with  𝑉 ← 𝑉𝑟𝑒𝑞 ∪ 𝑉𝑑𝑒𝑠𝑖𝑔𝑛 ∪ 𝑉𝑐𝑜𝑑𝑒 and  𝐸 ←∅;<br>5 foreach  node 𝑢 ∈ 𝑉𝑟𝑒𝑞 do<br>// Query LLM to identify correlation via constructed prompts<br>6 𝑑𝑡𝑎𝑟𝑔𝑒𝑡 ← LLM_SemanticMatch( 𝑢,𝑉𝑑𝑒𝑠𝑖𝑔𝑛 );<br>7 if  𝑑𝑡𝑎𝑟𝑔𝑒𝑡 ≠ ∅ then<br>// create edge from requirement to design models<br>8 𝐸 ← 𝐸 ∪{( 𝑢 → 𝑑𝑡𝑎𝑟𝑔𝑒𝑡 )};<br>9 foreach  node 𝑑 ∈ 𝑉𝑑𝑒𝑠𝑖𝑔𝑛 do<br>// verify syntactic implementation via AST parsing<br>10 𝑐𝑡𝑎𝑟𝑔𝑒𝑡 ← AST_SyntacticMatch( 𝑑,𝑉𝑐𝑜𝑑𝑒 );<br>11 if  𝑐𝑡𝑎𝑟𝑔𝑒𝑡 ≠ ∅ then<br>// create edge from design models to generated code<br>12 𝐸 ← 𝐸 ∪{( 𝑑 → 𝑐𝑡𝑎𝑟𝑔𝑒𝑡 )};<br>13 return  G( 𝑉, 𝐸 );<br>requirement_5<br>Requirement Nodes Flow of Events: 3. The Agency Operator confirms the operation.<br>Class DeleteCulturalObjectPresenter Class AgencyOperatorView<br>Design Nodes<br>Message6:View --> Presenter : userConfirmed : boolean alt userConfirmed is true (Step 3. Agency Operator confirms)<br>AgencyOperatorViewImpl.java AgencyOperatorView.java<br>Code Nodes<br>DeleteCulturalObjectPresenter.java CulturalObjectRepository.java<br><!-- End of picture text -->

Fig. 6. A traceability graph generated by TraceDev using Gemini-2.5-Flash. Due to space limitations, only a subset of the graph is shown for clarity. The traceability graph is based on the ETOUR use case from Figure 3.

extract semantic entities such as actors, entry/exit conditions, flow steps, and quality requirements (Line 1 in Algorithm 2). For design models (D), we analyze the structural representations to identify classes, methods, relations, and messages (Line 2 in Algorithm 2). Finally, for generated code ( _𝐶_ ), each generated code file is modeled as a node (Line 3 in Algorithm 2). The set _𝑉_ is the union of these extracted subsets, as shown in line 4 of Algorithm 2.

The establishment of traceability between artifacts is divided into two main phases:

_(1) Requirement-to-Design Tracing._ As shown in lines 5–8 of Algorithm 2, the LLM analyzes each requirement element in the refined use case and identifies relevant design entities from the

Class and Sequence Diagrams. If a relevant logical representation is found in the design models, a directed edge is established from the requirement node to the design node.

_(2) Design-to-Code Tracing._ As shown in lines 9–12 of Algorithm 2, this phase verifies whether the design elements are implemented in the generated code. Specifically, the Validator Agent uses Abstract Syntax Tree (AST) parsing [54] to analyze the generated code, identifying concrete implementations related to the entities in the design models. When a matching definition or method call is found, a directed edge is established from the design node to the code node.

**Memory Management Based on Traceability Graph.** Beyond assessing traceability completeness, the traceability graph also serves as a structured context for managing software artifacts. In repository-level code generation, artifacts (e.g., requirements, design models, and code) are often large in scale, making it costly to directly incorporate entire artifacts into the model context. To address this challenge, the traceability graph is used to provide a compressed representation of the context. Specifically, the Validator Agent extracts only the key semantic and structural elements from requirements, design models, and code, and organizes them in the form of nodes and edges. In this way, large-scale artifacts are transformed into a compact and interpretable graph-based representation. This representation preserves the core dependencies among artifacts while significantly reducing the overall context size.

_3.5.2 Iterative Refinement via Multi-agent Interaction._ To ensure traceability completeness, the Validator Agent interacts with the Designer Agent and the Developer Agent during the design and coding phases, respectively. Specifically, the Validator Agent automatically traverses the traceability graph to identify missing edges, including both requirement-to-design and design-to-code links. These missing links are then injected into prompts for the LLM, which generates a quality report highlighting potential defects. The report is subsequently provided as targeted feedback to the Designer Agent and the Developer Agent to guide corrections in the design and code artifacts. This process is iterated with a maximum number of iterations enforced to prevent infinite loops, enabling progressive improvement of traceability completeness across various artifacts.

## **4 Experimental Setup**

To comprehensively evaluate TraceDev, we answer research questions focusing on three key perspectives. First, we assess the effectiveness of TraceDev by comparing it with two state-of-the-art multi-agent approaches on two representative datasets, using Gemini-2.5-Flash [17] and DeepSeekV3.2 [18] as foundation models. These two models represent state-of-the-art coding and reasoning performance during the experimental period while offering complementary cost-efficiency. Second, we analyze the contribution of each agent within TraceDev through ablation studies to understand their individual impacts on overall performance. Third, we evaluate the efficiency of TraceDev in comparison with the two baseline approaches. Details are as follows.

**RQ1:** How effective is TraceDev compared with state-of-the-art multi-agent approaches? **RQ2:** How does each agent contribute to the overall performance of TraceDev?

**RQ3:** How efficient is TraceDev compared to baseline approaches?

## **4.1 Datasets**

Our evaluation is conducted using two real-world system datasets, eTour and SMOS. Table 1 represents a summary of the two datasets. The two selected datasets are provided by the Center of Excellence for Software & Systems Traceability (CoEST) [9] and cover different application domains, including education and tourism. Each dataset contains multiple use cases, and each use case is implemented by multiple code files that together form a code repository.

Following prior works [41, 62], we leverage the use cases and ground-truth implementations provided by the datasets. Based on these, we construct evaluation tasks using test case generation

Table 1. The datasets used for evaluation.

|Dataset|Domain|Requir|ement|Evaluation|
|---|---|---|---|---|
|||Type|Number|Test Case|
|eTour|Tourism|Use Case|58|962|
|SMOS|Education|Use Case|67|1179|

You are a senior software testing expert. # Task Given the **use case** and **Java code**, generate structured **test case suites** in JSON format. # Instructions: 1.Ensure statement coverage: every statement in the Java class is exercised by at least one test case. 2.Ensure branch coverage: every conditional branch is tested. 3.Ensure functional coverage: every function described in the use case is tested by at least one test case. 3.All fields must be natural language only, no Java code or line references. 4.Output only a valid JSON array, no extra text or explanations. 5.Include a variety of test types: typical cases, edge cases, and invalid/exception-triggering cases. # Input Use Case: {usecase_text} Java Class: {java_code} # Output Format [ { "test_name": "a meaningful and unique name for the test case", "purpose": "a concise description of the test intent", "input_data": "a natural-language description of all relevant setup data, initial conditions, or input values", "procedure": "a natural-language description of the steps executed during the test", "expected_result": "the intended functional outcome of the test’”, "semantic_explanation": "a natural-language explanation of the test case" } , …. ] Begin generate structured **test case suites** in JSON format now.

Fig. 7. The prompt for LLM-guided test case generation using use cases and ground-truth code.

to assess the semantic and functional consistency between the generated code and the ground-truth code. Specifically, in the ETOUR and SMOS datasets, we first inject the use cases along with the relevant ground-truth code into the prompt (see Figure 7), guiding the LLM in generating test cases. The generated test cases are designed to achieve statement and branch coverage and to test all functional points in the use case, providing a comprehensive verification of the system’s functional behavior. To reduce the risk of test incorrectness, we retain the test cases that pass on ground-truth code. In total, 962 test cases are generated for ETOUR and 1,179 for SMOS.

## **4.2 Baselines**

To demonstrate the effectiveness of TraceDev, we compare it with the following baselines.

- **ChatDev** [47] is a communicative multi-agent framework that leverages a “chat chain” and role specialization to enable LLM agents to cooperatively execute core software lifecycle phases, including design, implementation, and testing.

- **MetaGPT** [30] is a multi-agent framework that assigns agents professional roles (e.g., Product Manager, Architect, Engineer, and QA Engineer) and embeds standardized operating procedures (SOPs) into agent collaboration to guide software development workflows.

## **4.3 Metrics**

To comprehensively evaluate the performance of TraceDev and the selected baselines, we focus on three complementary dimensions, which are automatic evaluation, human evaluation and statistical analysis. Details are as follows.

_4.3.1 Automatic Evaluation._ Following prior work [41], we adopt two metrics to evaluate generated code from both **semantic presence** and **functional correctness** . The evaluation is conducted on the generated test cases, consisting of 962 tasks in eTour and 1,179 tasks in SMOS. Details of the test case generation process can be found in Section 4.1. The evaluation metrics are as follows:

- **Semantic-coverage Rate** measures how well functions are semantically implemented. This metric verifies whether the generated code logically implements the target functionality. Specifically, we adopt a LLM-as-a-Judge mechanism. To mitigate the variability of single-round judgments, we perform three independent rounds of judgment by the LLM and determine the final decision through majority voting. If the majority of judgments indicate correctness, the generated code is considered to implement the target semantics; otherwise, it is considered incorrect. This approach effectively reduces occasional errors and hallucinations in model evaluation, ensuring the stability of semantic judgments.

- **Success Rate** measures the functional correctness of implementation. For test cases that pass semantic verification, we adapt and execute them against the generated code to evaluate functional correctness. This aligns the evaluation with realistic software testing practices.

Additionally, to ensure fairness and reproducibility of the evaluation, we develop automated execution scripts to drive the entire evaluation process. DeepSeek-V3.2 [18] is used as the foundation model for automated evaluation due to its high cost-effectiveness and computational efficiency.

_4.3.2 Human Evaluation._ While automated evaluation provides quantitative metrics, it remains insufficient to fully reflect the code’s executability and alignment with the requirements. Therefore, following prior works [30, 62], we use human evaluation to further assess the performance of the generated code, focusing on the following metric:

The metric **Executability** evaluates whether the generated code is completely incorrect or meets the requirements to some extent. Each code sample is rated on a scale from 1 to 4:

- 1: The generated code fails to compile or cannot execute.

- 2: The generated code executes but may not meet most workflow requirements.

- 3: The generated code executes and mostly aligns with the requirements.

- 4: The code executes and perfectly satisfies all requirements.

For human evaluation, we invite three experienced software developers with at least four years of programming experience to participate in the assessment. Each participant independently reviews the generated code and evaluates it according to a predefined set of criteria. To reduce individual bias, we provide detailed evaluation guidelines and aggregate the final results by averaging the scores across all evaluators.

_4.3.3 Statistical Analysis._ We analyze the scale and statistics of the generated code to distinguish minimal solutions from more complete, realistic implementations. The metrics are as follows:

- **File Count:** the number of valid code files, reflecting the modularity of the code.

- **Normalized LOC:** effective lines of code after removing comments, docstrings, and blank lines, used to measure implementation size.

- **Code Token Count:** the number of tokens in the normalized code, measured using a standard tokenizer, reflecting the lexical complexity and richness of implementation details.

ISSTA080:14 Mingyu Chen, Yakun Zhang, Zihao Xie, Yixing Luo, Jinrui Xu, Cuiyun Gao, Kaiqi Zhao, and Yunming Ye

Table 2. Evaluation results of baselines and TraceDev on two datasets using Gemini-2.5-Flash and DeepseekV3.2. “Cov.” denotes semantic-coverage rate and “Success” denotes success rate. “Files”, “LOC”, and “Tokens” denote the number of code files, normalized lines of code, and code token count, averaged per use case.

|**Dataset**|**Model**|**Approach**|Automati|c Evaluation|Human Evaluation|Stat|istical A|nalysis|
|---|---|---|---|---|---|---|---|---|
||||Cov.(%)|Success(%)|Executability|Files|LOC|Tokens|
|||ChatDev|47.29%|23.40%|2.8|4.81|308.21|2274.47|
|ETOUR|Gemini-2.5-Flash|Metagpt|40.95%|18.71%|2.26|4.88|253.00|1873.41|
|||**TraceDev**|**71.72%**|**53.63%**|**3.60**|12.35|408.77|3278.81|
|||ChatDev|42.49%|24.74%|2.46|5.57|342.63|2543.30|
|SMOS|Gemini-2.5-Flash|Metagpt|37.40%|12.89%|2.26|4.79|288.96|2171.52|
|||**TraceDev**|**70.05%**|**56.82%**|**3.66**|13.75|427.37|3350.27|
|||ChatDev|41.58%|16.52%|2.9|4.07|380.83|2720.16|
|ETOUR|DeepSeek-V3.2|Metagpt|37.01%|20.01%|2.46|3.60|463.64|3503.79|
|||**TraceDev**|**54.78%**|**47.19%**|**3.63**|15.11|416.02|2564.47|
|||ChatDev|31.46%|16.80%|2.6|3.75|330.75|2377.90|
|SMOS|DeepSeek-V3.2|Metagpt|33.41%|16.01%|2.03|2.53|450.94|3374.47|
|||**TraceDev**|**58.60%**|**44.78%**|**3.66**|14.76|403.45|2444.03|

## **4.4 Implementation Details**

For the baseline approaches, we directly run their publicly available open-source implementations, making only the necessary adaptations to the LLM API interfaces while keeping all other implementations and parameter settings unchanged to ensure a fair comparison. For temperature configuration, we follow the original settings of each framework whenever available. Specifically, ChatDev uses a temperature of 0.2, TraceDev uses a temperature of 0 to improve reproducibility, and MetaGPT adopts its dynamic temperature mechanism. Following prior work [36], we additionally set the temperature to 0 for DeepSeek-V3.2 during automated evaluation to reduce output randomness.

The maximum number of iterations for repairing missing traceability links is set to three, and up to five remediation attempts are allowed for test failures. These values are determined empirically: we conduct experiments on a subset of the datasets (about 20% of the use cases) and find that these settings achieve a good balance between repair effectiveness and computational cost. All experiments are conducted on a server equipped with two Intel Xeon Silver 4310 CPUs, 1 TB of RAM, running Ubuntu 22.04.5 LTS, and six NVIDIA RTX A6000 GPUs each with 48 GB memory.

## **5 Evaluation**

## **5.1 Effectiveness of TraceDev (RQ1)**

**Experimental Design.** To evaluate the effectiveness of TraceDev, we compare TraceDev with the baselines (i.e., ChatDev [47] and MetaGPT [30]) on the ETOUR and SMOS datasets using Gemini-2.5-Flash [17] and Deepseek-V3.2 [18]. For human evaluation, we randomly sample 20 use cases (10 cases from each dataset) to conduct a manual assessment of the generated code.

**Experimental Results.** Table 2 shows that TraceDev outperforms the baselines across various datasets and models. For human evaluation, we adopt Krippendorff’s alpha reliability coefficient [29] to measure the inter-rater agreement among multiple evaluators. The overall coefficient is 0.940, indicating excellent agreement. We have three observations from Table 2.

TraceDev: A Traceability-Driven Multi-agent Framework for Requirement-to-Code Development

<!-- Start of picture text -->
TraceDev Without Refiner Without Designer Without Tester Without Validator<br>54.78% 47.19% 15.11 416.02 2564.47<br>43.13% 28.27% 14.47 398.44 2433.4<br>45.21% 36.79% 4.82 196.67 1337.23<br>40.64% 13.92% 14.35 409.26 2497<br>39.91% 28.37% 11 315.91 1952.89<br>Semantic-Coverage Rate Success Rate File Count Normalized LOC Code Token Count<br>(a) Automatic Evaluation (b) Automatic Evaluation (c) Statistical Analysis (d) Statistical Analysis (e) Statistical Analysis<br><!-- End of picture text -->

Fig. 8. Ablation study. The <mark>“red bar”</mark> denotes the original TraceDev, while the <mark>“green bar” , “yellow bar” , “purple bar”</mark> , and <mark>“blue bar”</mark> denote TraceDev without the Refiner Agent, without the Designer Agent, without the Tester Agent, and without the Validator Agent, respectively.

**(1) In automatic evaluation, TraceDev demonstrates consistent advantages in semantic consistency and functional correctness.** Using Gemini-2.5-Flash, it achieves a semanticcoverage rate over 70% and a success rate above 53% on both datasets, significantly outperforming the baselines. This superiority remains when using DeepSeek-V3.2. On the ETOUR dataset, TraceDev attains a success rate of 47.19%, which is more than double the performance of ChatDev (16.52%) and MetaGPT (20.01%). A similar trend is observed on the SMOS dataset, where TraceDev maintains a success rate of 44.78%, whereas the baselines struggle to exceed 17%. These results indicate that TraceDev consistently achieves higher semantic consistency and functional correctness.

**(2) In human evaluation, TraceDev demonstrates superior and stable performance in executability.** It achieves high executability scores above 3.6 across all datasets and LLMs, where scores above 3 indicate successful execution and strong alignment with requirements. In contrast, the baselines generally score below 3.0. For instance, with Gemini-2.5-Flash on the SMOS dataset, TraceDev attains an executability score of 3.66, representing improvements of 48.8% and 61.9% over ChatDev and MetaGPT, respectively. When using DeepSeek-V3.2, TraceDev consistently maintains an executability score of 3.66, significantly outperforming MetaGPT, which achieves only 2.03.

**(3) In statistical analysis, TraceDev generates code that is generally larger in scale and higher in complexity.** Specifically, TraceDev produces more code files compared to the baselines. Taking the ETOUR dataset as an example, TraceDev generates over 12 code files per use case, which is more than three times the number produced by the baseline approaches. Regarding code volume, TraceDev generally produces high normalized Lines of code and code token counts. For example, with Gemini-2.5-Flash on the SMOS dataset, TraceDev achieves a high normalized LOC of 427.37 and a lexical complexity of 3,350.27 code tokens, substantially surpassing ChatDev and MetaGPT. These results indicate that TraceDev not only improves functional correctness but also tends to generate more complete and modular implementations, rather than simplified or minimal solutions. Notably, when using DeepSeek-V3.2, MetaGPT produces the largest code volume but only achieves a 16–20% success rate, suggesting that the code quality is low despite its large volume.

**Answer to RQ1:** TraceDev consistently outperforms baseline approaches in automatic evaluation, human evaluation, and code-level statistical analysis, generating more functionally correct, executable, and comprehensive code.

ISSTA080:16 Mingyu Chen, Yakun Zhang, Zihao Xie, Yixing Luo, Jinrui Xu, Cuiyun Gao, Kaiqi Zhao, and Yunming Ye

Table 3. Efficiency evaluation of TraceDev and baseline approaches.“Token Usage” denotes the average number of tokens consumed per use case, “Tim” represents the average execution time. “Files”, “LoC” and “Code Token” denote the number of code files, normalized lines of code, and code token count, respectively. “Time effect.” denotes the time effectiveness. The results for each approach are averaged across all use cases.

|**Dataset**|**Model**|**Approach**|Token Usage|Time(s)|Files|Loc|Code Token|Time effect.|
|---|---|---|---|---|---|---|---|---|
|ETOUR|Gemini-2.5-Flash|ChatDev<br>Metagpt|98,766<br>219,758|219.50<br>169.30|4.81<br>4.88|308.21<br>253.00|2274.47<br>1873.41|0.11<br>0.11|
|||**TraceDev**|**109,541**|**385.06**|**12.35**|**408.77**|**3278.81**|**0.14**|
|||ChatDev|109,601|261.94|5.57|342.63|2543.30|0.09|
|SMOS|Gemini-2.5-Flash|Metagpt|264,364|174.35|4.79|288.96|2171.52|0.07|
|||**TraceDev**|**91,403**|**325.56**|**13.75**|**427.37**|**3350.27**|**0.17**|
|||ChatDev|71,456|587.84|4.07|380.83|2720.16|0.03|
|ETOUR|DeepSeek-V3.2|Metagpt|276,610|502.65|3.60|463.64|3503.79|0.04|
|||**TraceDev**|**47,234**|**535.26**|**15.11**|**416.02**|**2564.47**|**0.09**|
|||ChatDev|62,393|555.53|3.75|330.75|2377.90|0.03|
|SMOS|DeepSeek-V3.2|Metagpt|193,318|327.33|2.53|450.94|3374.47|0.05|
|||**TraceDev**|**47,503**|**538.72**|**14.76**|**403.45**|**2444.03**|**0.08**|

## **5.2 Impact of Different Agents in TraceDev (RQ2)**

**Experimental Design.** We perform ablation studies to investigate the necessity of each agent in TraceDev, using the ETOUR dataset and the DeepSeek-V3.2 model.

**Experimental Results.** Figure 8 presents the ablation results under different agent-removal scenarios. Overall, we find that all agents are essential for achieving the best performance.

**(1) The Validator Agent maintains requirement traceability and semantic completeness.** Removing the Validator Agent leads to a noticeable drop in semantic-coverage rate, decreasing from 54.78% to 39.91%, the lowest among all variants. This indicates that without the Validator Agent identifying missing links through the traceability graph and facilitating iterative refinement, the generated code is prone to overlooking critical functionality.

**(2) The Tester Agent’s iterative feedback maintains execution correctness.** Removing the Tester Agent results in a dramatic drop in success rate to just 13.9%, the lowest across all variants. Notably, the lines of code ( LOC) generated by TraceDev without the Tester Agent are 409.26, very close to the 416.02 lines produced by the full framework. This indicates that simply generating more code is insufficient to guarantee execution correctness. Without the generate-test-refine loop, where the Developer and Tester agents iteratively collaborate to generate, test, and refine code, the code may appear complete but actually contains faults that prevent it from executing correctly.

**(3) The Designer Agent maintains structural modularity.** In code statistics analysis, TraceDev without the Designer Agent shows the most significant reduction in code scale. The number of code files drops from 15.11 to 4.82, and the normalized line of code (LOC) decreases from 416.02 to 196.67, a reduction of more than half. This demonstrates the crucial role of the Designer Agent in architectural planning. Without its high-level guidance, the system tends to generate simple, non-modular single-file scripts, limiting its ability to handle complex tasks.

**Answer to RQ2:** All agents are essential for TraceDev. Among all the agents, the Validator Agent maintains semantic completeness, the Tester Agent is critical for execution correctness, and the Designer Agent establishes structural modularity.

## **5.3 Efficiency of TraceDev (RQ3)**

**Experimental Design.** To assess efficiency, we evaluate execution time and token usage. Following prior works [3, 40], we further calculate _time effectiveness_ , defined as the ratio of success rate to execution time, where a high value indicates higher resource utilization efficiency.

**Experimental Results.** As shown in Table 3, TraceDev maintains consistent efficiency across various datasets and models. Based on Table 3, we achieve the following observations.

**(1) In token consumption, TraceDev consistently demonstrates excellent efficiency.** with DeepSeek-V3.2 on the ETOUR dataset, TraceDev achieves the lowest token usage across the two datasets, consuming only 47,234 tokens, which reduces token consumption by approximately 33% compared to ChatDev and 83% compared to MetaGPT. Using Gemini-2.5-Flash, TraceDev consumes less than half the tokens of MetaGPT on the SMOS dataset. Notably, with Gemini-2.5-Flash on the ETOUR dataset, TraceDev’s total token consumption (109,541) is slightly higher than that of ChatDev (98,766). However, TraceDev demonstrates higher code productivity, requiring only 268 tokens per line of code on average, compared to approximately 320 tokens per line for ChatDev.

**(2) In execution time, TraceDev maintains comparable efficiency.** Across all datasets and models, TraceDev achieves the highest time effectiveness. Although TraceDev requires more execution time than the baselines when using Gemini-2.5-Flash, this is mainly because it generates a larger number of valuable code tokens. For example, on the SMOS dataset with Gemini-2.5-Flash, TraceDev attains a time effectiveness of 0.17, outperforming ChatDev and MetaGPT by 88.89% and 142.86%. This indicates that the additional time is efficiently transformed into higher-quality code.

**(3) The time cost of TraceDev is primarily influenced by the Validator Agent,** which constructs a traceability graph across different artifacts and collaborates with the Designer Agent and Developer Agent through multiple iterations of “generate–validate–refine.” While introducing computational and interaction costs, this closed-loop mechanism ensures continuous self-correction, allowing TraceDev to enhance the reliability of the entire development process.

**Answer to RQ3:** TraceDev is superior in token efficiency and maintains comparable execution time to baseline approaches, demonstrating overall strong efficiency.

## **5.4 Threats to Validity**

**External Validity.** A primary threat to external validity is the generalizability to other datasets and foundation models. To mitigate the threat regarding the dataset, we utilize the ETOUR and SMOS datasets, which are widely recognized in the requirements engineering domain and simulate real-world industrial settings. Regarding model selection, we employed DeepSeek-V3.2 [18] and Gemini-2.5-Flash [17] as the foundation LLMs. These two models are representative in terms of code generation and reasoning capabilities.

**Internal Validity.** A potential threat to internal validity arises from possible errors in our implementation, prompt design, and experimental execution. To mitigate these threats, we have open-sourced our entire implementation, experimental data, and all prompt templates, facilitating external validation and community feedback for continuous improvement. As for the human evaluation, we invited three experienced developers and provided them with a clear and standardized evaluation process to minimize subjective bias.

**Construct Validity.** A possible threat to construct validity is related to evaluation metrics. To mitigate this threat, we evaluate the effectiveness of the generated code from three complementary aspects rather than relying on a single metric. Specifically, these aspects include automatic evaluation, human evaluation, and statistical analysis. All the evaluation metrics follow prior

ISSTA080:18 Mingyu Chen, Yakun Zhang, Zihao Xie, Yixing Luo, Jinrui Xu, Cuiyun Gao, Kaiqi Zhao, and Yunming Ye

Table 4. Evaluation results of TraceDev and baseline approaches using GPT-5-mini.

|**Model**|**Approach**|Automatic Evalu|ation|
|---|---|---|---|
|||Semantic-coverage Rate(%)|Success Rate(%)|
||ChatDev|43.06%|7.14%|
|GPT-5-mini|MetaGPT|37.96%|25.51%|
||**TraceDev**|**64.69%**|**51.84%**|

works [30, 41, 62], providing a reliable and objective basis for assessing the quality of code produced by both TraceDev and the baseline approaches.

## **6 Discussion**

**Practical Implications.** In requirement-driven software development, traceability plays a crucial role by linking requirements to their corresponding design and implementation [8, 34]. It helps reduce the complexity of various development tasks, such as change impact analysis [20, 28], bug localization [48], and software maintenance [42, 44]. As multi-agent systems gradually gain the ability to generate large-scale software projects, human engineers responsible for subsequent maintenance often face the “cold start” problem [6]. The cold start refers to the difficulty of understanding and operating a new system due to a lack of sufficient context or prior knowledge. Without traceability that links requirements to implementations, understanding the logic of code or locating bugs becomes a high-cognitive-load task [15, 25]. Existing code generation approaches mainly focus on functional correctness but neglect constructing traceability during generation. As a result, although the generated code may be useful, it lacks explicit links to the underlying requirements, which makes later maintenance difficult. However, according to related study[7], coding accounts for only about 20% of the software lifecycle while maintenance occupies roughly 80%. TraceDev provides clear guidance and support for this 80% maintenance phase, substantially reducing the effort required for understanding and iterative development.

**Generalizability across LLMs.** Our main experiments are conducted on Gemini-2.5-Flash and DeepSeek-V3.2, both of which demonstrate strong capabilities in code generation and reasoning during the evaluation period. To further assess the generalizability of our method, we additionally introduce an OpenAI model, _GPT-5-mini_ , for supplementary experiments. Given limited computational resources, we randomly sample 20% subsets from the ETOUR and SMOS datasets for evaluation. As shown in Table 4, TraceDev consistently outperforms all baseline methods using GPT-5-mini, exhibiting stable and consistent performance improvements. Specifically, TraceDev achieves 64.69% on the semantic-coverage rate and 51.84% on the success rate, outperforming the best baseline by 21.63% and 26.33%, respectively. These results indicate that the effectiveness of TraceDev does not depend on any specific large language model backbone, and it generalizes well across different model architectures with strong robustness.

**Impact of Traceability Graph Errors.** Since TraceDev’s iterative refinement relies on the traceability graph constructed by the Validator Agent, its accuracy directly affects the quality of the generated code. Traceability itself is a highly labor-intensive and costly task [49, 50]. Establishing perfectly accurate cross-artifact links in real-world development is inherently difficult, which is why prior work has extensively focused on automated traceability recovery [4, 23, 26, 57]. Accordingly, our goal is not a perfectly accurate graph, but an approximate structure sufficient to support iterative refinement. To this end, TraceDev employs LLM-based semantic matching for requirement-todesign links and AST-based syntactic matching for design-to-code links, with the Validator Agent

TraceDev: A Traceability-Driven Multi-agent Framework for Requirement-to-Code Development

automatically detecting missing links and providing feedback for repair. We acknowledge that incorrect links may trigger unnecessary modifications. Through error propagation analysis, we categorize such errors into two types, namely _redundant links_ and _incorrect links_ . _Redundant links_ only trigger additional checks without disrupting overall mappings, whereas _incorrect links_ may cause unnecessary modifications. To mitigate such errors, the Validator Agent adopts a bounded repair mechanism, allowing up to three rounds of traceability repair and five rounds of test remediation (Section 4.4), keeping the impact of error propagation within an acceptable range.

**Requirement Input Format.** TraceDev currently takes use cases as requirement inputs. The structured fields in use cases are used to drive the formal verification of the Requirement Refiner Agent and the extraction of requirement nodes in the traceability graph. Although use cases are widely adopted in industrial practice [21], requirements in real-world software development take diverse forms, including user stories, natural language requirement documents, and software requirements specifications (SRS), which differ in granularity and structure. For such non-use-case requirements, the preprocessing and traceability extraction mechanisms of TraceDev cannot be directly applied, and require redesigning the schema and parsing rules for each specific format.

**Lack of Traceability between Code and Tests.** The current traceability graph only covers three types of artifacts, namely requirement → design → code, and does not explicitly incorporate the test cases generated by the Tester Agent. As a result, the correspondence between test cases, requirements, and code is not yet explicitly modeled at the graph level. Nevertheless, TraceDev still leverages the feedback loop between the Tester Agent and the Developer Agent to iteratively validate and repair the generated code at the execution level, thereby improving its functional correctness to a certain extent.

## **7 Related Work**

**Requirement Granularity in Software Development.** In intelligent software development, the reliable transformation of requirements into executable code is an important research topic [10, 31, 35]. Existing studies mainly focus on simple development scenarios, where code is generated from simple, coarse-grained natural language descriptions, such as single-sentence instructions [30, 47] or short function descriptions [5, 10, 31]. However, in real-world software development, requirements often exhibit high complexity and strict logical constraints [31, 45]. To manage this complexity, _Use Cases_ have been widely adopted as a standard specification form to structure requirements [16, 22, 33, 51]. Despite their prevalence in development practice, the transformation of structured use cases into executable code remains largely underexplored.

Previous studies usually rely on coarse-grained inputs that do not reflect real-world complex development scenarios. In contrast, TraceDev adopts structured use cases as input to capture complex development scenarios, thereby more closely reflecting real-world software development.

**Traceability.** Traceability plays a crucial role in software engineering by establishing and maintaining associations among various development artifacts, such as requirements, design models, test cases, and source code [8, 34]. However, maintaining traceability manually is widely considered difficult in development practice due to its high costs in terms of time, budget, and effort [50]. To reduce manual effort, researchers mainly focus on developing automated traceability recovery techniques, among which approaches based on information retrieval (IR) are the most prevalent [4, 26, 57]. These approaches typically identify potential traceability links by measuring similarity between software artifacts such as source code and documentation, with representative techniques including the Vector Space Model (VSM) and probabilistic models [4, 57]. With the advent of large language models (LLMs), recent studies have begun exploring their application in traceability recovery. These studies typically leverage techniques such as model fine-tuning [39], prompt engineering [49], or retrieval-augmented generation (RAG) [23].

ISSTA080:20 Mingyu Chen, Yakun Zhang, Zihao Xie, Yixing Luo, Jinrui Xu, Cuiyun Gao, Kaiqi Zhao, and Yunming Ye

Existing studies primarily focus on recovering traceability links after software artifacts (e.g., requirements, design models, and source code) are produced. In contrast, TraceDev automatically constructs a Traceability Graph throughout the development process to support error detection, iterative refinement and long-term maintainability.

**Multi-Agent Collaboration in Software Development.** With the increasing application of LLMs in software engineering tasks, researchers have gradually recognized the limitations of single-model approaches in complex software development scenarios [19, 61]. Real-world software development typically involves multiple stages, including requirements analysis, system design, code implementation, and test verification. A single LLM struggles to simultaneously satisfy the objectives and constraints of different stages [46, 52]. Consequently, recent studies have introduced multi-agent collaborative frameworks that simulate software development workflows through role specialization [30, 37, 47]. Following this paradigm, TraceDev adopts a multi-agent architecture, in which five specialized agents collaborate to simulate the entire software development lifecycle.

However, existing multi-agent frameworks lack mechanisms to address semantic deviations or functional omissions that can easily arise during cross-stage transformations in the software development lifecycle. To address this challenge, TraceDev constructs a traceability graph, explicitly maintaining traceability between software artifacts (e.g., requirements, design models and code) produced throughout the development process. The graph helps maintain consistency between software artifacts and enhances software reliability.

## **8 Conclusion**

In this paper, we propose TraceDev, a traceability-driven multi-agent framework, which aims to achieve high-quality end-to-end transformation from use cases to executable repository-level code. TraceDev employs five agents, including Requirement Refiner, Designer, Developer, Tester, and Validator, which are respectively responsible for requirement refinement, system design, code generation, testing, and traceability validation. Throughout the development process, the Validator Agent constructs and maintains a heterogeneous Traceability Graph that links requirements, design models, and code artifacts, thereby supporting more reliable software development. We evaluate TraceDev on two real-world requirement datasets (including 125 use cases) and compare it with two state-of-the-art approaches, ChatDev and MetaGPT. Experimental results demonstrate the superior performance of TraceDev. In future work, we plan to extend TraceDev to a wider range of LLMs, additional programming languages, and optimize our prompt template.

## **Data Availability**

We release our source code and data through https://zenodo.org/records/20809458 [11] and maintain the project repository at https://github.com/ISSE-Lab/ISSTA2026-TraceDev. The GitHub repository will host future updates, extended materials, and related follow-up work.

## **Acknowledgments**

We thank all the anonymous reviewers. This work is supported by the National Natural Science Foundation of China (No. 62472126, No. 62272130, No. 62402038, and No. 92582203), the Shenzhen Natural Science Foundation Youth Program (No. QNXMB20250701092047022), and the Shenzhen Science and Technology Program (No. SYSPG20241211173609009).

<!-- References section omitted (130 lines); see original PDF -->
