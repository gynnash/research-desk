---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261130-0900
title: 'MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for
  Long-Horizon Agent Memory'
source_url: https://arxiv.org/abs/2611.33174v1
source_id: paper-1b22c1cc-ce91-43f0-9203-db06ace67b7b
collection_original: collection/agent_memory/agent_memory-20261130-0900/items/arxiv-0b77705f52de/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T09:48:06.188670+00:00'
---

# MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory

作者将 MGMem 定位为面向用户跨会话交互流的记忆索引：按用户特定提及的确定性复现组织原始对话片段，而不是按一般语义相似度组织外部文档，或通过生成式模型压缩对话；读取器接收原始片段。

> 原文证据（A9）：Rather than organizing external documents by general semantic similarity or compressing dialogue through a generative LLM, MGMem indexes raw dialogue episodes by deterministic recurrence of user-specific mentions—a friend, a recurring activity, a project name—and returns the original episodes to the reader, so that the resulting memory is personalized by construction, reproducible, and directly traceable to the dialogue turns that support each answer.

MGMem 的“零 LLM 索引调用”特指零生成式 LLM 推理，并不意味着不使用神经模型：提及抽取使用 spaCy 的 transformer 判别式解析管线 en\_core\_web\_trf，输出词性、依存和命名实体标注。

> 原文证据（A13）：Following the memory literature, “LLM call” denotes generative LLM inference; MGMem issues none during indexing. We extract mentions with spaCy \(Honnibal et al., 2020\) using the transformer-based pipeline en\_core\_web\_trf, a discriminative parser that returns deterministic token-level annotations \(POS, dependency, named entity\).

索引归一化采用词面规则：先处理已知说话人别名，否则执行大小写折叠、去除前置冠词和标点、逐词词形还原。只有归一化键相同的表面形式才合并；husband 与 spouse 在索引时保持分离，语义接近性留到查询时处理。

> 原文证据（A14）：A normalizer \\nu\(\\cdot\) maps each surface to a canonical key via speaker alias resolution if the surface matches a known speaker; otherwise by casefolding, stripping leading articles and punctuation, and per-token lemmatization. Two surfaces collapse iff \\nu\(s\_\{1\}\)=\\nu\(s\_\{2\}\) . The merge is deliberately lexical: husband and spouse stay apart at indexing time, since committing to a paraphrase before the query is known would no longer be reversible; semantic proximity is recovered at query time \(Section 3.4\).

对话会话按嵌入凝聚度下降峰值切分为主题片段；随后用词边界正则表达式补入字面上存在但抽取遗漏的提及关联。作者说明这两步均为确定性处理。

> 原文证据（A15）：Sessions are segmented at embedding change points \(cohesion-drop peaks\); a closed-world pass adds any literal-but-missed mention to \\mathcal\{R\} via word-boundary regex. Both passes are deterministic.

图中的关联关系记录节点出现在哪些源片段中；稠密嵌入仅用于查询时的桥接。该图不是蕴涵或因果知识图谱，其边只表示共现。

> 原文证据（A12）：and the incidence relation \\mathcal\{R\}=\\\{\(v,e\):v\\in T\_\{e\}\\\} records every node’s source episodes, giving G its provenance: any node, edge, or downstream score can be traced back to specific dialogue turns. Finally, \\phi\(\\cdot\):\\mathcal\{V\}\\to\\mathbb\{R\}^\{d\} is a dense embedding map over mention keys, used only for query-time bridging. The graph is intentionally weaker than a knowledge graph: an edge records co-occurrence, not entailment or causation, and \\phi never rewrites dialogue content—this is what makes MGMem auditable.

查询端与索引端使用同一个抽取器；查询提及若带 nsubj/nsubjpass 依存标签，或匹配已知说话人别名，就被视为主体。三阶段解析先做精确匹配，再做主体局部桥接，最后做全图桥接，每个提及最多接受 5 个证据节点，其中主体局部阶段最多提供 3 个。

> 原文证据（A16）：The question q is mapped to content mentions M\_\{q\} and subjects A\_\{q\}\\subseteq M\_\{q\} by running the same extractor as indexing over the question text. A mention enters A\_\{q\} iff its dependency tag is nsubj/nsubjpass or it matches a known speaker alias. Source-aligned parsing is critical: with one extractor on both sides, modifier and verb tokens \(e.g. specific themes, explored\) become valid lookup keys rather than being silently dropped by a question-only LLM parser. Each m\\in M\_\{q\} is then localized by a three-stage resolver, with at most k\{=\}5 accepted evidence nodes per mention \(Stage 1 first; up to k\_\{\\mathrm\{ego\}\}\{=\}3 from Stage 2; remaining slots from Stage 3\).

对未被精确匹配解决的查询提及，主体局部桥接接受主体邻域中相似度超过 0.45 的前 3 个节点，以余弦相似度作为置信度；全图桥接从该主体邻域之外按同一阈值补足每个提及最多 5 个节点的配额。

> 原文证据（A16）：For each m unresolved by Stage 1, the top k\_\{\\mathrm\{ego\}\}=3 neighbors in N\(A\_\{q\}^\{\\star\}\) above similarity floor \\theta=0.45 are accepted with \\omega=\\cos\(\\phi\(m\),\\phi\(v\)\) . Stage 3 \(full-graph bridge\). The remaining quota up to k=5 per mention is filled from \\mathcal\{V\}\\setminus N\(A\_\{q\}^\{\\star\}\) above the same floor.

作者认为主体局部桥接是主要个性化机制：例如把“family”这样的抽象线索落到被查询主体的共现提及上，而不是落到全局同义词集合上；全图桥接的来源更嘈杂，因此在排序时使用较低置信度。

> 原文证据（A17）：Stage 2 is the principal personalization mechanism \(an abstract cue such as “family” is grounded in the queried subject’s co-occurring mentions, not a global synonym pool\); Stage 3’s noisier provenance is propagated as lower confidence into the ranker.

证据评分采用平方根 IDF，并将桥接置信度平方：平方根压缩罕见提及的权重范围，避免单个罕见专名主导；所有片段都出现的枢纽节点权重为零。作者用置信度指数 2，使精确命中相对置信度约 0.5 的桥接命中具有四倍权重差。

> 原文证据（A18）：The IDF is a square-root variant, \\mathrm\{idf\}\(v\)=\\sqrt\{\\log\(N/\\mathrm\{df\}\_\{v\}\)\} for 0\<\\mathrm\{df\}\_\{v\}\<N \(and zero for hub nodes with \\mathrm\{df\}\_\{v\}=N , such as the two speaker identifiers that appear in every episode\), with N=\|\\mathcal\{E\}\| . The \\sqrt\{\\cdot\} compresses dynamic range so a single rare proper noun does not dominate scoring; the exponent \\alpha=2 amplifies the gap between an exact hit \( \\omega=1 \) and a low-confidence bridge \( \\omega\\approx 0.5 \) by a factor of four, encoding the prior that one literal match outweighs several weak paraphrastic ones.

检索评测使用前 10 个片段，实际回答只向读取器提供前 5 个原始对话片段，保留说话人、说明文字与时间戳，不展示图产物。整段稠密相似度仅在相邻片段图评分处于数值容差内时用于打破平局，其他情况下不参与排序。

> 原文证据（A20）：We rank the top- 10 episodes for retrieval evaluation and pass the top- 5 to the reader as raw dialogue \(utterances with speaker labels, captions, and timestamps; no graph artifacts are surfaced\). When two adjacent episodes’ graph scores agree within numerical tolerance, a conservative dense tie-break consults whole-episode similarity to decide order; outside ties dense similarity is ignored.

LoCoMo 主实验采用 10 段会话的四类问题子集，共 1,540 题，包含单跳、多跳、时间与开放域问题；446 道对抗问题另行评测，不包含在这一主结果中。

> 原文证据（A21）：Following matched-protocol memory work \(Shen et al., 2026; Fang et al., 2026\), we use the four-category subset \(single-hop, multi-hop, temporal, open-domain\), 1\{,\}540 questions from ten conversations; the 446 adversarial questions are evaluated separately \(Appendix F\).

主要受控比较只涵盖 MGMem、EMem、AnchorMem、LightMem 和 Hybrid：它们在相同原始会话、题集、读取器、裁判、问答提示与评测代码下，以种子 42–44 本地重跑。文献结果只是背景参照，不能与这些本地受控比较等同。

> 原文证据（A22）：MGMem, EMem, AnchorMem, LightMem, and Hybrid are locally rerun with seeds 42–44 under the same raw conversations, question set, reader, judge, QA prompt, and evaluation code. Other generated-memory rows are retained as reference values from Shen et al. \(2026\); Fang et al. \(2026\); Xu et al. \(2026\); other local rows retain the original single-run results. Primary comparisons use the locally matched reruns; literature values are contextual references rather than controlled local comparisons.

主实验固定 GPT-4o-mini 为读取器、Qwen2.5-32B-Instruct 为裁判；主要端到端指标是模型裁判准确率，F1/BLEU-1 为辅助信号。片段级 hit@k 与 MRR 只在具有金标准片段标注的 1,531 道问题上计算。

> 原文证据（A22）：The reader is GPT-4o-mini \(gpt-4o-mini-2024-07-18\) and the judge is Qwen2.5-32B-Instruct, both held fixed across methods; the separate graph-guidance ablation uses GPT-4o-mini as judge, while a Qwen2.5-32B-Instruct reader-substitution check is reported in Appendix G \(Table 7\).

> 原文证据（A23）：End-to-end QA accuracy is measured by an LLM-as-a-judge \(primary\) with token-level F1/BLEU-1 as secondary signals, on all 1\{,\}540 four-category LoCoMo questions. Episode-level hit@ k /MRR is reported on the 1\{,\}531 questions with gold-episode annotations \(the remaining 9 unanchored queries are predominantly open-domain, with one each in multi-hop and temporal\).

作者报告，LoCoMo 上 MGMem 的模型裁判准确率为 75.89±0.10%，相对本地重跑的 EMem、AnchorMem、LightMem 分别提高 2.60、4.20、13.47 个百分点；MGMem 对 EMem 的按会话配对 bootstrap 95% 差值区间为 \[0.22, 5.15\] 个百分点。

> 原文证据（A25）：MGMem reaches \\mathbf\{75.89\\pm 0.10\\%\} overall judge accuracy, surpassing locally rerun EMem \( 73.29\\pm 0.10\\% , +2.60 pp\), AnchorMem \( 71.69\\pm 0.36\\% , +4.20 pp\), and LightMem \( 62.42\\pm 0.10\\% , +13.47 pp\). The paired MGMem–EMem conversation-bootstrap 95% interval is \[+0.22,+5.15\] pp; removing the development conversation preserves the ranking \(Appendix F\).

作者报告，MGMem 在 LoCoMo 上比本地重跑的 Hybrid 高 9.27 个百分点，但开放域准确率为 49.65%，低于 Dense 和 HippoRAG 2 的 50.00% 单次运行参照值；因此不能表述为在所有类别、所有基线上均领先。

> 原文证据（A26）：MGMem improves over the locally rerun Hybrid \( 66.62\\pm 0.34\\% \) by 9.27 pp and has the largest mean accuracy in all four categories among the three-run comparisons. On open-domain, however, its mean accuracy of 49.65\\% is below the 50.00\\% reference results of Dense and HippoRAG 2. Original single-run retrieval rows remain reference results; Section 5.1 analyzes the surface-recurrence prior separately.

作者报告 MGMem 的片段检索 hit@1、hit@5、hit@10、MRR 分别为 0.591、0.837、0.893、0.701，均高于 BM25、Dense 和 Hybrid。该评测仅比较原始片段检索器，因为生成式记忆系统的合成产物与金标准片段单位不对齐。

> 原文证据（A27）：MGMem reaches hit@1 =0.591 , hit@5 =0.837 , hit@10 =0.893 , MRR =0.701 \(Table 2\), exceeding BM25, Dense, and Hybrid on every metric. Generated-memory systems retrieve synthesized artifacts whose units do not align with LoCoMo gold episodes, so episode-level metrics are restricted to raw-episode retrievers.

作者在同一 Apple M5 Pro 上进行三次全新索引构建，排除安装和模型下载时间：MGMem 用时 199.02±43.37 秒，快于 AnchorMem、EMem 和 LightMem，但慢于 BM25、Dense 和 Hybrid。“零生成式调用”不等于零计算成本。

> 原文证据（A30）：Table 3 reports complete indexing costs over three fresh-index runs on the same Apple M5 Pro, from raw input to persisted retrieval-ready indices; installation and model downloads are excluded. MGMem takes 199.02\\pm 43.37 s, versus 984.26\\pm 41.76 s for AnchorMem, 2\{,\}816.44\\pm 273.39 s for EMem, and 2\{,\}552.47\\pm 100.63 s for LightMem, with zero generative indexing calls/tokens. BM25, Dense, and Hybrid build faster than MGMem; zero generative calls do not imply zero computation.

来源可追溯并不保证答案忠实：作者明确指出，即使读取器看到原始片段，生成答案仍可能缺乏支持；分层抽样的 200 个答案人工审计得到 94.00% 的证据支持率和 94.50% 的人工—模型裁判一致率。

> 原文证据（A30）：Because the reader sees raw dialogue episodes, retrieved evidence is traceable to specific turns through \\mathcal\{R\} ; generated answers can still be unsupported. A stratified 200-answer human audit finds 94.00\\% evidence support and 94.50\\% human–judge agreement \(Appendix F\).

在完整 LongMemEval-S 的 500 道、六类问题上，作者报告 MGMem 总体准确率为 72.60%，低于 BM25 的 74.60% 和 Hybrid 的 73.80%；其领先或并列领先仅限本地检索比较中的单会话类型，不能将 LoCoMo 的总体优势直接推广到该基准。

> 原文证据（A31）：On the full LongMemEval-S benchmark \( 500 questions, six types\), MGMem reaches 72.60\\% overall, versus BM25 at 74.60\\% and Hybrid at 73.80\\% ,and leads or ties on single-session types among local retrieval comparisons \(Table 8; quoted generated-memory rows are not strictly matched-protocol\).

独立于三次主实验的原始单次分层分析显示，在没有任何内容提及精确匹配图节点的 84 道问题上，MGMem 相对 Hybrid 的准确率差最大，为 +13.10 个百分点。作者将其解释为桥接恢复证据，但明确说明这只检验英语查询侧词面不匹配，不是专门的释义鲁棒性基准。

> 原文证据（A32）：This is the original single-run stratification, separate from the three-run main table. Figure 4 \(a\) reports the judge accuracy of MGMem and the Hybrid retriever in each bucket. The gap is largest in the No exact match bucket \( +13.10 pp, n\{=\}84 \): when no query mention exact-matches a graph node, Stage 2/3 bridges recover evidence. This tests English query-side lexical mismatch, rather than a dedicated paraphrase benchmark.

原始单次消融中，移除主体局部桥接使问答准确率下降 6.1 个百分点、hit@1 下降 5.7 个百分点；仅保留精确匹配使准确率下降 6.0 个百分点，而只移除全图桥接使 hit@1 下降 0.26 个百分点。作者据此认为主体局部桥接贡献最大，全图桥接主要在缺乏主体锚点时补充召回。

> 原文证据（A34）：The following original single-run component analysis remains separate from the main reruns.

> 原文证据（A34）：Subject-conditioned bridging is the largest lever. Removing the subject-local bridge stage costs -6.1 pp \( -5.7 pp hit@1, the largest single drop\); removing all bridging \(exact match only\) costs a near-identical -6.0 pp, while disabling only Stage 3 \(full-graph bridge\) costs -0.26 pp hit@1. Subject-local bridging carries the largest gain; Stage 3 provides residual recall when subject anchors are unavailable \(Appendix H\).

同一单次组件分析显示，将查询端 spaCy 解析器换成独立 LLM 解析器使准确率下降 2.6 个百分点；去除 IDF 却使开放域准确率提高 3.1 个百分点。作者解释，平方根 IDF 将说话人姓名等枢纽节点置零，而这些节点对开放域偏好问题可能有用。

> 原文证据（A34）：The following original single-run component analysis remains separate from the main reruns.

> 原文证据（A34）：Replacing the spaCy question parser with a separate LLM parser drops accuracy by -2.6 pp; conservative dense tie-breaking \( -4.3 pp\) and IDF weighting \( -4.1 pp\) contribute secondary lifts.

> 原文证据（A34）：Per-category. Subject-local bridge removal has the deepest single-category drop \( -9.4 pp on open-domain\) and hurts every category; removing IDF improves open-domain by +3.1 pp because square-root IDF zeroes hub nodes \(speaker names\) that open-domain preference questions actually benefit from.

六项检索设置在 conv-26 上确定；该会话的 152 道可回答问题仍在主评测中，但作者另做了排除它们的 1,388 题分析。因此主结果并非完全排除调参会话的测试结果。

> 原文证据（A23）：The six retrieval settings were fixed on conv-26; its 152 answerable questions are also excluded in a separate 1,388-question analysis \(Appendix F\); full model identifiers, hyperparameter neighborhoods, prompts, and trial pointers are in Appendices A, I, and L.

固定最多返回五个片段只限制条目数量，不限制 token 总量；token 数仍取决于片段切分，检索计算仍取决于图规模。

> 原文证据（A30）：The reader sees at most five raw episodes.

> 原文证据（A31）：This bounds the returned item count, while token count depends on segmentation and retrieval still depends on graph size.

作者承认 MGMem 优先保证确定性和来源可追溯，而非丰富的语义、时间或关系结构；目前只评测了使用 en\_core\_web\_trf 的英语对话问答，非英语、语码混用及其他交互流仍待验证。固定检索预算还可能遗漏跨会话和时间推理所需证据。

> 原文证据（A37）：MGMem prioritizes deterministic, source-traceable access over richer semantic, temporal, or relational structure. Evaluation is on English conversational QA with en\_core\_web\_trf; non-English and code-switched settings need dedicated evaluation. Fixed retrieval budgets can omit evidence for multi-session and temporal reasoning, and graph operations depend on history size. Transfer to other interaction streams is left for future work.

## 资料来源与阅读范围

- [MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory](https://arxiv.org/abs/2611.33174v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-0b77705f52de/original.md)。
