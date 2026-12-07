---
schema_version: 1
kind: original_snapshot
title: Who Schedules Agent Memory? A Sidecar Approach to Long-Horizon Tasks
source_id: paper-667593eb-d878-4d5f-badd-c2bf3a230ec6
source: arXiv
authors:
- Zhuang, Qijia
- Liu, Rui
- Ren, Yuxiang
published_at: '2026-10-31'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.00779v1
captured_at: '2026-12-07T09:40:33.695898+00:00'
content_sha256: 3a4b048b2e33899b425b73c8bdf1bd5f6eff1936e47e02e69cf9e951fc0c276f
coverage: full_text
research_coverage: full_text
---

# Who Schedules Agent Memory? A Sidecar Approach to Long-Horizon Tasks

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.00779v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.00779v1)；响应 SHA-256：`e2ef55770288175b1dccd50d05214feb4b048b004c5292ea937bfa72ead5a99e`；抓取时间：2026-12-07T09:40:13.894609+00:00。
- [text/html](https://arxiv.org/html/2611.00779v1)；响应 SHA-256：`1003c26afceeab761ee1d43dbf79a38d7cc73aafae35b72ea92461a2fbea6bad`；抓取时间：2026-12-07T09:40:17.660777+00:00。

## 抽取正文

### S1 · Who Schedules Agent Memory? A Sidecar Approach to Long-Horizon Tasks

[原文定位](https://arxiv.org/html/2611.00779v1)

Qijia Zhuang

Affiliation: Nanjing University, Nanjing, China

,

Rui Liu

Affiliation: Northeastern University, China

and

Yuxiang Ren

Note: Corresponding author: renyuxiang@nju.edu.cn.

Affiliation: Nanjing University, Nanjing, China

email: renyuxiang@nju.edu.cn

© none

### S2 · Abstract.

[原文定位](https://arxiv.org/html/2611.00779v1#abstract1)

As large language model agents increasingly undertake complex, long-horizon tasks, memory has become an important component for supporting sustained decision-making and action. Existing methods primarily focus on memory storage, updating, and retrieval, but often overlook how memory scheduling affects task execution: the main agent must identify memory needs, initiate retrieval, and wait for results while advancing the task, increasing both scheduling burden and execution time. To address this problem, we propose MemSidecar, which decouples memory scheduling from task execution through two independently selectable modes. Hooks directly delivers bound memory to the main agent when execution events match predefined conditions. Foresight uses an independent agent to predict potential queries, retrieve results in parallel, and store them in a cache, delivering matching and valid results when actual requests arrive. Hooks and Foresight achieve scores of 41.23% and 44.34% on MCP-Persona, respectively, while effectively reducing execution costs and latency and improving the efficiency of long-horizon agent execution.

### S3 · Keywords:

[原文定位](https://arxiv.org/html/2611.00779v1)

LLM Agents, Agent Memory, Long-Horizon Agents

### S4 · 1. Introduction

[原文定位](https://arxiv.org/html/2611.00779v1#S1)

Large language model agents are moving from answering questions to sustained task execution: browsing requires combining clues across pages, application use requires connecting successive operations, and project work requires carrying earlier decisions and progress forward (Yao et al., 2023; Jimenez et al., 2024). As task horizons grow, continuity across steps and sessions becomes an important basis for sustained execution. For Web application tasks, we study memory scheduling during long-horizon agent execution so that relevant memories can be delivered automatically and continually support subsequent decisions and actions.

Memory provides historical information that remains available throughout long-horizon tasks. Prior studies retain histories, summarize experience, and recover information across sessions to support continued decisions (Park et al., 2023; Maharana et al., 2024). Once information is stored, it must also be retrieved and delivered at the appropriate execution point.

This raises two related problems.

First, retrieval timing and waiting overhead. In a typical on-demand workflow, the main agent identifies memory needs from the current instruction or query, then constructs a retrieval query and accesses memory (Packer et al., 2023). In long-horizon tasks, identifying access needs only from the current input may overlook earlier constraints, task state, or cross-task dependencies, or delay retrieval until after the relevant decision. Waiting for memory recall blocks task progress and increases overall execution latency; repeated accesses bring demand identification, query construction, and retrieval waits into the task’s critical path (Chhikara et al., 2025).

Second, retrieval coverage. In long-horizon tasks, the current instruction may not explicitly contain all the historical cues needed to complete the task. Relevant constraints, prior progress, and cross-task dependencies may be distributed across memories and expressed differently from the current instruction. Constructing queries solely from that instruction may therefore miss relevant information, making task goals and visible context necessary for determining what to retrieve. As a task unfolds, a planning step may need long-term constraints, whereas a later tool action may depend on recent progress or an earlier artifact. The relevant memory set therefore changes with execution, even when the user does not introduce a new instruction.

Existing memory research emphasizes storage, updating, and retrieval. In a typical on-demand interface, the main agent still initiates memory access inside its task loop. We study this scheduling coupling: the agent makes task decisions while identifying memory needs, constructing queries, and initiating and waiting for memory access. This adds scheduling burden to the main agent, while memory recall waits block task progress and increase overall execution latency. We assign memory scheduling to a separate module that uses task goals and visible context to determine retrieval content and organizes triggering, preparation, and delivery around task execution.

Figure 1 illustrates an XH hotel-booking task resumed after earlier sessions established the budget and meeting arrangements. It shows retrieval not being triggered, blocking from serial memory access, and incomplete queries. Stored information may still fail to reach the agent before the relevant decision.

Figure 1. Three failure modes in the XH hotel-booking task.

We propose MemSidecar with two complementary memories. Global Memory organizes knowledge and user preferences reusable across tasks. Workspace Memory organizes knowledge, skills, experience, and task state within a particular workspace. In a multi-step workflow, a standing budget can remain applicable while selected resources, completed operations, and unresolved dependencies evolve in the workspace. Recovering both kinds of information gives a resumed task an explicit account of its requirements and progress. The scheduling module can then associate a decision with the relevant constraint or prior result as that decision approaches.

MemSidecar offers two independently selectable modes, Hooks and Foresight. Hooks binds specific memory entries to executable condition functions generated by an LLM. During execution, the system evaluates these functions against the current event, state, or pending action. When a condition holds, it delivers the corresponding memory directly to the main agent without requiring the agent to initiate a memory query. Foresight uses a memory agent to predict likely queries from the initial instruction and memory topic directory, retrieve results while the main agent executes, and cache them for subsequent requests.

Taken together, our main contributions are:

•

We formulate retrieval timing, demand identification, and execution blocking as memory-scheduling problems in long-horizon agents and design two sidecar modes, Hooks and Foresight.

•

We provide a unified Global and Workspace Memory interface that organizes cross-task knowledge and user constraints by topic and supports continued execution with workspace-specific skills, experience, and task state.

•

Evaluation on MemoryArena and MCP-Persona shows that MemSidecar improves task accuracy while increasing execution efficiency.

### S5 · 2.1. Agent Memory

[原文定位](https://arxiv.org/html/2611.00779v1#S2.SS1)

Long-horizon tasks require using historical information across steps, for example by integrating previously gathered clues during persistent browsing. However, models’ use of contextual information still depends on information position and task complexity; larger context windows do not ensure effective use of their contents (Liu et al., 2024; Hsieh et al., 2024).

Existing research primarily studies how to store, organize, and update memory. Historical events and user characteristics can be retained through continual updates (Zhong et al., 2024), while task feedback can be distilled into experience for subsequent attempts (Shinn et al., 2023). Knowledge graphs connect pieces of information to support retrieval and integration of scattered clues (Jiménez Gutiérrez et al., 2024); hierarchical context and multistage consolidation manage information across timescales (Packer et al., 2023; Fang et al., 2026). State memory further preserves execution progress and tool evidence, while learned maintenance improves memory updates for subsequent tasks (Li et al., 2026; Zhang et al., 2026). Procedural memory also distills successful executions into reusable skill compositions and uses task state to guide skill selection (Zhou et al., 2026a).

Memory use also depends on current decisions and access costs. Systems research examines the connections between memory, actions, and decisions, as well as the costs of representation, extraction, routing, and maintenance (Sumers et al., 2023; Zhou et al., 2026b). Overuse or underuse of memory and differences in retained history also affect task performance (Cao et al., 2026; Huang, 2026). For Web tasks, Synapse stores successful interaction trajectories as exemplar memory and retrieves similar exemplars to guide subsequent actions (Zheng et al., 2024); Agent Workflow Memory induces reusable workflows from past interactions and incorporates them into memory to guide subsequent web tasks (Wang et al., 2025). Alongside what to retain, it is therefore necessary to consider when this information can support the current task.

MemSidecar uses Global Memory to store knowledge and user preferences across tasks, and Workspace Memory to store workspace experience and task state. We further study when to prepare and deliver these two types of memory: what information current and subsequent steps need, and when to provide it to the main agent. Hooks triggers memory delivery in response to events, while Foresight predicts needs and prepares memory in advance, allowing memory access to support subsequent decisions as tasks progress.

### S6 · 2.2. Information Retrieval and Scheduling

[原文定位](https://arxiv.org/html/2611.00779v1#S2.SS2)

Retrieval scheduling connects need formation, access timing, and result delivery. Retrieval-augmented generation integrates external information into generation, while black-box augmentation supports configuring a retriever outside a frozen model (Lewis et al., 2020; Shi et al., 2023); scheduling also changes the distribution of construction, retrieval, and generation costs (Omri et al., 2026).

Prior work forms queries as tasks progress by decomposing follow-up questions or interleaving reasoning with retrieval (Press et al., 2023; Trivedi et al., 2023). FLARE anticipates information needs from predicted continuations (Jiang et al., 2023). Self-RAG uses reflection tokens to guide retrieval (Asai et al., 2023). Adaptive-RAG selects retrieval strategies by question complexity (Jeong et al., 2024), while CRAG evaluates retrieved evidence and chooses corrective actions (Yan et al., 2024). Together, these mechanisms place retrieval decisions both before information access and after the initial evidence has returned. Query construction and triggers jointly shape timely access. MemSidecar places memory scheduling alongside execution, using event-triggered Hooks or independently predictive Foresight to study when task memory is prepared and returned to execution.

### S7 · 3. Method

[原文定位](https://arxiv.org/html/2611.00779v1#S3)

MemSidecar assigns memory scheduling to a sidecar module working with the main agent. The main agent plans and executes the task; the sidecar organizes history, matches memory triggers, and prepares context. Global Memory and Workspace Memory provide shared storage for two independently selectable scheduling modes, Hooks and Foresight.

Figure 2. MemSidecar framework. Global Memory organizes knowledge and user preferences reusable across tasks; Workspace Memory organizes workspace-specific skills, experience, and work state. Hooks directly delivers bound memory when execution state or a pending action satisfies its condition; Foresight predicts queries from the task instruction and prepares a task-level cache in the background. The main agent uses the delivered context for task decisions.

### S8 · 3.1. Problem Formulation

[原文定位](https://arxiv.org/html/2611.00779v1#S3.SS1)

Given instruction q , the main agent completes a task through successive actions. Its state at step t is s_{t}=(q,H_{t},o_{t}) , where H_{t} is the within-task history sequence and o_{t} the current observation. It generates an action using delivered memory context r_{t} :

(1)

a_{t}=\pi_{\mathrm{main}}(s_{t},r_{t}).

Actions include environment operations, tool calls, and submitting results. The external store \mathcal{M} contains history from before the current task and new information observed during execution.

Long-horizon tasks separate the initial request from the decisions that depend on earlier information. Constraints and prior decisions may become relevant only at later stages, after useful evidence has left the active context. Memory scheduling combines query content with task progress to determine when to recover historical evidence and deliver it to the relevant decision or action.

Conventional on-demand scheduling. The main agent decides whether memory is needed, constructs a query, and continues after retrieval returns. Let d_{t}\in\{0,1\} be the access decision and x_{t} the query; D and Q denote the corresponding decision and query-construction functions. The interface R(x,\mathcal{L},n;\mathcal{M}) returns entries from the store, with nonempty target layers \varnothing\neq\mathcal{L}\subseteq\{\mathrm{G},\mathrm{W}\} (both by default) and result limit n ; \operatorname{Pack} converts entries into context:

(2)

\displaystyle d_{t}

\displaystyle=D(s_{t}),\qquad x_{t}=Q(s_{t}),

\displaystyle r_{t}

\displaystyle=\operatorname{Pack}\bigl(R(x_{t},\mathcal{L},n;\mathcal{M})\bigr)\quad(d_{t}=1).

When d_{t}=0 , r_{t} is empty context. Scheduling and query construction consume agent decision steps; synchronous retrieval adds waiting to the critical path. Let \mathcal{U}=\{t:d_{t}=1\} be access steps, T_{\mathrm{task}} the task’s own execution time, and T^{\mathrm{sched}}_{t} and T^{\mathrm{ret}}_{t} the scheduling and retrieval waits. A serial on-demand workflow is:

(3)

T_{\mathrm{coupled}}=T_{\mathrm{task}}+\sum_{t\in\mathcal{U}}(T^{\mathrm{sched}}_{t}+T^{\mathrm{ret}}_{t}).

Repeated retrieval entails query construction, search, and context processing. Repeated delivery consumes input tokens and context space, and recall waits block subsequent actions. These costs accumulate with trajectory length.

Sidecar scheduling. MemSidecar uses an independent scheduler S to prepare memory from the instruction and visible event history e_{\leq t} through step t . Events convey relevant information about the current state and pending action:

(4)

r_{t}=S(q,e_{\leq t},\mathcal{M}),\qquad a_{t}=\pi_{\mathrm{main}}(s_{t},r_{t}).

Hooks directly delivers bound memory under state or action conditions, whereas Foresight prepares query results through predictive prefetching. Both organize content in the same dual-layer store, and the main agent uses the delivered context for task decisions.

### S9 · 3.2. Dual-Layer Memory

[原文定位](https://arxiv.org/html/2611.00779v1#S3.SS2)

The layers distinguish information by its scope of reuse. Global Memory stores knowledge and user preferences reusable across tasks. Workspace Memory stores knowledge, skills, experience, and task state within a particular workspace. They address what knowledge and user preferences are reusable and what experience and progress are available in the current workspace, respectively. The store is \mathcal{M}=(\mathcal{M}_{\mathrm{G}},\mathcal{M}_{\mathrm{W}}) . Here \mathcal{M}_{\ell,t} is the state of layer \mathcal{M}_{\ell} at step t , with \ell\in\{\mathrm{G},\mathrm{W}\} .

Memory extraction and maintenance. At a stage or task boundary, the sidecar extracts useful facts and task state from observed interactions and tool results. Each entry expresses a reusable fact or a coherent piece of state, together with its applicability conditions. General knowledge and user preferences enter Global Memory; project procedures, completed work, and pending steps enter Workspace Memory.

Extraction, duplicate checking, and necessary updates are performed in one maintenance pass. Existing entries are retained when they already capture the information; new observations add missing facts or revise changed state. For example, a travel entry can record a confirmed booking and its dates, while a project entry records the finished step and next dependency. The trajectory is organized into these fact and state entries, with useful content and applicability conditions preserved.

Global Memory: a topic-organized knowledge graph. Global Memory \mathcal{M}_{\mathrm{G}} is represented by graph \mathcal{G}_{\mathrm{G}} , comprising a topic index and knowledge nodes. Topics provide coarse-to-fine access paths, while knowledge nodes hold content for decisions and its applicability conditions:

(5)

\mathcal{G}_{\mathrm{G}}=(\mathcal{V}_{\mathrm{T}}\cup\mathcal{V}_{\mathrm{K}},\mathcal{E}_{\mathrm{G}}).

\mathcal{V}_{\mathrm{T}} and \mathcal{V}_{\mathrm{K}} denote the sets of topic and knowledge nodes, respectively; \mathcal{E}_{\mathrm{G}} is the relation set between topics and knowledge and among nodes of either kind. Parent–child topic relations form a hierarchical index: a parent topic groups related needs, and its children narrow the access direction. A knowledge node can connect to several related topics, allowing different tasks to reach the same content through their respective topic paths.

Knowledge nodes are the basic units of reuse. Each node organizes content around a specific proposition and records the conditions under which it applies. Knowledge nodes record reusable understanding or user preferences. The topic index determines where to look, while knowledge nodes determine what information to supply.

Global Memory can hold user information, user preferences, and cross-task knowledge, with applicability conditions supporting interpretation and reuse.

Workspace Memory: skills and working memory. The workspace layer combines reusable skills \mathcal{S} and working memory \mathcal{W} :

(6)

\mathcal{M}_{\mathrm{W}}=(\mathcal{S},\mathcal{W}).

\mathcal{S} stores established project workflows, experience, and procedures for similar tasks. \mathcal{W} stores current task progress and artifacts. The former supports reuse across tasks; the latter supports continuity across steps. Project and topic indices connect them so an agent can recover both how to work and where work has reached.

Memory selection and delivery. Let \operatorname{Entries}(\mathcal{M}) be the store’s memory-entry set and \mathcal{B}_{t}\subseteq\operatorname{Entries}(\mathcal{M}) the selected subset. Delivery merges and deduplicates their useful text, then packs it within the context budget:

(7)

r_{t}=\operatorname{Pack}(\mathcal{B}_{t}).

For Hooks, \mathcal{B}_{t} contains the bound entries whose conditions match; for Foresight, it contains prefetched or normally retrieved query results. Both use the same content organization and delivery budget.

### S10 · 3.3. Hooks: Functional Triggers Based on State and Action

[原文定位](https://arxiv.org/html/2611.00779v1#S3.SS3)

Hooks binds host events and checkable conditions to memory entries. During execution, the sidecar reads relevant state and pending actions; a matching condition directly delivers the bound entry’s text at the current decision point. Functional activation draws on HASP’s use of state and candidate actions to determine skill applicability (Liu et al., 2026). The main agent uses the bound content to continue planning and execution without first issuing a memory query.

Adding a Hook to a memory entry. At memory writing or configuration time, an LLM generates an executable predicate from the entry’s content and applicability conditions, then binds it and the corresponding host event to that entry. For example, “run unit tests before deploying this project” can bind to a pre-tool event whose condition identifies a deployment action for that project. A match directly supplies the convention so the main agent can check test status first. One entry can carry multiple Hooks for different uses.

Write the event as e_{t}=(\epsilon_{t},\sigma_{t},\tilde{a}_{t}) , where \epsilon_{t} is the event type, \sigma_{t} the visible projection of s_{t} , and \tilde{a}_{t} the proposed action and its arguments, distinct from the final executed action a_{t} ; \tilde{a}_{t}=\varnothing when none is proposed. State conditions check task phases or environmental state; action conditions check the operation and arguments before execution. They can be configured separately or combined.

Let \mathcal{J}=\{1,\ldots,N_{H}\} index the N_{H} currently valid Hooks. Each Hook is:

(8)

h_{j}=(m_{j},\mathcal{E}_{j},\chi_{j}).

m_{j} is the bound entry, \mathcal{E}_{j} the allowed event-type set, and \chi_{j}(\sigma_{t},\tilde{a}_{t})\in\{0,1\} its applicability predicate. We use h_{j}(e_{t}) for the trigger mapping induced by this configuration; a match returns the bound entry:

(9)

\displaystyle h_{j}(e_{t})=m_{j},

\displaystyle\epsilon_{t}\in\mathcal{E}_{j},\ \chi_{j}(\sigma_{t},\tilde{a}_{t})=1.

Matching and context delivery. At the corresponding host events, the scheduler checks Hooks and merges and deduplicates their matched entries:

(10)

\displaystyle r_{t}

\displaystyle=\operatorname{Pack}\left(\{m_{j}:j\in\mathcal{J}_{t}\}\right),

\displaystyle\mathcal{J}_{t}

\displaystyle=\{j\in\mathcal{J}\setminus\mathcal{F}_{t}:\epsilon_{t}\in\mathcal{E}_{j},\ \chi_{j}(\sigma_{t},\tilde{a}_{t})=1\}.

Here \mathcal{F}_{t} contains the indices of Hooks already successfully delivered in the current task.

State triggers supply memory when the relevant state is observed; action triggers supply it before the corresponding operation executes. The entry binding determines content, and the predicate determines delivery timing. Memory received before execution lets the main agent revise its pending action, connecting the entry to the decision it affects.

### S11 · 3.4. Foresight: Task-Aware Predictive Prefetch Caching

[原文定位](https://arxiv.org/html/2611.00779v1#S3.SS4)

Foresight predicts potential queries from the initial instruction and visible memory-topic directory, then prepares corresponding historical results in a task-scoped cache. Background preparation overlaps with the main agent’s computation to reduce later access waits (man-pages project, 2026).

Predicting accesses. An independent ForesightAgent generates queries from instruction q and visible directory I . Prediction starts with the task and can supplement preparation after observed memory writes update the directory. Here F summarizes the cumulative preparation plan, with J queries across the task and budget K ; \hat{x}_{i} is a predicted query and \widehat{\mathcal{L}}_{i} its nonempty target-layer set:

(11)

\widehat{\mathcal{Q}}=F(q,I,K)=\{(\hat{x}_{i},\widehat{\mathcal{L}}_{i})\}_{i=1}^{J},\qquad J\leq K.

The directory provides an index view containing topics, categories, tags, and memory layers. The predictor combines it with the initial instruction to identify potential memory needs and map them to topic-related queries.

Background read-ahead and task cache. The main agent begins planning and execution while background prediction and retrieval populate the cache:

(12)

\displaystyle\mathcal{R}_{i}

\displaystyle=R(\hat{x}_{i},\widehat{\mathcal{L}}_{i},n;\mathcal{M}),

\displaystyle c_{i}^{\mathrm{cache}}

\displaystyle=(\mathcal{R}_{i},\tau_{i}^{\mathrm{ready}}).

The task cache C stores entry c_{i}^{\mathrm{cache}} together with its prediction metadata (\hat{x}_{i},\widehat{\mathcal{L}}_{i},n) , where \mathcal{R}_{i} is the actual retrieved entry set and \tau_{i}^{\mathrm{ready}} its readiness time. Prediction and read-ahead use an independent execution path. Meanwhile, the main agent can interpret the goal, inspect the environment, or perform preliminary steps as the cache accumulates relevant history.

Actual access and delivery. The main agent forms queries from its task progress. An LLM judges whether the actual and predicted queries express the same memory need; the scheduler then reuses matching, valid cached results.

For a matching prefetched result, let \tau_{i}^{\mathrm{request}} be request time and \delta_{i} checking and return overhead; \tau denotes physical time, distinct from discrete step t . Its access wait w_{i} is:

(13)

w_{i}=\max(0,\tau_{i}^{\mathrm{ready}}-\tau_{i}^{\mathrm{request}})+\delta_{i}.

A ready result is read directly from cache; an earlier request waits for the remaining preparation. Foresight schedules retrieval ahead of access to support continued execution through time overlap. Requests without a usable match use normal retrieval.

### S12 · 4. Experiments

[原文定位](https://arxiv.org/html/2611.00779v1#S4)

Table 1. Main results on MemoryArena.

Method

Shopping

Travel

Progressive

Web Search

Reasoning

Cost per task \downarrow

SR \uparrow

PS \uparrow

SR \uparrow

PS \uparrow

SR \uparrow

PS \uparrow

SR \uparrow

PS \uparrow

Store (K)

Retrieve (K)

Time (s)

Memory systems

Mem0

1.33

48.78

0.00

1.02

11.31

12.07

26.67

47.95

39.53

6.43

789

A-Mem

0.67

44.78

0.00

0.48

9.95

9.99

21.67

42.95

55.34

7.31

1063

LightMem

1.33

51.22

0.00

1.50

13.57

14.99

28.33

52.95

23.72

7.54

715

Agent harnesses

OpenClaw

4.67

54.67

1.48

1.98

15.84

17.98

31.67

55.91

15.71

8.24

734

ZCode

6.00

58.11

2.59

2.57

17.65

20.96

35.00

59.77

18.16

8.10

698

DSH

7.33

59.44

3.33

2.51

18.10

22.00

36.67

60.91

16.93

10.39

686

MemSidecar

Hooks

7.33

62.11

3.70

2.84

21.27

24.01

43.33

66.14

19.61

6.20

535

Foresight

8.67

64.33

4.81

3.80

23.98

25.41

48.33

70.23

17.85

6.07

617

Notes. Each category reports SR / PS (percent; higher is better); reasoning combines mathematics and physics. Store counts memory-maintenance output tokens only; Retrieve counts cumulative memory delivery and prediction tokens. Costs are per complete task, with time in seconds. Hooks and Foresight denote the two independent MemSidecar modes; OpenClaw uses its file-memory subset. Red bold and blue values denote the best and second-best results, respectively; ties share ranks.

Table 2. Main results on MCP-Persona.

Method

Checkpoint score (%) \uparrow

Cost per task \downarrow

CP

CM

SM

EM

Lark

Rednote

Mixed

Overall

Store (K)

Retrieve (K)

Time (s)

Memory systems

Mem0

32.55

18.00

33.14

43.14

28.64

25.54

6.25

29.49

8.02

3.40

181.1

A-Mem

27.86

14.67

28.49

39.22

23.64

21.20

6.25

25.00

5.32

4.05

164.6

LightMem

35.16

20.67

35.47

45.10

31.59

27.72

18.75

32.18

3.81

1.94

139.8

Agent harnesses

OpenClaw

37.76

19.33

37.79

47.06

34.32

30.43

18.75

34.32

4.91

3.06

157.8

ZCode

39.84

23.33

39.53

49.02

35.23

28.80

25.00

35.77

6.22

4.32

166.9

DSH

40.36

21.33

40.12

46.08

37.05

32.61

18.75

36.53

5.33

3.69

147.3

MemSidecar

Hooks

44.79

26.67

44.19

52.94

41.59

36.41

31.25

41.23

3.03

1.72

82.5

Foresight

48.18

28.67

47.09

55.88

44.77

39.67

37.50

44.34

3.11

2.29

109.7

Notes. CP, CM, SM, and EM denote collaboration platforms, content management, social media, and email. Lark, Rednote, and Mixed denote cross-server groups. Quality is checkpoint score percentage; Overall is weighted by checkpoint counts. Store and Retrieve are tokens per task, and time is seconds per task. Cost definitions and method abbreviations follow Table 1. Red bold and blue values denote the best and second-best results, respectively; ties share ranks.

Table 3. Dual-layer memory ablations.

Mode

Configuration

MCP-Persona

MemoryArena

Overall (%) \uparrow

Store (K) \downarrow

Retrieve (K) \downarrow

SR (%) \uparrow

Store (K) \downarrow

Retrieve (K) \downarrow

Hooks

Full

41.23

3.03

1.72

13.41

19.61

6.20

w/o W

36.46 (-4.77)

3.30 (+0.27)

1.92 (+0.20)

10.70 (-2.71)

21.29 (+1.68)

6.78 (+0.58)

w/o G

38.67 (-2.56)

3.21 (+0.18)

1.79 (+0.07)

9.84 (-3.57)

20.81 (+1.19)

6.81 (+0.61)

Foresight

Full

44.34

3.11

2.29

15.41

17.85

6.07

w/o W

38.12 (-6.22)

3.37 (+0.25)

2.59 (+0.31)

10.98 (-4.42)

19.32 (+1.47)

6.60 (+0.53)

w/o G

39.92 (-4.42)

3.29 (+0.18)

2.41 (+0.12)

10.27 (-5.14)

19.38 (+1.53)

6.62 (+0.56)

Notes. Full retains both layers; w/o W removes Workspace and w/o G removes Global. Metrics follow the main tables: MCP-Persona Overall, MemoryArena task SR, and Store/Retrieve tokens. Parentheses show changes from the same-mode Full: quality in percentage points and tokens in K (1,000 tokens).

Figure 3. MCP-Persona stage performance and retrieval intervention. (a) Early-, middle-, and late-stage checkpoint pass rates. (b) Original and extra-retrieval configurations of Mem0 and DSH, with standard Foresight as a reference; bars report Overall (%), Retrieve tokens (thousands), and runtime (seconds).

We compare MemSidecar with traditional memory systems and harness memory policies on MemoryArena and MCP-Persona, evaluating task quality and execution efficiency. Memory-layer ablations, task-stage analysis, retrieval intervention, and a case study examine the roles of memory organization and scheduling. Hooks and Foresight are evaluated independently.

### S13 · 4.1.1. Evaluation Tasks

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS1.SSS1)

MemoryArena organizes dependent tasks across sessions (He et al., 2026). It contains 701 task sequences and 4,850 stages, covering bundled web shopping, group travel planning, Progressive Web Search, and mathematical and physical reasoning. Later stages require earlier shopping requirements, group arrangements, search evidence, or reasoning progress.

MCP-Persona provides stateful simulators for personal applications (Wang et al., 2026). Its 173 English tasks contain 724 checkpoints and cover collaboration platforms (CP), content management (CM), social media (SM), email (EM), and cross-server Lark, Rednote, and Mixed tasks. Agents must use historical information to perform queries, content management, and collaboration across applications.

### S14 · 4.1.2. Compared Methods

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS1.SSS2)

As agent harnesses connect persistent memory to session management, context assembly, and tool calls, runtime frameworks have become another way to provide memory capabilities. We therefore compare traditional memory systems and harness memory policies, covering both independent memory components and mechanisms integrated into host execution flows.

Traditional memory systems provide memory organization, writing, and retrieval as separate components.

•

Mem0: fact extraction, consolidation, and vector retrieval (Chhikara et al., 2025).

•

A-Mem: structured notes, associative links, and memory evolution (Xu et al., 2025).

•

LightMem: sensory, short-term, and long-term stages that compress and organize information, with offline long-term consolidation (Fang et al., 2026).

Harness memory policies connect persistence to host sessions, context management, or tool calls.

•

OpenClaw: file memory and dated logs associated with sessions; the current comparison uses its file-memory subset (contributors, 2026).

•

ZCode: project-level Memory that consolidates useful information after conversations and loads the index in later sessions within the same project (Z.ai, 2026).

•

DSH: the DeepSeek Harness MCP-memory integration; this protocol selects the official MCP Reference Memory example, which exposes entity, relation, and observation storage together with graph-memory access and search (DeepSeek, 2026).

These methods are compared with MemSidecar-Hooks and MemSidecar-Foresight using a common task executor.

### S15 · 4.1.3. Models and Execution Configuration

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS1.SSS3)

GPT-5.4-mini executes the main tasks, while Qwen3-8B handles memory management, retrieval, and query prediction. Methods use the same task inputs, environment tools, and execution budgets within each dataset.

Hooks delivers memories under execution events and conditions, while Foresight uses an independent predictor to prepare a task-level cache. Appendix B.1 gives retrieval and scheduling settings. Memory-layer ablations retain the remaining configuration and budgets of each mode.

### S16 · 4.1.4. Metrics

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS1.SSS4)

Task quality. MemoryArena reports complete-task success rate (SR) and stage score rate (PS) for each of four categories. SR aggregates fully successful tasks, and PS aggregates stage scores. The reasoning category combines mathematics and physics.

MCP-Persona reports checkpoint score rates for each category. Overall aggregates checkpoint scores across all categories.

Execution efficiency. Store Token counts model outputs for memory extraction, writing, updating, and Hook predicate generation. Retrieve Token includes cumulative memory text and schema inputs delivered to the main model plus prediction inputs and outputs. Runtime is end-to-end seconds per complete task. Costs are reported per task and weighted by task counts across categories.

### S17 · 4.2.1. MemoryArena

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS2.SSS1)

Table 1 reports quality separately for shopping, travel, search, and reasoning. Foresight obtains SR values of 8.67%, 23.98%, and 48.33% on shopping, search, and reasoning, with PS values of 64.33%, 25.41%, and 70.23%. Hooks obtains SR values of 7.33%, 21.27%, and 43.33% and PS values of 62.11%, 24.01%, and 66.14%. Both modes exceed the strongest external baseline on PS and at least match it on SR in all four categories.

Complete-task success remains low in travel planning. Hooks and Foresight obtain SR values of 3.70% and 4.81%, with PS values of 2.84% and 3.80%, respectively. Foresight exceeds Hooks on both complete-task success rate and stage score rate.

Hooks uses 19,612 Store tokens and 6,201 Retrieve tokens with a time of 535 seconds; Foresight uses 17,852 and 6,069 tokens with a time of 617 seconds. Foresight uses fewer tokens in both memory-cost columns, while Hooks finishes sooner.

### S18 · 4.2.2. MCP-Persona

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS2.SSS2)

In Table 2, Hooks and Foresight obtain Overall scores of 41.23% and 44.34%. The strongest external baseline, DSH, scores 36.53%; Hooks exceeds it by 4.70 percentage points, and Foresight exceeds it by 7.80 percentage points. Foresight leads 7 task groups. On Mixed, Hooks and Foresight score 31.25% and 37.50%, compared with 25.00% for ZCode, the strongest external baseline in this group.

Hooks uses 3,032 Store tokens and 1,720 Retrieve tokens with a time of 82.5 seconds; Foresight uses 3,114 and 2,288 tokens with a time of 109.7 seconds. Hooks has the lowest value in all three cost columns. Foresight is also below DSH, the strongest external baseline on quality, in all three cost columns.

### S19 · 4.3. Memory Ablations

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS3)

We remove Workspace (w/o W) or Global (w/o G) separately in Hooks and Foresight to examine the roles of both memory layers. Removing a layer disables its writes and reads. Other models, scheduling policies, and budgets remain fixed.

Table 3 shows different dependencies on the two memory layers. On MCP-Persona, retaining only Workspace yields Overall scores of 38.67% for Hooks and 39.92% for Foresight, both above their Global-only counterparts. MemoryArena shows the opposite pattern: Global-only Hooks and Foresight reach 10.70% and 10.98%, exceeding the corresponding Workspace-only results of 9.84% and 10.27%. Removing either layer increases Store and Retrieve tokens relative to Full in both modes, indicating that the full dual-layer memory configuration benefits both task performance and memory efficiency.

### S20 · 4.4. Long-Horizon Performance and Retrieval Intervention

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS4)

We examine memory scheduling on MCP-Persona through task-stage performance and additional retrieval, comparing Mem0, DSH, Hooks, and Foresight.

### S21 · 4.4.1. Performance across task stages

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS4.SSS1)

Figure 3(a) groups checkpoints into early, middle, and late stages according to their execution-step positions and reports the pass rate for each stage. Mem0 declines from 35.8% to 23.6%, a drop of 12.2 percentage points; DSH, Hooks, and Foresight decline by 3.8, 0.7, and 3.1 points, respectively. As execution progresses, earlier constraints, user preferences, and tool history leave active context, making later decisions more dependent on memory recall. Mem0’s marked decline reflects insufficient use of historical information in later stages. Hooks has the flattest curve, while Foresight achieves the highest pass rate at every stage, showing how continued delivery of relevant memories supports long-horizon execution.

### S22 · 4.4.2. Additional retrieval at specified events

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS4.SSS2)

For actions requiring personalized information, additional retrieval is performed at the corresponding memory-delivery points. Figure 3(b) compares the extra-retrieval and original configurations of Mem0 and DSH, with standard Foresight as a reference. The three bar subpanels report Overall checkpoint scores, Retrieve tokens, and runtime.

Additional retrieval increases Mem0’s Overall from 29.49% to 35.29% and DSH’s from 36.53% to 39.09%, gains of 5.80 and 2.56 percentage points. Retrieve tokens rise from 3,402 to 6,475 for Mem0 and from 3,692 to 7,567 for DSH, increases of 90.3% and 105.0%, respectively. Runtime rises from 181.1 to 329.8 seconds for Mem0 and from 147.3 to 283.1 seconds for DSH, increases of 82.1% and 92.2%, respectively. Foresight achieves 44.34% Overall with 2,288 Retrieve tokens and 109.7 seconds. Extra queries improve baseline scores while substantially increasing retrieval usage and execution time.

### S23 · 4.5. Case Study

[原文定位](https://arxiv.org/html/2611.00779v1#S4.SS5)

Figure 4 presents the execution trace of MCP-Persona task 153: find a route to a client’s office, post a Slack meeting notice, check Feishu participants, and react to the new notice. Global Memory supplies existing addresses and group information; Workspace Memory retains the new channel, message timestamp, and pending reaction.

Figure 4. Execution trace of memory scheduling across stages in MCP-Persona task 153.

Hooks binds reference conditions such as “our company” to the associated memories. When the initial request satisfies them, the host directly delivers company/client addresses and project-group information for route planning and posting. After the Slack notice is posted, its state is written to Workspace. Foresight prefetches this state while the main agent checks Feishu participants, then delivers the message reference when the actual query arrives at Step 5, enabling the reaction. Mem0 stores the notice state but fails to recall its reference after the earlier tool result leaves active context, leaving the subsequent action without its target message.

### S24 · 5. Conclusion

[原文定位](https://arxiv.org/html/2611.00779v1#S5)

We formulate memory scheduling as identifying needs and coordinating memory preparation and delivery during long-horizon execution. MemSidecar separates these decisions from task execution through two independently selectable modes. Hooks delivers bound memory when conditions match. Foresight predicts upcoming queries and prepares results in the background. Experiments on MemoryArena and MCP-Persona show improved accuracy and efficiency, with shared-backend comparisons further supporting the value of scheduling. Memory scheduling is therefore an important issue in designing long-horizon agents, and MemSidecar offers a viable approach to improving long-horizon task execution through independent memory scheduling.

### S25 · References

[原文定位](https://arxiv.org/html/2611.00779v1#bib)

Asai et al. (2023)

Akari Asai, Zeqiu Wu,

Yizhong Wang, Avirup Sil, and

Hannaneh Hajishirzi. 2023.

Self-RAG: Learning to Retrieve, Generate, and

Critique through Self-Reflection.

arXiv preprint arXiv:2310.11511.

doi:10.48550/arXiv.2310.11511

Cao et al. (2026)

Ruike Cao, Fanyu Zhao,

Fugen Yao, Liang Dong,

Jian Xu, Yifei Zhao, Han

Zhang, and Li Xiao. 2026.

MemCalib: Benchmarking and Optimizing Memory Use in

LLM Agents.

arXiv preprint arXiv:2609.24259.

doi:10.48550/arXiv.2609.24259

Chhikara et al. (2025)

Prateek Chhikara, Dev

Khant, Saket Aryan, Taranjeet Singh,

and Deshraj Yadav. 2025.

Mem0: Building Production-Ready AI Agents with

Scalable Long-Term Memory.

arXiv preprint arXiv:2504.19413.

doi:10.48550/arXiv.2504.19413

contributors (2026)

OpenClaw contributors.

2026.

OpenClaw Memory Overview.

https://github.com/openclaw/openclaw/blob/89557502c7ca333e2737f53c95309e0383587187/docs/concepts/memory.md

Official documentation at commit

89557502c7ca333e2737f53c95309e0383587187; accessed October 19, 2026.

DeepSeek (2026)

DeepSeek. 2026.

DeepSeek Harness: Connect a Third-Party Memory MCP

Server.

Official documentation, accessed 2026-10-19.

https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/guide/mcp-memory.md

Fang et al. (2026)

Jizhan Fang, Xinle Deng,

Haoming Xu, Ziyan Jiang,

Yuqi Tang, Ziwen Xu,

Shumin Deng, Yunzhi Yao,

Mengru Wang, Shuofei Qiao,

Huajun Chen, and Ningyu Zhang.

2026.

LightMem: Lightweight and Efficient Memory-Augmented

Generation.

International Conference on Learning

Representations.

arXiv:2510.18866

https://arxiv.org/abs/2510.18866

He et al. (2026)

Zexue He, Yu Wang,

Churan Zhi, Yuanzhe Hu,

Tzu-Ping Chen, Lang Yin,

Ze Chen, Tong Arthur Wu,

Siru Ouyang, Zihan Wang,

Jiaxin Pei, Julian McAuley,

Yejin Choi, and Alex Pentland.

2026.

MemoryArena: Benchmarking Agent Memory in

Interdependent Multi-Session Agentic Tasks.

arXiv preprint arXiv:2602.16313.

https://arxiv.org/abs/2602.16313

Hsieh et al. (2024)

Cheng-Ping Hsieh, Simeng

Sun, Samuel Kriman, Shantanu Acharya,

Dima Rekesh, Fei Jia,

Yang Zhang, and Boris Ginsburg.

2024.

RULER: What’s the Real Context Size of Your

Long-Context Language Models?. In Conference on

Language Modeling.

arXiv:2404.06654

https://arxiv.org/abs/2404.06654

Huang (2026)

Juli Huang.

2026.

What Should an Agent Remember? Disentangling

Retention from Retrieval in Bounded-Memory Evaluation.

arXiv preprint arXiv:2610.00366.

doi:10.48550/arXiv.2610.00366

Jeong et al. (2024)

Soyeong Jeong, Jinheon

Baek, Sukmin Cho, Sung Ju Hwang, and

Jong C. Park. 2024.

Adaptive-RAG: Learning to Adapt

Retrieval-Augmented Large Language Models through Question Complexity. In

Proceedings of the 2024 Conference of the North

American Chapter of the Association for Computational Linguistics: Human

Language Technologies (Volume 1: Long Papers).

Association for Computational Linguistics,

7036–7050.

arXiv:2403.14403

doi:10.18653/v1/2024.naacl-long.389

Jiang et al. (2023)

Zhengbao Jiang, Frank Xu,

Luyu Gao, Zhiqing Sun,

Qian Liu, Jane Dwivedi-Yu,

Yiming Yang, Jamie Callan, and

Graham Neubig. 2023.

Active Retrieval Augmented Generation. In

Proceedings of the 2023 Conference on Empirical

Methods in Natural Language Processing. Association for

Computational Linguistics, 7969–7992.

arXiv:2305.06983

doi:10.18653/v1/2023.emnlp-main.495

Jimenez et al. (2024)

Carlos E. Jimenez, John

Yang, Alexander Wettig, Shunyu Yao,

Kexin Pei, Ofir Press, and

Karthik Narasimhan. 2024.

SWE-bench: Can Language Models Resolve Real-World

GitHub Issues?. In International Conference on

Learning Representations.

arXiv:2310.06770

https://proceedings.iclr.cc/paper_files/paper/2024/hash/edac78c3e300629acfe6cbe9ca88fb84-Abstract-Conference.html

Jiménez Gutiérrez et al. (2024)

Bernal Jiménez Gutiérrez,

Yiheng Shu, Yu Gu,

Michihiro Yasunaga, and Yu Su.

2024.

HippoRAG: Neurobiologically Inspired Long-Term

Memory for Large Language Models. In Advances in

Neural Information Processing Systems, Vol. 37.

arXiv:2405.14831

https://arxiv.org/abs/2405.14831

Lewis et al. (2020)

Patrick Lewis, Ethan

Perez, Aleksandra Piktus, Fabio Petroni,

Vladimir Karpukhin, Naman Goyal,

Heinrich Küttler, Mike Lewis,

Wen-tau Yih, Tim Rocktäschel,

Sebastian Riedel, and Douwe Kiela.

2020.

Retrieval-Augmented Generation for

Knowledge-Intensive NLP Tasks. In Advances in

Neural Information Processing Systems, Vol. 33.

arXiv:2005.11401

https://arxiv.org/abs/2005.11401

Li et al. (2026)

Minghao Li, Bangyan Li,

Zifan Wang, Yulong Li,

Hu Xu, Gan Zhang,

Jingtong Wu, and Wenqiang Xu.

2026.

FlowState: Execution State as Memory for

Long-Horizon LLM Agents.

arXiv preprint arXiv:2609.34565.

doi:10.48550/arXiv.2609.34565

Liu et al. (2026)

Hongjun Liu, Yifei Ming,

Shafiq Joty, and Chen Zhao.

2026.

Harnessing LLM Agents with Skill Programs.

arXiv preprint arXiv:2605.17734.

https://arxiv.org/abs/2605.17734

Liu et al. (2024)

Nelson F. Liu, Kevin Lin,

John Hewitt, Ashwin Paranjape,

Michele Bevilacqua, Fabio Petroni, and

Percy Liang. 2024.

Lost in the Middle: How Language Models Use Long

Contexts.

Transactions of the Association for

Computational Linguistics 12 (2024),

157–173.

arXiv:2307.03172

doi:10.1162/tacl_a_00638

Maharana et al. (2024)

Adyasha Maharana, Dong-Ho

Lee, Sergey Tulyakov, Mohit Bansal,

Francesco Barbieri, and Yuwei Fang.

2024.

Evaluating Very Long-Term Conversational Memory of

LLM Agents. In Proceedings of the 62nd Annual

Meeting of the Association for Computational Linguistics (Volume 1: Long

Papers). Association for Computational Linguistics,

Bangkok, Thailand, 13851–13870.

arXiv:2402.17753

doi:10.18653/v1/2024.acl-long.747

man-pages project (2026)

Linux man-pages project.

2026.

readahead(2): Initiate File Readahead into Page

Cache.

Official documentation, accessed 2026-10-19.

https://man7.org/linux/man-pages/man2/readahead.2.html

Omri et al. (2026)

Yasmine Omri, Ziyu Gan,

Zachary Broveak, Robin Geens,

Zexue He, Alex Pentland,

Marian Verhelst, Tsachy Weissman, and

Thierry Tambe. 2026.

Agent Memory: Characterization and System

Implications of Stateful Long-Horizon Workloads.

arXiv preprint arXiv:2606.06448.

doi:10.48550/arXiv.2606.06448

Packer et al. (2023)

Charles Packer, Sarah

Wooders, Kevin Lin, Vivian Fang,

Shishir G. Patil, Ion Stoica, and

Joseph E. Gonzalez. 2023.

MemGPT: Towards LLMs as Operating Systems.

arXiv preprint arXiv:2310.08560.

doi:10.48550/arXiv.2310.08560

Park et al. (2023)

Joon Sung Park, Joseph C.

O’Brien, Carrie J. Cai, Meredith Ringel

Morris, Percy Liang, and Michael S.

Bernstein. 2023.

Generative Agents: Interactive Simulacra of Human

Behavior. In Proceedings of the 36th Annual ACM

Symposium on User Interface Software and Technology.

Association for Computing Machinery,

1–22.

arXiv:2304.03442

doi:10.1145/3586183.3606763

Press et al. (2023)

Ofir Press, Muru Zhang,

Sewon Min, Ludwig Schmidt,

Noah A. Smith, and Mike Lewis.

2023.

Measuring and Narrowing the Compositionality Gap

in Language Models. In Findings of the

Association for Computational Linguistics: EMNLP 2023.

Association for Computational Linguistics,

5687–5711.

arXiv:2210.03350

doi:10.18653/v1/2023.findings-emnlp.378

Shi et al. (2023)

Weijia Shi, Sewon Min,

Michihiro Yasunaga, Minjoon Seo,

Rich James, Mike Lewis,

Luke Zettlemoyer, and Wen-tau Yih.

2023.

REPLUG: Retrieval-Augmented Black-Box Language

Models.

arXiv preprint arXiv:2301.12652.

doi:10.48550/arXiv.2301.12652

Shinn et al. (2023)

Noah Shinn, Federico

Cassano, Ashwin Gopinath, Karthik

Narasimhan, and Shunyu Yao.

2023.

Reflexion: language agents with verbal

reinforcement learning. In Advances in Neural

Information Processing Systems, Vol. 36.

Curran Associates, Inc., 8634–8652.

doi:10.52202/075280-0377

Sumers et al. (2023)

Theodore R. Sumers, Shunyu

Yao, Karthik Narasimhan, and Thomas L.

Griffiths. 2023.

Cognitive Architectures for Language Agents.

arXiv preprint arXiv:2309.02427.

doi:10.48550/arXiv.2309.02427

Trivedi et al. (2023)

Harsh Trivedi, Niranjan

Balasubramanian, Tushar Khot, and

Ashish Sabharwal. 2023.

Interleaving Retrieval with Chain-of-Thought

Reasoning for Knowledge-Intensive Multi-Step Questions. In

Proceedings of the 61st Annual Meeting of the

Association for Computational Linguistics (Volume 1: Long Papers).

Association for Computational Linguistics,

10014–10037.

arXiv:2212.10509

doi:10.18653/v1/2023.acl-long.557

Wang et al. (2026)

Wenhao Wang, Peizhi Niu,

Gongyi Zou, Xiyuan Yang,

Jingxing Wang, Haoting Shi,

Yaxin Du, Jingyi Chai,

Xianghe Pang, Shuo Tang,

Yanfeng Wang, and Siheng Chen.

2026.

MCP-Persona: Benchmarking LLM Agents on Real-World

Personal Applications via Environment Simulation.

arXiv preprint arXiv:2606.02470.

https://arxiv.org/abs/2606.02470

Wang et al. (2025)

Zora Zhiruo Wang, Jiayuan

Mao, Daniel Fried, and Graham Neubig.

2025.

Agent Workflow Memory. In

Proceedings of the 42nd International Conference on

Machine Learning (Proceedings of Machine Learning

Research, Vol. 267). PMLR,

63897–63911.

https://proceedings.mlr.press/v267/wang25bx.html

Xu et al. (2025)

Wujiang Xu, Zujie Liang,

Kai Mei, Hang Gao,

Juntao Tan, and Yongfeng Zhang.

2025.

A-Mem: Agentic Memory for LLM Agents. In

Advances in Neural Information Processing

Systems, Vol. 38.

arXiv:2502.12110

doi:10.52202/085713-0593

Yan et al. (2024)

Shi-Qi Yan, Jia-Chen Gu,

Yun Zhu, and Zhen-Hua Ling.

2024.

Corrective Retrieval Augmented Generation.

arXiv preprint arXiv:2401.15884.

doi:10.48550/arXiv.2401.15884

Yao et al. (2023)

Shunyu Yao, Jeffrey Zhao,

Dian Yu, Nan Du, Izhak

Shafran, Karthik Narasimhan, and Yuan

Cao. 2023.

ReAct: Synergizing Reasoning and Acting in

Language Models. In International Conference on

Learning Representations.

arXiv:2210.03629

https://arxiv.org/abs/2210.03629

Z.ai (2026)

Z.ai. 2026.

ZCode Documentation: Memory.

Official documentation, accessed 2026-10-19.

https://zcode.z.ai/cn/docs/memory

Zhang et al. (2026)

Kehao Zhang, Shangtong

Gui, Sheng Yang, Wei Chen, and

Yang Feng. 2026.

Learning to Remember: End-to-End Training of Memory

Agents for Long-Context Reasoning.

arXiv preprint arXiv:2602.18493.

doi:10.48550/arXiv.2602.18493

Zheng et al. (2024)

Longtao Zheng, Rundong

Wang, Xinrun Wang, and Bo An.

2024.

Synapse: Trajectory-as-Exemplar Prompting with

Memory for Computer Control. In International

Conference on Learning Representations.

https://arxiv.org/abs/2306.07863

Zhong et al. (2024)

Wanjun Zhong, Lianghong

Guo, Qiqi Gao, He Ye, and

Yanlin Wang. 2024.

MemoryBank: Enhancing Large Language Models with

Long-Term Memory. In Proceedings of the AAAI

Conference on Artificial Intelligence, Vol. 38.

Association for the Advancement of Artificial

Intelligence, 19724–19731.

arXiv:2305.10250

doi:10.1609/aaai.v38i17.29946

Zhou et al. (2026a)

Ran Zhou, Zehui Kong,

Fanyu Lin, Jiaheng Liu,

Zhen Zhang, and Yuxiang Ren.

2026a.

SPEM: Structure-Aware Procedural Memory for

Efficient Skill Use in LLM Agents.

arXiv preprint arXiv:2610.26995.

arXiv:2610.26995 [cs.AI]

doi:10.48550/arXiv.2610.26995

Zhou et al. (2026b)

Wei Zhou, Xuanhe Zhou,

Shaokun Han, Hongming Xu,

Guoliang Li, Zhiyu Li,

Feiyu Xiong, and Fan Wu.

2026b.

Are We Ready For An Agent-Native Memory System?

arXiv preprint arXiv:2606.24775.

doi:10.48550/arXiv.2606.24775

### S26 · A.1. Memory Representation and Updating

[原文定位](https://arxiv.org/html/2611.00779v1#A1.SS1)

At a stage or task write boundary, the maintenance input combines the sets of observed interactions H_{t}^{\mathrm{obs}} and tool results \mathcal{O}_{t}^{\mathrm{obs}} . Extraction organizes reusable facts or coherent task state into candidate entries:

(A1)

\mathcal{D}_{t}=H_{t}^{\mathrm{obs}}\cup\mathcal{O}_{t}^{\mathrm{obs}},\qquad\mathcal{P}_{t}=\operatorname{Extract}(\mathcal{D}_{t}).

Each candidate contains content c , memory layer \ell , and applicability \omega . Content can describe a confirmed constraint, environmental fact, completed step, or pending dependency. Applicability identifies the relevant object, project, and time range:

(A2)

m=(c,\ell,\omega),\qquad\ell\in\{\mathrm{G},\mathrm{W}\}.

General knowledge, user preferences, and cross-task conventions enter Global Memory. Project procedures, workspace conditions, and progress enter Workspace Memory. One-off requirements remain with the current task, while user preferences carry into later tasks that meet their applicability conditions. Global Memory connects content through topic and knowledge nodes; Workspace Memory links operational experience with current state.

Deduplication compares topic, factual object, and applicability within the assigned layer to locate an existing counterpart:

(A3)

j^{*}(m)=\operatorname{Match}(c,\omega,\mathcal{M}_{\ell,t}).

\operatorname{Match} returns the identifier of an existing counterpart, or \bot when no match exists. An unmatched candidate is inserted. Matching content retains its wording; new observations fill missing facts or replace changed state. Conflicts are resolved within their applicability scope: current explicit requirements override conflicting historical preferences, while entries valid under different conditions remain separate. Extraction, deduplication, and necessary updates form one maintenance step:

(A4)

\mathcal{M}_{\ell,t+1}=\operatorname{Upsert}(\mathcal{M}_{\ell,t},\mathcal{P}_{\ell,t}),\qquad\ell\in\{\mathrm{G},\mathrm{W}\}.

Here \mathcal{P}_{\ell,t} contains candidates assigned to layer \ell , and t retains the execution-step index used in the main text. Equation (A4) updates memory only at stage or task write boundaries; at other steps, \mathcal{M}_{\ell,t+1}=\mathcal{M}_{\ell,t} .

### S27 · A.2. Complete Scheduling Algorithms

[原文定位](https://arxiv.org/html/2611.00779v1#A1.SS2)

Algorithm A1 checks delivery conditions on a new query or before tool execution; successfully delivered Hooks do not fire again within that task. In the algorithm, fired contains successfully delivered Hook indices, and used contains the Hook indices corresponding to the packed memory content; used joins fired only after successful delivery, and both entry points share the latest set. Algorithm A2 predicts queries and prepares a cache in the background. An LLM matches actual queries to predicted memory needs, reusing valid results or retrieving normally otherwise. Observed writes refresh the visible directory, and background preparation uses the remaining task-wide budget. Both modes maintain observed memory at stage/task boundaries.

Algorithm A1 Hooks-based task execution.

1:

instruction q; memory M; memory-bound Hooks hooks

2:

task result y; updated memory M

3:

function DeliverHooks(event, state, action)

4:

matches \leftarrow UnfiredMatches(hooks, fired, event, state, action)

5:

(text, used) \leftarrow PackBoundEntries(matches, M)

6:

(state, sent) \leftarrow AppendContext(state, text)

7:

if sent then

8:

fired \leftarrow fired union used

9:

return state, text

10:

end if

11:

return state, empty

12:

end function

13:

(task, state) \leftarrow BeginTask(q)

14:

fired \leftarrow empty

15:

while task is active and execution budget remains do

16:

(state, _) \leftarrow DeliverHooks(QueryEvent(state), state, none)

17:

action \leftarrow MainAgent(state)

18:

(state, context) \leftarrow DeliverHooks(PreTool, state, action)

19:

if context is not empty then

20:

action \leftarrow MainAgent.Revise(state, action, context)

21:

end if

22:

observation \leftarrow ExecuteTaskStepOnce(action)

23:

state \leftarrow Advance(state, action, observation)

24:

if a stage or task write boundary is reached then

25:

(M, hooks) \leftarrow MaintainMemoriesAndHooks(M, hooks, state)

26:

end if

27:

end while

28:

CloseTask(task)

29:

return Result(state), M

Query and PreTool share task-local trigger marks; memory content is merged and deduplicated, then delivered within the common budget.

Algorithm A2 Foresight-based task execution.

1:

instruction q; memory M; retriever R; predictor F; budget K

2:

task result; updated memory M

3:

function Refill

4:

queries \leftarrow PredictNew(F, q, topics, Kremaining)

5:

Kremaining \leftarrow Kremaining - Count(queries)

6:

RetrieveAndCache(R, queries, C)

7:

end function

8:

(task, state, C) \leftarrow BeginTask(q); Kremaining \leftarrow K

9:

topics \leftarrow VisibleDirectory(M)

10:

StartBackground(Refill)

11:

while task is active and execution budget remains do

12:

action \leftarrow MainAgent(state)

13:

if action is a memory query (x, layers, n) then

14:

memories \leftarrow LLMMatchOrWait(C, x, layers, n)

15:

if memories are unavailable then

16:

memories \leftarrow R(x, layers, n; M)

17:

end if

18:

state \leftarrow Deliver(state, PackUsefulText(memories))

19:

else

20:

state \leftarrow Advance(state, action, Execute(action))

21:

if a stage or task write boundary is reached then

22:

M \leftarrow MaintainObserved(M, state, C)

23:

topics \leftarrow VisibleDirectory(M); WakeBackground(Refill)

24:

end if

25:

end if

26:

end while

27:

CloseTaskAndCache(task, C)

28:

return Result(state), M

Background preparation shares the task-wide budget; actual queries use matching cache results or normal retrieval.

### S28 · B.1. Experimental Details

[原文定位](https://arxiv.org/html/2611.00779v1#A2.SS1)

GPT-5.4-mini executes the main tasks, and Qwen3-8B handles memory management, retrieval, and prediction. The two benchmarks are executed and reported separately. Methods share visible inputs, task tools, and execution budgets, build independent memory stores, and follow the same task order. MemSidecar encodes queries and memory text with OpenAI text-embedding-3-small, retrieves at most six entries per query, and delivers at most 6,000 characters. Foresight uses a task-wide prediction budget of K=4 , a cache lifetime of 600 seconds, and a task lifetime of 3,600 seconds. Hooks uses predicates generated by the memory model; both modes share the delivery budget.

The current configuration primarily matches user-query content and context, or the name and arguments of a pending action. Each Hook delivers at most once per task: \mathcal{F}_{t} contains indices of successfully delivered Hooks and updates immediately after each successful delivery. Both entry points share its latest state to prevent redelivery. The set resets for a new task. Memory updates maintain Hook bindings.

Metrics follow Section 4.1: MemoryArena reports SR/PS for each task category, and MCP-Persona reports category-level checkpoint scores and Overall. Store counts outputs for memory maintenance and Hook predicate generation, Retrieve counts cumulative memory-delivery and prediction tokens, and Runtime measures end-to-end time for the full online workflow, all normalized per complete task. Memory ablations report MCP-Persona Overall, MemoryArena complete-task SR, and Store/Retrieve tokens; additional filtering costs enter Retrieve.

### S29 · B.2. Training ForesightAgent

[原文定位](https://arxiv.org/html/2611.00779v1#A2.SS2)

This experiment examines whether ForesightAgent can be improved through training. We compare untrained, SFT, and SFT+RL configurations to assess whether supervision and task-level rewards improve downstream task performance, alongside the associated Retrieve Token and Runtime costs. Training examples are constructed from MemoryArena task questions, using GPT-5.6-sol canonical answers as supervision. After training, we freeze ForesightAgent and evaluate it on MCP-Persona.

The untrained condition reuses the main-table Foresight configuration. SFT trains for 50 steps, learning demand queries from task instructions and visible topics. SFT+RL initializes from the SFT parameters and continues reinforcement learning for 50 steps, with +1 for a correct or successful complete task and 0 otherwise. Training uses a batch size of 32. Only ForesightAgent is trained; the main agent, memory maintenance, retriever, and cache rules remain fixed.

Table B1. ForesightAgent training comparison on MCP-Persona.

Condition

Overall (%) \uparrow

Retrieve (K) \downarrow

Time (s) \downarrow

Untrained

44.34

2.29

109.7

SFT

46.27

2.58

119.8

SFT+RL

49.17

2.82

113.7

Notes. Overall is the checkpoint score percentage. Retrieve Token and Runtime follow the main-table definitions; time is in seconds.

In Table B1, SFT raises Overall from 44.34% to 46.27%, an increase of 1.93 percentage points over the untrained condition. Further reinforcement learning reaches 49.17%, adding 2.90 points over SFT and 4.83 points over the untrained predictor. Retrieve Token is 2.58K for SFT and 2.82K for SFT+RL, increases of 0.30K and 0.53K over the baseline. Runtime increases by 10.1 and 4.0 seconds, respectively. These results support the feasibility of improving ForesightAgent through training, with higher downstream scores accompanied by additional online costs.

### S30 · B.3. Memory Filtering and Joint Scheduling

[原文定位](https://arxiv.org/html/2611.00779v1#A2.SS3)

This experiment asks whether Hooks and Foresight can be combined as complementary scheduling methods within the same task. Condition-based delivery and predicted queries cover memory needs in different ways. We compare joint scheduling with each standalone mode to assess whether combining them improves task quality and what additional Retrieve Token and Runtime it requires. Hooks+filtering provides an additional comparison that checks the applicability of Hook-matched entries without enabling Foresight.

We compare only Hooks, only Foresight, Hooks+filtering, and Hooks+Foresight joint delivery. Filtering checks the applicability of content selected for delivery. Joint delivery enables event-based delivery and predicted queries, merging and deduplicating the two streams within the shared budget.

Table B2. Single-mode, filtering, and joint-delivery comparison.

Condition

MCP-Persona

MemoryArena

Overall (%) \uparrow

Store (K) \downarrow

Retrieve (K) \downarrow

Time (s) \downarrow

SR (%) \uparrow

Store (K) \downarrow

Retrieve (K) \downarrow

Time (s) \downarrow

only Hooks

41.23

3.03

1.72

82.5

13.41

19.61

6.20

535

only Foresight

44.34

3.11

2.29

109.7

15.41

17.85

6.07

617

Hooks+filtering

42.13

3.03

1.65

91.6

14.12

19.61

5.74

585

Hooks+Foresight

46.13

3.18

2.48

122.3

16.12

21.14

7.29

653

Notes. Single-mode results follow Tables 1–2. MCP-Persona reports the Overall checkpoint score, and MemoryArena reports complete-task SR. Store, Retrieve, and time are per complete task.

Table B3. Scheduling with a shared backend.

Method

MCP-Persona

MemoryArena

Overall (%) \uparrow

Retrieve (K) \downarrow

Time (s) \downarrow

SR (%) \uparrow

Retrieve (K) \downarrow

Time (s) \downarrow

Mem0

35.70

2.65

148.6

10.27

6.87

747

DSH

39.16

2.91

136.8

12.55

8.13

703

Hooks

41.23

1.72

82.5

13.41

6.20

535

Foresight

44.34

2.29

109.7

15.41

6.07

617

Notes. MCP-Persona reports Overall; MemoryArena reports SR. Tokens and time are per task.

On MCP-Persona, Hooks+filtering gains 0.90 percentage points over only Hooks, reduces Retrieve Token by 0.07K, and adds 9.1 seconds of Runtime. Filtering trades additional time for more selective delivery and a higher score. Joint scheduling reaches 46.13% Overall, exceeding only Foresight by 1.80 points while adding 0.19K Retrieve Token and 12.6 seconds. Joint scheduling improves task scores and increases preparation and delivery costs.

On MemoryArena, Hooks+filtering gains 0.71 percentage points over only Hooks, reduces Retrieve Token by 0.46K, and adds 50 seconds of Runtime. Joint scheduling reaches 16.12% SR, exceeding only Foresight by 0.71 points while adding 3.29K Store tokens, 1.22K Retrieve Token, and 36 seconds. Joint delivery increases success rate and incurs additional memory maintenance, preparation, and delivery costs.

### S31 · B.4. Scheduling with a Shared Backend

[原文定位](https://arxiv.org/html/2611.00779v1#A2.SS4)

With the memory backend fixed, we examine the efficiency of the scheduling policies through Retrieve Token and Runtime, alongside task scores. The four methods share the same Global Memory/Workspace Memory backend and experimental settings, retaining only their respective access and scheduling policies. Hooks and untrained Foresight reuse the main-table configurations and results.

With the memory backend held fixed, both MemSidecar modes use fewer Retrieve tokens and less time than Mem0 and DSH while achieving higher task scores, supporting the efficiency benefits of the scheduling policies themselves. Hooks has the shortest runtime and Foresight the highest quality on both datasets. Relative to DSH, Foresight gains 5.18 percentage points on MCP-Persona and 2.85 points on MemoryArena.
