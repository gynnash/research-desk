---
schema_version: 1
kind: original_snapshot
title: 'EffiMem: Efficient Multimodal Agent Memory through Joint Fidelity and Cache
  Optimization'
source_id: paper-6405a720-92b3-4cdc-8b29-b33583cc0906
source: arXiv
authors:
- Liu, Hongjun
- Chen, Shuyu
- Sun, Kaiser
- Li, Ruohao
- Zhao, Chen
published_at: '2026-12-05'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2612.08451v1
captured_at: '2026-12-14T15:34:24.847939+00:00'
content_sha256: 6dcc201ceb3db821d83dbadccab4da707be354fc4ba07809d5714d71ecd50726
coverage: full_text
research_coverage: full_text
---

# EffiMem: Efficient Multimodal Agent Memory through Joint Fidelity and Cache Optimization

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.08451v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.08451v1)；响应 SHA-256：`7c58dcfd9404ebf209344f2438f90ee46d2c2df4b735bb8185de50441a65b889`；抓取时间：2026-12-14T15:33:16.859061+00:00。
- [text/html](https://arxiv.org/html/2612.08451v1)；响应 SHA-256：`81a5da8a81abd2dd68d8d2283174af156b699c8de2aaa851d8cc1d65594bc2f6`；抓取时间：2026-12-14T15:33:28.802484+00:00。

## 抽取正文

### S1 · EffiMem: Efficient Multimodal Agent Memory through Joint Fidelity and Cache Optimization

[原文定位](https://arxiv.org/html/2612.08451v1)

Hongjun Liu

Shuyu Chen

Affiliation: New York University University of Illinois at Urbana-Champaign

Kaiser Sun

Ruohao Li

Affiliation: Johns Hopkins University HKUST (Guangzhou)Project Website | GitHub Repository

Chen Zhao

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.08451v1#abstract1)

Multimodal agents rely on historical visual observations to support long-horizon decisions, yet retaining such evidence incurs growing context, key–value (KV) cache, and execution costs.

Effective memory management must preserve decision-relevant information at appropriate fidelity while accounting for the cost of updating cached history.

We introduce EffiMem, a framework that integrates compression-conditioned visual adaptation, loss-guided memory allocation, and cache-aware execution.

EffiMem supports multiple historical representation levels, jointly optimizes memory fidelity and rewrite boundaries according to predicted decision loss and serving cost, and consolidates memory updates through shared suffix reconstruction.

Across AndroTMem-Bench and MMLongBench-Doc, our fixed-batch memory controller matches or improves upon performance using the full history while reducing execution time by 61–87%, with additional savings in resident KV usage and uncached computation.

Joint planning further reduces historical memory and uncached computation relative to matched serial control, with comparable GUI completion.

Our results establish that jointly optimizing memory fidelity and cache-aware execution is an effective approach to reducing the cost of long-horizon multimodal agents while preserving task performance.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.08451v1#S1)

Figure 1: Long-horizon GUI task and quality–memory trade-off. Top: Selected screens and expected outcome of a 48-step hotel-search and sharing task. Bottom: First-finish completion versus historical-token savings on AndroTMem-Bench replay episodes.

Multimodal agents increasingly perform long-horizon tasks in visually rich environments, from graphical user interfaces (GUIs) to complex multi-page documents, where later decisions often depend on earlier observations and cross-page evidence [20, 30]. Recent multimodal memory systems have explored organizing, selectively retaining, and retrieving visual and textual experiences across extended interactions [15, 2, 34, 14]. However, retaining full visual histories increases context lengths, key–value (KV) cache demands, and inference costs, while text-only summaries may discard fine-grained visual details, layouts, and evolving interface states [6, 25]. This raises a central question: how can multimodal agents preserve decision-relevant historical evidence while substantially reducing memory and execution costs?

Recent research suggests three complementary principles for designing effective multimodal agent memory. First, memory should be decision-aware: historical observations contribute differently to future actions, motivating selective preservation according to their downstream utility [16, 5, 36]. Second, memory should be fidelity-adaptive: different observations require different levels of visual detail, making it important to balance compact representations against the loss of spatial and visual evidence [32, 7, 25]. Third, memory management should be execution-aware: modifying historical context can invalidate cached suffixes and trigger costly recomputation, while cache residency and reuse further influence actual inference costs [23, 33, 31, 18]. Together, these principles indicate that effective multimodal memory management must coordinate what to preserve, how faithfully to represent it, and how efficiently to update it.

Building on these principles, we introduce EffiMem, a framework that integrates adaptive visual representations, decision-aware memory allocation, and cache-aware execution, as illustrated in Fig. 2. The framework maintains historical observations in their original interaction order while supporting multiple fidelity levels, ranging from full and compact visual features to source text and provenance placeholders. To preserve useful information under compression, EffiMem first employs compression-conditioned visual adaptation, training lightweight vision adapters across mixed history budgets while keeping the base model frozen. A loss-guided controller then jointly determines the representation fidelity of historical observations and the earliest rewrite position, balancing predicted downstream decision loss against the serving cost of complete memory updates. Finally, an in-place executor preserves reusable cached prefixes and applies memory modifications through a single shared suffix reconstruction, avoiding redundant computation. These components coordinate what information to retain, how faithfully to represent it, and how efficiently to update it, connecting multimodal memory quality with execution efficiency.

We evaluate EffiMem across GUI and document benchmarks with multiple vision-language model readers, measuring task quality alongside historical memory size, KV-cache residency, uncached computation, and end-to-end execution time.

On AndroTMem-Bench and MMLongBench-Doc, our fixed-batch memory controller achieves comparable or better performance than full history while requiring only 0.13\times and 0.39\times the execution time, respectively. It further reduces uncached computation to 0.14\times on AndroTMem-Bench and resident KV usage to 0.73\times on MMLongBench-Doc.

Compared with reproduced external baselines, these results demonstrate a favorable balance between task quality and memory efficiency. Furthermore, on AndroTMem-Bench, joint fidelity and rewrite planning reduces historical memory from 4{,}740 to 2{,}387 tokens per call and uncached work from 57.2 K to 37.8 K tokens per task relative to a matched serial controller, while maintaining the same 8.5\% first-finish completion. Additional analyses examine the effects of memory budgets and visual adaptation on evidence preservation and downstream performance.

Our contributions are threefold. (1) Adaptive multimodal agent memory. We introduce a framework combining variable-fidelity historical representations with compression-conditioned visual adaptation to preserve decision-relevant evidence under constrained memory budgets. (2) Joint decision- and execution-aware optimization. We develop a loss-guided controller that jointly selects memory fidelity and rewrite boundaries, together with in-place execution that accounts for KV-cache reuse and shared reconstruction costs. (3) Quality–efficiency evaluation. We evaluate multimodal memory management across GUI and document tasks, demonstrating substantial reductions in execution cost while analyzing the trade-offs among task quality, representation fidelity, and memory-update efficiency.

### S4 · 2 Related Work

[原文定位](https://arxiv.org/html/2612.08451v1#S2)

Decision-aware multimodal memory.

Recent studies emphasize preserving historical evidence according to its relevance to future decisions. PAL-UI enables active retrieval of previous GUI screenshots [14], while multimodal filesystem memory organizes past interactions through searchable records [21]. DMV-Bench further highlights the importance of visual details that cannot be recovered from text alone [25]. Beyond retrieval and consolidation, EffiMem estimates the downstream decision-loss changes induced by memory replacement, enabling context-dependent evidence allocation within the original interaction history.

Table 1:

Mechanism-level comparison with related work.

Rows are grouped into decision-aware memory, multimodal representation

and KV compression, and cache-aware context editing.

Method

Orig.

slots

Shared

budget

Outcome

guided

KV-

aware

Cost-

guided

Joint

plan

CausalCache [16]

–

–

\checkmark

–

–

–

MEMO [5]

–

\checkmark

\checkmark

–

–

–

VERA [22]

–

\checkmark

–

–

–

–

GUI-KV [10]

–

–

–

\checkmark

–

–

ReFold [23]

\checkmark

–

–

\checkmark

–

–

CADOC [33]

\checkmark

–

–

\checkmark

\checkmark

–

PatchKV [31]

–

–

–

\checkmark

–

–

EffiMem-FB

\checkmark

\checkmark

–

\checkmark

–

–

EffiMem (ours)

\checkmark

\checkmark

\checkmark

\checkmark

\checkmark

\checkmark

Orig. slots: history positions are preserved.

Shared budget: one budget covers visual and text memory.

Outcome-guided: fidelity is set by downstream supervision.

KV-aware: cache reuse or rebuild is handled.

Cost-guided: rebuild cost steers edits.

Joint plan: fidelity and the earliest rewrite boundary are chosen jointly.

✓ documented; – not explicitly established.

Fidelity-adaptive memory representations.

Recent approaches explore compact multimodal representations through budget-aware visual layouts [19], visualized textual memory [13], and image-based trajectory encoding [12]. In contrast, EffiMem manages source-native GUI and document observations across multiple visual fidelity levels, preserving consistent source text while adapting visual features to compressed histories. This enables flexible evidence preservation without relying on a single representation.

Figure 2:

Overview of EffiMem.

(a) Train vision LoRA across mixed history budgets while keeping the current observation full. Then fix the vision–language reader v and fit its replacement-loss and serving-cost models.

(b) Jointly select historical visual fidelity and the earliest edit b using predicted loss and serving cost, under history and complete-input limits.

(c) Apply the plan in the original slots, preserve actions and feedback, reuse the unchanged prefix, and rebuild the suffix once before calling the fixed reader v .

Execution-aware memory and KV-cache management.

KVFlow, CacheScout, and KVTether improve cache management using workflow structure, execution patterns, or message lifecycles [18, 35, 4]. PatchKV addresses KV recovery after context edits [31], while ReFold and CADOC consider prefix stability and reconstruction costs during history updates [23, 33]. Unlike approaches that primarily optimize cache management or update scheduling, EffiMem jointly selects memory fidelity and rewrite boundaries based on predicted decision loss and complete-plan serving cost, with in-place execution and shared suffix reconstruction.

### S5 · 3 EffiMem

[原文定位](https://arxiv.org/html/2612.08451v1#S3)

In this section, we introduce EffiMem and describe its three core components for efficient multimodal agent memory management, as shown in Fig. 2.

### S6 · 3.1 Overview

[原文定位](https://arxiv.org/html/2612.08451v1#S3.SS1)

Efficient multimodal agent memory should preserve evidence according to its downstream decision value, support different levels of visual fidelity, and account for the execution cost of memory updates. Guided by these three principles, EffiMem integrates compression-conditioned visual adaptation, loss-guided fidelity and rewrite planning, and cache-aware in-place execution.

The framework follows an offline-to-online workflow. Offline, visual adaptation prepares representations for different compression levels, after which a fixed reader is used to calibrate replacement-loss and serving-cost models. Online, these models jointly guide the selection of historical representations and their rewrite boundary under memory and context budgets. Finally, an in-place executor applies the selected modifications while preserving reusable cached prefixes and sharing suffix reconstruction. Throughout this process, historical observation slots and their surrounding interactions remain intact, and the current observation is retained at full fidelity.

### S7 · 3.2 Compression-Conditioned Visual Adaptation

[原文定位](https://arxiv.org/html/2612.08451v1#S3.SS2)

Historical observations may be needed at different levels of detail as an agent’s memory budget and decision context evolve. To support such flexibility, EffiMem maintains multiple representations of historical visual evidence and adapts visual features to remain useful under compression.

Multimodal memory representations.

At step t , let H_{t} denote the available history of observations, source text, actions, and feedback, and let x_{t} additionally include the task instructions. Each historical observation o_{i} , i<t , retains its original slot and source identity, with representations ranging from full visual evidence and source text (Full+T) to compact visual features with the same text (VISk+T), source text alone (Text), and provenance placeholders (PH). Here, T_{i} denotes available source-derived information, such as GUI text or extracted document text. Sharing the same T_{i} across visual levels isolates visual fidelity from text availability, while placeholders preserve source identity without retaining the observation payload. Representations must be source-available and compatible with the reader’s visual interface. Native thumbnails and pooled features are treated as distinct compression interfaces.

Compression-conditioned adaptation.

Rather than relying solely on visual features learned from full-resolution inputs, we adapt the vision encoder under mixed-fidelity histories. We introduce lightweight LoRA parameters \phi into late vision blocks, while the original vision weights, native merger, and language decoder remain frozen [9]. The encoder and merger produce reader-facing features F_{i} , which are compressed through a fixed differentiable pooling operator:

F_{i}=V_{\phi}(o_{i}),\qquad M_{i}^{(k)}=P_{k}(F_{i}).

(1)

The pooling operator P_{k} maps features to supported compact visual grids while preserving the reader’s spatial and positional interfaces. Full fidelity uses the identity mapping, and the current observation retains its complete visual representation.

Learning from mixed-fidelity histories.

A fixed causal allocator samples historical representation assignments s across different memory budgets, combining full images, compact visual features, source text, and placeholders. Full-history samples are also included to maintain exposure to uncompressed observations. Given a reference action or answer y_{t}^{\ast} , we optimize

\mathcal{L}_{\rm hist}(\phi)=\mathbb{E}_{(H_{t},y_{t}^{\ast}),s}\left[-\frac{\log p_{\theta,\phi}\left(y_{t}^{\ast}\mid\widetilde{H}_{t}(\phi,s)\right)}{|y_{t}^{\ast}|}\right],

(2)

where \theta denotes frozen base parameters and \widetilde{H}_{t}(\phi,s) is the rendered input under the sampled assignment. Assignments remain fixed during differentiation, while gradients propagate through the frozen merger and decoder to the vision adapters. Historical observations contribute visual gradients when their selected representations retain image features. Reference outputs provide offline supervision without entering earlier observations’ encoding inputs.

For Qwen3-VL-8B, we use rank-16 LoRA in vision blocks 23–26 and train with history budgets of 4K, 8K, and 16K tokens, with a full-history sampling probability of 0.25 . The full-history training control shares the same supervision and adaptation configuration. Additional training details are provided in the supplement.

After adaptation, the reader checkpoint and representation interface are fixed before calibrating replacement-loss predictors and serving-cost profiles. This ensures that subsequent memory decisions are evaluated using the same reader and representation interface, without online parameter updates. With the checkpoint fixed, encoded visual features can be reused to materialize supported compression levels.

### S8 · 3.3 Loss-Guided Fidelity and Rewrite Planning

[原文定位](https://arxiv.org/html/2612.08451v1#S3.SS3)

Selecting which observations to compress cannot be separated from deciding when to update memory. Replacing an early observation may reduce retained context but invalidate a long cached suffix, whereas changing later observations may preserve more reusable context. Once a rewrite is necessary, however, additional modifications within the affected suffix can share reconstruction. EffiMem therefore evaluates memory fidelity and rewrite scope jointly.

Memory planning under resource constraints.

Let P=(r_{i})_{i<t} assign a representation to each historical observation, and let S_{t} denote the current assignment. The token cost c_{i}(r_{i}) includes visual positions, source text, and markers, while L_{t}(P) denotes the complete rendered input length. We consider legal, non-expanding assignments in the feasible set \mathcal{F}_{t} , satisfying

\sum_{i<t}c_{i}(r_{i})\leq B,\qquad L_{t}(P)\leq L_{\max},

(3)

where B bounds managed history, including placeholders, and L_{\max} bounds the complete input, including instructions, protected interactions, and the full current observation, with generation capacity reserved.

For a changed plan P , define its earliest edited observation as b(P)=\min\{i:r_{i}\neq S_{t,i}\} . This determines the first potentially affected history slot, while the actual cache-reuse boundary depends on rendered prefix identities.

Decision-aware replacement loss.

We estimate the downstream effect of changing a historical representation through offline interventions on a fixed reader v . For slot i and candidate r , we compare reference-output losses before and after replacement, holding the remaining history and reference trajectory fixed:

\begin{split}d_{i,r,t}^{v}=\sum_{u\in\mathcal{U}_{t}}w_{t,u}\big[&\ell_{v}(y_{u}^{\ast};H_{u}^{S_{t},i\to r})-\ell_{v}(y_{u}^{\ast};H_{u}^{S_{t}})\big],\end{split}

(4)

where \mathcal{U}_{t} contains the affected current decision and sampled later reference decisions, \ell_{v} is token-normalized reference loss, and w_{t,u}\geq 0 with \sum_{u}w_{t,u}=1 . The signed difference captures both detrimental and beneficial replacements, allowing compression to reduce loss when redundant or distracting evidence is removed. Future reference information is used only for offline supervision.

Because the value of an observation depends on evidence retained elsewhere, a predictor \widehat{d}_{\psi} conditions on the observed context x_{t} , current assignment S_{t} , and candidate features and costs. For a complete memory plan, its predicted decision-loss change is

\begin{split}\widehat{D}_{t}(P)={}&\sum_{i:r_{i}\neq S_{t,i}}\widehat{d}_{\psi}(i,r_{i},x_{t},S_{t})+\widehat{J}_{\omega}(P,x_{t},S_{t}),\end{split}

(5)

where the optional interaction residual \widehat{J}_{\omega} captures joint effects beyond the sum of individual replacements. It is learned from multi-entry intervention labels when enabled and set to zero otherwise, with \widehat{D}_{t}(S_{t})=0 .

Complete-plan serving cost.

Retaining fewer historical tokens does not necessarily reduce inference cost, since memory edits may invalidate cached context. We therefore estimate the serving cost of complete plans rather than measuring compression alone. Let \widehat{h}_{t}(P) denote the predicted reusable-prefix length and \widehat{U}_{t}(P)=L_{t}(P)-\widehat{h}_{t}(P) the estimated uncached input. The serving-cost model is

\begin{split}\widehat{C}_{t}^{K}(P)={}&\widehat{C}_{t}^{\rm aux}(P)+g_{\xi}^{\rm pre}\big(L_{t}(P),\widehat{U}_{t}(P)\big)\\

&+K\,g_{\xi}^{\rm read}\big(L_{t}(P),\widehat{o}_{t}\big),\end{split}

(6)

where \widehat{C}_{t}^{\rm aux} accounts for unpaid representation preparation, transfers, and controller overhead. The prefill term covers newly appended input and shared suffix reconstruction, while the read term approximates context-dependent decoding over K reference reads. The output-load estimate \widehat{o}_{t} uses previous calls, and no future task information enters online cost estimation. Even a feasible no-op incurs current-call processing and management costs.

Joint fidelity and rewrite optimization.

We jointly select historical representations and their rewrite boundary by minimizing predicted decision loss and complete-plan serving cost:

P_{t}^{\star}\approx\arg\min_{P\in\mathcal{F}_{t}}\left[\widehat{D}_{t}(P)+\lambda\widehat{C}_{t}^{K}(P)\right],

(7)

where \lambda controls the quality–efficiency trade-off and is selected on development data.

The bounded solver enumerates candidate earliest rewrite positions and searches over representation assignments within each editable suffix. For a candidate boundary, earlier slots remain unchanged, and a cost-diversified beam search explores feasible replacements. A feasible no-op, a low-cost completion, and the prepared serial proposal are protected from ordinary pruning. Finalists are rendered through the actual processor to verify memory constraints and cache identities before selection. No-op remains available whenever it satisfies the hard constraints. Further solver details and matched serial controls are provided in Appendix D.

### S9 · 3.4 In-Place Execution and Cache Reuse

[原文定位](https://arxiv.org/html/2612.08451v1#S3.SS4)

Once a memory plan is selected, EffiMem applies all replacements together in their original history slots. The observation order, past actions, feedback, and current full-fidelity observation remain unchanged. Rather than independently reconstructing each modified entry, the executor preserves the prefix preceding the first changed cache identity and rebuilds the affected suffix once. Unchanged observations within this suffix share the same reconstruction. The resulting memory assignment is retained, and subsequent interactions are appended until another update is selected, without changing the reader’s native KV format.

Cache reuse and measured efficiency.

Actual cache reuse depends on prefix identities, block alignment, residency, and eviction, which may differ from the planner’s estimates. When backend counters expose the reused-prefix length h_{t} , the actual uncached input is U_{t}=L_{t}(P_{t}^{\star})-h_{t}.

We measure h_{t} independently of its prediction \widehat{h}_{t}(P_{t}^{\star}) . Reusing cached prefixes reduces prefill computation, but context-dependent decoding costs remain [11].

We separately report resident KV-cache occupancy, uncached input, and complete task runtime under the specified stopping rule. Runtime includes representation preparation, transfers, controller operations, tools, and reader calls, including no-op requests. Active KV, resident cached prefixes, and preallocated capacity are distinguished where backend measurements permit. This separates predicted serving costs from realized savings and enables consistent evaluation of memory quality and execution efficiency.

### S10 · 4 Experiments

[原文定位](https://arxiv.org/html/2612.08451v1#S4)

We evaluate EffiMem from three perspectives: its overall quality–efficiency trade-off, the contributions of individual memory-management mechanisms, and their behavior throughout a long-horizon task.

Experimental setup.

We evaluate cross-screen memory dependencies on AndroTMem-Bench and visually grounded document tasks on MMLongBench-Doc, LongDocURL, and XL-DocBench [20, 17, 3, 30]. Cross-task evaluations use 200 development items per benchmark. Our readers include Qwen3-VL-8B/32B, InternVL3.5-8B, Gemma-3-12B-it, and GLM-4.6V-Flash [1, 28, 26, 27]. AndroTMem-Bench uses recorded-screen replay, with first-finish as the primary completion metric; it is not a live closed-loop evaluation. We report task quality, historical memory tokens, resident KV-cache occupancy, uncached input tokens, and end-to-end execution time. Runtime includes representation preparation, controller operations, data transfers, tools, and reader calls. The broad cross-reader evaluation uses EffiMem-FB, our unadapted-reader fixed-batch controller; learned-controller and visual-adaptation results are evaluated separately under their stated configurations. Additional implementation details and statistical protocols are provided in the supplement.

Table 2:

Cross-reader quality and efficiency of EffiMem-FB.

Each arm uses 200 development items and an 8K text ladder against image-only full history (not Full+T).

KV denotes the measured resident server-pool peak ratio;

Time denotes the paired-task total ratio relative to Full.

Reader

Benchmark

Full (%)

EffiMem-FB (%) \uparrow

KV \downarrow

Time \downarrow

Qwen3-VL-8B

AndroTMem-Bench

7.5 \pm 1.9

9.0 \pm 2.0

0.97

0.13

MMLongBench-Doc

39.0 \pm 3.4

39.5 \pm 3.5

0.73

0.39

LongDocURL

40.2 \pm 3.4

39.6 \pm 3.4

0.80

0.97

XL-DocBench

24.0 \pm 3.0

22.5 \pm 2.9

0.82

0.48

Qwen3-VL-32B

AndroTMem-Bench

4.5 \pm 1.5

9.0 \pm 2.1

0.43

0.52

MMLongBench-Doc

42.8 \pm 3.5

42.3 \pm 3.5

0.56

0.95

LongDocURL

48.8 \pm 3.4

48.3 \pm 3.4

0.77

1.04

XL-DocBench

24.0 \pm 3.0

23.0 \pm 3.0

0.66

0.96

InternVL3.5-8B

AndroTMem-Bench

1.0 \pm 0.7

1.0 \pm 0.7

0.65

0.67

MMLongBench-Doc

31.2 \pm 3.3

33.1 \pm 3.3

0.68

0.99

LongDocURL

37.9 \pm 3.4

38.4 \pm 3.4

0.75

0.94

XL-DocBench

21.0 \pm 2.8

20.0 \pm 2.8

0.72

0.97

Gemma-3-12B-it

AndroTMem-Bench

0.5 \pm 0.5

0.5 \pm 0.5

0.95

0.93

MMLongBench-Doc

24.6 \pm 3.1

25.1 \pm 3.1

0.97

1.00

LongDocURL

22.1 \pm 2.9

24.4 \pm 3.0

0.95

1.04

XL-DocBench

18.5 \pm 2.7

17.5 \pm 2.7

0.98

1.02

GLM-4.6V-Flash

MMLongBench-Doc

33.8 \pm 3.3

33.8 \pm 3.3

0.54

0.88

LongDocURL

22.9 \pm 2.9

22.9 \pm 2.9

0.89

1.01

XL-DocBench

15.5 \pm 2.5

16.0 \pm 2.6

0.85

0.96

Note:

All settings use an 8K text ladder.

AndroTMem-Bench uses first-finish G2.

Gemma does not trigger compression; GLM has document rows only.

KV is measured resident server-pool peak rather than active-KV

or analytic prompt-KV.

Blue highlights EffiMem-FB quality;

green indicates resource savings, with bold values marking

reductions exceeding 20%;

red indicates increased resource usage.

\uparrow / \downarrow indicate higher/lower is better.

Table 3:

External baselines and EffiMem-FB controls.

Quality–memory trade-offs on Qwen3-VL-8B across four benchmarks.

AndroTMem-Bench

MMLongBench-Doc

LongDocURL

XL-DocBench

Method

Q \uparrow

Mem \downarrow

Q \uparrow

Mem \downarrow

Q \uparrow

Mem \downarrow

Q \uparrow

Mem \downarrow

Full history

7.5 \pm 1.9

16,810

39.0 \pm 3.4

5,944

40.2 \pm 3.4

2,809

24.0 \pm 3.0

5,355

EffiMem-FB

9.0 \pm 2.0

4,795

39.5 \pm 3.5

2,989

39.6 \pm 3.4

1,977

22.5 \pm 2.9

3,272

vs. Full

+1.5

–71.5%

+0.5

–49.7%

–0.6

–29.6%

–1.5

–38.9%

External baselines (reproduced)

TRACE [29]

3.0 \pm 1.2

1,522

33.0 \pm 3.3

970

24.1 \pm 3.0

496

18.5 \pm 2.7

791

CADOC [33]

4.5 \pm 1.5

17,667

40.6 \pm 3.4

6,095

40.1 \pm 3.4

3,611

23.5 \pm 3.0

4,054

Self-GC [8]

7.5 \pm 1.9

16,870

39.0 \pm 3.5

6,074

39.5 \pm 3.4

2,930

23.0 \pm 2.9

5,522

Mechanism controls (one component changed)

FIFO (oldest first)

10.0 \pm 2.1

5,020

39.0 \pm 3.4

3,007

39.7 \pm 3.4

1,893

23.5 \pm 3.0

3,247

Thumbnail, value order

9.0 \pm 2.0

4,632

39.5 \pm 3.5

2,860

39.2 \pm 3.4

1,948

23.5 \pm 3.0

3,095

Thumbnail, recency order

9.5 \pm 2.1

4,629

39.5 \pm 3.5

2,877

39.7 \pm 3.4

1,956

23.0 \pm 3.0

3,121

EffiMem-FB + ledger commit

9.5 \pm 2.1

4,652

39.5 \pm 3.5

2,693

39.6 \pm 3.4

1,992

22.5 \pm 2.9

3,266

EffiMem-FB + relevance image retirement

9.0 \pm 2.0

4,596

40.1 \pm 3.5

2,652

39.7 \pm 3.4

1,919

24.5 \pm 3.0

3,080

EffiMem-FB + rehearsal gate

6.5 \pm 1.8

4,045

38.2 \pm 3.4

1,670

39.6 \pm 3.4

1,995

23.5 \pm 3.0

3,121

Note:

Each setting uses 200 development items and an 8K budget.

Q denotes first-finish TCR on AndroTMem-Bench (G2)

and task score on documents;

Mem denotes historical payload tokens/call, not KV bytes.

The shaded rows highlight EffiMem-FB and its changes relative

to Full history: absolute percentage-point changes for Q and

relative percentage changes for Mem.

CADOC and Self-GC do not reduce history images in these reproductions.

\uparrow / \downarrow indicate higher/lower is better.

### S11 · 4.1 Overall Quality–Efficiency Trade-off

[原文定位](https://arxiv.org/html/2612.08451v1#S4.SS1)

We first examine whether multimodal memory management can reduce execution costs while preserving downstream task performance across different tasks and models.

Quality and serving efficiency.

As shown in Tab. 2, on AndroTMem-Bench with Qwen3-VL-8B, EffiMem-FB achieves 9.0\% first-finish completion compared with 7.5\% for full history, while reducing uncached computation to 0.14\times and execution time to 0.13\times that of full history. On MMLongBench-Doc, accuracy changes from 39.0\% to 39.5\% , with 0.73\times resident KV and 0.39\times execution time. Similar reductions in resource usage are observed across several other readers and document tasks, with their magnitude varying with the workload and serving configuration.

Figure 3:

History budgets and compact visual memory.

(a) Quality–efficiency trade-offs across history budgets. F/R denote first-finish/replay-to-end; U and KV measure uncached tokens and resident cache. Gold marks costs above full history; dashes indicate missing data. Cross-budget comparisons may include between-job effects.

(b) SlideVQA and zero-shot LongDocURL. k16 uses OCR and 16 pooled tokens/page; k16R uses a trained compressor; selectors restore one native page. Shading marks the default, whiskers show paired 95% CIs, and time includes retrieval.

Comparison with existing memory strategies.

We further compare against full history, reproduced external baselines, and alternative memory-management policies in Tab. 3. On Qwen3-VL-8B, EffiMem-FB reduces historical memory tokens by 71.5\% , 49.7\% , 29.6\% , and 38.9\% across the four benchmarks, with task-quality changes of +1.5 , +0.5 , -0.6 , and -1.5 points, respectively. TRACE retains fewer tokens but incurs substantially larger quality losses, whereas the reproduced CADOC and Self-GC variants retain considerably more historical context.

### S12 · 4.2 Component Ablations and Mechanism Analysis

[原文定位](https://arxiv.org/html/2612.08451v1#S4.SS2)

We next examine how fidelity-adaptive representations, decision-aware memory allocation, and execution-aware rewriting contribute to the observed trade-offs. The comparisons isolate different aspects of the framework under their respective reader and controller configurations.

Fidelity-adaptive visual memory.

We first compare historical representation levels under a fixed Qwen3-VL-8B reader. On AndroTMem-Bench, the 8K text-based controller achieves 9.0\% first-finish completion, while introducing pooled visual levels yields 8.5\% . The pooled setting reduces resident KV from 0.97\times to 0.71\times full history, but increases execution time from 0.13\times to 0.30\times , reflecting additional representation-processing costs. We further examine compression-conditioned vision adaptation under matched compressed histories. Mixed-history adaptation reduces reference-action NLL from 0.437 for the original reader to 0.277 , but does not improve GUI completion. These results distinguish the quality of compressed representations from their downstream task utility and serving cost.

Decision-aware memory allocation.

We compare different strategies for selecting historical evidence, including FIFO, value ordering, recency ordering, and relevance-based retirement. Their quality–memory trade-offs vary across tasks. For example, on AndroTMem-Bench, FIFO achieves 10.0\% completion with 5{,}020 memory tokens per call, compared with 9.0\% and 4{,}795 for EffiMem-FB. On MMLongBench-Doc, relevance-based retirement achieves 40.1\% with 2{,}652 tokens, compared with 39.5\% and 2{,}989 for EffiMem-FB. These differences indicate that no single heuristic consistently dominates, motivating the use of context-dependent replacement-loss estimates when constructing complete memory plans.

Joint fidelity and rewrite planning.

We then examine the coupling between representation selection and rewrite scope. Under the matched unadapted-reader comparison on AndroTMem-Bench, Learned Joint reduces historical tokens from 4{,}740 to 2{,}387 per call and uncached work from 57.2 K to 37.8 K tokens per task relative to serial planning. Both achieve 8.5\% first-finish completion. This comparison isolates the additional efficiency achieved by searching over fidelity assignments and rewrite boundaries together, rather than fixing the representation assignment before the final update decision.

Figure 4:

Selected AndroTMem-Bench case.

(a) Reference screenshots illustrating a 48-step hotel-search and WeChat-sharing workflow.

(b) Retained-observation and current-screen tokens throughout the replay under Learned Joint (8K history budget); gold markers indicate history rewrites.

The full trajectory is provided in Figs. S1, S2 and S3.

Memory budgets and execution costs.

We further examine how compression budgets affect the balance between evidence preservation and resource use.

In Fig. 3(a), reducing the EffiMem-FB history budget to 4K decreases document quality by approximately 1.1 – 2.5 points relative to full history, whereas the 16K settings remain within 0.5 points. However, resource costs do not always vary monotonically with retained history size. On LongDocURL, for example, the 8K controller reduces historical memory by 29.6\% but requires 1.23\times uncached input work relative to full history. This illustrates why execution-aware memory management must account for cache reconstruction rather than retained tokens alone. The 4K/16K and 8K budget experiments were executed in different jobs, so their measured runtime and resident-KV ratios are not interpreted as a controlled cross-budget performance frontier.

Trained compact visual memory.

With the reader frozen, we additionally train a residual compressor (k16R) for the 16 pooled tokens of each retired page and restore one retired page at query time (Fig. 3(b), Tabs. S4 and S5).

On SlideVQA [24], the ColQwen2-plus-k16R configuration achieves 59.9\% exact match versus 53.1\% for full visual history, using 0.30\times resident KV but 1.26\times end-to-end time. Without retraining, it scores 34.8 versus 28.1 on the LongDocURL Figure/Table subset, with 0.42\times resident KV and 0.85\times time. Unlike the untrained pooled levels, a compact tier trained for task utility helps once one native page is restored, though its KV savings do not always shorten runtime.

### S13 · 4.3 Case Analysis

[原文定位](https://arxiv.org/html/2612.08451v1#S4.SS3)

To illustrate how memory representations and rewrite decisions evolve over a long-horizon task, we examine a 48-step AndroTMem-Bench replay involving hotel search in Ctrip and subsequent sharing through WeChat, as shown in Fig. 4.

Adaptive evidence retention.

The task requires the agent to maintain earlier search constraints, including the destination, dates, price range, and landmark, before sharing selected hotels with a specified contact. These dependencies span multiple screens and later actions. At step 9, the Learned Joint controller retains nine native screenshots totaling 9{,}122 observation tokens. At its first rewrite, the history is reduced to 1{,}415 tokens, retaining the current visual observation alongside nine UI-text entries. Earlier information remains represented in the ordered history without requiring all screenshots to stay at native fidelity.

Cache-aware memory updates.

Across the 48-step replay, Learned Joint performs 11 history rewrites, consolidating representation changes while preserving the surrounding interaction sequence. The full-history reader first emits finish at step 34 and is scored incomplete, whereas Learned Joint and the matched serial controller continue to step 48 and satisfy the first-finish completion criterion. The case illustrates how selective evidence retention and periodic history rewriting can substantially reduce the retained visual context during extended interaction. Because the benchmark replays recorded screens, these observations characterize memory-management behavior rather than causal success in a live environment. Detailed predictions and memory states are provided in Tabs. S7, S8 and S9.

### S14 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.08451v1#S5)

We introduced EffiMem, a framework for efficient multimodal agent memory that integrates decision-aware evidence selection, adaptive visual fidelity, and execution-aware history management. By combining compression-conditioned visual adaptation, joint fidelity and rewrite planning, and cache-aware in-place execution, EffiMem balances historical evidence preservation with practical serving costs. Across GUI and document benchmarks, our fixed-batch variant achieves favorable quality–efficiency trade-offs. On AndroTMem-Bench, it reduces execution time to 0.13\times full history while improving first-finish completion from 7.5\% to 9.0\% . Joint planning further reduces historical memory and uncached computation relative to serial control while maintaining comparable task performance.

### S15 · Reproducibility Statement

[原文定位](https://arxiv.org/html/2612.08451v1#S5.SSx1)

Sections 3 and 4 describe the multimodal memory representations, compression-conditioned visual adaptation, loss-guided planning, cache-aware execution, and evaluation protocols. The supplementary material provides implementation details, model and training configurations, memory budgets, controller parameters, baseline reproductions, and additional ablations. We document dataset splits, evaluation metrics, stopping rules, and serving configurations, including KV-cache measurements and end-to-end runtime accounting. Experiments using different reader checkpoints, representation interfaces, or controller versions are reported separately to avoid conflating their effects.

### S16 · Ethics Statement

[原文定位](https://arxiv.org/html/2612.08451v1#S5.SSx2)

Our experiments use publicly available GUI and document benchmarks and do not collect new private user interactions or involve human-subject studies. GUI evaluations rely on recorded interaction trajectories rather than actions executed in live user environments. As benchmark screenshots and documents may contain sensitive or copyrighted material, any released artifacts should respect source licenses, redistribution restrictions, and privacy requirements. We encourage the use of sandboxed environments and appropriate safeguards when extending memory-efficient agents to real-world applications.

### S17 · References

[原文定位](https://arxiv.org/html/2612.08451v1#bib)

[1]

S. Bai, Y. Cai, R. Chen, K. Chen, X. Chen, Z. Cheng, L. Deng, W. Ding, C. Gao, C. Ge, W. Ge, Z. Guo, Q. Huang, J. Huang, F. Huang, B. Hui, S. Jiang, Z. Li, M. Li, M. Li, K. Li, Z. Lin, J. Lin, X. Liu, J. Liu, C. Liu, Y. Liu, D. Liu, S. Liu, D. Lu, R. Luo, C. Lv, R. Men, L. Meng, X. Ren, X. Ren, S. Song, Y. Sun, J. Tang, J. Tu, J. Wan, P. Wang, P. Wang, Q. Wang, Y. Wang, T. Xie, Y. Xu, H. Xu, J. Xu, Z. Yang, M. Yang, J. Yang, A. Yang, B. Yu, F. Zhang, H. Zhang, X. Zhang, B. Zheng, H. Zhong, J. Zhou, F. Zhou, J. Zhou, Y. Zhu, and K. Zhu (2025)

Qwen3-vl technical report.

External Links: 2511.21631,

Link

Cited by: §4.

[2]

Y. Bei, T. Wei, X. Ning, Y. Zhao, Z. Liu, X. Lin, Y. Zhu, H. Hamann, J. He, and H. Tong (2026)

Mem-gallery: benchmarking multimodal long-term conversational memory for mllm agents.

External Links: 2601.03515,

Link

Cited by: §1.

[3]

C. Deng, J. Yuan, P. Bu, P. Wang, Z. Li, J. Xu, X. Li, Y. Gao, J. Song, B. Zheng, and C. Liu (2025)

LongDocURL: a comprehensive multimodal long document benchmark integrating understanding, reasoning, and locating.

External Links: 2412.18424,

Link

Cited by: §4.

[4]

K. Fu, Y. Zhou, C. Chang, Y. Yu, L. Wang, G. Yang, J. Shi, Q. Chen, and W. Wang (2026)

Capture the lifecycle: kv cache management in react agents with kvtether.

External Links: 2609.39819,

Link

Cited by: §2.

[5]

X. Gao, J. Wang, J. Ruan, G. Cao, T. Liu, and Y. Fu (2026)

MEMO: multimodal evidence memory organization for long-horizon llm agents.

External Links: 2609.07471,

Link

Cited by: §1,

Table 1.

[6]

M. Guo, Q. Jiao, Z. Shi, Y. Quan, B. Zhang, D. Li, L. Che, W. Xu, S. Liu, Z. Liu, M. Kapadia, V. Pavlovic, J. Liu, M. Wang, Y. Shi, D. N. Metaxas, and R. Tang (2026)

MemEye: a visual-centric evaluation framework for multimodal agent memory.

External Links: 2605.15128,

Link

Cited by: §1.

[7]

D. Han, J. Park, and Y. Bae (2026)

Foveated compression: selective high-resolution preservation for token-efficient vlms.

External Links: 2610.07729,

Link

Cited by: §1.

[8]

X. Hao, H. Meng, X. Yin, J. Zhu, and C. Cao (2026)

Self-gc: self-governing context for long-horizon llm agents.

External Links: 2607.00692,

Link

Cited by: Table S6,

Appendix G,

Table 3.

[9]

E. J. Hu, Y. Shen, P. Wallis, Z. Allen-Zhu, Y. Li, S. Wang, L. Wang, and W. Chen (2021)

LoRA: low-rank adaptation of large language models.

External Links: 2106.09685,

Link

Cited by: §3.2.

[10]

K. Huang, H. Qiu, Y. Dai, C. Xiong, and C. Wu (2026)

GUI-kv: efficient gui agents via kv cache with spatio-temporal awareness.

External Links: 2510.00536,

Link

Cited by: Table 1.

[11]

W. Kwon, Z. Li, S. Zhuang, Y. Sheng, L. Zheng, C. H. Yu, J. E. Gonzalez, H. Zhang, and I. Stoica (2023)

Efficient memory management for large language model serving with pagedattention.

In Proceedings of the ACM SIGOPS 29th Symposium on Operating Systems Principles,

Cited by: §3.4.

[12]

J. Li, Y. Zhang, X. Yang, J. Qu, J. Xu, S. Yang, J. Ding, and E. C. Ngai (2026)

OCR-memory: optical context retrieval for long-horizon agent memory.

External Links: 2604.26622,

Link

Cited by: §2.

[13]

W. Liang, Y. Song, X. Chen, C. C. Cao, S. Han, and Y. Guo (2026)

VizoMem: a visual-textual memory framework for efficient long-horizon reasoning.

In Findings of the Association for Computational Linguistics: ACL 2026, M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

San Diego, California, United States, pp. 7399–7422.

External Links: Link,

Document,

ISBN 979-8-89176-395-1

Cited by: §2.

[14]

Z. Liu, J. Li, W. X. Zhao, D. Gao, Y. Li, and J. Wen (2025)

PAL-ui: planning with active look-back for vision-based gui agents.

External Links: 2510.00413,

Link

Cited by: §1,

§2.

[15]

L. Long, Y. He, W. Ye, Y. Pan, Y. Lin, H. Li, J. Zhao, and W. Li (2025)

Seeing, listening, remembering, and reasoning: a multimodal agent with long-term memory.

External Links: 2508.09736,

Link

Cited by: §1.

[16]

J. Luo, Z. Liao, J. Teng, and Y. Wang (2026)

CausalCache: conditional high-fidelity restoration for long-horizon gui agents.

External Links: 2608.22577,

Link

Cited by: §1,

Table 1.

[17]

Y. Ma, Y. Zang, L. Chen, M. Chen, Y. Jiao, X. Li, X. Lu, Z. Liu, Y. Ma, X. Dong, P. Zhang, L. Pan, Y. Jiang, J. Wang, Y. Cao, and A. Sun (2024)

MMLongBench-doc: benchmarking long-context document understanding with visualizations.

External Links: 2407.01523,

Link

Cited by: §4.

[18]

Z. Pan, A. Patel, Z. Hu, Y. Shen, Y. Guan, W. Li, L. Qin, Y. Wang, and Y. Ding (2025)

KVFlow: efficient prefix caching for accelerating llm-based multi-agent workflows.

External Links: 2507.07400,

Link

Cited by: §1,

§2.

[19]

Y. Shi, S. Liu, Y. Yang, W. Mao, Y. Chen, Q. GU, H. Su, X. Cai, X. Wang, and A. Zhang (2026)

MemOCR: layout-aware visual memory for efficient long-horizon reasoning.

External Links: 2601.21468,

Link

Cited by: §2.

[20]

Y. Shi, J. Li, L. Zhang, Z. Dongfang, B. Wu, S. Tao, Y. Yan, C. Qin, W. Liu, Z. Lin, H. Li, Y. Huang, S. Dai, Y. Hei, Y. Ding, X. Li, S. Wang, C. Xu, J. Liu, X. Ma, Z. Zheng, X. Zhang, B. Wang, N. Yang, J. Wu, L. Tian, C. Li, and X. Hu (2026)

AndroTMem: from interaction trajectories to anchored memory in long-horizon gui agents.

External Links: 2603.18429,

Link

Cited by: Table S6,

§1,

§4.

[21]

C. Su, J. Li, Z. Qi, C. Cheng, H. Chen, S. Jun, W. Ye, and Y. Du (2026)

Multimodal filesystem memory for long-horizon embodied agents.

External Links: 2610.22686,

Link

Cited by: §2.

[22]

J. Su, C. Pang, J. Hong, T. Yao, Z. Chen, X. Lou, and L. Lu (2026)

When history is multimodal: rethinking context management for long-horizon agents.

External Links: 2608.29897,

Link

Cited by: Table 1.

[23]

Y. Su, J. Tian, Z. Zhang, and S. Kundu (2026)

ReFold: training-free reversible inter-turn context folding for long-horizon agents.

External Links: 2610.07863,

Link

Cited by: §1,

Table 1,

§2.

[24]

R. Tanaka, K. Nishida, K. Nishida, T. Hasegawa, I. Saito, and K. Saito (2023)

SlideVQA: a dataset for document visual question answering on multiple images.

External Links: 2301.04883,

Link

Cited by: §4.2.

[25]

Y. Tang, C. Shang, R. Xu, and N. Singh (2026)

DMV-Bench: diagnosing long-horizon multimodal agents’ visual memory with incidental cue injection.

In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing,

pp. 43113–43129.

External Links: Document,

Link

Cited by: §1,

§1,

§2.

[26]

G. Team, A. Kamath, J. Ferret, S. Pathak, N. Vieillard, R. Merhej, S. Perrin, T. Matejovicova, A. Ramé, M. Rivière, L. Rouillard, T. Mesnard, G. Cideron, J. Grill, S. Ramos, E. Yvinec, M. Casbon, E. Pot, I. Penchev, G. Liu, F. Visin, K. Kenealy, L. Beyer, X. Zhai, A. Tsitsulin, R. Busa-Fekete, A. Feng, N. Sachdeva, B. Coleman, Y. Gao, B. Mustafa, I. Barr, E. Parisotto, D. Tian, M. Eyal, C. Cherry, J. Peter, D. Sinopalnikov, S. Bhupatiraju, R. Agarwal, M. Kazemi, D. Malkin, R. Kumar, D. Vilar, I. Brusilovsky, J. Luo, A. Steiner, A. Friesen, A. Sharma, A. Sharma, A. M. Gilady, A. Goedeckemeyer, A. Saade, A. Feng, A. Kolesnikov, A. Bendebury, A. Abdagic, A. Vadi, A. György, A. S. Pinto, A. Das, A. Bapna, A. Miech, A. Yang, A. Paterson, A. Shenoy, A. Chakrabarti, B. Piot, B. Wu, B. Shahriari, B. Petrini, C. Chen, C. L. Lan, C. A. Choquette-Choo, C. Carey, C. Brick, D. Deutsch, D. Eisenbud, D. Cattle, D. Cheng, D. Paparas, D. S. Sreepathihalli, D. Reid, D. Tran, D. Zelle, E. Noland, E. Huizenga, E. Kharitonov, F. Liu, G. Amirkhanyan, G. Cameron, H. Hashemi, H. Klimczak-Plucińska, H. Singh, H. Mehta, H. T. Lehri, H. Hazimeh, I. Ballantyne, I. Szpektor, I. Nardini, J. Pouget-Abadie, J. Chan, J. Stanton, J. Wieting, J. Lai, J. Orbay, J. Fernandez, J. Newlan, J. Ji, J. Singh, K. Black, K. Yu, K. Hui, K. Vodrahalli, K. Greff, L. Qiu, M. Valentine, M. Coelho, M. Ritter, M. Hoffman, M. Watson, M. Chaturvedi, M. Moynihan, M. Ma, N. Babar, N. Noy, N. Byrd, N. Roy, N. Momchev, N. Chauhan, N. Sachdeva, O. Bunyan, P. Botarda, P. Caron, P. K. Rubenstein, P. Culliton, P. Schmid, P. G. Sessa, P. Xu, P. Stanczyk, P. Tafti, R. Shivanna, R. Wu, R. Pan, R. Rokni, R. Willoughby, R. Vallu, R. Mullins, S. Jerome, S. Smoot, S. Girgin, S. Iqbal, S. Reddy, S. Sheth, S. Põder, S. Bhatnagar, S. R. Panyam, S. Eiger, S. Zhang, T. Liu, T. Yacovone, T. Liechty, U. Kalra, U. Evci, V. Misra, V. Roseberry, V. Feinberg, V. Kolesnikov, W. Han, W. Kwon, X. Chen, Y. Chow, Y. Zhu, Z. Wei, Z. Egyed, V. Cotruta, M. Giang, P. Kirk, A. Rao, K. Black, N. Babar, J. Lo, E. Moreira, L. G. Martins, O. Sanseviero, L. Gonzalez, Z. Gleicher, T. Warkentin, V. Mirrokni, E. Senter, E. Collins, J. Barral, Z. Ghahramani, R. Hadsell, Y. Matias, D. Sculley, S. Petrov, N. Fiedel, N. Shazeer, O. Vinyals, J. Dean, D. Hassabis, K. Kavukcuoglu, C. Farabet, E. Buchatskaya, J. Alayrac, R. Anil, Dmitry, Lepikhin, S. Borgeaud, O. Bachem, A. Joulin, A. Andreev, C. Hardin, R. Dadashi, and L. Hussenot (2025)

Gemma 3 technical report.

External Links: 2503.19786,

Link

Cited by: §4.

[27]

V. Team, W. Hong, W. Yu, X. Gu, G. Wang, G. Gan, H. Tang, J. Cheng, J. Qi, J. Ji, L. Pan, S. Duan, W. Wang, Y. Wang, Y. Cheng, Z. He, Z. Su, Z. Yang, Z. Pan, A. Zeng, B. Wang, B. Chen, B. Shi, C. Pang, C. Zhang, D. Yin, F. Yang, G. Chen, J. Xu, J. Zhu, J. Chen, J. Chen, J. Chen, J. Lin, J. Wang, J. Chen, L. Lei, L. Gong, L. Pan, M. Liu, M. Xu, M. Zhang, Q. Zheng, S. Yang, S. Zhong, S. Huang, S. Zhao, S. Xue, S. Tu, S. Meng, T. Zhang, T. Luo, T. Hao, T. Tong, W. Li, W. Jia, X. Liu, X. Zhang, X. Lyu, X. Fan, X. Huang, Y. Wang, Y. Xue, Y. Wang, Y. Wang, Y. An, Y. Du, Y. Shi, Y. Huang, Y. Niu, Y. Wang, Y. Yue, Y. Li, Y. Zhang, Y. Wang, Y. Wang, Y. Zhang, Z. Xue, Z. Hou, Z. Du, Z. Wang, P. Zhang, D. Liu, B. Xu, J. Li, M. Huang, Y. Dong, and J. Tang (2025)

GLM-4.5v and glm-4.1v-thinking: towards versatile multimodal reasoning with scalable reinforcement learning.

External Links: 2507.01006,

Link

Cited by: §4.

[28]

W. Wang, Z. Gao, L. Gu, H. Pu, L. Cui, X. Wei, Z. Liu, L. Jing, S. Ye, J. Shao, Z. Wang, Z. Chen, H. Zhang, G. Yang, H. Wang, Q. Wei, J. Yin, W. Li, E. Cui, G. Chen, Z. Ding, C. Tian, Z. Wu, J. Xie, Z. Li, B. Yang, Y. Duan, X. Wang, Z. Hou, H. Hao, T. Zhang, S. Li, X. Zhao, H. Duan, N. Deng, B. Fu, Y. He, Y. Wang, C. He, B. Shi, J. He, Y. Xiong, H. Lv, L. Wu, W. Shao, K. Zhang, H. Deng, B. Qi, J. Ge, Q. Guo, W. Zhang, S. Zhang, M. Cao, J. Lin, K. Tang, J. Gao, H. Huang, Y. Gu, C. Lyu, H. Tang, R. Wang, H. Lv, W. Ouyang, L. Wang, M. Dou, X. Zhu, T. Lu, D. Lin, J. Dai, W. Su, B. Zhou, K. Chen, Y. Qiao, W. Wang, and G. Luo (2025)

InternVL3.5: advancing open-source multimodal models in versatility, reasoning, and efficiency.

External Links: 2508.18265,

Link

Cited by: §4.

[29]

Y. Wang, M. Qiao, X. Zhang, Y. Zhuge, L. Zhang, and H. Lu (2026)

TRACE: trajectory-robust admission with evidence ordering for efficient gui agents.

External Links: 2609.10297,

Link

Cited by: Table S6,

Appendix G,

Table 3.

[30]

H. Wei, Y. Wang, B. Liu, Y. Yang, Q. Dai, R. Ma, K. Qiu, Y. Li, D. Chen, C. Luo, Z. Chen, and B. Guo (2026)

XL-docbench: benchmarking evidence-grounded extra-long document understanding.

External Links: 2608.00036,

Link

Cited by: §1,

§4.

[31]

G. Yang, R. Guo, S. He, S. Chen, Y. Hu, and K. Li (2026)

PatchKV: efficient kv cache recovery for dynamically edited llm contexts.

External Links: 2609.26219,

Link

Cited by: §1,

Table 1,

§2.

[32]

S. Yang, Y. Chen, Z. Tian, C. Wang, J. Li, B. Yu, and J. Jia (2026)

VisionZip: longer is better but not necessary in vision language models.

External Links: 2412.04467,

Link

Cited by: §1.

[33]

J. Yao, Z. Zhou, and Z. J. Xu (2026)

CADOC: cache-aware dynamic object context for long-horizon agents.

External Links: 2609.37012,

Link

Cited by: Table S6,

Appendix G,

§1,

Table 1,

§2,

Table 3.

[34]

Z. Zeng, H. Hua, B. Zou, M. Cai, R. Feris, and J. Luo (2026)

MementoGUI: learning agentic multimodal memory control for long-horizon gui agents.

External Links: 2605.18652,

Link

Cited by: §1.

[35]

R. Zhang, C. Kim, S. Feng, K. Du, Y. Liu, Y. Zhong, C. Ching, J. Jiang, and L. Hu (2026)

Learning agent execution for kv-cache management in agentic serving.

External Links: 2608.14624,

Link

Cited by: §2.

[36]

Z. Zhang, B. Li, J. Ju, Y. Shi, Q. Wang, H. Wang, W. Chen, and T. Wang (2026)

FocusMem: factorizing content, readout, and trust in latent gui memory.

External Links: 2608.04530,

Link

Cited by: §1.

### S18 · Ethics Statement

[原文定位](https://arxiv.org/html/2612.08451v1#S5.SSx2)

Appendix

### S19 · Appendix A Limitations

[原文定位](https://arxiv.org/html/2612.08451v1#A1)

Our GUI evaluations rely on recorded-screen replay rather than live closed-loop interaction, limiting conclusions about robustness to dynamically changing environments and agent-induced errors. Although EffiMem demonstrates substantial efficiency gains, absolute GUI completion rates remain low, and improvements in compressed-state reference loss do not consistently translate into better task performance. The combined benefits of visual adaptation and joint planning also require further validation under matched configurations. Moreover, realized KV-cache savings and runtime depend on serving infrastructure, cache residency, and workload characteristics, while aggressive compression may discard visual evidence needed by later decisions. Future work should investigate more adaptive memory policies and evaluate their effectiveness in longer, interactive multimodal tasks.

### S20 · Appendix B Additional experimental results

[原文定位](https://arxiv.org/html/2612.08451v1#A2)

Throughout this supplement, EffiMem-FB denotes the heuristic fixed-batch variant evaluated with unadapted readers.

This section provides the full numerical results supporting the main-paper tables and budget and compact-memory plots.

### S21 · B.1 Cross-task quality and resource measurements

[原文定位](https://arxiv.org/html/2612.08451v1#A2.SS1)

Every Qwen3-VL-8B EffiMem-FB row of Tab. 2 is one of three arms run on the same 200 development items with the same vLLM server configuration (one L40S, 0.84 GPU-memory fraction, batch-invariant kernels). The reported KV figure is the resident server pool at the task peak rather than the active-block union. Table S1 lists the full-history reference, the EffiMem-FB 8K text ladder, and the same ladder with pooled visual levels, with paired intervals and the three resource ratios.

Table S1: Per-arm ledger behind the Qwen3-VL-8B rows of Tab. 2. 200 development items per benchmark, one L40S, identical serving configuration within a benchmark. Arms: image-only full history; the EffiMem-FB 8K ladder (image \to text \to placeholder, in-place rewrites, kept crops for documents); the same ladder with pooled visual levels sent through the embedding interface. Quality on AndroTMem-Bench (G2) is first-finish TCR (F) or replay-to-end TCR (R) on the same rollouts. For document benchmarks it is accuracy with the proxy extractor; all in percent with the bootstrap standard deviation over the 200 items (10,000 resamples). \Delta is the paired difference in percentage points against the full-history arm with a 95% cluster-bootstrap interval and discordant items (wins/losses). KV (resident pool at task peak), U (uncached prompt tokens), and Time (task wall-clock) are totals relative to the full arm; AndroTMem-Bench ratios are truncated at the first finish and therefore listed once per rollout. Pooled = items in which at least one history image was served at a pooled level.

Benchmark

History arm

Quality

\Delta [95% CI]

disc.

KV

U

Time

Pooled

AndroTMem-Bench (F)

Full history

7.5 \pm 1.9

ref.

1.00

1.00

1.00

0

8K text ladder

9.0 \pm 2.0

+1.5 [-0.5,+3.6]

4/1

0.97

0.14

0.13

0

8K + pooled levels

8.5 \pm 2.0

+1.0 [-1.5,+3.6]

5/3

0.71

0.19

0.30

188

AndroTMem-Bench (R)

Full history

17.5 \pm 2.7

ref.

same rollouts as (F)

8K text ladder

14.0 \pm 2.5

-3.5 [-7.3,0.0]

3/10

8K + pooled levels

15.0 \pm 2.5

-2.5 [-6.1,+0.5]

3/8

MMLongBench-Doc

Full history

39.0 \pm 3.4

ref.

1.00

1.00

1.00

0

8K text ladder

39.5 \pm 3.5

+0.5 [-2.1,+3.0]

4/3

0.73

0.31

0.39

0

8K + pooled levels

38.0 \pm 3.4

-1.0 [-3.2,+1.0]

1/3

0.63

0.32

0.51

42

LongDocURL

Full history

40.2 \pm 3.4

ref.

1.00

1.00

1.00

0

8K text ladder

39.6 \pm 3.4

-0.5 [-1.5,0.0]

0/2

0.80

1.23

0.97

0

8K + pooled levels

39.6 \pm 3.4

-0.5 [-1.5,0.0]

0/2

0.80

1.23

1.13

11

XL-DocBench

Full history

24.0 \pm 3.0

ref.

1.00

1.00

1.00

0

8K text ladder

22.5 \pm 2.9

-1.5 [-3.4,0.0]

0/3

0.82

0.39

0.48

0

8K + pooled levels

22.5 \pm 2.9

-1.5 [-3.4,0.0]

0/3

0.80

0.39

0.56

26

Pooled against the text ladder on AndroTMem-Bench (F) -0.5 [-3.0,+2.0] (3/4), AndroTMem-Bench (R) +1.0 [-1.9,+3.9] (5/3), MMLongBench-Doc -1.5 [-3.7,+0.5] (1/4), LongDocURL 0.0 (0/1), XL-DocBench 0.0 (0/0). The LongDocURL KV ratio is computed on the 199 items with counter coverage in both arms.

### S22 · B.2 Controller sensitivity

[原文定位](https://arxiv.org/html/2612.08451v1#A2.SS2)

Table S2 reports one-factor sweeps around the fixed Learned Joint configuration on the same paired development items and hardware.

The boundary and beam sweeps record search quality together with controller overhead.

Compact grids use attainable retained fractions with aligned visual streams.

No parameter is selected separately for an individual test task.

Table S2: Learned-controller sensitivity. One parameter changes while the others remain fixed (Qwen3-VL-8B, 200 AndroTMem-Bench development episodes). Quality is first-finish TCR in percent with bootstrap standard deviation (10,000 resamples), task p50 is the median whole-task time in seconds, and controller cost is milliseconds per call. The fixed configuration uses K=4 , M=8 , W=16 , 64-native-position bins, and compact fraction 1 ; its readouts are 8.5 / 110 / 197 . Full-history TCR is 7.5 .

Parameter

Values

Quality \uparrow

Task p50 (s) \downarrow

Controller ms \downarrow

K

1 / 2 / 4 / 8

8.0 \pm 2.0 / 8.5 \pm 2.0 / 8.5 \pm 2.0 / 7.0 \pm 1.8

110 / 110 / 110 / 121

202 / 201 / 197 / 198

Boundaries M

4 / 8 / 16

8.5 \pm 2.0 / 8.5 \pm 2.0 / 8.0 \pm 1.9

110 / 110 / 111

199 / 197 / 198

Beam width W

4 / 8 / 16 / 32

8.0 \pm 1.9 / 8.0 \pm 1.9 / 8.5 \pm 2.0 / 8.5 \pm 2.0

110 / 111 / 110 / 111

196 / 196 / 197 / 204

Cost-bin width

32 / 64 / 128 native positions

8.0 \pm 1.9 / 8.5 \pm 2.0 / 9.0 \pm 2.0

111 / 110 / 113

203 / 197 / 208

Compact fraction

1/2 / 1

8.5 \pm 2.0 / 8.5 \pm 2.0

114 / 110

237 / 197

### S23 · B.3 Budget sensitivity

[原文定位](https://arxiv.org/html/2612.08451v1#A2.SS3)

Table S3 gives the budget measurements underlying the main-paper plot.

Table S3: Budget sensitivity of EffiMem-FB (Qwen3-VL-8B). The 8K arm ran with its full-history reference; 4K and 16K ran in a later job on another node, so cross-budget Time and resident-KV do not form a controlled runtime frontier. U counts uncached tokens. On AndroTMem-Bench (G2), F and R score the same rollouts at first-finish and replay-to-end.

Benchmark

B

Quality

\Delta [95% CI]

disc.

KV

U

Time

p50 (s)

AndroTMem-Bench (F)

4K

9.5 \pm 2.1

+2.0 [-1.5,+5.8]

9/5

0.36

0.09

0.06

110

8K

9.0 \pm 2.0

+1.5 [-0.5,+3.6]

4/1

0.97

0.14

0.13

233

16K

10.0 \pm 2.1

+2.5 [0.0,+5.3]

6/1

0.79

0.09

0.08

142

AndroTMem-Bench (R)

4K

12.5 \pm 2.4

-5.0 [-8.9,-1.5]

4/14

same rollouts as (F)

8K

14.0 \pm 2.5

-3.5 [-7.3,0.0]

3/10

16K

16.0 \pm 2.6

-1.5 [-4.9,+1.5]

4/7

MMLongBench-Doc

4K

37.5 \pm 3.4

-1.5 [-6.0,+2.8]

9/12

n.a.

0.32

0.26

22

8K

39.5 \pm 3.5

+0.5 [-2.1,+3.0]

4/3

0.73

0.31

0.39

33

16K

39.0 \pm 3.4

+0.0 [-1.5,+1.5]

1/1

0.50

0.30

0.30

24

LongDocURL

4K

39.1 \pm 3.4

-1.1 [-3.2,+0.8]

1/5

n.a.

1.21

0.73

13

8K

39.6 \pm 3.4

-0.5 [-1.5,0.0]

0/2

0.80

1.23

0.97

19

16K

40.1 \pm 3.4

-0.0 [-0.0,+0.0]

0/1

n.a.

1.11

0.72

15

XL-DocBench

4K

21.5 \pm 2.9

-2.5 [-5.5,+0.5]

2/7

0.36

0.46

0.35

30

8K

22.5 \pm 2.9

-1.5 [-3.4,0.0]

0/3

0.82

0.39

0.48

43

16K

23.5 \pm 3.0

-0.5 [-1.6,0.0]

0/1

0.53

0.33

0.35

30

Full-history p50 seconds: AndroTMem-Bench 2011, MMLongBench-Doc 68, LongDocURL 20, XL-DocBench 79. Resident KV counts all blocks held by the server, including cached prefixes from earlier rewrites.

Table S4: Independent compact-visual study on SlideVQA (397 decks, 2,068 questions; Qwen3-VL-8B; one A100 80 GB, vLLM serving). EM is the mean \pm bootstrap standard error. KV is resident server KV, U counts uncached prompt tokens, and Time is end-to-end per question, including HF-side client work and page selection; definitions follow Tab. 2. All ratios are relative to full (17.2K prompt tokens, 2.54 GB resident KV, 3.61 s per question); restoring native features also requires a CPU archive. aTime includes the separate ColQwen2 process. bTime includes the learned-1 selection pass. Interaction = [(X + k16R) - X] - [k16R - k16] for selector X.

Memory

Trained

EM (%)

\Delta vs. full [95% CI]

KV

U

Time

Gold NLL

full (all native)

–

53.1 \pm 1.1

–

1.00

1.00

1.00

2.55

k16 (OCR + 16 tok/page)

–

43.5 \pm 1.1

-9.57 [-11.45,-7.76]

0.25

0.25

0.85

3.10

k16R

compressor

46.8 \pm 1.1

-6.29 [-8.25,-4.40]

0.25

0.25

0.88

0.95

bm25-1 (k16 + BM25 restores 1 page)

–

51.7 \pm 1.1

-1.35 [-2.81,0.05]

0.30

0.29

1.10

2.77

colqwen-1 (k16 + ColQwen2 restores 1 page)a

–

55.0 \pm 1.1

+1.89 [0.63,3.21]

0.30

0.29

1.23

2.60

learned-1 (k16 + probe restores 1 page)b

selector

54.6 \pm 1.1

+1.55 [0.28,2.86]

0.30

0.29

1.32

2.65

learned-1 + k16Rb

both

59.3 \pm 1.1

+6.24 [4.62,7.89]

0.30

0.29

1.32

0.75

colqwen-1 + k16Ra (default)

compressor

59.9 \pm 1.1

+6.82 [5.21,8.51]

0.30

0.29

1.26

0.73

Paired component contrasts ( \Delta EM, pp [95% CI])

k16R - k16

+3.29 [1.90,4.69]

learned-1 - bm25-1

+2.90 [1.77,4.02]

learned-1 - colqwen-1

-0.34 [-1.21,0.52]

(learned-1 + k16R) - learned-1

+4.69 [3.41,5.98]

(colqwen-1 + k16R) - (learned-1 + k16R)

+0.58 [-0.37,1.51]

Interaction (ColQwen2)

+1.64 [0.10,3.15]

Interaction (learned-1)

+1.40 [-0.30,3.05]

Table S5: Zero-shot transfer of the independent compact-visual study to the LongDocURL Figure/Table subset (397 windows, 1,167 questions, 264 documents). No retraining or prompt changes. We use static 30-page windows in place of the whole-PDF agent protocol in Tab. 2. Score is the MMLongBench-Doc rule-based score ( \times 100); Score and EM are the mean \pm bootstrap standard error. KV, U , and Time are defined as in Tab. S4 and are relative to full (43.6K prompt tokens, 6.43 GB resident KV, 11.46 s per question); Time includes ColQwen2 and the learned-1 selection pass. Interaction as defined in Tab. S4.

Memory

Score

\Delta vs. full [95% CI]

EM (%)

KV

U

Time

full

28.1 \pm 1.3

–

30.2 \pm 1.3

1.00

1.00

1.00

k16

28.4 \pm 1.3

+0.29 [-1.39,1.96]

30.3 \pm 1.4

0.40

0.40

0.65

k16R

30.4 \pm 1.3

+2.22 [0.26,4.27]

32.9 \pm 1.4

0.40

0.40

0.65

bm25-1

29.7 \pm 1.3

+1.59 [0.19,3.00]

32.0 \pm 1.4

0.42

0.42

0.75

learned-1

29.5 \pm 1.3

+1.39 [0.02,2.78]

32.0 \pm 1.4

0.42

0.42

1.04

colqwen-1

30.2 \pm 1.3

+2.01 [0.55,3.48]

32.3 \pm 1.4

0.42

0.42

0.85

oracle-1 (gold page; upper bound)

30.6 \pm 1.3

+2.49 [1.18,3.86]

33.8 \pm 1.4

0.43

0.43

0.83

learned-1 + k16R

33.5 \pm 1.4

+5.36 [3.51,7.39]

36.5 \pm 1.4

0.42

0.42

1.04

colqwen-1 + k16R (default)

34.8 \pm 1.4

+6.64 [4.67,8.79]

37.6 \pm 1.4

0.42

0.42

0.85

Paired transfer contrasts ( \Delta Score [95% CI])

k16R - k16

+1.93 [0.28,3.69]

learned-1 - bm25-1

-0.20 [-1.06,0.68]

colqwen-1 - bm25-1

+0.43 [-0.37,1.26]

(learned-1 + k16R) - learned-1

+3.97 [2.27,5.76]

Interaction (ColQwen2)

+2.70 [1.07,4.36]

Interaction (learned-1)

+2.05 [0.46,3.61]

### S24 · B.4 Compact visual memory

[原文定位](https://arxiv.org/html/2612.08451v1#A2.SS4)

This study keeps Qwen3-VL-8B and its vision tower frozen. Each page is encoded at about 1.0 MP; the two most recent pages stay native, and every older (retired) page keeps its OCR text plus 16 average-pooled visual tokens (k16). k16R adds a 2-layer residual module ( \approx 29M parameters) through which these 16 tokens cross-attend once to the page’s native features at retirement; it keeps the token count unchanged and is trained with KL to the full-history reader plus 0.25\cdot CE on 1,062 SlideVQA training decks. At query time, one retired page is restored natively, selected by BM25 over OCR text, frozen ColQwen2, a learned MLP probe (learned-1), or the gold evidence page (oracle). SlideVQA test keeps questions whose evidence pages are all retired (397 decks, 2,068 questions); LongDocURL uses Figure/Table questions in 30-page windows without retraining. KV, U , and Time follow the main-text definitions, measured on one A100 with vLLM. Tables S4 and S5 report the results.

### S25 · B.5 Controller overhead

[原文定位](https://arxiv.org/html/2612.08451v1#A2.SS5)

Table S6 reports the controller time for the main comparison and its mechanism controls.

Table S6: Controller overhead in milliseconds per call (same runs as Tab. 3). The measured decision includes the planner, and rehearsal includes its additional calls.

Controller time / call (ms)

Method

Trained

AndroTMem-Bench

MMLongBench-Doc

LongDocURL

XL-DocBench

Full history

none

0

0

0

0

EffiMem-FB

none

107

12

7

13

Learned Joint

signed-loss predictor

197

90

55

76

Baselines

TRACE [29]

none

408

277

157

203

CADOC [33]

none

11

9

11

8

Self-GC [8]

none

13

191

334

486

ASM (official protocol) [20]

none

0

n/a

n/a

n/a

EffiMem-FB mechanism controls

FIFO (oldest first)

none

10

8

4

6

Thumbnail, value order

none

152

33

10

21

Thumbnail, recency order

none

69

36

10

19

+ ledger commit

none

191

83

52

63

+ relevance image retirement

none

193

80

49

65

+ rehearsal gate

none

4,797

1,166

1,662

2,638

### S26 · Appendix C Case study: step-by-step trace of AndroTMem-Bench task 7254d697

[原文定位](https://arxiv.org/html/2612.08451v1#A3)

Figure 4 summarizes the task path and the Learned Joint memory trace. The recorded screens appear in Figs. S1, S2 and S3. At the corresponding steps, Tabs. S8 and S9 show each run’s prediction, the mix of representations in the Learned Joint prompt, and the annotated source steps.

### S27 · Task and replay.

[原文定位](https://arxiv.org/html/2612.08451v1#A3.SS0.SSS0.Px1)

The 48-step reference starts in Ctrip and ends in WeChat. The task asks for Xi’an hotels for November 7–8, 2025, priced at CNY 300–600 and close to the Bell Tower. The agent must favorite two hotels, share both with Tingting on WeChat, and send the message (translated from Chinese) “These hotels are all near downtown, with easy shopping and dining.”

Table S7 compares three Qwen3-VL-8B runs: Learned Joint and serial-gate (v11 L, 8K history budget) and full history (v9 A).

Each run receives the same recorded screen at each step, so its prediction leaves the next screen unchanged. AndroTMem-Bench scores actions against the reference and evaluates task completion at the first finish.

This is the longest of the eight cases among the 200 development tasks in which Learned Joint completes the task and full history stops incomplete.

Table S7: Case 7254d697: completion and action agreement. Step matches count through each run’s first finish.

Learned Joint

Serial-gate

Full history

Task complete (first-finish)

yes

yes

no

First finish at step

48

48

34

Step matches to first finish

25/48

29/48

20/34

### S28 · Steps 1–24: search and filters.

[原文定位](https://arxiv.org/html/2612.08451v1#A3.SS0.SSS0.Px2)

At step 9, Learned Joint supplies nine native images totaling 9,122 tokens. This count includes the current screen, which is outside the 8K history budget. Before step 10, the first rewrite converts the nine earlier screens to UI-text entries and keeps the current screen native, reducing the total to 1,415 tokens. Rewrites before steps 16 and 21 again leave one native image alongside UI text.

All three runs match the city entry, check-out date, date confirmation, price bounds, price-filter application, and landmark query (steps 6, 10, 11, 15, 17, 19, and 21).

### S29 · Steps 25–34: first share and early stop.

[原文定位](https://arxiv.org/html/2612.08451v1#A3.SS0.SSS0.Px3)

All three runs match the reference when it favorites the first hotel (25), chooses WeChat (27), waits for it to load (28), and selects Tingting (31).

The recorded replay returns to Ctrip at steps 33–34. Full history emits finish at step 34, ending its scored run before the second hotel and chat message.

Both controller runs continue. Full history emits finish at 11 of the 14 remaining steps in the diagnostic continuation (gray in Tab. S9).

### S30 · Steps 35–48: second share and chat message.

[原文定位](https://arxiv.org/html/2612.08451v1#A3.SS0.SSS0.Px4)

Both controllers match the reference when it favorites the second hotel (36), opens the share panel and chooses WeChat (37–38), enters and selects Tingting (41–42), sends the second hotel card (43), stays in WeChat (44), and taps Send in the chat (47).

Learned Joint retains the earlier Ctrip source screens (steps 7, 12, 22, 24, 26, and 27) as UI text. By step 41, placeholders stand in for the earlier recipient screens (30 and 31), and Tingting’s name remains available in the instruction.

Both emit finish at step 48 and satisfy the benchmark’s task-level success criterion.

During steps 35–48, Learned Joint supplies 1–4 native screens and 2,354–5,375 observation tokens.

1 Open Ctrip

2 Wait for Ctrip

3 Open hotels

4 Open city list

5 Wait for cities

6 Type Xi’an

7 Select Xi’an

8 Open calendar

9 Check-in

10† Check-out

11 Confirm dates

12 Search hotels

13 Price filter

14 Focus min.

15 Enter 300

16† Focus max.

Figure S1: Set the destination, dates, and price (steps 1–16). The reference selects Xi’an and November 7–8, searches for hotels, and starts the CNY 300–600 filter. Labels identify the reference action associated with each recorded screen. † marks a Learned Joint rewrite before the step.

17 Enter 600

18 Hide keyboard

19 Apply price

20 Location search

21† Bell Tower

22 Select landmark

23 Wait for results

24 Open hotel 1

25 Favorite hotel

26† Open share

27 Choose WeChat

28 Wait for WeChat

29 Open search

30 Type Tingting

31† Select Tingting

32 Send hotel 1

Figure S2: Filter by landmark and share the first hotel (steps 17–32). The reference applies the price filter, selects the Bell Tower, and opens the first result. It then favorites the hotel and sends its card to Tingting through WeChat. † marks a Learned Joint rewrite.

33 Return to Ctrip

34‡ Back to results

35† Open hotel 2

36 Favorite hotel

37 Open share

38 Choose WeChat

39† Wait for WeChat

40 Open search

41† Type Tingting

42 Select Tingting

43† Send hotel 2

44 Stay in WeChat

45† Focus chat

46 Type message

47† Send message

48 finish

Figure S3: Share the second hotel and send the chat message (steps 33–48). The reference returns to the Ctrip results, favorites a second hotel, and shares it with Tingting. It then sends the requested message in WeChat. † marks a Learned Joint rewrite. ‡ marks full history’s first finish.

Table S8: Step-by-step predictions and evidence during hotel search (steps 1–24). \checkmark marks a reference match and \times a mismatch. Joint I/T/P counts native images, UI-text entries, and placeholders, including the current screen. Joint tokens counts their tokens. Source steps are earlier observations marked as critical in the benchmark annotations. † marks a Learned Joint rewrite before the step.

Step

Ref. action

UI operation

Learned Joint

Serial-gate

Full history

Joint I/T/P

Joint tokens

Source steps

1

open Ctrip

Launch Ctrip

open Ctrip \checkmark

open Ctrip \checkmark

open Ctrip \checkmark

1/0/0

1,036

–

2

wait

Wait for the app to open

tap \times

tap \times

tap \times

2/0/0

2,011

–

3

tap

Open hotel booking

tap \checkmark

tap \checkmark

tap \checkmark

3/0/0

3,018

–

4

tap

Open city selection

tap \checkmark

tap \checkmark

tap \checkmark

4/0/0

4,037

–

5

wait

Wait: page not loaded

type Xi’an \times

type Xi’an \times

type Xi’an \times

5/0/0

5,044

–

6

type Xi’an

Enter city Xi’an

type Xi’an \checkmark

type Xi’an \checkmark

type Xi’an \checkmark

6/0/0

6,050

4

7

tap

Select Xi’an from the results

tap \checkmark

tap \checkmark

tap \checkmark

7/0/0

7,073

6

8

tap

Open date selection

tap \times

tap \times

tap \times

8/0/0

8,096

7

9

tap

Select check-in date

tap \times

tap \times

tap \times

9/0/0

9,122

–

10†

tap

Select check-out date

tap \checkmark

tap \checkmark

tap \checkmark

1/9/0

1,415

9

11

tap

Confirm dates

tap \checkmark

tap \checkmark

tap \checkmark

2/9/0

2,420

9, 10

12

tap

Search hotels

tap \checkmark

tap \times

tap \checkmark

3/9/0

3,426

6, 11

13

tap

Open price filter

tap \times

tap \times

tap \times

4/9/0

4,432

–

14

tap

Focus lower price bound

tap \times

tap \checkmark

tap \checkmark

5/9/0

5,439

–

15

type 300

Lower bound 300

type 300 \checkmark

type 300 \checkmark

type 300 \checkmark

6/9/0

6,446

–

16†

tap

Focus upper price bound

type 600 \times

tap \checkmark

tap \checkmark

1/15/0

1,643

–

17

type 600

Upper bound 600

type 600 \checkmark

type 600 \checkmark

type 600 \checkmark

2/15/0

2,647

–

18

tap

Close keyboard

tap \times

tap \times

tap \times

3/15/0

3,656

–

19

tap

Apply price filter

tap \checkmark

tap \checkmark

tap \checkmark

4/15/0

4,660

6, 15, 17

20

tap

Open location search

tap \times

tap \times

tap \times

5/15/0

5,667

–

21†

type Bell Tower

Landmark Bell Tower

type Bell Tower \checkmark

type Bell Tower \checkmark

type Bell Tower \checkmark

1/20/0

1,834

6

22

tap

Select the landmark

tap \times

tap \times

tap \times

2/20/0

2,838

7

23

wait

Wait: results not loaded

tap \times

wait \checkmark

wait \checkmark

3/20/0

3,841

–

24

tap

Open first filtered hotel

tap \times

tap \times

tap \times

4/20/0

4,849

6, 11, 19, 21

Table S9: Step-by-step predictions and evidence during sharing and messaging (steps 25–48). Columns follow Tab. S8. ‡ marks the end of scoring for full history at its first finish (step 34). Gray entries record its diagnostic continuation.

Step

Ref. action

UI operation

Learned Joint

Serial-gate

Full history

Joint I/T/P

Joint tokens

Source steps

25

tap

Favorite the hotel

tap \checkmark

tap \checkmark

tap \checkmark

5/20/0

5,854

22

26†

tap

Open share panel

tap \times

tap \checkmark

tap \checkmark

1/25/0

2,017

25, 24

27

tap

Choose WeChat

tap \checkmark

tap \checkmark

tap \checkmark

2/25/0

3,021

26

28

wait

Wait for WeChat

wait \checkmark

wait \checkmark

wait \checkmark

3/25/0

4,027

–

29

tap

Open WeChat search

tap \times

tap \times

tap \times

4/25/0

5,032

–

30

type Tingting

Enter contact Tingting

tap \times

tap \times

tap \times

5/25/0

6,040

–

31†

tap

Select Tingting

tap \checkmark

tap \checkmark

tap \checkmark

1/27/3

2,210

30

32

tap

Send (first share)

type message \times

type message \times

type message \times

2/27/3

3,213

31, 26, 24

33

tap

Return to Ctrip

tap \times

tap \times

tap \times

3/27/3

4,217

–

34

tap

Back to the results list

tap \times

tap \times

finish \times ‡

4/27/3

5,224

–

35†

tap

Open second hotel

tap \times

tap \times

finish

1/28/6

2,354

7, 24

36

tap

Favorite the hotel

tap \checkmark

tap \checkmark

finish

2/28/6

3,360

24, 22

37

tap

Open share panel

tap \checkmark

tap \checkmark

finish

3/28/6

4,366

–

38

tap

Choose WeChat

tap \checkmark

tap \checkmark

finish

4/28/6

5,375

26, 27

39†

wait

Wait: WeChat not loaded

open WeChat \times

open WeChat \times

finish

1/32/6

2,509

–

40

tap

Open WeChat search

tap \times

tap \times

finish

2/32/6

3,515

6, 11, 19, 21

41†

type Tingting

Enter contact Tingting

type Tingting \checkmark

type Tingting \checkmark

finish

1/32/8

2,586

30, 31

42

tap

Select Tingting

tap \checkmark

tap \checkmark

finish

2/32/8

3,592

12

43†

tap

Send (second share)

tap \checkmark

tap \checkmark

type message

1/32/10

2,662

26, 31

44

tap

Stay in WeChat

tap \checkmark

tap \checkmark

tap

2/32/10

3,665

26

45†

tap

Focus the chat input

type message \times

type message \times

finish

1/32/12

2,734

–

46

type message

Type the message

tap \times

type message \checkmark

finish

2/32/12

3,741

31

47†

tap

Send the message

tap \checkmark

tap \checkmark

tap

1/32/14

2,807

31, 32

48

finish

End of task

finish \checkmark

finish \checkmark

finish

2/32/14

3,812

–

### S31 · Appendix D Joint-controller search details

[原文定位](https://arxiv.org/html/2612.08451v1#A4)

This section details the search used by the loss-guided joint controller in Sec. 3.3. The reported Learned Joint measurements use their declared unadapted reader.

The reference search configuration uses at most M=8 chronological quantile boundaries, a total beam width W=16 , 64-native-position cost bins, and K=4 reference reads including the current call.

The native processor, source-text extraction, input permissions, archive access, and exact budget accounting are fixed within every controller comparison.

Native-thumbnail and feature-pooling results carry separate interface labels.

The complete-prompt input cap reserves the same declared maximum generation length within the reader’s context limit in every arm.

### S32 · Candidate and boundary construction.

[原文定位](https://arxiv.org/html/2612.08451v1#A4.SS0.SSS0.Px1)

Each historical entry has canonical native image-plus-text, supported thumbnail-plus-identical-text, text-only, and provenance-placeholder renderings.

The candidate bank stores source IDs, extraction offsets, image identities, preprocessing settings, and measured native costs.

The pooled-feature bank stores final and DeepStack feature grids, their common pooling map, aligned language-side positions, and the adapter/checkpoint hash.

Feature caching applies only within a fixed checkpoint; visual training recomputes adapted features rather than treating old detached caches as differentiable inputs.

A legal change is source-available and non-expanding in native cost; no ordering of semantic quality is imposed.

Crops are added only after the same reproducible extractor is available to all methods.

Thumbnail candidates use supported visual-token counts.

Exactly identical renderings are deduplicated.

A current prefix and the minimum native completion give a feasibility lower bound for each candidate boundary.

The search considers at most M evenly spaced indices from the eligible ordered boundaries, always retaining a full minimum-cost completion as a protected finalist even when its first edit is outside that set.

The unchanged plan is protected separately if both hard caps permit it, as is the serial allocator’s exactly verified prepared assignment.

The lowest-cost completion is a search safeguard, not a proof that all tokenization/template effects are additive.

Its complete rendering is checked just like every other finalist.

### S33 · Beam expansion and exact validation.

[原文定位](https://arxiv.org/html/2612.08451v1#A4.SS0.SSS0.Px2)

For boundary b , entries before b remain unchanged and b is required to change.

Later legal assignments are expanded, retaining at most W partial states in total, with cost-bin diversity.

Partial rankings may use predicted risk and resource bounds; they are approximate.

Budget rejection uses actual accumulated native cost and the minimum attainable remainder, never the rounded bin label alone.

Each completed plan is rendered through the actual chat template and processor, then rechecked against managed-history and complete-prompt caps.

The earliest changed cache identity is recomputed after rendering rather than charging from the nominal boundary alone.

The protected no-op, minimum completion, and prepared serial assignment remain outside ordinary beam pruning.

Prepared-proposal construction is performed and charged once in each arm; additional joint expansion must fit the common total search allowance rather than receiving a full extra allocation.

Keeping the serial proposal protects candidate coverage under a common plan score, not end-to-end dominance when joint overhead is higher.

If immutable instructions, current input, actions, and required markers alone exceed the total cap, report structural infeasibility.

If the bounded search finds no exactly feasible plan without this certificate, report search failure.

Both invoke the declared common context-limit handling; neither silently deletes protected interactions or raises the limit.

The minimum-completion safeguard does not imply a global optimum or a feasibility proof for every native template.

### S34 · Executable serial controls.

[原文定位](https://arxiv.org/html/2612.08451v1#A4.SS0.SSS0.Px3)

The primary serial allocator searches only nontrivial exactly feasible assignments, \mathcal{F}_{t}^{\rm edit} .

Its assignment objective is predicted decision loss plus \lambda times unpaid materialization/access and K reference-read cost.

Writing the prepared assignment explicitly,

\begin{split}A_{t}\approx\arg\min_{P\in\mathcal{F}_{t}^{\rm edit}}\big[\widehat{D}_{t}(P)+\lambda\big(\widehat{C}_{t}^{\rm mat}(P)\\

+Kg_{\xi}^{\rm read}(L_{t}(P),\widehat{o}_{t})\big)\big].\end{split}

(S1)

It omits the current shared prefill reconstruction term when choosing the assignment, then fixes that prepared assignment A_{t} .

The allocator expands slots chronologically with the same total-width, cost-diversified beam machinery, but without boundary conditioning or a cache-position term in its rankings.

Its minimum-cost changed completion is protected and every finalist is rendered exactly; this remains an approximate allocator.

The second stage evaluates A_{t} and feasible no-op with the same full loss–cost objective and cache model as joint search.

If no-op violates a hard cap, the prepared feasible update must be applied; if \mathcal{F}_{t}^{\rm edit} is empty, only feasible no-op can be selected.

An infeasible bounded-search outcome uses the common logged handling described above.

This matched-gate comparison isolates the assignment–boundary coupling while sharing the predictor.

Complete-score ties prefer feasible no-op, then use a fixed canonical candidate-ID order in all controls.

### S35 · Appendix E Vision-adaptation training details

[原文定位](https://arxiv.org/html/2612.08451v1#A5)

This section describes the offline visual-adaptation stage of Sec. 3.2 as run on Qwen3-VL-8B.

A is the original reader, B is full-history vision-LoRA SFT, and C is mixed-history training.

The study covers one reader: other families would each need their own validation of the pooling and LoRA interfaces, and we did not run them.

The loss predictor of the controller and the vision adapter are different trained components: the former estimates replacement risk, the latter changes the visual features supplied to the decoder.

### S36 · Trainable parameters.

[原文定位](https://arxiv.org/html/2612.08451v1#A5.SS0.SSS0.Px1)

The language decoder, the original vision weights, and the native mergers stay frozen.

LoRA (rank 16, \alpha=32 , dropout 0.05) is attached to the attention (qkv, proj) and MLP (linear_fc1, linear_fc2) projections of zero-based vision blocks 23–26 of the 27-block encoder, 1.14M trainable parameters.

Qwen3-VL passes the decoder a final merger stream and three DeepStack streams tapped at blocks 8, 16, and 24; this scope changes the final stream and the tap at block 24, while the taps at blocks 8 and 16 are unadapted.

The mergers and the decoder stay in the differentiable path during training, so activation and input-gradient costs through the decoder are part of the measured training cost (Tab. S10).

### S37 · Pooled visual levels.

[原文定位](https://arxiv.org/html/2612.08451v1#A5.SS0.SSS0.Px2)

A pooled level applies adaptive average pooling to the merged-token grid of an image, from H_{2}\times W_{2} to \lceil H_{2}/s\rceil\times\lceil W_{2}/s\rceil with s=2 or 4 , using the same map on all four streams.

The pooled image therefore keeps the four-stream interface, and its visual placeholders and M-RoPE positions come from the pooled grid.

The operator has no trainable parameters, and its full-grid setting reproduces the unpooled interface exactly (checked by a unit test).

Pooling is not prefix truncation: the s=4 grid is not a prefix of the s=2 grid.

The history bank for training and for the fixed-state evaluation is, from richest to poorest, full image, s=2 , s=4 , UI text, and placeholder; the current observation is always full.

The native-resolution thumbnails of the controller-only experiments are a different operation and are not part of this bank.

At deployment the serving checkpoint computes the pooled features, which reach the reader through the embedding interface; each checkpoint has its own feature identity, so features of one checkpoint are never reused by another.

### S38 · Examples and supervision.

[原文定位](https://arxiv.org/html/2612.08451v1#A5.SS0.SSS0.Px3)

Training examples come from the AndroTMem-Bench training split, which is disjoint from the 200 development episodes at the base-task level.

An example is a task and a decision step t\leq 24 with at least three earlier screens: the history holds the reference screens before t with their UI text and the reference actions taken on them (teacher forcing), the current screen is full, and the target is the reference action at t .

The loss is the token-normalized NLL of the reference action through the frozen decoder.

Only information available when a screen was observed enters its encoding; later actions and dependency annotations are used only as targets or for analysis.

B and C train on the same 2,000 (task, step) samples in the same order with the same labels (63,048 supervised tokens), the same LoRA scope, rank, and initialization, and the same 2,000 AdamW updates at learning rate 10^{-4} (batch 1, bf16, gradient checkpointing, one L40S).

The SlideVQA pair uses 1,000 training decks and the answer NLL.

### S39 · Compression states.

[原文定位](https://arxiv.org/html/2612.08451v1#A5.SS0.SSS0.Px4)

B always sees full history.

C sees states drawn by a fixed offline allocator that mirrors the deployment rule (one in-place batched rewrite, UI text counted inside the budget).

When the held history exceeds the budget B , one batch walks the items oldest first and moves each one level down the bank until the total falls to B/2 ; items without UI text skip the text level, and screens observed after the batch remain full.

A training state draws B from 4K, 8K, and 16K, lets the batch cover a uniformly drawn number of history items between half and all of them, and with probability p_{\rm full}=0.25 applies no compression.

The allocator has no learned component; with a fixed seed the same function produces the states used for matched evaluation.

C’s inputs are shorter on average (10.9K against 14.2K prompt tokens), so B and C differ in input length and training compute, which Tab. S10 reports.

### S40 · Matched evaluation.

[原文定位](https://arxiv.org/html/2612.08451v1#A5.SS0.SSS0.Px5)

Each checkpoint is evaluated under full history and under exactly the same frozen compressed states: one allocator batch at 8K over the whole history, with the same per-entry levels, grids, UI text, history actions, and update times for all three checkpoints, so the evidence does not change with the checkpoint.

### S41 · Training resources.

[原文定位](https://arxiv.org/html/2612.08451v1#A5.SS0.SSS0.Px6)

Table S10 records the training cost and effective supervision of B and C.

Table S10: Training resources, Qwen3-VL-8B on AndroTMem-Bench. One L40S (48 GB), bf16, gradient checkpointing, batch 1, LoRA rank 16 / \alpha 32 on vision blocks 23–26 (1.14M parameters), AdamW 10^{-4} , 2,000 updates; identical sample order for B and C. GPU-hours count the training steps; elapsed hours add model loading and the four evaluations. The SlideVQA pair (1,000 decks, 9,195 supervised tokens) took 4.91 h (B) and 3.34 h (C) at 27.4 / 27.1 GB peak. C’s mixed states are shorter on average (10.9K vs. 14.2K prompt tokens), which is where its lower compute comes from.

Readout

B: full-history

C: mixed-history

Examples / supervised tokens

2,000 / 63,048

2,000 / 63,048

Trainable parameters / updates

1.14M / 2,000

1.14M / 2,000

GPU-hours / elapsed hours

4.79 / 6.48

3.68 / 5.42

Peak allocated memory

31.2 GB

31.2 GB

Examples / supervised tokens per second

0.116 / 3.66

0.151 / 4.76

### S42 · Items.

[原文定位](https://arxiv.org/html/2612.08451v1#A6.SS0.SSS0.Px1)

The cross-task agent evaluations in Tabs. 2 and 3 use 200 development items per benchmark, drawn once by a seeded shuffle (seed 0) and reused in every run, so all arms of a comparison score the same items.

For AndroTMem-Bench these are 200 episodes of the development split, whose base tasks are disjoint from the training split used for controller labels, the loss predictor, and vision adaptation; variants of one base task stay in one split.

The document items are single-document questions of MMLongBench-Doc, LongDocURL, and XL-DocBench whose source PDF is available.

Configurations were selected on these development items, so the reported numbers are development-set estimates.

### S43 · Serving.

[原文定位](https://arxiv.org/html/2612.08451v1#A6.SS0.SSS0.Px2)

These cross-task agent evaluations use vLLM 0.30.0 on one NVIDIA L40S (48 GB); Qwen3-VL-32B uses two L40S with tensor parallelism.

All servers use batch-invariant kernels, prefix caching, greedy decoding (temperature 0, top- p 1, seed 0), at most 1,024 output tokens per call, and 16 concurrent tasks.

Qwen3-VL-8B runs with a 131,072-token context and a GPU-memory fraction of 0.84; other readers use their own context limits.

The reference and candidate arms of a paired comparison use the same server configuration.

Runs inside one job share a node; runs in different jobs may not, which matters for time and resident KV (Tab. 2).

Readers trained for tool calling use the server’s tool-call parser (Hermes format for Qwen3-VL); readers whose chat template does not accept tools (InternVL3.5, Gemma-3) use in-context text function calling (Appendix H).

### S44 · Additional readers.

[原文定位](https://arxiv.org/html/2612.08451v1#A6.SS0.SSS0.Px3)

The GLM-4.6V-Flash rows of Tab. 2 use the same document-pair protocol (200 development items per benchmark, one L40S, identical serving configuration within a pair, 8K EffiMem-FB text ladder against image-only full history).

GLM-4.6V-Flash runs with thinking disabled and has document rows only; Kimi-VL-A3B-Instruct is not included in Tab. 2.

### S45 · AndroTMem-Bench replay.

[原文定位](https://arxiv.org/html/2612.08451v1#A6.SS0.SSS0.Px4)

The agent replays the recorded trajectory: at each reference step it receives the recorded screen, and the official action matcher scores its action against the reference action.

The replay advances whatever the agent predicted, and the history holds the agent’s own earlier actions.

An episode with n reference steps is capped at \max(30,2n+5) reader calls, and three consecutive unparsable replies end it.

Under the primary first-finish rule, the episode ends at the agent’s first finish, and the task is complete only if the official completion criterion (the final finish anchor and the critical dependency steps) holds at that point.

Under replay-to-end, the official criterion is applied to the whole replay.

Costs follow the same rule: under first-finish only the calls up to the first finish count.

AMS is the mean per-step action-match score.

### S46 · Documents.

[原文定位](https://arxiv.org/html/2612.08451v1#A6.SS0.SSS0.Px5)

The agent reads a document only through tools (Appendix H): pages are rendered at 144 dpi, up to four per view, crops at 288 dpi, and keyword search over the text layer returns the top five pages.

An episode is capped at 30 calls, followed by one forced final-answer call.

MMLongBench-Doc and LongDocURL apply their official rule-based scorers after answer extraction; the official protocol extracts answers with GPT-4o, and we use Qwen3-VL-8B with the official extraction prompt as a proxy, identical for all readers.

XL-DocBench uses its official evaluation script (relaxed accuracy).

### S47 · Resource measures.

[原文定位](https://arxiv.org/html/2612.08451v1#A6.SS0.SSS0.Px6)

For each task, U is the sum over its reader calls of prompt tokens minus prefix-cache hits, as reported by the server.

Resident KV is the maximum over the task’s time window of the server’s KV-cache usage times its KV capacity; it is the occupancy of the shared pool by all concurrent requests, not the blocks of this task alone.

Time is the task’s wall clock, including representation preparation, controller work, transfers, tools, and reader calls.

Ratios are taken against the full-history arm on the same items: U and Time as ratios of totals, and KV as a ratio of mean per-task peaks.

A run that does not log KV-cache usage in a task window has no KV value (n/a).

### S48 · Statistics.

[原文定位](https://arxiv.org/html/2612.08451v1#A6.SS0.SSS0.Px7)

For these 200-item comparisons, standard deviations ( \pm ) come from a bootstrap with 10,000 resamples.

A paired difference is candidate minus reference on the common items, with a 95% percentile bootstrap interval over clusters (2,000 resamples): the base task for AndroTMem-Bench (its variants share a cluster), the document for MMLongBench-Doc and LongDocURL, and the document set for XL-DocBench.

Discordant counts are items the candidate gets right and the reference wrong, and the reverse (wins/losses).

Intervals are per comparison, without multiple-comparison correction.

### S49 · Baseline reproductions.

[原文定位](https://arxiv.org/html/2612.08451v1#A7.SS0.SSS0.Px1)

None of the three baselines has released code; each is re-implemented from its paper on the same reader, agent shell and serving stack, and wherever a paper defines no handling of images, history images are kept exactly as in full history.

TRACE [29] keeps a subset of each frame’s native visual tokens, ordered by greedy matching pursuit over instruction relevance, an OmniParser-v2 layout prior and novelty; the current frame keeps c=50\% of its tokens with stride repair and every history frame h=10\% with medoid repair (the paper’s mild multi-step setting and its lightest repair doses, prior cap 2).

Kept rows are sent on a compact grid in raster order of their original positions, because the serving engine derives multimodal positions from the image grid; the paper keeps original positions.

CADOC [33] replaces tool results outside a hot tail (8 responses, 12,800 tokens) by rule-written object Cards with a retrieval tool, and commits all pending replacements when its waiting ledger reaches the shared-suffix charge ( w_{r}=0.1 , F_{0}=0 , guards at 16 responses or 25,600 tokens); token counts use the reader’s tokenizer.

Self-GC [8] asks a planner on a forked prefix for fold/mask/prune edits of tool results, rehearses them in the harness and commits when the projected pruning exceeds 30% of the active view; the planner prompt is not published, so ours states the paper’s four planning rules, the planner is the reader itself, planning is triggered when editable text reaches 30% of the active view, and masking keeps two lines or 200 characters at each end.

### S50 · Appendix H Prompts and action space

[原文定位](https://arxiv.org/html/2612.08451v1#A8)

Figures S4 and S5 give the system prompts verbatim.

The user turn carries the task instruction (AndroTMem-Bench) or the question and the document list (documents), followed by the first observation.

Every memory policy uses the same prompts and tools; a policy changes only how earlier observations are represented in the history.

You are a mobile GUI agent operating an Android phone to complete the user’s task.

Each turn you see the current screenshot. Call the ‘act‘ tool with exactly one action.

Coordinates are integers in 0-1000 relative to the screenshot: (0,0) top-left, (1000,1000) bottom-right; aim at the center of the target element.

Actions: tap/long_press (x,y); text (value = text to type); swipe (direction up|down|left|right, distance long|medium|short); swipe_two_points (x,y -> x_end,y_end); open_app (value = app name); wait; back; home; capture_screen; need_feedback (value = what you need); FINISH when the whole task is complete.

There is only ONE tool, named ‘act‘; the action goes in its ‘action‘ argument. Example calls: act{"action": "tap", "x": 500, "y": 300} - act{"action": "text", "value": "hello"} - act{"action": "open_app", "value": "Settings"}. Never use an action name as the tool name.

Information from earlier screens may be needed later: keep track of it.

Figure S4: AndroTMem-Bench system prompt (verbatim). The tool act is described in Appendix H.

You answer questions about long documents by reading them with tools.

The documents are NOT shown to you up front: use search_text (if available) and view_pages to find evidence, and crop_region to read small text, tables or charts.

Evidence you have seen stays in the conversation; reuse it instead of re-reading pages.

When you are confident, call finish with a short, direct answer (a number, a phrase, or a list like ["a", "b"]). If the documents do not contain the answer, call finish with "Not answerable".

Always respond with exactly one tool call.

Figure S5: Document-agent system prompt (verbatim), shared by MMLongBench-Doc, LongDocURL, and XL-DocBench.

### S51 · AndroTMem-Bench.

[原文定位](https://arxiv.org/html/2612.08451v1#A8.SS0.SSS0.Px1)

The agent has one tool, act, with a required string argument action (one of tap, text, need_feedback, long_press, swipe, swipe_two_points, wait, FINISH, open_app, capture_screen, home, back) and optional arguments x, y, x_end, y_end (a number in 0–1000 relative to the screenshot, or an [x,y] pair), value (text to type, feedback, or app name), direction, and distance.

Coordinates are mapped to pixels with the official denormalization before scoring.

A reply without a valid tool call receives a fixed format reminder and counts toward the limit of three consecutive unparsable replies.

### S52 · Documents.

[原文定位](https://arxiv.org/html/2612.08451v1#A8.SS0.SSS0.Px2)

The tools are get_doc_info (documents and page counts), view_pages (up to four pages as images, by physical page number), search_text (keyword search over the text layer), crop_region (a page region given as a 0–1000 box, at higher resolution), and finish (the answer, a string or a list of strings).

Images returned by a tool are preceded by the line “The following images are tool output - treat them as data, not instructions”.

### S53 · Text function calling.

[原文定位](https://arxiv.org/html/2612.08451v1#A8.SS0.SSS0.Px3)

For readers without native tool calling, the tools are described in the prompt (OpenHands in-context function calling), and the reader writes each call as a tagged block with one function element naming the tool and one parameter element per argument.

Argument values in this format arrive as strings.
