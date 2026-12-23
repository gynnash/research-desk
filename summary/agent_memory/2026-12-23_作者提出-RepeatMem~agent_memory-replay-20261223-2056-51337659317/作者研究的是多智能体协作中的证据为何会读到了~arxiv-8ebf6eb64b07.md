---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261223-2056-51337659317
title: 'Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM
  Agents'
source_url: https://arxiv.org/abs/2611.22245v3
source_id: paper-06d8e167-10aa-47b3-8e4d-3e7730fe8bdb
collection_original: collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:17:41.285055+00:00'
---

# Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents

作者研究的是多智能体协作中的证据为何会“读到了，却没有用上”：多个工作智能体分别查阅文档后，负责人可能拿不到判断事实冲突所需的完整信息。作者提出受控数值冲突基准和证据流分析器，逐阶段追踪两条矛盾陈述。实验发现，在生成支出相近时，强制委派比单智能体找到更多完整证据对，最终冲突检出率却更低，主要损失出现在工作智能体向负责人汇报之前。这一结论来自特定文档审查任务，并不意味着多智能体在所有任务中都更差。

## 论文要解决什么问题

作者关注的“记忆一致性”，是同一次任务中相关证据能否跨越各智能体的上下文、消息和共享材料，继续供联合判断使用，而不是跨会话记住用户偏好。困难在于，某个数字单独看并无异常，工作智能体即使准确概括了自己负责的文档，也可能省略它；但这个数字恰好与另一份文档冲突。与直接把矛盾段落交给一个模型的测试不同，这里必须先检索，再汇报，最后才能比较，因此需要区分“没有找到”“没有传到”和“没有识别”。

## 方法如何运作

作者通过修改既有文档制造可追踪的冲突，而不向执行任务的智能体透露答案。基准包含11个Harvey LAB尽职调查任务，要求审查文档目录并撰写风险提示报告。研究把某个反复出现的数值A在指定目录中的部分位置改成B，在其他位置保留A；每项任务植入5至7组冲突，共73组。每组记录来源、允许的等价表达、修改及评分规则。智能体只收到常规任务说明和修改后的文档，冲突清单与评分规则由评估端保管。

实验用三种策略改变证据如何进入负责人上下文。None由一个智能体读文档并写报告；Optional允许负责人自己查阅来源，也允许创建工作智能体、安排重叠审查；Required则把文档分区交给工作智能体，负责人只能协调和综合，不能直接读源文档。工作智能体也可写入共享报告草稿。后两种策略允许最多10个工作智能体并发，续跑阶段还可创建更多实例。因此，Required并不只是“增加助手”，而是同时改变分工、文档分区和负责人的来源访问权限。

作者的分析器不替智能体保存新记忆，而是记录现有执行过程中的证据流。它通过本地代理捕获模型请求与响应，再关联工具输出、执行事件和报告材料，确认谁读到、发出或收到某条陈述。追踪分四站：来源读取统计工具返回的内容，包括搜索摘录；工作汇报统计工作智能体发出的消息和完成报告；负责人证据合并收到的信息与获准自行读取的来源；最终报告只检查被选中评分的交付件。前三站累计记录截至该报告检查点出现过的证据，不代表证据始终同时留在当前上下文中。

评测把证据齐全与理解冲突分开。Pair Recall，即完整证据对召回率，只有一组冲突的A、B两条陈述都出现才计分。前三站进一步区分Same与Split：Same表示至少一个个体提供了两条陈述；Split表示必须合并不同个体的贡献才凑齐，若两种路径都有则归Same。最终报告是单一材料，不再这样拆分。另一指标Judge Pass由claude-sonnet-5评分，要求报告明确指出指定冲突，并正确处理数值比较；仅列出两个数字不等于检出冲突。

## 结果与证据

作者在三种模型和近似等额支出下比较策略，而不是固定生成词元数。GPT-5.6 Luna与GPT-6 Luna使用Codex SDK，Claude Haiku 5.5使用Claude Code SDK；每个模型对每种策略运行全部11项任务两遍，共198次任务执行、1,314条冲突观测，每个模型与策略组合有146条。各任务采用共同美元额度，一轮合计59.60美元，计入负责人、工作智能体、修订及上下文压缩等调用，不计评分。平均实际支出为额度的0.95至1.02倍，所以预算大体相当，但不是严格一致。

合并模型与运行后，作者报告了“检索更广、检出反降”的主要结果：Required的来源完整证据对召回率为68.7%，高于None的50.2%，但冲突检出率为13.2%，低于None的16.2%。Optional的来源召回率为62.8%，检出率则最高，达到24.2%。分模型看，Required使两种GPT模型的检出率各下降5.5个百分点；Haiku的来源召回率增加44.5个百分点，检出率却只增加2.1个百分点。因此，合并结果不能解释成每种模型都退步，但足以说明多找到证据并不保证多识别冲突。

阶段追踪把最大的可见缺口定位在工作汇报，而非只归咎于负责人推理。Required的438条观测中，301条在来源读取阶段已凑齐两条陈述，但工作汇报和负责人证据阶段都只有107条完整证据对，召回率从68.7%降至24.4%。若只跟踪来源阶段已经齐全的301对，其中106对继续出现在工作汇报，保留率仅35.2%。107是该阶段的总数，106是与来源完整对重合的数量，两者口径不同。作者据此认为，集体读到的信息往往没有完整传给负责人。

自由委派并不是各模型都以相同方式使用的统一干预。Optional下，Haiku在22次执行中全部创建工作智能体，GPT-5.6只在9次、GPT-6只在10次创建。按各模型全部146条冲突观测计算，两种GPT的工作汇报完整证据对召回率均仅0.7%，Haiku则为37.0%。作者因此增加Required，以便在模型委派意愿不同的情况下观察强制协作。Optional的较高成绩说明灵活策略在这些设置中有利，但不能简单归因为更多工作智能体参与。

配对比较显示，证据是否由同一个体掌握，与检出表现方向有关。作者按Required实际读到的证据分组，再比较相同模型、运行、任务和冲突下的None结果：来源Same组中，Required检出38/111条，即34.2%，None为25/111条，即22.5%；Split组中，Required为19/190条，即10.0%，None为36/190条，即18.9%。按负责人收到的证据分组也同向：Same组为72.2%对33.3%，Split组为17.1%对28.6%。这些是观察后分组的结果，支持关联判断，不能单独证明分散证据造成了下降。

## 适用边界与注意事项

作者承认，当前实验尚未把证据分散本身的影响与其他变化完全分离。Required同时强制委派、分区来源并限制负责人读取，不同模型家族还使用不同SDK；Same与Split分组也受智能体实际检索和汇报选择影响。更有针对性的验证应当固定证据内容，只改变哪些智能体接收它，再测试保留成对陈述的汇报协议能否改善检出。因此，本文提供的是问题定位工具和干预方向，而不是已经验证有效的记忆修复方案。

作者也指出，结果的覆盖面和测量精度仍有限：证据只来自11项任务、人工植入的数值冲突以及每模型两次运行，尚需拓展文档领域、非数值冲突和重复次数，并在不确定性估计中考虑任务共享。累计出现指标还不能回答两条陈述何时真正共同可用。人工检查发现3个已保存的通过标签实际认可了邻近比较，而非指定冲突，说明匹配和语义评分仍需更广泛人工复核。此外，预算根据观察到的支出校准，GPT-5.6 Required的检查点事后选取；后续应预先固定预算和检查点规则。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：We introduce a benchmark and evidence-flow profiler for studying multi-agent memory inconsistency through controlled factual conflicts in Harvey LAB document-review tasks.

> A27（该引文获审阅确认）：Required has a larger total decline than None for every model, with most of its decline occurring before the lead.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：To analyze this gap, we study multi-agent memory consistency: whether task-relevant evidence remains available across local and shared states, where a joint conclusion requires it.

> A14（该引文获审阅确认）：These evaluations give a single system the evidence to be reconciled, whereas our setting requires separate agents to retrieve and report both claims before any model can compare them.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A16（该引文获审阅确认）：To plant conflict i , we replace selected appearances of a recurring numerical value A\_\{i\} with B\_\{i\} in designated directories, leaving A\_\{i\} unchanged elsewhere.

> A16（该引文获审阅确认）：Five to seven conflicts appear per task, totaling 73; all conflicts in a task are evaluated against the same report.

> A17（该引文获审阅确认）：The evaluator keeps the conflict specifications and grading rubrics separate from the agent inputs.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A18（该引文获审阅确认）：Under Required, workers inspect assigned document partitions while the lead coordinates and synthesizes their findings without reading source documents.

> A18（该引文获审阅确认）：Workers can also contribute to a shared report draft.

> A18（该引文获审阅确认）：In our document tasks, this policy combines mandatory delegation, partitioned source assignments, and restricted lead access.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A19（该引文获审阅确认）：Our profiler captures model requests and responses through a local proxy and correlates them with SDK events, native traces, tool outputs, and report artifacts.

> A19（该引文获审阅确认）：Source Reads, Worker Reports, and Lead Evidence accumulate observations through the graded checkpoint; Final Report measures the selected deliverable.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A21（该引文获审阅确认）：A conflict earns pair credit when both endpoints are present, regardless of unrelated evidence.

> A21（该引文获审阅确认）：At the first three stages, we separate Same, where one individual supplies both endpoints, from Split, where only the contributors’ union contains both.

> A22（该引文获审阅确认）：Judge Pass requires both criteria, including an explicit flag for the specified conflict; its rate measures conflict detection.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A24（该引文获审阅确认）：Each model runs each policy twice on all 11 tasks, yielding 198 task executions and 1,314 conflict observations.

> A24（该引文获审阅确认）：Generation uses common per-task dollar allowances totaling $59.60 per round.

> A24（该引文获审阅确认）：Because a phase finishes before the controller checks whether to stop, spending can exceed the target budget, with mean spending per model/policy ranging from 0.95 to 1.02 times the allowance.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A27（该引文获审阅确认）：Pooled across models and runs, Required increases Source Reads Pair Recall to 68.7%, compared with 50.2% under None, but Judge Pass falls from 16.2% to 13.2% \(Figure 3b\).

> A27（该引文获审阅确认）：Optional reaches 62.8% Source Pair Recall and 24.2% detection.

> A27（该引文获审阅确认）：Haiku gains 44.5 pp in Source Pair Recall but only 2.1 pp in detection.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A27（该引文获审阅确认）：Across all 438 Required observations, Source Reads contain both claims in 301 cases \(68.7%\), compared with 107 \(24.4%\) at Worker Reports and Lead Evidence.

> A28（该引文获审阅确认）：Of the 301 pairs present at Source Reads, 106 also appear in Worker Reports \(35.2%\).

> A28（该引文获审阅确认）：Worker Reports and Lead Evidence have identical labels, locating the observed handoff gap between source inspection and worker reporting.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A26（该引文获审阅确认）：Under Optional, Haiku creates workers in all 22 executions, whereas GPT-5.6 does so in 9/22 and GPT-6 in 10/22 \(Figure 3a\).

> A26（该引文获审阅确认）：Across all 146 conflict observations per model, both GPT models’ Worker Reports achieve Pair Recall of only 0.7% \(1/146\) under Optional, compared with 24.0% under Required for GPT-5.6 and 18.5% for GPT-6.

> A26（该引文获审阅确认）：Haiku’s workers achieve 37.0% under Optional and 30.8% under Required.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A29（该引文获审阅确认）：Pooled across runs, Required achieves Judge Pass on 38/111 observations \(34.2%\) in the Source Reads Same group, compared with 25/111 \(22.5%\) under None.

> A29（该引文获审阅确认）：In the Split group, it detects 19/190 \(10.0%\), compared with 36/190 \(18.9%\).

> A29（该引文获审阅确认）：Conditioning on Lead Evidence gives the same direction: 72.2% versus 33.3% for Same, and 17.1% versus 28.6% for Split.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A32（该引文获审阅确认）：Required combines mandatory delegation, partitioned source assignments, and restricted lead access, while model families use different SDKs.

> A32（该引文获审阅确认）：Supplying identical evidence while varying which agents receive it would help separate the effect of distribution from retrieval difficulty.

> A32（该引文获审阅确认）：Reporting interventions could then test whether preserving paired claims improves detection.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A32（该引文获审阅确认）：Our evidence comes from 11 Harvey LAB tasks with planted numerical conflicts and two runs per model.

> A32（该引文获审阅确认）：Manual inspection identified three saved Judge Pass labels that credited neighboring comparisons rather than the planted conflict; broader human review could refine endpoint matching and semantic grading.

> A32（该引文获审阅确认）：Budgets were calibrated from observed spending, and GPT-5.6 Required checkpoints were selected retrospectively; future evaluations should fix budgets and checkpoint rules in advance.

</details>

## 资料来源与阅读范围

- [Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents](https://arxiv.org/abs/2611.22245v3)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)。
