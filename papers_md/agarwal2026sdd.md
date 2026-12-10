<!-- citekey: agarwal2026sdd | year: 2026 | pages: 31 -->
<!-- title: Spec-Driven Development as Prescribed and as Practiced -->
<!-- authors: Agarwal, Shyam and Singhal, Anmol and Macvean, Andrew and Vasilescu, Bogdan and Breaux, Travis -->
<!-- venue: arXiv preprint arXiv:2608.25202 -->

# Spec-Driven Development as Prescribed and as Practiced

Shyam Agarwal<sup>_∗‡_</sup> , Anmol Singhal<sup>_∗‡_</sup> , Andrew Macvean<sup>_†_</sup> , Bogdan Vasilescu<sup>_∗_</sup> , Travis Breaux<sup>_∗_</sup>

_∗_ Carnegie Mellon University

_†_ Google

anmolsinghal@cmu.edu, shyagarwal@cmu.edu, amacvean@google.com, vasilescu@cmu.edu, breaux@cs.cmu.edu _‡_ Both authors contributed equally to this research.

**_Abstract_ —AI coding agents implement software from naturallanguage instructions, but the intent behind that work is lost when stated only in chat sessions. Spec-driven development (SDD) addresses this by having developers and agents write specifications that guide implementation, yet evidence on its use comes largely from tool vendors. We study SDD in practice through a thematic analysis of Reddit discussions, interviews with 21 practitioners, including eight tool makers, and 266 active and popular repositories in SpecMine, a corpus of 470,795 spec files from 73,030 public GitHub repositories that we release. Practitioners agreed that specs should capture intent, but many also included implementation details, used SDD selectively and mainly for new features, and reported more reliable agent behavior alongside greater planning and review costs. Our findings show that implementation detail may help agents while making specs prone to decay, that tool-specific record structures shape what people and agents see, and that participants described spec–code checks mainly when changes are completed rather than over time. We also find that individual benefits may come from clarifying intent before delegation, while team benefits may depend on SDD becoming a shared process. We derive implications for tool builders, practitioners, and researchers.**

**_Index Terms_ —spec-driven development, AI coding agents, software specifications, empirical study, mining software repositories**

## I. INTRODUCTION

AI coding agents such as Cursor, Claude Code, and OpenHands<sup>1</sup> can plan, modify, test, and debug code across a repository with little human intervention [1]. Developers increasingly delegate implementation to an agent and intervene to refine instructions, review results, or correct failures [2]. Delegation raises the question of how to communicate intent to an agent. In _vibe coding_ [3], a developer states intent in a chat session and iterates on the agent’s output, and the intent is lost with the session: teammates cannot review it, and future agents cannot read it. Gains in individual productivity may then not carry over to teams, where coordination, review, and maintenance costs offset them [4], and review capacity and system stability degrade as agents produce more code [5].

Spec-driven development (SDD) answers this problem in agentic software engineering by making an explicit specification of intended behavior the artifact from which implementation proceeds. Specifications (specs) are written by developers or agents, typically in Markdown, and agents read

> 1Cursor, Claude Code, OpenHands

<!-- Start of picture text -->
12k<br>OpenSpec<br>Kiro<br>10k<br>Spec Kit<br>Conductor<br>8k Other tools<br>6k<br>4k<br>2k<br>0<br>2025-07 2026-01 2026-06<br>repositories<br><!-- End of picture text -->

Fig. 1. Cumulative GitHub repositories per named tool, by first commit to a spec file. Recent agentic SDD tools are spreading fast. Excludes caffeine.ai, a generator account emitting one repository per app (13,749).

them to plan, implement, and verify. SDD has spread quickly. GitHub, Amazon, and Fission AI produced dedicated tools (Spec Kit [6], Kiro [7], OpenSpec [8]), practitioner communities have formed around them, and we found spec files in over 73,000 public GitHub repositories, almost all first committed in 2025 or later (Figure 1). SDD is also an old idea. Software engineering has held for five decades that a specification should precede and govern implementation, from the waterfall model [9] through the spiral model [10] and Scrum [11] to the requirements engineering standard ISO/IEC/IEEE 29148 [12], and requirements engineering has studied for as long what makes the practice hard to sustain: specs are costly to write, go stale as systems evolve, and are hard to trace to the code that satisfies them [13]. The idea has returned because the reader has changed. An agent consumes natural language directly, so a spec no longer has to be formal, executable, or bound to a generator. It can be drafted in minutes, in conversation with the agent that will implement it, and the cost that kept specification-first development out of most projects may no longer apply.

Despite this traction, no empirical study has broadly examined the modern practice. What is known comes from the people who advocate SDD. Tool documentation, gray literature, and early research prescribe workflows and promise better quality, less agent drift, and higher productivity. However, their evaluations rarely extend beyond the authors’ own projects (Section II). The pre-AI history gives reasons to expect specific trouble. Cost, decay, and weak traceability have limited ear-

lier specification-first practices, and whether natural-language specs read by agents escape them is unknown. Seyff and Glinz observe that the practice “is largely silent on how the specification is produced” [14]; it is just as silent on who produces it, what they put in it, who reads it, whether anyone keeps it current, and whether promised benefits appear outside its makers’ demonstrations.

This paper begins to answer these questions with the first systematic study of SDD as it is practiced. We organize a scattered body of vendor documentation, community discourse, practitioner experience, and repository evidence into a structured account of the paradigm, and we ask how that account differs from what its proponents prescribe.

**RQ** How do practitioners practice SDD, and how does their practice differ from what SDD tools and their makers prescribe?

We divide this question into four sub-questions that follow the lifecycle of a spec.

- **RQ1** What content do practitioners put in spec files?

- **RQ2** What SDD workflows do practitioners follow, and what

factors shape their choices?

**RQ3** What benefits have practitioners observed as a conse-

quence of adopting SDD?

**RQ4** What practical challenges emerge from adopting SDD?

We answer these questions with a concurrent triangulation design (Section III), combining a content analysis of practitioner discussions on Reddit, semi-structured interviews with 21 practitioners, and an analysis of 266 active and popular repositories in SpecMine, a corpus of 470,795 spec files from 73,030 public GitHub repositories that we release. The repository analysis tests the qualitative findings where repositories make them observable, mainly on spec content and workflows; its sample is dominated by OpenSpec and Spec Kit (89% of its files). We interviewed both _tool makers_ , who built and released SDD tools, and _tool users_ . The makers’ accounts largely match what the gray literature prescribes, so where the two groups disagree, practice departs from prescription. Section V discusses what the findings imply for spec detail, intent preservation, spec–code consistency, and SDD’s benefits to individuals and teams. This paper makes three contributions:

- The first systematic characterization of SDD as practiced, covering spec content, workflows, benefits, and challenges, combining practitioner discourse and interviews with repository evidence, and distinguishing what tool makers prescribe from what tool users do;

- SpecMine, a public corpus of 470,795 spec files from 73,030 public GitHub repositories, with files attributed to 18 SDD tools by directory, plus a separate census of 98,574 Kiro artifacts, enriched with recorded commit histories and parsed document structure; and

- Implications for tool builders, practitioners, and researchers.

## II. BACKGROUND AND RELATED WORK

_Specification before implementation._ Software engineering has long held that a specification should precede and gov-

ern implementation [9]–[12]. Requirements engineering has studied what specifications are for and where they fail [15], [16], and how to make them precise and checkable [17]– [19]. Specifications are expensive to write, go stale as systems evolve, and are hard to relate to the code that satisfies them [13]. Approaches that bind spec and code include Design by Contract [20], an earlier _Specification-Driven Development_ that treated tests and contracts as executable specs [21], modeldriven engineering [5], [14], and behavior-driven development [5]. Contemporary SDD revives the practice under new conditions. An AI coding agent consumes natural language directly, so a spec need no longer be formal, executable, or bound to a generator, and it can be drafted in minutes. Whether its benefits materialize, and whether the difficulties that limited earlier practice recur, has not been examined in projects using SDD tools.

_What SDD proponents prescribe._ Tools such as GitHub Spec Kit [6] and Amazon Kiro [7] prescribe a sequence of Markdown documents, typically a spec, a plan or design, and a task list, written before implementation. Their documentation claims that SDD improves quality, makes outcomes predictable, or speeds up delivery [6]–[8]. Appendix C compares what five of these tools prescribe. Practitioner accounts classify SDD by how long a spec is kept and how strictly it governs the code [22], [23]. Other work frames SDD as a discipline for agentic software engineering in teams [5], extends it to sketch-based modeling [14], security [24], control of spec–code drift [25], and autonomous operation [26], or offers guides for adopting it in small teams [27]. None of these works studies SDD use beyond the authors’ own projects.

_Empirical evidence on SDD._ Evidence for the claims of SDD proponents is limited [5]. Hill’s study of 88,052 pull requests [28] operationalizes SDD at the pull-request level, through indicators such as linked issues, references to specification or design documents, and structured requirements in PR descriptions, rather than tool-generated spec files such as spec.md, so its results are not directly comparable to ours. Other studies are small: a four-project workflow study [29], a course study with 14 students [30], and two frameworks their authors evaluated on their own systems [24], [26].

## III. RESEARCH METHOD

We follow a concurrent triangulation strategy [31]: we collected and analyzed three sources largely in parallel and use each to confirm, qualify, or contradict the others. Two sources record what practitioners say: a thematic analysis of 154 Reddit posts and comments (99 relevant to SDD practice) and semi-structured interviews with 21 practitioners, which together address all four RQs. The third records what practitioners do: a repository sample of 266 active and popular repositories drawn from SpecMine (Section III-C), whose files, commit histories, and pull requests show what specs contain, how they are scoped and retained, how often they are revised, and who writes and comments on them. Wherever a qualitative finding makes a claim that is observable in repositories, we test it against SpecMine: what specs contain and how they

are scoped and retained (RQ1), how they are revised and reviewed (RQ2), and who writes them (RQ3, Finding 6). The repository sample does not measure effort, perceptions, or reasons, so the remaining findings on benefits and all findings on challenges (RQ3 and RQ4) rest on the qualitative sources alone. The three analyses were conducted concurrently, with one dependency: a formative pass over a first batch of Reddit records preceded the interviews and shaped their protocol (Section III-A). The proper Reddit analysis, which recoded those records alongside a second batch, then proceeded in parallel with the interviews and the repository analysis, and its codes were merged with the interview codes into one codebook (Section III-B). Where the sources disagree, we report both and interpret the disagreement (Findings 3 and 4, Section V-B). We also read the documentation of the five dedicated SDD tools in the repository sample, as it stood when collection ended (Appendix C). We did not code this documentation. We use it only to check the qualitative and repository findings against what the tools prescribe.

_Trustworthiness._ We followed Lincoln and Guba’s criteria for qualitative research [32]. For credibility, we triangulated across the three sources, had the first co-lead code the interviews and the first batch of Reddit records and the second co-lead independently code the second batch, refined the codebook in their discussion and then in three meetings with all co-authors, and re-coded all transcripts and Reddit records against the merged codebook before formulating claims. We tracked saturation as interviews accrued. For dependability and confirmability, the interview protocol, the keyword list, and the codebook are in the replication package, and the findings quote participants and Reddit records so claims can be traced to their sources. As is common in interpretive thematic analysis, we did not compute inter-rater agreement [33] (consequences in Section VI).

_Ethical considerations._ Carnegie Mellon University’s Institutional Review Board approved the study. Interview participants gave verbal consent to recording, could decline recording, skip questions, or stop at any time, and were not compensated. Recordings were deleted after transcription, and transcripts were de-identified by removing employer, product, and project names; because several participants build publicly known SDD tools, we do not release transcripts and report demographics only in aggregate, under pseudonyms (P1–P21). SpecMine is drawn from public repositories: each record retains its repository’s license, the release keeps public author logins but drops commit emails and profile fields, and we report results in aggregate without identifying contributors.

## _A. Reddit Analysis_

Reddit hosts active communities around AI coding tools and SDD frameworks in which practitioners describe their workflows, report problems, and debate the value of specs, and prior work has used it as a source of practitioner discourse in SE [34], [35]. We analyze developers’ self-reported experiences in these discussions to answer the RQs. A formative pass over a first batch of records informed the interview protocol

(Section III-B); the full analysis ran concurrently with the interviews.

_Data collection._ We collected posts and comments from Reddit manually by using its web search interface, across 23 communities in four groups: SDD frameworks (e.g., r/BMAD <u>Method,</u> r/SpecDrivenDevelopment, r/speckit, r/openspec, r/kiroIDE); AI coding agents (e.g., r/ClaudeCode, r/cursor, r/GithubCopilot, r/codex); AI-assisted development in general (e.g., r/vibecoding, r/ChatGPTCoding, r/AI <u>Agents);</u> and general SE (e.g., r/ExperiencedDevs, r/programming, r/softwaredevelopment). Within each community, we used 70 search terms drawn from gray literature on SDD and agentic planning (e.g., “spec-driven,” “spec.md,” “PRD,” “task decomposition,” “CLAUDE.md”) to find relevant posts and comments. We restricted each query to that community, collected posts and comments dated February 2025 to September 2026, and sorted by Reddit’s _Top_ ranking, so that records are ordered by engagement within their own community. This process yielded 1,610 searches. We recorded every result meeting the criteria below together with the query that surfaced it, and stopped a search once two consecutive result pages produced nothing new that qualified. Appendix G gives the records found per community.

_Filtering and sampling._ We retained records with at least two upvotes and 100 characters, excluding deleted or removed content and automated authors, and judged on topic for SDD practice. Records were deduplicated by permalink, since one record is surfaced by many queries; we kept the number of distinct queries that surfaced each record as a measure of how densely it matches the vocabulary of SDD. Two authors searched independently and reconciled their results in three rounds, keeping at each round the 30 highest-ranked posts and 30 highest-ranked comments per community, so that large communities could not dominate, yielding 1,497 records (Appendix G).

_Thematic analysis._ We analyzed the filtered records in two stages using inductive, iterative thematic analysis [36]. In the _formative_ stage, the first co-lead open-coded the 100 highestranked records from the first data collection (62 posts and 38 comments dated February 2025 to April 2026, 79 of them relevant to SDD practice) into seven high-level codes (authorship, workflow, evaluation, maintenance, tooling, benefits, and challenges) and 138 low-level codes that refined them; benefits, for example, included shipping velocity, reduced cognitive load, engineering quality, and maintainability. These codes shaped the interview protocol (Section III-B) but did not reach saturation by themselves. In the _second-coder_ stage, conducted while the interviews were under way, the second colead independently open-coded the 101 highest-ranked posts, 62 of them relevant to SDD practice, into codes covering practices, tools, outcomes, and challenges. Because 47 records appeared in both samples, the merged analysis uses the second co-lead’s coding of those and the formative coding of the other 53 (37 relevant).

The two coders then merged their codes through a series of discussions: each code was compared with the other set’s

codes and the records it had been applied to, codes describing the same concept were merged and the others kept, and disagreements were resolved in discussion. The formative stage contributed 73 codes from its 53 retained records and the second-coder stage 125, of which 42 were shared, giving a Reddit codebook of 156 low-level codes under 14 highlevel codes over 154 records, 99 of them relevant to SDD practice. We did not code further because, once merged with the interview codes (Section III-B), all but 15 Reddit codes also emerged in the interviews, fewer than 4% of the final codebook. The keyword list and the merged codebook are in the replication package.

## _B. Semi-Structured Interviews_

_Protocol._ We derived the interview questions from the formative Reddit analysis: its seven high-level codes shaped the main questions, and its low-level codes the follow-up probes. The interviewer probed a theme only once a participant raised it, so the themes reported in Section IV emerged from the interviews rather than from this preliminary set. The protocol has 17 main questions in four sections: background and context, SDD workflows in practice (RQ1–RQ2), benefits (RQ3), and challenges (RQ4). For participants unfamiliar with the term, the interviewer defined SDD as “the practice of creating structured, behavior-oriented documents that you use as context when working with AI coding agents,” adapted from B¨ockeler [22]. All authors reviewed the protocol before the first interview; it is available in the replication package.

_Recruitment._ We recruited participants by (1) posting a recruitment call on LinkedIn and in the subreddits of the Reddit corpus; (2) e-mailing and direct-messaging Reddit users who made substantive contributions to SDD discussions; and (3) contacting contributors to open-source projects on GitHub with at least 100 stars whose repositories contained spec files (Section III-C). We contacted 29 practitioners on LinkedIn, 59 on Reddit, and 35 on GitHub, and received 12 responses to our public announcements. Interested practitioners completed a screening survey: participants had to be at least 18 years old, fluent in English, have at least one year of software development experience, have used AI coding agents, and have used SDD. This process yielded 21 interviews.

We assign each participant an _SDD role_ : _tool makers_ created an SDD tool and released it publicly, and _tool users_ are all others, including those who use tools built by others and those who follow their own workflow with general-purpose agents. We interviewed tool makers even though their tools are documented in gray literature, because documentation describes what a tool prescribes but not how its makers apply it or why; we treat their accounts as the prescribed view against which we compare tool users’ practice (Section I). Table I summarizes demographics.

_Data collection and analysis._ The first co-lead conducted all interviews via Zoom between May and September 2026; they lasted 39–106 minutes (median 55). Zoom transcribed the recordings, the transcripts were de-identified, gpt-5.4-mini corrected grammar and speech disfluencies,

and the first co-lead checked the corrected transcripts against the originals. The first co-lead then analyzed the transcripts using inductive, iterative thematic analysis [36], open coding segments against the RQs and naming each code _high-level code: low-level code_ , with the seven formative codes as the starting high-level codes. The interview analysis ran in parallel to the second-coder analysis (Section III-A), each by one author in their own wording, and yielded 412 low-level codes.

_Merging Reddit and interview codes._ Two authors merged the interview codes with the Reddit codebook (Section III-A) by the same procedure: each Reddit code was compared with the interview codes and merged into one when both described the same concept or kept as a new code otherwise, with every merge reviewed and disagreements resolved via discussion. The Reddit codebook held 156 low-level codes and the interviews 412; after merging, the codebook held 427 low-level codes under 15 high-level codes (Appendix I). In three one-hour meetings, all authors then grouped the merged codes into themes, identified relationships between them, and formulated the claims reported in Section IV. Once the codebook stabilized, the first co-lead and the second colead re-coded all transcripts and Reddit records against it for consistency, resolving uncertain codes with the other authors. After this re-coding, the 99 Reddit records relevant to SDD practice carry 174 of the 427 codes.

To assess saturation, we tracked the new codes each interview added to the Reddit codebook, in interview order, and considered saturation reached once three consecutive interviews added at most 5% new codes [37]. This criterion was met from the seventh interview onward, and 95% of the codes had emerged by the 18th interview. Codes on workflows (RQ2) and challenges (RQ4) accrued later than those on spec content (RQ1) and benefits (RQ3). The codebook is in the replication package.

## _C. Repository Mining_

Repositories record the artifacts that the practice described on Reddit and in interviews produced. We built _SpecMine_ , a corpus of spec files published on GitHub with their commit histories, the tool that produced each file, and the pull requests that modified it, and use it to analyze spec content, workflow traces, and authorship for RQ1, RQ2, and Finding 6 (details in Appendix B).

_Data collection and tool attribution._ SDD tools are not identifiable from repository metadata, so we identified repositories by the files they contain. Most tools write a file named spec.md or specs.md, which we used as the search filter. Kiro instead writes requirements.md, design.md, and tasks.md under .kiro/specs/, so we searched for that directory separately and treat Kiro as a distinct census throughout. We queried GitHub’s code-search and REST APIs in July 2026, and excluded files held in package caches or vendored dependency trees and files first committed before 2024, which predate SDD practice. The corpus holds 470,795 specs across 73,030 repositories and 44,521 owners, and 98,574 Kiro artifacts across 12,910 repositories; 99.7% of specs were

TABLE I

PARTICIPANT DEMOGRAPHICS (N = 21).

|Dimension|Participants|
|---|---|
|SDD role|Tool maker (8), tool user (13)|
|Years of experience|_<_10 (6), 10–19 (7), 20–29 (5), _≥_30 (3)|
|Primary role|Software developer (11), founder, manager, or product manager (6), architect or consultant (3), researcher (1)|
|Current SDD tool|OpenSpec or derivative (7), Spec Kit or derivative (3), Superpowers (3), own tool (3), no dedicated tool (3), Kiro (1),<br>BMAD (1)|

first committed in 2025 or later and 92% in 2026. Because Kiro’s requirements.md is the artifact that corresponds to a spec.md elsewhere, we treat its 32,972 requirements documents as specs. Together with the 470,795 spec files, they give 503,767 specs in 85,300 repositories, because 227 repositories appear in both searches.

We attribute each spec to a tool from the directory that tool creates, such as openspec/ for OpenSpec or .specify/ for Spec Kit. The patterns identify 18 named tools; a file that matches none records that no tool marker was found, not that no tool was used. Where a tool’s layout separates artifacts meant to persist from those treated as transient, the same patterns assign a _lifecycle role_ . Only OpenSpec does so. It keeps one spec for each _capability_ , its term for a feature or other part of the system, under openspec/specs/. We call these _capability specs_ . It writes each change as change specs under openspec/changes/ and moves them to changes/archive/ when the change is complete. We therefore report roles for OpenSpec only.

_Repository sample._ A corpus-wide analysis would mix maintained projects with homework, template clones, and oneoff experiments. We therefore analyze one filtered sample throughout, built with five conjunctive filters (Table II): attribution to a named tool, so that every analyzed spec has known provenance; at least ten stars and a recognizable open source (SPDX) license, to reduce the influence of toy and unredistributable repositories; public, not archived, and not a fork; and at least ten distinct commits touching the repository’s specs, to separate sustained SDD practice from adoption that did not continue (29.9% of named-tool repositories above the star threshold have at most one spec commit). The repository sample holds 266 repositories and 36,890 files, including 13 Kiro repositories with 654 requirements documents. For each spec we record its commit history, its lifecycle role where the tool encodes one, and 39 structural features parsed from its text. We also collect the pull requests (PRs) GitHub associates with each spec commit. Review is observable only for specs that pass through a PR, because some repositories commit specs directly to a branch. A broader crawl of 949 repositories (Appendix B) yields 5,979 PRs from 581 repositories, and 81.2% of these PRs also modify code. Tool adoption, dated by the first commit touching a spec attributable to a tool, spans August 2025 to July 2026 and is uneven: twelve of the 18 tools survive the filters, and OpenSpec (165 adoptions) and Spec Kit (71) account for 85% of the 279 repository–tool adoptions and 89% of the sample’s files (Figure 1; Figure 8 in Appendix B

adds specs per month). Findings reported across tools thus rest disproportionately on OpenSpec.

_Structure (RQ1)._ We parse each file’s Markdown at its last commit, normalize the headings (Appendix E), and count each once per file. Files are grouped by tool and, for OpenSpec, by lifecycle role. We label a section as core to a type when half its files contain it.

_Content (RQ1, RQ2)._ We used an LLM (gemini-2.5-pro, temperature zero) to judge a stratified sample of 1,000 documents, drawn equally across the 13 types and weighted by each type’s number of files, on whether a spec states _requirements_ (what the software must do and when the result is correct), whether it also states _implementation_ detail (how it is to be built), and what kind of work it describes, using the purpose and object labels of Watanabe et al. [38], with multiple labels allowed. The two definitions come from requirements engineering rather than from our interviews, so the measure is independent of the account it tests. The model sees only the document text and must quote verbatim support for every label (prompts in Appendix F). The 13 types cover every file in the sample except the 83 from Trae, Claude Code, and Cursor, which had too few files to sample. The estimates include the 31 documents that the judge marked as not specs. LLM-as-a-Judge validation details are in Appendix B.

_Revision (RQ2)._ We count the distinct commits touching each file, by document type.

_Authorship and review (RQ2, RQ3)._ We use commit authorship (to spec files) and inline PR comments as proxies for measuring participation. Authors are counted per file and per repository and labeled as the repository owner, one of its three most frequent committers, another contributor, or absent; comments are the inline PR comments on each spec file.

## IV. STUDY FINDINGS

We organize the findings by research question across the Reddit and interview analyses, and the repository sample (266 repositories), which adds complementary evidence on spec content and workflows (RQ1 and RQ2) and on spec authorship (Finding 6). Quotes are from Reddit records R1– R99 and from interview participants P1–P21. Each finding header lists the sources that support the finding as R for Reddit, I for interviews, and S for the repository sample. Comparisons between tool makers and tool users draw only on the interviews, because the Reddit data does not reveal whether authors build SDD tools. Appendix J lists the participants who

TABLE II

THE SPECMINE CORPUS (LEFT) AND THE REPOSITORY SAMPLE BY SUCCESSIVE FILTER (RIGHT; SPEC FILES AND KIRO REQUIREMENTS DOCUMENTS COUNTED TOGETHER). REPOSITORY COUNTS INCLUDE 13,749 REPOSITORIES GENERATED BY THE C A F F E I N E.A I ACCOUNT.

|Corpus|Count|
|---|---|
|Specification files|470,795|
|repositories / owners|73,030 / 44,521|
|named SDD tools|18|
|Kiro artifacts, all kinds|98,574|
|repositories<br>ii|12,910<br>|
|Specification-file commits|780,335|
|Repositories with a recognized license|28,698|

|Repository sample|Repos / files|
|---|---|
|All kept specifications|85,300 / 503,767|
|Attributed to a named tool|48,732 / 396,818|
|_≥_10 stars|1,446 / 50,858|
|Public, not archived, not a fork|1,444 / 50,836|
|Recognized SPDX license<br>**i**|1,031 / 42,813<br>|
|_≥_**10 distinct specification commits**|**266 / 36,890**|
|Specification commits in the sample|13,640|

support each claim in the findings, Appendix H summarizes shared practices, and Section V considers the implications.

## _A. RQ1: What Practitioners Include in Spec Files_

_Finding 1: Practitioners agree that a spec must capture what to build; most tool users also include how to build it, especially when the task is complex or requires knowledge the agent lacks. In public repositories, most specs include implementation detail, under sections their tool supplies._ [I, S]

Participants distinguished _what_ to build from _how_ to build it (Table III). The _what_ states the purpose of a spec change and the system behavior the change should produce. We include verification-related information, such as acceptance criteria, as part of _what_ because most participants described this information as the conditions for accepting the resulting system behavior after the spec is implemented. The _how_ ranges from architecture and design to tasks and code-level details such as data structures and library versions.

**Tool users put the** **_how_ into specs.** Most tool users routinely included implementation-level content in the spec irrespective of the task; other users included such content depending on how much they trust the agent to accurately perform complex tasks. They added detail as tasks grew more complex or exceeded what they believed the agent could do: P10’s team specifies “the how if we believe it’s in a place where AI has very low capability of doing it.” They also added knowledge the agent could not infer, such as internal APIs and integrations, domain rules, and team conventions: P16’s design documents include API error codes and OpenAPI definitions “so that it understands better how the integration goes.”

**Tool makers keep the** **_how_ out of specs.** Most tool makers spoke about focusing specs on the “what” by “defer[ring] implementation for as long as you can” (P2) and by excluding or separating the “how” into design and task documents, which P9 described as the “top-level separation” that SDD tools share. A few tool makers also included implementation detail in their specs (P13, P21). Most tool makers kept the structure of specs consistent through templates, but some tool makers held that structure should vary, for example by keeping only the problem definition fixed (P1) or by letting users remove template sections (P20).

While nearly all specs in the repository sample that we analyzed using LLM-as-a-Judge include requirements, most spec

files (77.6%) contain implementation detail, including 58.2% wherein that material occupies a section or more (Figure 2). We found that 75% of such spec files name classes, functions, file paths, data structures or library versions, and 71% describe components, interfaces or data models. Tool makers describe keeping implementation detail out, and the tools they build expect separate files for spec, design and tasks (Appendix C). OpenSpec and Spec Kit also tell users explicitly to keep implementation detail out of the spec. This expectation contrasts with what we observed in most repositories. The sections in committed specs largely match each tool’s template: 81% of OpenSpec capability specs head _requirements_ , 83% of its change specs head _added requirements_ , and 87% of Conductor files head _acceptance criteria_ (Figure 3; Appendix D).

## _B. RQ2: How Practitioners Work with Specs_

Practices common to nearly all participants are summarized in Appendix H: agents drafted specs while participants supplied the intent and reviewed the result, specs were refined iteratively, and code was verified mainly through tests that agents wrote. Appendix H also describes the three types of workflow that participants followed, which differ by where a human checks the agent’s work. Below we report where participants differed or practice departed from what tools prescribe.

_Finding 2: Tool users mostly decide to use SDD by task size and write specs mainly for new features._ [R, I, S]

Most practitioners used SDD selectively, and only a few used it for every task. They commonly skipped SDD for small tasks, bugs, and one-off scripts: “If you’re using [an SDD framework] for smaller changes, you’re going to have a bad time. It’s too verbose and produces too much overhead and documentation” (R33). Among interview participants, tool users who described how they decide mostly did so by _task size or complexity_ , using SDD for large features. Urgency also overrode the workflow: for a production hotfix, “there is no time for spec-driven development and the whole flow” (P4). Participants fixed bugs by prompting the agent directly and skipped SDD for non-production work, such as one-off scripts and prototypes. Some tool makers and some tool users decided to use SDD depending on _risk or uncertainty_ associated with the task: P20 mentioned that the cost of failure determines how rigorous the spec must be. These participants advocated

TABLE III

TAXONOMY OF _what_ AND _how_ CONTENT IN SPEC FILES.

||Content type|Description (examples from participants)|
|---|---|---|
|_What_|Goals and intent<br>Requirements<br>Acceptance<br>Constraints<br>Context|Problem statement, purpose, and rationale of a change<br>User stories, user journeys, and use cases with flows and conditions<br>Acceptance criteria, edge cases, failure scenarios, and how to verify the result<br>Non-functional requirements, guardrails (“no shortcuts”), out-of-scope items<br>Business context and stakeholder needs|
|_How_|Design level<br>Plan level<br>Code level<br>Cross-cutting|Architecture, components, interfaces, APIs, design decisions and trade-offs<br>Task breakdown and sequencing, technology choices, database tables, APIs<br>Implementation approach, classes, data structures, algorithms, library versions<br>Coding conventions, domain knowledge, reference docs for unfamiliar libraries|
|||files<br>none<br>incidental<br>substantial<br>dominant|
||Spec Kit .specify/|57<br>42<br>1,678|
||MoAI-ADK|55<br>39<br>647|
||.specs|51<br>43<br>99|
||kitty-specs|70<br>22<br>259|
||Spec Kit specs/|10<br>78<br>10<br>2,205|
||OpenCode|69<br>18<br>1,851|
||Conductor|13<br>70<br>10<br>213|
||Kiro|14<br>10<br>66<br>9<br>654|
||OpenSpec capability|13<br>12<br>68<br>6,644|
||Codex|23<br>12<br>61<br>266|
||OpenSpec change|26<br>19<br>51<br>3,089|
||OpenSpec other|32<br>16<br>49<br>135|
||OpenSpec archived|32<br>27<br>35<br>19,067|
||0|25<br>50<br>75<br>100%<br>share of the type's judged specs|

Fig. 2. Share of specs describing implementation detail categorized by tool; corpus size at right. Scale is how much of a document that detail occupies: _incidental_ a line or two in passing, _substantial_ a section or several statements but not the bulk, _dominant_ most of the document.

for SDD when the stakes associated with the task were high and the underlying intent was clear.

The preference for specifying new features also appears in the repository sample. We estimate that 82.0% of specs describe new features, weighting each document type by its number of files (Figure 4), consistent with the qualitative findings (Appendix D).

_Finding 3: Practitioners differ in how closely they read specs, and most verify code mainly through agent-written tests._ [R, I, S]

_Spec review._ Most tool users read specs only partially or delegated their review to other agents, through adversarial review by other models, prompting an LLM to find gaps, or asking an AI to check whether concerns were addressed. On the other hand, some tool makers and a few tool users reviewed every spec in full detail. We observed that participants who reviewed specs in full typically worked in organizations where spec review was a team activity that involved coordination among product managers, senior engineers, and tech leads. Consequently, the differences in the extent of spec review may reflect the organizational setting as much as their individual roles as tool makers or users.

The interviewees situated spec review by multiple people into organizational workflows. In the repository sample, the visible record centered on individual authors and automated

comments. We observed that 98.3% of spec files with a recorded history have a single author, and 68.5% of inline comments on specs were written by bots. These patterns show limited recorded human participation, but not how closely people read specs or whether review happens elsewhere (Appendix D; Section VI).

_Code verification._ Nearly all participants verified code through agent-written tests, mostly end-to-end or acceptance tests. Only some participants also reviewed the resulting code by hand (Appendix H). Many found verification difficult or impossible: “none of those tests are written by hand” (P3), and “there’s no way to, like, hold an AI accountable” (P18). Participant P14 called this “verification debt.” Reddit posts likewise urged checking agents’ claims: “Stop trusting what the agent says, verify it with code” (R85).

_Finding 4: Practitioners differ in how they retain specs. In public repositories, most spec files have a single recorded commit, and archived change records predominate in OpenSpec._ [R, I, S]

Participants describe one of the following three practices toward spec maintenance: (1) Some maintained a _living spec_ , retained and updated as the system changed. (2) Some kept specs in an _accumulated change record_ , committing a new spec to the record for each change while retaining earlier specs. (3) A few _discarded_ specs after implementation and

<!-- Start of picture text -->
functional requirements 0 0 0 66 2 97 0 1 0 95 64 0 9<br>added requirements 72 14 83 0 0 0 0 0 0 0 0 69 0<br>non-functional requirements 0 0 0 6 21 55 6 4 0 81 51 0 8<br>requirements 2 81 1 16 86 1 58 16 1 21 17 6 17<br>acceptance criteria 0 0 2 8 1 0 57 18 2 6 87 10 5<br>open questions 0 0 0 5 87 53 0 2 0 7 0 0 5<br>out of scope 1 1 1 23 88 3 5 50 4 47 55 1 16<br>problem statement 0 0 0 7 86 54 0 5 0 18 1 0 8<br>purpose 2 79 3 0 83 1 0 0 0 22 0 10 0<br>success criteria 0 0 0 17 86 3 4 6 0 66 1 0 9<br>OpenSpec archivedOpenSpec capabilityOpenSpec changeSpec Kit specs/OpenCodeSpec Kit .specify/Kiro MoAI-ADKCodex kitty-specsConductorOpenSpec other.specs<br><!-- End of picture text -->

Fig. 3. Sections heading a majority of files in more than one document type.

#### by document type

<!-- Start of picture text -->
all judged specs, file-weighted<br>purpose object<br>Spec Kit .specify/ 97 6 1 1 1 100 3 87 18 0<br>feat 82<br>MoAI-ADK 71 40 32 26 8 69 51 21 32 25<br>fix 16 .specs 92 20 26 29 7 18 9 8 11 4<br>refactor 24 kitty-specs 75 60 57 23 8 95 55 8 26 21<br>perf 12 Spec Kit specs/ 84 21 26 40 4 81 30 9 13 13<br>style 4 OpenCode 51 44 29 21 10 51 68 6 18 4<br>Conductor 65 19 27 27 12 44 34 12 12 6<br>test 36<br>Kiro 83 13 32 18 6 38 36 14 13 1<br>docs 18 OpenSpec capability 91 12 23 18 10 32 10 10 6 9<br>build 12 Codex 64 32 23 5 5 43 4 8 16 4<br>chore 5 OpenSpec change 94 9 10 10 0 29 10 8 6 4<br>OpenSpec other 95 8 10 4 3 43 35 12 5 12<br>ci 7<br>OpenSpec archived 79 16 27 5 1 23 14 6 0 6<br>0 50 100%<br>feat fix refactorperf style test docs build chore ci<br><!-- End of picture text -->

Fig. 4. Purpose and object labels of 1,000 judged specs, following Watanabe et al. [38]; a spec may carry several labels. Left: shares weighted by each document type’s number of files. Right: shares within each type.

kept a design record in an issue tracker, in folder documentation, or in acceptance tests. Tool users were divided across the three practices, whereas most tool makers kept living specs. Reddit discussions showed a similar divide, and some posts argue for discarding specs because “every SDD framework gets the same complaint: spec rot” (R96). The tools also prescribe different practices. OpenSpec keeps both a living spec and an accumulated change record, Kiro keeps a living spec for each feature, and Spec Kit documented the choice only in June 2026 (Appendix C).

The distinction between living specs and accumulated records helps interpret the files retained in the repository sample. 81.5% of spec files have a single recorded commit, and the share varies with where a tool files a spec (Figure 5; Appendix D). OpenSpec is the only tool whose layout separates capability specs from archived changes, and its repositories

keep both. Archived changes outnumber capability specs about three to one (19,067 vs. 6,644), because a project records each change as a new file while revising the one capability spec it keeps.

_Finding 5: Practitioners customize their workflows and what specs cover._ [R, I, S]

Almost no participant used an SDD tool as published. Tool users extend existing tools by adding their own skills and workflow layers, encoding project conventions in configuration files such as Kiro’s steering files, or by adding their corporate framework on top. Workflows were customized to fit their organization’s standards (“shared plugins inside my organization’s GitHub,” P4) or their personal work style, and they generally preferred lightweight, customizable tools. Tool makers instead built their own tools because existing tools did not fit their approach (“I tried it and I hated it, so I forked

<!-- Start of picture text -->
1 commit 2 commits 3 or more<br>files<br>MoAI-ADK 22 17 60 647<br>OpenSpec capability 47 22 30 6,644<br>.specs 66 30 99<br>OpenCode 70 15 14 1,851<br>Spec Kit specs/ 74 14 12 2,205<br>Kiro 74 9 16 654<br>kitty-specs 82 11 259<br>OpenSpec change 84 12 3,089<br>Conductor 92 213<br>OpenSpec archived 95 19,067<br>OpenSpec other 96 135<br>Spec Kit .specify/ 98 1,678<br>Codex 99 266<br>0 25 50 75 100%<br>share of the type's files<br><!-- End of picture text -->

Fig. 5. Recorded commits per spec file at its current path, by document type.

it,” P11). “Building one’s own SDD tool” was also the most frequent code that we assigned to Reddit posts.

**Customizations based on the scope of individual specs.** We use _feature_ for a part of the system’s behavior and _change request_ (or _change_ ) for a unit of work, which can modify several features. Some participants’ views regarding the scope of an individual spec file differ from the scope adopted by the two most widely used tools for SDD, namely OpenSpec and Spec Kit. Both tools start a new spec for each change request. Spec Kit creates a directory for each change request, which it calls a numbered feature. OpenSpec users write change specs for each change, which may modify several features, and the tool later merges them into the capability specs. Spec Kit leaves to the team whether a spec stays in an accumulated change record or is updated as a living spec. Tool users who kept to these tools scoped their specs to change requests (“we make, like, three or four files per feature,” P10). On the other hand, some participants who built their own workflows, tool makers and some tool users, believed that a spec file should be scoped to features and not individual change requests and be updated as the system changes (P2, P3, P6). For several participants, how a tool records intent was a reason to customize: Participant P6 kept use cases as “the source of truth,” unlike workflows that “archive or delete the specs”, P14 moved the description of the system into a document in every folder because specs “are often likely to get out of date,” and P12 kept system-level design documents alongside specs.

In the repository sample, we conjecture that how a project organizes its spec files indicates whether the specs are scoped to change requests or the system’s features. Our hypothesis is that a project that keeps one spec per feature should hold a few long documents and one that writes a spec for each change request should hold many short ones. Across 14,599 specs in 257 repositories, excluding OpenSpec’s accumulating change records and its 135 files that match no lifecycle role, a repository holds a median of 19 specs of 673 words each (Figure 6). The change-scoped spec that the most widely used

tools produce thus appears to be the common case in public repositories, consistent with the interviews, although the proxy cannot separate a system with many features from one with many changes (Appendix D).

## _C. RQ3: Benefits of SDD_

_Finding 6: Some participants reported improved shared understanding when specs passed between developers and other roles._ [I]

Collaboration benefits came from the few organizations where specs pass between developers and team members employed in roles besides software development. A product owner told P6, “Now I see what my developers are doing;” for P10’s team, “A lot of communication has been offloaded to the spec itself;” and P16’s team depended less on product managers, architects, and scrum masters as a consequence of adopting SDD. In developer-only teams, the benefit was modest: specs became one more artifact to read during review, and some saw little change (“Not a ton,” P14). For solo developers, collaboration was with the agent: “Between me and the other humans, no. Between me and the coding agents, yes” (P17). Tool makers mostly described collaboration as one purpose of specs, not a change that they had observed.

In the repository sample, repository owners and the three most frequent committers in each repository account for 90% of the 13,640 spec commits. Recorded authorship is therefore concentrated. Commit records do not show the roles of the people who read or discuss a spec, however, so they cannot show how common the cross-role benefit is in open source (Appendix D).

_Finding 7: Most practitioners found that specs made agent work more reliable, although they could not separate this benefit from improvements in models._ [R, I]

Most participants described specs making agent work more reliable. Tool users described it in terms of what the agent produces: better code with less debugging and rework, and larger or longer tasks completed with less supervision. Tool makers described what specs give the agent, such as persistent

<!-- Start of picture text -->
Specifications per repository Length of a specification<br>11 19 45 395 673 1,368<br>2000<br>30<br>1500<br>20<br>1000<br>10 500<br>0 0<br>10 0 10 1 10 2 10 3 10 1 10 2 10 3 10 4<br>specifications in the repository words<br>repositories<br>specifications<br><!-- End of picture text -->

Fig. 6. Specs per repository and spec length on log axes, as a proxy for spec scope.

context, so that the agent does not start “from zero every time” (P9), or orientation in a large codebase. A few did not report the benefit: P18 found that “direct prompting, I think, is way better” than detailed plans. Participants could not separate the benefit from concurrent improvements in models; P8 concluded that “this has largely to do with models becoming so much better.” Reddit discussions added more skepticism than the interviews. After using SDD for months, one team concluded: “We couldn’t prove it improved the code” (R41); other posts found no clear gain over direct prompting.

_Finding 8: Drafting a spec with an agent helped some practitioners clarify their intent, which kept developing as they built._ [R, I]

Because agents drafted most specs (Appendix H), clarifying intent happened in conversation with the agent. The agent asked questions and produced a draft, and the participant read and corrected it. Some participants found that this process made their intent clearer: the “Act of authoring a specification clarifies the objective even to yourself” (P9). Reading the agent’s draft also showed how the agent had understood them and what they had not yet decided: P11 reads the spec asking “is that what I want?”, and P17 has “a productive conversation with them about what we’re trying to achieve by forcing them to write a spec which I read.” Intent did not become fully clear before implementation. Participants refined specs over several iterations and as implementation showed what was needed, and when they had only a vague idea, some prototyped first: “the more you create, the better you’ll become at knowing what you want to create” (P2). A few found articulating intent a burden: “considering those considerations in your mind is not enough” (P10). On Reddit, practitioners likewise valued the agent’s questions, as in a workflow that “asks good clarification questions” (R89).

## _D. RQ4: Challenges of SDD_

_Finding 9: SDD shifts token cost, time, and cognitive load from implementation to planning._ [R, I]

Most participants discussed token cost, time, or cognitive load, and many described a trade-off: SDD spends more on planning in exchange for less rework and review later.

- **Tokens.** One team comparing SDD with direct prompting found that “the spec-driven runs typically consume two

to three times as many tokens and take about twice as long” (R41). Most tool users raised token costs, and the cost specific to SDD lay in planning: “80% of tokens are being used to make a plan, that is not okay” (P3). Reported savings were rework avoided, not a smaller bill (P13). Those paying for tokens themselves were most concerned.

- **Time.** Time moved from implementation to specification: “Implementing the actual code is the easiest part right now” (P10). Participants credited faster delivery to AI rather than SDD, and some doubted it because verifying code “requires the same number of hours” (P14).

- **Cognitive load.** Several tool users reported more load: long agent-written specs were hard to read and human attention was the bottleneck (P3). Some tool makers reported less, since reviewing a concise spec replaced code review, which P20 found “cognitively expensive.”

_Finding 10: Agents departed from specs during implementation and specs went stale as code changed; practitioners fixed whichever they blamed, their instructions or their specs._ [R, I]

Most participants reported that code and spec diverged, in two ways. In _implementation drift_ , reported mostly by tool users, the agent departs from the spec while implementing it: it “just goes off the rails and starts doing all kinds of stuff that I didn’t ask it to do” (P5). In _spec decay_ , the spec goes stale as the code changes: “the code part will be mutated, and the spec will be left alone” (P2). If a spec says a session expires after 30 minutes and the agent implements 60, that is implementation drift; if a later change sets 60 as intended and the spec still says 30, that is spec decay. Spec decay affects living specs, mainly when changes alter behavior that other specs describe, since a small change “might be related to 10 other features” (P10). Reddit posters who saw implementation drift blamed their own instructions or the model. They responded to drift by making implicit conventions explicit in instruction files. Participants who saw spec decay blamed incomplete or unlinked specs, and they responded by limiting their specs or by binding specs together. Checks such as scheduled agent reviews or end-toend tests in continuous integration can show that code and spec disagree, but not which is wrong.

_Finding 11: The effort of evaluation grows with the system and outgrows human ability to review._ [R, I]

Evaluation concerned three objects: the _spec_ , whose correctness participants found hard to judge; the _code_ , which left verification debt (Finding 3); and the _consistency_ between spec and code, which required the checks in Finding 10. The volume of all three outgrew human ability to review. As a project grew, “the documentation drifts, context balloons, and token costs climb” (R55), and agents produce “a thousand lines of changes in one operation, I’m not reading it” (P11). In existing systems, a spec can become larger than the code, and features that spanned several specs encountered bugs during implementation, unless their order and dependencies were managed.

_Finding 12: Participants who introduced SDD to their teams as individuals often met inertia._ [I]

Participants who work in teams and organizational settings raised _inertia_ , which we define as the tendency to resist a change in their existing SE workflows, as a barrier to the adoption of SDD. However, inertia was not raised as a barrier by participants who were solo-developers or those who practiced SDD alone. We observed that individual adoption can arise before the team adopts SDD: “For me, it was successful, because I enjoyed it,” but “you need the whole team to switch” (P21). Most participants who reported inertia had introduced SDD to their team themselves. Some participants worked in organizations that adopted SDD as a process, by piloting it for a sprint, mandating it, or fitting a tool into an existing process. Inertia also appeared in these settings, so our data do not show that adopting SDD as a process avoids it. P12, whose team already followed a formal requirements specification process before implementation, did not report inertia. Tool makers and tool users described the inertia differently. Tool users named concrete barriers: setting up environments, working from the command line, and anxiety about agents taking over parts of the job. Tool makers described that a successful adoption of SDD requires a cultural shift in how team members collaborate with one another, which organizations mistake for a tooling choice (P9). A lack of evidence reinforced the inertia: P6 wanted research to convince customers “because people don’t believe experience.”

## V. DISCUSSION AND IMPLICATIONS

We discuss four themes that cut across the research questions: how much a spec should say (Findings 1, 2, and 5), how intent is preserved as a system evolves (Findings 4 and 5), how specs and code are kept consistent (Findings 3, 10, and 11), and what SDD does for individuals and for teams (Findings 6–9 and 12), each with implications for tool builders, practitioners, and researchers. The interpretations rest on associations across participants and repositories; our data do not establish their direction, and the recommendations should be read with that limit in mind.

## _A. How Much a Spec Should Say_

Consistent with the requirements engineering literature, tool makers keep _what to build_ in the spec and _how to build it_ in a design or plan. Most tool users put the _how_ in the spec, as

do 77.6% of the specs we judged from the repository sample (Finding 1). Three explanations fit our data. (1) Participants added implementation detail where they judged the agent incapable (P10) and where agents lacked context that could not be inferred, such as internal APIs and domain rules (P16). Implementation detail added because the agent performed poorly on a task may shrink as models improve. (2) Separation may be unrealistic: requirements and architecture develop together rather than in sequence [16], and participant intent continues developing as software is built (Finding 8), so a spec written before design may be unable to separate the what and how. (3) The tool decides where the detail is located, since the share of specs with implementation sections varies widely by tool (Finding 1).

Including _how_ in a spec also has a cost that no participant mentioned. We found that 75% of the specs with implementation detail include named classes, functions or library versions, which change under refactoring while the intended behavior does not. Thus, a spec that specifies more implementation detail decays sooner (Finding 10). Participants added detail for complex tasks and skipped SDD for simple tasks (Finding 2), so changes judged simple when they were made contained the least detail, although even a small change can affect many features (P10). Each participant set their own threshold, no one described a team-level rule for what warrants a spec, and a hotfix made without time for SDD changes behavior without a spec (P4). Sparse or missing specs for such changes may add to what Storey calls _intent debt_ [39].

_Implications._ Tool builders should separate the parts of a spec by expected longevity: keep what-level content in a living spec, mark implementation sections as scoped to the change, and make implementation sections optional in templates. Practitioners should keep stable team knowledge, such as conventions and internal APIs, in shared instruction files, as several participants did in response to drift (Finding 10), record the rationale behind consequential _how_ choices [40], [41], and agree as a team on what warrants a spec, instead of leaving these decisions to each developer. Future research should study how varying the amount of implementation detail in spec files impacts intent capture and later maintenance effort across model versions—keeping the task, model, and acceptance criteria fixed. Coding agents can also update project documentation and memory files such as CLAUDE.md as part of a change, so future research should examine whether specs replace, complement, or duplicate these artifacts.

## _B. Preserving Intent as Systems Evolve_

Recording design intent while building software serves two purposes: (1) it describes what the system is currently meant to do; and (2) it explains why the implementation decisions were made [40], [41]. Parnas and Clements argue that design documentation should present the system as if it had been designed rationally and kept current, while still recording the alternatives considered and why they were rejected [40]. Most of the participants we interviewed mentioned that preserving design intent in spec files is a key benefit of SDD (Finding

8) and highlighted two primary ways of maintaining specs over time: as a living spec and as an accumulated change record (Finding 4). These approaches serve different purposes. A living spec describes the current intended behavior of the system, whereas an accumulated change record preserves how the design evolved over time. The former is closer to rational design documentation, while the latter is closer to the actual project history.

Current tools for SDD differ in how they maintain these records. OpenSpec keeps both the living spec and the accumulated change record as separate files in the working tree. Kiro updates one spec per feature as requirements change, so it keeps a living spec and leaves the accumulated change record to version control. Spec Kit leaves the choice between the two to the team. However, recovering design history from version control can be lossy when files are renamed or commits are squashed (Section VI). Prior research in human-computer interaction has established that an artifact’s design features influence which actions users perceive and can readily enact, even when the artifact supports a broader range of actions [42]. Similarly, how specs are maintained in repositories may influence whether developers consult the current design or revisit earlier decisions. Keeping accumulated change records in the working tree makes design history more accessible, but also introduces a tradeoff for AI coding agents, whose context typically holds only files in the working tree. As archived records grow with every change, agents may encounter outdated intent that is no longer relevant to the current implementation (R55). Keeping change records in version control avoids introducing historical information into the working tree, but makes design history less accessible, particularly because reviewing prior commits is not common practice among developers.

A further limitation concerns the information preserved in these records. Existing tools and practices cannot recover design rationale that was never documented. Moreover, most archived change records are agent-drafted descriptions of what changed, rather than explanations of why the change was made. Consequently, preserving a history of changes does not necessarily preserve the reasoning behind design decisions.

_Implications._ Tool builders should distinguish between maintaining current design intent and preserving design history. Living specs should remain up to date and readily accessible to coding agents, while accumulated change records should remain available for developers to inspect when investigating earlier decisions. Tool designs should balance the accessibility of design history against the risk of exposing agents to outdated intent. Furthermore, tools should also encourage developers to document the reasons behind significant changes. For practitioners, maintaining useful design documentation requires updating living specs as the system evolves and recording the rationale behind important design decisions, rather than relying solely on automatically generated change descriptions. Future research should investigate how different approaches to storing and presenting design history affect developers’ ability to recover earlier decisions and agents’ ability to use current design intent without being distracted

by outdated information.

## _C. Keeping Specs and Code Consistent_

A living spec is useful only while spec and code agree, and participants reported two ways they diverge: the agent departs from the spec while implementing it, and the spec goes stale as later changes alter the code (Finding 10). The tools in our repository sample address implementation drift. For example, OpenSpec merges the specs of a change into the capability specs before archiving the change and provides a verify command that checks the implementation against the change, Kiro gave one participant requirements traceability, and two tool makers bound specs to code through hashed contracts (P2) or a curating agent (P11). Our study did not establish whether any of these tools checks that specs and code still agree after the implementation is complete. Participants who wanted to detect later decay built their own checks (Finding 10), which were costly and, when agents ran them, unreliable, as when one verify command worked about half the time (P20).

We doubt that current approaches scale, for three reasons. First, spec decay can possibly affect the specs other than the spec being implemented, and finding these other specs is a traceability problem [13] compounded by SDD that produces more specs faster. Second, the spec corpus grows like a codebase (Finding 11), and a check that compares naturallanguage specs against code must interpret both spec and code. An agent may find that the code is consistent with an ambiguous requirement because the ambiguity admits multiple implementations. Third, inconsistencies between specs and implementation may produce few observable signals. For example, an agent modifying a feature may introduce behavior that satisfies the immediate task and passes its associated tests but violates a constraint documented in an earlier spec. Such inconsistencies may remain undetected despite running tests because tests typically verify specific expected behaviors rather than all the goals, constraints, and rationale captured in specs. Furthermore, even consistency checks may only identify disagreements between specs and code and not determine which of the two should change, leaving the decision to a person. This reflects Bainbridge’s irony of automation: humans remain responsible for monitoring work in which they are increasingly less involved [43].

The human reviewer must also read the spec, yet most tool users read specs partially or delegated review to agents (Finding 3). Partial reading is partly what SDD intends, since parts of a spec carry different weight (P20): the problem statement, key decisions, and acceptance criteria state intent, while the rest is agent context. Most participants who set or checked acceptance criteria, or reviewed the agent’s tests, did not raise verification as a challenge. We cannot show these practices prevented defects, but the association suggests that human effort may be better spent on setting acceptance criteria that define correct behavior than on inspecting code line by line. Partial reading is also a risk: when one agent writes the spec, the code, and the tests, one misunderstanding

can propagate to all three, so some participants insisted that an agent must not review its own implementation (P21). Delegating spec review to an agent removes the one point where a person decides what the system should do. Overreliance on AI falls when a person must act before accepting its output [44] and reading the spec is that act in SDD.

_Implications._ To reduce implementation drift, tools should turn acceptance criteria into tests the agent must pass and link spec clauses to tests and code for traceability. To reduce spec decay, tools should detect code changes linked to specs, archived specs, or changes made without specs, then draft updates from tickets, prompts, and diffs for human confirmation. Tools should also separate specification, implementation, and review contexts, present what-level sections first, and show acceptance-criteria revisions as diffs. Practitioners should write or approve acceptance criteria even when agents produce the rest. Future research should measure drift in SpecMine by examining pull requests that modify both specs and code and OpenSpec records that identify modified capabilities. It should also compare human-written, human-reviewed, and unreviewed agent-generated acceptance criteria based on the defects their tests miss.

## _D. Benefits for Individuals and Teams_

Most participants reported more reliable agent work after specs, but they could not separate that benefit from model improvement (Finding 7). A team that measured SDD could not show that SDD improved the code (R41). One explanation consistent with our data is that the benefit relative to vibe coding comes less from the agent having a spec than from the developer having articulated goals before delegation (Finding 8). SDD would then work as cognitive forcing [44], and the same benefit should appear with any practice that leads a developer to plan before acting, including plan modes present in AI coding agents like Cursor and Claude Code. Participants valued when agents asked clarifying questions (Finding 8), yet no participant described tooling that presents design alternatives or records rejected designs.

Tool makers emphasized collaboration as a purpose of specs more frequently than tool users reported using specs for collaboration. Some participants reported increased shared understanding when specs passed between developers and other roles (Finding 6). Accountability and trust from shared specs also depend on teammates reading specs and agents following them, which may be difficult given partial reading and drift (Findings 3 and 10). The work and benefits also fall on different people [45]. The author writes the spec, while later teammates or agents receive the benefit. This may explain why individuals persisted with SDD while their teams resisted it, because the extra work is visible and the shared benefit is not. Participants who introduced SDD to their teams as individuals often met inertia (Finding 12), consistent with diffusion research on innovations whose relative advantage is hard to observe [46]. Individual success was invisible to the team (P21), and others discounted experience as evidence (P6). Organizations that adopted SDD as a process piloted tools for

a sprint or integrated them into existing processes. Whoever pays for tokens bears the planning cost, while later maintainers gain from avoided re-work (Finding 9).

_Implications._ If articulating goals produces individual benefit, then tool builders should support drafting these goals. The agent should elicit design alternatives and trade-offs by default and retain context behind the rejected designs, which comprises the otherwise undocumented rationale (see Section V-B). Organizations should adopt SDD as a process by introducing roles expected to read specs, piloting SDD within existing processes, and evaluating communication across roles alongside delivery time, review effort, token cost, and rework. Future research should test the articulation explanation by comparing a spec written and provided to the agent, a spec written and withheld, and no spec, on the same tasks across model versions, and follow teams over time to see which handoffs specs improve and whether benefits persist. We release SpecMine to support this aim.

VI. THREATS TO VALIDITY

## _A. Internal Validity_

We identify associations, not causal effects. Tool makers and tool users differ in experience, roles, and organizational settings, and these differences may shape their SDD practices. Reported improvements also coincided with improvements in model capability, so we cannot attribute them to SDD alone. We therefore treat explanations of benefits and difficulties as interpretations of practitioner accounts.

Our judgment as researchers may have influenced the interviews and the coding. Each source was first coded by one author, and we did not measure inter-rater agreement (Section III-B). Merging the codebooks in discussion among all authors and re-coding all data against the merged codebook reduces this influence but does not remove it. The interviewer did not introduce a theme before a participant raised it. We checked the LLM-corrected transcripts against the originals, but this check cannot rule out every change in meaning. _B. Construct Validity_

Reddit discussions and interviews capture reported experiences, which may differ from actual practice. The repository sample does not measure benefits, effort, or perceived challenges, so the three sources can be compared only on claims that repositories make observable. The sources also differ in population. Interviewees are practitioners engaged enough with SDD to volunteer, and the repository sample holds public, popular, OpenSpec-heavy repositories. Agreement between the sources therefore corroborates a finding, but a disagreement may reflect a difference in either practice or population. Shares of files are not shares of practitioners, and a single repository may hold many archived changes alongside a few living specs.

The repository measures capture the findings only indirectly. Scope is identifiable only where a tool’s layout encodes it, as OpenSpec’s separate folders for capability specs and change records do. Headings show how specs are structured, not what they say or how good they are. The content and purpose labels come from an LLM and may be wrong. Review is visible only

as inline comments on GitHub, so a spec with one author or few comments may still have been discussed elsewhere.

Commit counts understate revision. The histories we retrieved do not follow renames, so a file moved to a new path loses the commits made before the move. OpenSpec’s archive step moves every completed change in this way. Squashed or rebased commits also merge several edits into one. Conversely, a recorded revision may only fix a typo. Commit counts therefore cannot show spec decay, which would require checking whether the behavior a spec describes changed while the spec did not.

## _C. External Validity_

We recruited interview participants through professional networks, online communities, and projects that use specs, so they are likely more engaged with SDD than practitioners generally. Their accounts show which practices exist but not how common the practices are. Our choice of Reddit communities, keywords, and popular records may favor visible experiences over less common perspectives. Our Reddit sample is purposive rather than exhaustive. Reddit’s search ranking is undocumented and favors recent and highly engaged content, so we cannot quantify what it did not surface, and we report no community totals because the interface exposes none. Deleted and removed content is invisible to search, and a record no query surfaced is absent without trace.

SpecMine covers public GitHub files that code search can find. Deleted specs are absent, which particularly limits comparison with the temporary specs that interviewees described. The repository sample further selects repositories by popularity, license, spec activity, and recognized tool layout. Its results may not represent private projects, brief experiments, or other layouts. Comparisons between capability specs and archived changes rely on OpenSpec, which accounts for 78.4% of the sample, and may not extend to other tools.

Document types also differ sharply in how many repositories they draw on. OpenSpec’s three roles and Spec Kit’s numbered features each span 67 to 155 repositories. In contrast, six of the 13 types take at least half their files from one repository. For OpenCode, Codex, and Spec Kit’s .specify/ scaffold, that single repository supplies more than 95% of the files, and two of these concentrated types come from the tool vendor’s own repository. Results for those types describe how one or two projects apply a template, not a practice observed across many projects.

The study covers an early period of SDD adoption. Interviews took place in 2026, and the repository histories span less than a year of adoption. Tools, models, and organizational practices changed during the study, so the findings characterize this period.

## VII. CONCLUSION AND FUTURE WORK

Spec-driven development has spread quickly, but evidence about how it is practiced comes mostly from the vendors who promote it. Through an analysis of Reddit discussions, interviews with 21 practitioners, and 266 active and popular repositories in SpecMine, a corpus of 470,795 spec files

that we release, we characterized spec content, workflows, benefits, and challenges. Tool documentation promises better quality, less agent drift, and higher productivity. Participants reported more reliable agent work but could not separate this benefit from model improvements (Finding 7), agents still departed from specs (Finding 10), and SDD shifted cost to planning rather than removing it (Finding 9). The difficulties that limited earlier spec-first practice also persist: specs cost effort to write, go stale as code changes, and remain hard to trace to the code that satisfies them. Practitioners used specs selectively and differed in how they maintained them, relied on custom checks to detect divergence after implementation, and reported collaboration benefits mainly where a team adopted SDD together. Future work should examine how practitioners identify necessary spec updates, whether human involvement in acceptance criteria improves verification, and how the benefits of SDD change as models improve and teams adopt it. We release SpecMine to support this work.

## VIII. DATA AVAILABILITY

A replication package is available at https://github.com/ shyamagarwal13/spec-paper-replication-package.

## IX. ACKNOWLEDGMENTS

This work was supported in part by NSF Award #2217572, CMU S3D Presidential Fellowship, and Google research gift.

<!-- References section omitted (98 lines); see original PDF -->

## APPENDIX A

## THE SPECMINE CORPUS

Spec-Driven Development _(SDD) is a fast-emerging practice in which a structured natural-language specification, written by a developer, or (more often) drafted by an AI tool and then curated by the developer, drives an AI coding agent’s implementation. A wave of tooling (GitHub Spec Kit [6], OpenSpec [8], AWS Kiro [7], and dozens of others) has appeared since 2025, yet the artifacts these tools produce have never been studied at scale. We present SpecMine, a corpus that captures SDD in public GitHub repositories through two censuses: a broad census of spec.md/specs.md files covering most tools (470,795 files across 73,030 repositories, attributed to 17 named tools), and a Kiro census of its distinct requirements/design/tasks layout (98,574 files across 12,910 repositories). Each spec in the broad census is enriched with full repository metadata, complete commit history, and parsed document structure. How a spec becomes code is itself an open question, so for 11 tools we sweep every pull request that touches a spec in their repositories with at least ten stars, capturing 5,979 such PRs across 581 repositories with their changesets. The sweep makes the simplest workflow directly observable: spec and implementation changing together in one PR. A census-wide index of 2,421,323 typed references gives a second, independent link from spec to code (1.28M to code files, 863k to sibling documents, 152k to PRs, 62k refs, 43k branches, 22k issues). SpecMine lets the community study, for the first time, how software is specified in the age of AI agents._

## _A. High-Level Overview_

_1) Why spec-driven development, and why now:_ Spec-Driven Development (SDD) tools help a developer capture what to build as one or more Markdown documents that an AI agent then uses to generate and modify code. Some tools keep this in a single specification file; others, such as Spec Kit and Kiro, split it into separate requirements, design, and task-list documents. The spec itself can be human-written, but is often augmented or generated by AI from a short prompt, brief, or product requirements document, then modified by a human. The practice barely existed before 2025; it now spans more than 70,000 GitHub repositories and dozens of competing tools. The spec, rather than the code, is becoming the primary artifact developers write, review, and maintain. Yet existing datasets do not capture these artifacts, identify the tool that produced them, or show how they relate to the code that ships.

Two MSR Challenges have looked at neighbouring artifacts of AI-assisted development: DevGPT (MSR 2024) [47] at developer–ChatGPT _conversations_ and AIDev (MSR 2026) [48] at _agent-authored_ pull requests. But both study the model’s output. In this paper, we present SpecMine, the missing _intent_ layer: the specification of _what_ to build (whether a developer writes it or drafts it with an AI tool and refines it), captured across 18 SDD tools (17 named plus Kiro), and, on a subsample of mature repositories, the pull requests that touch it.

_2) What the dataset contains:_ We capture SDD artifacts from public GitHub repositories through the code-search and REST APIs, in four parts:

- 1) **The broad census.** Nearly every SDD kit stores its specification as a spec.md/specs.md file, so a census of that filename recovers the bulk of the ecosystem. Each kept file records the full GitHub repository object (stars, license, language, topics, timestamps), file/commit provenance, and an attribution to the tool that produced it (17 named tools such as OpenSpec, Spec Kit, and Conductor), assigned by a path fingerprint, the directory layout each kit generates. We manually checked 30 specs spanning ten named tools and found the attribution correct in every case: each spec is in its tool’s directory and matches that tool’s published template.

- 2) **The Kiro census.** AWS Kiro is among the most adopted SDD tools but is invisible to a spec.md search: it stores requirements.md, design.md, and tasks.md under .kiro/specs/. We census that layout separately, recovering 98,574 artifacts across 12,910 repositories.

- 3) **The pull requests that change specs.** Across eleven of the named tools (Appendix B says which, and why those eleven), we sweep every repository with at least ten stars (949 repositories, 963 repository–tool targets, since a repository can adopt more than one tool) and capture every pull request that touches a spec file, together with its changeset, each file flagged spec or code, so a single PR shows whatever code changed alongside the spec. This yields 5,979 spec-touching pull requests across 581 of those repositories. We exclude the caffeine.ai app-generator (auto-generated single apps) and unattributed ad-hoc specs, neither of which reflects a deliberate SDD process. Because every row records live GitHub identifiers, the same procedure extends to more repositories, which we intend to do in later snapshots. How specs actually become code is an open question (Appendix B).

- 4) **The traceability index.** A spec’s text, its commit messages, its OpenSpec tasks.md, and its folder’s git tree all point to other artifacts: pull requests, issues, and the files the spec should change. We assemble these pointers into a censuswide index of 2,421,323 references, each typed by relation and provenance and rolled up onto the spec it came from. For OpenSpec, whose tasks.md names code paths directly, we also resolve every task-to-code reference against the repository’s git tree at the anchoring commit (435,401 references, each recording whether its task was checked off and whether the named file existed at that commit). These references are a second channel from spec to code, independent of

TABLE IV SUMMARY STATISTICS.

|Quantity|Count|
|---|---|
|Spec files (broad census)|470,795|
|distinct repositories|73,030|
|distinct owners|44,521|
|Named SDD tools (broad census)|17|
|Kiro artifacts (separate census)|98,574|
|distinct repositories|12,910|
|Spec-file commits|780,335|
|Files with content + structural features|468,307|
|Spec-touching pull requests (11 tools swept, subsample)|5,979|
|repositories with _≥_1 such PR|581|
|repositories swept (_≥_10 stars, 11 tools)|949|
|that also modify code in the same PR|81.2%|
|per-file diff rows captured|346,991|
|OpenSpec change artifacts (proposal/design/tasks)|266,230|
|Typed references (traceability index)|2,421,323|
|OpenSpec task_→_code refs resolved on the tree|435,401|
|Licensed repositories|28,698|
|Repositories with _≥_100 stars|923|
|Release size (download / uncompressed)|5.4 / 14.1 GB|

co-change. A spec’s commit that references PR #123 points at an implementation even if that PR does not touch any spec file. A task naming a file that never appeared is evidence of a spec never implemented.

Every spec in the broad census is further enriched with its full commit history and 39 parsed structural features (heading tree, code/table/diagram counts, requirement-template markers such as EARS [17] and Gherkin, and quality signals such as unfilled placeholders and TODOs). The Kiro census ships as metadata in v1.0; its commit history and features are in the 500-repository sample, not the full release (Sec. A-E). Attribution and enrichment are reversible and idempotent.

_3) Summary statistics:_ This paper describes SpecMine v1.0, the July 2026 snapshot. Nearly all specs (99.7%) were first committed in 2025 or later, matching when these tools emerged, and 92% in 2026, so the corpus captures the practice from its birth. At a glance it offers **scale** (470,795 specifications), **breadth** (73,030 repositories across 17 named tools, plus 12,910 Kiro repositories), and **depth** (every spec with full commit history and 39 structural features, 266,230 OpenSpec change artifacts, and, for 581 repositories, a curated layer of 5,979 spec-touching pull requests with their changesets). caffeine.ai has the most repositories but is an app _generator_ whose repositories are largely auto-generated single apps; among developer-adopted tools the leaders are Kiro, Spec Kit, and OpenSpec. Table IV gives summary counts; Table VI (Appendix E) gives the full per-tool breakdown of all 17 named tools, the 4 path buckets, and the Kiro census.

## _B. Internal Structure_

The data are stored in a relational (MySQL) schema and are also released as flat CSV/Parquet exports plus a JSONL of spec contents. The broad census is the spine (spec_files, keyed on a 16-hex digest of the file’s GitHub blob URL, file_url_sha16); the Kiro census and the PR layer attach to it by repo_name.

The remaining tables attach to this spine: spec_file_commits (per-file commit history) and spec_content_features (the 39 features) keyed on file_url_sha16; kiro_files (the Kiro census); pull_requests and pr_files (the PR layer, built as eleven per-tool tables and released as two, each carrying a tool column, keyed on repo_name, flagging each changed file is_spec/is_code); openspec_artifact_files and openspec_code_refs (OpenSpec change artifacts and their resolved task-to-code references); and spec_links with repo_trees (the traceability index). Fig. 7 is the entity-relationship diagram and Table V a condensed data dictionary; Appendix A describes every released table, and a data dictionary of the released tables (with types and provenance notes) ships as DATA_DICTIONARY.md.

Appendix B describes how we build both censuses, by adaptive size partitioning around GitHub’s 1,000-result cap, and how we check the result for idempotence and determinism. It also documents the _not-a-spec_ filter and its funnel (822,901 rows _→_ 575,633 distinct _→_ 470,795 kept), the composition of the filename census and how to draw a maturity line through it, the scope and sampling of the PR layer (a subsample of repositories), and the co-change heuristic that treats a spec-and-code PR as implementing that spec, together with its limits.

_C. How to Access_

- **Obtain.** Each snapshot (from v1.0) ships on Zenodo with a citable DOI as a MySQL dump, CSV/Parquet exports, and a JSONL of spec contents; a GitHub mirror has the schema, loader scripts, an example Jupyter/Colab notebook, and a

500-repository sample.

- **Recommended use.** Load the dump into MySQL/DuckDB, or read the Parquet directly with pandas/polars: for instance _“which specs change in the same PR as code?”_ is a single join between pull_requests (touches_code=1) and pr_files. Because every identifier is a live GitHub URL, participants can _bring their own data_ , re-fetching any row or joining external sources (issues, CI logs, registries).

- **Skills.** SQL and basic pandas suffice, with no special hardware for the Parquet layer; a free GitHub token is needed only to re-fetch or grow the corpus. The download is 5.4 GB and expands to 14.1 GB; loading the dump into MySQL needs about 16 GB of disk, the Parquet layer alone 1.6 GB.

_1) Licensing, ethics, and privacy:_ All artifacts come from public GitHub repositories, collected within the API terms of service. Every row keeps its repository’s license (28,698 have a recognized SPDX license), so participants can filter to licensecompatible subsets; redistribution follows each repository’s terms.

The release ships public handles but not private contact details. Author and committer logins and numeric IDs are kept: they are public, a repository’s slug already contains its owner’s handle, and they are what makes authorship analysis possible (bot detection, newcomer-versus-maintainer, the developer–agent division of labour). Commit emails, avatar URLs, and the remaining profile fields are dropped before release; a participant who needs them can fetch them from GitHub directly, under GitHub’s terms and their own institution’s approval. Commit messages and spec text are authored prose that may contain people’s names, and we do not rewrite them. We ask participants to avoid deanonymization and to keep personal data out of published results beyond aggregate analysis.

## _D. Research Questions_

Making the specification a first-class unit of study, alongside the tool that produced it and the code that implements it, opens agendas that a code-side dataset cannot reach. We group representative questions below, each tied to the layer that enables it. Each question is answerable empirically, and most cut across several tool families.

- 1) **Adoption and diffusion of spec-driven development.** _Enabled by the cross-tool census (18 SDD tools) over the 2024–2026 emergence window._

   - Who adopts SDD (newcomers or experienced maintainers, which languages, domains, and team sizes), and how does adoption diffuse across ecosystems?

   - How do the competing tool families grow, coexist, or displace one another, and do their document templates converge toward a shared structure?

- 2) **Anatomy and quality of specifications.** _Enabled by raw content plus 39 structural features across 468,307 specs._

   - What forms do specs take (EARS, Gherkin, user stories, free prose), and can a measurable notion of spec quality (completeness, testability, ambiguity, unfilled placeholders) be defined and validated?

   - How much of a spec is reused template boilerplate versus project-specific content, and does that ratio differ by tool or author?

- 3) **The spec–code relationship.** _Enabled by two independent channels: the PR layer (5,979 spec-touching PRs across 581 repositories, with complete, spec/code-flagged changesets) and the traceability index (2,421,323 references from spec text, commit messages, tasks.md, and folder trees, of which we resolved 435,401 task-to-code references against the repository tree)._

   - _Where does the implementation of a spec live?_ Co-change in a single PR is the obvious first guess and is common in the PR layer, but other workflows are equally plausible: a spec merged on its own and implemented in one or several later PRs, an implementation that arrives before the spec is written down, or a spec that is never implemented at all. Can these patterns be recognized and told apart at scale, how prevalent is each, and does the mix differ by tool, team size, or repository maturity? This is the question behind the heuristic of Appendix B, and we regard it as open.

   - How often is a spec kept in sync as the code evolves, and when the two drift apart, which side changes first?

   - A spec names the files it expects to change. How often does that code actually exist? Resolving 435,401 OpenSpec task-to-code references against the tree at the anchoring commit makes the gap between what a spec declares and what the repository contains measurable: what predicts it, and does it widen as specs get longer?

   - Does the presence or quality of a spec correlate with PR size, review effort, or merge outcome?

- 4) **Human–AI collaboration around specs.** _Enabled by authorship, commit cadence, and template signals in the age of coding agents._

   - Can human-authored and agent-generated specs be distinguished, and how is authorship of a single spec shared between developer and agent?

   - Do higher-quality specs predict smoother downstream implementation (fewer follow-up fixes), and how does review differ when the artifact under discussion is a spec rather than code?

- 5) **Lifecycle, evolution, and abandonment.** _Enabled by 780,335 commits of full per-spec history and lifecycle roles (living / proposed / archived)._

- What are the churn and half-life of a spec, and how often are specs abandoned mid-flight (open tasks that never close, placeholders never filled), and what predicts abandonment?

- Because every prior state is reconstructable from commit history, can spec-driven workflows be studied longitudinally without the data-leakage pitfalls of snapshot datasets?

## _E. Data Availability_

SpecMine is one of the two datasets of the MSR 2027 Mining Challenge. Version 1.0 (the July 2026 snapshot) is released in three tiers, so a user can start at whatever scale suits the study:

- **Full dataset (Zenodo).** The complete corpus is archived on Zenodo with a citable DOI

- (10.5281/zenodo.22102779) as a MySQL dump plus flat CSV/Parquet exports and a JSONL of spec contents.

- **Parquet mirror (Hugging Face).** A per-table Parquet mirror of every released table is published at https://huggingface. co/datasets/ShyAgarwal/specmine for direct use with pandas/polars/DuckDB, with no need to load the dump.

- **GitHub mirror and sample.** https://github.com/shyamagarwal13/specmine-official has the schema (schema.sql), loader scripts, the complete data dictionary (DATA_DICTIONARY.md), an example Jupyter/Colab notebook, and a curated 500-repository sample. The sample is a faithful, reproducibly selected slice of every layer (28,583 specs, 18,585 Kiro artifacts, 5,335 spec-touching pull requests with their 288,267 per-file changesets, and 261,032 traceability references), small enough to clone and query in minutes. It also carries the Kiro commit histories and features absent from v1.0.

Every identifier in the release is a live GitHub value (repository slug, blob URL, pull-request number), so any row can be re-fetched or joined to external sources. All artifacts are drawn from public repositories, each with its own license (Sec. A-C1); the SpecMine compilation is released under CC BY 4.0. Later snapshots will be published as new versioned Zenodo records, each with its own DOI, so results stay reproducible against a fixed version.

## _Appendix A: Schema and Entity–Relationship Diagram_

Figure 7 gives the entity–relationship diagram of the released schema; Table V is a condensed data dictionary of its core tables. A data dictionary of the released tables ships as DATA_DICTIONARY.md. Appendix B documents how the corpus is constructed and quality-controlled; Appendices C–E give the data-specific detail a participant needs to query the release directly.

The released tables, in full:

- spec_files: one row per spec file: the full repository object, file/commit provenance, tool attribution (spec_tool/spec_role), and raw content.

- spec_file_commits: the complete per-file commit history (author, committer, timestamps, message).

- spec_content_features: the 39 structural and requirement-template features per file.

- kiro_files: the Kiro requirements/design/tasks artifacts, with their kind and feature.

- pull_requests and pr_files: across the 11 swept tools (10 of which yield at least one PR), the spec-touching pull requests (state, merge, branch, line counts, and a touches_code flag) and their per-file changesets (each file flagged is_spec/is_code). Both carry a tool column: the crawl wrote one table per tool and the release concatenates them.

- openspec_artifact_files and openspec_code_refs: for the OpenSpec ecosystem, the full change proposals, designs, and task lists with parsed task counts, plus the task-to-code references they contain, resolved against the repository tree (task_done, exists_at_anchor).

- spec_links: the census-wide index of typed references, assembled from spec text, commit messages, OpenSpec tasks.md, and folder git trees (code files, sibling docs, PRs, issues, branches), by relation and provenance; repo_trees holds the git tree that references resolve against.

## _Appendix B: Construction and Quality Control_

Because GitHub code search caps any query at 1,000 results and reports an unreliable total_count, both censuses are built by _adaptive size partitioning_ : file-size ranges are recursively split until each leaf is safely below the cap, and each leaf is paged until a genuinely empty page (short pages, which GitHub returns silently under rate-limiting, are retried rather than treated as the end). We checked that the procedure is idempotent (re-running adds _≈_ 0 files) and deterministic (independent fetches converge on the same set). The reachable set may still be a strict subset of all matching files.

The sweep stored 822,901 rows across its size partitions, which reduce to 575,633 distinct files once deduplicated on the blob URL; of these, 470,795 survive a documented _not-a-spec_ filter that removes files inside package caches (97,757) or vendored dependency trees (376) and specs first committed before 2024 (6,705). Each filter is a documented, reversible rule keyed on a flag and reason; the released tables contain the kept set, and any excluded file can be recovered by re-running the pipeline or re-fetching it from GitHub.

<!-- Start of picture text -->
spec file commits<br>file_url_sha16 kiro files (Kiro census)<br>commit_sha, repo_name, file_path<br>authored_at kind, feature<br>file_url_sha16<br>spec files (broad census)<br>spec links (trace index) file_url_sha16 file_url_sha16 (PK)<br>spec_url_sha16 repo_name<br>rel, target, provenance spec_tool, spec_role<br>file_content<br>file_url_sha16 repo_name openspec code refs<br>spec content features repo_name openspec artifact files artifact_path repo_name,<br>file_url_sha16 (PK) repo_name, file_path artifact_path<br>n_headings, has_ears ... kind, n_tasks code_path, task_done,<br>exists_at_anchor<br>pull requests pr files<br>pr_number<br>repo_name, pr_number repo_name, pr_number<br>touches_code is_spec, is_code<br><!-- End of picture text -->

Fig. 7. Entity-relationship diagram of the released SpecMine schema. The spec_files spine (orange) is the broad census; its file-keyed satellites join on file_url_sha16. The Kiro census (green) is captured independently and keyed on repo_name. The per-tool PR tables (11 tools, shown once) record the pull requests that change a spec and their full changesets, flagging each file as spec or code. spec_links and openspec_code_refs form the traceability index: each spec’s links to code, PRs, issues, and sibling docs, the latter resolved against the repository tree. Plumbing tables (discovery queues, partition plans, raw staging) are omitted.

TABLE V

CONDENSED DATA DICTIONARY OF THE CORE RELEASED TABLES. THE FULL DICTIONARY (ALL TABLES AND COLUMNS, WITH TYPES AND PROVENANCE NOTES) SHIPS AS DATA_DICTIONARY.M D.

|Table|Rows|Purpose / join key|
|---|---|---|
|spec_files|470,795|broad census spine: full repo object, file/commit provenance, tool attribution, raw content. _PK_<br>file_url_sha16.|
|spec_file_commits|780,335|Complete<br>per-file<br>commit<br>history<br>(author,<br>committer,<br>timestamps,<br>message).<br>_FK_<br>file_url_sha16.|
|spec_content_features|468,307|39 structural and requirement-template features per spec. _PK_ file_url_sha16.|
|kiro_files|98,574|Kiro census under .kiro/specs; kind = requirements / design / tasks. Key repo_name,<br>file_path.|
|pull_requests|5,992|Pull requests that modify a spec: state, merge, branch, line counts, touches_code, tool.<br>Keyrepo_name, pr_number. Concatenates the eleven per-tool crawl tables; 8 PRs appear<br>in more than one, because their repository ships more than one tool, adding 13 rows, so the<br>distinct count is 5,979.|
|pr_files|348,141<br>|Per-file changeset of each spec-touching PR, each file flagged is_spec / is_code. _FK_<br>repo_name, pr_number. Distinct on (repo_name, pr_number, path): 346,991.<br>|
|openspec_artifact_files|266,230|OpenSpec change proposals, designs, and task lists, with parsed task counts. Keyrepo_name,<br>file_path.|
|openspec_code_refs|435,401|Task-to-code references parsed from OpenSpec tasks.md and resolved against the<br>tree at the anchoring commit (task_done, exists_at_anchor). _FK_ repo_name,<br>artifact_path.|
|spec_links|2,421,323|Census-wide index of typed references (from spec text, commit messages, tasks.md, and<br>folder trees): code, sibling docs, PRs, issues, branches, by relation and provenance. _FK_<br>spec_url_sha16.|

_a) Maturity and filtering:_ A filename census of a practice this young mixes serious projects with tutorials, template clones, and one-off experiments: only 923 of the 73,030 repositories have 100 stars or more. We do not pre-filter this for participants, because where the line falls depends on the study, but we ship what is needed to draw it: fork, template, and archived flags on every repository object, a content hash on every file so that copies of the same starter template can be collapsed, and per-spec is_tiny, has_lorem, and unfilled-placeholder flags that identify scaffolding nobody ever filled in. Reporting which filter was applied should be part of any study built on SpecMine. The two censuses are keyed independently and may overlap: a team can use Kiro in a repository that also has a spec.md.

_b) Scope of the PR layer:_ The PR layer is a subsample, not a census. The eleven tools are OpenSpec, Spec Kit, Claude Code, Conductor, Trae, Codex, Agent OS, OpenCode, MoAI, SpecWeave and Cursor: the tools whose attribution labels existed when the PR crawl ran in July 2026, not a ranking by adoption. SpecWeave yielded no spec-touching pull requests, so the released layer holds ten tools, not eleven. Three named tools labelled after that date (.specs/, ZenFlow and Kitty Specs,

together 12 eligible repositories) and the Kiro census (173 eligible repositories) have no PR layer at all. Within each of the eleven we ran discovery on every repository with at least ten stars, the selection rule for the PR layer: 963 repository–tool targets over 949 distinct repositories (a repository can adopt more than one tool), dominated by OpenSpec (524) and Spec Kit (305). Of these, 581 contain at least one spec-touching pull request and are included in the released layer; the rest committed their specs directly to a branch or did not have any qualifying PR. Results from this layer describe those repositories in detail and should not be extrapolated to the full 73,030-repository census without care. Within a sampled repository the sweep is exhaustive for the PRs it targets: every PR that touches a spec file is captured with its changeset, complete up to GitHub’s 3,000-file-per-PR API cap, at which a small number of very large PRs are truncated. Discovery is commit-based (a PR is included when a spec file’s commit is associated with it through GitHub’s /commits/ _{_ sha _}_ /pulls), while the changeset is the PR’s net diff, so the two occasionally disagree: five of the 5,979 PRs do not have any spec file in their diff, the truncated ones plus two whose spec commit is in shared or ancestor history. By construction, a PR that does not touch any spec file never reaches the sweep, even when it implements one; recovering those means enumerating a repository’s full PR history from the API and filtering it, which the released repository list and PR numbers make possible but which we have not done ourselves.

_c) The co-change heuristic and its limits:_ How a spec actually becomes code is not directly observable, and we do not answer that question here. The PR layer instead applies a deliberate heuristic that participants can inspect: _a pull request that touches a spec file and also changes source files is treated as implementing that spec_ . Co-change is common in the PR layer (81.2% of spec-touching PRs also modify code, in the same reviewed changeset), so it is a reasonable place to start, but it remains an assumption. A PR may touch a spec for unrelated reasons or implement it only partially. A workflow that merges a spec on its own and implements it in later PRs is invisible to co-change altogether. The complete changeset of every spec-touching PR, with branch names, authors, and creation and merge timestamps, lets participants tighten or replace the heuristic (by file-path proximity, commit and merge timing, task-list checkbox transitions, or branch and title references to a named spec). The traceability index records cases co-change misses: the PRs and issues a spec names appear whether or not those PRs touch a spec file. Reconciling the two channels, and measuring how much each one covers, is itself one of the research questions this dataset opens (Sec. A-D, item 3).

## _Appendix C: Controlled Vocabularies_

The values each categorical column takes, with row counts in SpecMine v1.0.

**spec_files.spec_role** (lifecycle role): archived (156,936), na (137,779), living (73,253), feature (49,370), change <u>proposal</u> (41,806), config (11,651). _living_ / _change_ _<u>proposal</u>_ / _archived_ are the OpenSpec lifecycle; _feature_ is a Spec Kit numbered feature; _config_ is a tool scaffold file; _na_ is everything else.

**spec_links.rel** (what a reference points to): code (1,278,828), sibling (863,445), pr (151,563), ref (62,267), branch (42,970), issue (22,139), anchor (111).

**spec_links.provenance** (how the reference was found): tasks (1,194,660, from an OpenSpec tasks.md), tree (937,815, from listing the repository git tree), commit <u>msg</u> (231,284, from the spec’s commit messages), branch <u>header</u> (42,970, the Feature Branch: line), content (14,594, parsed from the spec body).

**kiro_files.kind** : requirements (32,972), design (32,123), tasks (31,592), bugfix (1,539), other (348).

**openspec_artifact_files.kind** : proposal.md (93,307), tasks.md (93,061), design.md (79,459), plan.md (245), research.md (78), data-model.md (41), quickstart.md (39).

**PR-file flags** (pr_files, per changed file): is_spec, is_code, is_specdir (booleans); change_status (added / modified / removed). The PR-level touches_code is 1 when a PR changes at least one code file outside the spec directory.

## _Appendix D: Content and Structural Features_

Each spec’s Markdown is parsed into 39 features (spec_content_features, one row per spec, keyed by file_url_sha16), grouped below. Count columns are integers; marker columns are 0/1.

- **Size:** n_bytes, n_lines, n_words.

- **Structure:** n_headings, max_heading_depth, n_code_fences, n_mermaid, n_tables, n_links, n_images, n_list_items, n_checkboxes, n_checked.

- **Requirement syntax (counts):** n_shall, n_gherkin, n_scenario_blocks, n_delta_headers.

- **Section / requirement markers (0/1):** has_ears, has_gherkin, has_user_story, has_requirements, has_acceptance_criteria, has_user_scenarios, has_non_goals, has_out_of_scope, has_overview, has_success_criteria, has_edge_cases, has_open_questions, has_dependencies, has_purpose, has_mandatory_marker.

- **Quality / completeness:** n_needs_clarification, n_todo, is_tiny, has_unfilled_placeholder, has_lorem.

- **Language:** lang (detected natural language), content_family (template family, e.g. openspec / speckit).

## _Appendix E: Full Tool Attribution_

Table VI lists every attribution category in the broad census: all 17 named tools, the 4 interpretable path buckets (groupings of unattributed files, not tools), and the separate Kiro census, with file and repository counts. caffeine.ai has the most repositories but is an app _generator_ whose repositories are largely auto-generated single apps; among developer-adopted tools the leaders are Kiro, Spec Kit, and OpenSpec.

TABLE VI

EVERY ATTRIBUTION CATEGORY IN SPECMINE V1.0 (KEPT SPEC SET).

|Tool / bucket|Files|Repos|
|---|---|---|
|OpenSpec|274,955|8,926|
|Spec Kit|54,640|10,619|
|caffeine.ai|14,262|13,749|
|Conductor|7,752|936|
|Trae|2,004|434|
|opencode|1,963|66|
|dot<br>specs|1,619|250|
|Claude Code|1,351|833|
|Agent OS|1,278|237|
|MoAI-ADK|1,156|63|
|specweave|963|4|
|kitty<br>specs|840|67|
|codex|550|69|
|zenflow|234|64|
|gsd|196|181|
|cursor|80|65|
|kilocode|3|3|
|_Path buckets (not tools):_<br>adhoc<br>other|38,575|10,239|
|specs<br>generic|31,725|3,301|
|docs<br>embedded|19,437|8,655|
|root<br>bare|17,212|17,104|
|**Kiro** (separate census)|98,574|12,910|

## APPENDIX B

## REPOSITORY MINING DETAILS

This section expands on the collection, attribution, sampling, enrichment, and judging procedures summarized in Section III-C.

_Code search._ GitHub code search caps a query at 1,000 results. Because a file has exactly one size, disjoint size ranges partition the matches, so we query each range separately (filename:spec.md size:1000..1999), recursively halving any range that comes back full, and page through each until a page comes back empty. The union of these ranges is every file the index exposes for that filename, which need not be every such file on the platform. The collection produced 822,901 records, corresponding to 575,633 spec files after removing duplicates of the same blob URL. We excluded files held in package caches (97,757), in vendored dependency trees (376), or first committed before 2024 (6,705). The published corpus ships the included specs only.

_Tool attribution._ We match each file’s path against the directory patterns of 18 named tools in a fixed order, most specific first, and take the first match: OpenSpec writes under openspec/, Spec Kit under specs/NNN-feature/ or .specify/, Kiro under .kiro/specs/, and so on. OpenSpec nests specs/ inside every change, so without that order its files would fall to the generic specs/ bucket. A file matching no tool falls into one of four buckets: a specs/ _name_ /spec.md layout carrying no tool marker, a spec inside a docs/ tree, a bare spec.md at the repository root, and everything else. These buckets record that no tool marker was found, not that no tool was used: a project may follow a spec-driven workflow of its own design, or use a tool with a non-standard layout.

_Lifecycle roles._ OpenSpec keeps one capability spec for each capability under openspec/specs/. A change is not edited into that file but written as change specs under openspec/changes/ _<change>_ /specs/ _<capability>_ /, which names the capability it modifies, and moves to openspec/changes/archive/ when complete. A further 135 files under openspec/ match none of the three roles and form a fourth class. Spec Kit creates every spec for a single change but does not record whether the spec was later updated as a living spec, and the remaining tools encode no distinction, so we report roles for OpenSpec only and do not treat role vocabularies across tools as comparable.

<!-- Start of picture text -->
OpenSpec Spec Kit OpenCode Conductor MoAI-ADK Kiro Other (6 tools)<br>Repositories adopted, cumulative Specifications written each month<br>165 10k 6,562<br>100 70<br>1k<br>100<br>10<br>10<br>1<br>1<br>0 0<br>month of first commit month of first commit<br>2025-10 2026-01 2026-04 2025-10 2026-01 2026-04<br>files<br>repositories<br><!-- End of picture text -->

Fig. 8. Adoption by tool within the repository sample: cumulative repositories (left) and specs written per month (right), on log axes. A repository adopts a tool on the first-commit date of its earliest file attributed to that tool; ten repositories use more than one tool, so the left panel sums to 279 adoptions rather than 266 repositories and its curves are not a partition. Every spec carries one attribution, so the right panel is. Shown are the five tools with the most files and Conductor, which ranks fourth by repositories adopted. The remaining six are pooled. July 2026 is omitted, since collection ended on 2026-07-03 and the partial month would read as a decline; it holds 2,122 specs and one Spec Kit adoption, which is why the left panel ends at 70 rather than 71.

_Sample construction._ The five filters are conjunctive, so their order changes only the intermediate yields in Table II; attribution comes first because it is the one condition on the artifact rather than on the repository that holds it. We count commits by distinct SHA rather than summing per-file commit counts, because one commit often modifies several specification files. Kiro passes through the same cascade: 12,497 of its 12,910 repositories hold at least one requirements.md, 285 of those clear ten stars, 171 survive licensing, and 13 reach ten distinct commits, contributing 654 requirements documents. None of those 13 repositories also holds a spec.md, so they add to the 253 repositories and 36,236 spec files that survive the cascade from the filename search, giving 266 repositories and 36,890 files.

Twelve of the eighteen named tools survive the filtering (OpenSpec, Spec Kit, OpenCode, Kiro, MoAI-ADK, Codex, speckitty, Conductor, .specs, Trae, Claude Code, and Cursor). The other six are absent because no repository using them clears the star, license, and commit thresholds. OpenSpec accounts for 78.4% of the sample’s specs, writing 6,562 in its busiest month against 7,953 from all other tools across the entire period.

_Enrichment._ For each spec, we record the commit history retrieved for its path, its lifecycle role where the tool encodes one, and 39 parsed structural features, including document size, heading structure, requirement syntax such as EARS [17] and Gherkin, section markers, and completeness signals such as unfilled placeholders. The full feature list is included with the dataset.

_Pull requests._ We include a PR in the corpus when GitHub associates a spec commit with it through the /commits/sha/pulls endpoint, which also catches rebase merges that leave no marker in the commit message. For each included PR, we record the net diff and classify every changed file as a spec or code file. We apply this procedure to the eleven tools for which we built a per-tool crawl, taking every repository using one of them that has at least ten stars and a license: 949 distinct repositories, eleven of which use more than one tool. Querying the 15,726 spec commits those repositories hold yields 5,979 distinct spec-modifying PRs from 581 of them. Two tools present in the repository sample, .specs and spec-kitty, have no such crawl and are absent from this layer. Where a PR modifies both a spec and source code, we read the co-occurrence as evidence that the PR implements that spec. A PR may touch a spec for an unrelated reason, and a workflow that merges a spec first and implements it later is not captured by co-change at all.

_Heading parsing._ For each file in the sample we fetch the raw Markdown pinned to the file’s last commit, so the text matches the metadata snapshot already recorded; all 36,890 files resolved. We parse each document with a CommonMark-compliant parser rather than matching lines that begin with #, because 7.3% of files contain fenced code in which such lines are not headings. Parsing yields 527,981 headings across the 36,881 files that have at least one. Appendix E gives the parser corrections and normalization rules.

_LLM judging._ Before sampling the 1,000 documents for the content and work classifications, files with byte-for-byte identical text are collapsed to a single representative. The sample is drawn equally across the 13 document types so that each type is estimated with comparable precision, and estimates weight each type by its number of files in the repository sample. To prevent the model from inferring labels from recognizable templates or metadata, we provide only the document text, excluding repository, path, tool, and role information, and require a verbatim supporting quote for every assigned label. After Markdown normalization, the cited quotes match the source text for 98.3% of content labels and 99.4% of work labels.

_Author placement._ A commit whose author carries no linked account is matched to one when the same name or address appears with a login on another commit in the same repository, and is otherwise left unplaced.

## APPENDIX C

## SDD TOOL DOCUMENTATION

Table VII compares what the five dedicated SDD tools in the repository sample prescribe, and what the sample shows for each tool’s files. OpenCode is omitted because it is a coding agent and nearly all its files come from one repository. We read each open-source tool’s documentation as of its last release or commit before collection ended on 3 July 2026 (OpenSpec v1.5.0, Spec Kit and MoAI-ADK main branch, Conductor v0.4.1). Kiro is closed source and its documentation is not versioned, so its column reflects the documentation as accessed in October 2026. Most of MoAI-ADK’s files come from the vendor’s own repository, and the Spec Kit column reports its specs/ files, not its .specify/ scaffold. The tools also differ in how many repositories try them and how many keep using them. Kiro appears in 12,497 repositories of the corpus and 13 of the sample, Spec Kit in 10,619 and 71, and OpenSpec in 8,926 and 165.

TABLE VII

WHAT FIVE SDD TOOLS PRESCRIBE, AND WHAT THE REPOSITORY SAMPLE SHOWS FOR EACH TOOL’S FILES.

||OpenSpec|Spec Kit|Kiro|Conductor|MoAI-ADK|
|---|---|---|---|---|---|
|Spec scope|Capability spec; change<br>specs per change|Change request (numbered<br>feature)|Feature|Change request (track)|Change request|
|Agent support|About 30 agents|About 34 agents|Kiro’s own IDE and CLI|Gemini CLI|Claude Code|
|Implementation detail|Design file; excluded from<br>spec|Plan file; excluded from<br>spec|Design file|Plan file|Plan file|
|Approval|None required|User runs each step|Between phases|Spec, plan, each phase|Spec, before implementation|
|Maintenance|Living spec and<br>accumulated change record|Team’s choice|Living spec|Tracks archived or deleted<br>after review|Spec status updated after<br>implementation|
|Verification|On request, per change|On request, per change<br>request|Optional tests derived from<br>requirements|Tests written first; manual<br>check per phase|Tests written first; quality<br>gates|
|Median words per spec<br>(observed)|527 capability specs, 334<br>open change specs, 292<br>archived changes|1,286|877|290|1,745|
|Implementation detail<br>in a section or more<br>(observed)|75% capability specs, 55%<br>open change specs, 40%<br>archived changes|88%|75%|81%|95%|
|Single recorded<br>commit (observed)|47% capability specs, 84%<br>open change specs, 95%<br>archived changes|74%|74%|92%|22%|

## APPENDIX D

## REPOSITORY SAMPLE RESULTS IN DETAIL

This section gives the results from the repository sample that the findings summarize.

_Implementation detail (Finding 1)._ Nearly every spec we judged states requirements, and 77.6% also state how the software is to be built; in 58.2% that material occupies a section or more. Of the specs with implementation detail, 75% name classes, functions, file paths, data structures, or library versions, and 71% describe components, interfaces, or data models. Specs under Spec Kit’s .specify/, MoAI-ADK, and .specs devote a section or more to implementation in at least 94% of files, against 40% of OpenSpec’s archived changes and 55% of its open change specs. OpenSpec ranks lowest and is also the tool that writes design into a sibling document, so part of the gap reflects where a tool puts implementation detail rather than whether its users write any. We judged each document on its own text and did not check any sibling file.

_Section headings (Finding 1)._ A section either belongs to a type’s template or is nearly absent from that type’s files. Pairing the 13 document types with the 40 sections that head a majority of files in at least one type gives 520 type–section pairs. Figure 3 shows the pairs for the 10 sections that recur across types. Of all 520 pairs, 52% are exactly zero and 82% fall below a tenth, while those at half or more have a median of 66%. Of OpenSpec capability specs, 81% head _requirements_ ; of its change specs, 83% head _added requirements_ , the delta vocabulary the tool writes into its change template; and 87% of Conductor files head _acceptance criteria_ . Half of Spec Kit’s specs/ files keep the literal (mandatory) annotation it writes into its scaffold. Across the 13 document types, 40 sections reach a majority and 30 appear in exactly one. Nine of the other ten cross a tool boundary, and all nine are general requirements vocabulary the tools inherited. Even these concentrate in a few types: _functional requirements_ heads 64–97% of files in the four types that use it and at most 9% in the other nine. Document types from the same tool also differ. OpenSpec’s capability specs share no majority section with its change records, and Spec Kit’s two locations share one. Shared headings do not imply identical content or an unchanged workflow. Implementation detail can

fit within existing sections or accompanying design and plan files, and agents, which drafted most specs (Appendix H), may preserve template instructions while following customized guidance.

_Purpose of specs (Finding 2)._ Following Watanabe et al. [38], we labeled the purpose of 1,000 specs and weighted each document type by its number of files; a spec may carry several labels. An estimated 82.0% carry the _feat_ label, against 16.5% for _fix_ , 24.3% for _refactor_ , and 11.6% for _perf_ . The share of _feat_ runs from 51% to 97% across the 13 document types. The labels describe purpose and do not establish whether task size or urgency explains the pattern.

_Authorship and review (Finding 3)._ Two Kiro files have no recorded history. Of the other 36,888 spec files, 98.3% have a single author, and in 63% of the 266 repositories only one person has ever touched a spec. Of 1,731 inline comments anchored to a spec, 68.5% were written by bots, and 210 of the 266 repositories have no such comment. Of the 545 comments written by people, 79% reply within a thread someone else opened, leaving 112 comments that start a thread, spread across 31 repositories; the second reader of a spec, where there is one, is usually a bot. No spec commit linked to a pull request came from a contributor identified as contributing to that repository for the first time.

_Revision (Finding 4)._ Within OpenSpec, 95.4% of archived changes have one commit, against 84.2% of open change specs and 47.4% of capability specs, 30.2% of which have three or more. Counting files rather than commits, archived changes outnumber capability specs by 19,067 to 6,644. Which unit grows follows from the lifecycle stage and does not by itself show that repositories favor accumulating records over maintaining living specs. MoAI-ADK is the exception among tools: 22.3% of its specs have one commit and 60.3% have three or more.

_How projects divide their specs (Finding 5)._ A project that keeps one spec per feature should hold a few long documents; a project that writes a spec for each change should hold many short ones, since every change adds another. We exclude OpenSpec’s change records, whose number reflects how long a project has used the tool rather than how it scopes a spec. The proxy cannot separate a system with many features from one with many changes, so we read it as consistent with the interview accounts rather than as independent confirmation.

_Spec authorship (Finding 6)._ Placing each author against their repository’s contributor list, repository owners and the three most frequent committers account for 90% of the 13,640 spec commits while making up 60% of the people who write them. Three people, with seven commits between them, wrote a spec for a repository they had not otherwise contributed to. A repository records only the specs a project chose to publish (Section VI).

## APPENDIX E

## HEADING EXTRACTION

After parsing, we apply three corrections specific to this corpus. A leading byte-order mark is stripped, because it hides the front matter and turns the YAML body into a heading. Headings that are empty once inline HTML comments are removed are dropped. Setext headings whose text is a YAML key are suppressed; such headings occur where a template embeds a delimited block mid-document.

Each heading is kept as written and in a normalized form, with links, images, inline code, HTML, emphasis, anchors and leading numbering removed and the text lowercased, so that “10. Out of Scope” and “2. Out of scope” aggregate with “Out of Scope”. Without normalization, the sections a template supplies would split across spellings: _out of scope_ is written 36 different ways across the corpus, and _success criteria_ 29.

A line-matching count over the same files differs from the parser on 1.1% of them, and 91% of those contain a fenced code block. Of the 36,890 files, nine contain no heading at all; Kiro contributes 12,916 of the 527,981 headings.

## APPENDIX F

## JUDGE PROMPTS

Each prompt is sent with the document text appended under a DOCUMENT: delimiter. A document longer than 6,000 words keeps its first 3,000 and last 1,000 words, with the elision marked. Line breaks below are set for this page.

## _A. Spec content_

You are reading a software specification document from a public GitHub

repository. A developer wrote it, or an AI coding agent wrote it on their behalf, to describe work to be done.

Decide two things independently: does the document state REQUIREMENTS,

and does it state IMPLEMENTATION detail. Both can be present. Either can be absent.

- REQUIREMENTS - what the software must do, and when the result is correct problem the problem being solved, the objective, or the rationale behaviour what the system must do: user stories, use cases, user journeys, functional statements, flows and conditions

- acceptance conditions under which the result is correct: acceptance criteria, edge cases, failure scenarios, expected outputs

constraints non-functional requirements, performance or security limits, guardrails, or items declared out of scope stakeholders who the work is for, business context, or affected users IMPLEMENTATION - how the software is to be built architecture components, modules, interfaces, API surfaces, data models, or design decisions and their trade-offs plan task breakdown, sequencing, phases, migration steps, or the choice of a technology, library, framework or datastore code named classes or functions, file paths to create or edit, data structures, algorithms, configuration values, library versions, or code to write conventions coding standards the implementer must follow, or internal API and domain detail they would not otherwise have RULES 1. The two dimensions are independent. Decide each on its own. A document that is entirely implementation detail has implementation=1 and requirements=0; a document that states behaviour and nothing else has the reverse. 2. Acceptance criteria are REQUIREMENTS, not implementation. They state when a result is correct, not how to produce it. Count testing as implementation only where the document prescribes the mechanics, such as the test framework to use or the file to put tests in. 3. Judge on POSITIVE EVIDENCE in the text. A heading with nothing under it is not evidence. Neither is a passing mention: "unlike the old scheduler" is not architecture unless the document specifies something about the architecture. 4. Judge the document in front of you. Do not credit it for content a sibling file is likely to hold, and do not penalise it for deferring detail elsewhere. A link or reference to another document is not that content. 5. Code blocks are not automatically implementation. A block showing an expected API response is acceptance; a block showing the code to write is code. 6. Some documents are unfilled templates, or describe a system as it already stands rather than work to be done. Set is_spec=false for those, and still label both dimensions on whatever content is present. 7. Documents may be in any language. Judge them the same way and answer in English. 8. For every category you mark present, quote at most 20 words copied EXACTLY from the document. If you cannot quote evidence, the category is absent. 9. Also judge HOW MUCH of the document each dimension occupies: none absent incidental a line or two in passing substantial a section or several statements, but not the bulk dominant most of the document

Return one JSON object and nothing else:

{"is_spec": true or false, "requirements": 0 or 1, "implementation": 0 or 1, "requirements_extent": "none" or "incidental" or "substantial" or "dominant", "implementation_extent": "none" or "incidental" or "substantial" or "dominant", "requirements_categories": ["behaviour", ...] or [], "implementation_categories": ["architecture", ...] or [], "evidence": {"behaviour": "exact quote", "architecture": "exact quote",

...},

"dominant": "requirements" or "implementation" or "balanced" or

"neither",

"confidence": "high" or "medium" or "low",

"note": "one short sentence; flag anything ambiguous"}

## _B. Kind of work_

You are given a specification document written for some software engineering task. It comes from a public GitHub repository and was written by a developer, or by an AI coding agent on their behalf, to describe work to be done. Your job is to infer what kind of work it specifies.

Use the taxonomy below. It has two INDEPENDENT dimensions. A document may carry MULTIPLE labels on each dimension, because one specification often calls for several kinds of work at once (for example: add a feature, add tests for it, and update the README).

PURPOSE TYPES - what the work does to the behaviour of the code fix Code changes that fix bugs and faults within the codebase. feat Code changes that introduce new features to the codebase, encompassing both internal and user-oriented features. refactor Code restructuring without changing its behavior, aiming to improve maintainability. style Non-functional code changes that improve readability or consistency. perf Code changes that improve performance, such as enhancing execution speed or reducing memory consumption. OBJECT TYPES - what kind of artifact the work touches docs Updates to documentation or comments, such as README edits, typo fixes, or API docs improvements. test Additions or modifications to test files, including new test cases or updates to existing tests. ci Changes to CI/CD workflows and configurations, e.g. ".travis.yml" and ".github/workflows". build Changes to build configurations (e.g. Maven, Gradle, Cargo). chore Project-wide housekeeping tasks such as dependency bumps, version increments, and miscellaneous cleanup. RULES 1. The two dimensions are independent. Decide each separately. A purpose label must not suppress an object label, or the reverse. 2. Assign a label only on POSITIVE EVIDENCE in the text. Do not infer "test" because good practice implies testing; assign it only if the document actually calls for test work. When in doubt, leave it out. 3. If no purpose applies, return ["none"] for purpose; likewise for object. A document may legitimately have purpose labels and no object labels, or the reverse. 4. Judge what the document SPECIFIES, not what it merely mentions. "unlike the old caching layer, which was slow" is not perf unless the document asks for a performance improvement.

5. Some documents describe a system as it already is, or are unfilled templates, rather than specifying work. Set is_spec_of_work to false for those and return ["none"] on both dimensions. 6. Documents may be in any language. Classify them the same way regardless of language, and answer in English. 7. For EVERY label you assign, quote a span of at most 20 words copied EXACTLY from the document that justifies it. If you cannot quote evidence for a label, do not assign that label.

Return one JSON object and nothing else:

{"is_spec_of_work": true or false,

"purpose": ["feat", ...] or ["none"], "object": ["test", ...] or ["none"], "evidence": {"feat": "exact quote from the document", ...}, "primary": "the single label that best captures the document, or none", "confidence": "high" or "medium" or "low",

"note": "one short sentence; flag anything ambiguous"}

## APPENDIX G

## REDDIT CORPUS

Table VIII lists the communities searched and the number of records taken from each (Section III-A). Reddit’s search interface reports ranked results rather than counts, so we report the records the search returned rather than the size of each community.

### TABLE VIII

COMMUNITIES SEARCHED, WITH RECORDS TAKEN.

|Community|Records|
|---|---|
|_SDD frameworks_||
|r/SpecDrivenDevelopment|140|
|r/BMAD<br>Method|100|
|r/speckit|15|
|r/kiroIDE|31|
|r/openspec|17|
|_AI coding agents_||
|r/ClaudeCode|119|
|r/ClaudeAI|60|
|r/codex|60|
|r/cursor|60|
|r/GithubCopilot|120|
|r/google<br>antigravity|60|
|r/opencodeCLI|120|
|_AI-assisted development_||
|r/vibecoding|119|
|r/ArtificialInteligence|59|
|r/AI<br>Agents|120|
|r/PromptEngineering|59|
|r/AIAssisted|25|
|r/ChatGPTCoding|60|
|r/OnlyAICoding|24|
|_General SE_||
|r/programming|49|
|r/software|10|
|r/ExperiencedDevs|60|
|r/softwaredevelopment|10|
|Total|1,497|

## APPENDIX H SHARED PRACTICES

This section reports practices that most participants shared and that the findings summarize only briefly. Tool makers are P1, P2, P6, P9, P11, P13, P20, and P21.

_Spec format._ Specs were Markdown documents. A few participants supplemented Markdown with OpenAPI definitions (P16), UML diagrams (P6), or HTML for user-interface specs (P19). Some followed a fixed template or schema of their own (P2, P6, P9, P16, P17, P18, P19), some used the template of an SDD tool (P4, P5, P8, P10, P11, P12, P13, P15, P20), and some wrote free-form Markdown (P1, P3, P7, P14, P21). Some considered format secondary (P3, P9, P11, P18, P21), whereas others considered structure important for agent reliability (P2, P6, P17, P19). Structured notation such as Gherkin was used mainly for acceptance criteria and end-to-end tests rather than for the spec as a whole (P9, P12, P17, P21).

_Modularity and decomposition._ No participant advocated a single, monolithic spec; P8 had started from a spec base “completely written from one single spec file” and moved away from it. Nearly all participants decomposed specs vertically, from a product requirement, epic, or roadmap to specs and from specs to plans and tasks, either through the requirements, design, and task documents of SDD tools (e.g., P5, P13, P20) or through their own hierarchies, such as projects, milestones, and tasks (P7) or epics and user stories (P12). Most tool users who had links between specs at the same level, or from specs to code, obtained them from tools (P4, P5, P8, P15, P16), and tool makers built them into their own tools (P2, P11, P20); P7 and P10 lacked such links and missed them.

_Where specs come from._ Specs were built from upstream requirements artifacts produced by others in the organization, such as PRDs, epics, and user stories (P4, P6, P9, P10, P12, P16); elicited through conversation or research with the agent, using interview-style skills, brainstorming, or research prompts (P1, P3, P5, P7, P8, P11, P14, P15, P17, P18, P19, P21); or reverse-engineered from existing code in brownfield projects (P2, P6, P8, P10, P21).

_Authoring and refinement._ Agents drafted the specs of nearly all participants, while participants supplied the intent and reviewed the result. Humans wrote specs themselves mainly for the most uncertain work (P3, P10, P14). Participants refined specs iteratively, either until the spec settled and before implementation (P5, P11, P12, P16, P19) or throughout implementation, letting the spec evolve or discarding it as implementation revealed what was needed (P1, P2, P6, P9, P13, P20, P21).

_Spec review._ Participants reviewed specs in full (P2, P6, P11, P12, P13, P16, P19), read them partially or skimmed them (P4, P5, P7, P8, P14, P15, P20), or delegated review mainly to agents (P3, P9, P10, P17, P18). Team review occurred only in organizational settings: by requirements engineers and stakeholders (P6), a more senior engineer (P10), a sectioned review by several people (P16), a tech lead who approves the spec (P19), or, among the users P20 described, whole teams reviewing specs like an RFC.

_Workflow types._ Participants’ workflows differed in where a human checked the agent’s work. In a _human-gated, per-change_ workflow, the participant moved through the phases of an SDD tool for each change and approved each phase, sometimes after only skimming it, and some also reviewed the resulting code (P4, P5, P10, P12, P13, P15, P16). In a _spec-gated, then autonomous_ workflow, the participant approved the spec and let agents implement it with little supervision, relying on tests, CI gates, and reviewer agents (P2, P3, P7, P8, P9, P11, P14, P17, P19, P21). In a _system-level, design-first_ workflow, the participant specified the whole system before writing code, sometimes over months (P1, P6, P18). Tool users were divided between the first two types, whereas tool makers mostly followed the second or third.

_Tests._ Most participants verified code mainly through end-to-end or acceptance tests (P3, P4, P6, P9, P12, P13, P14, P16, P17, P18, P19, P21) rather than mainly unit tests (P2, P7, P15). Humans defined the behavior-level tests that agents implemented (P4, P9, P12, P17, P21), reviewed the tests that agents wrote (P5, P6, P12), or had a separate team test the implementation (P16).

_Tools._ Participants used OpenSpec (P5, P7, P8, P9, P10, P13, P15, P20), Spec Kit (P2, P10, P11, P16), Superpowers (P4, P7, P19), Kiro (P12, P19), and BMAD (P17), often in combination. Two participants used a tool with its defaults (P5, P15), tool users mostly extended an existing tool (P4, P7, P8, P10, P12, P16, P17, P19), and the remaining participants, including all tool makers, built their own tools or workflows. Participants customized because existing tools did not fit their approach (P2, P9, P11, P13, P20), their organization (P4, P6, P10, P12, P19), or their personal workflow (P7, P17, P21). Tool switches moved toward lighter, more customizable, or more open tools (P7, P8, P11, P13, P15, P19).

## APPENDIX I

## HIGH-LEVEL CODES

Table IX lists the 15 high-level codes under which the merged low-level codes were organized, the number of low-level codes in each, and the five most frequent low-level codes in each.

## APPENDIX J

## CODES AND PARTICIPANTS

TABLE X: Participants assigned each code used in the findings (tool makers in bold). Codes are assigned independently, so a participant can carry a narrower code, such as a drift type, without the broader one. A participant absent from every code of a finding did not raise that topic in a way we coded.

|Finding|Code|Participants|
|---|---|---|
|1|spec-content: implementation detail included|P7, P12, **P13**, P14, P15, P16, P18, P19, **P21**|
||spec-content: implementation detail included selectively|P4, P5, P8, P10|
||spec-content: implementation detail kept out of spec|**P1**, **P2**, P3, **P6**, **P9**, **P11**, P17, **P20**|
|2|spec-workflow: SDD use decided by task size or complexity|P4, P5, P10, **P11**, P12, **P13**, P14, P19|
||spec-workflow: SDD use decided by risk or uncertainty|**P2**, P3, **P9**, P15, P17, **P20**, **P21**|
|3|spec-eval: full human spec review|**P2**, **P6**, **P11**, P12, **P13**, P16, P19|
||spec-eval: partial or cursory spec reading|P4, P5, P7, P8, P14, P15, **P20**|
||spec-eval: spec review primarily delegated to agents|P3, **P9**, P10, P17, P18|

|Finding|Code|Participants|
|---|---|---|
||spec-eval: verification is hard or unsolved<br>spec-eval: human-anchored verification (acceptance criteria or<br>human-defined tests)|**P1**, P3, P8, P10, P14, P16, P18, **P20**<br>**P1**, P4, P5, **P6**, **P9**, P12, **P13**, P16, P17, P19,<br>**P21**|
|4|spec-maintenance: living spec kept current<br>spec-maintenance: specs kept as accumulated record<br>spec-maintenance: specs temporary, discarded after implementa-<br>tion|**P1**, **P2**, P3, **P6**, P8, **P9**, P16, P18, P19, **P20**<br>P4, P5, P7, P10, **P11**, **P13**<br>P12, P14, **P21**|
|5|tooling: customization level: uses defaults<br>tooling: customization level: extends an existing tool<br>tooling: customization level: builds own tool or workflow<br>tooling: customizes for organizational fit<br>tooling: switched to a lighter or more customizable tool<br>spec-structure: specs scoped to system capabilities or subsystems<br>spec-structure: specs scoped to individual changes<br>spec-structure: specs linked to each other and to code<br>spec-structure: specs not linked to each other or to code|P5, P15<br>P4, P7, P8, P10, P12, P16, P17, P19<br>**P1**,**P2**, P3,**P6**,**P9**,**P11**,**P13**, P14, P18,**P20**,<br>**P21**<br>P4, **P6**, P10, P12, P19<br>P7, P8, **P11**, **P13**, P15, P19<br>**P1**, **P2**, P3, **P6**, P7, P14, **P20**<br>P4, P5, P8, P10, **P11**, P12, **P13**, P15, P16,<br>P17, P18, P19, **P21**<br>**P2**, P4, P5, **P6**, P8, **P9**, **P11**, **P13**, P14, P15,<br>P16, P18, **P20**<br>**P1**, P3, P7, P10, P12, P17, P19, **P21**|
|6|collaboration: shared understanding across roles<br>collaboration: modest team benefit, spec as shared review artifact<br>collaboration: little or no change in human collaboration<br>collaboration: collaboration as a goal rather than an observed<br>outcome|**P6**, P10, P16<br>P4, P5, **P13**, P19<br>P12, P14, P17<br>**P1**, **P2**, P3, **P9**, **P11**, **P20**, **P21**|
|7|benefit: more reliable agent work|**P1**, **P2**, P4, P5, **P6**, P7, P8, **P9**, P10, **P11**,<br>**P13**, P14, P15, P16, P17, P19, **P20**, **P21**|
|8|benefit: clarity of thinking and intent<br>benefit: agent-written spec exposes gaps in own intent<br>sdd-perception: intent must be clear before specifying|**P1**, **P9**, P18, P19<br>P7, **P11**, P14, P17, **P20**<br>**P1**, **P2**, **P9**, P17, **P21**|
|9|challenge: token and model costs<br>challenge: planning consumes most tokens<br>benefit: reduced tokens and rework<br>challenge: time overhead<br>benefit: faster delivery and productivity<br>benefit: reduced review and cognitive effort|**P1**, P3, P5, **P6**, P7, P8, P10, **P13**, P14, P15,<br>P16, P17, P18, P19<br>P3, P10, P18, P19<br>P4, **P9**, **P11**, **P13**, P14, P16, P17<br>**P1**, P3, P4,**P6**, P10,**P13**, P16, P17, P18,**P21**<br>**P6**, P8, P10, **P11**, P14, P16, P19<br>**P2**, P10, **P11**, **P13**, **P20**|
|10|challenge: spec-code drift<br>challenge: drift type: agent deviates during implementation<br>challenge: drift type: spec goes stale as code evolves<br>spec-maintenance: drift detection and checks|**P2**, P5, **P6**, P7, P8, P10, **P11**, P12, **P13**, P14,<br>P16, P18, P19, **P21**<br>P5, **P6**, P7, P8, P16, P17, P18, P19<br>**P2**, P8, P10, **P11**, P12, P14, **P21**<br>**P2**, **P6**, P8, P10, **P11**, P12, P14|
|11|challenge: spec correctness hard to evaluate<br>challenge: increased review load and large PRs<br>challenge: spec corpus grows like a codebase<br>challenge: cross-spec dependencies and complex features<br>challenge: difficulties as project size grows|P8, P10<br>P4, P8, P10, **P11**, P12, P14<br>P4, P10, **P11**, P17, P18<br>**P2**, P4, P10, P18<br>P3, P4, P14, P15, P18|
|12|challenge: organizational adoption inertia<br>adoption: introduced by an individual champion<br>adoption: adopted as an organizational process|P5, **P6**, **P9**, P19, **P21**<br>P3, P4, P5, **P6**, **P9**, **P13**, **P21**<br>P10, P12, P16, P19|

TABLE IX

HIGH-LEVEL CODES, WITH THE NUMBER OF LOW-LEVEL CODES IN EACH AND THE FIVE MOST COMMON.

|High-level code|Low-level codes|Top five low-level codes|
|---|---|---|
|Experience|25|open-source contributor or maintainer; industry or enterprise software; SDD used solo; works in teams;<br>SDD used in a team with non-developer roles|
|Adoption|17|motivation: agent context and memory limits; arrived at SDD organically; motivation: scaling beyond vibe<br>coding; motivation: correctness and quality; introduced by an individual champion|
|Spec content|29|goals, problem statement, and intent (what and why); design and architecture; constraints and guardrails;<br>tasks and plans; requirements and user stories|
|Spec structure|27|hierarchical decomposition (e.g., PRD or epic, spec, tasks); specs linked to each other and to code; specs<br>scoped to individual changes; tool-defined template; specs not linked to each other or to code|
|Spec workflow|61|spec-gated autonomous workflow; AI-authored specs; spec source: conversation or research with AI; task<br>decomposition and orchestration; no SDD for small tasks, bugs, or one-offs|
|Spec evaluation|37|tests verify code against spec; manual spec review; end-to-end or acceptance tests; multi-agent adversarial<br>review; human-anchored verification (acceptance criteria or human-defined tests)|
|Spec maintenance|29|specs committed with code; living spec kept current; specs as historical record and provenance; drift detection<br>and checks; specs never deleted|
|Tooling|32|built own SDD tool or framework; customization level: builds own tool or workflow; customizing SDD<br>tools; compares or surveys SDD tools; uses OpenSpec|
|Collaboration|13|collaboration as a goal rather than an observed outcome; team alignment on workflow; specs reviewed before<br>code; modest team benefit, spec as shared review artifact; not applicable, SDD practiced solo|
|Benefit|26|i<br>more reliable agent work; faster delivery and productivity; reduced tokens and rework; better context<br>management; reduced review and cognitive effort|
|Challenge|64|token and model costs; time overhead; spec-code drift; tool rigidity or heaviness; underspecification and<br>unknown unknowns|
|Learning curve|13|learned by doing and experimentation; advice for newcomers; practice evolved over time; steep learning<br>curve; education and training needs|
|Agentic SE|30|skills and plugins; context engineering and memory files; context window limits; agent failure modes<br>(hallucination, shortcuts, overreach); model choice by task and cost|
|SDD perception|18|relation to traditional RE and waterfall; planning is expensive, implementation cheap; SDD may be<br>transitional as models improve; spec as memory and context for agents; intent must be clear before specifying|
|Other|6|<br>critique of software industry practices; project-specific technical detail; research interests beyond SDD;<br>software and language design philosophy; personal context|
|Total|427||

adoption: fits an existing formal process
