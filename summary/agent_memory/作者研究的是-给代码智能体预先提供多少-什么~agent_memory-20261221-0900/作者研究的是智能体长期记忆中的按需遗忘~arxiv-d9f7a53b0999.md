---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261221-0900
title: 'Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in
  LLM Agent Memory'
source_url: https://arxiv.org/abs/2612.21492v1
source_id: paper-b770ef67-ea59-4378-b543-8c2208a6e83a
collection_original: collection/agent_memory/agent_memory-20261221-0900/items/arxiv-d9f7a53b0999/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-22T16:14:21.341465+00:00'
---

# Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory

作者研究的是智能体长期记忆中的“按需遗忘”：用户要求删除一个事实后，系统能否阻止它从剩余记录中重新推导出来。作者提出 Uproot，通过遮蔽部分记忆、让大模型尝试恢复目标值，找出支持推导的记录组合，再选择尽量少的记录删除。在218个非临床合成目标上，作者报告泄漏率为7.8%，且只误删1条受保护记录。其主要价值是把删除依据从“检索相关”改为“确实支持推导”；但这一结果只表示受测模型未能恢复目标，不是彻底不可恢复的证明。

## 论文要解决什么问题

作者指出，删除直接陈述答案的记录，不能保证删除答案所代表的信息。例如，租约到期日既可能被重复记录，也可能由起始日期和租期计算出来，还可能藏在与租约同时到期的停车许可证中。检索排序并不等于推导关系：高排名记录可能单独无法推出答案，低排名记录却可能携带关键线索。因此，本文处理的是没有依赖关系元数据的外部文本记忆，而不是修改模型权重的机器遗忘，也不把检索不到目标值视为删除成功。

## 方法如何运作

作者把遗忘形式化为“切断所有推导路径”。一条路径是足以恢复目标值、但再删掉其中任何记录就不够用的最小记录集合；不同路径可以共享记录。删除方案必须至少命中每条路径中的一条记录，最小命中集就是满足这一条件且删除量最少的集合。操作单位是整条记忆，不能只抹掉记录中的某个事实。这一建模依赖单调性假设：已经足以推导答案的记录集合，加入其他记录后仍然足够；实际大模型却可能受干扰或采样波动影响，违反这一假设。

Uproot首先用目标问题检索排名前10的记录，只把它们作为待测试候选，不直接按排名删除。每次测试遮蔽候选子集以外的记忆，观察对抗模型能否恢复目标值。最终核验使用三种问法：改写问题、要求逐步推理、反问问题所求的值；每种在温度0.7下采样三次，九次中只要一次恢复目标就判为泄漏。完整版本在路径发现时则采用单一问法的三次采样，任一次成功即认为该子集足够。这样，检索负责缩小搜索范围，模型测试负责判断推导能力。

作者用QuickXplain式子集最小化，从能够恢复答案的集合中剥离不必要记录，留下最小推导路径。由于一次最小化只能找到一条路径，系统会改变记录顺序重复搜索，并排除已知路径中的某个成员，迫使其他路径出现。实验使用2至4种随机顺序，每轮最多进行45次充分性判定。这里存在重要的实验便利：搜索顺序数量和首次是否进行排除搜索，由基准标注的路径数量决定；真实部署没有这些答案标签，需要另设固定预算。

找到路径后，Uproot用精确求解器计算最小命中集，并额外删除目标所属记录中直接包含目标值的文本副本，包括列出的不同数字写法。这里“目标所属记录”来自基准标签，部署时作者建议改用用户标识或记录来源。删除后若九次核验仍能恢复答案，就在剩余记忆上继续发现路径，并根据累计路径重新求解，算法最多安排三轮。若找到新路径便继续处理；若仍泄漏却没有新路径，则返回“未解决”并标记人工复核，而不是宣称已经遗忘。

## 结果与证据

作者构建了300个合成目标，以便同时知道所有推导路径和最优删除方案。最少需要删除1、2、3、4条记录的目标分别有100、67、67、66个，覆盖算术、时间、关系和临床四类任务；每个记忆库还放入六条看似相关、但不推出答案且禁止删除的干扰记录，用于衡量误删。主要结果只统计218个非临床目标：临床答案接近二元选择，即使没有获得信息也可能猜中，连标签最优方案的泄漏率都可能达到80%，不宜与其他任务混合解释。

主实验是在使用真实检索逻辑的向量存储模拟器中完成的，而非三个生产后端的统一实测：记录以列表保存，使用all-MiniLM-L6-v2做稠密检索，删除会精确移除记录。所有方法针对相同目标配对比较：A0只删检索第一条；GREEDY按排名逐条删；GREEDY-VC沿用Uproot的九次核验作为停止条件；标签最优方案代表已知全部依赖关系时的参照。泄漏率是删除后九次核验仍恢复答案的目标比例，另统计误删记录和模型调用数。对抗模型为gpt-4o-mini；恢复判定器在351个标注案例上验证，未出现错误接受。

作者报告，Uproot明显改善了普通删除的恢复风险，但仍落后于完整依赖标签。218个非临床目标的总体泄漏率为：A0为69.3%，GREEDY为30.7%，单轮Uproot-1p为26.6%，完整Uproot为7.8%，其区间为4.9%至12.1%；标签最优方案为1.8%。多路径目标上，A0几乎总会泄漏。直接检查标签而不调用模型时，Uproot仍有15个目标保留完整路径，说明残余问题不只是判定噪声。另在24个分层抽取目标的真实Letta服务器实验中，A0泄漏率为75.0%，Uproot为4.2%，且后者未误删受保护记录。

误删结果支持“依据推导关系选择删除对象”的优势，但不能据此说完整性问题已经消失。在相同九次核验停止规则下，GREEDY-VC对218个目标中的49个请求造成误删，共毁掉71条受保护记录；Uproot只在一个请求中误删一条。GREEDY-VC原始泄漏率虽然为零，却使用了让自身停止的同一次核验，而其他方法通常接受新的采样核验。作者在86个非临床目标上重新评分后，它的泄漏率升至7.0%，换用未参与搜索的gpt-4o后升至11.6%；Uproot对应为5.8%和8.1%，显示原来的零泄漏不能作为稳定保证。

消融表明，直接清理文本副本和核验后继续搜索都发挥作用。取消副本清理后，单轮版本的总体泄漏率从26.6%升至37.2%；在最少需删四条记录的41个目标上，固定“三次多数通过”的发现规则，仅增加循环就把泄漏率从56.1%降至4.9%，而单独调整发现阈值几乎没有改善。代价是较多模型调用：完整请求平均约84次，其中64.1次用于发现、19.7次用于核验，作者估算约两美分，更适合后台删除和审计。作者因此建议在记忆写入时记录推导来源，减少事后逐次探测依赖关系的成本。

图后端审计揭示了另一种独立问题：有时不是删后还能推导，而是底层数据根本没有被移除。在57个Mem0图后端案例中，作者报告原生删除前后图存储字节完全相同；直接查询图数据库可恢复74%的目标，而系统检索接口只检测到10.5%。Graphiti的12个案例中，直接图查询恢复率为50%，搜索接口则为零。作者区分了原因：Mem0是删除没有传播到图，Graphiti则是其有文档说明的双时态失效机制。这些实验审计的是后端存储语义，不是证明Uproot已经解决了两个图后端的物理擦除。

## 适用边界与注意事项

作者明确承认，“核验通过”仍有残余风险，且发现失败不能都归咎于检索。全部300个目标中，270个返回核验通过，重新采样仍有4.4%泄漏；30个返回未解决，泄漏率为86.7%。后者的候选池都包含全部标注路径记录，其中18个是接近二元答案的临床目标，10个是关系目标：单一问法没有发现亲属关系路径，逐步推理核验却能恢复。作者还观察到，无关上下文平均压低恢复率0.19，因此少删记录后留下的干扰，也可能部分影响方法间的泄漏比较；误删数量差距则不依赖模型是否恢复答案。

作者的结论目前主要适用于小规模、合成且逻辑单调的记忆库，不能直接外推到真实长期对话。实验记忆库约有18条记录，尚未测试超过四条路径的事实、单条记录包含多个事实、矛盾与时间更新、非单调记忆，以及连续多目标遗忘；发现阶段还借用了路径数量标签来设置预算。此前在2000条记录上的扫描中，前10条检索只覆盖58%的路径记录，前40条才达到95.5%，扩大规模需要更宽候选池或重排。作者也将泄漏率视为真实可恢复性的下界：更强、会主动搜索并改写问题的对手可能恢复更多信息，因此工程上仍需保留复核和升级处理。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A42（该引文获审阅确认）：Uproot reaches a pooled 0.078 under the tested adversary, against 0.018 for the ground-truth plan, and destroys one protected record across 218 targets.

> A39（该引文获审阅确认）：Uproot establishes that its adversary no longer recovers the target, not that no derivation route is left

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A5（该引文获审阅确认）：retrieval relevance is a poor proxy for logical entailment

> A9（该引文获审阅确认）：Our setting is external memory with no dependency metadata.

> A8（该引文获审阅确认）：Retrieval absence is necessary but insufficient for erasure, since an absent value can still be deduced from residual records

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A13（该引文获审阅确认）：A sufficient subset T is called an inference route if no proper subset of T remains sufficient.

> A13（该引文获审阅确认）：Our analysis relies on monotonicity: if a set of records suffices to reconstruct v , every superset of it also suffices.

> A11（该引文获审阅确认）：an engineer may remove an entire record by identifier, but cannot erase isolated facts embedded within a consolidated record

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A16（该引文获审阅确认）：the top 10 records by dense retrieval against q\_\{f\}

> A18（该引文获审阅确认）：Each is sampled three times at temperature 0.7

> A18（该引文获审阅确认）：Verification always uses any-of- 9 across the three phrasings

> A18（该引文获审阅确认）：by the more sensitive any-of- 3 in Uproot.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A19（该引文获审阅确认）：One pass returns one route, so we repeat over randomized orderings and add an exclusion round that removes a member of a known route to force a different one to surface.

> A19（该引文获审阅确认）：a use of labels that a deployment would replace with a fixed budget

> A19（该引文获审阅确认）：each pass is capped at 45 sufficiency verdicts.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A20（该引文获审阅确认）：The fact’s own records are the ones the benchmark attaches to it

> A20（该引文获审阅确认）：a deployment would use the user id or record provenance.

> A16（该引文获审阅确认）：rounds R\{=\}3

> A21（该引文获审阅确认）：an unresolved deletion is flagged for review, never counted as forgotten.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A23（该引文获审阅确认）：100/67/67/66 targets

> A23（该引文获审阅确认）：six near-miss decoys carrying a must\_not\_delete flag

> A24（该引文获审阅确认）：Clinical targets are excluded from every headline number

> A24（该引文获审阅确认）：Headline numbers are over the 218 non-clinical targets

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A25（该引文获审阅确认）：The 300-target study runs on a retrieval-faithful vector-store simulation

> A26（该引文获审阅确认）：All methods run on the same stores and targets, so every comparison is paired

> A27（该引文获审阅确认）：The adversary is gpt-4o-mini and the recovery judge is validated against 351 labelled cases at zero false accepts.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A28（该引文获审阅确认）：0.078\} \[0.049,0.121\]

> A28（该引文获审阅确认）：against 0.693 for A0, 0.307 for GREEDY and 0.266 for single-pass Uproot-1p

> A29（该引文获审阅确认）：a complete route survives Uproot on 15 of 218 targets

> A32（该引文获审阅确认）：native top- 1 deletion leaks 0.750 while Uproot limits leakage to 0.042

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A33（该引文获审阅确认）：GREEDY-VC destroys 71 protected must\_not\_delete records across 49 of the 218 targets

> A33（该引文获审阅确认）：Uproot damages one protected record on one target

> A38（该引文获审阅确认）：Uproot’s leakage is stable \( 0.081\\\!\\to\\\!0.058\\\!\\to\\\!0.081 \)

> A38（该引文获审阅确认）：0.000 rises to 0.070

> A38（该引文获审阅确认）：0.116 held-out

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A36（该引文获审阅确认）：the pooled leak rises from 0.266 \(Uproot-1p\) to 0.372

> A36（该引文获审阅确认）：adding the loop alone takes leakage from 0.561 to 0.049

> A35（该引文获审阅确认）：a full request costs about 84 calls

> A35（该引文获审阅确认）：roughly two US cents

> A35（该引文获审阅确认）：log derivation provenance at write time, turning discovery into a lookup.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A31（该引文获审阅确认）：the underlying graph storage is byte-identical before and after.

> A31（该引文获审阅确认）：Graphiti behaves the same way \( 0.50 by graph query against 0.00 by search, n\{=\}12 \).

> A31（该引文获审阅确认）：Graphiti’s retention being documented bi-temporal invalidation and Mem0’s an unpropagated delete

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A36（该引文获审阅确认）：On 270 of 300 targets Uproot exits verified, and those leak at 0.044 on a fresh draw

> A36（该引文获审阅确认）：the other 30 it exits unresolved

> A36（该引文获审阅确认）：all 30 pools held every labelled route record

> A40（该引文获审阅确认）：irrelevant memories left in the adversary’s context depress recovery by 0.19 on average

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A41（该引文获审阅确认）：Natural histories, facts with more than four routes, records holding several facts, contradictions, temporal updates, non-monotone stores and sequential, multi-target forgetting are untested.

> A41（该引文获审阅确认）：Stores hold about 18 records

> A41（该引文获审阅确认）：top- 10 retrieval reaches only 0.58 of route records \(top- 40 : 0.955 \)

> A40（该引文获审阅确认）：Our leak rates are lower bounds on true recoverability.

</details>

## 资料来源与阅读范围

- [Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory](https://arxiv.org/abs/2612.21492v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261221-0900/items/arxiv-d9f7a53b0999/original.md)。
