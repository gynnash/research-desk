---
schema_version: 1
kind: original_snapshot
title: 'TrawMem: Reframing Agent Memory as Task-Oriented Role-Adaptive Workspaces'
source_id: paper-5c3e42e3-158e-4dcb-8efc-773aa14b025e
source: arXiv
authors:
- Zhang, Mingyu
- Li, Zixu
- Fu, Zhiheng
- Chen, Zhiwei
- Bi, Jinhe
- Hu, Yupeng
published_at: '2026-10-27'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2610.36918v1
captured_at: '2026-11-30T09:44:15.045789+00:00'
content_sha256: 88bed3bc79220d9fdf1d8a06f006646154a464c59a915f80f5316a17823c0754
coverage: full_text
research_coverage: full_text
---

# TrawMem: Reframing Agent Memory as Task-Oriented Role-Adaptive Workspaces

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2610.36918v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2610.36918v1)；响应 SHA-256：`ad8e17c92ba57d28788343f9ff4f74952232a2e4c11be9651b6e64445ea57ccb`；抓取时间：2026-11-30T09:43:48.755104+00:00。
- [text/html](https://arxiv.org/html/2610.36918v1)；响应 SHA-256：`380c994855ef0c198eae834c224603862b0af9c0c97db711e91c3a4542d824c4`；抓取时间：2026-11-30T09:44:00.557068+00:00。

## 抽取正文

### S1 · Abstract

[原文定位](https://arxiv.org/html/2610.36918v1#abstract1)

Large language model (LLM) agents rely on memory systems to leverage long-term interactions, yet existing systems typically retrieve memories based on their relevance to the current query and use them as contextual evidence. However, relevance alone does not characterize how a memory contributes to task solving: the same memory may serve different roles across tasks, such as directly supporting the answer or linking to complementary memories with weaker semantic relevance but necessary information. We therefore reframe agent memory systems as Task-Oriented Role-Adaptive Workspaces, where memories are selected and organized by their task-oriented roles and relations. Based on this view, we propose TrawMem, which organizes interaction histories into local threads and constructs task-oriented workspaces by assigning roles and jointly selecting complementary memories. Experiments on LoCoMo and MemGallery with four open- and closed-source backbones show consistent improvements over representative memory systems, with macro-F1 gains of 2.23–3.14 points. On LoCoMo, TrawMem improves the LLM-Judge score over SimpleMem by 4.07 and 4.31 percentage points on Qwen3.5-9B and DeepSeek-V4-Flash, respectively, while requiring approximately 12.8% and 5.1% fewer context tokens, respectively.

††footnotetext: † Project Leader: Zixu Li. Corresponding Author: Yupeng Hu.

Figure 1: Our observation and reframing of agent memory usage.

(a) Memory Unit A directly supports Task A, while for Task B it serves as a bridge to memory unit B that may have weaker semantic relevance.

(b) Existing memory systems typically retrieve relevant memories as context, whereas TrawMem constructs a task-oriented workspace by jointly selecting memory units and organizing their relations according to their roles.

### S2 · 1 Introduction

[原文定位](https://arxiv.org/html/2610.36918v1#S1)

In recent years, agents have been widely applied to long-horizon multi-turn dialogue, personalized assistants, and continuous task (Packer et al., 2023; Park et al., 2023; Zhong et al., 2024; Kang et al., 2025). These tasks require agent systems to maintain conversational memory across evolving interactions to understand user needs and complete subsequent tasks.

However, growing interaction histories make limited context windows a key bottleneck for long-horizon tasks (Packer et al., 2023). Although larger context windows (Chen et al., 2023; Chen et al., 2024; Ding et al., 2024) can accommodate more history, information in less salient positions remains prone to being overlooked (Liu et al., 2024). Reprocessing full history for each query also incurs substantial inference overhead (Fang et al., 2026).

Agent memory systems have therefore emerged to store information outside the current context and retrieve relevant memories for new queries, mitigating information loss from growing interaction histories.

Existing work (Du et al., 2025; Zhang et al., 2025a) advances memory construction, maintenance, and retrieval. For example, Mem0 (Chhikara et al., 2025) integrates long-term memory (LTM), A-MEM (Xu et al., 2026a) organizes related information through memory links, while LightMem (Fang et al., 2026) and SimpleMem (Liu et al., 2026) improve efficiency through offline memory maintenance, and memory compression with dynamic retrieval planning, respectively.

Despite these advances, existing agent memory systems typically select memories by their direct relevance to the query and use them as context for task solving. This focuses on whether a memory is relevant to the task, while overlooking the role it plays in solving it.

Indeed, a memory’s importance depends not only on its semantic relevance but also on its task-oriented role. As shown in Fig. 1(a), memory unit A is highly relevant to both Task A and Task B, but serves different roles. For Task A, it directly supports the answer; for Task B, it primarily connects to other memories, such as unit B. By recognizing this role, we can identify complementary memories such as B, whose semantic relevance to Task B may be weaker and thus be overlooked by existing methods. This motivates identifying the roles of memories for a given task and organize memories that jointly support task solving. Rather than viewing memory as a collection of records awaiting retrieval, we therefore reframe it as a workspace temporarily formed for the current task, where the system can construct effective combinations of information according to distinct roles and relations of memories in the current task.

From this perspective, we propose Task-Oriented Role-Adaptive Workspaces (TrawMem), which reframes agent memory usage around task-oriented roles and relations. As shown in Fig. 1(b), conventional memory systems typically use retrieved relevant memories as context, whereas TrawMem selects and organizes memories into a task-oriented workspace. In this view, the same memory may serve different roles depending on the task and its relations with other memories, shifting the focus of agent memory from finding relevant memories to organizing memories according to how they support task solving.

To achieve this goal, TrawMem organizes memory usage into two stages. The first organizes continuous interaction histories into local threads and establishes relations between them. The second constructs a workspace for each task by retrieving candidate memories from relevant thread neighborhoods and selecting them according to their task-oriented roles. Section 4 details this process.

Contributions.

This work shows that the same memory may serve different roles across tasks, and reframe agent memory usage as Task-Oriented Role-Adaptive Workspaces. Based on this view, we propose TrawMem to select and organize memories according to their task-oriented roles, and validate its effectiveness through systematic evaluation.

Performance.

On long-horizon interaction memory benchmarks, LoCoMo and MemGallery, we compare TrawMem with representative memory systems across four open- and closed-source backbones. Under the same backbone, TrawMem improves the macro-average J score (LLM-Judge) by 2.19–6.34 and 0.52–4.82 percentage points on LoCoMo and MemGallery, with mean gains of +3.71 and +2.94 , respectively. We further evaluate the effects of each components through ablations, sensitivity analyses, and case studies.

### S3 · 2 Related Work

[原文定位](https://arxiv.org/html/2610.36918v1#S2)

Memory for LLM Agents. Existing LLM agent memory systems store and retrieve interaction histories through memory streams, controllers, and hierarchical structures (Wang et al., 2025; Park et al., 2023). Recent work has further improved memory compactness, update efficiency, and organization through compression and consolidation (Fang et al., 2026; Liu et al., 2026), information extraction and evolving linked memory notes (Chhikara et al., 2025; Xu et al., 2026a), and temporal, hierarchical, and multi-type representations (Rasmussen et al., 2025; Zhang et al., 2026a; Kang et al., 2025; Li et al., 2025a). Retrieval of such memories likewise benefits from composed image search, e.g., noise-robust and anchor-based composition (Li et al., 2026a; Fu et al., 2026; Li et al., 2026b), fine-grained and invariance-aware composition (Li et al., 2025b; Chen et al., 2026), entity-relation binding and focus-shift revision (Chen et al., 2025; Li et al., 2025c), and progressive and dual-path composition (Li et al., 2026c; Zhang et al., 2026b). However, these methods typically treat memories as independent units or rely on coarse-grained relevance. They rarely model how a memory serves different roles across tasks, or treat complementary memory selection as a central retrieval problem. Long interaction histories from agent-based social simulation raise similar organization demands (Zhang et al., 2025b; Song et al., 2026; Zhang et al., 2026c). TrawMem instead assigns task-oriented roles to candidate memories and selects memories to form a task-oriented workspace.

Retrieval-Augmented Generation. Retrieval-Augmented Generation (RAG) enhances language models by retrieving relevant content from external knowledge sources (Lewis et al., 2020). Beyond standard similarity-based retrieval, subsequent work has explored query planning, query rewriting, iterative retrieval, and compositional query reformulation (Weston and Sukhbaatar, 2023; Creswell et al., 2022; Jiang et al., 2024; Li et al., 2026d; Hu et al., 2026; Li et al., 2026e). GraphRAG (Zhao et al., 2025), LightRAG (Guo et al., 2025), and YouTu (Dong et al., 2026) leverage entity and relation structures to support multi-hop retrieval, while efficient nearest-neighbor indexing and cross-modal benchmarks extend retrieval to scalable and multimodal settings (Yang et al., 2026; Zhang et al., 2026d; Li et al., 2026f). However, existing RAG methods typically rely on a preconstructed knowledge base, making them less suited to preserving event continuity and distinguishing different memory roles in continuous dialogue. TrawMem instead organizes interactions into local threads and constructs a task-oriented workspace through role assignment and coverage-based selection. Related work also explores trajectory-based agent learning (Bi et al., 2026a; Aniri et al., 2026a), LLM-agent social simulation (Zhang et al., 2026e; Bi et al., 2026b), multimodal-agent adaptation and evaluation (Bi et al., 2026c; Zhang et al., 2026f), LLM reasoning (Zhang et al., 2026g; Li et al., 2026g; Zhang et al., 2026h; Zheng et al., 2026), and intrinsic data selection (Bi et al., 2025a; Aniri et al., 2026b; Bi et al., 2025b), complementing our focus on task-oriented persistent memory.

### S4 · 3 Preliminary

[原文定位](https://arxiv.org/html/2610.36918v1#S3)

Agent Memory Systems.

Agent memory systems preserve reusable information beyond the current context and retrieve relevant content when new queries arrive, thereby providing the answering model with the memory required for long-horizon interaction. In general, these systems organize continuously arriving interaction records into memory units that can be stored and retrieved. Different methods may define their memory granularity in terms of raw turns, summaries, facts, or events, and organize these units using vectors, graphs, or hierarchical structures. When answering a query, the system selects content from the memory bank that is relevant to the current task and provides it to the answering model.

Problem Formulation.

Given the temporally ordered interaction history

\mathcal{D}=\langle u_{1},\ldots,u_{T}\rangle and a query q , a memory augmented question answering system first constructs reusable memory representations from the interaction history. It then retrieves information relevant to the current question based on the query and generates an answer accordingly. Formally,

\mathcal{M}=\operatorname{BuildMemory}(\mathcal{D}),\qquad\mathcal{C}q=\operatorname{Retrieve}(q,\mathcal{M}),\qquad y_{q}=A_{\theta}(q,\mathcal{C}_{q}),

(1)

where \mathcal{M} denotes the memory representation constructed from histories, \mathcal{C}q denotes relevant context retrieved for query q , and A_{\theta} denotes the answering model. Our method will be introduced in Section 4.

Figure 2: Overall architecture of TrawMem. Stage 1 organizes the interaction history into threads and constructs a thread graph. Stage 2 locates the thread neighborhood relevant to the current task, selects and organizes memory units according to the task requirements, and constructs a task-oriented workspace.

### S5 · 4 Methodology

[原文定位](https://arxiv.org/html/2610.36918v1#S4)

Based on above insights, we reframe agent memory as Task-Oriented Role-Adaptive Workspaces and propose TrawMem. As shown in Fig. 3, TrawMem consists of two stages. The first organizes raw interaction histories into local threads and establishes relations among them. The second identifies relevant thread neighborhoods for a given task, assigns task-oriented roles to candidate memories, and selects them to form a task-oriented workspace. The two stages are detailed in Sections 4.1 and 4.2, respectively.

### S6 · 4.1 From Memory to Local Threads

[原文定位](https://arxiv.org/html/2610.36918v1#S4.SS1)

We first treat each record in the raw interaction history as a basic memory unit and organize records associated with the same event into a local thread. Specifically, given the interaction history \mathcal{D}=\langle u_{1},\ldots,u_{T}\rangle , where u_{i} denotes a memory unit, the j -th thread consists of the contiguous records \langle u_{s_{j}},\ldots,u_{e_{j}}\rangle . We use a large language model (LLM) to generate a concise summary a_{j} of this segment, yielding the local thread T_{j} :

T_{j}=(a_{j},L_{j}),\qquad L_{j}=\langle u_{s_{j}},u_{s_{j}+1},\ldots,u_{e_{j}}\rangle,

(2)

where the sequence \mathbf{L}_{j} preserves the detailed content, contextual order, provenance, and temporal information, while a_{j} serves as the thread head and retrieval entry point. We encode a_{j} as the thread vector \mathbf{h}_{j} and each memory unit as a unit vector \mathbf{e}_{v} , used to locate threads and match individual memories, respectively.

Furthermore, because information distributed across different threads may need to be used jointly, we connect threads that are adjacent in source order as well as those that are semantically close. This yields the thread graph \mathbf{G}_{H} .

The overall memory organization process is illustrated in Fig. 3. We represent the entire memory bank \mathcal{M} as follows:

\mathcal{M}=\left(\{T_{j}\}_{j=1}^{J},\mathbf{G}_{H}\right),

(3)

where J denotes the number of constructed threads. These connections allow the system to start from the retrieved threads and further access neighboring threads.

### S7 · 4.2 From Thread Neighborhoods to Workspaces

[原文定位](https://arxiv.org/html/2610.36918v1#S4.SS2)

Given a task q , the system first identifies relevant threads in the thread graph and expands a bounded neighborhood along existing connections. It then assigns task-oriented roles to candidate memories within this neighborhood and selects them to form a task-oriented workspace.

The above process is described in detail below.

### S8 · 4.2.1 Localizing the Task Context

[原文定位](https://arxiv.org/html/2610.36918v1#S4.SS2.SSS1)

Figure 3: TrawMem’s memory organization. Raw interactions are grouped into local threads, each consisting of a thread head and an ordered sequence of memory units. Related thread heads form a thread graph; solid arrows denote within-thread order and thread-level relations, while dashed arrows denote induced unit-level connectivity.

We encode q as \mathbf{z}_{q}=E_{Q}(q) and compute each thread’s initial score as r_{q}^{0}(T_{j})=\left(1+d_{\mathrm{idx}}(\mathbf{z}_{q},\mathbf{h}_{j})\right)^{-1} , where T_{j} and \mathbf{h}_{j} denote a local thread and its vector. Starting from the highest-scoring threads, we propagate scores through \mathbf{G}_{H} . If T_{k} is reached from T_{j} ,

\widetilde{r}_{q}(T_{k})=\gamma r_{q}(T_{j})+(1-\gamma)w_{H}(T_{j},T_{k}),

(4)

where w_{H}(T_{j},T_{k}) is the inter-thread connection weight. Subject to hop-count and neighborhood-size limits, the initial threads and their high-scoring neighbors form the task-relevant neighborhood \mathcal{H}_{q} ;

We then collect the memory units in \mathcal{H}_{q} into \mathcal{U}_{q}=\bigcup_{T_{j}\in\mathcal{H}_{q}}L_{j} and compute their direct task matching score as \alpha_{q}(v)=\frac{1+\cos(\mathbf{z}_{q},\mathbf{e}_{v})}{2} for v\in\mathcal{U}_{q} . Subsequent role assignment and workspace construction are restricted to candidate set \mathcal{U}_{q} .

### S9 · 4.2.2 Task-Oriented Role Assignment

[原文定位](https://arxiv.org/html/2610.36918v1#S4.SS2.SSS2)

Within \mathcal{U}_{q} , the same memory may serve different roles for different tasks. For a task query q , let \bm{\delta}_{q} denote the demand of current task for different roles, and let \bm{\rho}_{q}(v) denote soft weights assigned to different roles for v under task q . We define them as follows:

\bm{\delta}_{q}={A\mathbf{x}_{q}}\ /\ {\mathbf{1}^{\top}A\mathbf{x}_{q}},\qquad\bm{\rho}_{q}(v)=\operatorname{softmax}\left({M(\bm{\delta}_{q})\mathbf{f}_{q}(v)}\ /\ {T_{R}}\right),\qquad\phi_{q}(v)=\bm{\delta}_{q}^{\top}\bm{\rho}_{q}(v),

(5)

where \mathbf{x}_{q}=(1,z_{\mathrm{temp}},z_{\mathrm{rel}},z_{\mathrm{len}})^{\top} captures observable task demands, and \mathbf{f}_{q}(v) describes relational features of v within thread neighborhoods. Matrices A\in\mathbb{R}^{|\mathcal{R}|\times d_{x}} and M(\bm{\delta}_{q})\in\mathbb{R}^{|\mathcal{R}|\times d_{f}} map task demands to roles and score units under demands, respectively. Thus, \phi_{q}(v) measures role adaptability of v for q .

### S10 · 4.2.3 Role-Guided Workspace Assembly

[原文定位](https://arxiv.org/html/2610.36918v1#S4.SS2.SSS3)

After obtaining role adaptability scores, we select a complementary subset of \mathcal{U}_{q} and organize it into a workspace. We connect each candidate unit to its thread head, connect adjacent units within each thread, and retain existing inter-thread edges to form a local graph G_{q} . Let d_{q}(T_{j},v) be the shortest path cost from thread head T_{j} to unit v . Combining the distance, query affinity \alpha_{q}(v) , and role adaptability \phi_{q}(v) gives as follows,

C_{q}(T_{j},v)=d_{q}(T_{j},v)+\lambda_{m}\bigl[1-\alpha_{q}(v)\bigr]+\lambda_{r}\bigl[1-\phi_{q}(v)\bigr],

(6)

where \lambda_{m},\lambda_{r}\geq 0 control the relative contributions of the two terms. A lower C_{q}(T_{j},v) indicates greater accessibility and better task-role compatibility.

Let B be the memory-unit budget, which limits the current query to selecting at most B_{q} memory units. We use the effective budget B_{q}=\max\{1,\min(B,|\mathcal{U}_{q}|)\} and per-unit activation cap \kappa_{q}=1/B_{q} , where \kappa_{q} limits the maximum weight that a single memory unit can receive during the activation stage.

For each candidate unit v , we aggregate the priority contributed by all relevant threads, as follows,

w_{q}(v)=\min\left\{\kappa_{q},\,\sum_{T_{j}\in\mathcal{H}_{q}}\widetilde{r}_{q}(T_{j})\exp\left(-\frac{C_{q}(T_{j},v)}{\tau}\right)\right\},\qquad\pi_{q}(v)=\frac{w_{q}(v)}{\sum_{u\in\mathcal{U}_{q}}w_{q}(u)},

(7)

where w_{q}(v) denotes the priority of unit v for the current task, \tau is a temperature parameter. When the denominator is positive, \pi_{q} is a normalized priority distribution over \mathcal{U}_{q} .

Furthermore, for the candidate memory bank \mathcal{U}_{q} , we do not retain all of its units. Instead, according to the distribution \pi_{q} , we prioritize coverage of information with greater value. Specifically, for any pair of candidate memory units u,v\in\mathcal{U}_{q} , let K_{q}(u,v)\in[0,1] denote the degree to which selecting u supports the information represented by v , with K_{q}(v,v)=1 . We define the score of a selected memory subset S as follows:

J_{q}(S)={}\mathbb{E}_{v\sim\pi_{q}}\left[\max_{u\in S}K_{q}(u,v)\right]+\mathbb{E}_{r\sim\bm{\delta}_{q}}\left[\max_{u\in S}\rho_{q,r}(u)\right]+\sum_{u\in S}\alpha_{q}(u)+D_{q}(S),

(8)

where \bm{\delta}_{q} denotes the role demand distribution, and

D_{q}(S)=\sum_{T_{j}\in\mathcal{H}_{q}}\mathbf{1}\!\left[S\cap L_{j}\neq\varnothing\right]\sum_{v\in L_{j}\cap\mathcal{U}_{q}}\pi_{q}(v) , denotes the total weight of candidate units in the threads associated with the selected memory subset S . All four components of this objective exhibit diminishing marginal returns. Therefore, J_{q} is a monotone submodular function.

Then, starting from the empty set S_{0}=\varnothing , we iteratively add, for at most B_{q} selection steps, the memory unit that yields the largest marginal gain. Let S_{t} denote the memory set after t selections. We compute

u_{t}=\operatorname*{arg\,max}_{u\in\mathcal{U}_{q}\setminus S_{t}}\Delta J_{q}(u\mid S_{t}),\ \Delta J_{q}(u\mid S_{t})=J_{q}(S_{t}\cup\{u\})-J_{q}(S_{t}),\ S_{t+1}=S_{t}\cup\{u_{t}\}.

(9)

The process stops when the coverage threshold is reached or |S_{t}|=B_{q} . If all B_{q} steps are completed, the selected set satisfies the 1-1/e approximation guarantee. Accordingly, at each step, we add the memory unit that most effectively complements the current set, rather than simply selecting the individual unit with the highest weight. Let t^{\star} denote the stopping index. The final workspace is \mathcal{W}_{q}=\operatorname{Assemble}\left(S_{t^{\star}},\{T_{j}:S_{t^{\star}}\cap L_{j}\neq\varnothing\}\right) , where \operatorname{Assemble}(\cdot) preserves the selected units’ original content, associated thread heads, and within-thread order. We then provide \mathcal{W}_{q} with q to the answer model.

### S11 · 5 Experiments

[原文定位](https://arxiv.org/html/2610.36918v1#S5)

Experimental Setup. We process each conversation in chronological order and complete the corresponding memory construction before answering a query. For memory units and queries that require vector representations, we consistently use Qwen3-Embedding-0.6B (Zhang et al., 2025c) for encoding. We conduct experiments with four answer model backbones: Qwen3.5-9B, Qwen3.8-27B, DeepSeek-V4-Flash (Xu et al., 2026b), and GPT-5.6-Luna. For evaluation, LLM-Judge uses the same backbone as answer generation.

Table 1: Macro-averaged LoCoMo results over four question types

(Multi-hop, Temporal, Open-domain, and Single-hop). F1, B-1 (BLEU-1), and

J (LLM-Judge) are reported, where higher values are better. Darker blue

shading indicates higher scores. Bold and underlined values denote the best

and second-best results, respectively, in each metric column.

Backbone

Method

Multi-hop

Temporal

Open-domain

Single-hop

Average

F1

B-1

F1

B-1

F1

B-1

F1

B-1

F1

B-1

J

Qwen3.5

9B

LoCoMo

19.90

21.69

44.91

39.14

20.41

17.77

41.90

39.35

31.78

29.49

54.38

Naive RAG

17.69

19.42

54.22

46.13

20.14

17.50

46.28

42.68

34.58

31.43

55.23

A-MEM

17.99

18.34

56.28

48.38

19.23

15.67

44.40

41.02

34.48

30.85

57.22

Mem0

14.64

19.59

50.74

47.84

21.39

18.00

46.03

42.86

33.20

32.07

58.67

LightMem

18.51

21.76

57.22

48.34

21.87

18.03

47.38

43.07

36.25

32.80

59.96

SimpleMem

21.75

20.68

57.54

47.65

20.36

19.57

47.98

44.27

36.91

33.04

59.19

Ours

23.36

25.98

60.59

52.78

22.34

20.69

50.27

47.53

39.14

36.75

63.26

Qwen3.8

27B

LoCoMo

41.80

32.46

50.70

44.47

26.99

23.07

51.91

47.55

42.85

36.89

53.66

Naive RAG

40.08

30.63

61.87

53.14

28.07

24.27

56.66

51.36

46.67

39.85

59.67

A-MEM

37.96

28.62

61.81

52.66

28.14

23.80

57.48

51.86

46.35

39.24

59.42

Mem0

37.52

35.71

53.56

47.64

24.45

25.05

54.76

48.84

42.57

39.31

59.80

LightMem

43.30

36.20

62.76

53.21

28.40

25.34

57.43

52.59

47.97

41.84

60.14

SimpleMem

44.56

36.45

62.43

54.32

28.09

24.31

57.26

53.33

48.09

42.10

60.76

Ours

46.70

37.51

65.94

60.49

30.90

26.43

61.38

55.17

51.23

44.90

62.95

DeepSeek

V4-Flash

LoCoMo

40.10

33.02

45.34

37.86

21.15

19.42

47.98

43.65

38.64

33.49

56.09

Naive RAG

39.34

30.69

55.61

45.45

21.70

18.41

53.15

47.28

42.45

35.46

61.44

A-MEM

38.24

30.29

59.11

44.29

25.28

22.84

55.32

48.43

44.49

36.46

55.32

Mem0

38.68

31.19

54.14

57.72

21.95

20.05

54.28

48.09

42.26

39.26

64.75

LightMem

42.71

34.48

60.66

57.61

24.99

21.18

57.23

52.60

46.40

41.47

65.54

SimpleMem

42.78

35.81

60.45

57.76

25.88

22.11

57.42

51.66

46.63

41.84

64.25

Ours

43.89

37.68

63.51

60.21

28.29

29.16

62.73

55.73

49.61

45.70

68.56

GPT-5.6

Luna

LoCoMo

36.06

28.97

47.03

38.38

20.13

19.65

48.45

43.37

37.92

32.59

60.31

Naive RAG

35.64

27.80

61.39

51.96

21.80

19.86

51.19

45.25

42.51

36.22

65.03

A-MEM

35.74

26.36

64.66

54.08

20.32

19.46

54.18

48.15

43.73

37.01

65.67

Mem0

37.55

29.68

63.38

54.98

23.31

16.63

48.69

42.37

43.23

35.92

64.40

LightMem

38.64

32.79

65.14

56.05

23.63

20.82

54.73

48.61

45.54

39.57

67.98

SimpleMem

38.53

32.17

65.31

55.56

24.21

21.50

54.35

48.35

45.60

39.40

68.18

Ours

41.93

33.70

69.12

60.63

28.47

24.17

55.13

49.05

48.66

41.89

74.52

Evaluation Protocol.

We evaluate system performance on long-horizon dialogue memory using LoCoMo (Maharana et al., 2024) and MemGallery (Bei et al., 2026), and report three metrics: F1, BLEU-1, and LLM-Judge. LoCoMo assesses a model’s ability to handle dependencies in long-horizon dialogues. Its dialogues typically contain 200–400 turns and involve complex temporal dynamics and interleaved topics. The evaluation set is divided into 4 categories: Multi-hop, Temporal, Open-domain, and Single-hop. MemGallery covers 9 question categories: AR, CD, FR, KR, MR, TR, TTL, VR, and VS.

### S12 · 5.1.1 Results on LoCoMo.

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS1.SSS1)

Table 1 reports results on four question types: Multi-hop, Temporal, Open-domain, and Single-hop, which differ in the scope and organization of required memory. Single-hop typically relies on a few directly relevant memories, whereas Multi-hop integrates information across interactions. Temporal additionally requires locating events and their temporal relations, while Open-domain focuses on relevant facts and context.

Table 2: Macro-averaged MemGallery results for four answer

backbones. F1, B-1 (BLEU-1), and J (LLM-Judge) are reported, where

higher values are better. Darker red shading indicates higher scores. Bold

and underlined values denote the best and second-best results, respectively,

within each backbone and metric column.

Backbone

Method

F1

B-1

J

Qwen3.5

9B

Naive RAG

31.49

21.58

47.92

A-MEM

34.18

22.83

45.34

Mem0

35.49

28.43

48.54

LightMem

35.14

29.94

48.03

SimpleMem

35.32

28.44

48.08

Ours

37.17

32.03

49.06

Qwen3.8

27B

Naive RAG

35.47

24.95

44.11

A-MEM

36.92

25.85

45.19

Mem0

34.13

25.79

45.95

LightMem

40.19

28.08

46.10

SimpleMem

41.52

28.17

46.07

Ours

41.82

31.13

50.92

DeepSeek-V4-

Flash

Naive RAG

35.44

23.96

54.80

A-MEM

36.32

25.32

55.87

Mem0

36.34

27.98

63.23

LightMem

37.12

27.44

63.74

SimpleMem

38.87

27.49

63.22

Ours

44.32

29.34

67.23

GPT-5.6-

Luna

Naive RAG

33.45

23.56

58.32

A-MEM

37.08

26.34

59.23

Mem0

39.27

25.97

60.46

LightMem

39.83

26.32

61.81

SimpleMem

39.27

26.01

61.32

Ours

42.09

28.45

64.74

Across all four backbones, TrawMem achieves the highest Average F1, B-1, and J scores. On Qwen3.5-9B, TrawMem achieves 39.14/36.75/63.26 , improving over the second-best baseline by 2.23 , 3.71 , and 3.30 points, respectively. On GPT-5.6-Luna, the corresponding scores are 48.66/41.89/74.52 , with gains of 3.06 , 2.32 , and 6.34 points. The remaining two backbones show the same trend.

The improvement is particularly pronounced on Temporal. B-1 reaches 52.78 on Qwen3.5-9B and 60.49 on Qwen3.8-27B, exceeding the second-best baselines by 4.40 and 6.17 points, respectively. This suggests that TrawMem better organizes dispersed temporal information for temporal reasoning.

### S13 · 5.1.2 Results on MemGallery

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS1.SSS2)

Table 2 summarizes the average results across the nine question types. Compared with the four question types in LoCoMo, MemGallery covers a broader range of question types and exhibits greater diversity in semantic granularity and reasoning depth, imposing higher demands on a method’s ability to organize and select memories across question types. TrawMem achieves the highest Average F1, B-1, and J scores across all four backbone models. Relative to the second-best baseline for each backbone, its F1, B-1, and J scores are higher by 0.30 – 5.45 , 1.36 – 2.96 , and 0.52 – 4.82 percentage points, respectively. These results indicate that, on MemGallery, which involves more diverse question types and more complex reasoning requirements, TrawMem can still organize complementary memories according to the current query and maintain a consistent performance advantage across different answer models.

### S14 · 5.2 Ablation Study

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS2)

Figure 4: Ablation results on LoCoMo. The metric is the LLM-Judge score J , and the y-axis shows the change relative to Full, \Delta J=J_{\mathrm{variant}}-J_{\mathrm{Full}} . Thus, \Delta J<0 indicates a performance decrease, and a larger |\Delta J| indicates more severe degradation.

Figure 5: Ablation results on MemGallery. The LLM-Judge score J is displayed above each cell, and \Delta J=J_{\mathrm{variant}}-J_{\mathrm{Full}} . Color intensity represents the magnitude of the performance decrease, with darker colors indicating larger decreases.

To examine the contributions of the six core components of TrawMem, we ablate event thread construction (Fixed Seg.), inter-thread semantic connections (No Cross-Edge), neighborhood expansion (Seed-only), task-oriented roles (No Role Cond.), structured coverage (Identity K), and multi-thread selection (No Multi-thread). Note that No Cross-Edge removes cross-thread connections and thus limits candidate expansion, whereas No Multi-thread retains these connections but removes cross-thread support and thread coverage.

Figures 4 and 5 present the ablation results on the two datasets. We draw the following conclusions.

1) All six components contribute to the overall performance. The variants consistently underperform the full model across both datasets and four backbones. In particular, both Fixed Seg. and Seed-only cause performance drops, with Fixed Seg. generally showing a larger degradation. This confirms the contributions of thread construction and neighborhood expansion, and that direct seed retrieval alone cannot replace structural expansion.

2) Inter-thread structure and multi-thread combination are critical for workspace construction. No Multi-thread produces the largest performance drop, with \lvert\Delta J\rvert of 1.86 – 2.62 on LoCoMo and 1.91 – 3.13 on MemGallery. No Cross-Edge also causes substantial degradation and is generally second only to No Multi-thread. Their distinct effects indicate that inter-thread connections affect both candidate expansion and joint retention of information from multiple threads.

3) Task-oriented roles and structured coverage improve local selection. Removing task-oriented roles (No Role Cond.) consistently degrades performance and generally causes a larger drop than Identity K. This indicates that role modeling and structured coverage jointly help select complementary rather than redundant information.

### S15 · 5.3 Parameter sensitivity

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS3)

To examine the sensitivity to the cost weights and maximum memory unit budget, we vary \lambda_{m} , \lambda_{r} , and B_{q} separately while fixing other settings, using the LLM-Judge score J on LoCoMo. The top row of Figure 6 shows the joint sensitivity to \lambda_{m} and \lambda_{r} , while the bottom row shows the effect of different workspace capacities B_{q} .

For \lambda_{m} and \lambda_{r} , the highest J values for Qwen3.5-9B, Qwen3.8-27B, DeepSeek-V4-Flash, and GPT-5.6-Luna are 63.26 , 62.95 , 68.56 , and 74.52 , with peak locations at (1.25,0.50) , (1.25,0.50) , (1.25,1.0) , and (0.625,0.50) , respectively. Although the optima differ slightly across backbones, they remain in neighboring parameter regions, and performance stays high around the peaks without sharp degradation. This indicates reasonable robustness to parameter variation, while suggesting some backbone dependence.

Figure 6: Parameter sensitivity analysis on LoCoMo. The y-axis represents the LLM-Judge score J , and each column corresponds to one backbone model for answer generation. The top row shows the joint effects of the task-oriented cost weights \lambda_{m} and \lambda_{r} over the predefined parameter grid. The bottom row shows the effect of the evidence budget B_{q} on J .

The maximum budget B_{q} shows a consistent optimum across all backbones, with B_{q}=16 achieving the highest J for the four backbones. This consistency indicates that TrawMem is reasonably robust to the choice of memory budget. Meanwhile, performance degrades when the budget is either too small or too large. This is because insufficient capacity may omit necessary information, while excessive capacity may introduce less relevant or redundant memories and weaken the final context.

### S16 · 5.4 Query-Dependent Role Changes

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS4)

We verify a more specific property than relevance-driven memory retrieval: whether the soft role weight of the same memory is adjusted according to the query when its use in the task changes.

For each memory unit v , we used gpt-5.6-luna to construct 356 sample groups, each containing a pair of queries (q_{A},q_{B}) , where q_{A} can be answered with direct support from v , whereas answering q_{B} requires using v to connect other records.

For each role R\in\{\mathrm{anchor},\mathrm{bridge},\mathrm{context}\} , we record:

\Delta\rho_{r}(v)=\rho_{q_{B},r}(v)-\rho_{q_{A},r}(v),

(10)

where a positive value indicates that the role receives a higher soft weight under q_{B} . Fig. 7 shows all 356 paired samples. Solid circles and dashed square markers denote q_{A} and q_{B} , respectively. Light bars represent the pairwise \Delta\rho_{r}(v) values, which are read against the right vertical axis. The horizontal axis is ordered by the anchor weight under q_{A} .

We observe an overall downward trend in anchor weight and an overall upward trend in bridge weight. By contrast, context weight shows no consistent overall increase or decrease, although individual pairs still fluctuate. Thus, the use of a memory for directly supporting an answer or for connecting other records varies across queries. This finding indicates that the role of the same memory shifts between anchor and bridge according to the function it serves in the current query. It provides direct evidence for task-oriented role assignment.

Figure 7: Changes in the query-relevant roles of the same memory across paired queries.

The three panels show Anchor, Bridge, and Context, respectively.

Solid circular markers denote q_{A} , and dashed square markers denote q_{B} . Light-colored bars represent the pairwise \Delta\rho=\rho_{q_{B}}-\rho_{q_{A}} , corresponding to the right y-axis. The x-axis is ordered by the Anchor weight for q_{A} .

### S17 · 5.5 Workspace Compression

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS5)

We examine the number of memories retained after the candidate memory set is organized into a workspace. The experiment uses records generated by gpt-5.6-luna on LoCoMo with a unit count cap of B=16 . The queries include 282 MultiHop, 321 Temporal, 96 OpenDomain, and 841 SingleHop queries.

For each query q , we record the number of candidate units |\mathcal{U}_{q}| and the number of ultimately selected units |S_{q}| , and define the unit count reduction ratio as c_{q}=1-|S_{q}|/|\mathcal{U}_{q}| . We report the category-wise mean sizes and the per-query distribution of c_{q} .

Figure 8: Workspace compression on LoCoMo. (a) Mean numbers of candidate memory units and memory units ultimately selected into the workspace for each query category. Error bars indicate 95% confidence intervals obtained from 2,000 bootstrap resamples, with root as the resampling unit. (b) Distribution of the memory unit reduction ratio for each question, 100c_{q} . Boxes indicate the 25th to 75th percentiles, black lines indicate medians, orange dots indicate means, whiskers extend to the most distant observations within 1.5 times the interquartile range, and hollow circles indicate outliers beyond the whisker range.

As shown in Fig. 8, each category contains, on average, 141.6–145.6 candidate units, of which 15.1–15.8 units are ultimately retained. Across all queries, the mean numbers of candidate and selected units are 144.8 and 15.4, respectively, and the mean per-query reduction in unit count is 89.2%.

The mean reduction ratios for the four query categories are 89.5%, 88.8%, 89.2%, and 89.3%, respectively, with corresponding medians of 89.6%, 89.0%, 89.4%, and 89.5%. These distributions indicate that, under the current configuration, the system typically selects only about one tenth of the candidate units for inclusion in the workspace.

### S18 · 5.6 Information Complementarity under a Memory Budget

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS6)

We investigate whether workspace construction can maximize the retention of complementary useful information under a strict capacity budget constraint (Capacity Budget, B ). We compare three selection strategies: Random, filtering based on query matching scores (Top- B Relevance), and the workspace selection mechanism of TrawMem(Workspace Selection). Each strategy selects the first B memory units according to its own priority ordering. The evaluation is based on golden source annotations and quantifies two key metrics: (1) the number of distinct relevant facts, which reflects the breadth of useful information coverage; and (2) repeated fact mentions, namely, the frequency with which a known fact reappears in other selected units after being captured for the first time. As shown in Figure 9, the empirical curves reveal a clear information frontier: across most budget ranges, TrawMem retains significantly more distinct relevant facts than Top- B Relevance while maintaining a lower accumulation rate of redundant mentions.

Figure 9: Information coverage and redundancy under different memory budgets. (a) Number of distinct relevant facts retained per query, where higher is better; (b) number of additional occurrences of the same fact across multiple selected memory units, where lower is better. Both metrics are means of counts computed per query, and the horizontal axis shows the number of selected memory units.

This trend provides strong evidence that memory units in the workspace tend to supplement incremental information not yet covered by the current memory set, rather than mechanically stacking highly similar homogeneous content. Under an extremely small budget, such as when B is small, the information coverage of the two strategies is similar because core high frequency facts dominate the initial stage. As the budget increases and more memory units can be combined, the advantage of TrawMem in information complementarity (Information Complementarity) rapidly becomes more pronounced. As the budget expands further, the marginal growth rate of relevant facts gradually slows, while repeated fact mentions begin to accumulate more rapidly. This indicates that blindly expanding memory capacity cannot continuously yield proportionate information gains. By contrast, although Random has the lowest redundancy, it captures substantially fewer useful facts. These evaluation results confirm that the workspace construction mechanism of TrawMem successfully improves information density and content organization efficiency per unit of budget.

### S19 · 5.7 Memory-Context Length and Retrieval Cost

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS7)

We further report the length of the final memory context and the actual time spent during the retrieval stage. Context length is measured using the Qwen3.8-27B tokenizer and includes the memory content but excludes the question answering instructions and generated answers. As shown in Fig. 10(a), the mean memory context length is 2,216 tokens, while the 90th and 95th percentiles are 2,440 and 2,516 tokens, respectively. The mean lengths of the four query categories range from 2,129 to 2,300 tokens, with the Temporal distribution slightly shifted toward longer contexts.

Figure 10: Memory context length and per-query retrieval time in an actual run. (a) Empirical cumulative proportions of the four query categories at different memory context token thresholds. Connecting lines are provided only to aid visual reading and do not represent fitted curves. Context length is measured using the Qwen3.8-27B tokenizer and excludes the question answering instructions and generated answers. (b) Box plots of retrieval time for the four query categories, in seconds, with a logarithmic y-axis. Boxes represent the 25th to 75th percentiles, black lines indicate medians, orange points indicate means, whisker endpoints indicate the most distant observations within 1.5 times the interquartile range, and hollow points indicate outliers beyond the whiskers.

Figure 11: Paired gains in answer accuracy for identical questions. Points indicate the difference in judge accuracy between TrawMem and FullText or NaiveRAG. Horizontal lines represent per-item 95% intervals obtained from 2,000 paired cluster bootstrap resamples over 10 roots. Resampling retains all paired queries from each system within the same conversation.

Figure 12: Distribution of the number of threads involved in the workspace. The horizontal axis indicates the number of distinct threads from which the finally selected memories originate, and the vertical axis indicates the proportion of queries with that number within the corresponding query category. The upper bound on the number of selected units is B=16 .

Fig. 10(b) shows the distribution of per-query retrieval time. The overall median is 3.57 seconds, and the 95th percentile is 7.12 seconds. A small number of queries form a long tail of retrieval times. These statistics characterize the actual cost of constructing the query workspace in this run and should not be directly interpreted as implying equivalent savings in token usage or latency from the corresponding reduction in the number of memory units.

### S20 · 5.8 Cross-Thread Composition of Workspaces

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS8)

We analyze the number of distinct threads from which the selected memories originate to characterize how compact workspaces combine records dispersed throughout the interaction history. For the same batch of 1,540 queries, we count the number of threads involved in the finally selected units and present its distribution by question category.

As shown in Fig. 12, each workspace contains, on average, 15.36 units from 10.54 threads, with the number of involved threads ranging from 5 to 16. On a per-question basis, each used thread contributes an average of 1.53 units. This indicates that the current workspace typically selects partial records from multiple threads to form a cross-thread memory combination of limited size.

The average numbers of threads for MultiHop, Temporal, OpenDomain, and SingleHop are 11.28, 10.59, 10.51, and 10.28, respectively. This observation complements the results on memory size compression, showing that the workspace can still contain records from multiple threads when the number of units is constrained.

### S21 · 5.9 Paired Comparison of Answer Outcomes

[原文定位](https://arxiv.org/html/2610.36918v1#S5.SS9)

To link workspace organization behavior to actual task performance, we further analyze existing answer outcomes for the same set of queries. We select FullText and NaiveRAG as reference systems, with each system retaining its original context and answering settings. These correspond to two system configurations that use historical text and directly retrieved memories, respectively. We verify the conversation, question text, reference answer, and category for each query, and compare the existing binary judge results across 1,540 queries.

The mean judge accuracy across individual queries for TrawMem is 80.45%, compared with 63.70% for FullText and 74.61% for NaiveRAG. As shown in Fig. 11, the corresponding overall gains are 16.75 and 5.84 percentage points, respectively. The 95% intervals obtained through conversation-level paired bootstrap are [11.57,21.97] and [3.99,7.43] percentage points, respectively. Compared with FullText, 383 queries are answered incorrectly by the reference system but correctly by TrawMem, whereas the reverse change occurs for 125 queries. The corresponding counts for NaiveRAG are 177 and 87. Thus, the overall differences arise because more answers change from incorrect to correct than from correct to incorrect within the same set of queries.

### S22 · 6 Efficiency Analysis

[原文定位](https://arxiv.org/html/2610.36918v1#S6)

Table 3 summarizes the construction time, retrieval time, total time, Answer-context tokens, and answer quality of different memory systems on LoCoMo. Construction time, Retrieval time, and Total time are all measured per complete LoCoMo root, following the timing protocol used by SimpleMem. Answer-context tokens denote the number of context tokens actually sent to the answer model for each question. Total time is the sum of Construction time and Retrieval time. Lower values are better for the time and context metrics, whereas higher J is better.

With Qwen3.5-9B as the backbone model, TrawMem( H=3 ) uses \sim 2050 tok/q in Answer-context tokens, a 12.8% reduction from SimpleMem’s \sim 2351 tok/q, while increasing J from 59.19 to 63.26, a gain of 4.07 percentage points. Its construction time is 96.1s/root, lower than SimpleMem’s 103.9s/root. However, its total time is 699.9s/root, 15.6% higher than SimpleMem’s 605.3s/root. This additional overhead mainly comes from retrieval: TrawMem( H=3 ) requires 603.8s/root for retrieval, compared with 501.4s/root for SimpleMem. Compared with LightMem, TrawMem uses approximately 2.0 times as much context, while reducing total time by 1.7% and increasing J by 3.30 percentage points. Thus, with Qwen3.5-9B as the backbone model, TrawMem reduces context usage relative to SimpleMem while achieving higher answer quality.

Changing the traversal depth H provides further control over TrawMem’s time overhead. Reducing H from 3 to 2 and 1 lowers total time to 628.5 and 571.7s/root, representing reductions of 10.2% and 18.3%, respectively, relative to H=3 . At the current measurement precision, the Answer-context token count is \sim 2050 tok/q for all three configurations, while the corresponding J values are 63.26, 61.58, and 59.11. The total time for H=1 is 5.6% lower than SimpleMem’s, while its J is only 0.08 percentage points lower. The H=2 configuration provides a compromise between retrieval overhead and answer quality. These results indicate that, under the current settings, reducing H primarily lowers the retrieval cost caused by thread neighborhood expansion without materially changing the final context length provided to the answer model.

Table 3: Efficiency and answer quality of different memory systems on LoCoMo. Construction time, Retrieval time, and Total time are all reported in s/root. Retrieval time denotes the cumulative time spent during the query stage, while Total time is the sum of the preceding two quantities. Answer-context tokens denotes the number of context tokens actually fed into the answering model for each question (tok/q), and J denotes the average LLM-Judge score across the four question categories (%). Here, H denotes the maximum expansion depth of the thread neighborhood. Boldface and underlining indicate the best and second-best results, respectively, according to the optimization direction specified in each column heading.

Method

Construction

time \downarrow

Retrieval

time \downarrow

Total

time \downarrow

Answer-context

tokens \downarrow

(tok/q)

LLM-Judge

J (%) \uparrow

Qwen3.5-9B

A-MEM

5222.3

832.6

6054.9

\sim\! 1372

57.22

Mem0

1076.8

567.2

1644.0

\sim\! 3956

58.67

LightMem

110.3

601.5

711.8

\sim\! 1012

59.96

SimpleMem

103.9

501.4

605.3

\sim\! 2351

59.19

Ours(H=3)

96.1

603.8

699.9

\sim\! 2050

63.26

Ours(H=2)

75.8

552.7

628.5

\sim\! 2050

61.58

Ours(H=1)

63.5

508.2

571.7

\sim\! 2050

59.11

DeepSeek-V4-Flash

A-MEM

3784.2

547.3

4331.5

\sim\! 1435

55.32

Mem0

746.0

332.6

1078.6

\sim\! 4105

64.75

LightMem

76.8

438.4

515.2

\sim\! 1066

65.54

SimpleMem

65.2

376.1

441.3

\sim\! 2534

64.25

Ours(H=3)

54.4

459.2

513.6

\sim\! 2406

68.56

Ours(H=2)

43.2

403.6

446.8

\sim\! 2406

65.02

Ours(H=1)

37.2

357.5

394.7

\sim\! 2406

62.74

With DeepSeek-V4-Flash as the backbone model, TrawMem( H=3 ) uses \sim 2406 tok/q in Answer-context tokens, approximately 5.1% fewer than SimpleMem’s \sim 2534 tok/q. Its J reaches 68.56, 4.31 percentage points higher than SimpleMem’s 64.25. TrawMem( H=3 ) has a construction time of 54.4s/root, lower than SimpleMem’s 65.2s/root. Its total time is 513.6s/root, 16.4% higher than SimpleMem’s 441.3s/root, but essentially the same as LightMem’s 515.2s/root. Compared with LightMem, TrawMem uses approximately 2.3 times as much context, increases J by 3.02 percentage points, and reduces total time by 0.3%. Thus, with this backbone model, TrawMem achieves a higher J than SimpleMem with slightly shorter context, and its additional total time mainly comes from retrieval. Compared with LightMem, its greater context usage is accompanied by higher answer quality.

Under DeepSeek-V4-Flash, reducing H from 3 to 2 and 1 lowers total time to 446.8 and 394.7s/root, representing reductions of 13.0% and 23.2%, respectively, relative to H=3 . The corresponding J values are 65.02 and 62.74, while the Answer-context token count remains \sim 2406 tok/q across all three configurations. The total time for H=2 is only 1.2% higher than SimpleMem’s, while its J is 0.77 percentage points higher. For H=1 , total time is 10.6% lower than SimpleMem’s, but J is 1.51 percentage points lower. These results show that H primarily controls the retrieval cost introduced by thread graph traversal, whereas the final context length is determined by the subsequent memory selection process at the current measurement precision.

Overall, TrawMem offers a tunable trade-off between efficiency and quality. Compared with SimpleMem, TrawMem( H=3 ) uses less context under both backbone models and achieves a higher J , but its total time increases because of greater retrieval overhead. Compared with LightMem, TrawMem uses more context, while total time remains approximately unchanged and J is higher. Therefore, TrawMem’s quality improvement does not require a longer context than SimpleMem’s, and H provides a means of adjusting the balance between retrieval overhead and answer quality.

### S23 · 8 Case Study

[原文定位](https://arxiv.org/html/2610.36918v1#S8)

This section presents supplementary case studies of TrawMem on LoCoMo. Each case is presented through four views: raw conversation sessions, persistent interaction-thread memory, task-oriented workspace, and answer synthesis. The first two views show the raw interaction history D and the thread memory M retained across queries, respectively. The latter two views show the workspace W_{q} assembled from selected memory units and their associated threads, and the final answer generated by the answering model based on the query and this workspace.

To preserve the conversational context, each figure shows a continuous conversation segment around the gold standard source turns rather than extracting only an individual source turn. Pale yellow backgrounds in the persistent thread and workspace views mark the gold source and its corresponding gold standard turns. Other selected memory units that are not expanded verbatim in the workspace are omitted solely to save space, which does not indicate that they were not selected.

### S24 · Case Analysis.

[原文定位](https://arxiv.org/html/2610.36918v1#S8.SS0.SSS0.Px1)

The five cases cover distinct patterns of information combination. Figure 13 consolidates two statements of a brand expansion goal from different conversations into a single workspace, showing that repeated statements across conversations can jointly confirm a fact. Figure 14 jointly recovers the identities of supporters and the roles they play in providing support, demonstrating that relational questions require complementary information to be combined rather than relying on a single keyword match. Figure 15 identifies recurring self-checkout failures from two temporally distant observations. Figure 16 connects the first occurrence of a relation with its subsequent state over time to recover the evolution of a person’s relationship. Figure 17 combines location and skill clues to perform joint inference across events.

The gold-standard source turns in all five cases are covered by the workspace (gold-source recall =1.0 ). These results show how TrawMem preserves traceable history within persistent threads and, during the query stage, organizes relevant memories across conversations and time, together with memories that provide complementary relational information, thereby forming a local workspace for the answering model.

### S25 · Failure Case.

[原文定位](https://arxiv.org/html/2610.36918v1#S8.SS0.SSS0.Px2)

The retrieved evidence identifies the relevant Harry Potter trivia event and links the two supporting conversation turns. However, the temporal information in the dialogue is only expressed as “last August”, without an explicit calendar year. The reference answer requires the more specific date “August 2023”, which cannot be verified from the cited source turns alone. This mismatch between the temporal granularity of the dialogue and the reference annotation makes the case inherently ambiguous. Thus, the error is better understood as a limitation of the dataset annotation than as a failure to retrieve the relevant evidence.

Figure 13: Supplementary Case Study of the Brand Expansion Problem Across Sessions

Figure 14: Supplementary case study of relationship support questions.

Figure 15: Supplementary case study of the repeated-event problem.

Figure 16: Supplementary case study of Travel Relation Questions across Sessions.

Figure 17: Supplementary case study of Location and Skill Clues across Sessions.

Figure 18: Date-related failure case

### S26 · 9 Conclusion

[原文定位](https://arxiv.org/html/2610.36918v1#S9)

We present TrawMem, a task-oriented framework that reframes agent memory as Task-Oriented Role-Adaptive Workspaces. Instead of selecting memories solely by direct relevance, TrawMem organizes interaction histories into local threads, establishes relations among threads, and assigns task-oriented roles to select complementary memories for a workspace. Experiments on LoCoMo and MemGallery across four backbones show consistent improvements over representative memory systems, while ablations further confirm the contribution of the individual components. Overall, our results suggest that modeling the roles and relations of memories provides a useful perspective for memory utilization in long-horizon agent tasks.

### S27 · Ethics Statement

[原文定位](https://arxiv.org/html/2610.36918v1#Sx1)

TrawMem organizes interaction histories into local event threads and constructs task-oriented workspaces for agent systems. While this design can improve long-horizon task solving, storing and reusing interaction histories raises important privacy concerns, as they may contain sensitive personal information. The memory may also preserve or amplify biases, errors, or misinformation present in user-provided content, potentially leading to undesirable agent behavior. Any deployment of TrawMem should therefore adopt robust safeguards, including data anonymization, informed user consent, and mechanisms to detect and mitigate biased or false memories.

### S28 · AI Assistance Statement

[原文定位](https://arxiv.org/html/2610.36918v1#Sx2)

During this work, we used generative AI tools solely for polishing the English prose, checking grammar, and improving clarity and exposition. Generative AI tools were not used to design the method, develop the theory, conduct the experiments. All AI-assisted text was carefully reviewed by the authors, who take full responsibility for the final paper and its scientific content.

### S29 · References

[原文定位](https://arxiv.org/html/2610.36918v1#bib)

Packer et al. (2023)

Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G Patil, Ion Stoica, and Joseph E Gonzalez.

Memgpt: Towards llms as operating systems.

arXiv preprint arXiv:2310.08560, 2023.

Park et al. (2023)

Joon Sung Park, Joseph O’Brien, Carrie Jun Cai, Meredith Ringel Morris, Percy Liang, and Michael S Bernstein.

Generative agents: Interactive simulacra of human behavior.

In Proceedings of the 36th annual acm symposium on user interface software and technology, pages 1–22, 2023.

Zhong et al. (2024)

Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, and Yanlin Wang.

Memorybank: Enhancing large language models with long-term memory.

In Proceedings of the AAAI conference on artificial intelligence, volume 38, pages 19724–19731, 2024.

Kang et al. (2025)

Jiazheng Kang, Mingming Ji, Zhe Zhao, and Ting Bai.

Memory os of ai agent.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 25972–25981, 2025.

Chen et al. (2023)

Shouyuan Chen, Sherman Wong, Liangjian Chen, and Yuandong Tian.

Extending context window of large language models via positional interpolation.

arXiv preprint arXiv:2306.15595, 2023.

Chen et al. (2024)

Yukang Chen, Shengju Qian, Haotian Tang, Xin Lai, Zhijian Liu, Song Han, and Jiaya Jia.

Longlora: Efficient fine-tuning of long-context large language models.

In International Conference on Learning Representations, volume 2024, pages 8220–8238, 2024.

Ding et al. (2024)

Yiran Ding, Li Lyna Zhang, Chengruidong Zhang, Yuanyuan Xu, Ning Shang, Jiahang Xu, Fan Yang, and Mao Yang.

Longrope: Extending llm context window beyond 2 million tokens.

arXiv preprint arXiv:2402.13753, 2024.

Liu et al. (2024)

Nelson F Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, and Percy Liang.

Lost in the middle: How language models use long contexts.

Transactions of the association for computational linguistics, 12:157–173, 2024.

Fang et al. (2026)

Jizhan Fang, Xinle Deng, Haoming Xu, Ziyan Jiang, Yuqi Tang, Ziwen Xu, Shumin Deng, Yunzhi Yao, Mengru Wang, Shuofei Qiao, et al.

Lightmem: Lightweight and efficient memory-augmented generation.

In International Conference on Learning Representations, volume 2026, pages 98706–98729, 2026.

Du et al. (2025)

Yiming Du, Wenyu Huang, Danna Zheng, Zhaowei Wang, Sebastien Montella, Mirella Lapata, Kam-Fai Wong, and Jeff Z Pan.

Rethinking memory in ai: Taxonomy, operations, topics, and future directions.

arXiv e-prints, pages arXiv–2505, 2025.

Zhang et al. (2025a)

Zeyu Zhang, Quanyu Dai, Xiaohe Bo, Chen Ma, Rui Li, Xu Chen, Jieming Zhu, Zhenhua Dong, and Ji-Rong Wen.

A survey on the memory mechanism of large language model-based agents.

ACM Transactions on Information Systems, 43(6):1–47, 2025a.

Chhikara et al. (2025)

Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav.

Mem0: Building production-ready ai agents with scalable long-term memory.

arXiv preprint arXiv:2504.19413, 2025.

Xu et al. (2026a)

Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang.

A-mem: Agentic memory for llm agents.

Advances in Neural Information Processing Systems, 38:17577–17604, 2026a.

Liu et al. (2026)

Jiaqi Liu, Yaofeng Su, Peng Xia, Siwei Han, Zeyu Zheng, Cihang Xie, Mingyu Ding, and Huaxiu Yao.

Simplemem: Efficient lifelong memory for llm agents.

arXiv preprint arXiv:2601.02553, 2026.

Wang et al. (2025)

Bing Wang, Xinnian Liang, Jian Yang, Hui Huang, Zhenhe Wu, ShuangZhi Wu, Zejun Ma, and Zhoujun Li.

Scm: Enhancing large language model with self-controlled memory framework.

In International Conference on Database Systems for Advanced Applications, pages 188–203. Springer, 2025.

Rasmussen et al. (2025)

Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, and Daniel Chalef.

Zep: a temporal knowledge graph architecture for agent memory.

arXiv preprint arXiv:2501.13956, 2025.

Zhang et al. (2026a)

Guibin Zhang, Muxin Fu, Kun Wang, Frank Wan, Miao Yu, and Shuicheng Yan.

G-memory: Tracing hierarchical memory for multi-agent systems.

Advances in Neural Information Processing Systems, 38:12988–13018, 2026a.

Li et al. (2025a)

Zhiyu Li, Shichao Song, Hanyu Wang, Simin Niu, Ding Chen, Jiawei Yang, Chenyang Xi, Huayi Lai, Jihao Zhao, Yezhaohui Wang, et al.

Memos: An operating system for memory-augmented generation (mag) in large language models.

arXiv preprint arXiv:2505.22101, 2025a.

Li et al. (2026a)

Zixu Li, Yupeng Hu, Zhiwei Chen, Mingyu Zhang, Zhiheng Fu, and Liqiang Nie.

Conesep: Cone-based robust noise-unlearning compositional network for composed image retrieval.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 16897–16909, 2026a.

Fu et al. (2026)

Zhiheng Fu, Yupeng Hu, Qianyun Yang, Shiqi Zhang, Zhiwei Chen, and Zixu Li.

Air-know: Arbiter-calibrated knowledge-internalizing robust network for composed image retrieval.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 2658–2670, 2026.

Li et al. (2026b)

Zixu Li, Yupeng Hu, Zhiheng Fu, Zhiwei Chen, Yongqi Li, and Liqiang Nie.

Tema: Anchor the image, follow the text for multi-modification composed image retrieval.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 24421–24442, 2026b.

Li et al. (2025b)

Zixu Li, Zhiheng Fu, Yupeng Hu, Zhiwei Chen, Haokun Wen, and Liqiang Nie.

Finecir: Explicit parsing of fine-grained modification semantics for composed image retrieval.

arXiv preprint arXiv:2503.21309, 2025b.

Chen et al. (2026)

Zhiwei Chen, Yupeng Hu, Zhiheng Fu, Zixu Li, Jiale Huang, Qinlei Huang, and Yinwei Wei.

Intent: Invariance and discrimination-aware noise mitigation for robust composed image retrieval.

In AAAI, volume 40, pages 20463–20471, 2026.

Chen et al. (2025)

Zhiwei Chen, Yupeng Hu, Zixu Li, Zhiheng Fu, Xuemeng Song, and Liqiang Nie.

Offset: Segmentation-based focus shift revision for composed image retrieval.

In ACM MM, page 6113–6122, 2025.

Li et al. (2025c)

Zixu Li, Zhiwei Chen, Haokun Wen, Zhiheng Fu, Yupeng Hu, and Weili Guan.

Encoder: Entity mining and modification relation binding for composed image retrieval.

In Proceedings of the AAAI Conference on Artificial Intelligence, volume 39, pages 5101–5109, 2025c.

Li et al. (2026c)

Zixu Li, Yupeng Hu, Zhiwei Chen, Shiqi Zhang, Qinlei Huang, Zhiheng Fu, and Yinwei Wei.

Habit: Chrono-synergia robust progressive learning framework for composed image retrieval.

In Proceedings of the AAAI Conference on Artificial Intelligence, volume 40, pages 6762–6770, 2026c.

Zhang et al. (2026b)

Mingyu Zhang, Zixu Li, Zhiwei Chen, Zhiheng Fu, Xiaowei Zhu, Jiajia Nie, Yinwei Wei, and Yupeng Hu.

Hint: Composed image retrieval with dual-path compositional contextualized network.

In ICASSP 2026-2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), pages 13002–13006. IEEE, 2026b.

Zhang et al. (2025b)

Yunyao Zhang, Zikai Song, Hang Zhou, Wenfeng Ren, Yi-Ping Phoebe Chen, Junqing Yu, and Wei Yang.

ga-s^{3} : Comprehensive social network simulation with group agents.

In Findings of the Association for Computational Linguistics: ACL 2025, pages 8950–8970, 2025b.

Song et al. (2026)

Zikai Song, Xiajie Li, Yunyao Zhang, Xinglang Zhang, Wei Yang, and Junqing Yu.

Social intelligence modeling: A comprehensive survey from social perception to social simulation.

ResearchGate preprint, 2026.

URL https://www.researchgate.net/publication/411123257_Social_Intelligence_Modeling_A_Comprehensive_Survey_from_Social_Perception_to_Social_Simulation.

Preprint available on ResearchGate.

Zhang et al. (2026c)

Yunyao Zhang, Yihao Ai, Zuocheng Ying, Qirui Mi, Junqing Yu, Wei Yang, and Zikai Song.

Coupling macro dynamics and micro states for long-horizon social simulation, 2026c.

URL https://arxiv.org/abs/2604.05516.

Lewis et al. (2020)

Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, et al.

Retrieval-augmented generation for knowledge-intensive nlp tasks.

Advances in neural information processing systems, 33:9459–9474, 2020.

Weston and Sukhbaatar (2023)

Jason Weston and Sainbayar Sukhbaatar.

System 2 attention (is something you might need too).

arXiv preprint arXiv:2311.11829, 2023.

Creswell et al. (2022)

Antonia Creswell, Murray Shanahan, and Irina Higgins.

Selection-inference: Exploiting large language models for interpretable logical reasoning.

arXiv preprint arXiv:2205.09712, 2022.

Jiang et al. (2024)

Huiqiang Jiang, Qianhui Wu, Xufang Luo, Dongsheng Li, Chin-Yew Lin, Yuqing Yang, and Lili Qiu.

Longllmlingua: Accelerating and enhancing llms in long context scenarios via prompt compression.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 1658–1677, 2024.

Li et al. (2026d)

Zixu Li, Yupeng Hu, Zhiwei Chen, Qinlei Huang, Guozhi Qiu, Zhiheng Fu, and Meng Liu.

Retrack: Evidence-driven dual-stream directional anchor calibration network for composed video retrieval.

In AAAI, volume 40, pages 23373–23381, 2026d.

Hu et al. (2026)

Yupeng Hu, Zixu Li, Zhiwei Chen, Qinlei Huang, Zhiheng Fu, Mingzhu Xu, and Liqiang Nie.

Refine: Composed video retrieval via shared and differential semantics enhancement.

ACM Transactions on Multimedia Computing, Communications and Applications, 22(7):1–24, 2026.

Li et al. (2026e)

Zixu Li, Yupeng Hu, Zhiheng Fu, Zhiwei Chen, Weili Guan, and Liqiang Nie.

R3: Composed video retrieval via reasoning-guided recalling and re-ranking.

arXiv preprint arXiv:2606.01113, 2026e.

Zhao et al. (2025)

Yibo Zhao, Jiapeng Zhu, Ye Guo, Kangkang He, and Xiang Li.

Eˆ 2graphrag: Streamlining graph-based rag for high efficiency and effectiveness.

arXiv preprint arXiv:2505.24226, 2025.

Guo et al. (2025)

Zirui Guo, Lianghao Xia, Yanhua Yu, Tian Ao, and Chao Huang.

Lightrag: Simple and fast retrieval-augmented generation.

In EMNLP (Findings), pages 10746–10761, 2025.

Dong et al. (2026)

Junnan Dong, Siyu An, Yifei Yu, QIANWEN ZHANG, Linhao Luo, Xiao Huang, Yunsheng Wu, Xing Sun, et al.

Youtu-graphrag: Vertically unified agents for graph retrieval-augmented complex reasoning.

In International Conference on Learning Representations, volume 2026, pages 143735–143755, 2026.

Yang et al. (2026)

Qianyun Yang, Zhiwei Chen, Yupeng Hu, Zixu Li, Zhiheng Fu, and Liqiang Nie.

Stable: Efficient hybrid nearest neighbor search via magnitude-uniformity and cardinality-robustness.

IEEE Transactions on Knowledge and Data Engineering, 2026.

Zhang et al. (2026d)

Yulun Zhang, Zixu Li, Zhiwei Chen, Zhiheng Fu, Wenbo Wang, Zihang Qiu, Zhilin Wang, Ruxin Wang, and Yupeng Hu.

Lightair: Lightweight action inversion and riemannian rectification for text-based person anomaly search.

arXiv preprint arXiv:2608.09152, 2026d.

Li et al. (2026f)

Zixu Li, Zhiwei Chen, Zhiheng Fu, Wenbo Wang, Yupeng Hu, Weili Guan, and Liqiang Nie.

Omniego-r2: A routed reasoning framework for the 1st cross-domain egocross challenge at cvpr 2026.

arXiv preprint arXiv:2605.24481, 2026f.

Bi et al. (2026a)

Jinhe Bi, Chennan Zhou, Zengjie Jin, Aniri, Shuo Lu, Wenke Huang, Hu Cao, Xun Xiao, Zhihong Zhu, Volker Tresp, Fei Shen, Yunpu Ma, and Tat-Seng Chua.

Reflectrl: Learning from golden negative trajectories via reflective-to-direct reasoning, 2026a.

URL https://arxiv.org/abs/2608.03972.

Aniri et al. (2026a)

Aniri, Jinhe Bi, Peng Liao, Zengjie Jin, Volker Tresp, Fei Shen, Yunpu Ma, and Tat-Seng Chua.

Opd-v: Visual on-policy self-distillation with modality balance, 2026a.

URL https://arxiv.org/abs/2608.05131.

Zhang et al. (2026e)

Yunyao Zhang, Zuocheng Ying, Xinglang Zhang, Junqing Yu, Peng Fang, Xu Chen, Wei Yang, and Zikai Song.

Intervensim: Intervention-aware social network simulation for opinion dynamics, 2026e.

URL https://arxiv.org/abs/2604.06600.

Bi et al. (2026b)

Jinhe Bi, Aniri, Minglai Yang, Xingcheng Zhou, Wenke Huang, Sikuan Yan, Yujun Wang, Zixuan Cao, Michael Färber, Xun Xiao, Volker Tresp, and Yunpu Ma.

EchoRL: Reinforcement learning via rollout echoing.

In Forty-third International Conference on Machine Learning, 2026b.

URL https://openreview.net/forum?id=A6az59SGtF.

Bi et al. (2026c)

Jinhe Bi, Danqi Yan, Yifan Wang, Wenke Huang, Haokun Chen, Guancheng Wan, Mang Ye, Xun Xiao, Hinrich Schuetze, Volker Tresp, and Yunpu Ma.

The geometry of reasoning: Self-evaluation via layerwise trajectory evolution.

In Forty-third International Conference on Machine Learning, 2026c.

URL https://openreview.net/forum?id=WQyrwQwzmK.

Zhang et al. (2026f)

Yunyao Zhang, Xinglang Zhang, Junxi Sheng, Wenbing Li, Junqing Yu, Yi-Ping Phoebe Chen, Wei Yang, and Zikai Song.

Semantic-aware logical reasoning via a semiotic framework, 2026f.

URL https://arxiv.org/abs/2509.24765.

Zhang et al. (2026g)

Xinglang Zhang, Yunyao Zhang, ZeLiang Chen, Junqing Yu, Wei Yang, and Zikai Song.

Logical phase transitions: Understanding collapse in llm logical reasoning, 2026g.

URL https://arxiv.org/abs/2601.02902.

Li et al. (2026g)

Wenbing Li, Zikai Song, Hang Zhou, Junqing Yu, Yunyao Zhang, and Wei Yang.

Lora-mixer: Coordinate modular lora experts through serial attention routing.

In International Conference on Learning Representations, volume 2026, pages 14694–14716, 2026g.

Zhang et al. (2026h)

Xinglang Zhang, Yuanmeng Xiang, Yunyao Zhang, Zeliang Chen, Junqing Yu, and Zikai Song.

Too good to be real? diagnosing and reducing the gap between ai preference and real user engagement.

arXiv preprint arXiv:2609.18282, 2026h.

Zheng et al. (2026)

Zhenyan Zheng, Yunyao Zhang, Junxi Sheng, Junqing Yu, and Zikai Song.

Surfacing the unsaid: Cue-bench for affective stance in chinese discourse.

arXiv preprint arXiv:2608.10810, 2026.

Bi et al. (2025a)

Jinhe Bi, Yujun Wang, Haokun Chen, Xun Xiao, Artur Hecker, Volker Tresp, and Yunpu Ma.

LLaVA steering: Visual instruction tuning with 500x fewer parameters through modality linear representation-steering.

In Wanxiang Che, Joyce Nabende, Ekaterina Shutova, and Mohammad Taher Pilehvar, editors, Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 15230–15250, Vienna, Austria, July 2025a. Association for Computational Linguistics.

ISBN 979-8-89176-251-0.

URL https://aclanthology.org/2025.acl-long.739/.

Aniri et al. (2026b)

Aniri, Chen Yilin, Jinhe Bi, Junfei Guo, Donglai Ran, Xu Bian, Zengjie Jin, Yujun Wang, Yijun Tian, Volker Tresp, Fei Shen, Tat-Seng Chua, and Yunpu Ma.

Fabrimae i trust myself? self-evaluating vla action generation with markov attention entropy, 2026b.

URL https://arxiv.org/abs/2608.16697.

Bi et al. (2025b)

Jinhe Bi, Yifan Wang, Danqi Yan, Xun Xiao, Artur Hecker, Volker Tresp, and Yunpu Ma.

Prism: Self-pruning intrinsic selection method for training-free multimodal data selection.

ArXiv, abs/2502.12119, 2025b.

URL https://api.semanticscholar.org/CorpusID:276421326.

Zhang et al. (2025c)

Yanzhao Zhang, Mingxin Li, Dingkun Long, Xin Zhang, Huan Lin, Baosong Yang, Pengjun Xie, An Yang, Dayiheng Liu, Junyang Lin, et al.

Qwen3 embedding: Advancing text embedding and reranking through foundation models.

arXiv preprint arXiv:2506.05176, 2025c.

Xu et al. (2026b)

Anyi Xu, Bangcai Lin, Bing Xue, Bingxuan Wang, Bingzheng Xu, Bochao Wu, Bowei Zhang, Chaofan Lin, Chen Dong, Chenchen Ling, et al.

Deepseek-v4: Towards highly efficient million-token context intelligence.

arXiv preprint arXiv:2606.19348, 2026b.

Maharana et al. (2024)

Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco Barbieri, and Yuwei Fang.

Evaluating very long-term conversational memory of llm agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 13851–13870, 2024.

Bei et al. (2026)

Yuanchen Bei, Tianxin Wei, Xuying Ning, Yanjun Zhao, Zhining Liu, Xiao Lin, Yada Zhu, Hendrik Hamann, Jingrui He, and Hanghang Tong.

Mem-gallery: Benchmarking multimodal long-term conversational memory for mllm agents.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 40750–40784, 2026.
