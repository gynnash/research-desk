---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261221-0900
title: Better Agent Memory Starts Before Retrieval
source_url: https://huggingface.co/blog/adaptionlabs/better-agent-memory-starts-before-retrieval
source_id: blog-fdbdc802-8e2f-47d6-9a8c-291be85b10ad
collection_original: collection/agent_memory/agent_memory-20261221-0900/items/huggingface-blog-baf9dfa1fb2f/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-22T16:24:54.736759+00:00'
---

# Better Agent Memory Starts Before Retrieval

这篇技术博客研究智能体如何跨会话保留用户信息，同时避免每次回答都重新处理全部历史。作者提出，长期记忆的主要改进空间可能不在检索，而在写入：先把对话转成保留决策背景的叙事记忆和保存精确事实的原子记忆，再根据问题读取，并记录事实的更新关系。作者报告，该系统在三个多会话基准上比其自行复现的 Mem0 OSS 更准确，回答阶段也减少了上下文处理量。不过，这些结论来自作者报告的特定评测，博客没有提供足以完整复现系统的实现细节。

## 文章要解决什么问题

作者要解决的第一个问题，是直接重放历史会让服务成本随用户关系长度增长，而不只是随当前问题难度增长。所谓全历史推理，就是把此前的对话和会话重新放进模型输入；这样虽然保留了原始信息，却也不断加入与当前问题无关的内容。作者认为，历史越长，模型越需要从大量文本中寻找少量有用信号，延迟与推理成本持续增加，而新增上下文对答案的帮助可能逐渐下降。

作者提出的核心问题是：检索失败是否其实源自写入时遗漏或失真？检索只能从已经保存的记忆中找信息；如果某项关键事实没有被抽取，后续再优化搜索也无法恢复。作者还区分了两类不能简单互换的信息：一类是决策及其原因，例如客户为何更换付费方式；另一类是必须准确保留的日期、金额和合规要求。作者认为，统一用长摘要或零散事实保存两者，都可能损失重要内容。

## 方法如何运作

作者的方法首先改变了从对话写入记忆的表示方式，而不只是更换检索器。叙事记忆保存事件之间的因果背景，包括一次决策或变化背后的理由；原子记忆保存必须原样准确延续的事实，例如续约日期、合同金额和数据存放要求。读取时，系统根据当前问题使用所需的表示。这里的关键是让“为什么发生变化”和“具体值是什么”分别得到保存，而不是要求一种摘要同时承担两项任务。

记忆更新采用默认追加、标记替代关系的方式，而不是直接删除或覆盖旧值。例如续约日期推迟、主要联系人更换或安全要求收紧时，系统写入新状态，并标明它替代了哪条旧状态。这样，检索可以优先返回当前有效的信息，同时仍保留旧状态，供解释后续决策时使用。作者称，在这两种表示到位后，没有发现必须再引入知识图谱等更复杂结构的需要。

## 结果与证据

作者在 LongMemEval、LoCoMo 和 BEAM 三个多会话记忆基准上评估系统，并设置两类对照：全历史推理，以及作者自行评估的开源记忆系统 Mem0 OSS。全历史只在 LongMemEval 上作为实际参考，没有用于 BEAM 这样的长对话。作者称，同一基准内各系统使用相同的回答模型和评测框架，抽取与裁判环节也保持模型一致，裁判提示词与 Mem0 一致；这些控制旨在让差异更多反映记忆系统，而不是回答模型的变化。

在准确率比较中，作者系统在 LongMemEval、LoCoMo 和 BEAM 上分别得到 90.6%、88.2% 和 61.3%，作者复现的 Mem0 OSS 分别为 71.6%、82.2% 和 39.7%。LongMemEval 的全历史推理准确率为 60.6%，也低于作者系统的 90.6%。这些结果支持一个限定判断：在作者所用模型与评测设置下，保留完整原始历史并不保证更准确，经过筛选和组织的记忆可以更有效；但 BEAM 没有全历史准确率对照，不能据此宣称三个基准都已验证同样的优势。

作者报告的效率收益主要针对回答阶段，而不是完整记忆系统的总成本。相对于全历史推理，回答模型在长对话中处理的词元减少 97%，在标准对话中减少 57%；长对话的平均延迟下降 45%，第 95 百分位延迟下降 67%，后者用于描述较慢请求的等待情况。文中把长对话标为约 100K 的 BEAM 历史上下文，把标准对话标为约 5K 的 LongMemEval 上下文。需要保留的区别是：这些是相对全历史输入的成本表述，不能替代 BEAM 上未进行的全历史准确率比较。

作者报告，收益最大的类别是知识更新和偏好保留：前者准确率从 75.6% 提高到 94.9%，后者从 76.7% 提高到 96.7%。知识更新关注事实变化后能否使用适用状态，偏好保留关注用户偏好能否在后续会话继续发挥作用。作者据此认为，信息被用户说过还不够，还必须以足够精确的形式保存。不过，正文没有进一步交代这两类结果所属的具体基准、题目数量和分项评判细则，因此不宜据此比较不同任务的难度。

## 适用边界与注意事项

这些结果与“应重视写入质量”的解释一致，但尚不能单独证明写入就是主要瓶颈。所提供正文没有展示将双表示、追加更新或替代标记逐一移除的消融实验，也没有在固定写入内容后系统比较不同检索方法。因此，更审慎的判断是：这套包含多项设计的记忆系统整体表现较好；其中哪项设计贡献最大，以及写入改进是否普遍比检索改进更重要，仍待隔离变量的实验验证。

本文的证据性质是技术博客中的方法说明和作者自报评测，而不是完整的可复现实验报告。所提供正文没有列出模型名称、样本数量、抽取提示词、记忆切分规则、检索排序算法、重复试验或统计不确定性，也没有给出具体失败案例。对于更新机制，正文说明了新旧状态如何建立替代关系，但未说明遇到互相矛盾且无法判定真假的陈述时如何处理，也未交代遗忘或删除策略。

实际部署是否节省总成本，还需要把记忆写入和维护开销纳入核算。作者主张先付出少量处理成本整理经验，再多次复用，但正文没有量化写入费用、存储增长或不同复用次数下的收支平衡；默认追加也意味着历史状态会继续积累。本次解读依据完整抽取的博客正文，但不代表嵌入图像、外部链接或其他未提供材料已经核验。因此，当前最可迁移的启示是优先检查记忆是否保存了关键事实、背景及状态变化，而非把所报准确率和延迟收益当作任意部署环境的保证。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：The highest-leverage optimization happens at write time, when information is extracted into memory rather than searched for.

> A3（该引文获审阅确认）：Our memory system writes in two forms.

> A4（该引文获审阅确认）：Against our Mem0 OSS baseline, the gains were in accuracy.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A1（该引文获审阅确认）：The tokens spent on a single turn come to track how long the agent has known the user rather than how hard the current question is.

> A1（该引文获审阅确认）：Past a certain length, more context stops improving the answer.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A2（该引文获审阅确认）：If important information is never extracted, no retrieval strategy can recover it later.

> A3（该引文获审阅确认）：rich summaries lost the precise figures, and bare facts lost the context that made them matter.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A3（该引文获审阅确认）：Narrative memories preserve causal context, the reasoning behind a decision or a change. Atomic memories preserve exact facts, the kind that has to survive verbatim. Retrieval draws on whichever the question needs.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A3（该引文获审阅确认）：we add the new state and mark what it superseded, so retrieval can favor what is true now while the earlier version stays on record.

> A3（该引文获审阅确认）：We expected to need more structure than that, knowledge graphs included, and found we didn't.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A3（该引文获审阅确认）：We evaluated on LongMemEval, LoCoMo, and BEAM, all multi-session benchmarks, against two baselines.

> A4（该引文获审阅确认）：we use it as a reference on LongMemEval but not on long conversations like BEAM.

> A4（该引文获审阅确认）：The second is our own evaluation of Mem0 OSS , run under the same per-benchmark answering model and evaluation harness as our system.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A4（该引文获审阅确认）：On LongMemEval it scored 60.6% against our 90.6% with the same model, while we processed a fraction of the context.

> A4（该引文获审阅确认）：On LongMemEval we scored 90.6 against 71.6, on LoCoMo 88.2 against 82.2, and on BEAM 61.3 against 39.7.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A4（该引文获审阅确认）：Across benchmarks, the answering model processed far less: 97% fewer tokens on long conversations, 57% fewer on standard ones, with mean latency down 45% and p95 down 67% on long conversations.

> A4（该引文获审阅确认）：Cost of answering relative to full-history inference \(=100\), same answering model.

> A4（该引文获审阅确认）：Long conversations are \~ BEAM \(100K\) haystacks; standard conversations are LongMemEval \(\~5K\)

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A5（该引文获审阅确认）：The largest gains appeared in knowledge updates and preference retention, categories that depend heavily on what the system chooses to preserve and how it represents the current state.

> A5（该引文获审阅确认）：Knowledge-update accuracy improved from 75.6% to 94.9%, and preference retention from 76.7% to 96.7%.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A5（该引文获审阅确认）：These results pointed us toward a problem upstream of retrieval.

> A5（该引文获审阅确认）：The largest gains came not from retrieving more, but from writing better representations of what mattered.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A3（该引文获审阅确认）：When something genuinely evolves, a renewal date that slips, the primary contact on an account, a security requirement that tightens, we add the new state and mark what it superseded

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A5（该引文获审阅确认）：Adaptive memory offers a different trade-off: spend a small amount once to shape what was learned, then reuse it without repeatedly processing the full history.

> A3（该引文获审阅确认）：so we default to appending.

</details>

## 资料来源与阅读范围

- [Better Agent Memory Starts Before Retrieval](https://huggingface.co/blog/adaptionlabs/better-agent-memory-starts-before-retrieval)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261221-0900/items/huggingface-blog-baf9dfa1fb2f/original.md)。
