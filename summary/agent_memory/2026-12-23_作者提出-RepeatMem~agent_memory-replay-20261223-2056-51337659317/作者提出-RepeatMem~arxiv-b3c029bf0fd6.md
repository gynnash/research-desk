---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261223-2056-51337659317
title: 'RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon
  Agent Memory'
source_url: https://arxiv.org/abs/2612.34253v1
source_id: paper-b9310dcc-afce-473b-a47b-2e494f95a91e
collection_original: collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:15:27.653554+00:00'
---

# RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory

作者提出 RepeatMem，解决长期智能体记忆中“相关内容找到了，却没有找全”的问题。它面向范围完整查询，即遗漏指定范围内的一部分证据就可能改变答案的问题，例如汇总项目实验数量或判断信息更新后的状态。方法是在会话到达时建立可复用的关键词—会话索引，查询时把范围条件编译成布尔表达式，再与原记忆系统的检索结果融合。作者报告，三个基准与三个记忆系统的九组组合均改善召回和排序质量，但这不等于对任意查询都能保证证据完整。

## 论文要解决什么问题

作者认为，关键困难不只是漏检，而是系统通常无法从已检索内容判断自己漏了什么。全量扫描让重型检索器检查全部历史，避免候选阶段遗漏，却需要每次支付扫描成本；级联检索先用轻量检索器筛候选，后续重型模块无法找回早已排除的会话。迭代搜索也未必有效：如果已取回的证据没有提示还存在其他相关记录，系统就不知道需要继续搜索。因此，论文追求的是以较低成本接近完整证据集合，而不是仅返回若干语义相近片段。

## 方法如何运作

RepeatMem 的写入机制是在原记忆之外增加索引，而不是改写原有记忆。作者让关键词生成器从新会话中提取实体、项目、动作、偏好、日期和技术概念等短语，检查短语确实出现在会话中，再把会话加入对应的倒排列表；倒排列表就是“某个关键词出现在哪些会话里”的清单。每个会话到达时处理一次，索引更新可与原系统的记忆更新并行。这样，同一条访问路径可服务后续多个查询，不必为每次提问重新阅读全部历史。

读取首先把自然语言范围转成受限的逻辑程序。作者让大模型查看全部已索引关键词，生成由“且、或、非”连接的类 Python 表达式，再通过抽象语法树解析成布尔选择程序；超出允许语法的表达式会被拒绝，并给模型一次修复机会。例如“统计 Atlas 项目、但不属于 Borealis 项目的实验”，会转成同时要求实验与 Atlas 关键词、排除 Borealis 关键词的条件。这个阶段不重读历史会话，但仍需读取索引关键词集合。

候选检索刻意保留部分匹配，避免要求每条会话独自包含全部证据。作者把程序转成若干组“必须出现、禁止出现”的关键词条件：有必需词时，从这些词的倒排列表取并集；只有排除条件时，从已索引会话中取相应补集。候选按违反条件的最少数量排序，这就是逻辑距离；距离相同时，用逆文档频率为较稀有的匹配词加权。最后通过倒数排名融合，将该排序与原系统排序的并集合并，既保留原有相关性信号，也允许原先漏掉的会话进入结果。

## 结果与证据

实验覆盖三种不同规模的检索任务。LongMemEval 使用清理后的 S 划分全部500题，每题有1至6条标准证据；BEAM 使用100K规模版本的20段对话、400题，排除45道没有预定义证据会话的题后，检索评价剩355题；MemBench 使用 FirstAgent 中角色与事件分支的聚合切片，共1,000题。三者平均标准证据数分别为1.9、2.4和9.0条。评价把派生记忆映射回来源会话，因此衡量的是会话证据覆盖，而不只是摘要是否相似；不同基准的检索文档粒度并不完全相同。

比较对象是 Mem0、A-Mem、LightMem 各自的原生流程与外挂 RepeatMem 后的流程，另设全量扫描参考。RepeatMem 的关键词生成与查询编译、以及全量扫描使用 gpt-5-mini，原记忆系统使用最小推理预算的 gpt-5-nano，默认嵌入模型为 text-embedding-3-small。指标包括前十项召回率、衡量相关证据排序位置的 nDCG@10，以及“全部标准证据是否都被取回”的 FC@10。若原系统返回不足十条，外挂后也不能多占输出名额；RepeatMem 与全量扫描只观察用户消息，原系统则沿用各自输入协议。

作者报告，九组设置的召回率与 nDCG@10 全部提升，平均分别增加16.0和14.2个百分点；完整覆盖率有八组改善。具体看，LongMemEval 上 Mem0 的 FC@10 从17.8%升至80.0%，但 MemBench 上仍为0%，说明提高一般召回不必然找全证据。较强的 LightMem 在三个基准上的 FC@10 分别从93.4%、50.1%、21.7%升至96.8%、52.1%、27.1%。外挂后的 A-Mem 与 LightMem 在三个基准的 nDCG@10 均超过全量扫描，支持“访问所有候选也不保证排序准确”，而非证明全量扫描没有价值。

消融结果支持“索引与逻辑处理都有贡献”，而不只是多加一个检索器。作者用相同索引、嵌入选词和稀有词权重构造 Index-only，在九组中八组优于原系统，但增益均小于完整方法。单独评价 RepeatMem、先按题再跨三个基准平均时，严格匹配且不加稀有词权重的 nDCG@10、FC@10 为51.1%、28.1%；改为逻辑距离、保留部分匹配后升至58.6%、35.4%，再加权使 nDCG@10 达61.4%。这些结果支持保留跨会话的不完整线索，而不是仅取完全满足条件的会话。

与词面检索 BM25 的比较显示，RepeatMem 不是在所有任务上都更强。作者报告，独立检索时 BEAM 上 BM25 的 nDCG@10 为47.1%，高于 RepeatMem 的39.5%；LongMemEval 和 MemBench 则是 RepeatMem 更高。融合两者后，前两个基准进一步改善，但 MemBench 从58.5%降至55.5%。另一方面，RepeatMem 新增会话中真正属于标准证据的比例，在九组设置下是 BM25 的2.6至29.5倍。这支持其补回遗漏证据更有选择性，但不支持无条件替代词面检索。

效率优势来自把部分工作提前到写入，而不是比原生轻量检索更快。作者在 LongMemEval 的开源模型计时实验中，使用 Qwen2.5-3B-Instruct、两张 A100 80GB，以及单张 A100 上的 bge-m3：RepeatMem 每语料库构建8.0秒，每题检索1.2秒，全量扫描每题13.1秒，约相差10.9倍；原生级联方法则只需0.02至0.12秒。计时排除了失败运行。RepeatMem 索引每语料库占0.26至0.46 MB；这是外挂索引本身的存储，不是接入后整个系统的总存储。

下游回答有一致但幅度不一的改善，证据性质是模型裁判的成对偏好。作者用前五条检索会话交给 gpt-5-nano 生成答案，再由 gpt-5-mini 判断，并交换答案位置评价以减轻位置偏差。九组外挂系统的胜率为50.4%至65.7%，平均54.8%；MemBench 三组仅为50.4%至51.2%。因此，结果支持检索改善能够转化成一定回答收益，但这里报告的不是人工核验准确率，也不能把平均胜率解释成所有任务都有明显提升。

## 适用边界与注意事项

作者承认，当前范围语言只能组合已有关键词，不能直接表达顺序、数值比较或关系约束；历史中完全没有足够证据的问题也被排除在研究范围之外。作者还提醒，关键词—会话关联会把原本分散的敏感信息连接起来，使其更容易被识别或推断，因此外挂模块应继承宿主系统的访问控制、保留与删除政策。论文提出了这些治理要求，但正文未给出专门的隐私保护效果实验。

从机制与已报告实验推断，RepeatMem 更适合视为“补充范围信号的检索外挂”，而不是完整性证明器或新的记忆生命周期管理系统。关键词漏提、范围编译错误和最终输出预算仍可能让证据缺失；查询编译还要查看全部索引关键词，因此不能把“不扫描会话”理解为查询成本不随历史增长。已采集正文没有展示关键词规模扩张、持续遗忘或冲突处理的专项评价，引用到的附录也不在本次材料中；图形与公式的原始呈现同样未独立核验。这些条件下的可靠性仍待验证。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 9 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。
- 第 11 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：We introduce RepeatMem, an attachable retrieval module that materializes reusable, query-independent key-to-session access paths as sessions arrive.

> A7（该引文获审阅确认）：Across all nine benchmark–baseline combinations, augmenting the native system with RepeatMem consistently improves both Recall@10 and nDCG@10.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A5（该引文获审阅确认）：However, iteration does not resolve C2: if omitted evidence leaves no trace in the retrieved documents, the system cannot know that another search is necessary.

> A4（该引文获审阅确认）：This avoids candidate omission but incurs prohibitive cost by repeatedly scanning the entire sessions for every query.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A13（该引文获审阅确认）：RepeatMem attaches to an existing AML without modifying M\_\{t\}

> A14（该引文获审阅确认）：a key generator G\(s\_\{t\}\) extracts short phrases that may serve as retrieval anchors, including named entities, projects, objects, actions, preferences, dates, and technical concepts.

> A15（该引文获审阅确认）：Because it depends only on s\_\{t\} and \\mathcal\{I\}\_\{t-1\} , it runs in parallel with the AML update.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A17（该引文获审阅确认）：\\mathrm\{LLMCompile\}\(q,\\mathcal\{I\}\_\{t\}\) generates \\pi\_\{q\} by examining all keys in \\mathcal\{I\}\_\{t\} .

> A18（该引文获审阅确认）：Expressions outside this restricted language are rejected, and the LLM is prompted once to repair invalid expressions.

> A18（该引文获审阅确认）：key\("Exp"\) and key\("PA"\) and not key\("PB"\)

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A19（该引文获审阅确认）：Second, Logic Ranking ranks these candidates by their logical distance to the nearest satisfying condition, retaining partial matches since the evidence required by a query may be distributed across multiple sessions.

> A21（该引文获审阅确认）：The distance d\(s,q\) measures the minimum number of required or forbidden key conditions violated by a session.

> A23（该引文获审阅确认）：Because fusion operates over the union of both rankings, it promotes in-scope sessions and introduces sessions absent from the native result, reducing scope-level noise while retaining the native relevance signal.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A26（该引文获审阅确认）：For LongMemEval Wu et al. \(2025\), we use all 500 questions from the cleaned LongMemEval-S split, treating each original session as a retrieval document; each query has one to six oracle documents.

> A26（该引文获审阅确认）：45 queries without predefined oracle sessions are excluded from retrieval evaluation.

> A11（该引文获审阅确认）：When an AML retrieves \\hat\{M\}\_\{q\} , we map it back to the corresponding source sessions for evaluation.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A25（该引文获审阅确认）：RepeatMem uses gpt-5-mini for both key generation G\(s\_\{t\}\) and query compilation \\textsc\{LLMCompile\}\(q,\\mathcal\{I\}\_\{t\}\) ; full-scan uses gpt-5-mini; AMLs use gpt-5-nano as the LLM with minimal reasoning effort.

> A27（该引文获审阅确认）：To avoid giving RepeatMem additional output slots when a native retriever returns fewer than ten sessions, the final budget for query q is determined as B\_\{q\}\\\!=\\\!\\min\(10,\\\!\|\\hat\{S\}\_\{q\}^\{\\mathrm\{native\}\}\|\) .

> A24（该引文获审阅确认）：For RepeatMem and full-scan, we only use user messages as observed sessions, and the native AMLs follow their input protocols.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A29（该引文获审阅确认）：Recall@10 and nDCG@10 increase in all nine benchmark–baseline combinations, with average gains of 16.0 and 14.2 percentage points, respectively.

> A28（该引文获审阅确认）：RepeatMem improves FC@10 in eight of the nine benchmark–baseline combinations.

> A29（该引文获审阅确认）：Notably, in terms of nDCG@10, RepeatMem-augmented A-Mem and LightMem outperform full-scan on all three benchmarks, showing that exhaustive access alone does not ensure accurate ranking.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A35（审阅未支持）：Table 6 shows that Index-only improves native retrieval in eight of the nine settings, although its gains remain smaller than those of RepeatMem.

> A36（该引文获审阅确认）：As shown in Table 7, Hamming increases nDCG@10 from 51.1% to 58.6% and FC@10 from 28.1% to 35.4%, even without IDF.

> A36（该引文获审阅确认）：Adding IDF further improves nDCG@10 to 61.4%.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A37（该引文获审阅确认）：Table 8 shows that BM25 is competitive with RepeatMem on BEAM, but RepeatMem achieves higher nDCG@10 on LongMemEval and substantially higher performance on MemBench.

> A37（该引文获审阅确认）：As shown in Table 9, RepeatMem achieves a 2.6–29.5 \\times higher new-gold ratio than BM25 across all nine settings.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A25（该引文获审阅确认）：For the computation time analysis in Section 5.2, we use Qwen2.5-3B-Instruct with two NVIDIA A100 80GB GPUs as the LLM, and bge-m3 with a single NVIDIA A100 80GB GPU as the embedding model, respectively.

> A31（该引文获审阅确认）：RepeatMem reduces this cost to 1.2 seconds per query, providing a 10.9 \\times speedup over full-scan.

> A31（审阅未支持）：For measuring inference time, we exclude failed runs.

> A33（该引文获审阅确认）：Table 4 shows the average per-corpus storage, measuring \\mathcal\{I\}\_\{t\} for RepeatMem and M\_\{t\} for the baselines.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A24（该引文获审阅确认）：For downstream generation, we use the top five retrieved sessions.

> A27（该引文获审阅确认）：To eliminate positional bias, we run the baseline and the RepeatMem-attached baseline twice by swapping their positions, and report the results.

> A34（该引文获审阅确认）：Across all evaluated settings, RepeatMem consistently outperforms the native baselines, achieving win rate greater than 50% with an average of 54.8%.

> A39（该引文获审阅确认）：demonstrating win rates of 50.4% to 65.7% in LLM-as-a-Judge evaluations.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A40（该引文获审阅确认）：This representation captures many entity-, attribute-, and exclusion-based scopes, but does not directly express richer predicates such as ordering, numerical comparison, or relational constraints.

> A9（该引文获审阅确认）：We exclude the case S\_\{q\}=\\emptyset , meaning that the observed sessions contain no evidence sufficient to answer the query

> A41（该引文获审阅确认）：Therefore, RepeatMem should inherit the access-control, retention, and deletion policies of the host memory system.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A17（该引文获审阅确认）：\\mathrm\{LLMCompile\}\(q,\\mathcal\{I\}\_\{t\}\) generates \\pi\_\{q\} by examining all keys in \\mathcal\{I\}\_\{t\} .

> A18（该引文获审阅确认）：We provide the complete parsing and validation rules in Appendix A.2.

> A28（该引文获审阅确认）：RepeatMem improves FC@10 in eight of the nine benchmark–baseline combinations.

</details>

## 资料来源与阅读范围

- [RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory](https://arxiv.org/abs/2612.34253v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)。
