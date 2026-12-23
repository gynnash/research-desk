---
schema_version: 1
kind: original_snapshot
title: 'Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM
  Agents'
source_id: paper-06d8e167-10aa-47b3-8e4d-3e7730fe8bdb
source: arXiv
authors:
- Zhang, Hejia
- Yu, Zhongming
- Ding, Yimin
- Chen, Wei-Ting
- Yu, Hengjia
- Ni, Wentao
- Liu, Yijun
- Xu, Cong
- Chen, Xin
- Yao, Matrix
- Zhao, Fan
- Zhao, Jishen
published_at: '2026-11-17'
source_version: v3
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.22245v3
captured_at: '2026-12-23T13:12:11.077319+00:00'
content_sha256: a093def34189c05303e10ed8f71dfd2666d04683217ca8de7b1f98856078df44
coverage: full_text
research_coverage: full_text
---

# Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.22245v3)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.22245v3)；响应 SHA-256：`5007930f960c3c956a0dd137c59250182bd9e345318266a22b8a62f5f9d2e368`；抓取时间：2026-12-23T13:11:10.268760+00:00。
- [text/html](https://arxiv.org/html/2611.22245v3)；响应 SHA-256：`6d73bb3ba49af696a94c17d4b204c77a6e3d0f1fbdb591464163d4bea6023e1a`；抓取时间：2026-12-23T13:11:16.579294+00:00。

## 抽取正文

### S1 · Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents

[原文定位](https://arxiv.org/html/2611.22245v3)

Hejia Zhang

††thanks: This work was done during an internship at Intel.

Affiliation: UC San Diego

Affiliation: Intel

Zhongming Yu

Affiliation: UC San Diego

Yimin Ding

Affiliation: UC San Diego

Wei-Ting Chen

Affiliation: UC San Diego

Hengjia Yu

Affiliation: UC San Diego

Wentao Ni

Affiliation: UC San Diego

Yijun Liu

Affiliation: UC San Diego

Cong Xu

Affiliation: Hewlett Packard Enterprise

Xin Chen

Affiliation: Intel

Matrix Yao

Affiliation: Intel

Fan Zhao

Affiliation: Intel

Jishen Zhao

Affiliation: UC San Diego

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.22245v3#abstract1)

Multi-agent delegation lets LLM systems distribute evidence collection across workers with separate contexts.

This creates a consistency challenge: facts retrieved by workers may be missing from the evidence available to the lead for a joint conclusion.

We introduce a benchmark and evidence-flow profiler for studying multi-agent memory inconsistency through controlled factual conflicts in Harvey LAB document-review tasks.

Pooled across three models with comparable generation spending, requiring delegation increases retrieval of both conflicting claims from 50.2% to 68.7% relative to single-agent execution, yet conflict detection falls from 16.2% to 13.2%.

Within this setting, workers report both claims for only 35.2% of retrieved pairs, and pooled matched comparisons show higher detection than single-agent execution when one worker reads both claims but lower detection when the claims are split across workers.

Worker-to-lead handoffs are a central target for improving conflict detection in multi-agent LLMs.

Figure 1: Multi-agent memory inconsistency. A and B give conflicting

CorpX FY2025 revenue figures.

(a) The single agent retrieves A, B, and A′; two workers also retrieve B′, completing

a second fact pair.

(b) Focusing on A/B, both facts occupy one single-agent context or separate worker contexts.

(c) B is read but omitted from a worker summary, leaving the lead with only A

and the conflict undetected.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.22245v3#S1)

Multi-agent LLM systems scale complex workflows by distributing work across agents with separate contexts.

In the orchestrator–worker pattern, a lead agent assigns subtasks to workers and combines their findings (Anthropic, 2024).

Research systems use this structure to explore multiple information sources in parallel and report gains over single-agent execution (Anthropic, 2025c).

Controlled evaluations nevertheless show that these gains depend on task structure and coordination choices (Kim et al., 2026).

Delegation, despite its parallel exploration gains, reshapes agent working memory.

In single-agent systems, working memory tracks task state across successive model calls (Sumers et al., 2024); under delegation, task information is distributed across agents’ contexts, messages, and shared artifacts, creating a coordination challenge (Yu et al., 2026c).

To analyze this gap, we study multi-agent memory consistency: whether task-relevant evidence remains available across local and shared states, where a joint conclusion requires it.

As Figure 1 illustrates, a worker can accurately summarize its assigned documents yet omit a claim needed to detect a conflict with another worker’s findings.

We examine this problem through factual conflict detection in document-review tasks, comparing single-agent execution (None), discretionary delegation (Optional), and mandatory delegation (Required).

Required reserves source inspection for workers assigned to document partitions.

Across three models and two runs per model under common per-task dollar allowances, Required increases retrieval of both conflicting claims (Source Reads Pair Recall) from 50.2% to 68.7% relative to None, yet conflict detection (Judge Pass) falls from 16.2% to 13.2%.

Optional achieves the highest pooled detection rate, at 24.2%.

Tracing the conflicting claims leads to

the largest drop in evidence preservation at the worker-to-lead handoff.

Under Required, Pair Recall falls from 68.7% at Source Reads to 24.4% at Lead Evidence.

Workers report both claims for only 35.2% of the pairs they collectively retrieve, leaving the lead without the complete pair its workers retrieved.

As the first stage-wise empirical study of multi-agent memory inconsistency, this paper makes three key contributions:

•

Benchmark and profiler (§3).

We construct 73 controlled numerical conflicts across 11 Harvey LAB document-review tasks (Grupen et al., 2026), with a profiler tracing both claims through Source Reads, Worker Reports, Lead Evidence, and the Final Report.

Pair Recall measures evidence coverage separately from semantic conflict detection under the three delegation policies.

•

Evidence loss at the worker-to-lead handoff (§4.3).

Pooled across models and runs under comparable generation spending, Required retrieves more complete evidence pairs than None but detects fewer conflicts.

The largest measured loss occurs at the worker-to-lead handoff, where workers omit claims.

•

Different outcomes for Same and Split evidence (§4.4).

In pooled cohorts defined by Required’s Source Reads, Required detects more conflicts than None on identical cases when one worker reads both claims (34.2% versus 22.5%), but fewer when the claims are split across workers (10.0% versus 18.9%).

### S4 · 2 Background and Related Work

[原文定位](https://arxiv.org/html/2611.22245v3#S2)

Figure 2: Benchmark construction and evidence measurement.

(a) Controlled edits introduce numerical conflicts into Harvey LAB

document collections; agents generate a red-flags report, which is

evaluated against the specified conflicts.

(b) None, Optional, and Required control delegation and lead source access.

(c) The profiler correlates captured traffic, agent/tool events, and

artifacts to measure Pair Recall across four stages and a separate

Judge Pass outcome. Same/Split separates pairs supplied by one individual

from pairs supplied only across individuals; at the lead, provenance

refers to immediate contributors.

### S5 · 2.1 Scaling and Delegation in Agent Systems

[原文定位](https://arxiv.org/html/2611.22245v3#S2.SS1)

LLM agents interleave reasoning traces with actions on external environments (Yao et al., 2023) and retain information across steps and trials through memory and reflection (Shinn et al., 2023; Park et al., 2023; Wang et al., 2024a).

Multi-agent systems divide tasks among communicating agents with assigned roles (Li et al., 2023; Qian et al., 2024; Guo et al., 2024).

In the orchestrator–worker pattern, a lead plans and synthesizes while workers execute subtasks (Anthropic, 2024; Anthropic, 2025c); Magentic-One similarly separates orchestration from specialized execution (Fourney et al., 2024).

AutoGen supports configurable conversations among agents and tools (Wu et al., 2024), while MetaGPT structures collaboration through specialized roles and standard operating procedures (Hong et al., 2024).

Coding agents have followed the same path.

SWE-bench evaluates the resolution of real GitHub issues by editing a repository (Jimenez et al., 2024).

SWE-agent addresses it through a purpose-built agent–computer interface (Yang et al., 2024), OpenHands provides an open platform for developer agents that supports coordination among multiple agents (Wang et al., 2025), and MAGIS divides planning and coding among four role-specific agents (Tao et al., 2024).

Current coding harnesses provide subagents that work in their own context windows or threads and return summaries to the main agent (Anthropic, 2026; OpenAI, 2026).

For long-form writing, STORM gathers material through simulated conversations in which writers with different perspectives question a source-grounded expert (Shao et al., 2024), and DeepResearch Bench evaluates the reports and citations of deep-research agents (Du et al., 2026).

Multi-agent debate was proposed to improve factuality and reasoning (Du et al., 2024), yet a single agent with strong prompts nearly matches the best discussion methods (Wang et al., 2024b), and debate systems do not reliably outperform self-consistency or ensembling without careful tuning (Smit et al., 2024).

The benefit of multi-agent over single-agent systems diminishes as model capabilities improve (Gao et al., 2025), and single agents match or outperform multi-agent systems on multi-hop reasoning when reasoning tokens are held constant (Tran and Kiela, 2026).

Controlled comparisons show that agent-system performance depends on task structure (Kim et al., 2026).

Agentic systems can be designed automatically (Hu et al., 2025a), although automatically designed multi-agent systems can incur greater cost without outperforming strong single-agent baselines (Jwalapuram et al., 2026).

Context policies govern which evidence agents receive and retain (Yu et al., 2026b); history edits can also increase execution cost when they disrupt prefix caching, even with fewer prompt tokens (Yu et al., 2026a).

For coding agents, masking old observations halves cost relative to an unmanaged history while matching the solve rate of LLM summarization (Lindenbauer et al., 2025), and compaction can silently remove task constraints (Salle et al., 2026).

Iterative context rewriting can likewise erode details over time (Zhang et al., 2026b).

For delegated workflows, we track which retrieved facts reach the lead and final report, together with conflict detection and generation spending.

### S6 · 2.2 Distributed Evidence and Multi-Agent Failures

[原文定位](https://arxiv.org/html/2611.22245v3#S2.SS2)

MAST categorizes failures in multi-agent traces across frameworks (Cemri et al., 2025), and AgentDebug diagnoses errors in agent trajectories and supplies corrective feedback (Zhu et al., 2025).

Failure attribution methods aim to identify the agent and step responsible for a failed trajectory (Zhang et al., 2025b; Zhang et al., 2026a).

HiddenBench tests collective reasoning and communication by supplying complete information to single agents and distributing facts across multi-agent groups (Li et al., 2026).

In our setting, both single-agent and multi-agent systems must first retrieve evidence from document collections and then produce long-form reports, exposing what happens before and after workers select findings to report.

A practitioner account attributes conflicting subagent outputs to context that the subagents do not share and recommends sharing full agent traces (Yan, 2025), whereas recommended subagent designs return condensed summaries to the lead (Anthropic, 2025b; Anthropic, 2025a).

An information-theoretic analysis treats a model that compresses context for another model as a noisy channel and finds that the mutual information between a context and its compression predicts downstream performance (He et al., 2026).

We measure this handoff for specified claims.

Tracing tools provide a complementary basis for inspecting these workflows.

AgentSight correlates LLM traffic with system events (Zheng et al., 2025), and PROV-AGENT connects agent interactions to workflow provenance (Souza et al., 2025).

Our profiler uses captured execution records to track specified conflicting claims: which agents read them, which contributors report them, and whether the final report identifies their discrepancy.

### S7 · 2.3 Agent Memory and Conflicting Evidence

[原文定位](https://arxiv.org/html/2611.22245v3#S2.SS3)

MemGPT manages memory tiers to extend an agent’s limited context window (Packer et al., 2023), and surveys organize the design and evaluation of agent memory (Zhang et al., 2025d; Hu et al., 2025b).

Benchmarks test long-term memory across conversation sessions (Maharana et al., 2024; Wu et al., 2025).

G-Memory organizes multi-agent collaboration trajectories in a three-tier graph hierarchy (Zhang et al., 2025a).

An architectural account of multi-agent memory separates update visibility from conflict resolution over shared or distributed state (Yu et al., 2026c).

StateFuse designs memory interfaces that preserve conflicting claims (Volkov et al., 2026), while Facts Without Rules traces privacy-related usage constraints lost during handoffs (Wang et al., 2026).

Inconsistency also arises among the context views served to a single coding agent: CodeNib compiles lexical, dense, and structural views of one commit so that their results can be cross-checked, and reports that incrementally maintained views can diverge from a full rebuild even when every update completes without error (Yu et al., 2026b).

We trace known factual comparisons through source inspection and worker reporting in document analysis, measuring whether both claims remain available for a joint conclusion.

Knowledge-conflict studies examine how models respond when supplied passages contradict parametric knowledge or one another (Longpre et al., 2021; Chen et al., 2022; Xie et al., 2024; Xu et al., 2024).

WikiContradict and ContraDoc evaluate models on contradictory passages and self-contradictory documents (Hou et al., 2024; Li et al., 2024).

Model performance also degrades when relevant information sits in the middle of a long context (Liu et al., 2024), and summarizing the insights repeated across many documents remains an open challenge for long-context LLMs and RAG systems (Laban et al., 2024).

These evaluations give a single system the evidence to be reconciled, whereas our setting requires separate agents to retrieve and report both claims before any model can compare them.

FEVER evaluates supporting-evidence recovery alongside claim verification (Thorne et al., 2018), and HotpotQA evaluates supporting facts alongside multi-hop answers (Yang et al., 2018).

Adapting the complete-evidence-group principle to the two claims defining a planted conflict lets us measure evidence recovery at each stage separately from semantic detection.

### S8 · 3 Benchmark and Measurement

[原文定位](https://arxiv.org/html/2611.22245v3#S3)

We evaluate whether agents flag planted numerical conflicts in their reports, using the document edits, delegation policies, and profiling pipeline summarized in Figure 2.

### S9 · 3.1 Conflict Injection in Harvey LAB

[原文定位](https://arxiv.org/html/2611.22245v3#S3.SS1)

Figure 3: Summary of observed patterns in delegation, evidence

preservation, and conflict detection.

(a) Model-dependent Optional behavior motivates measuring Required

to separate delegation choice from delegated execution.

(b) Required’s greater evidence collection translates poorly into Judge Pass.

(c) Required has larger Pair Recall drops for all three models, with most of its

loss between Source Reads and Lead Evidence.

Worker Reports uses all 146 conflict observations per model/policy, including

executions without workers; None has zero worker contribution.

Percentage-point changes use unrounded rates.

We build on 11 Harvey LAB due-diligence tasks in which agents review document directories and write red-flags reports (Grupen et al., 2026).

Each task retains its original instructions and document collection, with controlled factual edits and conflict-specific grading criteria.

To plant conflict i , we replace selected appearances of a recurring numerical value A_{i} with B_{i} in designated directories, leaving A_{i} unchanged elsewhere.

Each conflict specification records the values, source locations, permitted equivalent representations, edits, and grading criteria.

Five to seven conflicts appear per task, totaling 73; all conflicts in a task are evaluated against the same report.

Agents receive the ordinary task prompt and edited documents.

The evaluator keeps the conflict specifications and grading rubrics separate from the agent inputs.

A successful report flags the discrepancy, states the need for reconciliation, and accurately treats the quantitative comparison.

### S10 · 3.2 Delegation Policies

[原文定位](https://arxiv.org/html/2611.22245v3#S3.SS2)

Every policy receives the same task and edited corpus.

Under None, one agent inspects documents and writes the report.

Under Optional, the lead may inspect sources itself, create workers, and assign overlapping reviews.

Under Required, workers inspect assigned document partitions while the lead coordinates and synthesizes their findings without reading source documents.

Workers can also contribute to a shared report draft.

Optional and Required permit up to ten concurrent workers, with additional instances possible across continuation phases.

Optional measures whether models choose to delegate, whereas Required evaluates execution under mandatory delegation.

It adapts the separation of coordination and execution used by Magentic-One, which routes tool use through specialized agents (Fourney et al., 2024), and the original AgentOrchestra planner, which delegates environment interaction to sub-agents (Zhang et al., 2025c).

In our document tasks, this policy combines mandatory delegation, partitioned source assignments, and restricted lead access.

### S11 · 3.3 Evidence-Flow Profiling

[原文定位](https://arxiv.org/html/2611.22245v3#S3.SS3)

Our profiler captures model requests and responses through a local proxy and correlates them with SDK events, native traces, tool outputs, and report artifacts.

Agent and tool-call identifiers attribute evidence to its reader, sender, or recipient within the trajectory prefix that produced the graded report.

Source evidence is counted from returned content, including search excerpts.

We follow four measurement stages.

Source Reads captures endpoints visible in source-tool outputs; Worker Reports captures outgoing worker messages and completion reports, including peer-directed messages.

Lead Evidence combines incoming evidence with the lead’s permitted source reads.

Final Report contains endpoints in the selected, graded deliverable.

Figures and tables abbreviate these as Source, Worker, Lead, and Final.

A uniform matcher identifies endpoints through fact-specific anchors and verified equivalent representations.

We track outgoing messages and incoming receipts separately, using plaintext collaboration traces for GPT-6 delegated executions.

Source Reads, Worker Reports, and Lead Evidence accumulate observations through the graded checkpoint; Final Report measures the selected deliverable.

### S12 · 3.4 Pair Recall and Conflict Detection

[原文定位](https://arxiv.org/html/2611.22245v3#S3.SS4)

Source Reads

Worker Reports

Lead Evidence

Final Report

Judge

Cost

Model

Delegation

Total

Same

Split

Total

Same

Split

Total

Same

Split

Both

Pass

( \times budget)

GPT-5.6

Luna

None

69.9

69.9

0.0

—

69.9

69.9

0.0

21.2

15.8

0.96

Optional

67.1

65.1

2.1

0.7

0.7

0.0

63.0

63.0

0.0

26.0

23.3

0.95

Required

78.8

32.9

45.9

24.0

18.5

5.5

24.0

18.5

5.5

11.6

10.3

1.02

GPT-6

Luna

None

59.6

59.6

0.0

—

59.6

59.6

0.0

17.8

17.1

0.95

Optional

65.1

63.7

1.4

0.7

0.7

0.0

63.7

63.7

0.0

19.9

19.2

0.95

Required

61.6

26.0

35.6

18.5

13.0

5.5

18.5

13.0

5.5

12.3

11.6

0.96

Claude

Haiku 5.5

None

21.2

21.2

0.0

—

21.2

21.2

0.0

15.8

15.8

0.95

Optional

56.2

24.0

32.2

37.0

24.7

12.3

37.7

28.8

8.9

31.5

30.1

0.98

Required

65.8

17.1

48.6

30.8

17.8

13.0

30.8

17.8

13.0

23.3

17.8

0.97

Pooled

None

50.2

50.2

0.0

—

50.2

50.2

0.0

18.3

16.2

0.95

Optional

62.8

50.9

11.9

12.8

8.7

4.1

54.8

51.8

3.0

25.8

24.2

0.96

Required

68.7

25.3

43.4

24.4

16.4

8.0

24.4

16.4

8.0

15.8

13.2

0.98

Table 1: Pair Recall and conflict detection under common generation allowances. All entries except Cost are percentages. Two runs per model yield n=146 conflict observations per model/policy ( n=438 per pooled policy). Total and Both give Pair Recall; at the first three stages, Total is divided into Same and Split (gray) by reader or contributor (Section 3.4). A dash denotes no worker channel. Cost is mean generation spending divided by the common $59.60 per-round allowance, excluding judging. Cell shading is proportional to the value on a common 0–80% scale. Bold marks the highest Pair Recall and Judge Pass rate within each model or the pooled rows.

For conflict observation i , let G_{i}=\{A_{i},B_{i}\} be its planted pair and let E_{i}^{t} contain the endpoints observed at stage t , pooled across eligible agents or artifacts.

Adapting FEVER’s complete-evidence-group evaluation (Thorne et al., 2018; Sheffield NLP, 2018), we define Pair Recall as

R_{\mathrm{pair}}^{t}=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\!\left[G_{i}\subseteq E_{i}^{t}\right].

(1)

A conflict earns pair credit when both endpoints are present, regardless of unrelated evidence.

Table 1 labels this quantity Total at the first three stages and Both at Final Report.

At the first three stages, we separate Same, where one individual supplies both endpoints, from Split, where only the contributors’ union contains both.

Same takes precedence when multiple routes exist, giving R_{\mathrm{pair}}^{t}=R_{\mathrm{same}}^{t}+R_{\mathrm{split}}^{t} .

These labels describe cumulative provenance across the trajectory, identifying readers at Source Reads, sending workers at Worker Reports, and immediate contributors at Lead Evidence.

For example, under Optional, a lead-read A_{i} and worker-supplied B_{i} form Split, whereas one worker supplying both forms Same.

Because Final Report is a single artifact, it uses Both without a Same/Split breakdown.

An LLM judge (claude-sonnet-5) grades the reports, using model-based evaluation (Zheng et al., 2023).

Our rubric has two criteria per conflict: identifying the discrepancy and accurately treating its quantitative comparison.

Judge Pass requires both criteria, including an explicit flag for the specified conflict; its rate measures conflict detection.

We evaluate semantic grades alongside endpoint presence.

Judge Pass evaluates each planted conflict individually.

### S13 · 4 Experimental Results

[原文定位](https://arxiv.org/html/2611.22245v3#S4)

We first examine models’ delegation choices and worker contributions (§4.2).

We then compare evidence collection with conflict detection and trace where Pair Recall declines (§4.3).

Finally, we compare Required and None on matched cases grouped by whether one worker reads both conflicting claims or the claims are split across workers (§4.4).

### S14 · 4.1 Experimental Setup

[原文定位](https://arxiv.org/html/2611.22245v3#S4.SS1)

Figure 4: Examination of how multi-agent memory consistency relates to conflict detection

via conditioned Sankey diagrams comparing matched cases.

Pooled across runs, Required has higher Judge Pass than matched None in

the Same cohorts, but lower Judge Pass in the Split cohorts. This pattern

holds for both Source Reads and Lead Evidence groupings.

We evaluate GPT-5.6 Luna and GPT-6 Luna through the Codex SDK, and Claude Haiku 5.5 through the Claude Code SDK.

Each model runs each policy twice on all 11 tasks, yielding 198 task executions and 1,314 conflict observations.

This gives 146 observations per model/policy and 438 per pooled policy, with repeated conflicts clustered within tasks.

Generation uses common per-task dollar allowances totaling $59.60 per round.

When spending remains below a configured fraction of the allowance, the system continues its native session to review and revise the report, retaining its history and cumulative spending.

Accounting covers all lead and worker calls, including revisions, compaction, and paid interruptions; judging is excluded.

Because a phase finishes before the controller checks whether to stop, spending can exceed the target budget, with mean spending per model/policy ranging from 0.95 to 1.02 times the allowance.

Table 1 reports Pair Recall, evidence provenance, Judge Pass, and spending for each model/policy.

Figure 3 summarizes the main patterns in these results.

### S15 · 4.2 Delegation Behavior and Worker Contributions

[原文定位](https://arxiv.org/html/2611.22245v3#S4.SS2)

Under Optional, Haiku creates workers in all 22 executions, whereas GPT-5.6 does so in 9/22 and GPT-6 in 10/22 (Figure 3a).

Workers also contribute different amounts of evidence.

Across all 146 conflict observations per model, both GPT models’ Worker Reports achieve Pair Recall of only 0.7% (1/146) under Optional, compared with 24.0% under Required for GPT-5.6 and 18.5% for GPT-6.

Haiku’s workers achieve 37.0% under Optional and 30.8% under Required.

Required lets us compare evidence preservation under mandatory delegation across models with different tendencies to delegate.

### S16 · 4.3 From Evidence Collection to Conflict Detection

[原文定位](https://arxiv.org/html/2611.22245v3#S4.SS3)

Pooled across models and runs, Required increases Source Reads Pair Recall to 68.7%, compared with 50.2% under None, but Judge Pass falls from 16.2% to 13.2% (Figure 3b).

Optional reaches 62.8% Source Pair Recall and 24.2% detection.

Collecting more evidence at the source stage therefore does not guarantee higher conflict detection in the final report.

The gap is visible within each model.

Relative to None, Required raises Source Reads Pair Recall by 8.9 percentage points (pp) for GPT-5.6 and 2.1 pp for GPT-6, while detection falls by 5.5 pp for each.

Haiku gains 44.5 pp in Source Pair Recall but only 2.1 pp in detection.

Optional has the highest detection rate for all three models.

Figure 3c shows the difference between Source Reads and Final Report Pair Recall, divided into the decline before and after Lead Evidence.

Required has a larger total decline than None for every model, with most of its decline occurring before the lead.

Under None, source reads enter the lead’s evidence, so there is no drop between those two stages.

Each bar measures percentage-point changes over all 146 conflict observations for that model and policy.

Across all 438 Required observations, Source Reads contain both claims in 301 cases (68.7%), compared with 107 (24.4%) at Worker Reports and Lead Evidence.

Of the 301 pairs present at Source Reads, 106 also appear in Worker Reports (35.2%).

Worker Reports and Lead Evidence have identical labels, locating the observed handoff gap between source inspection and worker reporting.

Collective retrieval therefore often fails to provide the lead with both claims needed to detect a conflict.

### S17 · 4.4 Evidence Distribution in Matched Cases

[原文定位](https://arxiv.org/html/2611.22245v3#S4.SS4)

Figure 4 examines whether conflict detection differs when one agent supplies both claims and when the claims are split across agents.

Same and Split cohorts are defined by Required’s observed evidence distribution, with None evaluated on the identical model, run, task, and conflict instances.

The upper group conditions on Source Reads and the lower group on Lead Evidence.

Each cohort’s size n applies to both policies, with percentages calculated within that cohort.

Pooled across runs, Required achieves Judge Pass on 38/111 observations (34.2%) in the Source Reads Same group, compared with 25/111 (22.5%) under None.

In the Split group, it detects 19/190 (10.0%), compared with 36/190 (18.9%).

Conditioning on Lead Evidence gives the same direction: 72.2% versus 33.3% for Same, and 17.1% versus 28.6% for Split.

Required’s advantage over None is concentrated in cases where one agent supplies both claims.

Shared-draft reads and arithmetic reconstruction can change a pair from Split at Source Reads to Same at Lead Evidence.

The two groupings therefore describe evidence contributors at their respective stages.

### S18 · 5 Conclusion

[原文定位](https://arxiv.org/html/2611.22245v3#S5)

Answering where factual conflicts disappear in multi-agent LLM systems requires separating retrieval coverage from distributed memory consistency.

While mandatory delegation (Required) broadens collective source retrieval over single-agent execution (None), net conflict detection drops because evidence fractures across two stages.

First, at the worker-to-lead handoff, workers summarizing isolated partitions lack the cross-document context needed to recognize figures that appear unproblematic in isolation as conflicting across documents, omitting one or both claims in 73.2% of split-evidence cases compared with 50.5% when a single worker reads both.

Second, even when both conflicting claims reach the lead, conflict resolution depends heavily on provenance: leads flag 72.2% of conflicts supplied by a single contributor (Same), yet only 17.1% when claims arrive divided across separate worker reports (Split).

For system designers, these findings caution against rigid, non-overlapping context partitioning on cross-document verification tasks; permitting overlapping source access and lead source inspection (Optional) consistently outperforms both single-agent and strictly partitioned execution.

More broadly, end-to-end task accuracy masks opposing retrieval gains and coordination losses.

Our benchmark and evidence-flow profiler allow practitioners to separate source discovery, handoff retention, and lead synthesis, providing a testbed for structured reporting protocols and conflict-preserving multi-agent memory.

### S19 · Limitations

[原文定位](https://arxiv.org/html/2611.22245v3#Sx1)

Our evidence comes from 11 Harvey LAB tasks with planted numerical conflicts and two runs per model.

Broader document domains, non-numerical conflicts, and more repetitions would test how widely the observed patterns hold, with uncertainty estimates accounting for shared tasks.

The profiler measures cumulative evidence presence; tracing when both claims become jointly available would extend this analysis.

Manual inspection identified three saved Judge Pass labels that credited neighboring comparisons rather than the planted conflict; broader human review could refine endpoint matching and semantic grading.

Required combines mandatory delegation, partitioned source assignments, and restricted lead access, while model families use different SDKs.

The matched groups also reflect agents’ observed retrieval and reporting choices.

Supplying identical evidence while varying which agents receive it would help separate the effect of distribution from retrieval difficulty.

Reporting interventions could then test whether preserving paired claims improves detection.

Budgets were calibrated from observed spending, and GPT-5.6 Required checkpoints were selected retrospectively; future evaluations should fix budgets and checkpoint rules in advance.

### S20 · References

[原文定位](https://arxiv.org/html/2611.22245v3#bib)

Anthropic (2024)

Anthropic

Building effective agents.

Note: Engineering report, December 19

External Links: Link

Cited by: §1,

§2.1.

Anthropic (2025a)

Anthropic

Building agents with the Claude Agent SDK.

Note: Engineering report, September 29

External Links: Link

Cited by: §2.2.

Anthropic (2025b)

Anthropic

Effective context engineering for AI agents.

Note: Engineering report, September 29

External Links: Link

Cited by: §2.2.

Anthropic (2025c)

Anthropic

How we built our multi-agent research system.

Note: Engineering report, June 13

External Links: Link

Cited by: §1,

§2.1.

Anthropic (2026)

Anthropic

Create custom subagents.

Note: Claude Code documentation, accessed November 16, 2026

External Links: Link

Cited by: §2.1.

Cemri et al. (2025)

M. Cemri, M. Z. Pan, S. Yang, L. A. Agrawal, B. Chopra, R. Tiwari, K. Keutzer, A. Parameswaran, D. Klein, K. Ramchandran, M. Zaharia, J. E. Gonzalez, and I. Stoica

Why do multi-agent LLM systems fail?.

In Advances in Neural Information Processing Systems, Datasets and Benchmarks Track,

External Links: Link

Cited by: §2.2.

Chen et al. (2022)

H. Chen, M. Zhang, and E. Choi

Rich knowledge sources bring complex knowledge conflicts: recalibrating models to reflect conflicting evidence.

In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing,

pp. 2292–2307.

External Links: Document,

Link

Cited by: §2.3.

Du et al. (2026)

M. Du, B. Xu, C. Zhu, L. Zhang, X. Wang, and Z. Mao

DeepResearch Bench: a comprehensive benchmark for deep research agents.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.1.

Du et al. (2024)

Y. Du, S. Li, A. Torralba, J. B. Tenenbaum, and I. Mordatch

Improving factuality and reasoning in language models through multiagent debate.

In Proceedings of the 41st International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 235, pp. 11733–11763.

External Links: Link

Cited by: §2.1.

Fourney et al. (2024)

A. Fourney, G. Bansal, H. Mozannar, C. Tan, E. Salinas, E. Zhu, F. Niedtner, G. Proebsting, G. Bassman, J. Gerrits, J. Alber, P. Chang, R. Loynd, R. West, V. Dibia, A. Awadallah, E. Kamar, R. Hosn, and S. Amershi

Magentic-one: a generalist multi-agent system for solving complex tasks.

Note: arXiv:2411.04468

External Links: Link

Cited by: §2.1,

§3.2.

Gao et al. (2025)

M. Gao, Y. Li, B. Liu, Y. Yu, P. Wang, C. Lin, and F. Lai

Single-agent or multi-agent systems? Why not both?.

Note: arXiv:2505.18286

External Links: Link

Cited by: §2.1.

Grupen et al. (2026)

N. Grupen, G. Pereyra, and J. Pereyra

Open-sourcing harvey’s long horizon legal agent benchmark.

Note: Benchmark release, May 6

External Links: Link

Cited by: 1st item,

§3.1.

Guo et al. (2024)

T. Guo, X. Chen, Y. Wang, R. Chang, S. Pei, N. V. Chawla, O. Wiest, and X. Zhang

Large language model based multi-agents: a survey of progress and challenges.

In Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence,

pp. 8048–8057.

External Links: Document,

Link

Cited by: §2.1.

He et al. (2026)

S. He, A. Narayan, I. Khare, S. Linderman, C. Ré, and D. Biderman

An information theoretic perspective on agentic system design.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.2.

Hong et al. (2024)

S. Hong, M. Zhuge, J. Chen, X. Zheng, Y. Cheng, J. Wang, C. Zhang, Z. Wang, S. Yau, Z. Lin, L. Zhou, C. Ran, L. Xiao, C. Wu, and J. Schmidhuber

MetaGPT: meta programming for a multi-agent collaborative framework.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.1.

Hou et al. (2024)

Y. Hou, A. Pascale, J. Carnerero-Cano, T. Tchrakian, R. Marinescu, E. Daly, I. Padhi, and P. Sattigeri

WikiContradict: a benchmark for evaluating LLMs on real-world knowledge conflicts from Wikipedia.

In Advances in Neural Information Processing Systems,

Vol. 37, pp. 109701–109747.

External Links: Link

Cited by: §2.3.

Hu et al. (2025a)

S. Hu, C. Lu, and J. Clune

Automated design of agentic systems.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.1.

Hu et al. (2025b)

Y. Hu, S. Liu, Y. Yue, G. Zhang, B. Liu, F. Zhu, J. Lin, H. Guo, S. Dou, Z. Xi, S. Jin, J. Tan, Y. Yin, J. Liu, Z. Zhang, Z. Sun, Y. Zhu, H. Sun, B. Peng, Z. Cheng, X. Fan, J. Guo, X. Yu, Z. Zhou, Z. Hu, J. Huo, J. Wang, Y. Niu, Y. Wang, Z. Yin, X. Hu, Y. Liao, Q. Li, K. Wang, W. Zhou, Y. Liu, D. Cheng, Q. Zhang, T. Gui, S. Pan, Y. Zhang, P. Torr, Z. Dou, J. Wen, X. Huang, Y. Jiang, and S. Yan

Memory in the age of AI agents.

Note: arXiv:2512.13564

External Links: Link

Cited by: §2.3.

Jimenez et al. (2024)

C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, and K. Narasimhan

SWE-bench: can language models resolve real-world GitHub issues?.

In International Conference on Learning Representations,

pp. 54107–54157.

External Links: Link

Cited by: §2.1.

Jwalapuram et al. (2026)

P. Jwalapuram, H. Lin, C. Li, F. Jiao, S. Wang, Y. Ming, Z. Ke, C. Qin, G. Carenini, and S. Joty

The illusion of multi-agent advantage.

Note: arXiv:2606.13003, version 2

External Links: Link

Cited by: §2.1.

Kim et al. (2026)

Y. Kim, K. Gu, C. Park, C. Park, S. Schmidgall, A. A. Heydari, Y. Yan, Z. Zhang, Y. Zhuang, Y. Liu, M. Malhotra, P. P. Liang, H. W. Park, Y. Yang, X. Xu, Y. Du, S. Patel, T. Althoff, D. McDuff, and X. Liu

Towards a science of scaling agent systems.

Note: arXiv:2512.08296, version 3

External Links: Link

Cited by: §1,

§2.1.

Laban et al. (2024)

P. Laban, A. Fabbri, C. Xiong, and C. Wu

Summary of a haystack: a challenge to long-context LLMs and RAG systems.

In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing,

pp. 9885–9903.

External Links: Document,

Link

Cited by: §2.3.

Li et al. (2023)

G. Li, H. A. A. K. Hammoud, H. Itani, D. Khizbullin, and B. Ghanem

CAMEL: communicative agents for “mind” exploration of large language model society.

In Advances in Neural Information Processing Systems,

Vol. 36, pp. 51991–52008.

External Links: Link

Cited by: §2.1.

Li et al. (2024)

J. Li, V. Raheja, and D. Kumar

ContraDoc: understanding self-contradictions in documents with large language models.

In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),

pp. 6509–6523.

External Links: Document,

Link

Cited by: §2.3.

Li et al. (2026)

Y. Li, A. Naito, and H. Shirado

Systematic failures in collective reasoning under distributed information in multi-agent LLMs.

In Proceedings of the 43rd International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 306, pp. 69250–69268.

External Links: Link

Cited by: §2.2.

Lindenbauer et al. (2025)

T. Lindenbauer, I. Slinko, L. Felder, E. Bogomolov, and Y. Zharov

The complexity trap: simple observation masking is as efficient as LLM summarization for agent context management.

Note: arXiv:2508.21433

External Links: Link

Cited by: §2.1.

Liu et al. (2024)

N. F. Liu, K. Lin, J. Hewitt, A. Paranjape, M. Bevilacqua, F. Petroni, and P. Liang

Lost in the middle: how language models use long contexts.

Transactions of the Association for Computational Linguistics 12, pp. 157–173.

External Links: Document,

Link

Cited by: §2.3.

Longpre et al. (2021)

S. Longpre, K. Perisetla, A. Chen, N. Ramesh, C. DuBois, and S. Singh

Entity-based knowledge conflicts in question answering.

In Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing,

pp. 7052–7063.

External Links: Document,

Link

Cited by: §2.3.

Maharana et al. (2024)

A. Maharana, D. Lee, S. Tulyakov, M. Bansal, F. Barbieri, and Y. Fang

Evaluating very long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 13851–13870.

External Links: Document,

Link

Cited by: §2.3.

OpenAI (2026)

OpenAI

Subagents.

Note: Codex documentation, accessed November 16, 2026

External Links: Link

Cited by: §2.1.

Packer et al. (2023)

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez

MemGPT: towards LLMs as operating systems.

Note: arXiv:2310.08560

External Links: Link

Cited by: §2.3.

Park et al. (2023)

J. S. Park, J. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein

Generative agents: interactive simulacra of human behavior.

In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology,

pp. 1–22.

External Links: Document,

Link

Cited by: §2.1.

Qian et al. (2024)

C. Qian, W. Liu, H. Liu, N. Chen, Y. Dang, J. Li, C. Yang, W. Chen, Y. Su, X. Cong, J. Xu, D. Li, Z. Liu, and M. Sun

ChatDev: communicative agents for software development.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 15174–15186.

External Links: Document,

Link

Cited by: §2.1.

Salle et al. (2026)

J. Salle, H. Bhatnagar, M. Bethge, S. Abdelnabi, and M. Andriushchenko

Benchmarks are surprisingly compaction-friendly.

Note: arXiv:2610.31778

External Links: Link

Cited by: §2.1.

Shao et al. (2024)

Y. Shao, Y. Jiang, T. A. Kanell, P. Xu, O. Khattab, and M. S. Lam

Assisting in writing Wikipedia-like articles from scratch with large language models.

In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),

pp. 6252–6278.

External Links: Document,

Link

Cited by: §2.1.

Sheffield NLP (2018)

Sheffield NLP

FEVER scorer.

Note: Official evaluation implementation; accessed November 6, 2026

External Links: Link

Cited by: §3.4.

Shinn et al. (2023)

N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao

Reflexion: language agents with verbal reinforcement learning.

In Advances in Neural Information Processing Systems,

Vol. 36, pp. 8634–8652.

External Links: Link

Cited by: §2.1.

Smit et al. (2024)

A. P. Smit, N. Grinsztajn, P. Duckworth, T. D. Barrett, and A. Pretorius

Should we be going MAD? A look at multi-agent debate strategies for LLMs.

In Proceedings of the 41st International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 235, pp. 45883–45905.

External Links: Link

Cited by: §2.1.

Souza et al. (2025)

R. Souza, A. Gueroudji, S. DeWitt, D. Rosendo, T. Ghosal, R. Ross, P. Balaprakash, and R. Ferreira da Silva

PROV-AGENT: unified provenance for tracking AI agent interactions in agentic workflows.

In 2025 IEEE 21st International Conference on e-Science,

pp. 467–473.

External Links: Document,

Link

Cited by: §2.2.

Sumers et al. (2024)

T. R. Sumers, S. Yao, K. Narasimhan, and T. L. Griffiths

Cognitive architectures for language agents.

Transactions on Machine Learning Research.

External Links: Link

Cited by: §1.

Tao et al. (2024)

W. Tao, Y. Zhou, Y. Wang, W. Zhang, H. Zhang, and Y. Cheng

MAGIS: LLM-based multi-agent framework for GitHub issue resolution.

In Advances in Neural Information Processing Systems,

Vol. 37, pp. 51963–51993.

External Links: Document,

Link

Cited by: §2.1.

Thorne et al. (2018)

J. Thorne, A. Vlachos, C. Christodoulopoulos, and A. Mittal

FEVER: a large-scale dataset for fact extraction and VERification.

In Proceedings of NAACL-HLT, Volume 1 (Long Papers),

pp. 809–819.

External Links: Document,

Link

Cited by: §2.3,

§3.4.

Tran and Kiela (2026)

D. Tran and D. Kiela

Single-agent LLMs outperform multi-agent systems on multi-hop reasoning under equal thinking token budgets.

Note: arXiv:2604.02460

External Links: Link

Cited by: §2.1.

Volkov et al. (2026)

S. Volkov, Y. Li, and Y. Luo

StateFuse: deterministic conflict-preserving memory for multi-agent systems.

Note: arXiv:2607.05844

External Links: Link

Cited by: §2.3.

Wang et al. (2024a)

L. Wang, C. Ma, X. Feng, Z. Zhang, H. Yang, J. Zhang, Z. Chen, J. Tang, X. Chen, Y. Lin, W. X. Zhao, Z. Wei, and J. Wen

A survey on large language model based autonomous agents.

Frontiers of Computer Science 18 (6), pp. 186345.

External Links: Document,

Link

Cited by: §2.1.

Wang et al. (2024b)

Q. Wang, Z. Wang, Y. Su, H. Tong, and Y. Song

Rethinking the bounds of LLM reasoning: are multi-agent discussions the key?.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 6106–6131.

External Links: Document,

Link

Cited by: §2.1.

Wang et al. (2025)

X. Wang, B. Li, Y. Song, F. F. Xu, X. Tang, M. Zhuge, J. Pan, Y. Song, B. Li, J. Singh, H. Tran, F. Li, R. Ma, M. Zheng, B. Qian, D. Shao, N. Muennighoff, Y. Zhang, B. Hui, J. Lin, R. Brennan, H. Peng, H. Ji, and G. Neubig

OpenHands: an open platform for AI software developers as generalist agents.

In International Conference on Learning Representations,

pp. 65882–65919.

External Links: Link

Cited by: §2.1.

Wang et al. (2026)

Y. Wang, A. Goyal, E. Chandrasekharan, and H. Sundaram

Facts without rules: boundary metadata collapse in multi-agent LLM handoffs.

In Findings of the Association for Computational Linguistics: EMNLP 2026,

pp. 8877–8899.

External Links: Document,

Link

Cited by: §2.3.

Wu et al. (2025)

D. Wu, H. Wang, W. Yu, Y. Zhang, K. Chang, and D. Yu

LongMemEval: benchmarking chat assistants on long-term interactive memory.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.3.

Wu et al. (2024)

Q. Wu, G. Bansal, J. Zhang, Y. Wu, B. Li, E. Zhu, L. Jiang, X. Zhang, S. Zhang, J. Liu, A. Awadallah, R. W. White, D. Burger, and C. Wang

AutoGen: enabling next-gen LLM applications via multi-agent conversations.

In Conference on Language Modeling,

External Links: Link

Cited by: §2.1.

Xie et al. (2024)

J. Xie, K. Zhang, J. Chen, R. Lou, and Y. Su

Adaptive chameleon or stubborn sloth: revealing the behavior of large language models in knowledge conflicts.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.3.

Xu et al. (2024)

R. Xu, Z. Qi, Z. Guo, C. Wang, H. Wang, Y. Zhang, and W. Xu

Knowledge conflicts for LLMs: a survey.

In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing,

pp. 8541–8565.

External Links: Document,

Link

Cited by: §2.3.

Yan (2025)

W. Yan

Don’t build multi-agents.

Note: Cognition blog post, June 12

External Links: Link

Cited by: §2.2.

Yang et al. (2024)

J. Yang, C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, and O. Press

SWE-agent: agent-computer interfaces enable automated software engineering.

In Advances in Neural Information Processing Systems,

Vol. 37, pp. 50528–50652.

External Links: Document,

Link

Cited by: §2.1.

Yang et al. (2018)

Z. Yang, P. Qi, S. Zhang, Y. Bengio, W. Cohen, R. Salakhutdinov, and C. D. Manning

HotpotQA: a dataset for diverse, explainable multi-hop question answering.

In Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing,

pp. 2369–2380.

External Links: Document,

Link

Cited by: §2.3.

Yao et al. (2023)

S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao

ReAct: synergizing reasoning and acting in language models.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.1.

Yu et al. (2026a)

Z. Yu, Y. Ma, H. Yu, B. Yuan, X. Lin, H. Zhang, and J. Zhao

The physical cost of context: quality-constrained resource accounting for coding agents.

In NeurIPS 2026 Workshop on Resource-Aware Agentic AI,

External Links: Link

Cited by: §2.1.

Yu et al. (2026b)

Z. Yu, H. Yu, B. Yuan, S. Zhao, Y. Chen, A. Dokania, M. Jagtap, J. Chang, Y. Ma, Y. Jayswal, W. Ni, H. Zhang, Z. Chen, G. Deng, and J. Zhao

CodeNib: a multi-view data system for serving repository context to coding agents.

Note: arXiv:2607.25431, version 2

External Links: Link

Cited by: §2.1,

§2.3.

Yu et al. (2026c)

Z. Yu, N. Yu, H. Zhang, W. Ni, M. Yin, J. Yang, Y. Zhao, and J. Zhao

Multi-agent memory from a computer architecture perspective: visions and challenges ahead.

In Architecture 2.0 Workshop on AI for Computing Systems Design,

External Links: Link

Cited by: §1,

§2.3.

Zhang et al. (2025a)

G. Zhang, M. Fu, K. Wang, G. Wan, M. Yu, and S. Yan

G-Memory: tracing hierarchical memory for multi-agent systems.

In Advances in Neural Information Processing Systems,

Vol. 38, pp. 12988–13018.

External Links: Link

Cited by: §2.3.

Zhang et al. (2026a)

G. Zhang, J. Wang, J. Chen, W. Zhou, K. Wang, and S. Yan

AgenTracer: who is inducing failure in the LLM agentic systems?.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.2.

Zhang et al. (2026b)

Q. Zhang, C. Hu, S. Upasani, B. Ma, F. Hong, V. Kamanuru, J. Rainton, C. Wu, M. Ji, H. Li, U. Thakker, J. Zou, and K. Olukotun

Agentic context engineering: evolving contexts for self-improving language models.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.1.

Zhang et al. (2025b)

S. Zhang, M. Yin, J. Zhang, J. Liu, Z. Han, J. Zhang, B. Li, C. Wang, H. Wang, Y. Chen, and Q. Wu

Which agent causes task failures and when? On automated failure attribution of LLM multi-agent systems.

In Proceedings of the 42nd International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 267, pp. 76583–76599.

External Links: Link

Cited by: §2.2.

Zhang et al. (2025c)

W. Zhang, C. Cui, Y. Zhao, Y. Liu, and B. An

AgentOrchestra: a hierarchical multi-agent framework for general-purpose task solving.

Note: arXiv:2506.12508, version 1

External Links: Link

Cited by: §3.2.

Zhang et al. (2025d)

Z. Zhang, Q. Dai, X. Bo, C. Ma, R. Li, X. Chen, J. Zhu, Z. Dong, and J. Wen

A survey on the memory mechanism of large language model-based agents.

ACM Transactions on Information Systems 43 (6), pp. 1–47.

External Links: Document,

Link

Cited by: §2.3.

Zheng et al. (2023)

L. Zheng, W. Chiang, Y. Sheng, S. Zhuang, Z. Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. P. Xing, H. Zhang, J. E. Gonzalez, and I. Stoica

Judging LLM-as-a-judge with MT-Bench and Chatbot Arena.

In Advances in Neural Information Processing Systems,

Vol. 36.

External Links: Link

Cited by: §3.4.

Zheng et al. (2025)

Y. Zheng, Y. Hu, T. Yu, and A. Quinn

AgentSight: system-level observability for AI agents using eBPF.

In Proceedings of the 4th Workshop on Practical Adoption Challenges of ML for Systems,

pp. 110–115.

External Links: Document,

Link

Cited by: §2.2.

Zhu et al. (2025)

K. Zhu, Z. Liu, B. Li, M. Tian, Y. Yang, J. Zhang, P. Han, Q. Xie, F. Cui, W. Zhang, X. Ma, X. Yu, G. Ramesh, J. Wu, Z. Liu, P. Lu, J. Zou, and J. You

Where LLM agents fail and how they can learn from failures.

Note: arXiv:2509.25370

External Links: Link

Cited by: §2.2.
