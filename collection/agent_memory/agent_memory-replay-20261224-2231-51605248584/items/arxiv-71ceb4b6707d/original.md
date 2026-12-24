---
schema_version: 1
kind: original_snapshot
title: 'Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM
  Agents'
source_id: paper-577d1880-0c6e-4977-a758-efd4d89a1c3c
source: arXiv
authors:
- Yang, Ziyan
- Shi, Taiwei
- Zhao, Jieyu
published_at: '2026-11-18'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.25123v1
captured_at: '2026-12-24T14:41:36.114655+00:00'
content_sha256: 364be88e6e435aa411c39b269624c8828ae996c117c22f5e4ef995930b7fc054
coverage: full_text
research_coverage: full_text
---

# Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.25123v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.25123v1)；响应 SHA-256：`0b5c2f30dd183983747c9b8845d75b8f60f911a2cd9ef86e9a502cb10a2aa956`；抓取时间：2026-12-24T14:40:43.608327+00:00。
- [text/html](https://arxiv.org/html/2611.25123v1)；响应 SHA-256：`528edac16fe31ae982cc260b7ccdc50110755455aaa829ecd9603fea72d88690`；抓取时间：2026-12-24T14:40:46.430667+00:00。

## 抽取正文

### S1 · Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents

[原文定位](https://arxiv.org/html/2611.25123v1)

Ziyan Yang

††thanks: Equal contribution.

Taiwei Shi11footnotemark:

1

Jieyu Zhao

Affiliation: University of Southern California

Email: {ziyany,taiweish,jieyuz}@usc.edu

Affiliation:

Code

Interactive Demo

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.25123v1#abstract1)

Long-horizon LLM agents often exceed their context windows, forcing them to discard information that may be needed later. Existing context management strategies rely on summarization, masking, or structured memory, requiring decisions about what to preserve or how to retrieve it before future needs are known. However, these methods can introduce lossy compression, potentially discarding details needed for future tasks. To address this limitation, we introduce GrepMem, a simple, lossless, and index-free memory mechanism built on two components: an append-only plain-text log of the agent’s complete history and a regular-expression search tool for on-demand recall. Unlike structured memory systems, GrepMem requires no embeddings, retrieval index, memory extraction, or additional models. We train Qwen3.5-9B with reinforcement learning under five context management strategies and evaluate on multi-question research sessions, long-stream recall, and agent-trajectory question answering. GrepMem achieves 95–97% accuracy on ContextBench, versus at most 21% for lossy baselines, and outperforms SUPO’s summarization by 8.8 percentage points on BCP-Multi. GrepMem scales effectively to increasingly long input streams while remaining on the accuracy–token-cost Pareto frontier across all five evaluation tasks. Our results show that a plain-text log and grep provide a simple but competitive approach to long-horizon agent memory, without requiring complex structured memory infrastructure.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.25123v1#S1)

Figure 1: Mean Accuracy vs. Token Cost After RL. We compare four context management strategies by their mean accuracy and token usage across five evaluation tasks. SUPO compresses context through summarization, while Masking discards older tool outputs to free context space. MemGPT maintains editable working memory, archival memory, and searchable message history. Our method, GrepMem, combines summarization with a lossless, searchable history log, enabling on-demand retrieval through grep without a retrieval index. Token usage includes prompt and generated tokens across all model calls. Figure 5 reports per-task results.

Long-horizon LLM agents accumulate interaction histories that eventually exceed their context windows, forcing them to make room for new observations while retaining useful information.

In deep research, for example, an agent may inspect many documents before combining its findings into a final answer (Wei et al., 2025; Chen et al., 2026; Gao et al., 2026).

An identifier or fact encountered early may become relevant only after several later searches, making it difficult to decide which details to retain when reducing context. Keeping the entire trajectory in context is expensive and eventually exceeds the window; even within that window, models do not reliably use all available information (Liu et al., 2024).

Therefore, the challenge is not only to manage the working context but also to preserve the ability to recover previously observed information on demand.

Existing approaches address this challenge through compression or external memory but can incur additional computational overhead while risking the loss of important information needed for future tasks. Yet unlike human memory, digital storage allows agents to preserve complete interaction histories beyond the limited context window at relatively low cost. Recent studies further suggest that simple lexical search over raw histories can rival structured memory systems (Li et al., 2026a; Sen et al., 2026), offering a lightweight way to recover past information on demand. Taking this idea to its logical extreme, we revisit the boundary between short-term context management and long-term memory in LLM agents: can a complete digital record and a simple search tool provide effective agent memory without a structured store or retrieval index?

We introduce GrepMem, which separates the agent’s bounded working context from its persistent history (Figure 2).

We build on the summarization loop of SUPO (Lu et al., 2026), a reinforcement learning (RL) algorithm that jointly optimizes tool use and context summarization. When the context reaches a length threshold, the agent summarizes its interaction history and resumes from the initial prompt and the summary.

GrepMem extends this loop by automatically appending every message and tool output to a persistent plain-text log.

After the first compaction, the agent can retrieve earlier observations through a single tool, grep_history, which searches the log using regular expressions and supports both

retrieving and counting matching lines. In GrepMem, summaries provide context for ongoing reasoning, while the lossless log preserves all details omitted during compaction.

No embeddings, retrieval index, memory extraction, or additional models are required.

Figure 2: GrepMem Overview.

(a) The basic agent loop generates responses and tool calls from

its active context, while GrepMem additionally appends these interactions and tool results to a persistent history log.

(b) Context compaction generates a summary when the working context reaches the compaction limit, allowing the agent to resume execution with a compacted context. GrepMem builds on SUPO’s summarization loop.

Extending this framework, GrepMem enables (c) on-demand retrieval through grep_history and (d) a lossless, append-only full history log containing user messages, tool calls, tool results, summaries, and agent responses. By combining context summarization with a log preserving every message and tool output verbatim, GrepMem enables grep_history to retrieve matching log lines after the first compaction without embeddings, a retrieval index, or an additional model.

We train Qwen3.5-9B (Qwen Team, 2026) under five context management strategies: ReAct (Yao et al., 2023), observation masking (Lindenbauer et al., 2025), SUPO (Lu et al., 2026), MemGPT-style memory (Packer et al., 2024), and GrepMem (Table 1) using the same RL recipe, training data, and task tools (§4). We evaluate each strategy before and after RL training on multi-question research with BCP-Multi, constructed from BrowseComp-Plus question triples (Chen et al., 2026); long-stream recall on ContextBench (Shao et al., 2026); and agent-trajectory question answering on AMA-Bench (Zhao et al., 2026). Together, these settings test both retaining findings for known questions and recovering details for questions revealed later.

Overall, GrepMem improves accuracy while remaining on the accuracy–token-cost Pareto frontier for all five evaluation tasks (§5.4, Figures 1 and 5). Its greatest advantage emerges when exact details must remain accessible beyond the active context window. GrepMem achieves 95–97% accuracy on ContextBench, compared with at most 21% for SUPO’s summarization (Lu et al., 2026) and observation masking (Lindenbauer et al., 2025).

On BCP-Multi, it improves accuracy by 8.8 percentage points over SUPO and 7.0 over MemGPT. These gains come at competitive token costs: on ContextBench, GrepMem uses only 29% as many tokens as MemGPT while achieving substantially higher accuracy on Log Triage.

Our contributions are threefold:

•

Lossless memory without an index. We introduce GrepMem, which pairs lossy context summarization with a lossless trajectory log preserving the full interaction history, enabling the agent to recover omitted details through a single search tool, grep_history (Figure 2).

•

Pareto-optimal accuracy–token-cost trade-offs. We compare five context management strategies before and after RL training across three complementary settings. GrepMem lies on the accuracy–token-cost Pareto frontier across all five evaluation tasks, achieving higher accuracy than summarization-based baselines at competitive token costs (Figures 1 and 5, Table 3).

•

Scalable and accurate recall over long histories. GrepMem maintains high accuracy on ContextBench’s KV Store and Log Triage tasks (Table 2) even as input streams grow far beyond the model’s context window, enabling accurate and scalable long-horizon recall without complex memory infrastructure (Figure 4).

### S4 · 2 Related Work

[原文定位](https://arxiv.org/html/2611.25123v1#S2)

Method

How it works

Scales past

the window

Keeps

everything

Recall

No index

ReAct (Yao et al., 2023)

keeps all, stops when full

✗

✓

✗

✓

Masking (Lindenbauer et al., 2025)

hides old tool outputs

✓

✗

✗

✓

SUPO (Lu et al., 2026)

summarizes and restarts

✓

✗

✗

✓

MemGPT (Packer et al., 2024)

summarizes, manages memory

✓

✓

✓

✗

GrepMem (ours)

summarizes, greps raw log

✓

✓

✓

✓

Table 1: Comparison of Context Management Strategies. We compare how five strategies manage context, preserve interaction history, and support retrieval.

GrepMem augments SUPO with an automatically appended plain-text history log and a grep tool, preserving the full history for retrieval without an index.

### S5 · Compressing the working context.

[原文定位](https://arxiv.org/html/2611.25123v1#S2.SS0.SSS0.Px1)

Context management strategies extend agent trajectories by selecting what remains in the active context.

Observation masking (Lindenbauer et al., 2025) replaces older tool outputs with placeholders while preserving the agent’s reasoning and actions, retaining recent observations within a fixed window, while ReSum (Wu et al., 2026) and SUPO (Lu et al., 2026) use summaries to continue beyond the window.

Learned alternatives update bounded memory states (MemAgent and MEM1; Yu et al., 2026; Zhou et al., 2026), compress sub-trajectories (Context Folding and AgentFold; Sun et al., 2026; Ye et al., 2026), or edit the context directly (Context Language Models; Shao et al., 2026).

These mechanisms determine which details remain available in context. Following SUPO’s summarization loop, GrepMem separates working context compression from access to past experience: summaries maintain a compact working context, while the original history remains searchable so that omitted details can be recovered.

### S6 · Organizing external memory.

[原文定位](https://arxiv.org/html/2611.25123v1#S2.SS0.SSS0.Px2)

External stores preserve information beyond the working context, but differ in representation and access.

MemGPT (Packer et al., 2024) combines searchable message history with working and archival memory; Generative Agents (Park et al., 2023) retrieve recorded experiences by recency, importance, and relevance.

Other systems organize linked notes (A-MEM; Xu et al., 2025), extracted facts (Mem0; Chhikara et al., 2025), or knowledge graphs (Zep and HippoRAG; Rasmussen et al., 2025; Gutiérrez et al., 2024). These approaches introduce decisions about memory

organization and retrieval in addition to solving the task

(Yang et al., 2026).

LongMemEval (Wu et al., 2025a) and MemoryAgentBench (Hu et al., 2026) also evaluate complementary aspects of long-term memory. Unlike prior approaches, GrepMem retrieves information directly from a plain-text history log through a single index-free search tool.

### S7 · Searching history and learning to recall.

[原文定位](https://arxiv.org/html/2611.25123v1#S2.SS0.SSS0.Px3)

Recursive Language Models (Zhang et al., 2026) expose long inputs to programmatic inspection, and coding agents interact with files and environments through code and specialized tools (Yang et al., 2024; Song et al., 2026).

Closer to our setting, Sen et al. (2026) compare grep with vector retrieval over chat archives, while ReFind (Li et al., 2026a) uses agent-controlled lexical search over unmodified conversations.

These studies motivate raw-history retrieval but do not train agents to search their own growing trajectories.

RL has also been used to train agents for tool-based research (Jin et al., 2025; Li et al., 2025; Wu et al., 2025b; Gao et al., 2026; Shi et al., 2026a).

Related work improves RL training efficiency through adaptive curricula (Shi et al., 2026b) and agent generalization through reusable skills extracted from successful trajectories (Xu et al., 2026).

We bring these directions together by training recall alongside task actions and summarization, and comparing five memory mechanisms.

### S8 · 3 GrepMem

[原文定位](https://arxiv.org/html/2611.25123v1#S3)

Algorithm 1 GrepMem: one research episode

1:

Inputs: policy \pi_{\theta} ; task; interaction limits

2:

Initialize: context c and history log with the system prompt and task; disable grep

3:

while interaction budget remains do

4:

// Context compaction

5:

if context approaches the window limit then

6:

Generate summary s\sim\pi_{\theta}(\cdot\mid c,\text{summarize})

7:

Append s to the history log

8:

Reset c to the system prompt, task and s

9:

Enable grep_history

10:

end if

11:

// Act or recall

12:

Sample reply a\sim\pi_{\theta}(\cdot\mid c)

13:

Append a to context c and the history log

14:

if a contains a final answer then

15:

return the answer in a

16:

end if

17:

Execute the requested tools; grep reads the log

18:

Append tool outputs to c and the history log

19:

Update interaction budgets

20:

end while

21:

Ask \pi_{\theta} for a final answer from c , without tools

22:

return the answer

### S9 · 3.1 Bounded Context, Persistent History

[原文定位](https://arxiv.org/html/2611.25123v1#S3.SS1)

As discussed in the introduction, memory is essential for long-horizon agents, yet existing approaches face a trade-off: context compression risks losing information beyond the context window, while long-term memory systems often introduce additional complexity in memory retrieval. These limitations highlight the potential of combining context compaction with simple, long-term access to the complete interaction history to address both information loss and retrieval complexity.

GrepMem revisits the relationship between short-term context management and long-term memory by maintaining a bounded working context alongside a lossless interaction history. Algorithm 1 summarizes the overall procedure in detail. Building on the summarization loop of SUPO (Lu et al., 2026), our context compaction mechanism generates a

summary when the working context approaches its limit, allowing the agent to resume from the original prompt and summary.

Meanwhile, an append-only log preserves all interactions, including messages,

tool calls, outputs, and summaries, making the interaction history lossless: nothing

is discarded, even after the working context is compacted.

Together with on-demand grep retrieval,

this gives the agent a compact working context and a complete, searchable

history (Figure 2). During an episode, the agent iteratively generates responses and invokes task-specific tools to interact with its environment. Each tool call returns an observation to the working context, while the harness appends the agent’s messages, tool calls, and outputs to the persistent history log. These two representations serve complementary purposes: the working context supports ongoing reasoning through summarization, while the lossless history enables on-demand recovery of details omitted during compaction. Appendix B describes how summarization input fits within the context window.

### S10 · 3.2 On-Demand Recall with Grep

[原文定位](https://arxiv.org/html/2611.25123v1#S3.SS2)

After the first compaction, grep_history becomes available during subsequent task execution. The agent decides when to invoke it, subject to the interaction budget. The tool searches the persistent history log using case-insensitive regular expressions. By default, it returns matching lines in chronological order, with surrounding context and their original locations in the history, enabling recovery of details omitted during compaction.

To limit response size, results are paginated, and the agent can request additional pages to access the remaining matches. The tool also supports a count-only mode that reports the total number of matching lines without returning their contents. Because retrieval relies on regular-expression matching rather than semantic similarity, the agent must formulate search patterns that match relevant text in the history log. These patterns may be simple keywords, such as names or identifiers, or more complex regular expressions. Appendices A and B give the tool schema, output limits, and examples.

### S11 · 3.3 Learning with Reinforcement Learning

[原文定位](https://arxiv.org/html/2611.25123v1#S3.SS3)

Since GrepMem preserves complete histories and enables on-demand retrieval, effective memory use requires the agent to decide when and how to retrieve relevant information. We therefore use reinforcement learning to teach agents these capabilities by jointly optimizing task actions, context summarization, and memory retrieval through a shared episode-level reward, without separate supervision for summaries or grep queries. We evaluate GrepMem both before and after RL training, with details provided in

Section 4 and Table 3.

### S12 · 4 Experimental Setup

[原文定位](https://arxiv.org/html/2611.25123v1#S4)

We evaluate GrepMem with four baselines across five tasks spanning multi-question research, recorded-trajectory analysis, and recall over long input streams. GrepMem achieves the highest average accuracy both before and after RL training (Table 3) and lies on the accuracy–token-cost Pareto frontier across all five tasks (§5.4).

### S13 · 4.1 Context Management Strategies

[原文定位](https://arxiv.org/html/2611.25123v1#S4.SS1)

We compare five context management strategies, summarized in Table 1.

ReAct (Yao et al., 2023) retains full history until the context limit is reached.

Masking (Lindenbauer et al., 2025) replaces older tool observations with placeholders.

SUPO (Lu et al., 2026) summarizes and resumes the context.

MemGPT-style memory (Packer et al., 2024) combines a notepad with searchable message history and archival memory.

GrepMem augments SUPO with a lossless, append-only history log and an index-free grep interface as described in §3. Implementation details appear in Appendices B and C.

### S14 · 4.2 Training and Shared Settings

[原文定位](https://arxiv.org/html/2611.25123v1#S4.SS2)

To ensure a fair comparison, we separately train Qwen3.5-9B (Qwen Team, 2026) with thinking enabled under each context management strategy using the same GRPO-based RL recipe (Shao et al., 2024). All strategies use a 32,768-token context window and the same interaction budgets.

Our training set contains 4,000 episodes: 70% single-question OpenResearcher tasks (Li et al., 2026b), 15% three-question sessions constructed from the OpenResearcher training split, and 15% synthetic ContextBench-style streams (Shao et al., 2026). This mixture targets complementary capabilities: research and tool use in single-question tasks, retention of findings across questions in multi-question sessions, and precise lookup and counting over long histories in synthetic streams. OpenResearcher tasks use binary correctness rewards, averaged across questions in multi-question sessions. Details on optimization, data construction, and interaction budgets appear in Appendix D.

Task

Questions

Timing

BCP-Multi

828

before

AMA-Bench file

2,496

before

AMA-Bench stream

2,268

after

ContextBench KV

576

after

ContextBench Log

480

after

Table 2: Evaluation Task Sizes. Questions are totals per evaluation run. Timing indicates whether questions are revealed before or after the relevant input.

### S15 · 4.3 Evaluation Tasks

[原文定位](https://arxiv.org/html/2611.25123v1#S4.SS3)

We evaluate GrepMem on BCP-Multi, AMA-Bench file and stream (Zhao et al., 2026), and ContextBench (Shao et al., 2026), as summarized in Table 2. These tasks are distinguished by whether questions are revealed before or after the relevant input. When questions are known in advance, agents can use them to guide retention and search. This setting tests whether agents can retain findings while investigating multiple research questions (BCP-Multi) or search recorded

trajectories with a shared search tool (AMA-Bench file). When questions are revealed after the input, agents must process the input without knowing future needs, so answering depends on whether relevant details remain available in the working context or, for strategies supporting retrieval, through memory search (AMA-Bench stream and ContextBench).

### S16 · Questions provided before the input.

[原文定位](https://arxiv.org/html/2611.25123v1#S4.SS3.SSS0.Px1)

BCP-Multi extends single-question evaluation to test retention across research questions. We group three questions into one episode so that findings from earlier searches must remain accessible while the agent investigates other questions and prepares a joint final answer.

We construct it from BrowseComp-Plus (Chen et al., 2026) by shuffling its 830 BrowseComp questions (Wei et al., 2025) with a fixed seed into 276 disjoint triples, omitting the remaining two questions.

All three questions are provided together in the initial prompt and are answered together within 60 turns over the original 100K-document corpus. The agent retains its context across all three questions in each episode. AMA-Bench file uses recorded agent trajectories and associated question–answer pairs provided by the benchmark (Zhao et al., 2026), with the source trajectories kept outside the model’s working context and accessible through grep_trajectory. We evaluate 208 trajectories, with the agent answering all 12 questions for each trajectory in a single session with a shared budget of 60 turns. We provide all context management strategies with grep_trajectory, a tool that searches recorded actions and observations using regular expressions and returns matching lines grouped by step. Unlike grep_history, which searches the agent’s own interaction history, grep_trajectory searches the benchmark-provided fixed source trajectory.

### S17 · Questions revealed after the input.

[原文定位](https://arxiv.org/html/2611.25123v1#S4.SS3.SSS0.Px2)

ContextBench (Shao et al., 2026) evaluates whether agents can recall information from long sequences of key–value records or service logs. The agent receives these records incrementally, then answers 24 questions about them. KV Store requires retrieving exact values, while Log Triage requires finding specific log entries and counting entries that satisfy given conditions. We evaluate input sequences ranging from 33K to 968K tokens across 11 length levels, with four random seeds per level.

AMA-Bench stream evaluates question answering over recorded agent trajectories presented incrementally. Unlike AMA-Bench file, which stores the source trajectory as a searchable file, AMA-Bench stream feeds each trajectory into the agent’s context in successive chunks of approximately 12K characters. We evaluate 189 trajectories, each containing at most 128K tokens. After the agent has processed an entire trajectory, we save its final context and memory state. Each of the trajectory’s 12 questions is then answered independently, starting from an independent copy of the final context and memory state. Both settings hide questions during input processing, preventing question-guided retention.

### S18 · 4.4 Metrics and Reporting

[原文定位](https://arxiv.org/html/2611.25123v1#S4.SS4)

We evaluate the model before and after RL training. OpenResearcher, BCP-Multi, and AMA-Bench answers are graded by gpt-5.6-sol (OpenAI, 2026) against references; ContextBench uses its official programmatic graders. We report 95% confidence intervals for accuracy. These intervals reflect variation across test items, not across training runs. We report total token cost across all model calls, including summarization and recall (Appendix E).

### S19 · 5 Results and Analysis

[原文定位](https://arxiv.org/html/2611.25123v1#S5)

Questions known before the input

Questions revealed after the input

Strategy

BCP-Multi

AMA-Bench file

AMA-Bench stream

ContextBench KV

ContextBench Log

Avg.

After RL

ReAct

0.2

38.3

26.6

0.0

0.0

13.0

SUPO

38.1

45.5

45.2

13.9

6.6

29.8

Masking

34.8

44.5

44.9

20.7

6.6

30.3

MemGPT

39.9

46.4

45.4

99.9

50.0

56.3

GrepMem

46.9

46.3

46.1

97.4

95.3

66.4

Before RL

ReAct

0.0

22.4

26.2

0.0

0.0

9.7

SUPO

45.2

45.5

41.7

10.9

6.6

30.0

Masking

18.6

42.3

42.1

13.3

5.5

24.4

MemGPT

34.4

45.4

46.1

95.8

48.9

54.1

GrepMem

40.9

46.9

45.8

93.9

75.0

60.5

Table 3: Accuracy Before and After RL Training.

We compare the accuracy (%) of five context management

strategies using Qwen3.5-9B before and after training with

the same RL recipe (§4).

Within each block, bold marks the best value

in each column, and underlining marks the second best.

For ContextBench, we report exact-value accuracy on KV Store

and exact-answer accuracy on Log Triage.

Avg. denotes the mean accuracy across five tasks.

Figure 3: Evaluation Performance of Five Context Management Strategies During RL Training. Scores are averaged over the evaluation samples available at each checkpoint. Evaluation details are provided in Appendix E.

We evaluate the effectiveness of different context management strategies in terms of accuracy, token cost, and how their performance changes with RL training. Table 3 compares accuracy before and after RL, while Figure 3 tracks performance throughout training. Building on these results, we further examine when GrepMem improves accuracy, how RL affects different context management strategies, how performance varies with stream length, and the trade-off between accuracy and token cost.

### S20 · Questions known before the input.

[原文定位](https://arxiv.org/html/2611.25123v1#S5.SS1.SSS0.Px1)

On BCP-Multi, the RL-trained GrepMem achieves 46.9% accuracy, outperforming SUPO by 8.8 percentage points and MemGPT by 7.0 points. Although all three questions are provided in the initial prompt, the agent must retain findings from earlier searches while investigating subsequent questions.

SUPO and GrepMem average 25–27 context compactions per episode, testing whether these findings remain accessible after repeated summarization. GrepMem can recover findings omitted during compaction by searching its interaction history.

On AMA-Bench file, by contrast, all strategies can revisit the original trajectory through a shared search tool, while all strategies except ReAct perform similarly, suggesting that searching the agent’s own history provides the greatest benefit when the original information is no longer directly accessible.

### S21 · Questions revealed after the input.

[原文定位](https://arxiv.org/html/2611.25123v1#S5.SS1.SSS0.Px2)

The largest gains over lossy baselines occur on ContextBench, where KV Store and Log Triage require exact values or individual log entries that summarization can discard, making them well suited to lossless recall.

After RL, GrepMem achieves 97.4% accuracy on KV Store and 95.3% on Log Triage, compared with just 6.6–20.7% for SUPO and Masking. However, revealing questions after the input does not by itself make lossless recall beneficial.

On AMA-Bench stream, all strategies except ReAct differ in accuracy by at most 1.2 percentage points after RL, and GrepMem’s lead over SUPO narrows from 4.1 points before RL to 0.9 points after RL.

Even on trajectories exceeding the context window, the gain is not statistically significant. Unlike ContextBench, many AMA-Bench stream questions concern causes or state changes that summaries can preserve, rather than exact values or log entries. These results suggest that the value of lossless recall depends more on whether a question requires details omitted by summarization than on when the question is revealed.

### S22 · 5.2 How Does RL Affect Context Management Strategies?

[原文定位](https://arxiv.org/html/2611.25123v1#S5.SS2)

Figure 4: ContextBench Performance Across Stream Lengths. We evaluate how stream length affects ContextBench performance before (dashed) and after RL (solid) training.

Figure 5: Per-Task Accuracy vs. Token Cost After RL. We compare the accuracy and token usage of RL-trained strategies on each evaluation task. Cost is the number of tokens processed per episode (prompt and generated tokens over all LLM calls; ContextBench: per stream), on a log scale. Dashed: the Pareto frontier.

As shown in Table 3, RL improves the average accuracy of most context management strategies, with GrepMem gaining 5.9 percentage points to achieve the highest post-RL average accuracy of 66.4%. The largest improvement occurs on ContextBench Log Triage, where accuracy increases by 20.3 points

since it requires lookup and counting over service logs. RL may improve query formulation and evidence aggregation, enabling GrepMem to retrieve and utilize historical information more effectively. On ContextBench KV Store, accuracy increases by 3.5 points.

Since this task requires exact-value

retrieval for a given key, RL may help GrepMem formulate

more effective search queries.

On BCP-Multi, accuracy improves by 6.0 points.

As agents must retain and reuse

findings across multiple questions in a shared session,

RL may improve search timing, query formulation,

and evidence reuse. In contrast, AMA-Bench file and stream show

almost no improvement after RL (-0.6 and +0.3 points,

respectively). These tasks require reasoning about

state transitions and causal relationships across

agent trajectories, which retrieval optimization alone may not sufficiently address.

These results suggest that RL gains depend not only on whether historical information remains accessible, but also on whether the task’s required operations can be improved through optimizing the agent’s tool-use and evidence-utilization behavior.

### S23 · 5.3 How Does Performance Scale with Stream Length?

[原文定位](https://arxiv.org/html/2611.25123v1#S5.SS3)

As shown in Figure 4, GrepMem maintains strong performance on both KV Store and Log Triage as stream length increases, demonstrating its ability to scale to longer input streams. In contrast, SUPO and masking exhibit substantial performance degradation as stream length grows, with accuracy approaching zero in some settings. MemGPT maintains relatively stable performance on Log Triage but remains substantially below GrepMem, with accuracy around 50%. These widening gaps suggest that preserving searchable history becomes increasingly valuable as input length grows.

Furthermore, RL improves GrepMem’s performance on Log Triage at longer stream lengths, while its KV Store accuracy remains high both before and after training. These results suggest that GrepMem’s searchable history enables effective scaling to longer input streams by preserving access to relevant information, while RL further improves evidence utilization. Such capabilities are valuable for long-running agents, where historical information accumulates beyond the model’s context window.

### S24 · 5.4 What Does Grep Cost?

[原文定位](https://arxiv.org/html/2611.25123v1#S5.SS4)

GrepMem lies on the accuracy–token-cost Pareto frontier across all five benchmark settings: no evaluated strategy is both cheaper and more accurate (Figures 1 and 5).

Compared with SUPO, it uses only 6% more tokens on BCP-Multi and 5% fewer on AMA-Bench file while achieving higher accuracy. On ContextBench, it substantially outperforms SUPO with only 19% additional token usage and consumes only 29% as many tokens as MemGPT. The notable exception is AMA-Bench stream, where GrepMem uses 2.3× as many tokens as SUPO for a small improvement in accuracy and calls grep roughly 19 times per trajectory. These results suggest that recall incurs additional retrieval cost, but it is worthwhile and most cost-effective when the retrieved evidence materially improves the final answer.

### S25 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.25123v1#S6)

We introduce GrepMem, a simple, lossless, and index-free memory mechanism that combines context summarization with a complete, searchable interaction history. Our results demonstrate that GrepMem supports accurate long-horizon recall, scales effectively to increasingly long input streams, and lies on the accuracy–token-cost Pareto frontier across all five evaluation tasks. Comparisons before and after RL training further show that RL can improve how agents retrieve and utilize historical information, with benefits varying across tasks and context management strategies.

Our work reexamines the boundary between short-term context management and long-term memory in LLM agents. What should an agent forget when it can remember everything, and how much complexity does remembering truly require?

By preserving complete histories alongside compact working contexts, GrepMem suggests that lossless preservation and lossy compaction can serve complementary purposes. Looking ahead, we envision GrepMem as a simple but competitive baseline for evaluating future methods, inspiring principled memory designs for reliable long-running agents.

### S26 · Limitations

[原文定位](https://arxiv.org/html/2611.25123v1#Sx1)

Our evaluation focuses on controlled benchmarks and a single model, leaving open how GrepMem generalizes to broader agent settings. However, these benchmarks cover diverse memory requirements, from multi-question research to exact recall over long histories, providing evidence for the benefits of lossless memory. GrepMem also relies on lexical search, which may be less effective when relevant information cannot be identified through explicit search patterns. Nevertheless, our goal is not to replace more sophisticated memory systems in every setting, but to demonstrate that preserving raw history and retrieving it with a simple tool can already provide strong performance without structured memory infrastructure. Finally, the benefits of lossless recall depend on the task: when summaries retain sufficient information, additional retrieval may introduce unnecessary overhead. This suggests that an important future direction is to determine when simple, lossless retrieval is most valuable and how to use it selectively.

### S27 · Ethics Statement

[原文定位](https://arxiv.org/html/2611.25123v1#Sx2)

Our experiments use established benchmarks, fixed offline corpora, and publicly available agent trajectories, without involving human subjects or collecting new personal data. GrepMem preserves complete interaction histories, which may contain sensitive information in real-world deployments. This concern is shared by other memory systems that retain historical interactions, rather than being unique to our approach. As with any persistent memory mechanism, appropriate access controls and data retention policies should be applied according to the deployment setting. Our work focuses on improving long-horizon agent reliability through a simple and transparent memory mechanism. To support transparency and reproducibility, we will release our code, prompts, and trained model checkpoints.

### S28 · References

[原文定位](https://arxiv.org/html/2611.25123v1#bib)

Chen et al. (2026)

Z. Chen, X. Ma, S. Zhuang, P. Nie, K. Zou, S. Sharifymoghaddam, A. Liu, J. Green, K. Patel, R. Meng, M. Su, Y. Li, H. Hong, X. Shi, X. Liu, H. Oyarhoseini, N. Thakur, C. Zhang, L. Gao, W. Chen, and J. Lin

BrowseComp-Plus: A Fair and Disentangled Evaluation Benchmark for Deep Search Agents.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

San Diego, California, United States, pp. 22349–22370.

External Links: Link,

Document,

ISBN 979-8-89176-390-6

Cited by: Appendix E,

§1,

§1,

§4.3.

Chhikara et al. (2025)

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav

Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.

In ECAI 2025,

External Links: ISBN 9781643686318,

ISSN 1879-8314,

Link,

Document

Cited by: §2.

Gao et al. (2026)

J. Gao, W. Fu, M. Xie, S. Xu, C. He, Z. Mei, B. Zhu, and Y. Wu

Unlocking Long-Horizon Agentic Search with Large-Scale End-to-End RL.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §1,

§2.

Gutiérrez et al. (2024)

B. J. Gutiérrez, Y. Shu, Y. Gu, M. Yasunaga, and Y. Su

HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models.

In Advances in Neural Information Processing Systems, A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (Eds.),

Vol. 37, pp. 59532–59569.

External Links: Document,

Link

Cited by: §2.

Hu et al. (2026)

Y. Hu, Y. Wang, and J. McAuley

Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §2.

Jin et al. (2025)

B. Jin, H. Zeng, Z. Yue, J. Yoon, S. O. Arik, D. Wang, H. Zamani, and J. Han

Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning.

In Second Conference on Language Modeling,

External Links: Link

Cited by: §2.

Kwon et al. (2023)

W. Kwon, Z. Li, S. Zhuang, Y. Sheng, L. Zheng, C. H. Yu, J. Gonzalez, H. Zhang, and I. Stoica

Efficient Memory Management for Large Language Model Serving with PagedAttention.

In Proceedings of the 29th Symposium on Operating Systems Principles,

SOSP ’23, pp. 611–626.

External Links: Link,

Document

Cited by: Appendix D.

Li et al. (2025)

K. Li, Z. Zhang, H. Yin, L. Zhang, L. Ou, J. Wu, W. Yin, B. Li, Z. Tao, X. Wang, W. Shen, J. Zhang, D. Zhang, X. Wu, Y. Jiang, M. Yan, P. Xie, F. Huang, and J. Zhou

WebSailor: Navigating Super-human Reasoning for Web Agent.

External Links: 2507.02592,

Link

Cited by: §2.

Li et al. (2026a)

R. Li, L. Zhang, B. Xu, M. Du, Z. Fu, and W. Chen

When Your Agent Opens the Chat App: Agent-Controlled Search over Raw Chat Logs Rivals Structured Memory.

External Links: 2608.12888,

Link

Cited by: §1,

§2.

Li et al. (2026b)

Z. Li, D. Jiang, X. Ma, H. Zhang, P. Nie, Y. Zhang, K. Zou, J. Xie, Y. Zhang, and W. Chen

OpenResearcher: A Fully Open Pipeline for Long-Horizon Deep Research Trajectory Synthesis.

In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, H. Lee, S. Dev, J. Li, and D. Elliott (Eds.),

Budapest, Hungary, pp. 908–937.

External Links: Link,

Document,

ISBN 979-8-89176-459-0

Cited by: Appendix D,

§4.2.

Lindenbauer et al. (2025)

T. Lindenbauer, I. Slinko, L. Felder, E. Bogomolov, and Y. Zharov

The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management.

External Links: 2508.21433,

Link

Cited by: Appendix A,

Appendix C,

§1,

§1,

§2,

Table 1,

§4.1.

Liu et al. (2024)

N. F. Liu, K. Lin, J. Hewitt, A. Paranjape, M. Bevilacqua, F. Petroni, and P. Liang

Lost in the Middle: How Language Models Use Long Contexts.

Transactions of the Association for Computational Linguistics 12, pp. 157–173.

External Links: Link,

Document

Cited by: §1.

Lu et al. (2026)

M. Lu, W. Sun, W. Du, Z. Ling, X. Yao, K. Liu, and J. Chen

Beyond the Context Window: Scaling Agentic RL via End-to-end Optimized Context Compression.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

San Diego, California, United States, pp. 21074–21125.

External Links: Link,

Document,

ISBN 979-8-89176-390-6

Cited by: §1,

§1,

§1,

§2,

Table 1,

§3.1,

§4.1.

OpenAI (2026)

OpenAI

GPT-5.6 Sol.

Note: https://developers.openai.com/api/docs/models/gpt-5.6-solOpenAI API Model Documentation

Cited by: Appendix E,

§4.4.

Packer et al. (2024)

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez

MemGPT: Towards LLMs as Operating Systems.

External Links: 2310.08560,

Link

Cited by: Appendix A,

§1,

§2,

Table 1,

§4.1.

Park et al. (2023)

J. S. Park, J. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein

Generative Agents: Interactive Simulacra of Human Behavior.

In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology,

UIST ’23, pp. 1–22.

External Links: Link,

Document

Cited by: §2.

Qwen Team (2026)

Qwen Team

Qwen3.5: Towards Native Multimodal Agents.

External Links: Link

Cited by: Appendix C,

§1,

§4.2.

Rasmussen et al. (2025)

P. Rasmussen, P. Paliychuk, T. Beauvais, J. Ryan, and D. Chalef

Zep: A Temporal Knowledge Graph Architecture for Agent Memory.

External Links: 2501.13956,

Link

Cited by: §2.

Robertson and Zaragoza (2009)

S. E. Robertson and H. Zaragoza

The Probabilistic Relevance Framework: BM25 and Beyond.

Found. Trends Inf. Retr. 3 (4), pp. 333–389.

External Links: Link

Cited by: Appendix C.

Sen et al. (2026)

S. Sen, A. Kasturi, E. Lumer, A. Gulati, and V. K. Subbiah

Is Grep All You Need? How Agent Harnesses Reshape Agentic Search.

External Links: 2605.15184,

Link

Cited by: §1,

§2.

Shao et al. (2026)

R. Shao, S. Z. Shen, J. O. Yin, Y. Li, M. Wang, H. Ivison, R. Poovendran, N. Lambert, T. Xiao, M. Lewis, W. Yih, L. Zettlemoyer, and P. W. Koh

Context Language Models.

External Links: 2609.37725,

Link

Cited by: Appendix E,

§1,

§2,

§4.2,

§4.3,

§4.3.

Shao et al. (2024)

Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, X. Bi, H. Zhang, M. Zhang, Y. K. Li, Y. Wu, and D. Guo

DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models.

External Links: 2402.03300,

Link

Cited by: §4.2.

Sheng et al. (2025)

G. Sheng, C. Zhang, Z. Ye, X. Wu, W. Zhang, R. Zhang, Y. Peng, H. Lin, and C. Wu

HybridFlow: A Flexible and Efficient RLHF Framework.

In Proceedings of the Twentieth European Conference on Computer Systems,

EuroSys ’25, pp. 1279–1297.

External Links: Link,

Document

Cited by: Appendix D.

Shi et al. (2026a)

T. Shi, S. Chen, B. Jiang, L. Song, L. Yang, and J. Zhao

Experiential Reinforcement Learning.

External Links: 2602.13949,

Link

Cited by: §2.

Shi et al. (2026b)

T. Shi, Y. Wu, L. Song, T. Zhou, and J. Zhao

Efficient Reinforcement Finetuning via Adaptive Curriculum Learning.

Transactions on Machine Learning Research.

Note:

External Links: ISSN 2835-8856,

Link

Cited by: §2.

Song et al. (2026)

L. Song, Y. Dai, V. Prabhu, J. Zhang, T. Shi, L. Li, J. Li, silvio savarese, Z. Chen, J. Zhao, R. Xu, and C. Xiong

CoAct-1: Computer-using Multi-agent System with Coding Actions.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §2.

Sun et al. (2026)

W. Sun, M. Lu, Z. Ling, K. Liu, X. Yao, Y. Yang, and J. Chen

Scaling Long-Horizon Agent via Context Folding.

In Proceedings of the 43rd International Conference on Machine Learning, T. Zhang, M. Dudik, M. Jaggi, A. Agarwal, S. Li, D. Schuurmans, J. Zhu, F. Berkenkamp, H. Dong, and A. Bietti (Eds.),

Proceedings of Machine Learning Research, Vol. 306, pp. 116894–116910.

External Links: Link

Cited by: §2.

Tan et al. (2025)

S. Tan, M. Luo, C. Cai, T. Venkat, K. Montgomery, A. Hao, T. Wu, A. Balyan, M. Roongta, C. Wang, L. E. Li, R. A. Popa, and I. Stoica

rLLM: A Framework for Post-Training Language Agents.

Note: https://pretty-radio-b75.notion.site/rLLM-A-Framework-for-Post-Training-Language-Agents-21b81902c146819db63cd98a54ba5f31Notion Blog

Cited by: Appendix D.

Wei et al. (2025)

J. Wei, Z. Sun, S. Papay, S. McKinney, J. Han, I. Fulford, H. W. Chung, A. T. Passos, W. Fedus, and A. Glaese

BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents.

External Links: 2504.12516,

Link

Cited by: Appendix E,

§1,

§4.3.

Wu et al. (2025a)

D. Wu, H. Wang, W. Yu, Y. Zhang, K. Chang, and D. Yu

LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.

In The Thirteenth International Conference on Learning Representations,

External Links: Link

Cited by: §2.

Wu et al. (2025b)

J. Wu, B. Li, R. Fang, W. Yin, L. Zhang, Z. Wang, Z. Tao, D. Zhang, Z. Xi, R. Tang, Y. Jiang, P. Xie, F. Huang, and J. Zhou

WebDancer: Towards Autonomous Information Seeking Agency.

In Advances in Neural Information Processing Systems, D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen (Eds.),

Vol. 38, Main Conference, pp. 120957–120985.

External Links: Document,

Link

Cited by: §2.

Wu et al. (2026)

X. Wu, K. Li, Y. Zhao, L. Zhang, L. Ou, H. Yin, Z. Zhang, X. Yu, D. Zhang, Y. Jiang, P. Xie, F. Huang, M. Cheng, S. Wang, H. Cheng, and J. Zhou

ReSum: Unlocking Long-Horizon Search Intelligence via Context Summarization.

External Links: 2509.13313,

Link

Cited by: §2.

Xu et al. (2025)

W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang

A-Mem: Agentic Memory for LLM Agents.

In Advances in Neural Information Processing Systems, D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen (Eds.),

Vol. 38, Main Conference, pp. 17577–17604.

External Links: Document,

Link

Cited by: §2.

Xu et al. (2026)

Z. Xu, Y. Feng, J. Dineen, T. Shi, J. Zhao, and B. Zhou

Skill Reuse as Compression in Agentic RL.

In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, H. Lee, S. Dev, J. Li, and D. Elliott (Eds.),

Budapest, Hungary, pp. 19092–19110.

External Links: Link,

Document,

ISBN 979-8-89176-459-0

Cited by: §2.

Yang et al. (2024)

J. Yang, C. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, and O. Press

SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering.

In Advances in Neural Information Processing Systems, A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (Eds.),

Vol. 37, pp. 50528–50652.

External Links: Document,

Link

Cited by: §2.

Yang et al. (2026)

Y. Yang, T. Liu, W. B. Zhu, T. Shi, L. Song, and R. Jia

Self-Evolving LLM Memory Extraction Across Heterogeneous Tasks.

External Links: 2604.11610,

Link

Cited by: §2.

Yao et al. (2023)

S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. R. Narasimhan, and Y. Cao

ReAct: Synergizing Reasoning and Acting in Language Models.

In The Eleventh International Conference on Learning Representations,

External Links: Link

Cited by: §1,

Table 1,

§4.1.

Ye et al. (2026)

R. Ye, Z. Zhang, K. Li, H. Yin, Z. Tao, Y. Zhao, L. Su, L. Zhang, Z. Qiao, X. Wang, P. Xie, F. Huang, J. Zhou, S. Chen, and Y. Jiang

AgentFold: Long-Horizon Web Agents with Proactive Context Folding.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §2.

Yu et al. (2026)

H. Yu, T. Chen, J. Feng, J. Chen, W. Dai, Q. Yu, Y. Zhang, W. Ma, J. Liu, M. Wang, and H. Zhou

MemAgent: Reshaping Long-Context LLM with Multi-Conv RL-based Memory Agent.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §2.

Zhang et al. (2026)

A. L. Zhang, T. Kraska, and O. Khattab

Recursive Language Models.

External Links: 2512.24601,

Link

Cited by: §2.

Zhang et al. (2025)

Y. Zhang, M. Li, D. Long, X. Zhang, H. Lin, B. Yang, P. Xie, A. Yang, D. Liu, J. Lin, F. Huang, and J. Zhou

Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models.

External Links: 2506.05176,

Link

Cited by: Appendix D.

Zhao et al. (2026)

Y. Zhao, B. Yuan, J. Huang, H. Yuan, Z. Yu, H. Xu, L. Hu, A. Shankarampeta, Z. Huang, W. Ni, Y. Tian, and J. Zhao

AMA-Bench: Evaluating Long-Horizon Memory for Agentic Applications.

In Proceedings of the 43rd International Conference on Machine Learning, T. Zhang, M. Dudik, M. Jaggi, A. Agarwal, S. Li, D. Schuurmans, J. Zhu, F. Berkenkamp, H. Dong, and A. Bietti (Eds.),

Proceedings of Machine Learning Research, Vol. 306, pp. 162781–162809.

External Links: Link

Cited by: Appendix E,

§1,

§4.3,

§4.3.

Zhou et al. (2026)

Z. Zhou, A. Qu, Z. Wu, S. Kim, A. Prakash, D. Rus, B. K. H. Low, and P. P. Liang

MEM1: Learning to Synergize Memory and Reasoning for Efficient Long-Horizon Agents.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §2.

### S29 · Appendix A Prompts

[原文定位](https://arxiv.org/html/2611.25123v1#A1)

All prompts are copied from the harness. The placeholder {extra_tools} is empty until the first compaction and then holds the grep_history line below.

ReAct omits the last guideline.

GrepMem adds “Replies that only call grep_history do not count as turns (up to 10 such replies).” MemGPT adds an equivalent instruction for its memory tools.

The tool’s JSON schema documents the arguments (max_matches: default 10, at most 30; offset: matches to skip; context_lines: default 1, at most 3; count: only count matching lines). It recommends patterns made of previously observed exact strings (names, numbers, dates, IDs).

Stream tasks use the same prompt with “the task instructions” in place of “the original question”.

The note in parentheses appears only for GrepMem.

### S30 · Masking and MemGPT.

[原文定位](https://arxiv.org/html/2611.25123v1#A1.SS0.SSS0.Px1)

Masking (Lindenbauer et al., 2025) adds to the system prompt: “Your context window is limited: when it fills up, the outputs of your oldest tool calls are replaced by a short placeholder (your own messages and tool calls are kept).”

A masked output reads [Old tool output removed from the context (n characters).].

MemGPT (Packer et al., 2024) adds a description of its context (“when it fills up, the oldest messages are removed from it and replaced by a summary (you are warned shortly before). Removed messages remain searchable with conversation_search; keep what you need in your working context or archival memory.”) and of its memory tools:

### S31 · Turn budget and forced answer.

[原文定位](https://arxiv.org/html/2611.25123v1#A1.SS0.SSS0.Px2)

After each tool result, strategies other than ReAct see [{n} of 30 turns left]; before the last turn the note reads “this is your last turn. You must give your final answer in \boxed{} now; do not call any more tools.”

An episode that runs out of turns (or whose final reply is cut off) gets one call without tools:

Three-question sessions ask for one numbered \boxed{} line per question instead.

ReAct ends unanswered when its window is full, since there is no room for another call.

### S32 · Log format and grep output.

[原文定位](https://arxiv.org/html/2611.25123v1#A2.SS0.SSS0.Px1)

Each log record is a header line (e.g. [turn 4 tool get_document(...)]) followed by its text, and grep_history matches the text line by line; records of earlier grep_history outputs are skipped, since they only repeat older matches.

The output starts with the number of matching lines by source, then lists the matches grouped under their record’s header, with line numbers within the record (: marks a match, - a context line, -- a gap).

Matches are returned oldest first, ten per page by default (at most 30), with one surrounding line by default (at most three).

Each response is capped at 6K characters, ends at a whole match and gives the offset for continuing the listing.

Lines are clipped to 300 characters around the match, an invalid pattern returns the compiler’s error, and a search that takes more than 10 s is stopped with an error.

An example on a small log:

### S33 · Fitting the compaction call.

[原文定位](https://arxiv.org/html/2611.25123v1#A2.SS0.SSS0.Px2)

Several large tool outputs in one turn can push the context past \tau before the agent can compact, but the compaction prompt must still fit in W .

We estimate tokens from characters, calibrated on the last call’s exact prompt-token count, and drop the oldest turns (always keeping the system prompt, the task and the latest turn), then shorten the latest tool outputs if needed, until the prompt fits.

If the model answers the compaction request with a tool call instead of text, its final reasoning is used as the summary.

### S34 · Masking.

[原文定位](https://arxiv.org/html/2611.25123v1#A3.SS0.SSS0.Px1)

Lindenbauer et al. (2025) keep the last M observations.

With a fixed context window, we mask observations according to a token budget. When the next model call would exceed \tau , the oldest unmasked observations are replaced by the placeholder until the context is below \tau/2 . In stream tasks, these observations are the incoming user messages.

Since Qwen3.5 (Qwen Team, 2026) retains the reasoning from

every turn in the current episode, masking observations

alone may not free enough space. In that case, we remove

reasoning from the oldest turns while preserving their

actions. We drop entire turns only if the prompt still

does not fit within the context window. As with compaction,

masking in batches keeps the prompt prefix unchanged

between masking events.

### S35 · MemGPT.

[原文定位](https://arxiv.org/html/2611.25123v1#A3.SS0.SSS0.Px2)

The main context is the system prompt with the working-context block, followed by a message queue headed by the task and a recursive summary.

At 70% of \tau the agent is warned.

At \tau , the queue is flushed: the oldest messages are evicted until about half the window remains, and the model writes a new recursive summary of the old summary and the evicted messages, in a call without tools.

Like MemGPT’s summarizer, tools are disabled during this call. When tools are available, the base model returned a memory-tool call instead of a summary in about one-third of context flushes.

conversation_search finds the messages (whole tool outputs or streamed batches) that contain a case-insensitive substring and reports their number, five per page.

Archival memory ranks passages with BM25 (Robertson and Zaragoza, 2009) instead of MemGPT’s embeddings and also returns five per page.

On ContextBench, each streamed operation allows up to 8 memory-tool replies, and the chain of replies within one operation is trimmed if it would overflow the window.

### S36 · Data.

[原文定位](https://arxiv.org/html/2611.25123v1#A4.SS0.SSS0.Px1)

We train on 4,000 episodes comprising three task types:

70% single-question OpenResearcher episodes,

15% three-question OpenResearcher sessions,

and 15% synthetic ContextBench-style streams. OpenResearcher (Li et al., 2026b) questions are English questions with answers of at most ten words (3,013 questions), searched over the OpenResearcher corpus of 14.9M web documents with Qwen3-Embedding-8B (Zhang et al., 2025); search returns the top 10 documents with their id, URL and first {\sim} 512 tokens.

get_document returns up to 8,192 tokens of a selected document.

To construct three-question training sessions, we shuffle the OpenResearcher training split with seed 2, partition it into triples and take the first 600 triples.

Each triple is presented as three numbered questions in one initial prompt and answered together as numbered \boxed{} lines.

The 60-turn budget is shared across the three questions, not enforced as separate 20-turn sessions.

A question may appear both in a single-question training episode and in a three-question session.

ContextBench training streams use seeds from 1000 on (evaluation uses 42–45), with KV Store at 1,000 or 2,000 records and Log Triage at 1,600 or 3,200 lines (1.5–6 \times the window), and 12 queries each.

### S37 · Turns as training sequences.

[原文定位](https://arxiv.org/html/2611.25123v1#A4.SS0.SSS0.Px2)

Each model call is one step.

Consecutive turns that extend the same context are merged into one training sequence. A context compaction or a new user turn in a stream starts a new sequence whose prompt is the full context available at that point.

Compaction and memory calls are sequences of their own, so summaries are trained too.

All training sequences within an episode share the same episode-level advantage, allowing RL to assign credit across context compactions without separate rewards for summaries or individual grep calls.

### S38 · Hyperparameters and compute.

[原文定位](https://arxiv.org/html/2611.25123v1#A4.SS0.SSS0.Px3)

Table 4 lists the hyperparameters, which are shared by all strategies.

We train with rLLM (Tan et al., 2025) on verl (Sheng et al., 2025), with vLLM (Kwon et al., 2023) for rollouts.

Each run uses 24 H100 GPUs (8 for the FSDP trainer, 16 for rollouts; ReAct uses 8 GPUs for rollouts because its rollouts are shorter), and a dense-retrieval server on 3 more GPUs is shared by all runs.

In total, training used about 6K H100-hours; MemGPT’s runs were the slowest, since its ContextBench rollouts make several hundred calls.

Base model

Qwen3.5-9B (thinking)

Algorithm

GRPO, std-normalized advantages

Prompts per step / rollouts per prompt

8 / 8

Steps

80

Learning rate / weight decay

10^{-6} / 0.1

Clip range (low / high)

0.2 / 0.28

KL penalty

low-variance KL, \beta=0.01

Loss aggregation

token mean

Dynamic sampling

drop uniform-reward groups

Off-policy correction

token-level TIS, cap 2

Async staleness threshold

0.5, partial rollouts

Temperature / top- p

0.7 / 0.95

Window W / generation G / threshold \tau

32,768 / 4,096 / 28,672

Turn budget T

30 per question

Free grep / memory-tool replies

up to 10 per episode

Reward

LLM judge (questions), grader (streams)

Retriever

Qwen3-Embedding-8B, top 10

Hardware

24 \times H100 per run (8 train, 16 rollout)

Table 4: Training Configuration. We report the model, optimization settings, interaction budgets, and hardware used for training. Training hyperparameters are shared across all context management strategies.

Figure 6: Per-Task Accuracy vs. Runtime After RL. We compare the accuracy and wall-clock runtime of RL-trained strategies on each evaluation task. Runtime is measured in minutes per episode, or per stream for ContextBench, and is shown on a logarithmic scale. Dashed lines indicate the Pareto frontier. Runtime measurements are approximate because episodes ran concurrently on shared inference and retrieval servers.

### S39 · Rewards.

[原文定位](https://arxiv.org/html/2611.25123v1#A4.SS0.SSS0.Px4)

OpenResearcher tasks use binary correctness rewards,

averaged across questions in three-question sessions.

ContextBench uses its official programmatic grader.

Neither summarization nor individual grep calls receive separate rewards.

### S40 · Benchmarks.

[原文定位](https://arxiv.org/html/2611.25123v1#A5.SS0.SSS0.Px1)

BCP-Multi uses the same tools and retriever as training, pointed at the BrowseComp-Plus (Chen et al., 2026) corpus.

We shuffle its 830 questions with Python’s random.Random(1).shuffle, take consecutive non-overlapping triples and discard the final two questions. This produces 276 episodes containing 828 questions, grouped identically across strategies and checkpoints.

Each initial prompt presents three questions and requests numbered final answers. The agent retains its context and memory as it works through the questions.

ContextBench (Shao et al., 2026) uses six KV Store levels (R520–R16000) and five Log Triage levels (L640–L12800), with four random seeds per level. Operations are delivered one per turn, using the benchmark’s official 32K-token budget and graders. KV values end with a hash that the grader requires.

AMA-Bench (Zhao et al., 2026) stream feeds each trajectory in {\sim} 12K-character chunks (189 trajectories of at most 128K tokens, 2,268 questions) and asks each question on a copy of the final state, following the benchmark’s per-query protocol.

AMA-Bench file gives every strategy grep_trajectory, the same tool as grep_history applied to the trajectory’s steps. Each session answers all 12 questions for one trajectory (60 turns; 208 trajectories; 2,496 questions). We evaluate BCP-Multi and AMA-Bench answers against references using gpt-5.6-sol (OpenAI, 2026). For BCP-Multi, we follow the BrowseComp grading rubric (Wei et al., 2025).

### S41 · Samples and re-evaluation.

[原文定位](https://arxiv.org/html/2611.25123v1#A5.SS0.SSS0.Px2)

Evaluations are conducted every ten training steps at a sampling temperature of 0.7.

ReAct, masking and MemGPT have two samples per checkpoint.

Our first evaluation harness discarded a compaction summary whenever the model answered the compaction request with a tool call and wrote the summary in its reasoning. Training was unaffected because it used a different serving path. We fixed the evaluation harness and re-evaluated SUPO and GrepMem at every checkpoint. For GrepMem on all benchmarks and SUPO on BCP-Multi and AMA-Bench file, we report only these re-evaluation results.

SUPO’s compactions on ContextBench and AMA-Bench stream offer no tools, so its two samples per checkpoint there are unaffected.

Masking, MemGPT and ReAct (which never compacts) were evaluated with the fixed harness.

For the reported RL-trained models, we drew one more sample for every strategy except ReAct, whose selected checkpoint was not retained, and two more for SUPO and GrepMem on the re-evaluated benchmarks, so each item is averaged over three samples (ReAct: two).

Costs after RL come from one of these samples, run for every strategy with the same settings (eight GPUs, up to 256 concurrent episodes); MemGPT’s third sample was split across several servers, so its costs are the mean of its two regular evaluations, which used the same settings.

Confidence intervals come from 10,000 paired bootstrap resamples of the evaluation items (questions, episodes, streams or trajectories). For AMA-Bench question types we resample trajectories.

### S42 · Single checkpoints.

[原文定位](https://arxiv.org/html/2611.25123v1#A6.SS0.SSS0.Px1)

Single checkpoints fluctuate by several points (Figure 3): SUPO on BCP-Multi drops from 42.9 at the preceding evaluation to 38.1 for the reported RL-trained model, and GrepMem on ContextBench Log Triage drops from 97.3 to 88.1 between two earlier evaluations.

### S43 · AMA-Bench stream by length and question type.

[原文定位](https://arxiv.org/html/2611.25123v1#A6.SS0.SSS0.Px2)

Table 5 breaks AMA-Bench stream down after RL.

GrepMem is within 2.3 points of SUPO on both length buckets and all four question types, with no statistically significant differences. Its largest gain is on trajectories longer than the window (+2.3 [ - 0.2, 4.9]).

Subset

SUPO

Mask.

MemGPT

GrepMem

\leq 32K tokens (124)

48.2

48.3

47.9

48.3

32K–128K tokens (65)

39.4

38.3

40.6

41.7

A: recall

48.8

48.3

49.2

50.0

B: causal inference

42.2

44.1

45.1

43.1

C: state updating

51.7

49.4

49.8

53.6

D: state abstraction

31.9

32.0

31.1

30.4

Table 5: AMA-Bench Stream Accuracy by Length and Question Type. We break down accuracy (%) after RL training by trajectory length and question type. Length groups are defined by whether trajectories fit within the 32K-token context window, with trajectory counts shown in parentheses. Question types cover recall, causal inference, state updating, and state abstraction. Bold text marks the best value in each row.

Benchmark

SUPO

Masking

MemGPT

GrepMem

BCP-Multi

1.15M / 84

949K / 51

1.97M / 101

1.22M / 88

AMA-Bench file

590K / 41

490K / 34

674K / 38

560K / 38

AMA-Bench stream

377K / 24

404K / 23

1.30M / 67

869K / 56

ContextBench

2.11M / 114

2.41M / 112

8.60M / 391

2.51M / 154

Table 6: Token Usage and LLM Calls After RL. We report the average token usage and number of LLM calls per episode for each strategy and benchmark. Each entry shows processed tokens / LLM calls, with tokens including prompt and generated tokens summed over all calls. ContextBench costs are measured per stream. ReAct is omitted because its selected checkpoint was not retained.

### S44 · Cost.

[原文定位](https://arxiv.org/html/2611.25123v1#A6.SS0.SSS0.Px3)

Table 6 lists the costs behind Figures 1 and 5, and Figure 6 plots accuracy against wall-clock time per episode instead of tokens.

GrepMem also lies on the accuracy–runtime Pareto frontier

for every task. On ContextBench, it is faster than SUPO, taking

38 versus 61 minutes per KV Store stream and 56 versus

84 minutes per Log Triage stream, as it generates shorter

summaries. We could not measure ReAct’s cost because its

selected checkpoint was not retained. ReAct stops when

its context window is full.
