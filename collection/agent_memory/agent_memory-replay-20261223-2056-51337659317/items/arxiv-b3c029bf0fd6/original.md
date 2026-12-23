---
schema_version: 1
kind: original_snapshot
title: 'RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon
  Agent Memory'
source_id: paper-b9310dcc-afce-473b-a47b-2e494f95a91e
source: arXiv
authors:
- An, Seonho
- Kim, Min-Soo
published_at: '2026-12-21'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2612.34253v1
captured_at: '2026-12-23T13:12:07.532483+00:00'
content_sha256: a1222cd0a4c508c904f5e48ea6151e8f926c5adb754923a1d4a544c38fefecaf
coverage: full_text
research_coverage: full_text
---

# RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.34253v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.34253v1)；响应 SHA-256：`2f080202969e9e6f005f933a73506aefaa6fbae0086ad3f594bed746736faf9d`；抓取时间：2026-12-23T13:11:00.749350+00:00。
- [text/html](https://arxiv.org/html/2612.34253v1)；响应 SHA-256：`fd45c3c509f95b92d2595f4dd195ed8375a8abd854d26d4089d5cacc922729a8`；抓取时间：2026-12-23T13:11:04.923611+00:00。

## 抽取正文

### S1 · RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory

[原文定位](https://arxiv.org/html/2612.34253v1)

Seonho An

Affiliation: KAIST

Affiliation: Daejeon, South Korea

Email: asho1@kaist.ac.kr

Min-Soo Kim

††thanks: Corresponding author.

Affiliation: KAIST

Affiliation: Daejeon, South Korea

Email: minsoo.k@kaist.ac.kr

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.34253v1#abstract1)

Long-horizon LLM agents increasingly rely on external memory, yet scope-complete queries remain challenging because omitting evidence within a query-defined scope can change the valid answer.

Existing approaches face a coverage–cost trade-off: full-scan retrieval avoids candidate omission but must repeatedly scan the entire interaction history, whereas cascading retrieval reduces cost but risks irreversibly excluding relevant evidence. Iterative retrieval also cannot reliably detect omissions when the retrieved context provides no indication that relevant evidence is missing.

We introduce RepeatMem, an attachable retrieval module that materializes reusable, query-independent key-to-session access paths as sessions arrive.

At inference time, RepeatMem generates a Boolean selection program based on the given query, derives scope conditions, expands candidates from constituent posting lists, and ranks them using logical distance and key specificity.

The resulting scope-aware ranking is fused with the native agent-memory retrieval result.

Experiments on three long-term memory benchmarks with three agent memory systems show that RepeatMem consistently improves retrieval accuracy and evidence coverage, as well as downstream answer quality, while remaining far more efficient than full-scan retrieval.

Our code is available at this link: github.com/asmath472/RepeatMem.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.34253v1#S1)

As LLM-based agents become increasingly sophisticated, they are widely adopted for complex long-horizon tasks, such as business decision-making Lee et al. (2024); Drouin et al. (2024); Boisvert et al. (2024) or scientific research Lu et al. (2026); Asai et al. (2026).

However, such tasks fundamentally require reasoning over long contexts, which current agents still struggle to handle due to context length limits Wu et al. (2025); Tavakoli et al. (2026).

To address this, several studies have suggested an external agent memory layer (AML) that allows agents to continuously remember and use past information beyond context length limits

Hu et al. (2025); Xu et al. (2025); Chhikara et al. (2025); Fang et al. (2026); Liu et al. (2026).

Despite recent advances in agent memory, answering what we call scope-complete queries (SCQs) remains an open challenge.

SCQs are queries that require complete recall of all relevant information within a query-defined scope, as commonly encountered in aggregation and knowledge updates.

In long-horizon agent settings, where new observations continuously arrive in sessions, the evidence required by a query can be scattered across many sessions.

Resolving them thus demands complete session-level recall.

However, achieving such completeness creates two fundamental challenges for memory retrieval: (C1) omitting even a single relevant piece of information can lead to an incorrect answer, and (C2) the retrieved content alone cannot logically reveal whether additional relevant information has been omitted.

Figure 1 illustrates both challenges: retrieving sessions s_{1} and s_{2} while missing s_{4} yields an incorrect answer (i.e., C1), yet s_{1},s_{2} provide no evidence that session s_{4} was omitted (i.e., C2).

Figure 1:

An SCQ under three memory retrieval approaches.

s_{i} denotes a session.

Orange-shaded s_{i} are relevant to q , and unshaded s_{i} are irrelevant.

Exp, PA and PB mean Experiments, Project Atlas and Project Borealis, respectively.

Existing retrieval methods broadly fall into two categories.

The first is full-scan search, where a heavyweight retriever examines every observed session Chan et al. (2025).

This avoids candidate omission but incurs prohibitive cost by repeatedly scanning the entire sessions for every query.

The second is cascading search Nogueira and Cho (2019); Pradeep et al. (2021), where an AML stores or transforms observed sessions into memory, a lightweight retriever selects candidates, and a more expensive retriever processes only this subset.

This substantially reduces cost, but any session omitted from the initial candidate set becomes inaccessible to subsequent stages.

For example, if the lightweight retriever in Figure 1 (b) retrieves only s_{1} through s_{3} , the session s_{4} can never be recovered by the heavy retrieval.

Recent work tries to improve recall through iterative or agentic retrieval, where the system conducts additional searches based on the intermediate results Yao et al. (2023); Trivedi et al. (2023); Ji et al. (2026).

However, iteration does not resolve C2: if omitted evidence leaves no trace in the retrieved documents, the system cannot know that another search is necessary.

This motivates a third design point: materializing reusable access paths for scope resolution before the query arrives.

Instead of repeatedly scanning the full interaction history at query time, the system can analyze incoming sessions once and construct reusable access paths over recurring scope anchors, such as entities.

At query time, the query-defined scope can then be resolved over these materialized access paths, providing an explicit scope signal without revisiting all sessions.

Based on this idea, we propose RepeatMem, an attachable module for cost-efficient SCQ retrieval.

RepeatMem maintains a materialized scope index \mathcal{I}_{t} and operates in two stages: (1) memory update, which constructs \mathcal{I}_{t} , and (2) memory retrieval, which resolves the query-defined scope over \mathcal{I}_{t} .

Here, \mathcal{I}_{t} maps scope anchors as keys to their corresponding sessions.

During memory update, RepeatMem extracts keys from each observed session s_{i} and stores key–session relationships in \mathcal{I}_{t} .

For example, in Figure 1 (c), RepeatMem extracts the keys \{\texttt{Exp},\texttt{PB}\} from s_{5} and adds s_{5} to both entries.

During memory retrieval, an LLM first compiles the natural language query into Python-like code expressing the target scope constraints. RepeatMem then parses this code via an abstract syntax tree (AST) into a Boolean selection program Schütze et al. (2008) and evaluates it over \mathcal{I}_{t} to rank candidate sessions by how closely they satisfy the program.

For example, in Figure 1, because the natural language query requires sessions matching both Exp and PA but not PB, the LLM compiles the query into key(Exp) and key(PA) and not key(PB), and RepeatMem ranks s_{1} , s_{4} , and s_{2} from the index \mathcal{I}_{t} .

Finally, RepeatMem uses this scope-aware ranking to denoise the existing agent memory method’s scope-independent results.

We evaluate the retrieval process of RepeatMem across three agent memory benchmarks, LongMemEval, BEAM and MemBench Wu et al. (2025); Tavakoli et al. (2026); Tan et al. (2025) using three state-of-the-art agent memory systems, Mem0, A-Mem and LightMem Chhikara et al. (2025); Xu et al. (2025); Fang et al. (2026).

Across all nine benchmark–baseline combinations, augmenting the native system with RepeatMem consistently improves both Recall@10 and nDCG@10.

More importantly, the proportion of queries for which all evidence sessions required to answer the query are retrieved increases by 2.0 – 62.2 points in eight of the nine settings.

These results show that RepeatMem can effectively recover missing evidence in challenging settings where explicit information distributed across multiple sessions must be collectively retrieved and reconciled.

### S4 · 2.1 Scope-complete Query

[原文定位](https://arxiv.org/html/2612.34253v1#S2.SS1)

Given observed sessions S_{t}=\{s_{1},\cdots,s_{t}\} and a query q , let (q,S_{t})\vdash a denote that a is the unique valid answer to q over S_{t} .

Let S_{q}\subseteq S_{t} denote the set of oracle sessions for a given q .

We define a scope-complete query as follows:

### S5 · Definition 1 (Scope-Complete Query)

[原文定位](https://arxiv.org/html/2612.34253v1#Thmdefinition1)

A query q is a scope-complete query on S_{t}

iff there exists a proper subset

S_{\mathrm{sub}}\subsetneq S_{q} such that

(q,S_{q})\vdash a,\quad(q,S_{\mathrm{sub}})\vdash b,\quad a\neq b

That is, omitting sessions within the query-defined scope can result in a different valid answer.

Typical examples of SCQs include aggregation queries, such as the query in Figure 1, and knowledge-update queries Maharana et al. (2024); Wu et al. (2025); Tavakoli et al. (2026); Tan et al. (2025).

To distinguish retrieved sessions from oracle sessions, let \hat{S}_{q} denote an AML’s estimate (i.e., the retrieved session set) of S_{q} for a given query q .

Our goal is to cost-efficiently retrieve \hat{S}_{q} as close as possible to S_{q} , thereby supporting reliable answers to SCQs.

We exclude the case S_{q}=\emptyset , meaning that the observed sessions contain no evidence sufficient to answer the query Maharana et al. (2024); Wu et al. (2025).

Although retrieved results alone cannot establish the absence of relevant sessions, such cases do not satisfy Definition 1 and therefore fall outside the scope of this work.

### S6 · 2.2 Agent Memory Layer

[原文定位](https://arxiv.org/html/2612.34253v1#S2.SS2)

As illustrated in Figure 2, an agent continuously interacts with its environment and observes a sequence of sessions [s_{1},\cdots,s_{t}] .

An agent memory layer, or an AML for short, supports at least two basic operations: U for memory update and R for memory retrieval Hu et al. (2025); Du (2026).

Figure 2: Overview of the agent memory layer for SCQs and its update and retrieval operators.

Given a newly observed session s_{t} , the update operator U updates the memory state as M_{t}=\mathrm{Update}(M_{t-1},s_{t}) , where M_{t}=\{(m_{i},P_{i})\} denotes the set of memory entries after processing s_{t} . Here, m_{i} represents the constructed memory content, and P_{i}\subseteq S_{t} denotes its source sessions.

Given a query q , the retrieval operator R accesses the memory M_{t} and retrieves a subset of memory entries, \hat{M}_{q}\subseteq M_{t} .

### S7 · AML in SCQs

[原文定位](https://arxiv.org/html/2612.34253v1#S2.SS2.SSS0.Px1)

An AML may construct a memory state M_{t} from S_{t} so that evidence distributed across S_{q} is consolidated into fewer memory entries, potentially reducing evidence omission during retrieval for SCQs.

Thus, appropriately constructing M_{t} can itself improve agent-memory performance.

However, such a consolidation process may itself lose information from S_{t} , and therefore cannot guarantee preservation of all evidence required by C1.

Accordingly, in this work, AML retrieval is evaluated at the session level.

When an AML retrieves \hat{M}_{q} , we map it back to the corresponding source sessions for evaluation.

Such source-memory connection is also maintained in many agent memory systems to connect derived memories or semantic artifacts back to their original interactions Wu et al. (2025); Rasmussen et al. (2025).

Thus, the retrieval operator \mathrm{Retrieve}(\cdot) is defined as: \hat{S}_{q}=\mathrm{Retrieve}(q,M_{t})=\cup_{(m_{i},P_{i})\in\hat{M}_{q}}P_{i}

### S8 · 2.3 Related Work

[原文定位](https://arxiv.org/html/2612.34253v1#S2.SS3)

Agent memory enables LLM agents to reuse information from past interactions s_{i} beyond their context windows.

Existing methods construct memory content m_{i} from each session s_{t} and mainly differ in how they integrate it into M_{t-1} :

(1) Mem0 compares m_{i} with existing memories \{m_{j}\} to decide whether to add, update, or delete them Chhikara et al. (2025);

(2) A-Mem links m_{i} to related memories \{m_{j}\} Xu et al. (2025); and

(3) LightMem uses an LLM to update semantically similar memories \{m_{j}\} Fang et al. (2026).

These methods support temporal reasoning and knowledge updates by constructing and revising M_{t} .

However, as discussed in Section 2.2, \hat{M}_{q} alone cannot reveal whether evidence has been omitted even in such construction, leaving SCQs challenging.

### S9 · 3 Methods

[原文定位](https://arxiv.org/html/2612.34253v1#S3)

RepeatMem aims to retrieve complete evidence for SCQs without scanning S_{t} at query time.

To this end, RepeatMem shifts scope resolution from query time to write time: it analyzes each session once as it arrives and materializes access paths, over which query-defined scopes are resolved.

RepeatMem attaches to an existing AML without modifying M_{t} , through two operations:

(1) Memory Update (§3.1), which builds a materialized scope index \mathcal{I}_{t} , and (2) Memory Retrieval (§3.2), which resolves the scope of q over \mathcal{I}_{t} and fuses it with \hat{S}_{q} .

### S10 · 3.1 Memory Update

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS1)

RepeatMem builds \mathcal{I}_{t} by mapping each key e to its posting list L(e) ,

the sessions containing e .

Each posting list serves as an access path: during retrieval, the query-defined scope is expressed as a composition of set operations over posting lists (§3.2).

Thus, a session is reachable by any query referencing one of its keys, regardless of its similarity rank.

Specifically, given a newly observed session s_{t} and the previous index \mathcal{I}_{t-1} , a key generator G(s_{t}) extracts short phrases that may serve as retrieval anchors, including named entities, projects, objects, actions, preferences, dates, and technical concepts.

RepeatMem then updates the corresponding session lists with s_{t} to produce \mathcal{I}_{t} .

Algorithm 1 summarizes this process.

Algorithm 1 RepeatMem Memory Update

1:

Newly observed session s_{t} , index \mathcal{I}_{t-1}

2:

Key generator G(\cdot)

3:

Updated index \mathcal{I}_{t}

4:

\mathcal{I}_{t}\leftarrow\mathcal{I}_{t-1} ;

5:

for e\in G(s_{t}) do \triangleright Extract retrieval keys

6:

if e occurs in s_{t} then

7:

if e\notin\mathcal{I}_{t} then

8:

L(e)\leftarrow\emptyset ;

9:

L(e)\leftarrow L(e)\cup\{s_{t}\} ;

10:

return \mathcal{I}_{t}=\left\{(e,L(e))\;\middle|\;L(e)\neq\emptyset\right\} ;

RepeatMem processes each session once on arrival, so constructing \mathcal{I}_{t} grows linearly with the number of sessions.

Because it depends only on s_{t} and \mathcal{I}_{t-1} , it runs in parallel with the AML update.

### S11 · 3.2 Memory Retrieval

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS2)

Given a query q , the native retrieval result \hat{S}_{q} , and the index \mathcal{I}_{t} , RepeatMem returns a refined session ranking \hat{S}_{q} through three steps: (1) query compilation; (2) posting inference; and (3) denoising.

We detail this in Algorithm 2.

### S12 · 3.2.1 Query Compilation

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS2.SSS1)

In this step, RepeatMem represents the scope of q as a Boolean selection program \pi_{q} : a Boolean formula over index keys whose value is a set of sessions, computed by set operations over posting lists.

Thus, every indexed session within the scope is reachable, including sessions that a cascading method might miss (e.g., s_{4} in Figure 1 (c)).

\mathrm{LLMCompile}(q,\mathcal{I}_{t}) generates \pi_{q} by examining all keys in \mathcal{I}_{t} .

The abstract grammar of \pi_{q} is defined as follows:

\displaystyle\pi:={}

\displaystyle\mathrm{key}(e)\mid\pi\wedge\pi\mid\pi\vee\pi\mid\neg\pi\mid\emptyset

(1)

The operators \wedge , \vee , and \neg represent conjunction, disjunction, and negation, respectively.

For example, \pi_{q}=\mathrm{key}(\texttt{PA})\vee\mathrm{key}(\texttt{PB}) selects sessions that contain at least one of the keys PA and PB.

### S13 · Query Compilation and AST Parsing

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS2.SSS1.Px1)

To facilitate code generation by the LLM and ensure conformance to the grammar in Eq. 1, \mathrm{LLMCompile}(q,\mathcal{I}_{t}) first generates a Python-like expression using a restricted surface syntax.

As \mathrm{LLMCompile} takes only the indexed keys,

resolving the scope does not require revisiting S_{t} at query time.

RepeatMem then parses the expression into an AST and maps only predefined AST patterns to the corresponding constructs in Equation 1.

Expressions outside this restricted language are rejected, and the LLM is prompted once to repair invalid expressions.

We provide the complete parsing and validation rules in Appendix A.2.

For example, consider the natural language query in Figure 1:

How many experiments did the agent process for Project Atlas but not for Project Borealis?

From the index \mathcal{I}_{t} , \mathrm{LLMCompile}(q,\mathcal{I}_{t}) identifies the relevant keys Exp, PA, and PB, and formulates the target scope constraints as the following Python-like expression:

⬇

key("Exp") and key("PA") and not key("PB")

The AST parser

deterministically maps the AST nodes to the formal selection program:

\pi_{q}=\mathrm{key}(\texttt{Exp})\wedge\mathrm{key}(\texttt{PA})\wedge\neg\mathrm{key}(\texttt{PB}) .

### S14 · 3.2.2 Posting Inference

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS2.SSS2)

In this step, RepeatMem uses the Boolean selection program \pi_{q} to retrieve \hat{S}_{\text{rep}} , sessions relevant to the query-defined scope.

Specifically, posting inference consists of two stages.

First, Solving \pi_{q} identifies the conditions under which \pi_{q} is satisfied and retrieves candidate sessions through the corresponding posting lists.

Second, Logic Ranking ranks these candidates by their logical distance to the nearest satisfying condition, retaining partial matches since the evidence required by a query may be distributed across multiple sessions.

### S15 · Solving \pi_{q}

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS2.SSS2.Px1)

The grammar in Eq. 1 defines a finite propositional formula over indexed keys.

Thus, the satisfiability of a compiled program \pi_{q} is decidable Cook (1971).

RepeatMem represents such satisfying conditions of \pi_{q} as a set of truth cubes \mathcal{T}_{q} .

Each truth cube \tau_{j}=(A_{j},F_{j}) consists of a set of required keys A_{j} and a set of forbidden keys F_{j} .

For example, the query in Figure 1 yields the truth cube

(\{\texttt{Exp,PA}\},\{\texttt{PB}\}) ,

indicating that Experiment and Project Atlas must be present while Project Borealis must be absent.

### S16 · Logic Ranking

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS2.SSS2.Px2)

Let E_{q} denote the keys in \pi_{q} , and

K_{q}(s)=\{e\in E_{q}\mid s\in L(e)\} the keys observed in session s .

Given \mathcal{T}_{q} , we define the logical distance as minimum Hamming distance Dalal (1988) from s to any satisfying assignment

of \pi_{q} :

\displaystyle d(s,q)\!=\!\min_{(A_{j},F_{j})\in\mathcal{T}_{q}}\!\!\left(|A_{j}\setminus K_{q}(s)|\!+\!|F_{j}\cap K_{q}(s)|\right)

The distance d(s,q) measures the minimum number of required or forbidden key conditions violated by a session.

Ties are resolved by the IDF sum of matched required keys:

\displaystyle h(s,q)=\sum_{e\in E_{q}^{+}\cap K_{q}(s)}\left(\log\frac{|S_{t}|+1}{|L(e)|+1}+1\right)

where E_{q}^{+}=\bigcup_{(A_{j},F_{j})\in\mathcal{T}_{q}}A_{j} .

The score h(s,q) calculates the IDF score over required keys.

For example, in Figure 1 (c), s_{1} and s_{4} are ranked first because they satisfy the truth cube and thus have d(s_{i},q)=0 , followed by s_{2} , which lacks the key Exp and therefore has d(s_{2},q)=1 .

Algorithm 2 RepeatMem Memory Retrieval

1:

Query q , retrieved sessions \hat{S}_{q} , index \mathcal{I}_{t} .

2:

Retrieved sessions \hat{S}_{q}

3:

\pi_{q}\leftarrow\textsc{LLMCompile}(q,\mathcal{I}_{t}) ; \triangleright Query comp.

4:

\mathcal{T}_{q}\leftarrow\textsc{TruthCubes}(\pi_{q}) ; \triangleright SAT solving

5:

C\leftarrow\emptyset ; S\leftarrow\bigcup_{e\in\mathcal{I}_{t}}L(e) \triangleright Indexed sessions

6:

for (A_{j},F_{j})\in\mathcal{T}_{q} do

7:

if A_{j}\neq\emptyset then

8:

C\leftarrow C\cup\bigcup_{e\in A_{j}}L(e) ;

9:

else

10:

C\leftarrow C\cup\left(S\setminus\bigcup_{e\in F_{j}}L(e)\right) ;

11:

\hat{S}_{\mathrm{rep}}\leftarrow[\,] ;

12:

for s\in C do

13:

compute d(s,q) and h(s,q) ;

14:

Append( \hat{S}_{\mathrm{rep}},s );

15:

Sort \hat{S}_{\mathrm{rep}} by (d,-h) ; \triangleright Sort by Hamming dist., tie-break by IDF

16:

\hat{S}_{q}\leftarrow\mathrm{Denoise}(\hat{S}_{q},\hat{S}_{\mathrm{rep}}) \triangleright Denoising

17:

return \hat{S}_{\mathrm{q}} ;

### S17 · 3.2.3 Denoising

[原文定位](https://arxiv.org/html/2612.34253v1#S3.SS2.SSS3)

The native AML ranking can be noisy with respect to the query-defined scope: semantically similar

sessions may rank highly without contributing to scope coverage.

RepeatMem therefore fuses its scope-aware ranking \hat{S}_{\mathrm{rep}} with the given native ranking \hat{S}_{q} via rank fusion.

Because fusion operates over the union of both rankings, it promotes in-scope sessions and introduces

sessions absent from the native result, reducing scope-level noise while retaining the native relevance signal.

For example, s_{4} , missing from the native result [s_{1},s_{2}] in Figure 1 (b–c),

enters the final result through \hat{S}_{\mathrm{rep}} .

### S18 · 4.1 Baselines

[原文定位](https://arxiv.org/html/2612.34253v1#S4.SS1)

We evaluate RepeatMem on three AMLs:

LightMem Fang et al. (2026), A-Mem Xu et al. (2025), and Mem0 Chhikara et al. (2025) using the MemoryData framework Zhou et al. (2026); and full-scan retrieval method.

For each memory, we compare its native retrieval against the same AML augmented with RepeatMem.

We use each method’s native memory construction and retrieval pipeline, and map \hat{M}_{q} back to their source sessions P_{i} before evaluation, as we discussed in Section 2.2.

For RepeatMem and full-scan, we only use user messages as observed sessions, and the native AMLs follow their input protocols.

The compiled query program is cached and reused across AMLs to ensure identical RepeatMem retrieval signals.

For downstream generation, we use the top five retrieved sessions.

### S19 · Models

[原文定位](https://arxiv.org/html/2612.34253v1#S4.SS1.SSS0.Px1)

RepeatMem uses gpt-5-mini for both key generation G(s_{t}) and query compilation \textsc{LLMCompile}(q,\mathcal{I}_{t}) ; full-scan uses gpt-5-mini; AMLs use gpt-5-nano as the LLM with minimal reasoning effort.

Unless otherwise specified, we use text-embedding-3-small as the embedding model.

Prompts for RepeatMem and full-scan are detailed in Appendix A.6.

We also discuss the impact of different backbone models on RepeatMem in Appendix A.3.

For the computation time analysis in Section 5.2, we use Qwen2.5-3B-Instruct with two NVIDIA A100 80GB GPUs as the LLM, and bge-m3 with a single NVIDIA A100 80GB GPU as the embedding model, respectively.

For the downstream generation experiments, we use gpt-5-nano as a generative LLM and the specific prompt detailed in Appendix A.7.

RepeatMem candidates are fused with native retrieval using RRF Cormack et al. (2009).

We discuss alternative fusion methods in Appendix A.1.

### S20 · 4.2 Datasets

[原文定位](https://arxiv.org/html/2612.34253v1#S4.SS2)

We evaluate RepeatMem on three long-term memory benchmarks, summarized in Table 1.

For LongMemEval Wu et al. (2025), we use all 500 questions from the cleaned LongMemEval-S split, treating each original session as a retrieval document; each query has one to six oracle documents.

For BEAM Tavakoli et al. (2026), we use the 100K-scale benchmark containing 20 conversations and 400 questions, where each adjacent user–assistant turn pair forms a retrieval document; 45 queries without predefined oracle sessions are excluded from retrieval evaluation.

For further evaluation on SCQs, we use the aggregative slice of the FirstAgent view in MemBench Tan et al. (2025), covering the roles and events branches (yielding 1,000 questions).

Each memory step is treated as a retrieval document, and target steps are mapped to their source documents.

For computation time experiments, we conduct open-model experiments on the LongMemEval dataset.

Statistics

LongMemEval

BEAM

MemBench

# of Corpora \mathcal{S}

500

20

1,000

# of Queries

500

355

1,000

Avg. # of oracle s_{t}

1.9

2.4

9.0

# of total s_{t}

23,854

2,866

136,596

Table 1: Statistics of the retrieval evaluation datasets.

### S21 · 4.3 Evaluation Metrics

[原文定位](https://arxiv.org/html/2612.34253v1#S4.SS3)

We evaluate retrieval using Recall@10 and nDCG@10.

We additionally report full coverage, which measures whether all oracle documents are retrieved:

\mathrm{FC@k}(q)=\mathbbm{1}[S_{q}\subseteq\mathrm{Topk}(\hat{S}_{q})] .

To avoid giving RepeatMem additional output slots when a native retriever returns fewer than ten sessions, the final budget for query q is determined as B_{q}\!=\!\min(10,\!|\hat{S}_{q}^{\mathrm{native}}|) .

To distinguish each method’s output, we denote \hat{S}_{q}^{X} as the sessions retrieved for q by method X .

For the generation experiment, we employ LLM-as-a-Judge using OpenAI’s gpt-5-mini model. The detailed evaluation prompt is in Appendix A.7.

To eliminate positional bias, we run the baseline and the RepeatMem-attached baseline twice by swapping their positions, and report the results.

### S22 · 5.1 Scope-Complete Retrieval Effectiveness

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS1)

Table 2 reports retrieval performance when RepeatMem is attached to three agent memory systems across three benchmarks.

We additionally report full-scan retrieval as a reference that removes candidate omission by examining the entire sessions.

Method

LongMemEval

BEAM

MemBench

R@10

nDCG@10

FC@10

R@10

nDCG@10

FC@10

R@10

nDCG@10

FC@10

Full-scan

Full-Scan

96.3

91.8

93.0

61.9

45.7

50.1

51.0

57.5

6.7

Cascading

Mem0 Chhikara et al. (2025)

31.6

27.4

17.8

15.4

13.8

6.8

8.3

11.0

0.0

+ RepeatMem (ours)

90.3

71.6

80.0

45.6

32.3

28.7

31.6

34.1

0.0

A-Mem Xu et al. (2025)

87.7

78.2

80.2

55.4

45.1

40.6

45.2

48.8

5.4

+ RepeatMem (ours)

95.8

92.8

91.6

60.6

49.9

47.9

56.1

60.5

12.4

LightMem Fang et al. (2026)

96.4

91.0

93.4

62.7

50.9

50.1

62.0

65.0

21.7

+ RepeatMem (ours)

98.4

95.6

96.8

63.7

51.5

52.1

66.9

70.9

27.1

Table 2: Retrieval performance (%) on three agent memory datasets. Bold indicates improvements over the corresponding baseline. R@k denotes Recall@k.

We first evaluate FC@10, which measures whether all evidence required by a scope-complete query is retrieved.

RepeatMem improves FC@10 in eight of the nine benchmark–baseline combinations.

Specifically, it improves FC@10 across LongMemEval, BEAM, and MemBench by an average of 13.4 percentage points.

These results show that RepeatMem more frequently recovers the complete evidence set required by SCQs across different native AMLs.

Notably, in terms of nDCG@10, RepeatMem-augmented A-Mem and LightMem outperform full-scan on all three benchmarks, showing that exhaustive access alone does not ensure accurate ranking.

RepeatMem also improves conventional retrieval metrics.

Recall@10 and nDCG@10 increase in all nine benchmark–baseline combinations, with average gains of 16.0 and 14.2 percentage points, respectively.

These results show that improving scope completeness does not trade off conventional ranking quality; the scope-aware signal consistently complements native AMLs.

### S23 · 5.2 Cost Analysis

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS2)

To evaluate the computational efficiency of our approach, we conduct two cost analyses: (1) computation time and (2) storage overhead.

### S24 · Computation Time

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS2.SSS0.Px1)

Table 3 reports the construction and inference time of RepeatMem and the four baselines.

Cascading methods are fastest at 0.02 – 0.12 seconds per query, but they operate over a restricted candidate set: once an in-scope memory is omitted, later stages cannot recover it, leaving many SCQs with incomplete evidence (Table 2).

Full-scan removes this bottleneck by scanning all of S_{t} , but incurs a prohibitive time of 13.1 seconds per query.

Method

Construction Time

Inference Time

Full-Scan

0.0 sec

13.1 sec

Mem0

309.7 sec

0.12 sec

A-Mem

155.7 sec

0.02 sec

LightMem

4.4 sec

0.07 sec

RepeatMem (ours)

8.0 sec

1.2 sec

Table 3:

Efficiency comparison. Construction time is per corpus; inference time is per query.

For measuring inference time, we exclude failed runs.

RepeatMem reduces this cost to 1.2 seconds per query, providing a 10.9 \times speedup over full-scan.

It achieves this by paying a one-time construction cost of 8.0 seconds per corpus to materialize reusable scope-access paths, instead of repeatedly performing semantic full scans for each query.

Notably, A-Mem and Mem0 incur heavy write-time costs ( 155.7 and 309.7 seconds per corpus, 19.5 and 38.7 \times higher than RepeatMem) by agentically reorganizing M_{t} during construction.

Yet, despite this overhead, their native retrieval still fails to reliably recover complete SCQ evidence (Table 2).

This empirically supports the two design directions in Section 2.2: sophisticated construction of M_{t} alone cannot resolve SCQs, whereas directly resolving S_{q} at retrieval time achieves higher coverage at lower cost.

### S25 · Storage

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS2.SSS0.Px2)

Next, we evaluate the storage overhead across memory approaches.

Table 4 shows the average per-corpus storage, measuring \mathcal{I}_{t} for RepeatMem and M_{t} for the baselines.

RepeatMem maintains a remarkably compact storage ( 0.26 – 0.46 MB per corpus), achieving the lowest average storage across three benchmarks.

This shows that materializing key-to-session access paths yields substantial completeness gains without incurring prohibitive index storage overhead.

Method

LongMemEval

BEAM

MemBench

Avg.

Mem0

3.01

2.16

1.23

2.13

A-Mem

0.58

0.86

0.25

0.56

LightMem

0.85

2.84

2.26

1.98

RepeatMem (ours)

0.43

0.46

0.26

0.38

Table 4: Average memory index storage (MB) per corpus across three benchmarks.

Bold and underline denote best and second-best results.

### S26 · 5.3 Downstream Answering Performance

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS3)

Table 5 reports the downstream generation win rate when RepeatMem is attached to existing memory systems.

Across all evaluated settings, RepeatMem consistently outperforms the native baselines, achieving win rate greater than 50% with an average of 54.8%.

This demonstrates that our scope-complete retrieval improvements translate into more reliable downstream answering, confirming that accurate scope resolution strengthens overall agent memory capability.

Methods

LongMemEval

BEAM

MemBench

Mem0

65.7%

56.5%

51.2%

A-Mem

57.0%

56.9%

50.5%

LightMem

53.7%

51.3%

50.4%

Table 5: Win rate of RepeatMem attached to baselines across three benchmarks.

### S27 · Effectiveness of the Materialized Scope Index

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS4.SSS0.Px1)

To examine the contributions of the materialized scope index and LLM-based key selection separately, we evaluate an additional baseline, Index-only.

This baseline uses the same index as RepeatMem but selects the same number of keys using an embedding model and ranks sessions by IDF.

Table 6 shows that Index-only improves native retrieval in eight of the nine settings, although its gains remain smaller than those of RepeatMem.

These results suggest that the materialized scope index improves retrieval on its own, while RepeatMem’s query processing provides further gains.

Methods

LongMemEval

BEAM

MemBench

Mem0

68.3

30.7

32.9

A-Mem

90.0

47.5

59.1

LightMem

93.9

49.2

68.0

Table 6: The nDCG@10 (%) of AMLs with Index-only across three benchmarks.

Underline indicates gains over native baseline, but below RepeatMem.

### S28 · Effectiveness of Hamming Distance

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS4.SSS0.Px2)

We next examine how the compiled query should be executed to retrieve evidence distributed across sessions.

Strict execution retrieves only sessions satisfying a truth cube, while Hamming-based execution also considers partial matches.

As shown in Table 7, Hamming increases nDCG@10 from 51.1% to 58.6% and FC@10 from 28.1% to 35.4%, even without IDF.

Adding IDF further improves nDCG@10 to 61.4%.

These results suggest that preserving partial matches helps recover evidence distributed across sessions, which strict execution may exclude.

Policies

Recall@10

nDCG@10

FC@10

Strict w/o IDF

50.0

51.1

28.1

Strict w/ IDF

51.4

53.9

28.2

Hamming w/o IDF

58.2

58.6

35.4

Hamming w/ IDF (ours)

59.4

61.4

35.4

Table 7:

Ablation of compiled-query execution.

We report RepeatMem alone, averaged over queries and then over the three benchmarks.

### S29 · RepeatMem versus Lexical Search

[原文定位](https://arxiv.org/html/2612.34253v1#S5.SS4.SSS0.Px3)

Having examined these components, we further investigate whether similar improvements can be achieved using conventional lexical retrieval.

We compare RepeatMem with BM25 Robertson and Zaragoza (2009) and fuse BM25 results with native memory retrievers using the same RRF method.

Table 8 shows that BM25 is competitive with RepeatMem on BEAM, but RepeatMem achieves higher nDCG@10 on LongMemEval and substantially higher performance on MemBench.

Moreover, combining BM25 with RepeatMem further improves performance on BEAM and LongMemEval, suggesting that their retrieval signals are complementary.

Methods

LongMemEval

BEAM

MemBench

BM25

84.3

47.1

31.2

RepeatMem

86.2

39.5

58.5

Mem0+BM25

50.1

30.4

23.3

A-Mem+BM25

86.6

49.6

48.8

LightMem+BM25

92.1

51.1

57.2

RepeatMem+BM25

94.0

49.5

55.5

Table 8: The average nDCG@10 (%) values across three benchmarks. +BM25 denotes RRF fusion with BM25.

To examine how effectively each method recovers missing evidence, we measure the new-gold ratio r for each query q , defined as follows:

r(q):=\frac{|(\hat{S}_{\text{q}}^{\text{RepeatMem}}\setminus\hat{S}_{q}^{\text{native}})\cap S_{q}|}{|(\hat{S}_{\text{q}}^{\text{RepeatMem}}\setminus\hat{S}_{q}^{\text{native}})|}

As shown in Table 9, RepeatMem achieves a 2.6–29.5 \times higher new-gold ratio than BM25 across all nine settings.

Lexical retrieval may introduce sessions sharing surface terms with the query without satisfying its scope.

RepeatMem instead derives candidates from the query-defined composition of indexed keys, recovering previously missed evidence more selectively.

These results indicate that RepeatMem’s improvements cannot be explained solely by adding lexical retrieval.

Methods

LongMemEval

BEAM

MemBench

BM25

R.M.

BM25

R.M.

BM25

R.M.

Mem0

5.6

72.5

4.4

11.3

25.4

67.0

A-Mem

0.4

11.8

1.4

4.0

15.7

58.0

LightMem

0.1

1.2

1.3

3.6

10.6

41.8

Table 9: The new-gold ratio (%) of BM25 and RepeatMem (R.M.) across three benchmarks.

### S30 · 6 Conclusion

[原文定位](https://arxiv.org/html/2612.34253v1#S6)

We presented RepeatMem, an attachable retrieval module for scope-complete queries in long-horizon agent memory.

To solve scope-complete queries, RepeatMem maintains predefined materialized access paths over sessions, programs the scope using these paths, and then uses the retrieved scope results to denoise the native session ranking.

Across three benchmarks and three memory systems, RepeatMem improves Recall@10 and nDCG@10 in all nine evaluated settings, yielding average gains of 16.0 and 14.2 percentage points, respectively.

RepeatMem also improves FC@10 in eight of nine settings, with gains of up to 62.2 percentage points.

Moreover, our retrieval improvements are effective for downstream answering, demonstrating win rates of 50.4% to 65.7% in LLM-as-a-Judge evaluations.

These results suggest that resolving scope at write time is a practical path toward complete evidence retrieval in long-horizon agent memory.

### S31 · Limitations

[原文定位](https://arxiv.org/html/2612.34253v1#Sx1)

RepeatMem currently compiles queries into Boolean combinations of indexed keys.

This representation captures many entity-, attribute-, and exclusion-based scopes, but does not directly express richer predicates such as ordering, numerical comparison, or relational constraints.

Extending the scope language could be a future work.

### S32 · Ethical Considerations

[原文定位](https://arxiv.org/html/2612.34253v1#Sx2)

RepeatMem is designed to improve retrieval from long-term agent contexts, which may contain personal or sensitive information in real-world deployments.

Because RepeatMem materializes key-to-session associations and connects information distributed across multiple sessions, it may make sensitive information easier to identify or infer by linking otherwise fragmented memory contents.

This increased accessibility could amplify privacy risks if the underlying memory is not properly protected.

Therefore, RepeatMem should inherit the access-control, retention, and deletion policies of the host memory system.

We checked the licenses of artifacts used in this work.

In particular, to ensure compliance with the licensing terms of the MemoryData framework, our released code specifies MemoryData as an external dependency to be installed separately.

Additionally, parts of the codebase were implemented with assistance from generative AI and checked by the authors.

### S33 · References

[原文定位](https://arxiv.org/html/2612.34253v1#bib)

Asai et al. (2026)

A. Asai, J. He, R. Shao, W. Shi, A. Singh, J. C. Chang, K. Lo, L. Soldaini, S. Feldman, M. D’arcy, et al.

Synthesizing scientific literature with retrieval-augmented language models.

Nature 650 (8103), pp. 857–863.

Cited by: §1.

Bailey et al. (2017)

P. Bailey, A. Moffat, F. Scholer, and P. Thomas

Retrieval consistency in the presence of query variations.

In Proceedings of the 40th international ACM SIGIR conference on research and development in information retrieval,

pp. 395–404.

Cited by: §A.1.

Boisvert et al. (2024)

L. Boisvert, M. Thakkar, M. Gasse, M. Caccia, T. L. De Chezelles, Q. Cappart, N. Chapados, A. Lacoste, and A. Drouin

Workarena++: towards compositional planning and reasoning-based common knowledge work tasks.

Advances in Neural Information Processing Systems 37, pp. 5996–6051.

Cited by: §1.

Chan et al. (2025)

B. J. Chan, C. Chen, J. Cheng, and H. Huang

Don’t do rag: when cache-augmented generation is all you need for knowledge tasks.

In Companion proceedings of the ACM on web conference 2025,

pp. 893–897.

Cited by: §1.

Chhikara et al. (2025)

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav

Mem0: building production-ready ai agents with scalable long-term memory.

arXiv preprint arXiv:2504.19413.

Cited by: §1,

§1,

§2.3,

§4.1,

Table 2.

Cook (1971)

S. A. Cook

The complexity of theorem-proving procedures.

In Proceedings of the Third Annual ACM Symposium on Theory of Computing,

STOC ’71, New York, NY, USA, pp. 151–158.

External Links: ISBN 9781450374644,

Link,

Document

Cited by: §3.2.2.

Cormack et al. (2009)

G. V. Cormack, C. L. Clarke, and S. Buettcher

Reciprocal rank fusion outperforms condorcet and individual rank learning methods.

In Proceedings of the 32nd international ACM SIGIR conference on Research and development in information retrieval,

pp. 758–759.

Cited by: §4.1.

Dalal (1988)

M. Dalal

Investigations into a theory of knowledge base revision: preliminary report.

In Proceedings of the Seventh AAAI National Conference on Artificial Intelligence,

AAAI’88, pp. 475–479.

Cited by: §3.2.2.

Drouin et al. (2024)

A. Drouin, M. Gasse, M. Caccia, I. H. Laradji, M. Del Verme, T. Marty, D. Vazquez, N. Chapados, and A. Lacoste

WorkArena: how capable are web agents at solving common knowledge work tasks?.

In Proceedings of the 41st International Conference on Machine Learning, R. Salakhutdinov, Z. Kolter, K. Heller, A. Weller, N. Oliver, J. Scarlett, and F. Berkenkamp (Eds.),

Proceedings of Machine Learning Research, Vol. 235, pp. 11642–11662.

External Links: Link

Cited by: §1.

Du (2026)

P. Du

Memory for autonomous llm agents: mechanisms, evaluation, and emerging frontiers.

arXiv preprint arXiv:2603.07670.

Cited by: §2.2.

Fang et al. (2026)

J. Fang, X. Deng, H. Xu, Z. Jiang, Y. Tang, Z. Xu, S. Deng, Y. Yao, M. Wang, S. Qiao, H. Chen, and N. Zhang

LightMem: lightweight and efficient memory-augmented generation.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §1,

§1,

§2.3,

§4.1,

Table 2.

Fox and Shaw (1994)

E. A. Fox and J. A. Shaw

Combination of multiple searches.

NIST special publication SP 243.

Cited by: §A.1.

Hu et al. (2025)

Y. Hu, S. Liu, Y. Yue, G. Zhang, B. Liu, F. Zhu, J. Lin, H. Guo, S. Dou, Z. Xi, et al.

Memory in the age of ai agents.

arXiv preprint arXiv:2512.13564.

Cited by: §1,

§2.2.

Ji et al. (2026)

S. Ji, B. Wu, Z. Wang, L. Xia, Q. Li, R. Wang, W. Ding, Z. Zhu, B. Li, G. Dai, et al.

Infini memory: maintainable topic documents for long-term llm agent memory.

arXiv preprint arXiv:2606.10677.

Cited by: §1.

Lee et al. (2024)

M. Lee, S. An, and M. Kim

PlanRAG: a plan-then-retrieval augmented generation for generative large language models as decision makers.

In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), K. Duh, H. Gomez, and S. Bethard (Eds.),

Mexico City, Mexico, pp. 6537–6555.

External Links: Link,

Document

Cited by: §1.

Liu et al. (2026)

J. Liu, Y. Su, P. Xia, S. Han, Z. Zheng, C. Xie, M. Ding, and H. Yao

SimpleMem: efficient lifelong memory for LLM agents.

In ICLR 2026 Workshop on Memory for LLM-Based Agentic Systems,

External Links: Link

Cited by: §1.

Lu et al. (2026)

C. Lu, C. Lu, R. T. Lange, Y. Yamada, S. Hu, J. Foerster, D. Ha, and J. Clune

Towards end-to-end automation of ai research.

Nature 651 (8107), pp. 914–919.

Cited by: §1.

Maharana et al. (2024)

A. Maharana, D. Lee, S. Tulyakov, M. Bansal, F. Barbieri, and Y. Fang

Evaluating very long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), L. Ku, A. Martins, and V. Srikumar (Eds.),

Bangkok, Thailand, pp. 13851–13870.

External Links: Link,

Document

Cited by: §2.1,

§2.1.

Nogueira and Cho (2019)

R. Nogueira and K. Cho

Passage re-ranking with bert.

arXiv preprint arXiv:1901.04085.

Cited by: §1.

Pradeep et al. (2021)

R. Pradeep, R. Nogueira, and J. Lin

The expando-mono-duo design pattern for text ranking with pretrained sequence-to-sequence models.

arXiv preprint arXiv:2101.05667.

Cited by: §1.

Rasmussen et al. (2025)

P. Rasmussen, P. Paliychuk, T. Beauvais, J. Ryan, and D. Chalef

Zep: a temporal knowledge graph architecture for agent memory.

arXiv preprint arXiv:2501.13956.

Cited by: §2.2.

Robertson and Zaragoza (2009)

S. Robertson and H. Zaragoza

The probabilistic relevance framework: bm25 and beyond.

Foundations and trends® in information retrieval 4 (1-2), pp. 1–174.

Cited by: §5.4.

Schütze et al. (2008)

H. Schütze, C. D. Manning, and P. Raghavan

Introduction to information retrieval.

Vol. 39, Cambridge University Press Cambridge.

Cited by: §1.

Tan et al. (2025)

H. Tan, Z. Zhang, C. Ma, X. Chen, Q. Dai, and Z. Dong

MemBench: towards more comprehensive evaluation on the memory of LLM-based agents.

In Findings of the Association for Computational Linguistics: ACL 2025, W. Che, J. Nabende, E. Shutova, and M. T. Pilehvar (Eds.),

Vienna, Austria, pp. 19336–19352.

External Links: Link,

Document,

ISBN 979-8-89176-256-5

Cited by: §1,

§2.1,

§4.2.

Tavakoli et al. (2026)

M. Tavakoli, A. Salemi, C. Ye, M. Abdalla, H. Zamani, and J. R. Mitchell

Beyond a million tokens: benchmarking and enhancing long-term memory in LLMs.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §1,

§1,

§2.1,

§4.2.

Trivedi et al. (2023)

H. Trivedi, N. Balasubramanian, T. Khot, and A. Sabharwal

Interleaving retrieval with chain-of-thought reasoning for knowledge-intensive multi-step questions.

In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), A. Rogers, J. Boyd-Graber, and N. Okazaki (Eds.),

Toronto, Canada, pp. 10014–10037.

External Links: Link,

Document

Cited by: §1.

Wu et al. (2025)

D. Wu, H. Wang, W. Yu, Y. Zhang, K. Chang, and D. Yu

LongMemEval: benchmarking chat assistants on long-term interactive memory.

In The Thirteenth International Conference on Learning Representations,

External Links: Link

Cited by: §1,

§1,

§2.1,

§2.1,

§2.2,

§4.2.

Xu et al. (2025)

W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang

A-mem: agentic memory for LLM agents.

In The Thirty-ninth Annual Conference on Neural Information Processing Systems,

External Links: Link

Cited by: §1,

§1,

§2.3,

§4.1,

Table 2.

Yao et al. (2023)

S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. R. Narasimhan, and Y. Cao

ReAct: synergizing reasoning and acting in language models.

In The Eleventh International Conference on Learning Representations,

External Links: Link

Cited by: §1.

Zhou et al. (2026)

W. Zhou, X. Zhou, S. Han, H. Xu, G. Li, Z. Li, F. Xiong, and F. Wu

Are we ready for an agent-native memory system?.

arXiv preprint arXiv:2606.24775.

External Links: Link

Cited by: §4.1.

### S34 · A.1 Fusion Algorithms

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS1)

We test the robustness of our denoising method to the fusion choice by comparing the default RRF with representative alternatives, CombSUM Fox and Shaw (1994) and RBC Bailey et al. (2017).

Table 10 shows that all three fusion methods consistently outperform native retrieval across all benchmarks, confirming that our gains do not depend on a specific fusion rule.

We also observe that the best method varies by benchmark (e.g., RBC on BEAM); we use RRF as our default because it remains consistently competitive without requiring score calibration.

Fusion Algs.

LongMemEval

BEAM

MemBench

No fusion

65.5

36.6

41.6

CombSUM

80.6

43.1

53.4

RBC

86.5

45.3

57.1

RRF

86.6

44.6

55.2

Table 10: Average nDCG@10 (%) for different fusion algorithms.

All fusion methods consistently outperform native retrieval across all three benchmarks.

No fusion means the average of three native memory baselines.

### S35 · A.2 Selection Expression Parsing

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS2)

RepeatMem uses Python-like syntax only as a surface representation of the selection language.

The generated expression is never evaluated using Python eval or exec.

Instead, we first construct a Python AST and recursively interpret only a fixed set of permitted node patterns.

This yields a deterministic mapping from the generated expression \hat{\pi}_{q} to the logical selection program \pi_{q} defined in Equation 1.

### S36 · Permitted AST Constructs

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS2.SSS0.Px1)

The parser accepts a single expression and recursively validates each AST node.

Table 11 summarizes the permitted surface syntax and its corresponding logical construct.

Surface syntax

AST construct

Selection program

key("e")

Call(key, "e")

\mathrm{key}(e)

X and Y

BoolOp(And, ...)

\pi_{X}\wedge\pi_{Y}

X or Y

BoolOp(Or, ...)

\pi_{X}\vee\pi_{Y}

not X

UnaryOp(Not, ...)

\neg\pi_{X}

none()

Call(none)

\emptyset

Table 11: Mapping from the Python-like surface syntax to the RepeatMem selection language.

A key() node must contain exactly one quoted string argument, and the resulting identifier must correspond to an existing key in \mathcal{I}_{t} .

The none() function accepts no arguments.

Boolean expressions admit only and, or, and unary not.

Function calls with other names, keyword arguments, unknown key identifiers, or any other AST node type are rejected.

### S37 · Recursive Translation

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS2.SSS0.Px2)

Let T(n) denote the translation of an accepted AST node n into the selection language.

The parser applies the following rules:

\displaystyle T(\texttt{key("e")})

\displaystyle=\mathrm{key}(e),

\displaystyle T(\texttt{X and Y})

\displaystyle=T(X)\wedge T(Y),

\displaystyle T(\texttt{X or Y})

\displaystyle=T(X)\vee T(Y),

\displaystyle T(\texttt{not X})

\displaystyle=\neg T(X),

\displaystyle T(\texttt{none()})

\displaystyle=\emptyset

For Boolean nodes with more than two operands, the same operator is applied recursively over all child expressions.

Because Python assigns precedence in the order not, and, and or, parentheses and operator precedence are resolved by the Python AST before this translation.

### S38 · Validation and Safety

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS2.SSS0.Px3)

Before interpretation, RepeatMem requires the model output to contain a single selection expression and bounds both its textual length and AST size.

After parsing, every node is checked against the whitelist above.

In particular, arbitrary attribute access, arithmetic expressions, comprehensions, imports, and arbitrary function calls have no corresponding parser rule and therefore cannot affect retrieval.

The parser also verifies every referenced key against the current index before accessing its posting list.

Consequently, the Python-like expression serves only as a convenient serialization of \pi_{q} , rather than executable Python code.

For robustness, the implementation additionally tolerates a single assignment of the form docs = <expression> and normalizes a small number of unambiguous formatting errors produced by the language model.

These normalization rules do not extend the selection language in Equation 1; after normalization, the resulting expression must still satisfy the same AST whitelist and key-validation rules.

### S39 · A.3 Robustness to Model Variations

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS3)

To evaluate robustness across different models, we also report retrieval results using OpenAI’s gpt-6-luna as the LLM and text-embedding-3-small as the embedding model.

Table 12 presents these results.

As discussed in Section 5.1, our method consistently demonstrates superior performance compared to the three state-of-the-art AMLs, indicating that our approach remains robust to variations in the underlying models.

Method

LongMemEval

BEAM

MemBench

R@10

nDCG@10

FC@10

R@10

nDCG@10

FC@10

R@10

nDCG@10

FC@10

Mem0

98.5

97.0

96.6

9.2

8.8

3.4

25.3

23.8

0.2

+ RepeatMem (ours)

99.5

97.3

98.8

48.8

33.6

33.5

46.3

51.7

4.7

A-Mem

94.0

86.6

90.8

61.8

50.7

48.2

50.3

53.0

7.6

+ RepeatMem (ours)

97.0

93.6

95.4

64.9

54.7

51.3

60.1

64.0

16.6

LightMem

94.5

86.8

90.8

62.7

50.9

50.1

62.0

65.0

21.7

+ RepeatMem (ours)

97.4

93.9

95.8

66.4

55.2

53.0

67.7

70.4

30.3

Table 12: Retrieval performance (%) of RepeatMem and AMLs using gpt-6-luna across agent memory datasets.

### S40 · A.4 Where Does Scope-Aware Retrieval Help?

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS4)

We further analyze FC@10 improvements by question type.

On LongMemEval, A-Mem obtains its largest gains on multi-session

questions ( 13.5 points), preference questions ( 13.3 ), and

temporal questions ( 10.5 ).

Mem0 benefits strongly on user facts ( 21.4 ), preferences

( 16.7 ), and assistant facts ( 16.1 ).

Even LightMem, whose native retrieval is close to saturation,

improves by 5.3 points on multi-session questions.

The pattern becomes clearer on BEAM.

A-Mem improves by 22.5 points on temporal reasoning,

20.0 points on contradiction resolution, and 12.5 points on

multi-session reasoning, while LightMem gains 10.0 points on

temporal reasoning.

These categories commonly require evidence distributed across

multiple sessions or the reconciliation of sessions under an explicit

scope, matching the retrieval structure targeted by RepeatMem.

### S41 · A.5 Qualitative Analysis

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS5)

We examine two BEAM cases that illustrate how RepeatMem improves scope-complete retrieval through complementary mechanisms.

### S42 · Recovering Evidence Missing from Native Retrieval

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS5.SSS0.Px1)

A summarization query asks how the user’s interactions and work with Robert developed over time.

Answering the query requires five sessions spanning their initial meeting, writing decisions, feedback, and subsequent follow-up.

LightMem retrieves only three of these sessions within its top-10.

More importantly, one required session does not appear even within its top-30 results, showing that reranking the native candidates alone cannot recover the complete evidence set.

RepeatMem expands the candidate set through its key-to-session index.

For example, keys describing Robert’s recommendation to strengthen the warrants for a gender-bias argument and his suggestion of journal submission retrieve two missing sessions.

After fusion, these sessions are ranked fourth and fifth, increasing Recall@10 from 3/5 to 5/5 .

The resulting downstream answer is also preferred over the native answer by both evaluators.

This example demonstrates the primary role of RepeatMem: its query-dependent scope can expose relevant sessions that are absent from the native retriever’s candidate set.

### S43 · Combining Distributed Evidence Across Memories

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS5.SSS0.Px2)

A temporal-reasoning query asks for the number of days between the planned completion of a cover-letter revision and a later Zoom meeting with a creative director.

The answer requires two dates stored in different sessions: April 5 and April 21.

LightMem ranks the former session second but the latter twelfth, yielding Recall@10 of only 1/2 .

RepeatMem compiles the query into an OR-based selection expression over multiple keys.

Among them, one key identifies the April 5 revision deadline and another identifies the Zoom meeting, with each posting list containing a different gold session.

Their union therefore exposes both pieces of evidence despite their being distributed across memories.

After fusion, the two sessions are ranked first and fifth, increasing Recall@10 from 1/2 to 2/2 .

Correspondingly, the native downstream answer estimates an interval of 10–15 days, whereas the RepeatMem-augmented answer correctly derives 16 days from the retrieved dates.

This case illustrates why scope-complete retrieval should operate over a set of memories rather than require a single memory to capture the full query scope.

A query may specify several relevant anchors whose evidence is distributed across different sessions; RepeatMem uses their composed postings to construct the retrieval scope collectively.

### S44 · Fusion Non-Monotonicity

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS5.SSS0.Px3)

The current denoising stage also does not guarantee monotonic preservation of native evidence. In one BEAM knowledge-update example, A-Mem retrieves both gold documents natively but retains only one after fixed-budget RRF fusion, whereas LightMem preserves both. Thus, fusion can occasionally displace already retrieved evidence when the output budget is fixed. This limitation is orthogonal to scope inference and motivates retrieval aggregation mechanisms that preserve high-confidence native evidence.

### S45 · A.6 Prompts for RepeatMem and Full-scan

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS6)

We use the following prompts for the key generation function G(\cdot) , the program generation LLM in \mathrm{LLMCompile}(\cdot) , and the full-scan method.

Specifically, for key generation, the prompt is provided as the system message, and the raw context serves as the user input.

### S46 · A.7 Prompts for Evaluations

[原文定位](https://arxiv.org/html/2612.34253v1#A1.SS7)

For generation and LLM-as-a-judge evaluation, respectively, we use the following prompts.

Specifically, for answer generation, the prompt is provided as the system message, and the query serves as the user input.
