---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261130-0900
title: Semantic Density Does Not Predict Agent-Memory Collapse
source_url: https://arxiv.org/abs/2611.33184v1
source_id: paper-686bdf2c-fc3b-4077-8fc0-e43b0ed1fa8a
collection_original: collection/agent_memory/agent_memory-20261130-0900/items/arxiv-068b635c0b31/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T09:59:16.971889+00:00'
---

# Semantic Density Does Not Predict Agent-Memory Collapse

研究分析了154条记忆构建序列的805个快照，覆盖五个基准家族中的六种实验设置；但只有82条序列同时具备合格的结构统计轨迹和匹配的准确率轨迹，可进入提前量分析。ARC-AGI设置仅用于描述性分析，不参与配对时序检验。

> 原文证据（A9）：We analyze 805 released snapshots from 154 memory-building series, covering six experimental settings across five benchmark families: ALFWorld, AppWorld, ScienceWorld, WebShop, and two ARC-AGI settings \(Zhang et al., 2026a\).

> 原文证据（A9）：Only 82 series contain both an eligible structural trace and a matched accuracy trace, and therefore enter the lead analysis. AppWorld and WebShop provide most of these pairings; the ARC-AGI settings contribute to the descriptive corpus but not to the paired timing tests.

研究覆盖13种记忆方法，存储内容包括轨迹、提炼规则、工作流、策略、经验和带链接的文本记录，因此其比较对象并不限于单一形式的对话记忆。

> 原文证据（A9）：The 13 methods are ACE, A-MEM, AWM, Dynamic Cheatsheet, ExpeL, LangMem, Letta, mem0, MEMP, ProPlay, raw memory, ReasoningBank, and a strategy buffer. They store trajectories, distilled rules, workflows, strategies, experiences, or linked textual records.

主要分析分别用PELT定位准确率首次下降和记忆统计量沿指定退化方向的首次变化，以“准确率转折时的任务数减去统计量转折时的任务数”定义提前量；只有两个转折都能定位时才计算配对提前量。

> 原文证据（A8）：In the primary analysis, we locate the first downward change in each accuracy series with the Pruned Exact Linear Time \(PELT\) algorithm and, independently, the first change in each memory statistic in its specified degradation direction \(Killick et al., 2012; Truong et al., 2020\). For statistic s , its lead is \\Delta\_\{s\}=N\_\{\\mathrm\{acc\}\}-N\_\{s\} , so \\Delta\_\{s\}\>0 means that the store changed before accuracy declined. A paired lead is available only when both turns can be located.

作者预注册了平均两两余弦相似度ρ及另外13项统计量，并用条目数和总token数作为规模对照。检索统计对整库放入提示的方法没有定义；图统计也不全来自原生记忆链接，仅85个快照含方法自身创建的链接，其余采用派生的余弦10近邻图。

> 原文证据（A3）：We registered mean pairwise cosine similarity \( \\rho \) and 13 additional geometry, retrieval, and graph statistics on 805 snapshots from 13 memory methods across ALFWorld, AppWorld, ScienceWorld, WebShop, and two ARC-AGI settings.

> 原文证据（A10）：Only 85 snapshots contain links created by the memory method itself; elsewhere we construct a cosine 10 -nearest-neighbour graph and mark the result as derived. Retrieval statistics are undefined for methods that place the complete store in the prompt. We compare all structural statistics with two directly observable size controls, stored-item count and total token count.

预注册假设的成立条件不仅要求至少一个统计量具有经BH校正后q\<0.05的正提前量，还要求ρ相对于条目数和token数保留信息，以检验语义相似度是否提供超出存储规模的预警。

> 原文证据（A11）：The hypothesis requires at least one positive lead at q\<0.05 and requires \\rho to remain informative relative to stored-item and token counts. This second condition tests whether semantic similarity provides warning beyond store size.

作者报告，主要PELT分析不支持预注册的结构预警假设：没有结构统计量在q\<0.05下显著先于准确率下降；最强候选平均最近邻距离在18条配对序列上的提前量中位数为50个任务，但BH校正后q=0.105；ρ在七条配对序列上的提前量中位数为零。

> 原文证据（A13）：Under the primary PELT analysis, none of the registered structural statistics precedes accuracy decline at the threshold of q\<0.05 . The strongest candidate is mean nearest-neighbour distance: among the 18 series in which PELT detects both a structural and an accuracy turn, its median lead is +50 tasks. Its uncorrected value is p=0.0053 , but this becomes q=0.105 after BH correction. The primary statistic \\rho has a median lead of zero across seven paired series \( p=0.500 , q=0.588 \).

主要分析的阴性结果不能解释为所有结构效应都不存在：每项统计量最多只有18条序列同时检测到两个转折，部分检验没有配对样本，作者明确指出这限制了统计功效。

> 原文证据（A13）：A lead can be calculated only when both turns are detected, leaving at most 18 paired series for any statistic and none for some tests. Thus the registered hypothesis is not supported. However, the small number of paired detections limits statistical power and does not establish that all structural effects are absent.

次要分析将参照点改为首次观察到的准确率峰值之后一个检查点。该定义能为短序列提供更多比较，但衡量的是是否早于峰后检查点，而不是是否早于统计检出的准确率下降。

> 原文证据（A8）：Our secondary analysis retains the structural PELT turn but uses the checkpoint immediately after the first observed accuracy maximum as its reference point; a maximum at the final checkpoint yields no reference point. This definition yields more comparisons for short series, but measures whether memory changed before a post-peak checkpoint, not before a statistically detected accuracy decline.

在次要分析中，局部拥挤指标比全局均值更早变化：平均最近邻距离和两两相似度第99百分位分别比峰后参照点提前50次和75次写入，ρ的提前量中位数仍为零；不过，条目数和token数也都提前50次写入变化。

> 原文证据（A14）：The secondary analysis, which uses the checkpoint after the first observed accuracy maximum as its reference, produces a different pattern \(Table 1\). Mean nearest-neighbour distance turns a median of 50 writes before this reference point, indicating that individual memories are moving closer to their nearest neighbours. The 99th percentile of pairwise similarity turns 75 writes earlier, showing increasing similarity among the most similar pairs. In contrast, the store-wide mean similarity \\rho has zero median lead.

> 原文证据（A14）：Item count and token count also turn a median of 50 writes before the post-peak reference.

次要分析中的局部拥挤证据存在不确定性和环境集中问题：19个统计量—表示组合通过BH校正，但其中五个组合的分布无关置信区间包含零；最近邻距离的51条配对序列中，45条来自AppWorld和WebShop。

> 原文证据（A14）：Nineteen statistic–representation combinations, corresponding to nine distinct statistics, pass BH correction; 11 pass the more conservative Benjamini–Yekutieli correction. Five of the 19 have distribution-free confidence intervals that include zero, indicating that some results are sensitive to how uncertainty is estimated. The evidence is also concentrated in AppWorld and WebShop, which provide 45 of the 51 paired series for nearest-neighbour distance.

在ρ与条目数均能定位转折的11条序列中，ρ的变化中位数比条目数晚50次写入，配对双侧p=0.016。作者据此认为，全局相似度没有比存储规模提供更早的信号，但这不否定几何统计对当前记忆状态的描述价值。

> 原文证据（A15）：In the 11 series where both \\rho and item-count turns are available, \\rho turns a median of 50 writes later than item count \(paired two-sided p=0.016 \). Global similarity therefore does not provide an earlier signal than store size. This result concerns advance warning, not contemporaneous description: geometry may characterize the current store without forecasting when its accuracy will decline.

预测任务是判断未来1、2或5个检查点内，准确率是否会低于相同骨干和环境下的无记忆基线；输入包括当前记忆统计、相邻检查点间的统计变化，以及条目数和token数的对数，不使用当前或历史准确率。主要模型为逻辑回归，次要模型为直方图梯度提升，按完整环境、实验分支或记忆方法留出并报告AUROC。

> 原文证据（A11）：At checkpoint t , a classifier predicts whether accuracy will fall below the matched no-memory baseline, defined using the same backbone and environment without memory, within the next h\\in\\\{1,2,5\\\} checkpoints. Its inputs are the current memory statistics, their changes since the previous checkpoint, and log item and token counts; current and past accuracy are excluded. Logistic regression is the primary model and histogram gradient boosting is secondary. We evaluate them by holding out complete environments, experimental arms, or memory methods, and report AUROC.

几何特征未稳定优于条目数基线：在预测两个检查点后的设置中，按环境、实验分支、完整记忆方法留出时，几何特征与对数条目数的AUROC分别为0.613对0.642、0.678对0.662、0.650对0.663。严格按方法留出时，使用全部特征的次要梯度提升模型AUROC仅0.531，置换检验p=0.545。

> 原文证据（A16）：At the two-checkpoint horizon, the pooled out-of-fold AUROC for geometry versus log item count is 0.613 versus 0.642 when holding out environments, 0.678 versus 0.662 when holding out experimental arms, and 0.650 versus 0.663 when holding out complete memory methods. Geometry performs better only in the arm-held-out split, and the difference is small. Under strict method holdout, the secondary gradient-boosting classifier using all features obtains AUROC 0.531 , which is indistinguishable from chance under a permutation test \( p=0.545 \).

前瞻测试将既有语料训练好的分类器直接迁移至PropWorld，不再调整；这些单种子流最长包含5,000个制作任务，每250个任务在同一组50个留出任务上评估。测试策略包括40条目滑动窗口、按家族限制的轨迹提示库、预算受限的Dynamic Cheatsheet，以及使用ReasoningBank写入格式的累积适配器。

> 原文证据（A12）：For the prospective test, we train each classifier once on the released corpus and apply it unchanged to new PropWorld streams. These single-seed runs contain up to 5,000 crafting tasks, with accuracy measured on the same 50 held-out tasks every 250 tasks. We test a 40-entry sliding window, a family-capped trajectory-hint store, a budget-limited Dynamic Cheatsheet, and an accumulating adapter that uses ReasoningBank’s writing format \(Ouyang et al., 2026\).

PropWorld迁移测试同时出现误报和漏报：两个分类器乘以三个预测跨度，每个检查点产生六次判定；在规模受限、未观察到灾难性下降的80个状态中，480次判定有273次误报，即56.9%；在上下文超限导致记录成功率为零的12个检查点中，72次判定仅13次检出失败，即18%。这些百分比以判定次数而非独立检查点数为分母。

> 原文证据（A16）：Two classifiers evaluated at three forecast horizons produce six prediction decisions per checkpoint state. Across 80 states from size-limited stores with no observed catastrophic decline, 273 of 480 decisions are false alarms \( 56.9\\% \). Across the 12 checkpoints at which context-limit rejections make recorded task success zero, only 13 of 72 decisions detect failure \( 18\\% \).

长程实验中，五个PropWorld分支均在Qwen3-32B和gpt-5.4-mini上完成5,000个任务；在观测检查点上，无记忆对照和三种规模受限策略没有灾难性下降，只有累积整库提示策略出现持续零成功率。但每次运行仅使用一种任务顺序，不能排除渐进式退化。

> 原文证据（A18）：All five PropWorld arms completed 5,000 tasks on both Qwen3-32B and gpt-5.4-mini. On either backbone, the no-memory control and three size-limited policies showed no catastrophic decline at the observed checkpoints; only the accumulating whole-store policy reached persistent zero success. Because each run used one task ordering, these experiments cannot exclude gradual degradation.

作者将gpt-5.4-mini整库分支的失败归因为输入容量溢出：成功率在任务2,000之前维持于0.04—0.08，任务2,250起归零；最后非零检查点与首个零成功检查点的记忆块分别为258,952和291,064 token，跨过经验证的272,000-token输入限制，并记录了2,400次被评估计为任务失败的上下文溢出拒绝。

> 原文证据（A18）：The gpt-5.4-mini experiment identifies prompt overflow as the failure mechanism. Task success remains between 0.04 and 0.08 through task 2,000 and is zero from task 2,250 onward. The injected memory block contains 258,952 tokens at the last nonzero checkpoint and 291,064 at the first zero checkpoint, bracketing the model’s verified 272,000-token input limit. The experiment records 2,400 context-overflow rejections, which the evaluation counts as task failures.

累积适配器绕过了ReasoningBank的top-k检索，将完整记忆库注入提示，因此这项实验是整库提示的容量诊断，不能作为已发表ReasoningBank检索方法的评测。

> 原文证据（A12）：The accumulating adapter bypasses ReasoningBank’s top- k retrieval and inserts the complete store into each evaluation prompt. We therefore treat it as a whole-store capacity diagnostic, not as an evaluation of the published ReasoningBank retrieval method.

作者明确限定结论：token统计能预示该GPT整库运行的输入容量失败，但实验没有证明无界记忆通常会引发语义退化；控制提示容量后，局部拥挤能否预测失败仍未解决。

> 原文证据（A18）：In the GPT run, token accounting anticipates the input-capacity failure. This does not show that unbounded memory generally causes semantic degradation. Whether local crowding can forecast failures after prompt capacity is controlled remains open.

## 资料来源与阅读范围

- [Semantic Density Does Not Predict Agent-Memory Collapse](https://arxiv.org/abs/2611.33184v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-068b635c0b31/original.md)。
