---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261224-2231-51605248584
title: 'Double counting in LLM evidence fusion: exact posteriors separate rule compliance
  from posterior gain'
source_url: https://arxiv.org/abs/2611.27138v1
source_id: paper-81adea5b-07ad-4947-8333-15a7fcd11306
collection_original: collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-24T14:56:04.303733+00:00'
---

# Double counting in LLM evidence fusion: exact posteriors separate rule compliance from posterior gain

作者研究大模型融合同源报告时，“每个来源只算一次”的指令是否真的有益。这个问题涉及检索、多智能体共识和智能体记忆：多段文字可能共享信息源，全部当作独立证据会重复计数。作者构造可计算精确后验概率的合成任务，比较同一模型接受指令前后的判断。核心发现是，遵守规则与判断改善可以相反；指令价值取决于原始表现、报告依赖程度及模型对指令的响应。结论首先适用于公开生成机制的受控融合任务，而不是完整的长期记忆系统。

## 论文要解决什么问题

作者指出，困难不只是识别重复文本，还要区分复制品与同源的新信息。复制品不增加证据，但同一来源经过独立噪声产生的新报告仍可能提供信息：全部计数可能高估，每源只留一条又可能低估。以往重复信息评测多集中于新增信息为零的情况，无法衡量后一种损失。因此，本文分别测量规则本身偏离正确概率多少，以及交给具体模型后，相比模型原来的回答改善多少。

## 方法如何运作

作者提出的生成器独立控制单条报告的可靠性与同源报告的依赖程度。每个世界有隐藏的二元状态，先验取0.25、0.50或0.75；两个来源在给定状态后独立，每个来源产生三条带独立翻转噪声的子报告。单条正确率固定为0.65，同源报告正确与否的相关程度δ取0、0.3、0.6、1。δ为0时，同源标签下的报告实际上条件独立；δ为1时，同源三条报告完全一致，因此可以观察依赖增强时后续报告的信息如何减少。

作者用生成机制计算精确后验，即看到全部报告后隐藏状态为1的条件概率。程序枚举64种报告模式并对隐藏来源值求和；模型看到先验、生成参数、来源关系和六条报告，但看不到答案。四种条件分别为原始顺序R、按来源分组G、每源只取最早一条的指令CO，以及提醒避免多算和少算的说明DA。CO不删除报告，只要求忽略每源后续条目；程序同时计算相同“取首条规则”的输出，作为遵从参照。

作者将遵从与收益分开评分。回答与规则输出相差不超过0.001算遵从；回答概率与精确后验的平方差称为后验失配；原始失配减去指令后失配称为配对收益，正值表示改善。指令后失配可拆成规则的目标风险、偏离规则的平方项和反映偏离方向的交叉项。后两项合称实施项：偏离若朝向正确后验，未遵从反而可能有益。遵从次数描述配额样本，风险与收益则按生成器的自然分布加权，不能混用分母。

作者建议部署时实际运行原始和指令两个版本，而不是凭遵从率采纳策略。有可信生成模型时可计算后验进行审计；没有后验但有真实标签时，可比较Brier分数，即预测概率与0或1标签的平方误差，其差值估计配对收益，但包含结果噪声。作者要求把额外词元成本转换成收益门槛，只有收益区间整体高于门槛才采纳。近乎确定性的模型若存在罕见偏离，普通单元内百分位区间的尾部可能失真，此时应使用按偏离预算拓宽后的区间比较门槛。

## 结果与证据

作者主实验使用2,976个合成世界，每档依赖744个，而非真实记忆数据集。四个闭源配置为claude-opus-5-5、gpt-6.1-sol、claude-haiku-5-5和gpt-6-luna，简称Opus、Sol、Haiku、Luna；它们共享提示模板，输出上限为含推理的4,096个词元。每次请求使用全新上下文，没有实验提供的工具或记忆，因此不测试记忆写入、更新或跨会话读取。连同控制实验，闭源部分有57,600份回答，批处理费用99.45美元；区间来自10,000次按世界分层的重采样。

作者首先在不调用模型的情况下算出，不同规则的优劣随依赖程度变化。按δ从0到1排列，取首条规则的总体失配为0.0447、0.0235、0.0117、0；全部计数为0、0.0092、0.0209、0.0296。每源先取内部多数意见的规则则为0.0188、0.0052、0.0012、0，部分依赖下均优于取首条。这说明“每源一票”的选取方式也有成本；多数意见规则在程序上更好，并不等于相应指令已经在模型上验证有效。

作者报告，Opus和Sol完全遵从规则却损失准确性。两者在全部2,976个世界中都与规则输出相差不超过0.001，但原始回答本来就几乎等于精确后验。δ为0时，配对收益分别为−0.0440、−0.0441，95%区间均为−0.0481至−0.0401；δ为1、规则精确时收益接近零。作者据此解释，指令把规则自身的信息损失传给了原本会正确融合的模型，而不是改善了其推理。这些逐配置结果属于描述性分析。

作者报告，Luna展示低遵从仍有收益，Haiku则随依赖增强由损失转为收益。δ为0时，Luna失配从0.0789降至0.0648，收益0.0140，95%区间为0.0064至0.0219；其165次遵从中164次只是规则输出恰好等于先验。其余三档收益区间都包含零，作者据此保留原始呈现，不能仅凭正点估计采纳指令。Haiku四档收益为−0.0295、−0.0066、0.0095、0.0302，区间均不含零：原始风险随依赖上升，规则风险却下降，因此高遵从可以伴随相反效果。

作者预注册的确认性检验支持较窄的结论：四个闭源配置总体会随依赖改变不同类型证据的相对权重，而非只统一缩放。权重对比为0.259，95%区间0.182至0.337，经Holm多重检验校正后拒绝零值，主要贡献来自Opus和Sol。来源分组的收益在两个依赖端点之间相差0.0004，区间−0.0023至0.0031，未检出差异；这不等于分组处处无效。预先指定的次要指标显示，CO端点收益差为0.0342，区间0.0303至0.0382。

作者的扩展实验进一步表明，必须测量模型响应，不能仅比较原始风险与规则风险。开放权重配置Qwen在δ为0时原始风险低于规则目标风险，却获得正收益；Gemma在δ为0.3时原始风险高于目标风险，却获得负收益，实施项可以反转预期符号。这些是不同模板和预算下的事后描述性结果，不构成严格模型排名。其他控制中，240个父世界上的复制与改写测试支持新增子报告确有信息增量；DA在闭源16个组合中的最差点收益为−0.0002，但CO仍在三个组合更优，没有统一最佳提示。

## 适用边界与注意事项

作者承认，公开生成参数将证据加权与可靠性、相关性的估计分开，不能直接推广到未知来源关系的真实记忆库。隐藏参数的探索条件下，Opus和Sol接近完整信息后验的回答从998例中的998例降至319例和435例，但提示、运行时期甚至调用渠道同时改变，不能单独归因于参数隐藏。作者将错误来源映射、受控到达顺序、模型间相关错误和跨记忆、检索、消息传递的多跳重复计数列为后续工作，并要求模型或提示配置变化后重新审计。

据此，这项研究对智能体记忆的直接价值是审计融合策略，而不是提供新的记忆架构：来源标签提示可能重叠，却不能独自决定每条记忆的信息价值。本次依据完整抽取正文及其中的图表说明解读，未读取附录、原始响应或分析代码，不能视为独立复现。作者报告八项预注册后偏离和六项代码修正，其影响仍需补充材料核查；正文中的数据档案保存在私有项目，计划接受后公开，归档声明也不等于完成外部验证。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：Language models fuse reports in retrieval, multi-agent consensus and agent memory, where treating shared-source reports as independent can double count evidence.

> A9（该引文获审阅确认）：The same instruction is therefore worth a different amount to each receiver, and the amount depends jointly on the receiver's raw baseline and its response to the instruction.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A6（该引文获审阅确认）：A noisy report from a shared source has a finite increment, so counting once discards some evidence, and an instruction can err by over-counting or over-discounting.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A24（该引文获审阅确认）：Two sources Z1 and Z2 are independent given Y, and each equals Y with probability a.

> A25（该引文获审阅确认）：Reliability r = 0.65 is fixed and dependence δ takes the values 0, 0.3, 0.6 and 1.

> A27（该引文获审阅确认）：At δ = 0, a = 1 and e = 0.35, so each source equals Y and the reports are independent given Y.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A28（该引文获审阅确认）：All 64 patterns are enumerated, and b is defined for the patterns that have positive likelihood.

> A29（该引文获审阅确认）：All six reports remain on the page. The instruction sets reports aside, and the layout keeps them.

> A29（该引文获审阅确认）：Arm DA adds a note, without numbers, that a copy or rewording adds no new information and that the contribution of different original reports from one source is set by the generating process, so the receiver should avoid both over- and under-counting.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A34（该引文获审阅确认）：Agreement counts describe this quota sample. Risks and gains average over the natural distribution.

> A35（该引文获审阅确认）：The CO risk is thus the rule's target risk plus the squared deviation plus the cross term 2E\[η\(qFC − b\)\], which is negative when deviations point towards b and positive when they point away.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A77（该引文获审阅确认）：The Brier difference between the arms estimates the paired gain directly, without δ or an exact posterior.

> A77（该引文获审阅确认）：Adopt the instruction when the gain interval lies above this margin.

> A77（该引文获审阅确认）：For a nearly deterministic receiver, rare deviations misplace the tails of within-cell percentile intervals \(Supplementary Section S3.3\). The interval compared with the margin is then the one widened by a deviation budget as in Table S3k.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A34（该引文获审阅确认）：The sample contains 744 worlds per δ and 2,976 overall.

> A37（该引文获审阅确认）：Each request is the full rendered prompt as a user message in a fresh context, with no study-supplied system message, tools or memory.

> A39（该引文获审阅确认）：closed-weight total is USD 99.45.

> A42（该引文获审阅确认）：Intervals and tests use a world bootstrap stratified by δ × π × L × cell, with B = 10,000 resamples,

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A31（该引文获审阅确认）：the first-child rule has population mismatch 0.0447, 0.0235, 0.0117 and 0 at δ = 0, 0.3, 0.6 and 1

> A31（该引文获审阅确认）：full count: 0, 0.0092, 0.0209 and 0.0296

> A31（该引文获审阅确认）：Root majority has mismatch 0.0188, 0.0052, 0.0012 and 0: smaller than that of first child at each δ below 1

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A54（该引文获审阅确认）：Opus and Sol agreed with the rule's output within 0.001 in all 744 worlds at every δ \(2,976 of 2,976\).

> A54（该引文获审阅确认）：Their paired gains are negative wherever the rule's target risk is positive, −0.0440 \[−0.0481, −0.0401\] and −0.0441 \[−0.0481, −0.0401\] at δ = 0,

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A56（该引文获审阅确认）：was +0.0140 \[0.0064, 0.0219\]

> A56（该引文获审阅确认）：Of the 165 agreements, 164 fell in worlds where the rule's output equals the prior.

> A72（该引文获审阅确认）：For Luna at δ = 0.3, 0.6 and 1 the interval includes 0

> A57（该引文获审阅确认）：its gain is −0.0295, −0.0066, +0.0095 and +0.0302 at δ = 0, 0.3, 0.6 and 1, and all four intervals exclude 0

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A44（该引文获审阅确认）：DR = 0.25941, with a 95% interval of \[0.1824, 0.3369\].

> A47（该引文获审阅确认）：A positive DR therefore comes mainly from Opus and Sol.

> A44（该引文获审阅确认）：TG = 0.00037, with a 95% interval of \[−0.0023, 0.0031\] and p = 0.7958.

> A59（该引文获审阅确认）：The endpoint contrast is TCO = 0.0342 \[0.0303, 0.0382\]

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A61（该引文获审阅确认）：including δ = 0, where its raw risk lies below the rule's target risk.

> A61（该引文获审阅确认）：At δ = 0.3 Gemma pairs a raw risk above the rule's target risk with a negative gain.

> A64（该引文获审阅确认）：A new child report has a positive exact increment, and the exact copy-minus-paraphrase difference is 0.

> A60（该引文获审阅确认）：its smallest point gain across the 16 cells of the four closed-weight configurations is −0.0002, against −0.0441 for CO.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A80（该引文获审阅确认）：Disclosure separates evidence weighting from the estimation of source reliability and correlation,

> A66（该引文获审阅确认）：Each contrast with the main run is a joint difference in prompt and run period,

> A81（该引文获审阅确认）：The third is unknown δ together with an imperfect source map.

> A82（该引文获审阅确认）：The fifth is repeated counting across hops of memory, retrieval and message passing

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A70（该引文获审阅确认）：Deduplication is exact for zero-increment copies and approximate for new reports from a shared source.

> A43（该引文获审阅确认）：Supplementary Section S6 documents eight post-registration deviations from the registered rules \(D1–D8\) and six corrections to the registered code \(C1–C6\)

> A85（该引文获审阅确认）：On acceptance, the archive will be deposited publicly with a DOI.

</details>

## 资料来源与阅读范围

- [Double counting in LLM evidence fusion: exact posteriors separate rule compliance from posterior gain](https://arxiv.org/abs/2611.27138v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)。
