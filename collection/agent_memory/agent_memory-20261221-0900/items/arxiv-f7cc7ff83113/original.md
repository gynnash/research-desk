---
schema_version: 1
kind: original_snapshot
title: Discovering Effective Agent Memory Designs through Program Evolution
source_id: paper-7fd4f78b-edc4-49ff-801c-9185e5d07fc5
source: arXiv
authors:
- Ding, Xinheng
- Cheshmi, Seyyed Saeid
- Zhang, Ziyang
- Chen, Tairan
- Xie, Wenya
- Hou, Yu
- Zhang, Rui
- Liu, Zirui
published_at: '2026-11-12'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.17068v1
captured_at: '2026-12-21T07:16:01.203546+00:00'
content_sha256: 33f244864fcb31ecdf5549ddc5379070b0e3e7e2fa7a5811f28bc6983e76abeb
coverage: full_text
research_coverage: full_text
---

# Discovering Effective Agent Memory Designs through Program Evolution

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.17068v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.17068v1)；响应 SHA-256：`447ea2d3fc933963345b2362f7204efb9f17aca74328a2694c67c4853a54e11e`；抓取时间：2026-12-21T07:15:07.912227+00:00。
- [text/html](https://arxiv.org/html/2611.17068v1)；响应 SHA-256：`de6fdf51de43217f6926f8fb86e37c6faee3738626fe6f25ace967736913ee97`；抓取时间：2026-12-21T07:15:17.174817+00:00。

## 抽取正文

### S1 · Discovering Effective Agent Memory Designs through Program Evolution

[原文定位](https://arxiv.org/html/2611.17068v1)

Xinheng Ding

Affiliation: University of Minnesota

Seyyed Saeid Cheshmi

Affiliation: University of Minnesota

Ziyang Zhang

Affiliation: University of Minnesota

Tairan Chen

Affiliation: Stevens Institute of Technology

Wenya Xie

Affiliation: University of Minnesota

Yu Hou

Affiliation: University of Minnesota

Rui Zhang

Affiliation: University of Minnesota

Zirui Liu

Affiliation: University of Minnesota

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.17068v1#abstract1)

Program evolution provides a promising approach to discover agent memory designs and study the choices underlying their effectiveness. We introduce MAPE, a framework that evolves whole memory programs from minimal seeds through a standardized lifecycle interface and an iterative diagnosis–proposal loop. Experiments on LoCoMo and LongMemEval yield an absolute accuracy gain of up to 12% over manually designed baselines at 35% of the serving cost, with further evaluations supporting transfer across serving backbones and benchmarks. Empirical analyses and ablations identify and validate two recurring design patterns: retaining raw conversations as retrievable evidence preserves details omitted from extracted memories, while composing retrieved evidence according to query intent helps the answering model use it effectively. Transplanting the composition module into five existing memory systems improves accuracy across all five. Beyond these patterns, the search objective shapes where computation goes: optimizing serving cost alongside accuracy shifts computation from LLM-based memory construction to selective processing at query time while retaining competitive accuracy. Together, these findings offer empirical lessons for agent memory design. Code is available at https://github.com/ash-ding/MAPE.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.17068v1#S1)

Agents powered by large language models, such as personal assistants and conversational companions (Wang et al., 2024; Xi et al., 2023), increasingly depend on persistent memory of user information to maintain continuity across conversations. Agent memory systems Packer et al. (2023); Chhikara et al. (2025); Xu et al. (2025); Rasmussen et al. (2025); Liu et al. (2026a) address this need by transforming interaction history into memory units, organizing them in a persistent store, and retrieving relevant information to support subsequent responses. Prior work has advanced memory representation, organization, maintenance, and retrieval (Zhang et al., 2024), yet these components are often designed and refined through human expertise.

Meanwhile, LLM-driven evolutionary search has emerged as a tool for automated scientific discovery and algorithm design (Romera-Paredes et al., 2024; Liu et al., 2024; Ma et al., 2024). Systems such as AlphaEvolve (Novikov et al., 2025) employ an LLM to propose program modifications and automated evaluation to guide subsequent proposals, yielding mathematical constructions and algorithms that outperform established designs. Recent work extends this paradigm to agent memory, evolving prompts, configurations, or executable pipelines to improve memory performance (Deng et al., 2026; Liu et al., 2026b; Liu et al., 2026c).

These approaches often constrain the search space to selected components or start from established memory architectures, and primarily emphasize accuracy. We explore a complementary direction: evolving entire memory programs from minimal seeds to study the designs that emerge under different optimization objectives. Beyond finding better programs, we seek to understand how evolution implements effective memory design choices, whether their benefits extend to other memory systems, and how different optimization objectives shape those choices. Explicitly considering serving cost also allows us to study how evolution allocates computation across the memory lifecycle. Specifically, we ask: ❶ What effective memory system designs can whole-program evolution discover from minimal seeds? ❷ How do different optimization objectives shape the evolutionary process and the resulting designs?

To investigate these questions, we develop MAPE, a framework that evolves agent memory systems through whole-program evolution, as illustrated in Figure 1. A standardized lifecycle interface exposes memory construction, retrieval, and composition (Xu et al., 2026) as programmable stages, so that the entire pipeline is open to revision under a common evaluation protocol. An iterative diagnosis–proposal loop uses execution traces to identify failure patterns and guide subsequent revisions (Madaan et al., 2023; Shinn et al., 2023). Search starts from minimal seeds, such as a program that stores no memory. The framework tracks serving cost across the memory lifecycle and supports both accuracy-only and joint accuracy–cost search.

We run MAPE on LoCoMo (Maharana et al., 2024) and LongMemEval (Wu et al., 2025) under both objectives, yielding four experimental settings. For each, we analyze the evolutionary trajectory and the resulting memory system. All selected systems outperform the evaluated human-designed baselines on their respective benchmarks. On LoCoMo, we observe an absolute accuracy gain of up to 12% at 35% of the serving cost. Further evaluations include cross-backbone validation using GPT-4.1 mini and Qwen3-30B-A3B-Instruct-2507 (Yang et al., 2025), as well as bidirectional cross-benchmark transfer between LoCoMo and LongMemEval, all without additional evolution. These results support the transferability of the discovered memory designs across serving backbones and benchmarks.

Across the discovered systems, we identify two recurring design patterns: retaining raw conversations as retrievable evidence and processing retrieved evidence through intent-specific scaffolds before answering. A case study and component ablations examine the contribution of each pattern in a representative system. Retaining raw evidence helps preserve details omitted from extracted memories, while error attribution across human-designed systems identifies incomplete retrieved information as a major bottleneck. The composition module routes queries to intent-specific scaffolds that combine targeted extraction, deterministic computation, and deliberation to support the answering model. Transplantation experiments test this composition strategy across five human-designed memory systems, improving accuracy in every case and demonstrating its utility beyond the evolved program.

Comparing the two objective settings reveals differences in both search behavior and computation allocation. In the observed runs, accuracy-only search progressively adds operations, accepting substantial cost increases for marginal accuracy gains. The illustrated joint accuracy–cost trajectory maintains lower serving costs and explores more branched candidate lineages, retaining inexpensive alternatives as starting points for further evolution. The resulting designs differ in where they spend computation. The selected accuracy-only programs invest in LLM-based memory construction, whereas the selected accuracy–cost programs reduce reliance on it in favor of selective computation at query time, using 90% and 40% fewer serving calls on LongMemEval and LoCoMo while retaining strong evaluation-set accuracy.

Our contributions are threefold:

•

We introduce MAPE, a framework for discovering and studying agent memory designs through whole-program evolution from minimal seeds under a standardized lifecycle interface.

•

We identify raw-conversation retention and query-dependent composition as recurring design patterns, validate their contributions through ablations, and demonstrate the transferability of composition by transplanting it into five human-designed systems.

•

We show how optimization objectives shape evolutionary trajectories and computation allocation, with joint accuracy–cost search shifting computation from LLM-based memory construction to selective processing at query time.

### S4 · 2 The MAPE Framework

[原文定位](https://arxiv.org/html/2611.17068v1#S2)

Figure 1: Overview of MAPE’s program evolution framework. Candidate programs are proposed using archived designs and diagnostic feedback, checked for execution errors, and evaluated on the search set. Their implementations, results, and diagnoses are retained to guide subsequent proposals. Evolution follows either an accuracy-only objective (MAPE-A) or joint accuracy–cost objectives (MAPE-P). Shortlisted programs undergo held-out evaluation for final selection.

MAPE provides a framework for studying agent memory design through whole-program evolution. This section defines the memory task, program search space, and optimization objectives, then describes the evolutionary process and final program selection.

### S5 · 2.1 Problem Formulation

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS1)

We consider a conversation history H_{i} and its associated query set \mathcal{Q}_{H_{i}}=\{q_{i,1},\ldots,q_{i,n_{i}}\} . A memory system m organizes information from H_{i} to support history-grounded question answering through four stages: build ( B_{m} ), retrieve ( R_{m} ), compose ( K_{m} ), and answer ( G_{\theta} ). Memory construction is performed once for each history, followed by retrieval, composition, and answering for each associated query.

### S6 · Build.

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS1.SSS0.Px1)

B_{m} maps the conversation history H_{i} to a persistent memory state M_{i}=B_{m}(H_{i}) . This state comprises retained content and the data structures used to organize and index it.

### S7 · Retrieve.

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS1.SSS0.Px2)

R_{m} selects evidence from M_{i} for query q_{i,j} , yielding E_{i,j}=R_{m}(M_{i},q_{i,j}) . The retrieved evidence provides query-relevant information.

### S8 · Compose.

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS1.SSS0.Px3)

K_{m} transforms query q_{i,j} and retrieved evidence E_{i,j} into answer context c_{i,j}=K_{m}(q_{i,j},E_{i,j}) . Inspired by CoM (Xu et al., 2026), we introduce this additional stage to explicitly separate post-retrieval evidence processing from retrieval itself.

### S9 · Answer.

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS1.SSS0.Px4)

G_{\theta} maps query q_{i,j} and composed context c_{i,j} to a predicted answer \hat{y}_{i,j}=G_{\theta}(q_{i,j},c_{i,j}) . Here, \theta specifies the answering model and prompt.

### S10 · 2.2 Program Search Space

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS2)

We construct a program search space for exploring diverse memory system designs under a common lifecycle interface \mathcal{I} . Candidate programs implement memory construction and retrieval and can additionally define how retrieved evidence is composed into the answer context. Evolution can modify these stage implementations and their supporting code. This allows evolution to explore alternative representations, retrieval mechanisms, and evidence-processing procedures, including coordinated changes across stages. Appendix A provides a simplified Python class interface.

The resulting search space \mathcal{M}_{\mathcal{I}} is bounded by interface compatibility and a fixed answering procedure. Within each evaluation setting, the answering model, prompt, and evaluation protocol are held constant, enabling comparisons among the discovered memory designs under shared evaluation conditions.

### S11 · 2.3 Search Objectives

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS3)

Throughout an evolutionary run, each candidate program m is evaluated on a fixed search set \mathcal{D} . Serving LLM and embedding calls use the same designated LLM and embedding model, respectively, across all lifecycle stages. This shared configuration enables controlled comparisons of candidate programs in terms of answer accuracy and lifecycle serving cost.

### S12 · Accuracy.

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS3.SSS0.Px1)

For each query q_{i,j} , we use an LLM judge (Zheng et al., 2023) to evaluate answer correctness:

z_{i,j}=J_{\mathrm{LLM}}(r,q_{i,j},\hat{y}_{i,j},y_{i,j})\in\{0,1\},

(1)

where r is the benchmark-specific rubric prompt, \hat{y}_{i,j} the predicted answer, and y_{i,j} the ground truth. For the search objective, we first average correctness judgments within each history and then take an unweighted mean across histories to obtain A_{\mathcal{D}}(m) . Reported benchmark accuracies instead pool correctness judgments across all evaluated queries, as described in Appendix C.3.

### S13 · Lifecycle serving cost.

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS3.SSS0.Px2)

We measure the token-based cost of constructing memory for each history and serving its associated queries through retrieval, composition, and answering. For each history H_{i} and lifecycle stage s , we record the total LLM input, LLM output, and embedding tokens, denoted by T_{i,s}^{\mathrm{in}} , T_{i,s}^{\mathrm{out}} , and T_{i,s}^{\mathrm{emb}} . We compute the stage cost using the corresponding per-token prices:

C_{i,s}(m)=p^{\mathrm{in}}T_{i,s}^{\mathrm{in}}+p^{\mathrm{out}}T_{i,s}^{\mathrm{out}}+p^{\mathrm{emb}}T_{i,s}^{\mathrm{emb}},

(2)

We sum the costs across all four stages and divide by the number of answered queries for each history, amortizing memory construction over the queries it serves. We then take an unweighted mean across histories and scale the result to dollars per 1,000 queries, yielding C_{\mathcal{D}}(m) . This metric includes LLM and embedding calls but excludes judge and search-agent calls, local computation, and storage. It does not measure latency. Pricing details are provided in Appendix C.

With both metrics recorded, we run the evolutionary search in two modes: MAPE-A optimizes accuracy alone, whereas MAPE-P treats accuracy and lifecycle serving cost as separate objectives. Its Pareto frontier contains programs for which no other evaluated candidate achieves at least equal accuracy and no greater cost, with a strict improvement in at least one objective (Deb et al., 2002). The proposer uses this frontier to guide subsequent proposals, while the archive retains all evaluated candidates.

### S14 · 2.4 Evolutionary Search Loop

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS4)

MAPE begins by evaluating the seed programs and placing them in an archive. At each iteration, the proposer consults archived implementations, evaluation results, and diagnoses, selects parent programs, and produces a new candidate with a design hypothesis. The hypothesis states the intended change and its expected benefit, providing a basis for subsequent diagnosis.

The candidate first undergoes a small sanity evaluation to identify execution errors. The proposer can repair these errors within a fixed budget, and candidates that pass are evaluated on the full fixed search set to obtain accuracy and lifecycle serving cost. A separate diagnosis agent then examines the implementation, design hypothesis, evaluation results, and available execution traces to assess the observed outcome and identify potential causes of failure. The diagnosis informs subsequent proposals without modifying the evaluated candidate.

After evaluation and diagnosis, the candidate implementation, parent references, hypothesis, results, traces, and diagnosis are added to the archive. All evaluated candidates are retained, including dominated designs, allowing later proposals to revisit earlier implementations rather than extend only the current best program. Search continues until the proposal budget is exhausted. The evaluation set remains unavailable throughout evolution and is used only afterward in the program-selection procedure described below. Figure 1 illustrates the loop, and Appendix B.1 provides the initialization, search budgets, and execution settings.

### S15 · 2.5 Program Selection

[原文定位](https://arxiv.org/html/2611.17068v1#S2.SS5)

After evolution, we shortlist candidates using search-set accuracy for MAPE-A and the search-set accuracy–cost Pareto frontier for MAPE-P, with additional inclusion criteria described in Appendix B.2. The shortlisted programs are frozen and evaluated on a larger evaluation set that remains inaccessible during evolution. We then inspect their implementations and exclude programs with impractical scaling behavior, such as exhaustive LLM processing of the history during retrieval. For each setting, we report the remaining program with the highest evaluation-set accuracy. The selected programs are denoted MAPE-ALCM, MAPE-PLCM, MAPE-ALME, and MAPE-PLME, where A and P indicate the accuracy-only and joint accuracy–cost search objectives, and LCM and LME denote evolution on LoCoMo and LongMemEval, respectively.

Method

Multi

Open

Single

Temp

Avg

Cost ($/1k) \downarrow

GPT-4.1 mini

Full Context

71.55

62.65

91.06

66.67

80.87

12.54

RAG

33.47

39.76

59.70

47.29

51.19

0.25

Mem0

62.34

51.81

85.01

70.93

75.98

1.10

A-Mem

50.63

54.22

75.38

63.95

67.25

8.60

LightMem

59.00

42.17

68.09

52.71

61.74

0.56

SimpleMem

69.46

57.83

90.37

71.71

80.80

5.46

Zep

54.81

43.37

63.41

50.39

58.00

11.76

MAPE-ALCM

83.68

65.06

94.91

79.84

87.94

7.21

MAPE-PLCM

79.49

59.03

91.47

79.84

85.18

2.03

Qwen3-30B-A3B-Instruct-2507

Full Context

58.16

53.01

89.41

31.78

70.01

7.07

RAG

27.62

38.55

58.05

16.67

43.08

0.14

Mem0

60.25

56.63

77.44

41.86

65.95

0.61

A-Mem

44.77

37.35

67.95

24.42

53.18

5.71

LightMem

54.81

45.78

76.20

28.68

60.98

0.48

SimpleMem

61.09

46.99

86.52

35.66

69.32

3.24

Zep

50.21

44.58

57.22

30.62

49.89

6.31

MAPE-ALCM

78.66

68.67

92.02

43.80

78.58

3.47

MAPE-PLCM

72.80

65.06

89.68

70.93

81.33

1.14

Table 1: Accuracy and lifecycle serving cost on the LoCoMo evaluation set with two serving backbones. Multi, Open, Single, and Temp denote multi-hop, open-domain, single-hop, and temporal questions, respectively; Avg denotes accuracy over all questions. Accuracy is reported in % and cost in dollars per 1,000 queries. Within each backbone, the highest and second-highest accuracies per column are bold and underlined, respectively.

Method

Temp

Multi

Know

User

Asst

Pref

Avg

Cost ($/1k) \downarrow

Qwen3-30B-A3B-Instruct-2507

Full Context

43.40

41.51

74.60

91.07

93.33

37.50

59.75

22.27

RAG

43.40

53.77

85.71

94.64

97.78

41.67

66.00

2.62

Mem0

31.13

38.68

60.32

80.36

48.89

41.67

47.25

93.55

A-Mem

42.45

45.28

60.32

82.14

100.00

41.67

58.00

661.97

LightMem

49.06

57.55

79.37

96.43

26.67

37.50

59.50

26.59

SimpleMem

40.57

34.91

55.56

73.21

82.22

33.33

50.25

144.74

Zep

37.74

30.19

58.73

80.36

60.00

33.33

47.25

2367.28

MAPE-ALME

80.19

58.49

88.89

89.29

93.33

54.17

77.00

52.84

MAPE-PLME

70.75

57.55

84.13

85.71

91.11

45.83

72.25

5.76

Table 2: Accuracy and lifecycle serving cost on the LongMemEval evaluation set with Qwen3-30B-A3B-Instruct-2507 as the serving backbone. Temp, Multi, Know, User, Asst, and Pref denote temporal reasoning, multi-session, knowledge-update, single-session-user, single-session-assistant, and single-session-preference questions, respectively; Avg denotes accuracy over all questions. Accuracy is reported in % and cost in dollars per 1,000 queries. The highest and second-highest accuracies in each column are bold and underlined, respectively.

### S16 · Benchmarks and protocol.

[原文定位](https://arxiv.org/html/2611.17068v1#S3.SS0.SSS0.Px1)

We evaluate on LoCoMo (Maharana et al., 2024) and LongMemEval-S (Wu et al., 2025), using fixed 20% search and 80% evaluation partitions. LoCoMo is split by conversation, while LongMemEval-S is split by question instance together with its associated history. During evolution, candidates are evaluated exclusively on the search partition. The evaluation partition is used afterward for program selection and performance reporting. Appendix C.1 provides the split construction details.

### S17 · Baselines.

[原文定位](https://arxiv.org/html/2611.17068v1#S3.SS0.SSS0.Px2)

We compare against Full Context, which supplies conversation history directly to the QA model, and RAG (Lewis et al., 2020), which retrieves messages by embedding similarity. We also evaluate five human-designed memory systems: Mem0 (Chhikara et al., 2025), A-Mem (Xu et al., 2025), LightMem (Fang et al., 2025), SimpleMem (Liu et al., 2026a), and Zep (Rasmussen et al., 2025). Lightweight adapters connect their implementations to the shared evaluation interface without redesigning their memory methods. Appendix C.2 describes the configurations and integration adjustments.

### S18 · Models and metrics.

[原文定位](https://arxiv.org/html/2611.17068v1#S3.SS0.SSS0.Px3)

We report LoCoMo results with GPT-4.1 mini (OpenAI, 2025) and Qwen3-30B-A3B-Instruct-2507 (Yang et al., 2025), and LongMemEval results with Qwen. Cross-benchmark transfer is also evaluated with Qwen. Within each comparison, the serving LLM and QA settings are shared across systems, with text-embedding-3-small as the designated embedding model. GPT-5 mini evaluates answer correctness using benchmark-specific rubrics (Zheng et al., 2023). We report accuracy pooled across evaluated queries and lifecycle serving cost in dollars per 1,000 queries. Section 2.3 defines the cost aggregation, and Appendix C.3 provides the reporting protocol and model, generation, and pricing details.

### S19 · 4 Results and Analysis

[原文定位](https://arxiv.org/html/2611.17068v1#S4)

Figure 2: Pipeline of MAPE-ALME, evolved under the accuracy-only objective on LongMemEval. Build retains both extracted atomic notes and raw conversations. Retrieve combines dense and sparse rankings through reciprocal rank fusion (RRF) and returns relevant notes and raw conversational evidence. Compose implements Query-Routed Scaffolding (RQS), which routes queries to type-specific scaffolds according to query intent, preparing context for the answering model.

### S20 · 4.1 Performance Evaluation

[原文定位](https://arxiv.org/html/2611.17068v1#S4.SS1)

On the LoCoMo evaluation set with GPT-4.1 mini, MAPE-ALCM and MAPE-PLCM achieve overall accuracies of 87.94% and 85.18%, respectively, as shown in Table 1. MAPE-ALCM outperforms all baselines across every question category, while MAPE-PLCM retains competitive accuracy at approximately 28% of its counterpart’s lifecycle serving cost. On LongMemEval with Qwen3-30B-A3B-Instruct-2507, MAPE-ALME and MAPE-PLME achieve 77.00% and 72.25% accuracy, respectively, both exceeding RAG, the strongest baseline at 66.00%. MAPE-ALME achieves an absolute accuracy gain of 11.00% over RAG, as shown in Table 2.

Replacing the serving backbone of the LoCoMo-evolved programs, including the QA model, with Qwen3-30B-A3B-Instruct-2507 preserves strong performance without further evolution. Under this backbone, MAPE-PLCM achieves 81.33% accuracy, an absolute gain of 12.01% over SimpleMem at 35% of its serving cost. The ranking between the two evolved programs reverses, with MAPE-ALCM achieving 78.58%. This reversal is driven by temporal questions: MAPE-ALCM drops from 79.84% to 43.80%, whereas MAPE-PLCM retains 70.93%. MAPE-ALCM leaves the final date-resolution step to the QA model, while MAPE-PLCM explicitly converts relative time expressions into absolute dates before answering, which may help preserve temporal accuracy across backbones. A concrete example is illustrated in Figure 4.

We further evaluate the selected programs on the other benchmark without additional evolution, using the fixed input adapters described in Appendix D.1. As shown in Table 6, MAPE-ALCM and MAPE-PLCM achieve 65.50% and 64.25% accuracy on LongMemEval, respectively. Both transferred programs outperform the five evaluated memory systems, while RAG achieves 66.00% accuracy. In the other direction, MAPE-ALME and MAPE-PLME achieve 75.90% and 74.67% accuracy on LoCoMo, respectively, exceeding all baselines in Table 7. These results support the transferability of the discovered memory designs beyond their search benchmarks, suggesting that their gains are not solely attributable to benchmark-specific adaptation.

### S21 · Search trajectories.

[原文定位](https://arxiv.org/html/2611.17068v1#S4.SS2.SSS0.Px1)

The observed runs exhibit different patterns of refinement and exploration. In the illustrated accuracy-only trajectories, search progresses from simple strategies toward increasingly elaborate designs, adding operations to address remaining errors. As accuracy approaches a plateau, further gains come with substantial increases in serving cost. As shown in Figure 5, introducing per-session note extraction at build time from step 13 increases cost approximately sixfold for additional search accuracy. Figure 6a illustrates the predominantly additive nature of this process, with successive revisions extending a dominant chain. The illustrated joint accuracy–cost trajectory maintains lower serving costs and exhibits a more branched lineage, as shown in Figure 6b, exploring alternative designs and removing costly operations. Lower-accuracy candidates can remain nondominated and serve as starting points for subsequent revisions.

### S22 · Resulting memory designs.

[原文定位](https://arxiv.org/html/2611.17068v1#S4.SS2.SSS0.Px2)

The selected programs allocate LLM computation differently across the memory lifecycle. MAPE-ALME extracts atomic notes from each session at build time, which accounts for about 92% of its serving cost. MAPE-ALCM distills facts into speaker profiles and runs a heavier reader over them at query time. Both accuracy–cost designs instead retrieve raw conversation text and compute selectively at query time: MAPE-PLME uses BM25 (Robertson and Zaragoza, 2009) without build-time model calls, and MAPE-PLCM retrieves raw turns and consults extracted facts only for aggregation questions. These designs use 90% and 40% fewer serving calls than their counterparts on LongMemEval and LoCoMo, respectively. The larger reduction on LongMemEval is consistent with its workload: each history serves a single query, so memory construction costs cannot be shared across multiple queries. MAPE-PLME avoids build-time model calls entirely. These programs retain competitive accuracy with fewer serving calls. Despite their differences in computation allocation, the selected designs share the use of raw evidence and query-dependent composition, motivating the component analysis below.

### S23 · 4.3 Emergent Memory Designs and Component Analysis

[原文定位](https://arxiv.org/html/2611.17068v1#S4.SS3)

Across the two benchmarks and optimization objectives, the discovered memory systems exhibit two recurring design patterns: retaining raw conversational content and retrieving it as evidence, and routing queries to different composition strategies according to question type. To examine these patterns in detail, we conduct a case study and component analysis of MAPE-ALME, a representative design that incorporates both.

Figure 2 illustrates the workflow of MAPE-ALME, highlighting two core designs. (1) It organizes memory hierarchically while retaining both extracted and raw evidence. During construction, an LLM extracts atomic notes (Chen et al., 2024) from each session, while the original conversation is preserved as individual rounds; both are jointly indexed using dense and lexical retrieval. At retrieval time, item-level scores are aggregated to rank sessions, and the system returns session-level note bundles alongside up to five highest-ranked raw conversation rounds. (2) Query-Routed Scaffolding (RQS) conditions composition on query type. RQS routes each query by intent and runs an intent-specific scaffold that pairs LLM extraction with deterministic computation, for instance date arithmetic for temporal queries and per-session item extraction followed by programmatic counting for aggregation queries. A final deliberation call applies intent-specific instructions to produce a draft answer, which is passed alongside the evidence to the fixed QA model for final answer generation. Appendix D.5 details the routing and scaffolds.

Method

Overall Accuracy

LoCoMo

LongMemEval

MAPE-ALME

75.90

77.00

w/o raw rounds

63.73

70.50

w/o RQS

71.46

70.75

w/o both

63.12

63.00

Table 3: Ablation of MAPE-ALME on the LoCoMo and LongMemEval evaluation sets using the Qwen3-30B-A3B-Instruct-2507 serving backbone. W/o raw rounds retains only retrieved notes; w/o RQS bypasses Query-Routed Scaffolding (RQS); w/o both applies both ablations. Accuracy is reported in %.

Figure 3: RQS transplanted from MAPE-ALME into five human-designed memory systems, evaluated on the LongMemEval evaluation set with Qwen3-30B-A3B-Instruct-2507 as the serving backbone. Bold values indicate absolute accuracy gains in %.

First, we examine how retaining and retrieving raw conversations affects overall performance. We remove the retrieved raw rounds from the answer context while retaining them in the index and leaving the remaining pipeline unchanged. This reduces accuracy by an absolute 12.17% on LoCoMo and 6.50% on LongMemEval, as shown in Table 3. The largest decline on LongMemEval occurs for single-session-assistant questions, where accuracy drops by an absolute 20.00%. Category-level results are provided in Table 8 in Appendix D.3. These results highlight the importance of raw conversations for recovering details omitted from extracted memories. In contrast, all five evaluated human-designed memory systems discard the original conversations after extracting facts during construction or omit them from the evidence provided to the QA model. This can leave the QA model without fine-grained semantic information needed for subsequent questions. Our error attribution analysis identifies incomplete retrieved evidence as a major source of errors in these systems. Estimated evidence completeness is strongly positively associated with overall accuracy. Appendix D.4 details the estimation procedure and an additional analysis of incorrect answers, with results shown in Figures 7 and 8.

We next evaluate the effectiveness and transferability of RQS. We compare RQS with default evidence rendering using the same recorded retrieval and fixed QA settings. Removing RQS from MAPE-ALME reduces accuracy by an absolute 4.44% on LoCoMo and 6.25% on LongMemEval, with the largest declines on temporal questions, as shown in Tables 8 and 9. This finding is consistent with the difficulties in temporal reasoning and counting identified by the proposer and diagnosis agents during evolution with both GPT-4.1 mini and Qwen backbones. RQS addresses these failure modes by combining LLM-based extraction with deterministic computation (Gao et al., 2023; Chen et al., 2023). The separation of composition from memory construction and retrieval further allows us to transplant RQS into five human-designed memory systems through a fixed input adapter. Across the five systems, RQS yields absolute accuracy gains of 2.75–9.25% on LongMemEval under the paired evaluation protocol, as shown in Figure 3. Mem0 shows the smallest improvement, at 2.75%. Our error analysis suggests that its failures are dominated by missing retrieved information, whereas RQS primarily addresses cases in which sufficient evidence is available but the QA model fails to identify or use it effectively.

### S24 · Agent memory design and empirical analysis.

[原文定位](https://arxiv.org/html/2611.17068v1#S5.SS0.SSS0.Px1)

Agent memory systems organize interaction histories through reflection, selective updates, and hierarchical storage, as exemplified by Generative Agents, MemoryBank, and MemGPT (Park et al., 2023; Zhong et al., 2024; Packer et al., 2023). Mem0 extracts and consolidates memories (Chhikara et al., 2025), while Zep and A-Mem organize them through temporal knowledge graphs and linked networks, respectively (Rasmussen et al., 2025; Xu et al., 2025). LightMem combines topic-based organization with offline consolidation (Fang et al., 2025). SimpleMem combines semantic compression with intent-aware retrieval (Liu et al., 2026a). Mem0, Zep, A-Mem, LightMem, and SimpleMem serve as baselines in our empirical analysis.

Prior work has explored preserving conversational histories and processing evidence after retrieval. CoM combines lightweight memory construction with query-oriented organization of retrieved fragments into inference chains (Xu et al., 2026). CoM also informs our inclusion of a programmable composition stage. DeferMem and LazyMem shift evidence processing to query time, using learned models to produce relevant evidence from retrieved histories (Yin et al., 2026; Yu et al., 2026). ReFind instead enables an agent to search raw conversation logs directly (Li et al., 2026). These approaches differ in whether they primarily improve access to evidence or transform retrieved evidence for answering.

Recent empirical studies further examine the value of memory construction relative to raw-history retrieval. Raw-RAG demonstrates the competitiveness of dense retrieval and reranking over raw histories (Bao et al., 2026). Memory Tax distinguishes the benefits of memory transformation from losses caused by removing or obscuring useful evidence (He et al., 2026). These findings provide complementary evidence for the importance of preserving and accessing source information. MAPE examines memory design choices through program evolution and evaluates the resulting components through ablation and transplantation. Its query-routed scaffolding combines intent-specific evidence processing with deterministic computation and deliberation.

### S25 · Evolution of agent memory systems.

[原文定位](https://arxiv.org/html/2611.17068v1#S5.SS0.SSS0.Px2)

MetaMem evolves knowledge-utilization guidance (Xin et al., 2026). MemTrace uses attribution of failures across memory operations to guide prompt optimization (Deng et al., 2026), while EvolveMem adapts retrieval and answer-generation configurations (Liu et al., 2026b). MemEvolve jointly evolves experiential knowledge and memory architectures within a modular design space (Zhang et al., 2026). At the level of agent capabilities, Mem2Evolve couples experience distillation with the creation of reusable tools and expert agents (Cheng et al., 2026). MemPro extends this direction to system-level evolution, treating memory construction–retrieval pipelines as executable programs subject to failure-guided revision (Liu et al., 2026c). MemScope uses execution traces and runtime memory state to guide localized code repairs to an existing memory architecture (Su et al., 2026). These studies span the evolution of stored experience, reusable capabilities, and memory system code. MAPE starts from minimal seeds and permits coordinated changes across memory construction, retrieval, and composition. By comparing accuracy-only and joint accuracy–cost objectives, we examine how search objectives shape memory designs and the allocation of computation across stages. Beyond evaluating the resulting programs, we use component ablations and transplantation across existing memory systems to assess which design choices contribute to their effectiveness and transfer beyond the evolved implementation.

### S26 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.17068v1#S6)

We introduced MAPE to study agent memory design through whole-program evolution from minimal seeds. Across two benchmarks, the evolved programs instantiate two recurring design patterns: retaining raw conversations as retrievable evidence and processing retrieved evidence through intent-specific scaffolds before answering. Ablations highlight the value of preserving raw evidence, while transplanting the evolved composition module improves all five evaluated human-designed systems. Under the evaluated workloads, incorporating serving cost into the search objective favors selective query-time processing over LLM-based memory construction, while retaining competitive accuracy. Together, these findings illustrate how program evolution, combined with component analysis and transplantation, can produce effective memory systems and empirically grounded design lessons.

### S27 · Limitations

[原文定位](https://arxiv.org/html/2611.17068v1#Sx1)

Our findings concern conversational memory on two QA benchmarks, with detailed component analysis centered on one representative program. Transfer and transplantation experiments extend the evaluation across models, benchmarks, and memory systems, while applicability to experiential memory and open-ended agents remains to be established. Evolutionary trajectories and resulting programs can vary across runs, and program selection and design interpretation involve empirical judgment. Our cost comparisons cover serving token charges for LLM and embedding calls, excluding search expenses, local computation, and latency. Their implications depend on workload, particularly how memory construction costs are amortized across queries.

### S28 · AI Assistance Statement

[原文定位](https://arxiv.org/html/2611.17068v1#Sx2)

AI assistants were used to help revise manuscript text and edit figures. The authors made the final decisions on the content and presentation and take responsibility for the submitted work.

### S29 · References

[原文定位](https://arxiv.org/html/2611.17068v1#bib)

Bao et al. (2026)

Zhengye Bao, Shengtao Zhang, Haokai Zhang, Shiqi Lou, Muning Wen, and Minnan

Luo. 2026.

Is complex agentic memory

always needed? naive RAG is stronger than we thought.

arXiv preprint arXiv:2610.30755.

Chen et al. (2024)

Tong Chen, Hongwei Wang, Sihao Chen, Wenhao Yu, Kaixin Ma, Xinran Zhao,

Hongming Zhang, and Dong Yu. 2024.

Dense X

retrieval: What retrieval granularity should we use?

In Proceedings of the 2024 Conference on Empirical Methods in

Natural Language Processing, pages 15159–15177.

Chen et al. (2023)

Wenhu Chen, Xueguang Ma, Xinyi Wang, and William W. Cohen. 2023.

Program of thoughts

prompting: Disentangling computation from reasoning for numerical reasoning

tasks.

Transactions on Machine Learning Research.

Cheng et al. (2026)

Zihao Cheng, Zeming Liu, Yingyu Shan, Xinyi Wang, Xiangrong Zhu, Yunpu Ma,

Hongru Wang, Yuhang Guo, Wei Lin, and Yunhong Wang. 2026.

Mem2Evolve: Towards self-evolving agents via co-evolutionary

capability expansion and experience distillation.

In Proceedings of the 64th Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), pages 20784–20831.

Association for Computational Linguistics.

Chhikara et al. (2025)

Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav.

2025.

Mem0: Building

production-ready AI agents with scalable long-term memory.

arXiv preprint arXiv:2504.19413.

Deb et al. (2002)

Kalyanmoy Deb, Amrit Pratap, Sameer Agarwal, and T. Meyarivan. 2002.

A fast and elitist

multiobjective genetic algorithm: NSGA-II.

IEEE Transactions on Evolutionary Computation, 6(2):182–197.

Deng et al. (2026)

Xinle Deng, Ruobin Zhong, Hujin Peng, Xiaoben Lu, Yanzhe Wu, Guang Li, Buqiang

Xu, Yunzhi Yao, Jizhan Fang, Haoliang Cao, Junjie Guo, Yuan Yuan, Ziqing Ma,

Yuanqiang Yu, Rui Hu, Baohua Dong, Hangcheng Zhu, and Ningyu Zhang. 2026.

MemTrace: Tracing and

attributing errors in large language model memory systems.

arXiv preprint arXiv:2605.28732.

Fang et al. (2025)

Jizhan Fang, Xinle Deng, Haoming Xu, Ziyan Jiang, Yuqi Tang, Ziwen Xu, Shumin

Deng, Yunzhi Yao, Mengru Wang, Shuofei Qiao, Huajun Chen, and Ningyu Zhang.

2025.

LightMem: Lightweight and

efficient memory-augmented generation.

arXiv preprint arXiv:2510.18866.

Gao et al. (2023)

Luyu Gao, Aman Madaan, Shuyan Zhou, Uri Alon, Pengfei Liu, Yiming Yang, Jamie

Callan, and Graham Neubig. 2023.

PAL:

Program-aided language models.

In International Conference on Machine Learning, pages

10764–10799.

He et al. (2026)

Xuan He, Sining Zhoubian, Ruozhen Yang, Yuhao Wen, Zhineng Wang, Yuyang Hu,

Ke Yang, Yuyu Zhang, Ping Nie, Jiawei Han, and ChengXiang Zhai. 2026.

Memory tax: Dissecting the

net value of agent memory.

arXiv preprint arXiv:2610.34073.

Lewis et al. (2020)

Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir

Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim

Rocktäschel, Sebastian Riedel, and Douwe Kiela. 2020.

Retrieval-augmented generation for knowledge-intensive NLP tasks.

In Advances in Neural Information Processing Systems,

volume 33, pages 9459–9474.

Li et al. (2026)

Ruizhe Li, Licheng Zhang, Benfeng Xu, Mingxuan Du, Zheren Fu, and Weidong Chen.

2026.

When your agent opens the

chat app: Agent-controlled search over raw chat logs rivals structured

memory.

arXiv preprint arXiv:2608.12888.

Liu et al. (2024)

Fei Liu, Xialiang Tong, Mingxuan Yuan, Xi Lin, Fu Luo, Zhenkun Wang, Zhichao

Lu, and Qingfu Zhang. 2024.

Evolution of

heuristics: Towards efficient automatic algorithm design using large language

model.

In International Conference on Machine Learning.

Liu et al. (2026a)

Jiaqi Liu, Yaofeng Su, Peng Xia, Siwei Han, Zeyu Zheng, Cihang Xie, Mingyu

Ding, and Huaxiu Yao. 2026a.

SimpleMem: Efficient

lifelong memory for LLM agents.

arXiv preprint arXiv:2601.02553.

Liu et al. (2026b)

Jiaqi Liu, Xinyu Ye, Peng Xia, Zeyu Zheng, Cihang Xie, Mingyu Ding, and Huaxiu

Yao. 2026b.

EvolveMem: Self-evolving

memory architecture via AutoResearch for LLM agents.

arXiv preprint arXiv:2605.13941.

Liu et al. (2026c)

Qingshan Liu, Guoqing Wang, Wen Wu, Jingqi Huang, Xinqi Tao, Dejia Song, Jie

Zhou, and Liang He. 2026c.

MemPro: Agentic memory

systems as evolvable programs.

arXiv preprint arXiv:2606.00619.

Ma et al. (2024)

Yecheng Jason Ma, William Liang, Guanzhi Wang, De-An Huang, Osbert Bastani,

Dinesh Jayaraman, Yuke Zhu, Linxi Fan, and Anima Anandkumar. 2024.

Eureka: Human-level

reward design via coding large language models.

In International Conference on Learning Representations.

Madaan et al. (2023)

Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah

Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank

Gupta, Bodhisattwa Prasad Majumder, Katherine Hermann, Sean Welleck, Amir

Yazdanbakhsh, and Peter Clark. 2023.

Self-refine: Iterative refinement with self-feedback.

In Advances in Neural Information Processing Systems,

volume 36.

Maharana et al. (2024)

Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco

Barbieri, and Yuwei Fang. 2024.

Evaluating very

long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), Bangkok, Thailand.

Association for Computational Linguistics.

Novikov et al. (2025)

Alexander Novikov, Ngân Vũ, Marvin Eisenberger, Emilien Dupont, Po-Sen

Huang, Adam Zsolt Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco

J. R. Ruiz, Abbas Mehrabian, et al. 2025.

AlphaEvolve: A coding

agent for scientific and algorithmic discovery.

arXiv preprint arXiv:2506.13131.

OpenAI (2025)

OpenAI. 2025.

Introducing GPT-4.1 in

the API.

Packer et al. (2023)

Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion

Stoica, and Joseph E. Gonzalez. 2023.

MemGPT: Towards LLMs as

operating systems.

arXiv preprint arXiv:2310.08560.

Park et al. (2023)

Joon Sung Park, Joseph C. O’Brien, Carrie Jun Cai, Meredith Ringel Morris,

Percy Liang, and Michael S. Bernstein. 2023.

Generative agents:

Interactive simulacra of human behavior.

In Proceedings of the 36th Annual ACM Symposium on User

Interface Software and Technology (UIST).

Rasmussen et al. (2025)

Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, and Daniel

Chalef. 2025.

Zep: A temporal knowledge

graph architecture for agent memory.

arXiv preprint arXiv:2501.13956.

Robertson and Zaragoza (2009)

Stephen Robertson and Hugo Zaragoza. 2009.

The probabilistic

relevance framework: BM25 and beyond.

Foundations and Trends in Information Retrieval,

3(4):333–389.

Romera-Paredes et al. (2024)

Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Matej

Balog, M. Pawan Kumar, Emilien Dupont, Francisco J. R. Ruiz, Jordan S.

Ellenberg, Pengming Wang, Omar Fawzi, Pushmeet Kohli, and Alhussein Fawzi.

2024.

Mathematical discoveries from program search with large language models.

Nature, 625:468–475.

Shinn et al. (2023)

Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu

Yao. 2023.

Reflexion: Language agents with verbal reinforcement learning.

In Advances in Neural Information Processing Systems,

volume 36.

Su et al. (2026)

Miao Su, Yucan Guo, Zixuan Li, Long Bai, Zhongni Hou, Xiaolong Jin, and Jiafeng

Guo. 2026.

MemScope: Evolving agent

memory architectures through localized code repair.

arXiv preprint arXiv:2610.21170.

Wang et al. (2024)

Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan

Chen, Jiakai Tang, Xu Chen, Yankai Lin, Wayne Xin Zhao, Zhewei Wei, and

Jirong Wen. 2024.

A survey on large

language model based autonomous agents.

Frontiers of Computer Science, 18(6):186345.

Wu et al. (2025)

Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, and Dong Yu. 2025.

LongMemEval:

Benchmarking chat assistants on long-term interactive memory.

In International Conference on Learning Representations.

Xi et al. (2023)

Zhiheng Xi, Wenxiang Chen, Xin Guo, Wei He, Yiwen Ding, Boyang Hong, Ming

Zhang, Junzhe Wang, Senjie Jin, Enyu Zhou, et al. 2023.

The rise and potential of

large language model based agents: A survey.

arXiv preprint arXiv:2309.07864.

Xin et al. (2026)

Haidong Xin, Xinze Li, Zhenghao Liu, Yukun Yan, Shuo Wang, Cheng Yang, Yu Gu,

Ge Yu, and Maosong Sun. 2026.

MetaMem:

Evolving meta-memory for knowledge utilization through self-reflective

symbolic optimization.

In Findings of the Association for Computational Linguistics:

ACL 2026, pages 5473–5492. Association for Computational Linguistics.

Xu et al. (2025)

Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang.

2025.

A-mem: Agentic memory for

LLM agents.

arXiv preprint arXiv:2502.12110.

Xu et al. (2026)

Xiucheng Xu, Bingbing Xu, Xueyun Tian, Zihe Huang, Rongxin Chen, Yunfan Li, and

Huawei Shen. 2026.

Chain-of-Memory: Lightweight memory construction with dynamic evolution

for LLM agents.

In Proceedings of the 64th Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), pages 11618–11631.

Association for Computational Linguistics.

Yang et al. (2025)

An Yang, Anfeng Li, et al. 2025.

Qwen3 technical report.

arXiv preprint arXiv:2505.09388.

Yin et al. (2026)

Jianing Yin, Tan Tang, and Yingcai Wu. 2026.

DeferMem: Query-time

evidence distillation via reinforcement learning for long-term agent memory.

arXiv preprint arXiv:2605.22411.

Yu et al. (2026)

Jing Yu, Yibo Zhao, Jiaming Zhang, and Xiang Li. 2026.

LazyMem: Retrieve

broadly, construct selectively for efficient long-term agent memory.

arXiv preprint arXiv:2607.22690.

Zhang et al. (2026)

Guibin Zhang, Haotian Ren, Chong Zhan, Zhenhong Zhou, Junhao Wang, He Zhu,

Wangchunshu Zhou, and Shuicheng Yan. 2026.

MemEvolve: Meta-evolution

of agent memory systems.

In International Conference on Machine Learning.

ArXiv:2512.18746.

Zhang et al. (2024)

Zeyu Zhang, Xiaohe Bo, Chen Ma, Rui Li, Xu Chen, Quanyu Dai, Jieming Zhu,

Zhenhua Dong, and Ji-Rong Wen. 2024.

A survey on the memory

mechanism of large language model based agents.

arXiv preprint arXiv:2404.13501.

Zheng et al. (2023)

Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao

Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E.

Gonzalez, and Ion Stoica. 2023.

Judging LLM-as-a-judge with MT-Bench and chatbot arena.

In Advances in Neural Information Processing Systems (Datasets

and Benchmarks Track), volume 36.

Zhong et al. (2024)

Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, and Yanlin Wang. 2024.

MemoryBank: Enhancing large language models with long-term memory.

In Proceedings of the AAAI Conference on Artificial

Intelligence, volume 38, pages 19724–19731.

### S30 · Appendix A Memory Program Interface

[原文定位](https://arxiv.org/html/2611.17068v1#A1)

The MemoClass interface

provides a unified framework for implementing and evaluating memory systems.

It defines two required methods for memory construction and retrieval,

along with an optional method for composing retrieved memories into context.

Baseline implementations are connected to this interface through adapters,

enabling consistent evaluation alongside evolved memory systems.

Integration details are provided in Appendix C.2.

⬇

from abc import ABC, abstractmethod

from typing import Dict, List, Union

from common.recorder import Basic_Recorder

class MemoClass(ABC):

@abstractmethod

async def build_memory_from_data(

self, recorder: Basic_Recorder

) -> None:

…

@abstractmethod

async def retrieve_memory_for_query(

self, recorder: Basic_Recorder

) -> Dict:

…

async def compose_memory_context(

self,

recorder: Basic_Recorder,

retrieved: Dict,

) -> Union[str, List[str], None]:

return None

### S31 · Initialization.

[原文定位](https://arxiv.org/html/2611.17068v1#A2.SS1.SSS0.Px1)

MAPE-P is initialized with no-memory and full-context seeds, representing minimal memory overhead and unrestricted access to conversation history, respectively. These seeds provide contrasting starting points for exploring the trade-off between accuracy and cost. MAPE-A starts only from the no-memory seed to reduce architectural anchoring on full-context inference and encourage exploration beyond incremental revisions to that design.

### S32 · Search budget.

[原文定位](https://arxiv.org/html/2611.17068v1#A2.SS1.SSS0.Px2)

We perform three evolutionary runs per setting on LoCoMo and one per setting on LongMemEval. Each run consists of 20 steps, with one candidate program proposed at each step.

### S33 · Execution and repair.

[原文定位](https://arxiv.org/html/2611.17068v1#A2.SS1.SSS0.Px3)

Before full evaluation, each proposed candidate undergoes a sanity check using three questions from one search conversation on LoCoMo or two search instances on LongMemEval. If the check fails, the proposer receives the error trace and can repair the program up to twice, with a new check after each repair. Candidates that still fail are not evaluated on the full search set. Candidates that pass are evaluated on the entire search partition without progressive filtering or resampling between steps. Each proposer invocation allows up to 80 agent turns and 45 minutes, while each diagnosis invocation allows up to 40 turns and 30 minutes.

### S34 · Search objective.

[原文定位](https://arxiv.org/html/2611.17068v1#A2.SS1.SSS0.Px4)

MAPE-P jointly optimizes QA accuracy and lifecycle serving cost as two separate objectives. The proposer uses the accuracy–cost Pareto frontier to guide candidate generation. MAPE-A optimizes QA accuracy alone.

### S35 · Search models.

[原文定位](https://arxiv.org/html/2611.17068v1#A2.SS1.SSS0.Px5)

Both the proposer and diagnosis agents use Claude Opus 4.8 with reasoning effort set to xhigh throughout the evolutionary loop. During search, GPT-4.1 mini serves as the backbone for both LLM-based memory operations and QA generation on LoCoMo, while Qwen3-30B-A3B-Instruct-2507 serves these roles on LongMemEval. We use text-embedding-3-small for all embedding calls across both benchmarks.

### S36 · Shortlisting.

[原文定位](https://arxiv.org/html/2611.17068v1#A2.SS2.SSS0.Px1)

For MAPE-A, we shortlist the top 20% of candidates ranked by search-set accuracy. For MAPE-P, we shortlist all candidates on the search-set accuracy–cost Pareto frontier. Each shortlist additionally includes the program with the most direct children in that run’s lineage, if it is not already included. On LoCoMo, we pool the shortlists from the three runs within each setting before final selection. Shortlisted programs are frozen and evaluated on the larger evaluation set, which remains unavailable throughout evolution.

### S37 · Implementation screening and final selection.

[原文定位](https://arxiv.org/html/2611.17068v1#A2.SS2.SSS0.Px2)

After evaluation, we manually inspect the shortlisted implementations and exclude programs with impractical scaling behavior, such as reliance on full-history inference or exhaustive LLM-based processing of the history during retrieval. For each setting, we report the remaining program with the highest evaluation-set accuracy. The evaluation set is thus used for final selection, but provides no feedback for program evolution.

### S38 · C.1 Data Splits

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS1)

We use fixed, disjoint search and evaluation partitions. The evaluation partition remains unavailable during evolution and is subsequently used for final program selection and performance reporting. The 20/80 allocation applies to conversations in LoCoMo and question instances in LongMemEval.

### S39 · LoCoMo.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS1.SSS0.Px1)

The dataset contains ten conversations. Following the implementation’s fixed file order, we use the first two, conv-26 and conv-30, for search and the remaining eight for evaluation. Adversarial questions are excluded before evaluation. This yields 233 search questions and 1,307 evaluation questions. Table 4 reports the resulting counts, including the excluded questions for completeness.

Category

Search

Evaluation

Total

Multi-hop

43

239

282

Temporal

63

258

321

Open-domain

13

83

96

Single-hop

114

727

841

Evaluated questions

233

1,307

1,540

Adversarial (excluded)

71

375

446

All questions

304

1,682

1,986

Conversations

2

8

10

Table 4: LoCoMo partition sizes. Questions inherit the partition of their conversation; adversarial questions are excluded from evaluation.

### S40 · LongMemEval.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS1.SSS0.Px2)

We use LongMemEval-S, which contains 500 question instances with associated conversation histories. We allocate 100 instances for search and 400 for evaluation, using stratified sampling across the six question types to maintain an approximately 20/80 split within each type. Within each question type, we sort question IDs and shuffle them with a shared Python random generator initialized with the fixed seed longmemeval.search.v1, processing types in sorted order. Search counts are allocated proportionally, with remaining slots assigned to the largest fractional remainders and ties resolved by type name. The remaining instances form the evaluation partition. Table 5 reports the resulting distribution.

Question type

Search

Evaluation

Total

Temporal reasoning

27

106

133

Multi-session

27

106

133

Knowledge update

15

63

78

Single-session user

14

56

70

Single-session assistant

11

45

56

Single-session preference

6

24

30

Total

100

400

500

Table 5: LongMemEval-S question counts under the fixed stratified partition. Each question and its associated history are assigned together.

### S41 · Shared evaluation interface.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS2.SSS0.Px1)

We reuse the baseline memory implementations through adapters that connect their construction and retrieval APIs to our standardized evaluation interface. The adapters map benchmark histories to each method’s expected input format and return retrieved evidence to the shared QA model. Answer generation and judging follow the common benchmark protocol, with isolated memory state for each evaluation instance. Key configurations and integration adjustments are summarized below.

### S42 · Full Context and RAG.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS2.SSS0.Px2)

Full Context supplies the conversation history within a 128,000-token budget, retaining the most recent messages in chronological order when truncation is needed. RAG retrieves the top-10 messages by embedding cosine similarity, preserving timestamps and speaker information, without query rewriting or reranking.

### S43 · Memory system configurations.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS2.SSS0.Px3)

Mem0 uses batches of 20 messages for fact extraction and retrieves the top-10 facts with a threshold of 0.0. A-Mem retrieves the top-10 notes with linked-memory expansion. LightMem enables LLMlingua-2 compression and segmentation, uses user_only messages and flat extraction, performs offline updates, and retrieves the top-20 memories. Its compression rate, extraction threshold, and update similarity threshold are 0.6, 0.1, and 0.9, respectively. SimpleMem uses 20-message windows with a two-message overlap, retrieval limits of 25, 5, and 5 for semantic, keyword, and structured search, and query planning with up to two reflection rounds. Zep uses Graphiti with retrieval limits of 20 for facts and entity summaries and bge-reranker-v2-m3 reranking.

### S44 · Integration adjustments.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS2.SSS0.Px4)

The integration layer handles model compatibility, usage accounting, and runtime error handling. Mem0 embedding inputs are truncated to 7,800 tokens when necessary; fact extraction still receives the full message batch. Mem0 and SimpleMem use minimal package initializers. Zep uses FalkorDB Lite instead of Neo4j, changing the storage and full-text search backend. These adjustments do not constitute a redesign of the baseline memory methods.

### S45 · Serving models.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS3.SSS0.Px1)

We use GPT-4.1 mini and Qwen3-30B-A3B-Instruct-2507 as serving backbones for evaluation-set comparisons. Within each setting, the designated backbone handles both LLM-based memory operations and answer generation, and text-embedding-3-small provides embeddings. Qwen is served locally on eight NVIDIA H100 GPUs. Selected programs and baselines share the same designated models and benchmark-specific answering procedure. The QA prompt templates are provided in Appendix E.1.

### S46 · Accuracy.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS3.SSS0.Px2)

GPT-5 mini judges each predicted answer against the ground-truth answer using the benchmark-specific rubric. For reported benchmark results, we pool the resulting binary correctness judgments across all evaluated queries to obtain overall accuracy. The judge prompt templates are provided in Appendix E.2. Reported accuracy gains and drops are absolute differences.

### S47 · Generation settings.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS3.SSS0.Px3)

The shared QA wrapper sets a completion limit of 16,384 tokens and leaves temperature, top-p, and the generation seed unspecified, using API or serving defaults. Calls within memory programs can override wrapper defaults. The GPT-5 mini judge uses low reasoning effort and a 16,384-token completion limit. If a length-limit error occurs without visible output, the judge retries once with a 32,768-token limit.

### S48 · Lifecycle serving cost.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS3.SSS0.Px4)

We record LLM input, LLM output, and embedding token usage across build, retrieve, compose, and answer, and apply the corresponding per-token prices of the designated models. Following §2.3, we amortize the total cost over the answered queries for each history and take an unweighted mean across histories, reporting dollars per 1,000 queries. Judge and search-agent calls, general-purpose computation, and storage are excluded.

### S49 · Token prices.

[原文定位](https://arxiv.org/html/2611.17068v1#A3.SS3.SSS0.Px5)

We use fixed rates from our pricing configuration dated 21 September 2026, based on OpenAI11

1

https://openai.com/api/pricing/ and Alibaba Cloud Model Studio22

2

https://www.alibabacloud.com/help/en/model-studio/model-pricing list prices. The rates below are in USD per million tokens.

Model

Input

Output

GPT-4.1 mini

0.40

1.60

Qwen3-30B-A3B-Instruct-2507

0.20

0.80

text-embedding-3-small

0.02

—

For each call, we multiply input and output token counts by their respective rates and divide by one million. Embedding calls incur only the input charge. We apply no cached input discounts. Although Qwen runs locally, we value its token usage at the corresponding API rates. Reported costs therefore estimate serving cost at these fixed rates rather than actual infrastructure expenditure.

### S50 · D.1 Cross-Benchmark Transfer

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS1)

We evaluate the selected programs on the other benchmark without further evolution, using Qwen3-30B-A3B-Instruct-2507 as the serving backbone. Tables 6 and 7 report transfer from LoCoMo to LongMemEval and vice versa. Fixed input adapters reconcile the conversation formats before memory construction and retrieval, leaving the evolved code unchanged. QA, judging, embeddings, and cost accounting follow the target benchmark’s evaluation protocol.

### S51 · LoCoMo programs on LongMemEval.

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS1.SSS0.Px1)

The adapter converts each dated user–assistant session into the two-speaker format expected by the LoCoMo programs. It preserves session and message order, reformats dates, and maps message roles to the speakers User and Assistant.

Method

Temp

Multi

Know

User

Asst

Pref

Avg

Cost ($/1k) \downarrow

Qwen3-30B-A3B-Instruct-2507

Full Context

43.40

41.51

74.60

91.07

93.33

37.50

59.75

22.27

RAG

43.40

53.77

85.71

94.64

97.78

41.67

66.00

2.62

Mem0

31.13

38.68

60.32

80.36

48.89

41.67

47.25

93.55

A-Mem

42.45

45.28

60.32

82.14

100.00

41.67

58.00

661.97

LightMem

49.06

57.55

79.37

96.43

26.67

37.50

59.50

26.59

SimpleMem

40.57

34.91

55.56

73.21

82.22

33.33

50.25

144.74

Zep

37.74

30.19

58.73

80.36

60.00

33.33

47.25

2367.28

MAPE-ALCM

54.72

47.17

84.13

92.86

95.56

25.00

65.50

85.76

MAPE-PLCM

45.28

49.06

84.13

91.07

95.56

41.67

64.25

69.17

Table 6: Cross-benchmark transfer from LoCoMo to LongMemEval without further evolution, using a fixed input adapter and the Qwen3-30B-A3B-Instruct-2507 serving backbone. Baseline results are reproduced from Table 2. Accuracy is reported in %; Avg denotes overall accuracy across 400 questions, and cost is measured in dollars per 1,000 queries. Column abbreviations follow Table 2. The highest and second-highest accuracies in each column are bold and underlined, respectively. Transfer details are provided in Appendix D.1.

### S52 · LongMemEval programs on LoCoMo.

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS1.SSS0.Px2)

The reverse adapter converts each LoCoMo session into a dated message list, preserving order, speaker names, and image captions. For MAPE-ALME, the first and second speakers map to user and assistant, respectively, to support its round grouping. MAPE-PLME does not use these roles and retains speaker names as role labels. No question date is supplied because LoCoMo does not provide one.

Method

Multi

Open

Single

Temp

Avg

Cost ($/1k) \downarrow

Qwen3-30B-A3B-Instruct-2507

Full Context

58.16

53.01

89.41

31.78

70.01

7.07

RAG

27.62

38.55

58.05

16.67

43.08

0.14

Mem0

60.25

56.63

77.44

41.86

65.95

0.61

A-Mem

44.77

37.35

67.95

24.42

53.18

5.71

LightMem

54.81

45.78

76.20

28.68

60.98

0.48

SimpleMem

61.09

46.99

86.52

35.66

69.32

3.24

Zep

50.21

44.58

57.22

30.62

49.89

6.31

MAPE-ALME

60.67

62.65

86.24

65.12

75.90

1.94

MAPE-PLME

55.23

67.47

85.56

64.34

74.67

3.05

Table 7: Cross-benchmark transfer from LongMemEval to LoCoMo without further evolution, using a fixed input adapter and the Qwen3-30B-A3B-Instruct-2507 serving backbone. Baseline results are reproduced from Table 1. Accuracy is reported in %; Avg denotes overall accuracy across 1,307 questions, and cost is measured in dollars per 1,000 queries. Column abbreviations follow Table 1. One context-overflow case for MAPE-ALME is counted as incorrect. The highest and second-highest accuracies in each column are bold and underlined, respectively. Transfer details are provided in Appendix D.1.

### S53 · Serving-backbone transfer on LoCoMo.

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS1.SSS0.Px3)

The temporal errors under backbone transfer help explain the ranking reversal reported in Section 4.1. MAPE-ALCM annotates relative time expressions with the conversation date, whereas MAPE-PLCM resolves them to absolute dates. Under Qwen, 134 of the former’s 145 temporal errors return a conversation date rather than the event date. A concrete example is illustrated in Figure 4.

Figure 4: A LoCoMo temporal example comparing MAPE-ALCM and MAPE-PLCM across serving backbones. The programs differ in the date representation and answer context passed to the QA model. Qwen answers are taken from held-out traces; GPT-4.1 mini answers are illustrative. Evidence and context excerpts are abbreviated.

### S54 · D.2 Search Trajectories and Lineage

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS2)

Figure 5: LongMemEval search trajectories using Qwen3-30B-A3B-Instruct-2507 on the 100-question search set. Panels a and b show accuracy-only and accuracy–cost search, respectively. Blue lines show candidate accuracy, dashed lines show the best accuracy so far, and bars show lifecycle serving cost per 1,000 queries. Stars mark selected programs; orange circles mark the final Pareto frontier. Callouts identify representative design changes.

Figure 5 shows how memory designs change during the two LongMemEval searches. Accuracy-only search introduces per-session note extraction at step 13 and retains it thereafter, increasing serving cost approximately sixfold. Accuracy–cost search switches to BM25-only retrieval from step 9 onward.

Figure 6 shows the candidate lineages on LoCoMo. Each edge connects a candidate to its first recorded parent. Additional parents consulted by the proposer are omitted. The orange paths trace the candidates with the highest search accuracy, whereas final programs are selected through the procedure described in Appendix B.2. The selected MAPE-ALCM and MAPE-PLCM programs occur at steps 7 and 11, respectively.

Figure 6: LoCoMo search lineages using GPT-4.1 mini on the 233-question search set. Panels a and b show accuracy-only and accuracy–cost search, respectively. Nodes represent candidates; colour encodes serving cost on a logarithmic scale. Grey edges indicate primary parents, and orange paths trace the lineages of the highest-accuracy candidates. Dashed lines mark maximum search accuracy; dark rings mark the final Pareto frontier. The no-memory seed is displayed off-scale at the bottom.

### S55 · D.3 Raw Conversation Rounds in MAPE-A LME

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS3)

MAPE-ALME returns extracted atomic notes alongside five retrieved raw conversation rounds, each consisting of a user message and the replies that follow it. To assess the contribution of raw evidence, we remove these rounds from the returned evidence while retaining them in the index and session scoring. All other components are kept unchanged. LoCoMo evaluation uses the fixed input adapter described in Appendix D.1.

Method

Temp

Multi

Know

User

Asst

Pref

Avg

MAPE-ALME

80.19

58.49

88.89

89.29

93.33

54.17

77.00

w/o raw rounds

70.75

53.77

84.13

92.86

73.33

50.00

70.50

w/o RQS

60.38

56.60

80.95

94.64

95.56

50.00

70.75

w/o both

54.72

52.83

74.60

92.86

66.67

37.50

63.00

Table 8: Component ablation of MAPE-ALME on LongMemEval with the Qwen3-30B-A3B-Instruct-2507 serving backbone, providing the question-type breakdown of Table 3. The bold row denotes the full system. W/o raw rounds omits the five retrieved conversation rounds from the returned evidence while retaining them in the index; w/o RQS bypasses composition and uses the default evidence rendering; w/o both applies both ablations. Values are accuracies in %, with Avg computed over all questions. Column abbreviations follow Table 2.

Method

Multi

Open

Single

Temp

Avg

MAPE-ALME

60.67

62.65

86.24

65.12

75.90

w/o raw rounds

49.37

56.63

74.00

50.39

63.73

w/o RQS

58.16

50.60

90.51

36.82

71.46

w/o both

52.30

49.40

77.03

38.37

63.12

Table 9: Component ablation of MAPE-ALME transferred to LoCoMo using the fixed input adapter described in Appendix D.1 and the Qwen3-30B-A3B-Instruct-2507 serving backbone. Results provide the question-type breakdown of Table 3. The bold row denotes the full system; ablation definitions follow Table 8. Values are accuracies in %, with Avg computed over all questions. Column abbreviations follow Table 1.

Removing raw rounds reduces overall accuracy by 6.50% on LongMemEval and 12.17% on LoCoMo, as shown in Tables 8 and 9. The largest decline on LongMemEval occurs for single-session-assistant questions. On LoCoMo, accuracy decreases across all categories, with the largest declines on temporal and single-hop questions. These results support providing raw conversational evidence alongside extracted notes.

### S56 · D.4 Retrieval Completeness and Error Attribution

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS4)

Figure 7: Evidence completeness among incorrect answers with the Qwen3-30B-A3B-Instruct-2507 serving backbone. Panels a and b show LongMemEval and LoCoMo, respectively. Each bar sums to 100% of the analysed errors for one system. Blue denotes complete retrieved evidence despite an incorrect answer; orange denotes incomplete evidence. Classification details are provided in Appendix D.4.

Figure 8: Estimated overall evidence completeness and answer accuracy on LongMemEval in panel a and LoCoMo in panel b. Systems are ordered by estimated completeness. The estimate combines accuracy with the error labels shown in Figure 7, assuming complete evidence for every correct answer. The calculation and correlation analysis are detailed in Appendix D.4.

We use GPT-5 mini to assess evidence completeness in the analysed incorrect answers. The classifier receives the question, reference answer and evidence, model answer, and full retrieved context. It labels the retrieved evidence as complete, partial, or absent according to whether the context contains the information needed to derive the reference answer.

Figure 7 combines partial and absent evidence into the incomplete category. This distinguishes errors accompanied by missing evidence from those that occur despite sufficient evidence. Separately, the classifier assesses whether further reasoning over the same context could plausibly recover the correct answer. The RQS transplantation described in Appendix D.5 corrects 42–60% of errors judged recoverable, compared with 3–13% of errors judged unrecoverable.

Figure 8 compares accuracy with estimated overall evidence completeness. Let a denote answer accuracy and r the proportion of incorrect answers with complete evidence. We estimate overall completeness as \hat{c}=a+(1-a)r , assuming complete evidence for every correct answer. This assumption can overestimate completeness. Because the estimate incorporates accuracy, we additionally examine the association between r and accuracy across the six systems. Spearman’s \rho is 0.94 on LongMemEval and 0.77 on LoCoMo.

### S57 · Design.

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS5.SSS0.Px1)

Query-Routed Scaffolding (RQS) implements the compose stage of MAPE-ALME, as shown in Figure 2. It processes retrieved evidence through three steps: routing, scaffolding, and deliberation.

Route. Rules based on the query wording assign each question to one of six intents: temporal, aggregation, difference, current-value, preference, or direct lookup. The assigned intent determines the subsequent processing strategy.

Scaffold. For temporal questions, the scaffold extracts event dates and explicitly stated durations. It anchors relative expressions such as “last week” to the relevant session date and resolves them through date arithmetic. For aggregation questions, it extracts matching items from each session, removes duplicates, and counts or sums the items in code. Two independent extraction passes are compared. If they disagree, both item lists are retained for deliberation. Difference questions use extracted values for programmatic subtraction, while current-value questions select the most recently dated value. Preference questions use relevant user details to guide personalised responses. Direct lookups proceed to deliberation without a specialised computational scaffold.

Deliberate. A single LLM call applies intent-specific instructions to the scaffold outputs and retrieved evidence, with session notes ordered chronologically. The resulting reasoning and supporting quote are combined with the evidence in the composed context and passed to the shared QA model for final answer generation. Deliberation can revise scaffold outputs against the evidence. All LLM calls within RQS use the designated serving backbone, which also performs QA. The QA model and answering prompt are held fixed across compared systems.

### S58 · Evaluation protocol.

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS5.SSS0.Px2)

We isolate the contribution of RQS by replaying the same recorded retrieval for each paired comparison. Memory construction, retrieved evidence, and QA settings are held fixed. The ablation compares the full system with a variant that replaces RQS with the benchmark’s default evidence rendering. We evaluate MAPE-ALME on LongMemEval and on LoCoMo through the fixed input adapter described in Appendix D.1.

### S59 · Transplantation.

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS5.SSS0.Px3)

We apply the same RQS module to SimpleMem, LightMem, A-Mem, Zep, and Mem0 while retaining each system’s memory construction and retrieval. A fixed adapter maps retrieved memory units to notes, groups them by available dates, and removes exact duplicates within each group. Method-specific fields are normalized to this common representation; units without temporal metadata are placed in an undated session. Each system is compared with default evidence rendering under the same QA configuration.

Method

RQS

Temp

Multi

Know

User

Asst

Pref

Avg

SimpleMem

without

39.62

34.91

52.38

67.86

82.22

41.67

49.25

with

56.60

38.68

60.32

76.79

84.44

58.33

58.50

\Delta

+16.98

+3.77

+7.94

+8.93

+2.22

+16.67

+9.25

LightMem

without

50.00

58.49

79.37

94.64

26.67

29.17

59.25

with

73.58

57.55

90.48

91.07

26.67

58.33

68.25

\Delta

+23.58

-0.94

+11.11

-3.57

0.00

+29.17

+9.00

A-Mem

without

36.79

44.34

61.90

80.36

97.78

37.50

55.75

with

54.72

50.00

66.67

82.14

95.56

41.67

63.00

\Delta

+17.92

+5.66

+4.76

+1.79

-2.22

+4.17

+7.25

Zep

without

35.85

31.13

58.73

76.79

62.22

33.33

46.75

with

52.83

37.74

52.38

80.36

60.00

33.33

52.25

\Delta

+16.98

+6.60

-6.35

+3.57

-2.22

0.00

+5.50

Mem0

without

28.30

41.51

60.32

80.36

48.89

45.83

47.50

with

33.96

49.06

57.14

78.57

46.67

50.00

50.25

\Delta

+5.66

+7.55

-3.17

-1.79

-2.22

+4.17

+2.75

Table 10: RQS transplantation into five human-designed memory systems on the LongMemEval evaluation set with the Qwen3-30B-A3B-Instruct-2507 serving backbone. Results provide the question-type breakdown of the overall gains shown in Figure 3. For each system, without uses the default evidence rendering, while with applies RQS to the same retrieved evidence. Values are accuracies in %; \Delta denotes the absolute accuracy change from adding RQS in %. Deltas are computed before rounding. Avg is computed over all questions, and column abbreviations follow Table 2.

### S60 · Results.

[原文定位](https://arxiv.org/html/2611.17068v1#A4.SS5.SSS0.Px4)

Removing RQS reduces overall accuracy by 6.25% on LongMemEval and 4.44% on LoCoMo, with the largest declines on temporal questions, as shown in Tables 8 and 9. Transplantation improves all five memory systems by 2.75–9.25% on LongMemEval, as shown in Figure 3. Table 10 provides the question-type breakdown. Gains vary across categories; on LoCoMo, removing RQS improves single-hop accuracy despite reducing overall performance.

### S61 · Appendix E Prompt Templates

[原文定位](https://arxiv.org/html/2611.17068v1#A5)

We present the QA and LLM-as-a-judge prompts used to generate and score answers on LoCoMo and LongMemEval. Placeholders are filled with the corresponding context, question, and evaluation fields at runtime.

### S62 · E.1 QA Prompt Templates

[原文定位](https://arxiv.org/html/2611.17068v1#A5.SS1)

We use consistent QA prompt templates across all evaluated memory systems. For LoCoMo, Prompt is used for multi-hop, open-domain, and single-hop questions, while Prompt is used for temporal questions.

For LongMemEval, we use Prompt for all questions, supplying the question date alongside the context. Across systems, the context is produced by the memory pipeline, while the answering instructions remain fixed within each benchmark and question type.

⬇

Based on the context: {context}, write an answer in the form of a short phrase for the following question. Answer with exact words from the context whenever possible.

Question: {query}

Short answer:

⬇

Based on the context: {context}, answer the following question. Use DATE of CONVERSATION to answer with an approximate date. Please generate the shortest possible answer, using words from the conversation where possible, and avoid using any subjects.

Question: {query}

Short answer:

⬇

I will give you several history chats between you and a user. Please answer the question based on the relevant chat history. Answer concisely (a short phrase or 1 sentence) using exact wording from the chats when possible.

History Chats:

{history}

Current Date: {question_date}

Question: {query}

Answer:

### S63 · E.2 LLM-as-a-Judge Prompt Templates

[原文定位](https://arxiv.org/html/2611.17068v1#A5.SS2)

The judge receives the question, reference answer, and model prediction, and returns a binary correctness score with a brief explanation. Scores are aggregated into accuracy using the evaluation protocol described in Appendix C.3.

Prompt evaluates all LoCoMo questions and accepts equivalent temporal expressions. LongMemEval uses separate rubrics for temporal reasoning, knowledge updates, and user preferences, as shown in Prompts , , and . Prompt covers the remaining question types. These rubrics account for differences in valid answers, including updated information and personalised responses.

⬇

Your task is to label an answer to a question as CORRECT (1) or WRONG (0). You will be given the following data:

(1) a question (posed by one user to another user),

(2) a ’gold’ (ground truth) answer,

(3) a generated answer

which you will score as CORRECT (1) or WRONG (0).

The point of the question is to ask about something one user should know about the other user based on their prior conversations.

The gold answer will usually be a concise and short answer that includes the referenced topic, for example:

Question: Do you remember what I got the last time I went to Hawaii?

Gold answer: A shell necklace

The generated answer might be much longer, but you should be generous with your grading - as long as it touches on the same topic as the gold answer, it should be counted as CORRECT (1).

For time related questions, the gold answer will be a specific date, month, year, etc. The generated answer might be much longer or use relative time references (like "last Tuesday" or "next month"), but you should be generous with your grading - as long as it refers to the same date or time period as the gold answer, it should be counted as CORRECT (1). Even if the format differs (e.g., "May 7th" vs "7 May"), consider it CORRECT if it’s the same date.

Now it’s time for the real question:

Question: {query}

Gold answer: {reference}

Generated answer: {prediction}

First decide CORRECT or WRONG. Output ONLY a JSON object:

{"reason": "<one sentence explanation>", "score": <1 if CORRECT else 0>}

⬇

I will give you a question, a correct answer, and a response from a model. Please answer yes if the response contains the correct answer. Otherwise, answer no. If the response is equivalent to the correct answer or contains all the intermediate steps to get the correct answer, you should also answer yes. If the response only contains a subset of the information required by the answer, answer no. In addition, do not penalize off-by-one errors for the number of days. If the question asks for the number of days/weeks/months, etc., and the model makes off-by-one errors (e.g., predicting 19 days when the answer is 18), the model’s response is still correct.

Question: {query}

Correct answer: {reference}

Model response: {prediction}

Decide yes or no. Output ONLY a JSON object:

{"reason": "<one sentence explanation>", "score": <1 if yes else 0>}

⬇

I will give you a question, a correct answer, and a response from a model. Please answer yes if the response contains the correct answer. Otherwise, answer no. If the response contains some previous information along with an updated answer, the response should be considered as correct as long as the updated answer is the required answer.

Question: {query}

Correct answer: {reference}

Model response: {prediction}

Decide yes or no. Output ONLY a JSON object:

{"reason": "<one sentence explanation>", "score": <1 if yes else 0>}

⬇

I will give you a question, a rubric for desired personalized response, and a response from a model. Please answer yes if the response satisfies the desired response. Otherwise, answer no. The model does not need to reflect all the points in the rubric. The response is correct as long as it recalls and utilizes the user’s personal information correctly.

Question: {query}

Correct answer: {reference}

Model response: {prediction}

Decide yes or no. Output ONLY a JSON object:

{"reason": "<one sentence explanation>", "score": <1 if yes else 0>}

⬇

I will give you a question, a correct answer, and a response from a model. Please answer yes if the response contains the correct answer. Otherwise, answer no. If the response is equivalent to the correct answer or contains all the intermediate steps to get the correct answer, you should also answer yes. If the response only contains a subset of the information required by the answer, answer no.

Question: {query}

Correct answer: {reference}

Model response: {prediction}

Decide yes or no. Output ONLY a JSON object:

{"reason": "<one sentence explanation>", "score": <1 if yes else 0>}

### S64 · E.3 Evolutionary Search Prompts

[原文定位](https://arxiv.org/html/2611.17068v1#A5.SS3)

We present selected excerpts from the proposer and diagnosis prompt templates used in the evolutionary search. Wording is preserved, with line wrapping adjusted and omissions marked by [...]. The proposer excerpts are grouped by role and objective, interface and constraints, proposal strategy, and output requirements. Group headings are editorial. The two objective blocks are alternatives selected by the search setting. Template placeholders and escaped braces are retained. The diagnosis output instructions are placed last for readability.

⬇

ROLE AND SEARCH OBJECTIVE

You are a researcher designing memory systems for AI agents.

[…]

How it does that — what it stores, in what structure, and how it finds things again — is yours to decide.

Accuracy-only:

WHAT COUNTS AS A BETTER DESIGN, on this run: a higher ‘accuracy_<dataset>‘ than the best harness already has, compared at the same ‘stage_<dataset>‘. That is the entire criterion.

Accuracy–cost:

WHAT COUNTS AS A BETTER DESIGN, on this run: a candidate that NO existing harness beats on BOTH axes at once — one that would join the Pareto frontier. Pushing EITHER edge outward counts, and they count equally: more accurate at the same cost, the same accuracy for fewer tokens, or a trade-off nobody occupies yet.

[…]

INTERFACE AND CONSTRAINTS

Class inheriting from ‘forge.memo_class.MemoClass‘, implementing the two required hooks, and optionally the third:

async def build_memory_from_data(self, recorder) -> None

async def retrieve_memory_for_query(self, recorder) -> Dict

async def compose_memory_context(self, recorder, query, retrieved, qa_metadata) # optional

[…]

Every LLM or embedding call inside your harness goes through ‘common.llm.Agent‘ / ‘common.llm.Embedding‘ with ‘model‘ LEFT UNSET, so it uses the run’s unified models.

[…]

DO NOT hardcode shortcuts that game search-set scores.

[…]

PRIOR EXPERIENCE AND PROPOSAL STRATEGY

You decide which priors to study and how deeply.

[…]

• INCREMENTAL — find specific weakness in prior candidates (failure patterns in traces, weak QA category, brittle retrieval, missing dispatch, etc.) and target it with a focused change.

• EXPLORATORY — try a fundamentally different design philosophy, possibly one inspired by a research line you investigated via WebSearch/WebFetch. The structure can share little with prior best candidates.

[…]

Substantive over cosmetic. Whichever stance you take, the change should be real — not a prompt rewording, constant tweak, or rename.

[…]

REQUIRED OUTPUT

Write to ‘{new_dir_rel}/‘:

1. memo.py new MemoClass subclass (+ src/ if it needs one).

2. meta.json {{"parent_ids": […],

"description": "…",

"design_choices": [{{"choice": "…",

"how": "…"}}, …]}}

[…]

Each entry’s ‘how‘ covers BOTH mapping (code mechanism) AND rationale (why this choice over alternatives + what failure mode it targets).

The diagnosis agent attributes findings to build, retrieve, compose, answer, judge, or data, and uses unattributed when the evidence is insufficient. Its core analysis and reporting instructions are shown below.

⬇

You are handed ONE harness that has finished evaluation. Say what happened and why, from the evidence, and leave the next proposer something it could not have worked out on its own.

You do not propose a design. You do not write harness code.

[…]

## Method

1. **Read the hypothesis, then the diff.** What did this candidate change relative to its parent, mechanically — not what its docstring claims.

2. **Read the numbers on every axis this run records**, against the parent. ‘metrics.json‘ splits the dollars by phase, so a cost change can be placed in build, retrieve or answer.

3. **Attribute the failures.** Go through the wrong answers. Group them, then for each group follow the evidence to the earliest operation that made the outcome inevitable. Cite what you read: a ‘qa‘ record, a ‘call‘ record, a line of the harness’s code.

4. **Write the leads.** What the evidence says is worth trying next, each one attached to the finding that motivates it.

[…]

If the evidence does not settle it, use **unattributed** and say what would settle it (a level the run did not record, a call that was truncated).

[…]

Exactly two files, both under ‘diagnostics/‘, and nothing else anywhere:

diagnostics/<<ANALYST_ID>>.md prose, for the next proposer to read

diagnostics/<<ANALYST_ID>>.json the same findings, structured
