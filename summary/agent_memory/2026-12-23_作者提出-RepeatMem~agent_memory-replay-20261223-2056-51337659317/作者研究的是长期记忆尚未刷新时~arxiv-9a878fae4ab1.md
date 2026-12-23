---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261223-2056-51337659317
title: 'RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM
  Agents'
source_url: https://arxiv.org/abs/2611.22113v4
source_id: paper-6b6f3790-503b-4ce8-9415-361c7df16393
collection_original: collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:19:51.246981+00:00'
---

# RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents

作者研究的是长期记忆尚未刷新时，智能体应该怎样使用可能已经过期的事实，而不是怎样存储更多内容。其方法 RegimeCouncil（RC）在每次回答前决定是否注入检索到的记忆：既保留针对单条事实的反馈，也汇总全库反馈，再根据近期收益选择采用哪种范围。作者报告，在两种语言模型、30个留出设置中，RC均优于较强的固定范围策略。不过，这一结论针对特定更新流和反馈条件；保守版RC在小规模事实池、长反馈延迟下会失效，需要区别于冷启动改进版RC-TD。

## 论文要解决什么问题

作者指出，困难在于负反馈能说明旧记忆害了某次回答，却不一定提供正确的新值，也不说明其他事实是否一起改变。例如城市变了，可能只是单项变化，也可能伴随通勤等属性整体变化。只抑制城市能保护其他有效记忆，却可能逐项重犯相关错误；全库停用能快速止损，却可能误伤稳定事实。新查询的属性还可能没有自己的反馈历史。因此，研究要在线判断的是反馈应只影响当前事实，还是推广到整个记忆库，而非在收到明确更正后覆盖旧值。

## 方法如何运作

作者将每次查询建模为“使用记忆”或“仅用基础模型回答”的二选一决策，输入是当前提示和检索记录，记录是否有效则隐藏。为避免把难题答错误判为记忆有害，评分器比较同一查询使用记忆与不使用记忆的效用差，正值表示记忆有帮助。配对模式在后台补充评估，不增加用户等待时间，但可能增加后台生成成本；只有执行动作得到反馈时，则以0.05的探索参数随机选择动作，再按动作概率作逆概率加权，估计两种回答的效用差，不额外生成另一份答案。

作者提出的两个顾问将反馈写入不同范围的滚动状态，而不改写记忆事实本身。Global顾问保存跨全部事实、最近已揭示的效用差，窗口内总和严格为正才建议使用记忆；Local顾问只读取当前事实最近一次已揭示的结果，正值使用、负值停用。没有历史或结果为零时，保守版RC默认停用；RC-TD则把这类未决查询交给Global。后者增加冷启动覆盖，但可能略增有害记忆暴露，不能理解为免费提升。

作者的元治理器负责在两个顾问之间仲裁：它记录两个顾问当时的建议，待反馈到达后，计算若分别遵循它们会得到的效用，并在近期窗口内累加Global相对Local的收益。只有累计收益严格为正才采用Global，否则仍采用Local。窗口按已到达的反馈事件计数，而非按等待了多少步计数；新反馈同时更新局部、全局和仲裁状态。实验固定Local窗口为1、Global窗口为32、仲裁窗口为8，在线只维护滚动和，不重训语言模型。

作者的理论结论解释了为何要保留历史和双重范围，但保证有明确前提：当前提示无法辨别记忆有效性，反馈在有限延迟内到达，而且配对比较能反映最优动作方向。在这些条件下，仅看当前输入的策略存在不可消除的平均遗憾，即相对最优动作的累计效用损失；读取历史反馈可以突破这一限制。作者还构造了分别令固定Global或Local持续吃亏的数据流。切换保证则要求某一顾问连续占优满一个仲裁窗口，此后最多经过“窗口长度加最大反馈延迟”次决策完成切换，并非任意噪声下都能及时识别变化。

## 结果与证据

作者的实验采用GPT-4o与Qwen3-30B-A3B，并为每个项目缓存生成结果，让不同路由策略面对相同答案。受控数据来自LongMemEval知识更新会话，但移除了明确时间线索，并用隐藏日程控制事实变化，因此不是直接复用原始问答条件。主要16事实设置运行22轮、共352次交互，每96次刷新记忆库；主实验反馈延迟为1次交互。评价同时报告全流准确率，以及两个顾问意见不同时的准确率，后者更直接检验仲裁，但不能当成全部交互的收益。

作者报告，在16事实的两套主要日程、两种模型上，RC的分歧子集准确率为82.9%—87.3%，比两种固定顾问中较强者高5.2—7.3个百分点；全流准确率提高2.0—2.3个百分点。日程A上Local更好，日程B上Global更好，支持动态选范围的必要性。不过，单次全流增益的部分95%置信区间包含零。扩展到54事实后，分歧子集增益为6.0—9.7个百分点，八个区间均高于零；总体30个设置、33,792次交互中，RC和RC-TD的分歧子集增益中位数分别为7.3和9.8个百分点。

作者还用真实历史变化检验冻结参数的迁移能力：TempLAMA包含120项2010—2020年的Wikidata事实，TAQA包含100项2000—2023年的维基百科表格问题。事实按真实变化年份切换，但仍移除显式日期，并设定批量刷新间隔，因此是历史变化驱动的模拟流，而非线上部署。RC在分歧子集达到81.5%—86.2%的准确率，比较强固定顾问高7.2—18.1个百分点，全流提高3.0—5.4个百分点，八个分歧增益置信区间均高于零。这支持跨数据源迁移，但不等于已经覆盖任意自然对话。

作者的消融表明，仲裁器不只是冷启动补丁。在日程A上，去掉Global使全流准确率下降2.0—2.3个百分点，去掉Local下降3.7—6.0个百分点，去掉元治理器下降6.5—6.8个百分点。但普通30设置中，81%的顾问分歧来自局部平局，单纯“Local未决时用Global”的策略也很强。真正拉开差距的是已有正向局部历史后发生的成簇变化：该简单回退策略在Sync-Multi上只有66.3%，带仲裁的方法达到94.2%；另一成簇设置的有害暴露从91次降至37—40次。这支持仲裁器能够推翻已经过时的局部信号。

作者的延迟实验同时揭示了失败条件与改进效果。在16事实池中，保守RC相对较强固定顾问的分歧增益，从延迟1步的5.8个百分点变为8步时的负1.2个百分点，96步时降至负24.4个百分点；54事实池在96步时也为负7.3个百分点。原因是反馈未到时大量事实仍未决，默认停用损失了有效记忆。RC-TD在表列各池与延迟组合中保持正增益，96步时三个池组分别为6.2、7.5和8.4个百分点。因此，“长延迟下有效”主要应归于平局转交版本，而不能泛指保守RC。

作者报告，不完整反馈下优势仍在，但会缩小：仅揭示50%反馈时，RC的分歧增益中位数为3.2个百分点；10%标签翻转时为1.0个百分点。仅观察执行动作的反馈模式下，RC全流准确率为68.9%，高于Global的63.2%，每条流有害暴露为31.3次，对照为60.6次；与近期赢家策略相比，仅在30个设置中的23个更好。作者测得路由CPU耗时为每次2.29微秒，关键路径仍为一次模型调用。这个数字衡量路由开销，不代表后台配对评估的总生成成本。

## 适用边界与注意事项

从方法和实验设置推断，RC应被理解为检索之后、答案生成之前的记忆使用闸门，而非完整的长期记忆更新系统：它不负责发现新事实、生成替代值、压缩内容或解决多条记录的语义冲突。其决策依赖能评价回答效用的延迟反馈；逆概率估计虽无偏，也不意味着单次反馈可靠。实验又主要复用缓存答案，因此这些结果尚不足以证明，在路由会改变后续对话内容、用户行为和检索分布的真实闭环中仍有同等收益。

作者将多智能体共享但异步更新的重叠记录，以及多步工具任务中的多记忆归因列为后续方向：目前每次主要针对一个事实决定是否使用，而复杂任务可能需要从最终结果判断多条记忆各自的贡献。本次解读覆盖所给正文和表格文本，但未独立复现结果；原文将完整证明、部分消融与实现细节放在附录，本次材料未提供这些内容，图示和公式呈现也未单独核验。因此，理论证明细节、反馈标签如何构造及运行成本的完整测量条件，仍不能据正文报告视为已经全面验证。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 6 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：propose RegimeCouncil, a lightweight router that arbitrates between a

> A33（该引文获审阅确认）：RegimeCouncil outperforms \\max\(G,L\) in every setting

> A39（该引文获审阅确认）：16-key pool once \\tau\\geq 8 leaves most keys undecided.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：without yet providing the replacement value.

> A5（该引文获审阅确认）：Feedback thus shows that a conflict occurred, but not whether suppression should remain fact-local or become store-wide.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A13（该引文获审阅确认）：withholds it to answer with the base model alone \(the no-memory anchor\)

> A14（该引文获审阅确认）：Raw task rewards u\_\{s\}\\in\[0,1\] confound memory validity with intrinsic query

> A15（该引文获审阅确认）：mixing \\varepsilon -exploration \( \\varepsilon\{=\}0.05 \)

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A17（该引文获审阅确认）：most recently revealed paired differences across all keys

> A18（该引文获审阅确认）：so \\ell\_\{t\} tracks the latest revealed outcome

> A19（该引文获审阅确认）：trading a marginal increase in exposure for higher cold-start coverage under long delays

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A20（该引文获审阅确认）：A\_\{t\} measures how much better Global has recently served revealed

> A16（该引文获审阅确认）：requiring only O\(1\) rolling sums per step.

> A30（该引文获审阅确认）：sizes \(32 and 8\) are selected once on disjoint development streams and held

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A24（该引文获审阅确认）：revealed comparison between using and withholding memory carries the sign of the

> A26（审阅未支持）：every observation-only policy

> A29（审阅未支持）：either switch completes within at most W\_\{m\}+\\tau decisions from the onset of

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A30（该引文获审阅确认）：caching completions per item once so all policies observe identical generations.

> A31（该引文获审阅确认）：we remove explicit temporal cues with a deterministic

> A31（该引文获审阅确认）：22 passes \(352 episodes\)

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A32（该引文获审阅确认）：by +5.2 to +7.3 disagreement-slice points \(+2.0 to +2.3 full-stream\)

> A33（该引文获审阅确认）：all eight 95% bootstrap CIs above zero.

> A33（该引文获审阅确认）：\(+7.3 median slice points for RC and +9.8 for RC-TD\).

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A34（该引文获审阅确认）：120 evolving Wikidata facts from TempLAMA

> A34（该引文获审阅确认）：100 evolving Wikipedia-table questions

> A34（该引文获审阅确认）：+7.2 to +18.1 slice points \(+3.0 to +5.4 full-stream points\)

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A36（该引文获审阅确认）：Removing the Meta Governor reduces full-stream accuracy by 6.5–6.8

> A37（该引文获审阅确认）：81% of advisor disagreements stem from local ties

> A37（该引文获审阅确认）：accuracy on Sync-Multi collapses from 94.2% to 66.3%

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A38（该引文获审阅确认）：–1.2 –4.9 –11.1 –24.4

> A39（该引文获审阅确认）：Deferring undecided local keys to Global in RC-TD removes this bottleneck,

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A38（该引文获审阅确认）：+5.7 / +3.2 \(RC\)

> A38（该引文获审阅确认）：+3.5 / +1.0 median gap

> A40（该引文获审阅确认）：surpassing Follow-recent-winner in 23 of 30 settings

> A40（该引文获审阅确认）：2.29 µs of CPU time per decision.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A13（该引文获审阅确认）：decide whether to inject that record under hidden validity.

> A30（该引文获审阅确认）：caching completions per item once so all policies observe identical generations.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A42（该引文获审阅确认）：include multi-agent memory stores with overlapping, asynchronously updated

> A42（该引文获审阅确认）：multiple retrieved memories from a terminal task outcome

> A22（该引文获审阅确认）：proofs in Appendix A\).

> A39（该引文获审阅确认）：\(details in Appendix E\).

</details>

## 资料来源与阅读范围

- [RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents](https://arxiv.org/abs/2611.22113v4)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)。
