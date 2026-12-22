---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261221-0900
title: Discovering Effective Agent Memory Designs through Program Evolution
source_url: https://arxiv.org/abs/2611.17068v1
source_id: paper-7fd4f78b-edc4-49ff-801c-9185e5d07fc5
collection_original: collection/agent_memory/agent_memory-20261221-0900/items/arxiv-f7cc7ff83113/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-22T16:18:39.877642+00:00'
---

# Discovering Effective Agent Memory Designs through Program Evolution

作者提出 MAPE，用程序进化自动探索智能体的对话记忆设计：大模型反复修改完整记忆程序，再根据执行结果诊断和筛选，而不是只调提示词或检索参数。研究的核心价值是同时追问“怎样记得更准”和“计算应该花在哪里”。在两个问答基准上，作者发现，保留可检索的原始对话、按问题意图加工检索证据，是反复出现的有效设计；把服务成本纳入目标后，程序倾向于减少预先抽取记忆，改在提问时选择性处理。这些结论目前限于所测的对话问答负载。

## 论文要解决什么问题

作者要解决的不是单纯扩大记忆容量，而是避免人工预设架构限制搜索空间。既有自动优化方法往往只修改部分组件，或从成熟架构出发，并主要追求准确率；这不容易回答，哪些跨模块设计真正有用，以及准确率提升是否值得额外开销。另一个具体困难是，抽取事实可能遗漏原话中的细节，而检索到了证据也不代表回答模型能正确完成日期推算、计数等操作，因此必须分别研究证据获取与证据使用。

## 方法如何运作

MAPE 把记忆程序拆成构建、检索、组合和回答四阶段。输入是一段对话历史及其相关问题：构建阶段对每段历史执行一次，把保留内容及其索引写入持久状态；每次提问时，检索阶段从该状态读取证据，组合阶段再把问题和证据加工为回答上下文。这里的“组合”特指检索之后的证据处理，不是再做一次检索。进化可以联合修改前三阶段及辅助代码，但同一比较中的最终回答模型、提示词与评测协议固定，以隔离记忆设计的影响。

进化从极简种子开始，甚至可以是不存记忆的程序。提案智能体读取历代代码、成绩和诊断，选取父程序，提出修改及预期收益；候选程序先经过小规模运行检查，在限定预算内修错后，才进入固定搜索集评测。独立诊断智能体检查代码与执行轨迹，解释失败但不改动已评测程序。档案保留所有候选，包括暂时较差的方案，供后续重新利用。搜索结束后冻结入围程序，再用此前不可访问的评估集选优，并排除检索时穷举调用大模型处理全部历史等扩展性不佳的实现。

作者设置两种搜索目标：MAPE-A 只优化准确率，MAPE-P 同时考虑准确率和生命周期服务成本。后者保留帕累托前沿，即不存在另一个候选能在不增加成本的同时提高准确率，或在不降低准确率的同时减少成本。成本覆盖构建、检索、组合和回答中的大模型及嵌入 token 费用，先把构建费用分摊到对应问题，再按历史等权平均，换算为每千次查询美元。它不含搜索、裁判、本地计算和存储费用，也不衡量延迟，因此不能直接当作完整部署成本。

代表程序 MAPE-ALME 展示了记忆写入与读取如何协作。它在构建时用大模型把每个会话抽取成简短、独立的事实笔记，同时保留原始对话轮次，并为两者建立语义和词项索引。检索时融合两类排名，再按条目得分排列会话，返回会话笔记及最多五个高排名原始轮次。随后，“查询路由脚手架”（RQS）按问题意图选择处理流程：时间题先抽取时间信息再做日期运算，聚合题逐会话抽取项目后用程序计数。最后一次推敲调用生成草稿，连同证据交给固定回答模型。

## 结果与证据

作者在 LoCoMo 与 LongMemEval-S 上各划分 20% 搜索集、80% 评估集；前者按对话划分，后者按问题及其历史划分。对照包括直接提供全部历史的 Full Context、按嵌入相似度检索消息的 RAG，以及 Mem0、A-Mem、LightMem、SimpleMem、Zep 五种人工设计系统。LoCoMo 使用 GPT-4.1 mini 和 Qwen3-30B-A3B-Instruct-2507，LongMemEval 使用后者；嵌入模型统一为 text-embedding-3-small，GPT-5 mini 按基准规则判定答案正确性。报告准确率按全部问题汇总，而搜索目标先在各历史内平均、再对历史等权平均，两者口径不同。

主要结果显示，兼顾成本会牺牲部分准确率，但可明显降低服务费用。LoCoMo 使用 GPT-4.1 mini 时，准确率优先和联合目标程序分别达到 87.94% 与 85.18%，每千次查询费用分别为 7.21 与 2.03 美元；前者在所有题型上超过所测基线。LongMemEval 使用 Qwen 时，两者分别达到 77.00% 与 72.25%，费用为 52.84 与 5.76 美元；最强基线 RAG 为 66.00%、2.62 美元。因此，这里支持的是更高准确率及两种进化目标之间的成本权衡，并非进化程序总比 RAG 便宜。

跨模型迁移既显示收益，也暴露了具体失败方式。LoCoMo 程序不再进化、直接换成 Qwen 后，联合目标程序达到 81.33%，比 SimpleMem 高 12.01 个百分点，服务成本约为其 35%。但准确率优先程序只达到 78.58%，两者排名反转：它的时间题准确率从 79.84% 降到 43.80%，联合目标程序仍有 70.93%。作者认为，后者事先把相对时间转换成绝对日期，而前者留给最终模型判断，可能解释了部分迁移差异；这不是对该原因的独立因果验证。

跨基准迁移并非双向全面领先。作者在 Qwen 下、不追加进化地将 LoCoMo 两个程序转到 LongMemEval，得到 65.50% 和 64.25%，超过五个人工记忆系统，但仍低于 RAG 的 66.00%。反向迁移时，LongMemEval 两个程序在 LoCoMo 上达到 75.90% 和 74.67%，超过对应表中的全部基线。这支持设计具有一定可迁移性，却不足以证明其跨任务优势稳定成立。

消融实验分别检验了“保留原话”和“加工证据”的作用。在 Qwen 下，作者仅从回答上下文移除 MAPE-ALME 检索到的原始轮次，仍保留索引中的原文及其他流程，LoCoMo、LongMemEval 准确率分别下降 12.17、6.50 个百分点；后者单会话助手题下降最大，为 20 个百分点。保持已记录的检索结果和回答设置不变、绕过 RQS，则分别下降 4.44、6.25 个百分点，时间题损失最大。前一实验支持原话能补足笔记遗漏，后一实验支持检索后处理有额外价值。

模块移植说明，RQS 的价值不完全依赖原进化程序。作者通过固定输入适配器，把它接到五个人工记忆系统上，在 LongMemEval、Qwen 的配对评测中，全部系统准确率提高 2.75—9.25 个百分点。Mem0 提升最小，为 2.75 个百分点；作者的错误分析认为，其主要问题是缺失检索信息，而 RQS 更擅长处理“证据已有、模型却不会正确使用”的情况。因此，组合模块不能替代完整证据的检索。

计算分配的差异解释了成本目标为何会改变架构。作者报告，准确率优先的 LongMemEval 程序在构建时抽取笔记，约占服务费用的 92%；联合目标程序则直接用 BM25 词项检索，不做构建期模型调用。两个基准的联合目标程序，相比各自准确率优先版本分别少用 90% 和 40% 的服务调用。LongMemEval 每段历史只对应一个问题，构建费用无法多次分摊，因而更有利于延后计算。搜索轨迹也出现准确率优先方案不断增加操作、联合目标方案保留更多低成本分支的差别，但这是所观察运行中的现象。

## 适用边界与注意事项

作者明确把结论限定在两个对话问答基准，细致组件分析集中于一个代表程序；经验记忆和开放式智能体是否受益仍待验证。进化轨迹可能随运行变化，程序筛选和设计解释也包含经验判断。评估集虽然不参与进化，却同时用于最终选型和报告成绩，并非另有独立测试集。当前提供的正文把划分细节、搜索预算及部分实验协议放在附录，因此本解读没有据此补写具体样本数或搜索开销，也不把服务 token 费用的节省解释为整体系统成本或延迟的下降。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：We introduce MAPE, a framework that evolves whole memory programs from minimal seeds through a standardized lifecycle interface and an iterative diagnosis–proposal loop.

> A40（该引文获审阅确认）：Under the evaluated workloads, incorporating serving cost into the search objective favors selective query-time processing over LLM-based memory construction, while retaining competitive accuracy.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：These approaches often constrain the search space to selected components or start from established memory architectures, and primarily emphasize accuracy.

> A6（该引文获审阅确认）：Retaining raw evidence helps preserve details omitted from extracted memories, while error attribution across human-designed systems identifies incomplete retrieved information as a major bottleneck.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A9（该引文获审阅确认）：Memory construction is performed once for each history, followed by retrieval, composition, and answering for each associated query.

> A10（该引文获审阅确认）：This state comprises retained content and the data structures used to organize and index it.

> A14（该引文获审阅确认）：Within each evaluation setting, the answering model, prompt, and evaluation protocol are held constant, enabling comparisons among the discovered memory designs under shared evaluation conditions.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A19（该引文获审阅确认）：All evaluated candidates are retained, including dominated designs, allowing later proposals to revisit earlier implementations rather than extend only the current best program.

> A21（该引文获审阅确认）：The shortlisted programs are frozen and evaluated on a larger evaluation set that remains inaccessible during evolution.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A18（该引文获审阅确认）：Its Pareto frontier contains programs for which no other evaluated candidate achieves at least equal accuracy and no greater cost, with a strict improvement in at least one objective \(Deb et al., 2002\).

> A17（该引文获审阅确认）：This metric includes LLM and embedding calls but excludes judge and search-agent calls, local computation, and storage. It does not measure latency.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A27（该引文获审阅确认）：Retrieve combines dense and sparse rankings through reciprocal rank fusion \(RRF\) and returns relevant notes and raw conversational evidence.

> A32（该引文获审阅确认）：At retrieval time, item-level scores are aggregated to rank sessions, and the system returns session-level note bundles alongside up to five highest-ranked raw conversation rounds.

> A33（该引文获审阅确认）：A final deliberation call applies intent-specific instructions to produce a draft answer, which is passed alongside the evidence to the fixed QA model for final answer generation.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A24（该引文获审阅确认）：We evaluate on LoCoMo \(Maharana et al., 2024\) and LongMemEval-S \(Wu et al., 2025\), using fixed 20% search and 80% evaluation partitions.

> A25（该引文获审阅确认）：We also evaluate five human-designed memory systems: Mem0 \(Chhikara et al., 2025\), A-Mem \(Xu et al., 2025\), LightMem \(Fang et al., 2025\), SimpleMem \(Liu et al., 2026a\), and Zep \(Rasmussen et al., 2025\).

> A26（该引文获审阅确认）：GPT-5 mini evaluates answer correctness using benchmark-specific rubrics \(Zheng et al., 2023\).

> A16（该引文获审阅确认）：For the search objective, we first average correctness judgments within each history and then take an unweighted mean across histories

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A21（该引文获审阅确认）：MAPE-ALCM 83.68 65.06 94.91 79.84 87.94 7.21 MAPE-PLCM 79.49 59.03 91.47 79.84 85.18 2.03

> A23（该引文获审阅确认）：MAPE-ALME 80.19 58.49 88.89 89.29 93.33 54.17 77.00 52.84

> A23（该引文获审阅确认）：MAPE-PLME 70.75 57.55 84.13 85.71 91.11 45.83 72.25 5.76

> A22（该引文获审阅确认）：RAG 43.40 53.77 85.71 94.64 97.78 41.67 66.00 2.62

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A28（该引文获审阅确认）：Under this backbone, MAPE-PLCM achieves 81.33% accuracy, an absolute gain of 12.01% over SimpleMem at 35% of its serving cost.

> A28（该引文获审阅确认）：MAPE-ALCM leaves the final date-resolution step to the QA model, while MAPE-PLCM explicitly converts relative time expressions into absolute dates before answering, which may help preserve temporal accuracy across backbones.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A29（该引文获审阅确认）：MAPE-ALCM and MAPE-PLCM achieve 65.50% and 64.25% accuracy on LongMemEval, respectively.

> A29（该引文获审阅确认）：Both transferred programs outperform the five evaluated memory systems, while RAG achieves 66.00% accuracy.

> A29（该引文获审阅确认）：MAPE-ALME and MAPE-PLME achieve 75.90% and 74.67% accuracy on LoCoMo, respectively, exceeding all baselines in Table 7.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A33（该引文获审阅确认）：We remove the retrieved raw rounds from the answer context while retaining them in the index and leaving the remaining pipeline unchanged.

> A33（该引文获审阅确认）：This reduces accuracy by an absolute 12.17% on LoCoMo and 6.50% on LongMemEval, as shown in Table 3.

> A34（该引文获审阅确认）：Removing RQS from MAPE-ALME reduces accuracy by an absolute 4.44% on LoCoMo and 6.25% on LongMemEval, with the largest declines on temporal questions

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A35（该引文获审阅确认）：Across the five systems, RQS yields absolute accuracy gains of 2.75–9.25% on LongMemEval under the paired evaluation protocol, as shown in Figure 3.

> A35（该引文获审阅确认）：Our error analysis suggests that its failures are dominated by missing retrieved information, whereas RQS primarily addresses cases in which sufficient evidence is available but the QA model fails to identify or use it effectively.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A31（该引文获审阅确认）：MAPE-ALME extracts atomic notes from each session at build time, which accounts for about 92% of its serving cost.

> A31（该引文获审阅确认）：These designs use 90% and 40% fewer serving calls than their counterparts on LongMemEval and LoCoMo, respectively.

> A31（该引文获审阅确认）：each history serves a single query, so memory construction costs cannot be shared across multiple queries.

> A30（该引文获审阅确认）：The illustrated joint accuracy–cost trajectory maintains lower serving costs and exhibits a more branched lineage

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A41（该引文获审阅确认）：Our findings concern conversational memory on two QA benchmarks, with detailed component analysis centered on one representative program.

> A41（该引文获审阅确认）：Evolutionary trajectories and resulting programs can vary across runs, and program selection and design interpretation involve empirical judgment.

> A24（该引文获审阅确认）：The evaluation partition is used afterward for program selection and performance reporting.

> A20（该引文获审阅确认）：Appendix B.1 provides the initialization, search budgets, and execution settings.

> A41（该引文获审阅确认）：Our cost comparisons cover serving token charges for LLM and embedding calls, excluding search expenses, local computation, and latency.

</details>

## 资料来源与阅读范围

- [Discovering Effective Agent Memory Designs through Program Evolution](https://arxiv.org/abs/2611.17068v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261221-0900/items/arxiv-f7cc7ff83113/original.md)。
