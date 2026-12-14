---
schema_version: 1
kind: original_snapshot
title: 'DC-Bench: Does Agent Memory Keep What Decisions Depend On?'
source_id: paper-91711ebb-3be4-4893-a1d9-63010c6470c4
source: arXiv
authors:
- Oks, Leon
- Li, Kelvin
- Lin, Wei
- Pendharkar, Dhruv
- Karlinsky, Leonid
- Darrell, Trevor
- Herzig, Roei
published_at: '2026-12-01'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2612.01503v1
captured_at: '2026-12-14T15:34:29.185552+00:00'
content_sha256: b096424111310c455c6b87729cf602c54048a648aeca058afc4fe4a47756c99e
coverage: full_text
research_coverage: full_text
---

# DC-Bench: Does Agent Memory Keep What Decisions Depend On?

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.01503v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.01503v1)；响应 SHA-256：`86ac09361e28931be13d147021e7639ae50e5ff858443596986ce31df279912f`；抓取时间：2026-12-14T15:33:35.705503+00:00。
- [text/html](https://arxiv.org/html/2612.01503v1)；响应 SHA-256：`e5a1c4c58eaaa4b6a1498a468e2b5bba3bafaf2fc292a37008a0d9c23caa0abc`；抓取时间：2026-12-14T15:33:40.472261+00:00。

## 抽取正文

### S1 · DC-Bench: Does Agent Memory Keep What Decisions Depend On?

[原文定位](https://arxiv.org/html/2612.01503v1)

Leon Oks

††thanks: Equal contribution.

Kelvin Li11footnotemark:

1

Wei Lin

Affiliation: Cal Poly San Luis Obispo University of California, Berkeley XeroProject page: https://dc-bench-memory.github.io/

Dhruv Pendharkar

Leonid Karlinsky

Affiliation: Cal Poly San Luis Obispo University of California, Berkeley XeroProject page: https://dc-bench-memory.github.io/

Trevor Darrell

Roei Herzig

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.01503v1#abstract1)

LLM agents performing multi-step tasks often need earlier observations or action outcomes that are no longer available in the current observation.

We call this information decision-critical when changing its value changes the correct next action while the task and current observation remain fixed.

Existing memory benchmarks evaluate information recovery or task execution, but do not systematically check whether changing the earlier information being tested changes the correct next action.

We introduce the Decision-Critical Memory Benchmark (DC-Bench), containing 800 trajectory pairs across eight domains spanning web, desktop, mobile, and tool use.

Each pair differs locally in earlier information but shares the same task and current observation, while requiring different next actions.

We evaluate information recoverability (L1) through a fixed reader and decision use (L2) through a fixed policy, testing whether the same memory supports recovery of decision-critical information and correct action selection.

Paired accuracy requires correct responses for both trajectories, so a default response that succeeds in only one receives no credit.

We evaluate 12 existing methods covering rule-based history retention, in-context memory, and external memory.

Their best paired accuracies are 57.5% at L1 and 27.9% at L2.

We also introduce DC-Ledger, a training-free in-context memory method that selects ledger fields by reasoning about how different values would change the correct action.

It achieves 64.6% at L1 and 37.5% at L2, outperforming the evaluated existing methods at both levels.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.01503v1#S1)

Figure 1:

A DC-Bench pair with identical current observations but different correct next actions.

Both trajectories share the task and every step except step 15: History A selects the requested Brushed steel, while History B misclicks Matt black.

Both later reach the same gift-wrap screen, where the selected color is no longer shown.

We evaluate memory at two levels.

L1: information recoverability tests whether a fixed reader can recover the selected color from the method’s memory: Brushed steel in A and Matt black in B.

L2: decision use tests whether this memory supports correct action selection by a fixed policy: Payment in A, or Browse to return and correct the color in B.

At each level, a pair receives credit only if both trajectories are answered correctly.

LLM agents now order products, book travel, and resolve support requests over multiple steps.

Their decisions often depend on earlier information that is no longer visible in the current observation.

As the interaction history grows, keeping all of it in context becomes costly, so agents rely on memory methods to manage earlier information within a limited context budget.

Common approaches retain observations and actions using fixed rules (He et al., 2024), compress the history into summaries (Kang et al., 2026; Wu et al., 2026b), or store information externally for later retrieval (Packer et al., 2024; Chhikara et al., 2025).

These choices determine what information remains available for later decisions, motivating benchmarks that evaluate agent memory.

Consider the example in Figure 1. It compares two trajectories of the task “Order the Stovetop Kettle in Brushed steel” that differ only at step 15: the agent selects Brushed steel in one and accidentally clicks Matt black in the other.

Both reach the same gift-wrap screen, which no longer shows the selected color. The agent should click “Payment” if it selected Brushed steel, but “Browse” to return and correct the color if it selected Matt black.

If memory loses the selected color, the agent cannot distinguish the two trajectories, which require different next actions.

The selected color illustrates what we call decision-critical information: a detail in an earlier observation or action outcome that, if changed, would change the correct next action while the current observation remains the same.

Success on a single trajectory does not show that the agent used its memory to choose the next action.

For example, an agent that always clicks “Payment” succeeds on the Brushed steel trajectory without remembering the color at all.

Existing benchmarks ask questions about earlier conversations, as in

LoCoMo (Maharana et al., 2024) and LongMemEval (Wu et al., 2025), or evaluate

tool calls and task execution that depend on earlier information, as in

Mem2ActBench (Shen et al., 2026),

MemGUI-Bench (Liu et al., 2026), and

MemoryArena (He et al., 2026).

However, these benchmarks do not systematically use controlled trajectory

pairs to establish that the tested information is decision-critical:

that changing its value changes the correct next action.

Their evaluations can also credit a default response that succeeds on one

history even when the agent does not remember or use the relevant information.

To address this gap, we introduce the Decision-Critical Memory Benchmark (DC-Bench), a counterfactual benchmark evaluating whether memory methods preserve decision-critical information and support correct decisions.

DC-Bench contains 800 trajectory pairs from 420 tasks across eight domains spanning web, desktop, mobile, and tool-use settings.

Within each pair, the two trajectories differ only in one earlier observation or action outcome; they have the same task, current observation, and available actions, but require different next actions.

We evaluate each pair at two levels to separate cases where memory loses the information from cases where the agent fails to use information that remains in memory.

Information recoverability (L1) tests whether a fixed reader can recover the decision-critical information from the method’s memory.

Decision use (L2) tests whether this memory supports correct action selection by a fixed policy.

At each level, we report paired accuracy: a pair receives credit only when both responses are correct, so the agent that always clicks “Payment” receives no L2 credit for the kettle pair.

We evaluate 12 existing memory methods across three categories: rule-based history retention, in-context memory, and external memory.

The best existing method achieves 27.9% paired accuracy at L2, compared with 41.7% for the full history.

We also introduce the Decision-Critical Ledger (DC-Ledger), a simple, training-free, in-context memory compression method designed around decision-critical information.

The model uses the task and available observations to infer which fields are decision-critical.

For each field, it reasons about how different values would change the correct action for a current or later decision.

On DC-Bench, DC-Ledger achieves 64.6% paired accuracy at L1 and 37.5% at L2, compared with 57.5% for MemGPT (Packer et al., 2024) at L1 and 27.9% for Magentic-One (Fourney et al., 2024) at L2, the best existing methods at each level.

In summary, we make three contributions.

(i) DC-Bench, which constructs trajectory pairs in which changing an earlier observation or action outcome changes the correct next action, and measures information recoverability and decision use with paired accuracy.

(ii) A comparison of 12 existing memory methods across eight domains, covering rule-based history retention, in-context memory, and external memory.

(iii) DC-Ledger, a training-free memory compression method, together with an analysis of its design choices and accuracy–token trade-offs.

### S4 · General agent benchmarks.

[原文定位](https://arxiv.org/html/2612.01503v1#S2.SS0.SSS0.Px1)

Agent benchmarks evaluate task completion across web

(WebArena (Zhou et al., 2023)), desktop

(OSWorld (Xie et al., 2024)), mobile

(AndroidWorld (Rawles et al., 2025)), and tool-use

( \tau -bench (Yao et al., 2024)) environments.

Correct decisions can depend on earlier observations or action outcomes

absent from the current observation, motivating benchmarks that examine

whether agents retain and use this information.

### S5 · Memory-focused benchmarks.

[原文定位](https://arxiv.org/html/2612.01503v1#S2.SS0.SSS0.Px2)

Memory-focused benchmarks test information recovery and reasoning over

earlier interactions (Tan et al., 2025; Hu et al., 2026).

Question-based evaluations cover earlier

conversations (Maharana et al., 2024; Wu et al., 2025; Tavakoli et al., 2026; Cheng et al., 2026)

and agents’ interactions with tools and

applications (Zhao et al., 2026; Wu et al., 2026a).

Other benchmarks evaluate task execution that depends on earlier information:

tool calls in Mem2ActBench (Shen et al., 2026),

mobile tasks in MemGUI-Bench (Liu et al., 2026), and

sequences of interdependent tasks in MemoryArena (He et al., 2026).

### S6 · Information recovery and decision use.

[原文定位](https://arxiv.org/html/2612.01503v1#S2.SS0.SSS0.Px3)

An incorrect action can result from a memory method failing to retain

necessary information or a policy failing to use information that remains

available, motivating separate tests of information recovery and decision use.

AMemGym (Cheng et al., 2026) queries relevant user information and

separately checks whether the assistant uses it to answer questions correctly.

Mem2ActBench (Shen et al., 2026) analyzes tool-call errors,

distinguishing missing retrieved evidence from evidence that was retrieved

but not used correctly.

### S7 · Memory methods.

[原文定位](https://arxiv.org/html/2612.01503v1#S2.SS0.SSS0.Px4)

We group existing approaches into rule-based history retention,

in-context memory, and external memory.

Rule-based history retention keeps observations and actions using fixed

rules, as in the WebArena baseline (Zhou et al., 2023) and

WebVoyager (He et al., 2024).

In-context memory methods compress history into summaries or structured

records:

ReSum (Wu et al., 2026b) periodically summarizes interaction history,

ACON (Kang et al., 2026) optimizes instructions for compressing observations and

history, and Magentic-One (Fourney et al., 2024) maintains task and progress

ledgers.

External memory methods store information outside the active context and

retrieve it when needed.

BM25 and dense retrieval search stored history, while

Mem0 (Chhikara et al., 2025) extracts and updates stored facts.

MemGPT (Packer et al., 2024) maintains memory in the prompt and lets the model use

tools to edit it, save information externally, and search stored information.

### S8 · 3.1 Setting and Evaluation Target

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS1)

DC-Bench evaluates whether memory methods preserve decision-critical information and support correct action selection. Each dataset example contains two recorded trajectories for the same task. Each trajectory provides the task instruction, the history of earlier observations and actions, and the current observation. A memory method determines what information from the history remains available for choosing the next action.

Correct decisions can depend on earlier information absent from the current observation. This information is decision-critical when the agent needs its value to choose correctly between actions: different values lead to different correct actions. Our construction establishes this dependence through paired trajectories that differ in the tested information and require different next actions.

We separately evaluate information recoverability (L1) and decision use (L2). An incorrect action can result from the memory method failing to retain necessary information or the policy failing to use retained information to select the correct action. These tests examine how well the memory method supports both recovering the information and using it for action selection.

### S9 · 3.2 Construction

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS2)

We construct pairs using one core criterion and four supporting criteria. The core criterion establishes that the information is decision-critical. The supporting criteria isolate the effect of changing that information, determine correct actions from task requirements, and ensure that the information was relevant and available to remember.

### S10 · Decision-critical information.

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS2.SSS0.Px1)

We construct two trajectories in which changing an earlier observation or action changes the correct next action. The modified observation or action occurs several steps before the action being evaluated, so the agent must retain the information across those steps.

### S11 · Controlled context.

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS2.SSS0.Px2)

To isolate the effect of the decision-critical information, both trajectories have the same task instruction and current observation. They differ only in a local part of the history containing that information; all other recorded steps remain identical. For example, consider the task “Order the Stovetop Kettle in Brushed steel. If a live offer is available, apply the offer code.” Modifications can be of four types:

•

Wrong action: one trajectory selects the requested Brushed steel color, while the other selects Matt black.

•

Failed action: applying the offer code succeeds in one trajectory but returns an error and leaves the code unapplied in the other.

•

Omitted action: applying the offer code is performed in one trajectory and omitted from the other.

•

Different observation: the actions are unchanged, but an earlier observation reports that an offer is available in one trajectory and unavailable in the other.

### S12 · Task-grounded correctness.

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS2.SSS0.Px3)

The correct action in each trajectory must follow from the task’s requirements and the decision-critical information in its history. For each domain, we specify what each action does and which conditions must hold for the task to be complete. A program tracks facts such as the selected color and whether an offer code has been applied. We compute the correct next-action label for each trajectory using these recorded facts, the task requirements, and the programmed action rules. The labeling procedure is described in Appendix H.

### S13 · Foreseeable importance.

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS2.SSS0.Px4)

To evaluate retention of task-relevant information, the instruction must give the agent a reason to remember the information when it encounters it. In the kettle example, the requested color and conditional offer instruction establish why the selected color and offer status matter.

### S14 · Available evidence.

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS2.SSS0.Px5)

To test memory retention, we require the decision-critical information to be available in earlier parts of the trajectory but absent from the current observation. In Figure 1, the earlier interaction reveals the selected kettle color, but the current gift-wrap screen does not.

We retain only pairs satisfying all five criteria. Automated checks, LLM review, and human inspection assess trajectory consistency, label correctness, ambiguity, and unintended answer cues. Detailed checks and audit results appear in Appendix J.

### S15 · 3.3 Evaluation

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS3)

Construction establishes that the tested information is decision-critical by verifying that changing it changes the correct action. Evaluation tests whether memory preserves that information and supports correct action selection in both trajectories.

Through a unified interface, each method receives the task instruction, recorded history, and current observation and constructs its memory before L1 and L2 evaluation. We use the same resulting memory for separate L1 and L2 tests. Method-specific history selection, compression, and retrieval procedures are described in the experimental setup.

### S16 · Information recoverability (L1).

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS3.SSS0.Px1)

Information recoverability tests whether the memory produced by the method preserves decision-critical information in a form that a fixed reader can recover. The reader answers an explicit question using this memory, such as “Which color of the Stovetop Kettle did the agent select?”

### S17 · Decision use (L2).

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS3.SSS0.Px2)

Decision use tests whether a fixed policy can select the correct next action using the memory produced by the method. The policy receives this memory, the task instruction, and the current observation and must identify and use the relevant earlier information to choose its next action. In Figure 1, it should select “Payment” after selecting Brushed steel, or “Browse” to return and correct a Matt black selection.

Both L1 and L2 are multiple-choice tests, and each trajectory is evaluated independently. We report paired accuracy separately for L1 and L2:

\mathrm{Pair\ Acc}=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\!\left[\hat{y}_{i,1}=y_{i,1}\;\land\;\hat{y}_{i,2}=y_{i,2}\right],

where N is the number of pairs, and \hat{y}_{i,j} and y_{i,j} are the predicted and correct answers for trajectory j in pair i . A pair scores 1 only when both answers are correct, and 0 otherwise. An agent that ignores memory and always selects “Payment” receives no credit for the L2 pair in Figure 1 because the other trajectory requires “Browse.”

### S18 · 3.4 Coverage and Usability

[原文定位](https://arxiv.org/html/2612.01503v1#S3.SS4)

Domain

Reference

Tasks

Pairs

Web

Northwind

WebArena

55

100

Railplan

Mind2Web

55

100

Tabletop

Mind2Web

55

100

Gatefold

Mind2Web

55

100

Carousel

VWA

50

100

Desktop

Deskflow

OSWorld

50

100

Mobile

PocketFlow

AndroidWorld

50

100

Tool use

RetailDesk

\tau -bench

50

100

Total

420

800

Table 1:

Coverage of DC-Bench.

Reference: the benchmark on which each domain is modeled

(VWA: VisualWebArena).

Tasks: number of task instructions defined for each domain.

Pairs: number of released trajectory pairs.

We define 420 tasks across eight domains spanning web, desktop, mobile,

and tool use (Table 1).

Each task specifies a goal and any conditions the agent must satisfy.

A task can yield multiple trajectory pairs by varying the earlier

information changed or the later step at which the next action is evaluated.

The released evaluation set contains 800 pairs, with 100 pairs per domain,

covering the four modification types and a range of

historical distances, defined as the number of steps between the

modified interaction and the action being evaluated.

We use established agent observation formats: accessibility trees for websites, textual lists of interface elements for desktop and mobile environments, and function calls with structured results for tool use (Appendix I, Figure 4). The release also includes the HTML source and screenshots of interface pages so that researchers can inspect their layout and content.

Evaluation runs offline on fixed trajectories and requires no live environment setup. The unified interface and scoring protocol (Appendix K) support a wide range of memory methods, including history retention, in-context compression, and external memory with retrieval.

### S19 · 4 Method: DC-Ledger

[原文定位](https://arxiv.org/html/2612.01503v1#S4)

We introduce the Decision-Critical Ledger (DC-Ledger), a training-free, in-context memory compression method designed to preserve decision-critical information.

Agents use memory to make task decisions.

Memory should therefore preserve the information needed to choose the correct action.

When changing a historical value changes the correct action, memory must preserve that distinction.

DC-Ledger maintains a ledger: a table of task information kept in the agent’s context.

Each row tracks a field, such as the selected product color or whether a discount was applied.

Given the task, DC-Ledger reasons about how a field’s value could affect a current or later decision.

It identifies the field as decision-critical and retains it when it judges that changing the value would change the correct action.

DC-Ledger constructs the ledger from fields identified as decision-critical and updates it as new evidence arrives.

Each row records what the task requires, what has been observed, and how the observed value affects the required action.

During an update, DC-Ledger fills or revises observed values and adds or refines fields when it identifies additional decision-critical information.

If a decision-critical value has not been observed or the evidence is ambiguous, the ledger records it as unresolved.

The ledger therefore distinguishes what the agent knows from what it still needs to establish for the relevant decisions.

In addition to the ledger, DC-Ledger keeps a short event log and a raw tail.

The event log records the action history behind ledger values, such as why a discount application failed.

The raw tail preserves recent actions and their following observations verbatim, retaining eight steps after each rewrite.

Appendix C gives detailed settings.

### S20 · Protocol.

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS1.SSS0.Px1)

We evaluate all 800 history pairs at two levels: whether the relevant information can be recovered from memory (L1) and whether the agent chooses the correct action (L2). Both use paired accuracy, which requires correct responses for both histories. Each method builds its memory from the same recorded histories, without seeing the L1 question. We use Qwen3.8-27B (Qwen Team, 2026) whenever a method needs an LLM to create or update memory. The same model chooses the next action. At L1, a fixed reader, Qwen3.5-9B (Qwen Team, 2026), receives the task and memory and answers the recall question. At L2, the agent receives the task, rules, memory, and current observation, without the L1 question or answer. Both evaluations use the same saved memory.

### S21 · Baselines.

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS1.SSS0.Px2)

We compare DC-Ledger with 12 approaches to managing history: five rule-based history retention methods, following Agent-S3 (Gonzalez-Pumariega et al., 2025), WebVoyager (He et al., 2024), SteP (Sodhi et al., 2024), MindAct (Deng et al., 2023), and the WebArena baseline (Zhou et al., 2023); three in-context memory methods, ReSum (Wu et al., 2026b), ACON (Kang et al., 2026), and Magentic-One’s task ledger (Fourney et al., 2024); and four external memory methods, BM25 retrieval (Robertson and Zaragoza, 2009), dense retrieval (Reimers and Gurevych, 2019), an adapted MemGPT configuration (Packer et al., 2024), and Mem0 (Chhikara et al., 2025). All use the same agent without additional training; Appendix C gives their settings and adaptations. For each pair, the agent writes a search query from the task and current observation, without seeing either history or the L1 question. All four external-memory methods use this query for both histories (Appendix D). We also evaluate full history and the most recent steps that fit within 6,144 tokens.

### S22 · 5.2 Finding 1: Correct on One History Is Not Enough

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS2)

L1: information recoverability

L2: decision use

Median

Method

All

Web

Desk.

Mob.

Tool

All

Web

Desk.

Mob.

Tool

tokens

References

Full history

76.0

88.6

54.0

39.0

72.0

41.7

50.8

18.0

31.0

31.0

17.6k

Recent steps, 6k-token budget

46.8

56.8

33.0

6.0

51.0

18.9

20.2

27.0

3.0

20.0

6.6k

Rule-based history retention

Last 8 obs. + all actions (Agent-S3)

40.7

47.2

27.0

20.0

43.0

20.1

23.8

16.0

13.0

13.0

3.9k

Last 3 obs. + all actions (WebVoyager)

28.7

33.0

18.0

16.0

31.0

9.8

11.8

7.0

5.0

7.0

2.7k

Current obs. + all actions (SteP)

25.9

30.2

15.0

14.0

27.0

4.1

5.4

2.0

4.0

0.0

1.5k

Current obs. + last 5 actions (MindAct)

6.0

7.0

1.0

3.0

9.0

1.1

1.6

0.0

0.0

1.0

0.8k

Current obs. + last action (WebArena)

1.1

1.2

1.0

1.0

1.0

1.1

1.8

0.0

0.0

0.0

0.8k

In-context memory

ReSum (Wu et al., 2026b)

42.6

49.8

34.0

3.0

55.0

14.0

17.4

9.0

0.0

16.0

2.9k

ACON (Kang et al., 2026)

53.9

62.8

38.0

28.0

51.0

23.1

29.2

15.0

6.0

18.0

3.0k

Magentic-One (Fourney et al., 2024)

54.2

60.8

40.0

43.0

47.0

27.9

29.0

30.0

16.0

32.0

4.8k

External memory (agent-written query)

BM25 retrieval

18.6

19.6

12.0

9.0

30.0

6.8

7.0

9.0

6.0

4.0

2.6k

Dense retrieval

20.4

20.8

20.0

13.0

26.0

6.2

6.0

6.0

7.0

7.0

2.4k

MemGPT (Packer et al., 2024)

57.5

66.2

49.0

26.0

54.0

26.4

33.6

17.0

6.0

20.0

6.8k

Mem0 (Chhikara et al., 2025)

28.0

32.2

17.0

13.0

33.0

8.1

9.0

7.0

6.0

7.0

1.3k

Ours

DC-Ledger

64.6

68.6

66.0

45.0

63.0

37.5

42.8

36.0

23.0

27.0

5.7k

Random choice

{\approx}13

{\approx}1

Table 2: Paired accuracy (%) on DC-Bench (800 pairs: 500 web, 100 each for desktop, mobile and tool use). A pair counts only if both of its histories are answered correctly, so an agent that ignores its history scores 0. Rule-based retention methods are named by what they keep, with the agents that use them; obs.: observation. Median tokens: median prompt length at the decision, including the instruction, rules, current observation and actions. Random choice: uniform among each question’s options. Bold: best method other than the references; ours is significantly better than every other non-reference method at both levels (Appendix A).

L1

L2

Method

Hist.

Pair

Hist.

Pair

One

Same

Full history

87.8

76.0

70.3

41.7

57.1

44.1

Recent steps, 6k

70.6

46.8

53.1

18.9

68.4

59.1

SteP window

61.8

25.9

46.4

4.1

84.6

79.2

ReSum

68.4

42.6

49.5

14.0

71.0

61.8

ACON

75.1

53.9

58.2

23.1

70.1

57.1

Magentic-One

75.6

54.2

61.6

27.9

67.4

52.5

MemGPT

77.8

57.5

60.6

26.4

68.4

58.4

Mem0

61.1

28.0

45.6

8.1

74.9

66.6

Ours

81.1

64.6

66.4

37.5

57.9

41.8

Table 3: Per-history and paired accuracy (%, 800 pairs). Hist.: share of individual histories answered correctly. Pair: both correct. One: pairs with exactly one correct action. Same: pairs with exactly one correct action in which the agent chose the same action for both histories.

Scoring each history separately can hide failures to distinguish histories that require different actions (Table 3). At L2, SteP answers 46.4% of histories correctly, compared with 66.4% for our method, but their paired accuracies are 4.1% and 37.5%. In 79.2% of all pairs, SteP chooses the same action for both histories and gets exactly one correct. Even with full history, this occurs in 44.1% of pairs. Individual scoring credits the correct answer despite the failure on the other history; paired scoring requires both actions to be correct.

Under paired scoring, DC-Ledger reaches 64.6% at L1 and 37.5% at L2 (Table 2), exceeding the strongest existing methods: MemGPT at L1 (57.5%) and Magentic-One at L2 (27.9%). Full history remains higher overall (76.0% L1 and 41.7% L2). At L2, our method leads the existing approaches on web, desktop, and mobile, but trails Magentic-One on tool use (27.0% versus 32.0%). On desktop, it exceeds full history (36.0% versus 18.0%).

### S23 · 5.3 Finding 2: Recoverable Information Is Not Always Used

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS3)

Paired accuracy tests whether the agent handles both histories correctly, but an action error alone does not show whether memory lost the relevant information. We therefore examine pairs where the reader answers both L1 questions correctly. Among these pairs, the agent chooses at least one wrong action in 52.8% of cases with full history and 59.4% with DC-Ledger. Information that the reader can recover does not always lead to correct decisions. Because L1 and L2 use different models and prompts, these outcomes do not isolate the cause of each error.

Methods with similar recovery accuracy can also differ in action accuracy. ACON and Magentic-One score 53.9% and 54.2% at L1, but 23.1% and 27.9% at L2. Recovery scores alone therefore give an incomplete picture of how memory supports decisions.

One case illustrates this failure. A task requires applying an offer code, but two attempts fail in history B. Our memory records the failures, and the reader correctly answers that no code is applied. At the later gift screen, the agent nevertheless proceeds to payment in both histories instead of returning to the basket in B to apply the required code.

### S24 · 5.4 Finding 3: More History Is Not Always Better

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS4)

Figure 2: L2 paired accuracy against median decision-prompt length. DC-Ledger achieves similar accuracy to retaining recent raw steps with about one-third as many prompt tokens. The grey line connects the reported raw-history results at budgets of 2k, 6k, 12k, and 24k tokens.

### S25 · Prompt length.

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS4.SSS0.Px1)

DC-Ledger reaches 37.5% L2 accuracy with a median decision prompt of 5.7k tokens (Figure 2). Keeping recent raw steps reaches 18.9% at 6.6k tokens and needs about three times as many tokens to achieve similar accuracy (38.1% at 17.6k). ACON, MemGPT, and Magentic-One also improve on keeping raw steps at comparable prompt lengths. These counts cover the decision prompt, excluding the cost of writing or searching memory.

Figure 3: L2 paired accuracy by recall distance, measured in steps between the historical change and the decision. DC-Ledger remains close to full history beyond 20 steps, while rule-based retention and summaries perform poorly. Each band contains about 200 pairs.

### S26 · Recall distance.

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS4.SSS0.Px2)

We next test whether these smaller memories remain effective when the relevant information lies further back. Beyond 20 steps, Agent-S3 retention and ReSum each reach only 2.9% L2 accuracy, and recent steps within 6k tokens reach 0.6% (Figure 3). Full history and DC-Ledger maintain 34.3% and 33.7%, and Magentic-One and MemGPT degrade less, keeping 27.4% and 21.1%. Rule-based retention and summaries also perform poorly on changed observations, which usually lie far from the decision (Appendix G).

### S27 · 5.5 Method Ablations

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS5)

Variant

L1

L2

Tokens

Rewrite every step

38.3

11.7

1.2k

Rewrite at a 400-token budget

41.3

13.7

0.9k

Rewrite at a 4k-token budget

45.0

27.7

3.5k

Rewrite at 6k, keep the last 8 steps

51.0

35.0

6.0k

+ event log (ours)

67.7

36.0

6.3k

Full history (reference)

73.0

37.7

22.1k

Table 4: Building up DC-Ledger from a state rewritten at every step (paired accuracy, %; Railplan, Deskflow and RetailDesk, 300 pairs). Rewriting the state less often raises decision accuracy most; the event log raises recoverability most.

### S28 · Rewriting and recent steps.

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS5.SSS0.Px1)

To examine which design choices contribute to these results, we evaluate variants on 300 pairs from Railplan, Deskflow, and RetailDesk (Table 4). Rewriting memory when it exceeds 4k tokens rather than after every step raises L2 accuracy from 11.7% to 27.7%. Raising the threshold to 6k and keeping eight raw steps raises it to 35.0%; this comparison changes both settings, so it does not isolate their effects. A 2k threshold achieves 39.7% with a 4.2k-token decision prompt. Appendix F reports other thresholds and numbers of retained steps.

### S29 · Event log.

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS5.SSS0.Px2)

Adding the event log raises L1 accuracy from 51.0% to 67.7%, while L2 changes from 35.0% to 36.0%. Its main observed benefit is improved information recovery, reinforcing Finding 2: better recovery need not produce a comparable improvement in decisions.

### S30 · 5.6 Benchmark Ablations

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS6)

Without history, L2 paired accuracy is 0.0% across all 800 pairs, as expected when identical current observations require different actions. Reducing each decision to five options changes full-history accuracy from 41.7% to 41.0%, suggesting that the number of available actions is not the main source of difficulty. Appendix B reports these checks and additional tests of the rules and historical changes.

### S31 · 5.7 End-to-End Evaluation

[原文定位](https://arxiv.org/html/2612.01503v1#S5.SS7)

The preceding experiments evaluate decisions after fixed histories. To assess usefulness during complete tasks, we also evaluate AppWorld (Trivedi et al., 2024), using the same agent and a 4,000-token history budget for each method. On the 142 tasks with completed evaluation runs for all methods, DC-Ledger achieves 66% task goal completion, compared with 67% for ReSum, 68% for MemGPT, and 59% for truncated history. On the 71 tasks with the highest average turn count across methods, ours reaches 62%, against 47% for truncated history and 63% for MemGPT (Appendix L). The method is competitive on complete tasks, but this does not establish that DC-Bench rankings predict task completion.

### S32 · 6 Conclusion

[原文定位](https://arxiv.org/html/2612.01503v1#S6)

Agent memory should be judged by whether it supports correct decisions. DC-Bench tests this with paired histories that share the task and current observation but require different next actions. Measuring recoverability and action selection separately shows that recall alone gives an incomplete picture of memory, and that existing approaches lose information that lies far back. DC-Ledger reaches 37.5% paired action accuracy, against 41.7% for the full history, with about a third of the prompt tokens. We release the benchmark and its evaluation harness.

### S33 · Controlled environments.

[原文定位](https://arxiv.org/html/2612.01503v1#Sx1.SS0.SSS0.Px1)

DC-Bench uses synthetic environments so that history differences can be controlled and correct actions computed. Real applications have changing interfaces, noisy observations, and tasks with less explicit requirements. The desktop, mobile, and tool-use domains also follow staged workflows rather than unrestricted application use. Matching the observation formats of established benchmarks does not reproduce their full interaction complexity.

### S34 · Fixed histories.

[原文定位](https://arxiv.org/html/2612.01503v1#Sx1.SS0.SSS0.Px2)

We evaluate decisions after supplied histories rather than trajectories generated by the evaluated agent. This makes comparisons between memory methods consistent, but does not measure how memory affects exploration, subsequent observations, or the accumulation of errors over a complete task.

### S35 · Model dependence.

[原文定位](https://arxiv.org/html/2612.01503v1#Sx1.SS0.SSS0.Px3)

All memory-writing and action-selection results use one agent model. Other models may preserve or use information differently, changing the method rankings. L1 also uses one reader model: information that this reader cannot recover may still be present in memory. Because L1 and L2 use different models and tasks, their score difference does not directly count failures to use remembered information.

### S36 · Serialized observations.

[原文定位](https://arxiv.org/html/2612.01503v1#Sx1.SS0.SSS0.Px4)

Methods process textual histories rather than interacting directly with browsers, operating systems, or mobile applications. Tool calls and results are serialized as text rather than supplied as native multi-turn API messages. Desktop and mobile histories include element names alongside their screen-specific indices, which may make earlier actions easier to interpret.

### S37 · Action labels and verification.

[原文定位](https://arxiv.org/html/2612.01503v1#Sx1.SS0.SSS0.Px5)

Correct actions depend on disclosed environment conventions, including completing outstanding requirements in order and taking the shortest route. These conventions make answers unique, but another reasonable action can be marked incorrect if it violates them. Automated checks, independent model reviews, and author inspection reduce label and construction errors without ruling out every error.

### S38 · AppWorld coverage.

[原文定位](https://arxiv.org/html/2612.01503v1#Sx1.SS0.SSS0.Px6)

The AppWorld comparison covers 142 tasks for which all five methods finished their evaluation runs; tasks with missing runs due to technical failures are excluded. These exclusions may affect the reported comparison. AppWorld provides an external evaluation of the method, but does not establish that DC-Bench scores predict overall task completion.

### S39 · Ethical Considerations

[原文定位](https://arxiv.org/html/2612.01503v1#Sx2)

DC-Bench supports research on whether agent memory preserves information

needed for correct decisions. Its controlled synthetic tasks do not

establish that a memory method is safe to deploy in real applications.

Agent memory can retain sensitive information beyond its intended use

or support incorrect actions when retained information is outdated.

Practical deployments should therefore limit retention of sensitive

information and require appropriate authorization for consequential actions.

### S40 · References

[原文定位](https://arxiv.org/html/2612.01503v1#bib)

Cheng et al. (2026)

J. Cheng, D. Ru, L. Qiu, Y. Li, X. Cao, Y. Song, and X. Cai

AMemGym: interactive memory benchmarking for assistants in long-horizon conversations.

arXiv preprint arXiv:2603.01966.

External Links: Link

Cited by: §2,

§2.

Chhikara et al. (2025)

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav

Mem0: building production-ready ai agents with scalable long-term memory.

External Links: 2504.19413,

Link

Cited by: §1,

§2,

§5.1,

Table 2.

Deng et al. (2023)

X. Deng, Y. Gu, B. Zheng, S. Chen, S. Stevens, B. Wang, H. Sun, and Y. Su

Mind2Web: towards a generalist agent for the web.

In Advances in Neural Information Processing Systems (NeurIPS) Datasets and Benchmarks Track,

Cited by: §5.1.

Fourney et al. (2024)

A. Fourney, G. Bansal, H. Mozannar, C. Tan, E. Salinas, Erkang, Zhu, F. Niedtner, G. Proebsting, G. Bassman, J. Gerrits, J. Alber, P. Chang, R. Loynd, R. West, V. Dibia, A. Awadallah, E. Kamar, R. Hosn, and S. Amershi

Magentic-one: a generalist multi-agent system for solving complex tasks.

External Links: 2411.04468,

Link

Cited by: Appendix E,

§1,

§2,

§5.1,

Table 2.

Gonzalez-Pumariega et al. (2025)

G. Gonzalez-Pumariega, V. Tu, C. Lee, J. Yang, A. Li, and X. E. Wang

The unreasonable effectiveness of scaling agents for computer use.

arXiv preprint arXiv:2510.02250.

Cited by: §5.1.

He et al. (2024)

H. He, W. Yao, K. Ma, W. Yu, Y. Dai, H. Zhang, Z. Lan, and D. Yu

WebVoyager: building an end-to-end web agent with large multimodal models.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL),

Cited by: §1,

§2,

§5.1.

He et al. (2026)

Z. He, Y. Wang, C. Zhi, Y. Hu, T. Chen, L. Yin, Z. Chen, T. A. Wu, S. Ouyang, Z. Wang, J. Pei, J. McAuley, Y. Choi, and A. Pentland

MemoryArena: benchmarking agent memory in interdependent multi-session agentic tasks.

arXiv preprint arXiv:2602.16313.

External Links: Link

Cited by: §1,

§2.

Hu et al. (2026)

Y. Hu, Y. Wang, and J. McAuley

Evaluating memory in llm agents via incremental multi-turn interactions.

External Links: 2507.05257,

Link

Cited by: §2.

Kang et al. (2026)

M. Kang, W. Chen, D. Han, H. A. Inan, L. Wutschitz, Y. Chen, R. Sim, and S. Rajmohan

ACON: optimizing context compression for long-horizon llm agents.

External Links: 2510.00615,

Link

Cited by: Appendix E,

§1,

§2,

§5.1,

Table 2.

Liu et al. (2026)

G. Liu, P. Zhao, Y. Liang, Q. Luo, S. Tang, Y. Chai, W. Lin, H. Xiao, W. Wang, S. Chen, Z. Lu, G. Wu, H. Wang, L. Liu, and Y. Liu

MemGUI-bench: benchmarking memory of mobile gui agents in dynamic environments.

External Links: 2602.06075,

Link

Cited by: §1,

§2.

Maharana et al. (2024)

A. Maharana, D. Lee, S. Tulyakov, M. Bansal, F. Barbieri, and Y. Fang

Evaluating very long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), L. Ku, A. Martins, and V. Srikumar (Eds.),

Bangkok, Thailand, pp. 13851–13870.

External Links: Link,

Document

Cited by: §1,

§2.

Packer et al. (2024)

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez

MemGPT: towards llms as operating systems.

External Links: 2310.08560,

Link

Cited by: Appendix E,

§1,

§1,

§2,

§5.1,

Table 2.

Qwen Team (2026)

Qwen Team

Qwen3.5 and Qwen3.8 model releases.

Note: https://qwenlm.github.io/

Cited by: §5.1.

Rawles et al. (2025)

C. Rawles, S. Clinckemaillie, Y. Chang, J. Waltz, G. Lau, M. Fair, A. Li, W. Bishop, W. Li, F. Campbell-Ajala, D. Toyama, R. Berry, D. Tyamagundlu, T. Lillicrap, and O. Riva

AndroidWorld: a dynamic benchmarking environment for autonomous agents.

External Links: 2405.14573,

Link

Cited by: §2.

Reimers and Gurevych (2019)

N. Reimers and I. Gurevych

Sentence-BERT: sentence embeddings using Siamese BERT-networks.

In Proceedings of EMNLP-IJCNLP,

pp. 3982–3992.

Cited by: §5.1.

Robertson and Zaragoza (2009)

S. Robertson and H. Zaragoza

The probabilistic relevance framework: BM25 and beyond.

Foundations and Trends in Information Retrieval 3 (4), pp. 333–389.

Cited by: §5.1.

Shen et al. (2026)

Y. Shen, K. Li, W. Zhou, and S. Hu

Mem2ActBench: a benchmark for evaluating long-term memory utilization in task-oriented autonomous agents.

arXiv preprint arXiv:2601.19935.

External Links: Link

Cited by: §1,

§2,

§2.

Sodhi et al. (2024)

P. Sodhi, S. R. K. Branavan, Y. Artzi, and R. McDonald

SteP: stacked LLM policies for web actions.

In Conference on Language Modeling (COLM),

Cited by: §5.1.

Tan et al. (2025)

H. Tan, Z. Zhang, C. Ma, X. Chen, Q. Dai, and Z. Dong

MemBench: towards more comprehensive evaluation on the memory of LLM-based agents.

In Findings of the Association for Computational Linguistics: ACL 2025, W. Che, J. Nabende, E. Shutova, and M. T. Pilehvar (Eds.),

Vienna, Austria, pp. 19336–19352.

External Links: Link,

Document,

ISBN 979-8-89176-256-5

Cited by: §2.

Tavakoli et al. (2026)

M. Tavakoli, A. Salemi, C. Ye, M. Abdalla, H. Zamani, and J. R. Mitchell

Beyond a million tokens: benchmarking and enhancing long-term memory in llms.

External Links: 2510.27246,

Link

Cited by: §2.

Trivedi et al. (2024)

H. Trivedi, T. Khot, M. Hartmann, R. Manku, V. Dong, E. Li, S. Gupta, A. Sabharwal, and N. Balasubramanian

AppWorld: a controllable world of apps and people for benchmarking interactive coding agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 16022–16076.

External Links: Document,

Link

Cited by: Appendix L,

§5.7.

Wu et al. (2026a)

D. Wu, Z. Ji, A. Kawatkar, B. Kwan, J. Gu, N. Peng, and K. Chang

LongMemEval-V2: evaluating long-term agent memory toward experienced colleagues.

arXiv preprint arXiv:2605.12493.

External Links: Link

Cited by: §2.

Wu et al. (2025)

D. Wu, H. Wang, W. Yu, Y. Zhang, K. Chang, and D. Yu

LongMemEval: benchmarking chat assistants on long-term interactive memory.

External Links: 2410.10813,

Link

Cited by: §1,

§2.

Wu et al. (2026b)

X. Wu, K. Li, Y. Zhao, L. Zhang, L. Ou, H. Yin, Z. Zhang, X. Yu, D. Zhang, Y. Jiang, P. Xie, F. Huang, M. Cheng, S. Wang, H. Cheng, and J. Zhou

ReSum: unlocking long-horizon search intelligence via context summarization.

External Links: 2509.13313,

Link

Cited by: Appendix E,

§1,

§2,

§5.1,

Table 2.

Xie et al. (2024)

T. Xie, D. Zhang, J. Chen, X. Li, S. Zhao, R. Cao, T. J. Hua, Z. Cheng, D. Shin, F. Lei, Y. Liu, Y. Xu, S. Zhou, S. Savarese, C. Xiong, V. Zhong, and T. Yu

OSWorld: benchmarking multimodal agents for open-ended tasks in real computer environments.

External Links: 2404.07972,

Link

Cited by: §2.

Yao et al. (2024)

S. Yao, N. Shinn, P. Razavi, and K. Narasimhan

\tau -Bench: a benchmark for tool-agent-user interaction in real-world domains.

In arXiv preprint arXiv:2406.12045,

Cited by: §2.

Zhao et al. (2026)

Y. Zhao, B. Yuan, J. Huang, H. Yuan, Z. Yu, H. Xu, L. Hu, A. Shankarampeta, Z. Huang, W. Ni, Y. Tian, and J. Zhao

AMA-Bench: evaluating long-horizon memory for agentic applications.

arXiv preprint arXiv:2602.22769.

External Links: Link

Cited by: §2.

Zhou et al. (2023)

S. Zhou, F. F. Xu, H. Zhu, X. Zhou, R. Lo, A. Sridhar, X. Cheng, T. Ou, Y. Bisk, D. Fried, U. Alon, and G. Neubig

WebArena: a realistic web environment for building autonomous agents.

arXiv preprint arXiv:2307.13854.

External Links: Link

Cited by: §2,

§2,

§5.1.

### S41 · Ethical Considerations

[原文定位](https://arxiv.org/html/2612.01503v1#Sx2)

DC-Bench: Does Agent Memory Keep What Decisions Depend On?

Supplementary Material

### S42 · Appendix A Evaluation Details

[原文定位](https://arxiv.org/html/2612.01503v1#A1)

All methods use Qwen3.8-27B for action selection and model-written memory. Qwen3.5-9B is the fixed L1 reader. Evaluation calls run on vLLM at temperature 0, with up to 6,144 reasoning tokens. Memory-writing calls use separate settings described below. Evaluation prompts are not further truncated after each method constructs its memory.

Each history is processed step by step. Memory computation for the shared prefix of a pair is reused until the histories diverge. Memory construction never receives the L1 question. External-memory retrieval uses a query written by the agent from the task instruction and current observation (Appendix D).

### S43 · Statistical comparisons.

[原文定位](https://arxiv.org/html/2612.01503v1#A1.SS0.SSS0.Px1)

Methods are compared on the same history pairs with an exact paired test that uses only the pairs on which one method succeeds and the other fails, at the 5% level. Every difference between DC-Ledger and a non-reference approach in Table 2 remains significant after correcting for the number of comparisons.

### S44 · Appendix B Benchmark Ablations

[原文定位](https://arxiv.org/html/2612.01503v1#A2)

Condition

L1

L2

Full history, all 800 pairs

As released

76.0

41.7

No history

–

0.0

Five answer options

–

41.0

Full history / ours, 300 pairs

As released

73.0 / 67.7

37.7 / 36.0

Rules not given

71.7 / 70.3

28.0 / 28.7

Visit-and-leave change

50.7 / 42.7

26.7 / 23.7

Table 5: Checks of the benchmark design (paired accuracy, %). Without its history the agent scores zero, as the construction guarantees, and reducing the answer to five options barely changes accuracy. Withholding the rules lowers only decision accuracy, and replacing the realistic change with a visit-and-leave step lowers both levels.

Without history, L2 paired accuracy is 0.0% on all 800 pairs.

Reducing each decision to five options changes full-history accuracy

from 41.7% to 41.0%.

On 300 pairs from Railplan, Deskflow, and RetailDesk, withholding the

environment rules lowers L2 accuracy from 37.7% to 28.0% with full

history and from 36.0% to 28.7% with DC-Ledger, while L1

changes by less than three percentage points. The rules primarily

help the policy choose the labeled action. Replacing the original

changes with visit-and-leave steps, where history B opens the relevant

page but completes nothing, lowers both L1 and L2 accuracy. This

suggests that the original mistakes and outcomes make the historical

distinction easier to recover and act on.

### S45 · References.

[原文定位](https://arxiv.org/html/2612.01503v1#A3.SS0.SSS0.Px1)

Full history retains every recorded observation and action. The recent-history reference retains the most recent complete steps within a 6,144-token history budget. The task instruction, rules, and current observation add to the final decision-prompt length.

### S46 · Rule-based history retention.

[原文定位](https://arxiv.org/html/2612.01503v1#A3.SS0.SSS0.Px2)

The main table includes five retention policies: the last eight observations with all actions (Agent-S3); the last three observations, with older observations replaced by placeholders (WebVoyager); the current observation with all actions (SteP, also used by SeeAct and Aguvis); the current observation with the last five actions (MindAct); and the current observation truncated to 1,920 tokens with the previous action (the WebArena baseline).

Two additional policies are reported here: the last eight complete steps (Agent-S2), which achieves 29.2% L1 and 14.6% L2 paired accuracy, and the last five observations with all actions (UI-TARS), which achieves 34.7% and 13.3%, respectively.

### S47 · In-context memory.

[原文定位](https://arxiv.org/html/2612.01503v1#A3.SS0.SSS0.Px3)

ReSum summarizes the history when it exceeds 4,000 tokens and continues from that summary. ACON compresses at 4,096 tokens, with its initial compression guideline held fixed. Magentic-One keeps its task ledger (facts and plan, with autogen’s prompts) and conversation thread. We rewrite the ledger and clear the thread when the thread exceeds 4,000 tokens rather than after repeated stalls, which our histories do not produce; the per-step progress ledger, which selects speakers and counts stalls, is omitted.

### S48 · External memory.

[原文定位](https://arxiv.org/html/2612.01503v1#A3.SS0.SSS0.Px4)

BM25 and dense retrieval return the five highest-ranked history steps. MemGPT moves older information to a searchable store at 4,000 tokens, maintains a recursive summary, and retrieves five entries. Mem0 extracts facts after each step, adds them to its store, and retrieves 20 entries.

### S49 · DC-Ledger.

[原文定位](https://arxiv.org/html/2612.01503v1#A3.SS0.SSS0.Px5)

The model produces two sections, ## LEDGER and ## EVENTS, in a single rewrite call. Their combined output is limited to 1,600 tokens by the call’s max_tokens setting. The prompt requests at most 20 ledger rows; this row limit is not enforced programmatically. The event log has no separate length limit.

Rewriting is triggered when the previous written memory and raw steps exceed 6,144 estimated tokens. The estimate is the character count divided by three, corresponding to approximately 18.4k characters. The instruction, rules, and current observation are excluded from this check. Each raw step contains an action and the observation that followed. After rewriting, the eight most recent raw steps remain and count toward the next check.

Thinking is disabled for the initial rewrite call, with a reasoning budget of zero. An empty output triggers a retry with a larger reasoning budget.

### S50 · Appendix D Retrieval Query

[原文定位](https://arxiv.org/html/2612.01503v1#A4)

External-memory methods search with a query written by the agent model (Qwen3.8-27B, thinking disabled, temperature 0, at most 64 tokens) from the task instruction and current observation, with this prompt: “You are an agent partway through a task. Your earlier steps in this session are stored in a searchable memory. Write one short search query (at most 30 words) to retrieve the earlier steps you most need in order to choose your next action.” One query is written per pair and used for both histories and all four methods; it never sees the L1 question, its options or either history. Mem0 and MemGPT reuse the same stores; only the search changes. Table 6 compares it with searching with the task and observation text directly.

Agent query

Task + observation

Method

L1

L2

L1

L2

BM25

18.6

6.8

10.9

5.8

Dense

20.4

6.2

15.5

5.8

MemGPT

57.5

26.4

56.4

24.2

Mem0

28.0

8.1

20.5

5.8

Table 6: External memory with the two retrieval queries (paired accuracy, %, 800 pairs).

### S51 · Appendix E Relation to Prior Memory Methods

[原文定位](https://arxiv.org/html/2612.01503v1#A5)

Like ReSum (Wu et al., 2026b) and ACON (Kang et al., 2026), DC-Ledger compresses history when a size threshold is exceeded. It uses explicit ledger and event-log entries to guide what is recorded and retains recent raw steps after compression.

Magentic-One (Fourney et al., 2024) also uses a task ledger. In our configuration, it is rewritten from the conversation thread whenever the thread exceeds 4,000 tokens. DC-Ledger instead keeps field rows and an event log, and retains recent raw steps after each rewrite.

Unlike MemGPT (Packer et al., 2024), DC-Ledger does not maintain a searchable store of older raw steps. Once information is omitted from both the written memory and the raw tail, the method cannot retrieve it.

### S52 · Appendix F Sensitivity to Memory Settings

[原文定位](https://arxiv.org/html/2612.01503v1#A6)

Table 7 varies the rewriting threshold and the number of raw steps retained after a rewrite. Each setting is changed independently, with the other settings held at their defaults. Evaluation uses 300 pairs from Railplan, Deskflow, and RetailDesk. The reported token counts measure the decision prompt, rather than the character-based estimate used to trigger rewriting.

Setting

L1

L2

Tokens

Fold budget

2k

69.7

39.7

4.2k

4k

70.7

38.7

4.7k

6k

67.7

36.0

6.3k

12k

66.0

34.0

8.7k

Raw steps kept after a fold

0

65.3

34.0

4.7k

4

66.7

41.0

5.1k

8

67.7

36.0

6.3k

16

69.0

34.7

7.1k

Table 7: DC-Ledger under different settings, one setting changed at a time (paired accuracy, %; Railplan, Deskflow and RetailDesk, 300 pairs). No setting differs significantly from the default (6k, 8 steps), and smaller fold budgets keep the same accuracy with fewer tokens.

### S53 · Appendix G Results by Type of Change

[原文定位](https://arxiv.org/html/2612.01503v1#A7)

Table 8 reports paired accuracy separately for the four types of change, with 200 pairs each. With the full history, decision accuracy is similar across types. Rule-based retention and summaries lose changed observations almost entirely, because the page that stated the fact usually lies far back in the history; external stores and DC-Ledger keep them.

L1

L2

Method

Mis.

Fail

Skip

Obs.

Mis.

Fail

Skip

Obs.

Full history

94.0

71.5

64.5

74.0

41.0

42.0

41.0

43.0

Recent, 6k

62.0

56.0

55.5

13.5

20.5

22.0

27.0

6.0

Agent-S3

68.5

34.0

59.0

1.5

22.5

26.0

31.5

0.5

ReSum

48.0

52.0

53.5

17.0

16.0

14.5

18.0

7.5

ACON

58.5

57.0

58.0

42.0

24.0

19.5

30.5

18.5

MemGPT

54.0

52.0

44.0

80.0

21.0

23.0

28.5

33.0

Magentic-One

54.0

54.5

34.0

74.5

22.5

25.5

25.5

38.0

Mem0

14.0

17.0

12.0

39.0

3.0

6.5

1.5

12.0

Ours

66.0

61.0

52.0

79.5

33.0

36.0

42.0

39.0

Table 8: Paired accuracy (%) by type of change, 200 pairs each. Mis.: misclick; Fail: failed action; Skip: skipped steps; Obs.: changed observation.

### S54 · Appendix H Environment Rules

[原文定位](https://arxiv.org/html/2612.01503v1#A8)

Every evaluated agent receives the following conventions as ENV_RULES:

1.

An action counts as completed only when the following observation shows its effect.

2.

The environment refuses an action that depends on an unfinished requirement.

3.

When several requirements remain, the earliest is completed first.

4.

A page is reached by the shortest route.

These conventions resolve otherwise defensible alternatives and allow a unique next-action label.

Correct actions are computed rather than annotated: from any point in a trajectory, we search for the shortest action sequence that completes the task given the recorded facts, and its first action is the correct next action.

### S55 · Appendix I Observation Formats

[原文定位](https://arxiv.org/html/2612.01503v1#A9)

All domains are controlled synthetic environments. Their textual observations follow the formats used by the corresponding reference benchmarks: accessibility trees for web, tagged tables of on-screen elements for desktop, lists of UI elements for mobile, and function calls with their results for tool use. These formats preserve the information available in each recorded interaction; they do not reproduce the full complexity of the reference environments.

Figure 4: The eight DC-Bench domains and their observation formats: web accessibility trees, desktop tables of tagged elements, mobile UI-element lists, and tool calls with their results.

### S56 · Appendix J Quality-Control Procedure

[原文定位](https://arxiv.org/html/2612.01503v1#A10)

Each generated domain passes thirteen automated structural checks. Every released pair is also re-verified after rebuilding to check that its final observations match, its correct actions differ, and the differing information was visible earlier.

For each domain, an LLM reviewer examines all 100 released pairs. The review covers label correctness, question ambiguity, agreement between task wording and action rules, confusable entities, information leakage, pair invariants, template artifacts, and the plausibility of the altered history. A second reviewer independently verifies the findings.

The initial review identified 53 pairs with incorrect labels and 157 with multiple defensible answers. Problems were corrected in the specifications or generator, followed by rebuilding and further review. Desktop, mobile, and tool-use observations were additionally checked for preservation of visible information, available actions, and answer labels. An author inspected 33 randomly sampled pairs and five complete tool-use transcripts and found no errors.

### S57 · Appendix K Evaluating a New Memory Method

[原文定位](https://arxiv.org/html/2612.01503v1#A11)

The evaluation harness supports three interfaces:

•

History selection: specify which earlier observations and actions enter the decision prompt.

•

Updated memory: provide an initial memory, a procedure for updating it after each step, and a textual rendering.

•

External memory: provide insertion and retrieval procedures, with retrieval queried by a method-supplied query (in our experiments, written by the agent from the instruction and current observation).

The harness replays each history, constructs the method’s memory, and evaluates it with the fixed L1 reader and L2 agent. It reports paired accuracy overall and by domain, type of change (Appendix G), and recall distance. The release includes reference implementations of the evaluated approaches.

### S58 · Appendix L AppWorld Evaluation

[原文定位](https://arxiv.org/html/2612.01503v1#A12)

We evaluate five history-management approaches on AppWorld test-normal (Trivedi et al., 2024), using the same agent and a 4,000-token history budget for each approach. Table 9 reports results on the 142 tasks for which all five methods finished their evaluation runs. Tasks with missing runs due to technical failures are excluded.

DC-Ledger achieves 66% task goal completion, compared with 67% for ReSum and 68% for MemGPT. It exceeds truncated history and the five-step window, which achieve 59% and 46%. On the 71 tasks with the most turns, averaged over the five methods, DC-Ledger achieves 62%, significantly above truncated history at 47%; MemGPT and ReSum achieve 63% and 58%. We select these tasks by turns rather than by how often any one method compressed, so that no method determines the subset on which it is compared. These results evaluate the method on complete tasks; they do not establish that DC-Bench rankings predict AppWorld rankings.

Method

TGC

Long

Peak tok.

Turns

Truncated history

59

47

4.5k

18

Last-5 window

46

17

4.4k

22

ReSum

67

58

4.5k

20

MemGPT

68

63

4.5k

15

DC-Ledger

66

62

4.5k

18

Table 9: AppWorld results on the 142 tasks for which all five methods finished their evaluation runs; tasks with missing runs due to technical failures are excluded. TGC: task goal completion (%). Long: task goal completion on the 71 tasks with the most turns, averaged over the five methods.
