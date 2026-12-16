---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261207-0900
title: 'MEMIG: Self-evolving Memory Construction for Antibody Optimization'
source_url: https://arxiv.org/abs/2610.41245v1
source_id: paper-7b9ec318-af3d-4ad3-af55-6cfc8387b982
collection_original: collection/agent_memory/agent_memory-20261207-0900/items/arxiv-3955a83954d8/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T09:56:52.597638+00:00'
---

# MEMIG: Self-evolving Memory Construction for Antibody Optimization

MemIG 将 observation 定义为一次突变应用产生的测量效应，将 insight 定义为共享同一标识符的观测汇总；记忆是以这些 insight 为节点、以共同施加突变时的交互作用为边的图。其自演化过程是由智能体自身评估写入观测，再构建和检索记忆。

> 原文证据（A8）：Throughout this section, an observation is a single measured effect of applying mutations, and an insight is the summary of the observations sharing the same identifier. Memory is then the graph whose nodes are these insights and whose edges store how mutations interact when applied together, as illustrated in Figure 1. Memory is self-evolving as the agent writes observations from its own evaluations, constructs memory from the observations, and retrieves the relevant insights.

MemIG 的记忆标识符由目标属性、种系基因、抗体区域和采用 AHo 编号的突变组成。系统仅在生物学上下文和氨基酸替换均精确匹配时合并观测；同一突变在不同上下文中形成不同 insight，AHo 编号则支持跨不同长度抗体积累证据。

> 原文证据（A9）：In detail, an identifier is composed of a property, germline, region and mutation, where the region is a contiguous block of residues that define a framework or complementarity-determining region \(e.g. FR1 or CDR2\) and the mutation position comes from AHo alignment \(Honegger & PluÈckthun, 2001\), such as immunogenicity/IGHV3-23/\[cdr1\]/H:A47D. The AHo scheme enables a single insight to accumulate evidence across antibodies of different lengths. We use exact matching so that observations are aggregated only when their biological context and substitution match. Consequently, the same mutation observed under a different context forms a different insight.

作者认为，上下文标识符使写入成为局部更新：新观测只更新同一标识符的 insight，成本随受影响标识符的数量而非总记忆规模增长；这不同于随经验累积而越来越昂贵的全量记忆重写。

> 原文证据（A9）：Each new observation updates only the insight sharing its identifier, leaving the rest of memory untouched. Therefore, the cost scales with the number of identifiers affected by the new observation rather than the total memory size, whereas rewriting the entire memory grows more expensive as experience accumulates.

每条 insight 保存同一标识符下 oracle 测得的跨轮次平均效应、观测次数和方向投票；方向投票记录属性是否朝目标移动，用来同时表达平均效应大小及其一致性。

> 原文证据（A10）：In detail, an insight accumulates the mean effect across turns on each property computed by the oracle, the number of observations, and the directional votes over every observation sharing the identifier. The directional vote records whether the mutation moved the property toward the objective, so that the insight reports not only the average magnitude of an effect but also how consistently that effect occurs.

MemIG 通过额外评估来区分单独突变效应和共同施加突变的效应：对提议集合中的每对突变 a、b，分别在起始序列上评估 a、b 和 a+b。节点的 single\_avg 是单独应用的平均效应，avg 则是包含该突变的完整已评估突变集合的平均效应，不能直接当作该突变的孤立效应。

> 原文证据（A11）：For each pair of mutations a and b in the set, we additionally apply a alone, b alone, and a and b together to the starting sequence, and measure the resulting property changes \\Delta\_\{a\} , \\Delta\_\{b\} , and \\Delta\_\{ab\} . Each node stores the mean isolated effect when the mutation is applied alone as single\_avg, while avg stores the mean effect of the complete evaluated mutation sets containing that mutation to reflect the effects of co-applied mutations.

图中的边保存实测的成对上位性，而非文本语义相似度：上位性定义为 ε\_ab=Δ\_ab−Δ\_a−Δ\_b，零表示可加；边分别以 co\_avg 和 epistasis\_avg 汇总该突变对的联合效应与上位性。

> 原文证据（A12）：The epistatic effect is then the deviation of the pair from additivity, \\varepsilon\_\{ab\}=\\Delta\_\{ab\}-\\Delta\_\{a\}-\\Delta\_\{b\} . When \\varepsilon\_\{ab\}=0 , the joint effect equals the sum of the individual effects, indicating additivity and no epistasis. A nonzero \\varepsilon\_\{ab\} indicates an epistatic interaction: positive values mean that the joint property change exceeds the sum of the individual changes, whereas negative values mean that it falls below this sum. The edge between a and b stores the mean of \\Delta\_\{ab\} as co\_avg and the mean of \\varepsilon\_\{ab\} as epistasis\_avg over every observation of that pair.

> 原文证据（A30）：To address these challenges, MemIG stores oracle-measured quantities under the biological context-derived identifiers and connects them through oracle-measured interactions.

检索发生在每次 rollout 之前，结果注入提示词。精确匹配要求种系、目标属性以及对应 AHo 位置的野生型残基相符；候选按净方向投票排序，以 avg 的幅度打破平局，最多选择 K 条。此外，系统还加入跨种系汇总突变趋势的全局 insight。

> 原文证据（A13）：Based on the constructed graph, memory is retrieved before each rollout and injected into the prompt.

> 原文证据（A13）：In detail, we collect the insights whose identifiers match the germline and the target properties of the current sequence, and whose mutations match its wild-type residues at the corresponding AHo positions. We rank them by their net directional votes breaking ties by the magnitude of the avg, and select up to K insights. In addition to these exact-match insights, the memory also includes global insights that aggregate mutation trends across germlines to capture broader mutation trends, as detailed in Appendix B.

MemIG 将定量存储与自然语言呈现分开：LLM 为每条检索结果整理文字指导，同时接收最多 N 个一跳邻居及其边，以描述孤立和联合效应；整理过程不修改底层定量统计。

> 原文证据（A13）：The retrieved insights are curated into natural language so that the agent receives interpretable guidance. Specifically, we curate each insight with an LLM, which also receives up to N 1-hop neighbor insights and their edges from the epistasis graph, so that the text describes both the isolated and joint effects. Curation produces the guidance presented to the agent without modifying the stored quantitative statistics.

记忆从空状态开始，只有当前起始序列的全部 rollout 完成评分后才写入该序列的经验。因此，同一序列的 rollout 使用同一记忆快照，只能检索此前已经优化过的序列所积累的 insight，而不是在本序列的 rollout 之间即时更新。

> 原文证据（A14）：Memory is initialized as empty and the memory of the sequence is written only after all of its rollouts have been scored. Therefore, the rollouts of a sequence share the same memory snapshot, and a sequence retrieves only the insights accumulated from the sequences optimized before it.

实验包含 random、MCMC、无记忆 LLM、原始观测记忆、DC-Cu 和 ACE 六类基线。原始观测基线获得与 MemIG 构建记忆相同的 oracle 输出，但不按标识符聚合，也不整理成指导；作者称所有 LLM 基线共享工具访问、提示词、最大输入输出 token 数及轮次预算。

> 原文证据（A17）：We utilize six baselines, including two statistical and four LLM-based approaches. The statistical baselines include random and MCMC \(Metropolis et al., 1953\).

> 原文证据（A17）：The LLM-based baselines include a vanilla LLM agent and three LLM agents with different memory frameworks, including observations-only, DC-Cu \(Suzgun et al., 2026\), and ACE \(Zhang et al., 2026a\). The vanilla LLM agent applies the agentic system without memory. Next, the LLM agent with observations receives the same oracle outputs that MemIG uses to construct its memory, but in their raw form rather than aggregated under identifiers or curated.

> 原文证据（A18）：For fair comparison, we provide all LLM-based baselines with the same tool access, prompt, maximum input and output tokens, and turn budget, which isolates the contribution of the memory.

评测报告 pass@1、pass@3 和 improvement：前者衡量 k 次采样中至少一次通过的概率；最小化或最大化任务以优于起始序列为通过，区间任务以进入目标区间为通过。improvement 则衡量有利方向的属性变化，或到目标区间距离的缩减。作者按 reward 确定每条 rollout 的最佳轮次后计算指标。

> 原文证据（A16）：Pass@ k estimates the probability that at least one of k sampled rollouts passes, computed as 1-\\binom\{n-c\}\{k\}/\\binom\{n\}\{k\} , where n rollouts are sampled and c pass. We report k\\in\\\{1,3\\\} . A rollout passes when the optimized sequence improves upon the starting sequence for minimization and maximization tasks, or lies within the target interval for range tasks.

> 原文证据（A16）：Specifically, it is computed as the signed difference between the optimized and the starting property values in the favorable direction for minimization and maximization tasks, and as the reduction in distance to the target interval for range tasks.

> 原文证据（A16）：Notably, both metrics are computed at the best turn of each rollout determined by the reward and are then averaged over all rollouts.

多属性实验随机选择 OAS 中的 100 条抗体序列，每条生成 10 次 rollout，并排除已经满足目标约束的序列，因此起始序列的 pass@k 按构造为零。

> 原文证据（A19）：We randomly select 100 antibody sequences from the OAS dataset \(Olsen et al., 2022\) and generate 10 rollouts per sequence. We filter out the sequences that already satisfy the target constraint, so the pass@ k of the starting sequences is zero by construction.

作者报告，多属性优化中 MemIG 在两个骨干上都取得最高平均 improvement 和最佳 pass@1：Haiku-4.5 的 improvement 为 0.718，最强基线为 0.602；GLM-5.3-Flash 为 1.754，最强基线为 1.621。

> 原文证据（A20）：We observe that MemIG consistently improves multiple property optimization across both backbones. Specifically, it achieves the highest average improvement on Haiku-4.5 \(0.718 vs. 0.602 for the strongest baseline\) and GLM-5.3-Flash \(1.754 vs. 1.621\), while also attaining the best pass@1 on both backbones.

结合优化实验只突变 CDR-H3，使用 Protenix-v2 的结构置信度作为计算代理目标：抗体结构 pTM 目标大于 0.8，抗体—抗原界面 AbAg-ipTM 目标大于 0.7；这不是直接测量实验结合能力。

> 原文证据（A21）：The goal of this task is to optimize the binding of an antibody to a given antigen by mutating CDR-H3. Specifically, we optimize two confidence scores of a structure prediction model, the predicted TM score \(pTM\) for the antibody structure and the interface predicted TM score \(AbAg-ipTM\) for the antibody-antigen interaction, where we target \>0.8 and \>0.7 respectively. Such confidence scores discriminate binders from non-binders and therefore serve as useful proxies for in silico binding optimization \(Abramson et al., 2024; Lin et al., 2022; Zhang et al., 2026b\). We employ Protenix-v2 \(Zhang et al., 2026b\) for its predictive power and open availability.

作者报告，在结合优化的非结构方法比较中，MemIG 使用 GLM-5.3-Flash 时在 11 个簇中的 9 个取得最佳 pass@1，使用 Haiku-4.5 时为 7 个；GLM-5.3-Flash 下每个簇的 improvement 都最高。这个结论不应扩展为胜过所有结构方法。

> 原文证据（A24）：Among the non-structural methods, we observe that MemIG attains the best pass@1 in 9 of the 11 clusters with GLM-5.3-Flash and in 7 of the 11 clusters with Haiku-4.5, and the highest improvement in every cluster with GLM- 5.3-Flash.

> 原文证据（A24）：The structural baselines included as reference anchors lead on improvement, since improvement is averaged over all designs regardless of whether they pass the constraint.

ProteinMPNN 和 AbMPNN 是信息条件不同的结构参考基线：它们获得抗体—抗原复合物的骨架坐标，并固定除 CDR-H3 外的位置进行逆折叠；MemIG 只观察序列。因此，结构基线与 MemIG 的比较不是相同输入信息下的记忆机制对照。

> 原文证据（A23）：We add two structural baselines for in silico antibody optimization task, including ProteinMPNN \(Dauparas et al., 2022\) and AbMPNN \(Dreyer et al., 2023\). These baselines inverse-fold the native complex with every position fixed except CDR-H3. It is notable that they receive the backbone coordinates of the antibody-antigen complex, whereas MemIG observes the sequence alone.

组件消融分析限于 GLM-5.3-Flash 的结合优化任务中随机选取的三个簇 148、193、993。作者报告，删除标识符中的种系与区域字段，或移除上位性边，均降低通过率；但移除上位性边反而提高平均 improvement，说明该指标与满足约束的成功率可能分离。

> 原文证据（A25）：We conduct the following analyses on the in silico antibody binding optimization task with GLM-5.3-Flash on three randomly picked clusters \(148, 193, 993\).

> 原文证据（A26）：In detail, the indexable identifier drops the germline+region field which keeps property and mutation only. Next, the epistasis graph removes the edges, so that memory stores the information of each mutation without access to the joint effects. As shown in Table 1, we observe that every ablation degrades the pass rate, which shows that all components contribute to satisfying the constraints. In contrast, the ablated epistasis attain a higher improvement, since improvement is averaged over all designs regardless of whether they satisfy the constraint.

作者的记忆使用分析以每个起始抗体检索出的 insight 为固定参考集，统计所提议突变与该集合的重合比例，并按方向投票划分有益和有害采用。作者报告 93.1% 的提议已出现在记忆中，且主要匹配有益 insight，并将其解释为智能体理解了记忆中的效应方向。

> 原文证据（A27）：In detail, we take the insights that MemIG retrieves for each starting antibody as a fixed reference set, and compare MEMIG’s proposals with this reference set. The adoption measures the fraction of proposed mutations that appear anywhere in the reference set, while helpful and harmful adoption further split this fraction by whether the recorded effect of the matched insight points toward or against the objective based on their directional votes.

> 原文证据（A27）：We observe that 93.1% of the proposals by MemIG were present in the memory. These mutations were mostly from helpful insights, not from harmful insights, which shows that the agent reads and understands the recorded direction of an insight.

作者在种系保持不变的簇 148 和 993 中观察到 MemIG 随记忆版本更新而改善、无记忆 LLM 近乎持平，并据此将增益归因于累积记忆。该分析特意选择了早期 insight 可直接适用于后续样本的情形。

> 原文证据（A29）：We report clusters 148 and 993, whose germline remains constant across the starting complexes, so that the insights accumulated from earlier rollouts apply directly to later ones. We observe that MemIG improves over memory versions while the vanilla LLM stays near flat, so the gain comes from the accumulated memory rather than from the agent itself.

上位性分解需要额外 oracle 调用，其成本假设依赖 oracle 廉价且可对任意序列重复运行；因此，相同智能体轮次预算不能自动解释为相同 oracle 调用预算。

> 原文证据（A12）：Notably, this decomposition requires additional oracle calls, which is possible because property oracles are cheap and re-runnable on any sequence.

> 原文证据（A18）：For fair comparison, we provide all LLM-based baselines with the same tool access, prompt, maximum input and output tokens, and turn budget, which isolates the contribution of the memory.

作者明确指出，评估仅在计算 oracle 上进行，计算指标的提升不一定转化为实验测得的性质提升；额外上位性评估的成本模型也以 oracle 可自由重跑为前提。

> 原文证据（A33）：First, our evaluation is conducted in silico using computational property oracles. This bounds the cost model of the epistasis decomposition, which assumes oracles that can be re-run freely. Although these oracles provide a controlled testbed, improvements may not directly translate to experimentally measured properties.

作者承认，当前记忆只显式表示成对上位性，而多突变设计可能存在高阶交互，因此成对图不能保证完整描述多突变组合的作用。

> 原文证据（A33）：Second, MemIG currently represents mutation interactions through pairwise epistasis edges. Although each edge is estimated by evaluating the individual mutations and their pair, multi-mutation designs may exhibit higher-order interactions.

作者指出，自然语言整理仍受骨干模型能力限制：即使底层保存了定量记录，LLM 若不能忠实描述检索出的 insight，给智能体的指导仍可能误导。

> 原文证据（A33）：Next, the curation step of MemIG relies on the capability of the backbone model, as in prior work \(Zhang et al., 2026a; Suzgun et al., 2026\). If the model fails to describe a retrieved insight faithfully, the curated guidance may be misleading while the quantitative record mitigates this.

作者提出，记忆单元应由应用领域定义，实测量而非生成文本可以支持无需摘要重写的经验积累；但将 MemIG 推广到其他 oracle 引导优化问题，是以该领域能够提供合适标识符为条件的扩展主张，而非本文已完成的跨领域验证。

> 原文证据（A32）：Our findings suggest that the unit of memory should be defined by the domain it serves, and that grounding memory in measured quantities rather than generated text allows experience to accumulate without summarization. Although we instantiate MEMIG for antibody optimization, the framework can extend to other oracle-guided optimization problems when the domain provides a suitable identifier.

## 资料来源与阅读范围

- [MEMIG: Self-evolving Memory Construction for Antibody Optimization](https://arxiv.org/abs/2610.41245v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261207-0900/items/arxiv-3955a83954d8/original.md)。
