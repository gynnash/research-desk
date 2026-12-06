---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261130-0900
title: Adaptive Memory Index Evolution for Agents
source_url: https://arxiv.org/abs/2610.34977v1
source_id: paper-af802955-526f-4cff-82e9-742916d0111d
collection_original: collection/agent_memory/agent_memory-20261130-0900/items/arxiv-4833d8616c65/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T09:53:10.129967+00:00'
---

# Adaptive Memory Index Evolution for Agents

作者将 Memory Index Evolution 定义为独立于存储内容的持久访问状态适应：固定内容是本文用于隔离效应的实验干预，并不排斥将索引演化与内容演化结合。

> 原文证据（A8）：G learns what to retain; F learns how retained experience should remain reachable. We isolate the latter as a separate update process learned from retrieval observations. Holding content fixed defines the controlled intervention here; it does not preclude combining index and content evolution.

作者强调，该方法的适应目标是查询之间持续携带的状态，而不是扩大上下文预算或替换单次查询的排序器；即使存储内容相同，不同查询流也可能需要不同访问状态。

> 原文证据（A5）：Two agents with identical stores can encounter different query streams and benefit from different access states. A finite retrieval context makes selection consequential \(Liu et al., 2024\), but the adaptation target is the state carried between queries, rather than a new context budget or a replacement query-time ranker.

AMIE 的策略观察当前查询及宿主原生有序反馈列表中的记忆文本，而非仅观察 AMIE 重排后的回答上下文；策略输入排除未来查询和参考答案。

> 原文证据（A12）：The policy therefore observes q\_\{t\} and the host’s ordered native feedback list \\mathcal\{B\}\_\{t\} . This list is distinct from the answer context \\mathcal\{S\}\_\{t\} , which AMIE re-ranks using existing state. The observation \\mathcal\{O\}\_\{t\} contains the query and feedback memories’ text; future queries and reference answers are excluded.

策略联合编码查询和有序反馈记忆，为每条已呈现记忆预测抑制概率；二元决策映射到稳定记忆 ID，整组动作掩码通过一次前向计算输出，不逐条生成文字判断。

> 原文证据（A13）：The policy jointly encodes the query and ordered feedback memories to predict a suppression probability p\_\{\\theta,i\}\(\\mathcal\{O\}\_\{t\}\) for each surfaced entry. Its binary decisions map back to stable memory IDs, so a query-conditioned judgment becomes an update to a persistent object. The complete mask is emitted in one pass, without per-entry textual judgments; the backbone, prediction head, and fitting configuration are in Appendix A.5.

AMIE 使用教师生成的 keep/suppress 掩码训练学生策略，教师对未来用途不确定时偏向 keep，训练目标为类别平衡的二元交叉熵；部署时策略参数固定，在线适应发生在持久索引状态中。

> 原文证据（A14）：A teacher labels feedback memories as keep or suppress, favouring keep when uncertain about future usefulness \(Figure A.2\). On an offline collection \\mathcal\{D\} of observations and teacher masks, we fit the student with class-balanced binary cross-entropy:

> 原文证据（A14）：At deployment, \\theta is fixed: adaptation occurs in the persistent index state.

动作 1 增加该记忆的抑制状态，动作 0 仅保持现状。因此 keep 不会撤销既有惩罚，也不保证该记忆的相对排名不变。

> 原文证据（A12）：An action of one increments a memory’s suppression state; zero preserves its current state. A keep action avoids additional suppression; it does not remove an accumulated penalty or prevent changes in relative rank.

AMIE 按记忆身份累积被选中的抑制动作，将计数 n 转为有界状态 u=n/\(n+κ\)，κ\>0；κ 决定达到半饱和所需的被选事件数，重复动作增强惩罚，但饱和限制其幅度。

> 原文证据（A16）：Counts are converted to bounded suppression state, u\_\{i,t\}=g\(n\_\{i,t\}\)=\\frac\{n\_\{i,t\}\}\{n\_\{i,t\}+\\kappa\},\\qquad\\kappa\>0, \(10\) where \\kappa sets the number of selected events needed for half-saturation. Repeated decisions strengthen the penalty, while saturation bounds it.

抑制状态表示累计动作，而非记忆无关性的概率；即使记忆暂时离开反馈列表，状态仍然保留，使过去的竞争影响其下一次检索。

> 原文证据（A16）：The state summarises accumulated actions, not a probability of irrelevance. It persists when a memory leaves the feedback list, allowing past competition to influence its next retrieval without re-observing the original query.

AMIE 将宿主分数单调映射并按查询正向缩放至 \[0,1\] 后，以 s=σ̂\(1−λₚu\) 进行乘法降权，λₚ∈\[0,1\] 控制最大降分幅度。

> 原文证据（A17）：After a host-specific monotone affinity mapping and positive query-wise scaling to \\hat\{\\sigma\}\(q,i\)\\in\[0,1\] , AMIE uses s\_\{t\}\(q,i\)=\\hat\{\\sigma\}\(q,i\)\\big\(1-\\lambda\_\{p\}u\_\{i,t\}\\big\),\\qquad\\lambda\_\{p\}\\in\[0,1\]. \(11\) The strength \\lambda\_\{p\} bounds the score reduction.

每次查询先读取旧状态并封定回答上下文，再提交从原生反馈得到的动作；新状态只影响后续查询，不能把本次动作的效果计入产生该动作的当前回答。

> 原文证据（A19）：For query t , the wrapper reads \\mathbf\{u\}\_\{t\} and seals the answer context \\mathcal\{S\}\_\{t\} before committing the mask derived from native feedback \\mathcal\{B\}\_\{t\} . Only later queries use \\mathbf\{u\}\_\{t+1\} , so an action’s effect is carried forward rather than credited to the answer that elicited it.

AMIE 的可达范围受宿主候选池限制：候选池深度、反馈深度和回答深度分别控制可达范围、观察信号和上下文；池外记忆不能进入回答上下文，扩大候选池可能增加检索工作量。

> 原文证据（A19）：Candidate-pool depth, feedback depth, and answer depth therefore control reach, observation, and context respectively; only in-pool memories can enter the answer context, and acquiring an expanded pool can incur additional retrieval work.

对照策略中，frozen 使用同一骨干模型按掩码指令直接预测，不做任务专用拟合；count 对每条原生反馈记忆都执行抑制更新，无需模型调用。两者与训练策略共享状态转移和宿主包装层，用于隔离学习式选择的增益。

> 原文证据（A15）：The frozen selector prompts the same backbone with the mask instruction, without task-specific fitting. The count selector sets a\_\{i,t\}=1 for every native feedback entry, using repeated exposure as a proxy for interference with no model calls. These alternatives share the trained policy’s state transition and host wrapper, isolating what learned selectivity adds \(Section 4.4\).

实验覆盖 LoCoMo 长期对话记忆、GroupMem 跨频道群组记忆和 MemBench 个人记忆；LoCoMo 使用 F1，其余使用准确率。

> 原文证据（A20）：LoCoMo tests long-horizon conversational memory, GroupMem tests group memory across channels, and MemBench tests personal memory \(Maharana et al., 2024; Yang et al., 2026b; Tan et al., 2025\). We report F1 on LoCoMo and accuracy otherwise; retrieval units and evidence mappings are defined in Appendix A.2, and dataset scopes in Table A.1.

宿主包括 BM25、已发布的 Mem0、MemoryOS、A-MEM 和 Memory-R2，覆盖词法、稠密、分层和链接式检索接口；所有宿主共用 Qwen3-32B 作为生成器。策略在 LoCoMo 上拟合或选择，并在 GroupMem、MemBench 评测前固定。

> 原文证据（A21）：We evaluate BM25 and released Mem0, MemoryOS, A-MEM, and Memory-R2 systems, covering lexical, dense, tiered, and linked retrieval interfaces. Table A.2 specifies native interfaces and AMIE attachment points. All hosts share the same generator backbone: Qwen3-32B.

> 原文证据（A22）：Policies were fitted or selected on LoCoMo and fixed before GroupMem and MemBench evaluation \(Appendix A.5\).

AMIE 开关对比被配置为共享存储内容、候选池、查询顺序、上下文策略、冻结的回答模型及评分方法，并且每次状态更新均发生在上下文封定后。

> 原文证据（A23）：On/off comparisons are configured to share content, candidate pools, query order, context policy, the frozen answerer, and grading; each AMIE update follows context sealing.

作者报告，训练版 AMIE 在五种宿主、三个基准构成的全部 15 个下游比较中提高 F1 或准确率，绝对提升为 0.70–3.37 个百分点，相对提升最高为 25%；在全部 10 个有检索测量的比较中也提高了检索指标。

> 原文证据（A2）：Across five retrieval-based hosts and three benchmarks, trained AMIE improves downstream F1 or accuracy in all 15 comparisons, by 0.70–3.37 percentage points \(up to 25% relative\), and improves retrieval in all 10 comparisons.

结果的统计证据并不覆盖所有宿主：作者仅报告对齐的 LoCoMo Mem0 和 MemoryOS 逐题记录具有正向配对区间，其余宿主比较为点估计；检索与下游收益同时改善的结论也只针对聚合指标，不是逐题中介效应证据。

> 原文证据（A27）：Aligned LoCoMo Mem0 and MemoryOS records also yield positive paired intervals; the other host comparisons are point estimates \(Appendix B\).

> 原文证据（A28）：The agreement concerns aggregate metrics, not question-level mediation.

在 LoCoMo BM25 回放中，count 提高了策略从未观察到的标准证据的召回率。作者据此解释，相对访问改善可以来自压低既往观察到的竞争项，而不必直接观察或提升目标；但目标本身被暴露后也可能遭受抑制。

> 原文证据（A30）：Counting improves recall for unexposed gold evidence in the LoCoMo BM25 replay, while label-informed competitor injection independently demonstrates the relative-access mechanism in Proposition 1 \(Figure C.2, Figure D.1a\). The target need not be observed or promoted: previously observed competitors can be demoted around it, whereas exposure of the target itself introduces suppression risk \(Appendix D.1, Appendix D.3\).

作者报告，在平均分数变化幅度匹配时，打乱记忆惩罚的对应关系或反转惩罚方向，会消除 BM25 count 的优势；这支持收益依赖具体记忆与状态的匹配，而非仅依赖总体分数扰动。

> 原文证据（A31）：Permuting penalties or reversing their direction removes the BM25 count advantage at matched mean score movement \(Figure 3c\).

作者报告，count 在 LoCoMo BM25 和 MemoryOS 上无需模型调用即可接近 frozen 的 F1；BM25 观察消融中，抑制率与检索增益的相关系数为 0.79，但观察方案之间的差异小于方案内部的随机种子差异。

> 原文证据（A33）：Count approaches frozen-policy F1 on LoCoMo BM25 and MemoryOS without model calls \(Table 2\). In the BM25 observation ablation, suppression rate tracks substantial variation in retrieval gain \( r=0.79 \), while differences between observation regimes are smaller than within-regime seed variation \(Table E.1, Appendix E\).

选择性抑制并非在所有设置中都可省略：GroupMem 的 MemoryOS 上，训练策略比 count 高 3.61 个百分点，而 count 降低了下游效用。不过作者没有测量 GroupMem 的证据复现情况，因此不能将这一宿主差异归因于反复有用记忆受到抑制。

> 原文证据（A34）：At host level, trained selection exceeds count by 3.61 points on GroupMem MemoryOS, where count loses utility \(Table 2\). This demonstrates the practical value of selection; GroupMem recurrence was not measured, so the replay does not identify the cause of that host’s difference.

作者报告，BM25 count 的最大收益出现在反复竞争项与候选池内尚未返回的证据并存时；这些使用标签辅助划分的回放诊断，不是可直接在线部署的无标签选择规则。

> 原文证据（A37）：The largest BM25 count gain occurs when recurring competitors coexist with missing evidence still inside the candidate pool \(Figure 3b\). The label-assisted strata in Appendix D.4 distinguish this opportunity from already-satisfied retrieval or out-of-pool evidence; occupancy alone correlates differently with gain on BM25 and MemoryOS \(Appendix C\). These are replay diagnostics, not an unlabelled online selection rule.

候选池覆盖率限制了 AMIE 的收益，而且被重新纳入上下文的记忆也可能挤出有用证据，因此压低竞争项并不保证净收益。

> 原文证据（A32）：The gains arise by moving existing candidates into the returned context: the largest count gains occur where missing evidence remains reachable inside the pool \(Figure 3b\). Candidate coverage therefore bounds this mechanism, and an admitted memory can displace useful evidence; label-assisted headroom and oracle interventions quantify these opportunities and trade-offs \(Appendix D.4, Appendix D.5\).

将同一批对话重建为更粗的检索单元后，作者观察到证据纯度下降，count 优势趋近于零；会话级结果区间跨越零，因此这表明有用与无用内容难以分离是一项风险，而不是证明所有系统都必须细粒度存储。

> 原文证据（A38）：Re-indexing the same conversations into progressively coarser units lowers evidence purity and reduces the count advantage toward zero \(Table D.7\). The session-level interval spans zero, identifying separability as a risk factor rather than a universal requirement for fine-grained storage \(Appendix D.7\).

在两种宿主的 count 回放中，适当半衰期的渐进衰减比无限累积获得更高召回率，而反复重置会丢失有用状态；但衰减只是诊断变体，并未用于主表策略。

> 原文证据（A39）：In the count replays, gradual decay improves recall over unlimited accumulation at suitable half-lives on both hosts, while repeated resets discard useful state \(Figure C.1b,c\). These controls suggest preserving a useful history while limiting its long-term suppression cost; decay is a diagnostic variant, not a component of the main-table policies \(Appendix C\).

Mem0 运行日志中，学生策略每个观察输出一个掩码，记录到的策略耗时中位数约为 87 毫秒；frozen API 策略在这些日志中更慢，但服务配置不同，且计时不含答案生成，不能将其视为严格同条件的端到端延迟比较。

> 原文证据（A35）：The student emits one mask per observation, with a median recorded policy time of about 87 ms in the Mem0 runs \(Table G.1\). The frozen API policy takes longer in those logs, while count makes no model calls; serving setups differ and timings exclude answer generation \(Appendix G\).

作者并不声称首次提出持久访问适应：文中明确列出 MemoryBank 的召回依赖强度、Generative Agents 的访问近期性及 ExpGraph 的持久节点效用作为先例；AMIE 的定位是把索引更新隔离为可独立控制评测的插件层。

> 原文证据（A41）：Persistent access adaptation also predates AMIE: MemoryBank updates recall-dependent strength, Generative Agents maintains access recency, and ExpGraph learns persistent node utilities within an evolving graph \(Zhong et al., 2024; Park et al., 2023; Feng et al., 2026\).

> 原文证据（A41）：AMIE isolates index updates for separately controlled plug-in evaluation.

## 资料来源与阅读范围

- [Adaptive Memory Index Evolution for Agents](https://arxiv.org/abs/2610.34977v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-4833d8616c65/original.md)。
