---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261224-2231-51605248584
title: 'MemFolder: Structure-Guided Memory Folding for Efficient Agent Memory Management'
source_url: https://arxiv.org/abs/2611.26427v1
source_id: paper-40c249b6-b33a-46b4-bda4-db40f81cca13
collection_original: collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-24T14:50:56.650595+00:00'
---

# MemFolder: Structure-Guided Memory Folding for Efficient Agent Memory Management

作者提出 MemFolder，用于压缩长期智能体在多轮、跨会话交互中积累的外部文本记忆。它分两步处理成本：RecordFolder 把相关记录合并为更少的检索单元，ContextFolder 再缩短每个单元的文本，并检查重要事实能否读出。作者报告，在 Mem0 上减少一半记录后，三个文本基准的平均准确率仍保留原来的 99.0%。这一结果针对已构建记忆库的压缩，不代表所有记忆系统或持续在线更新场景都能达到同样效果。

## 论文要解决什么问题

作者要解决的是“记录更少，却未必读得更少”的问题。记录数量增加会扩大索引和检索空间，取回文本变长则会增加模型处理上下文的计算。直接删除可能丢失证据，合并又可能产生更长的单元：在 LoCoMo 上保留一半记录时，MemForest 和 ToMe 的平均单元长度分别达到原来的 2.12 倍和 2.48 倍。因此，即使每次仍取相同数量的最相关单元，输入模型的总文本也可能增加。

## 方法如何运作

MemFolder 是现有记忆系统的后处理层，而不是新的记忆写入架构。原系统先从交互中抽取候选事实并更新持久记录；MemFolder 接收某一时刻的记录库，将 N 条记录变成目标数量 K 个文本单元。压缩结果重新计算向量表示，供后续查询检索，再交给智能体生成回答。它改变的是持久证据的组织和表达，而不只是临时缩短某次提问的提示词；同一批压缩记录可以被多次查询复用。

RecordFolder 先统一实体指代，再挑选代表不同内容的“锚点”，即各组的代表记录。模型在会话内结合上下文识别人名、活动和主题，并按会话时间维护标签登记表，以复用旧名称、区分同名对象；残余标签变体再按向量相似度合并。首个锚点兼顾局部密度与相对分离程度，后续锚点则优先覆盖已有锚点未充分代表的内容，直到选满 K 个；其余记录先归到最近的锚点。

RecordFolder 随后利用实体和时间修正纯语义分组。它将文本向量相似度与共享实体信号结合，降低常见实体的权重，强调较少出现的共同对象。对每条非锚点记录，只考虑有限窗口中的较早记录，且候选关联必须强于它与初始锚点的相似度。匈牙利匹配负责选择总收益较高的连接，并限制每条记录至多一个前驱和后继，形成不分叉的时间链；整条链一起分组，最后由模型按时间顺序合并，并用时间戳解析相对日期。

ContextFolder 复用分组，但读取各组的原始记录，而非只能继续压缩合并摘要。规划器将内容拆成原子事实，为每项生成核查问题和预期答案，再标记重要程度以及能否从其他信息推得；下游测试题和答案不参与。压缩器按原始文本长度的目标比例分配预算，用统一符号表示日期、状态变化、属性、否定和不确定性。不可推得的高重要性事实始终必保，中等重要事实是否必保则取决于目标保留比例。

事实核查通过“盲读”完成：回答模型只看编码、符号说明和问题，不看原始记录或预期答案；另一评判调用再检查回答，名称、日期和数字要求精确。流程最多进行三轮，根据遗漏事实和文本长度反馈改写，优先选能恢复全部必保事实的最短候选，否则按加权恢复率选择。这里并非无损压缩：若选定编码没有缩短原文，系统可能改用遗漏必保事实但更短的候选；没有更短候选才退回原始文本。

## 结果与证据

作者在 LoCoMo、PersonaMem、LongMemEval 三个文本基准，以及 M3-Bench 的 web 和 robot 两个多模态子集上评测。每种框架内，各方法从相同原始记忆库出发；记录压缩对照包括随机剪枝、KMeans、DART、随机合并、ToMe 和 MemForest，上下文压缩对照为 LLMLingua-2 与 BabelTele。实验使用两张 80GB A100，记忆节点合并使用 gpt-4o-mini，结果取三次运行平均。原文给出的未压缩规模包括 LoCoMo 全部十个样本的 6,817 条记录，以及 LongMemEval 的 310,120 条记录。

Mem0 上的主要优势是减少记录时较好地保住了问答准确率，而非全面提高原始能力。减少 50% 记录后，RecordFolder 的三基准平均准确率为 60.5%，未压缩为 61.1%；其 99.0% 保留率比 MemForest 的 97.1% 高 1.9 个百分点。减少 70% 时，两者保留率分别为 96.6% 和 93.3%。在 LongMemEval 上，减少一半记录后的准确率为 55.0%，高于 MemForest 的 51.8% 和 ToMe 的 50.8%；但这些是作者报告的运行均值，不能当作独立复现或显著性结论。

迁移到其他框架后，收益幅度发生变化。MemOS 在减少 50% 和 70% 记录时，平均性能保留率分别为 91.0% 和 84.8%，明显低于 Mem0 对应结果。M3-Agent 的 robot、web 两子集平均准确率则从 39.1% 升到 39.6% 和 40.1%。多模态结果也不是每个子集都领先：减少一半记录时，RecordFolder 在 robot 上为 31.0%，低于 MemForest 的 31.6%，但 web 上为 48.2%，高于其 46.5%。因此，平均优势不应解释成所有任务都改善。

ContextFolder 进一步缩短文本，但准确率仍有代价。RecordFolder 减少一半记录后，它将 LoCoMo、LongMemEval 的每条记录长度再缩短 40.3% 和 37.9%，分别得到 56.6%、51.8% 准确率及 12.31、13.40 token/条。LongMemEval 上，BabelTele 为 45.8% 和 17.2 token/条，说明这一设置下 ContextFolder 同时更短、更准。robot 子集则体现不同取舍：ContextFolder 与 LLMLingua-2 同为 29.47% 准确率，长度为 20.9 对 31.7 token/条；BabelTele 更准，达到 32.13%，但需 30.2 token/条。

消融支持“语义分组为主，实体、时间和核查辅助”的判断。在 LoCoMo 与 LongMemEval、减少一半记录的设置下，完整 RecordFolder 平均准确率为 57.2%；去掉向量余弦相似度下降 3.4 个百分点，去掉实体信号或时间链分别下降 1.1 和 0.6 点。固定锚点后，合并比仅剪枝高 6.1 点。ContextFolder 去掉规划器后，准确率降低且文本变长；去掉验证器虽略省 token，却使两个基准准确率分别下降 1.9 和 1.4 点，表明检查机制有收益，但并非免费。

作者直接测得的效率收益主要是检索延迟下降。五种设置中，保留一半记录带来 1.41—1.86 倍平均加速，保留 30% 带来 1.88—5.34 倍。PersonaMem 平均延迟从 1,900 降到 538 毫秒；LongMemEval 的第 95 百分位尾部延迟从 97.5 降到 15.5 毫秒。多模态设置的尾部收益较小，作者认为还有其他处理成本。这些测量不能直接换算成整个智能体的响应加速，也没有把压缩阶段多次模型调用的成本计算在内。

## 适用边界与注意事项

从所给正文看，MemFolder 更适合被理解为可复用的、有损记忆压缩方案，而不是事实完整性的保证。核查问题本身由模型从原文抽取，遗漏的事实未必会进入验证；作者也将盲检称为失败检测启发式，且选择规则允许牺牲必保事实来避免文本膨胀。持续新增记忆时如何增量重分组、处理冲突和遗忘，以及压缩调用成本多久能由后续查询节省抵消，正文尚不足以回答。本次材料覆盖抽取正文，但不含附录，也未独立核验图像和公式渲染，因此附录中的参数、提示词与可靠性案例仍待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：We introduce MemFolder, a structure-guided memory folding framework that sequentially reduces record count and context length.

> A3（该引文获审阅确认）：Notably, on Mem0, RecordFolder retains 99.0% of the original average performance across the three text-based benchmarks with 50% fewer records, exceeding the strongest baseline by 1.9 percentage points in performance retention.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A5（该引文获审阅确认）：On LoCoMo \(Maharana et al., 2024\), when 50% of records are retained, units produced by MemForest and ToMe \(Bolya et al., 2023\) average 2.12\\times and 2.48\\times the original record length, respectively.

> A5（该引文获审阅确认）：With a fixed top- k retrieval budget, fewer units can still yield a longer context.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A9（该引文获审阅确认）：Rather than introducing another memory architecture, MemFolder compresses these records within existing systems while preserving text for retrieval and generation.

> A9（该引文获审阅确认）：We study post-construction compression before retrieval, so compressed records can be reused across queries.

> A18（该引文获审阅确认）：Singleton records remain unchanged, and we embed all resulting units for downstream retrieval and later query answering.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A15（该引文获审阅确认）：Within each session, we process records together to resolve references in context, then process sessions chronologically while carrying earlier labels forward in a registry.

> A17（该引文获审阅确认）：The novelty term favors candidates farther from existing anchors, encouraging complementary coverage.

> A17（该引文获审阅确认）：Nearest-anchor assignment yields the initial partition \\pi\_\{0\} , with a\_\{0\}\(i\) denoting the anchor of m\_\{i\} .

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A17（该引文获审阅确认）：The affinity upweights rare shared entities and equals cosine similarity when \\mu\_\{ij\}=0 .

> A18（该引文获审阅确认）：Hungarian matching maximizes total gain between predecessor and successor copies, allowing each record at most one incoming and one outgoing edge.

> A18（该引文获审阅确认）：An LLM consolidates each multi-record group in one call, reading members chronologically and resolving relative dates from their timestamps.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A20（该引文获审阅确认）：These records are the planner’s only source; downstream test queries and answers do not enter the process.

> A21（该引文获审阅确认）：Non-inferable high-importance facts are always required.

> A21（该引文获审阅确认）：The encoding uses @YYYY-MM-DD for event dates, A -\> B for state changes, and E: x for attributes.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A19（该引文获审阅确认）：a blind verifier that tests recovery over up to three rounds.

> A21（该引文获审阅确认）：A blind reader receives the encoding, grammar legend, and verification questions, but not the source records or expected answers.

> A22（该引文获审阅确认）：If the selected encoding is no shorter than S\_\{G\} , we use the shortest candidate below S\_\{G\} , even if it misses required facts.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A23（该引文获审阅确认）：For each benchmark and memory framework, all methods start from the same store constructed from the original interaction histories.

> A23（该引文获审阅确认）：All experimental results are averaged over three runs.

> A4（该引文获审阅确认）：Our uncompressed stores contain 6,817 records totaling 61,273 tokens across all ten LoCoMo samples \(Maharana et al., 2024\), and 310,120 records totaling 3.7M tokens across LongMemEval \(Wu et al., 2025\).

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A24（该引文获审阅确认）：67.9 61.1 100.0

> A25（该引文获审阅确认）：67.2 60.5 99.0

> A26（该引文获审阅确认）：At 70%, these values are 96.6% and 93.3%, respectively.

> A26（该引文获审阅确认）：At 50% reduction, RecordFolder scores 55.0 on LongMemEval, versus 51.8 for MemForest and 50.8 for ToMe.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A30（该引文获审阅确认）：On MemOS, it retains 91.0% and 84.8% of original performance with 50% and 70% fewer records.

> A30（该引文获审阅确认）：On M3-Agent, mean accuracy across the robot and web subsets rises from 39.1 without compression to 39.6 and 40.1 at these reduction ratios.

> A29（该引文获审阅确认）：31.6 42.6 23.9 43.4 57.1 51.5 46.5

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A27（该引文获审阅确认）：After RecordFolder halves the record count, ContextFolder further reduces tokens per record by 40.3% and 37.9% on the two benchmarks, respectively.

> A32（该引文获审阅确认）：The full model achieves 56.6 and 51.8 accuracy with 12.31 and 13.40 tokens per record on LoCoMo and LongMemEval.

> A27（该引文获审阅确认）：51.8% at 13.4 tokens per record, versus 45.8% at 17.2.

> A30（该引文获审阅确认）：BabelTele achieves higher accuracy at 32.13% but uses 30.2 tokens per record.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A32（该引文获审阅确认）：The full model averages 57.2; removing cosine similarity causes the largest drop of 3.4 points, compared with 1.9, 1.1, and 0.6 points for gain gating, entity affinity, and temporal chaining.

> A32（该引文获审阅确认）：Merging averages 57.2, 6.1 points above pruning and only 0.9 and 0.2 points below the uncompressed scores on LoCoMo and LongMemEval.

> A32（该引文获审阅确认）：removing the verifier saves tokens but costs 1.9 and 1.4 points.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A34（该引文获审阅确认）：Mean speedups rise from 1.41 – 1.86\\times at 50% retention to 1.88–5.34 \\times at 30%.

> A34（该引文获审阅确认）：PersonaMem falls from 1,900 to 538 ms.

> A34（该引文获审阅确认）：while tail latency falls from 97.5 to 15.5 ms.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A22（该引文获审阅确认）：the blind verification loop acts as an asymmetric failure-detection heuristic that guards against silent loss of required names, dates, and state changes

> A20（该引文获审阅确认）：For each group G , an LLM extracts atomic facts from its member records and writes a verification question with an expected answer for each fact.

</details>

## 资料来源与阅读范围

- [MemFolder: Structure-Guided Memory Folding for Efficient Agent Memory Management](https://arxiv.org/abs/2611.26427v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)。
