---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261224-2231-51605248584
title: 'Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM
  Agents'
source_url: https://arxiv.org/abs/2611.25123v1
source_id: paper-577d1880-0c6e-4977-a758-efd4d89a1c3c
collection_original: collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-24T14:44:28.815434+00:00'
---

# Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents

作者提出 GrepMem，研究长时间运行的大模型智能体如何在上下文装不下全部历史后，仍能找回早先见过的细节。方法把两件事分开：用摘要维持较短的工作上下文，用完整文本日志保存历史，再按需搜索。作者报告，该方法在精确查值和日志检索任务上优势明显，但在摘要已能保留所需信息的任务上，收益很小，额外检索反而增加成本。因此，这项研究支持的是一种简单的记忆基线，而不是所有任务都应保存并频繁检索全部历史。

## 论文要解决什么问题

作者要解决的核心困难不是单纯缩短上下文，而是压缩时还不知道未来会需要什么。研究型智能体可能先读到一个标识符，经过多次搜索后才发现它有用；摘要或隐藏旧工具输出可能已经删掉它。结构化记忆则需要提前决定提取哪些内容、怎样组织与检索。论文因此追问：能否不建立结构化存储或检索索引，只保留完整数字记录，并用简单搜索恢复过去的信息？

## 方法如何运作

作者提出的写入机制是在 SUPO 的摘要循环之外，增加自动追加的历史日志。一次任务开始时，工作上下文与日志都包含系统提示和任务；随后，智能体回复、工具调用、工具返回与摘要都写入日志。上下文接近上限时，模型生成摘要，再从原始提示、任务和摘要继续执行，旧记录仍留在日志里。这里“无损”指历史保存不丢内容，并不意味着摘要无损，也不保证每次都能找对答案；相对 SUPO，关键改变是被摘要省略的细节仍可恢复。

作者用 grep\_history 完成读取，并在首次上下文压缩后才开放这一工具。智能体自行决定何时调用，以不区分大小写的正则表达式匹配日志；正则表达式就是描述待查文本模式的规则。工具按时间顺序返回命中行、邻近内容和原始位置，结果分页，也可只返回命中行数。因此它适合查名称、键值、标识符和计数，但不是按语义相似度找内容：模型必须构造能匹配原文的模式。该机制不需要向量表示、检索索引、记忆提取或额外模型。

作者通过强化学习联合训练任务行动、摘要与历史检索，整段任务共享奖励，没有单独标注摘要或搜索查询。五种策略分别使用开启思考模式的 Qwen3.5-9B、相同的 GRPO 强化学习方案、32,768 token 上下文和相同交互预算。训练集有4,000个任务回合：70%为单问题研究，15%为三问题研究，15%为合成的长流输入。对照包括保留历史直到窗口满的 ReAct、隐藏旧工具输出的 Masking、仅摘要续跑的 SUPO，以及包含便笺、可搜索消息历史和归档记忆的 MemGPT 风格实现。

## 结果与证据

评测首先区分“事先知道问题”与“读完才知道问题”。BCP-Multi 把828道题组成276组三题任务，在10万篇文档上以60轮预算共同作答，检验研究期间能否保留早先发现。AMA-Bench file 使用208条已记录的智能体轨迹，每条12问，共2,496问，每次会话同样限60轮。这个设置中，所有策略都能使用 grep\_trajectory 搜索外部原始轨迹；它与搜索智能体自身历史的 grep\_history 不同，因而不能把优势简单归因于某一种策略独有的搜索权限。

后置问题评测要求模型在不知道未来问题时处理输入。ContextBench 分键值存储与服务日志两项，分别测试精确查值、定位记录和条件计数；输入从33K到968K token，覆盖11个长度档，每档4个随机种子，读完后回答24问。AMA-Bench stream 则把189条、每条不超过128K token的轨迹分块输入，再复制最终上下文与记忆状态，分别独立回答12问。研究题和轨迹题由模型对照参考答案评分，ContextBench 使用程序评分；报告的95%置信区间反映测试题差异，而非多次训练的波动。

作者报告，在需要反复压缩的多问题研究中，完整历史有实际收益。强化学习后的 GrepMem 在 BCP-Multi 上准确率为46.9%，比 SUPO 高8.8个百分点，比 MemGPT 高7.0个百分点；SUPO 与 GrepMem 每回合平均压缩25—27次，说明比较涉及多次摘要后能否恢复发现。相反，在所有策略都能重查原始材料的 AMA-Bench file 上，除 ReAct 外表现接近：GrepMem 为46.3%，MemGPT 为46.4%。这支持的是“信息不再直接可用时，搜索自身历史更有价值”，而非所有研究任务均有显著提升。

作者报告，最大优势出现在不能只靠概括保留答案的精确记忆任务。强化学习后，GrepMem 在 ContextBench 键值存储上的准确率为97.4%，日志任务为95.3%，而 SUPO 与 Masking 在这两项上仅为6.6%—20.7%。但 GrepMem 并非每项最优：MemGPT 的键值存储准确率达到99.9%，高于 GrepMem，日志任务则只有50.0%。随输入增长，作者观察到 GrepMem 保持较高表现，而摘要与遮蔽策略在部分长度条件下接近零；这说明完整历史尤其有助于保留单条细节，但不能据此宣称它全面胜过其他记忆系统。

作者也给出了无损记忆收益有限的反例：在 AMA-Bench stream 上，强化学习后除 ReAct 外，各策略准确率相差不超过1.2个百分点。GrepMem 为46.1%，对 SUPO 的领先仅0.9个百分点，即使只看超过上下文窗口的轨迹，优势也没有统计显著性。作者解释，许多问题问的是原因或状态变化，摘要已能保留这些信息。因此，“问题事后才揭晓”不足以预测无损记忆是否有用，关键仍是答案是否依赖摘要遗漏的具体细节。

作者报告，强化学习提高了 GrepMem 的五任务平均准确率，但作用并不均匀：从60.5%升至66.4%，增加5.9个百分点；其中日志任务增加20.3个百分点，键值存储增加3.5个百分点，BCP-Multi 增加6.0个百分点，两个 AMA-Bench 设置则几乎不变。作者推测，训练改善了查询构造、检索时机和证据汇总，但这些是机制解释，现有训练前后比较并未分别隔离它们的贡献；尤其不能把准确率提高全部解释为摘要变好或搜索变好。

作者按所有模型调用累计的输入和生成 token 计费，包括摘要与召回，并报告 GrepMem 在五项设置上都处于准确率—token成本的帕累托前沿，即受测方法中没有一种同时更便宜且更准确。相对 SUPO，BCP-Multi 多用6% token，AMA-Bench file 少用5%；在 ContextBench 上多用19%，但仅为 MemGPT 用量的29%。代价最不划算的是 AMA-Bench stream：每条轨迹约调用19次搜索，用量为 SUPO 的2.3倍，准确率却只略高。因此，处于前沿不等于每个任务的额外开销都值得。

## 适用边界与注意事项

作者明确承认，证据来自受控基准和单一模型，尚不能保证推广到更广泛的智能体环境。词面检索也有边界：若相关内容难以用明确文本模式定位，保存了原文仍可能找不到。作者并不主张替代所有复杂记忆系统，而把选择性召回列为后续方向。此外，完整历史在真实部署中可能包含敏感内容，需要访问控制与数据保留政策；论文实验没有收集新的个人数据，也未验证现实部署中的这些治理措施。

从本文展示的机制与实验可推断，GrepMem 更直接解决的是“过去观察能否恢复”，而不是完整的长期记忆治理。持续追加不会自动判断旧信息是否过时，也不等于实现跨会话个性化、冲突消解或主动遗忘；本次材料没有给出这些能力的专门验证。解读范围还需收窄：所供正文提到了工具输出限制、实现和训练附录，但附录未包含在材料中，图形也未独立核验。因此，现有结论可依据正文和表格复述，不能声称已核实全部实现细节、图中趋势或复现配置。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A35（该引文获审阅确认）：We introduce GrepMem, a simple, lossless, and index-free memory mechanism that combines context summarization with a complete, searchable interaction history.

> A36（该引文获审阅确认）：Finally, the benefits of lossless recall depend on the task: when summaries retain sufficient information, additional retrieval may introduce unnecessary overhead.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：An identifier or fact encountered early may become relevant only after several later searches, making it difficult to decide which details to retain when reducing context.

> A5（该引文获审阅确认）：can a complete digital record and a simple search tool provide effective agent memory without a structured store or retrieval index?

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A6（该引文获审阅确认）：GrepMem extends this loop by automatically appending every message and tool output to a persistent plain-text log.

> A15（该引文获审阅确认）：nothing is discarded, even after the working context is compacted.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A17（该引文获审阅确认）：The tool searches the persistent history log using case-insensitive regular expressions.

> A17（该引文获审阅确认）：The tool also supports a count-only mode that reports the total number of matching lines without returning their contents.

> A6（该引文获审阅确认）：No embeddings, retrieval index, memory extraction, or additional models are required.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A18（该引文获审阅确认）：without separate supervision for summaries or grep queries.

> A21（该引文获审阅确认）：All strategies use a 32,768-token context window and the same interaction budgets.

> A21（该引文获审阅确认）：Our training set contains 4,000 episodes: 70% single-question OpenResearcher tasks \(Li et al., 2026b\), 15% three-question sessions constructed from the OpenResearcher training split, and 15% synthetic ContextBench-style streams \(Shao et al., 2026\).

> A20（该引文获审阅确认）：MemGPT-style memory \(Packer et al., 2024\) combines a notepad with searchable message history and archival memory.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A23（该引文获审阅确认）：All three questions are provided together in the initial prompt and are answered together within 60 turns over the original 100K-document corpus.

> A23（该引文获审阅确认）：We evaluate 208 trajectories, with the agent answering all 12 questions for each trajectory in a single session with a shared budget of 60 turns.

> A24（该引文获审阅确认）：Unlike grep\_history, which searches the agent’s own interaction history, grep\_trajectory searches the benchmark-provided fixed source trajectory.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A25（该引文获审阅确认）：We evaluate input sequences ranging from 33K to 968K tokens across 11 length levels, with four random seeds per level.

> A25（该引文获审阅确认）：Each of the trajectory’s 12 questions is then answered independently, starting from an independent copy of the final context and memory state.

> A26（该引文获审阅确认）：These intervals reflect variation across test items, not across training runs.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A29（该引文获审阅确认）：On BCP-Multi, the RL-trained GrepMem achieves 46.9% accuracy, outperforming SUPO by 8.8 percentage points and MemGPT by 7.0 points.

> A29（该引文获审阅确认）：SUPO and GrepMem average 25–27 context compactions per episode, testing whether these findings remain accessible after repeated summarization.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A30（该引文获审阅确认）：After RL, GrepMem achieves 97.4% accuracy on KV Store and 95.3% on Log Triage, compared with just 6.6–20.7% for SUPO and Masking.

> A27（该引文获审阅确认）：MemGPT 39.9 46.4 45.4 99.9 50.0 56.3

> A33（该引文获审阅确认）：In contrast, SUPO and masking exhibit substantial performance degradation as stream length grows, with accuracy approaching zero in some settings.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A30（该引文获审阅确认）：On AMA-Bench stream, all strategies except ReAct differ in accuracy by at most 1.2 percentage points after RL, and GrepMem’s lead over SUPO narrows from 4.1 points before RL to 0.9 points after RL.

> A30（该引文获审阅确认）：Even on trajectories exceeding the context window, the gain is not statistically significant.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A31（该引文获审阅确认）：with GrepMem gaining 5.9 percentage points to achieve the highest post-RL average accuracy of 66.4%.

> A31（该引文获审阅确认）：RL may improve query formulation and evidence aggregation, enabling GrepMem to retrieve and utilize historical information more effectively.

> A32（该引文获审阅确认）：In contrast, AMA-Bench file and stream show almost no improvement after RL \(-0.6 and +0.3 points, respectively\).

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A34（该引文获审阅确认）：no evaluated strategy is both cheaper and more accurate

> A34（该引文获审阅确认）：On ContextBench, it substantially outperforms SUPO with only 19% additional token usage and consumes only 29% as many tokens as MemGPT.

> A34（该引文获审阅确认）：The notable exception is AMA-Bench stream, where GrepMem uses 2.3× as many tokens as SUPO for a small improvement in accuracy and calls grep roughly 19 times per trajectory.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A36（该引文获审阅确认）：Our evaluation focuses on controlled benchmarks and a single model, leaving open how GrepMem generalizes to broader agent settings.

> A36（该引文获审阅确认）：GrepMem also relies on lexical search, which may be less effective when relevant information cannot be identified through explicit search patterns.

> A37（该引文获审阅确认）：As with any persistent memory mechanism, appropriate access controls and data retention policies should be applied according to the deployment setting.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A15（该引文获审阅确认）：GrepMem revisits the relationship between short-term context management and long-term memory by maintaining a bounded working context alongside a lossless interaction history.

> A17（该引文获审阅确认）：Appendices A and B give the tool schema, output limits, and examples.

> A21（该引文获审阅确认）：Details on optimization, data construction, and interaction budgets appear in Appendix D.

</details>

## 资料来源与阅读范围

- [Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.25123v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)。
