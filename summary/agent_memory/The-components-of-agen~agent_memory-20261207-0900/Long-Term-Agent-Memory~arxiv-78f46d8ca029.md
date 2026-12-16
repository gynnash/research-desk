---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261207-0900
title: Long-Term Agent Memory through Complementary Curation and Consolidation
source_url: https://arxiv.org/abs/2610.39790v1
source_id: paper-b694fcca-ea98-4e95-8a09-de6a6b30838c
collection_original: collection/agent_memory/agent_memory-20261207-0900/items/arxiv-78f46d8ca029/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T09:52:09.234388+00:00'
---

# Long-Term Agent Memory through Complementary Curation and Consolidation

该方法把长期对话记忆处理分成三个阶段：离线记忆整理、离线记忆巩固，以及面向用户查询的检索与生成；两个记忆库都在每次会话结束后按会话粒度写入。

> 原文证据（A7）：Hybrid memory operates in three phases: an offline curation phase that processes each conversation session, an offline consolidation phase, and a final retrieval-and-generation phase that responds to user queries.

> 原文证据（A8）：Both memory stores are populated at session granularity: after each conversation session concludes, we run curation over its transcript.

情景记忆由 LLM 为每次会话生成，记录包含短标题、一句话摘要、保留事件及背景的详细段落，并附带会话时间戳。

> 原文证据（A9）：For each session, we create holistic episodic memories using an LLM. As shown in Figure 1, each entry contains three fields: a short title identifying the episode, a one-sentence summary distilling its key point, and a details paragraph preserving the narrative context, including the event and any relevant background. Each episodic record is additionally annotated with the session timestamp.

关系记忆采用实体、关系、对象、时间戳、来源上下文五个字段。作者将来源上下文用于保留抽取时的语境、说话者意图及细节，将时间戳用于标明关系事实何时成立。

> 原文证据（A10）：Each tuple is stored as \(e,\\,r,\\,o,\\,t,\\,c\) . As shown in Figure 1, e is the entity, r the relation label, o the object, t the timestamp, and c the source context which captures the richer context from which the tuple was extracted. The contextual description c provides provenance: it records not just what the tuple asserts but in what context it was mentioned, which is important for preserving nuance that structured extraction inevitably loses, such as the speaker’s intent, the circumstances under which a fact was stated, and additional details. The timestamp t additionally grounds each triplet temporally, addressing a common failure mode of relation-based memory where relational facts are stored without any record of when they were true.

作者认为两类记忆具有不同的归纳偏好：情景记忆保留叙事上下文与顺序，结构化关系记忆优先提供紧凑、可查询的关系结构。

> 原文证据（A4）：These two representations reflect fundamentally different assumptions about what makes memory useful: episodic memory preserves narrative context and sequence, while structured relational memory prioritizes compact, queryable relational structure.

记忆巩固采用周期性的语义聚类：HDBSCAN 将相似记忆分组，再把一个簇的全部记忆交给 LLM 决定合并或删除。实现中先用 UMAP 降维，再做密度聚类。

> 原文证据（A13）：To address this, we introduce a periodic clustering-based consolidation mechanism that groups semantically similar memories using HDBSCAN Campello et al. \(2013\), enabling the merging of evolving concepts, resolution of conflicting information, and de-duplication of redundant entries across sessions. As shown in Figure 1, all memories in a cluster are fed to an LLM which then decides whether to merge or delete memories.

> 原文证据（A19）：For clustering we have used UMAP McInnes et al. \(2018\) for dimension reduction and density based HDBSCAN Campello et al. \(2013\) for clustering.

巩固阶段的合并操作面向冗余或互补记忆，目标是保留显著信息并减少重复；删除操作面向过时、冲突或已被取代的记忆。

> 原文证据（A14）：MERGE: merging memories in C\_\{k\} that are redundant or complementary into a single piece of consolidated memory, preserving salient information while reducing duplication:

> 原文证据（A14）：DELETE: removing a piece of memory m\_\{i\}\\in C\_\{k\} that is outdated, conflicting, or superseded:

检索采用双库独立语义搜索，而不是在关系图上遍历：情景库对 details 字段建立每条一个向量的索引，关系库把元组组件拼成自然语言字符串后建立每条一个向量的索引。

> 原文证据（A15）：At query time, we perform independent top- k semantic similarity searches over the episodic memory and structured relational memory stores separately. For episodic memory, each episode’s details field is indexed, yielding one vector per episode. For structured relational memory, each tuple is indexed as a natural-language string concatenating its components \(e.g., “Subject, Relation, Object”\), yielding one vector per triplet.

> 原文证据（A6）：First, we combine episodic memory with a lightweight relational tuple store retrieved by semantic similarity and grounded with timestamps and source context, leveraging complementary narrative and entity-relation memories.

检索时返回前 k 条情景记忆和前 2k 条关系元组，默认 k=10。作者用关系元组更短、相同预算下可容纳约两倍条目解释这种不对称配置。

> 原文证据（A15）：The two stores are searched independently, returning the top- k episodes from episodic memory and the top- 2k tuples from structured relational memory. The episodic memories are more verbose than relational tuples, so within the same budget approximately twice as many relational entries can be retrieved. We set k=10 since performance plateaus beyond this value \(see the budget analysis in Section 5.2\).

实验覆盖两个长对话问答基准：LoCoMo 包含来自 10 段对话的 1,540 个问答对，分为单跳、多跳、时间和开放域四类，对话平均约 24K tokens；LongMemEval-S 包含 500 个问题，其合成但贴近真实的聊天历史平均每题约 115K tokens。

> 原文证据（A17）：LoCoMo Maharana et al. \(2024\), featuring 1,540 QA pairs from 10 distinct dialogues across four reasoning categories: Single-Hop, Multi-Hop, Temporal, and Open-domain. On average, the conversations in LoCoMo span multiple sessions with 24K tokens; and LongMemEval-S Wu et al. \(2025\), a substantially more challenging evaluation setting, comprising 500 meticulously curated questions embedded within synthetic but realistic chat histories that average 115K tokens per question.

比较基线包括把全部会话放入上下文的 FullContext、按 4096 tokens 切分会话的 RAG-4096，以及 LangMem、Mem0、Zep 和 Nemori；因此这里的 RAG 基线是特定的原始会话分块方案，而不是所有 RAG 设计。

> 原文证据（A18）：We compare with state-of-the-art memory frameworks, including FullContext \(all sessions placed in context\) RAG-4096 \(sessions chunked into 4096 token segments\), LangMem Chase \(2022\), Mem0 Chhikara et al. \(2025\), Zep Rasmussen et al. \(2025\), and Nemori Nan et al. \(2025\).

主要实现使用 gpt-4.1-mini 或 gpt-4o-mini 执行记忆整理、巩固和答案生成，向量嵌入及检索使用 text-embedding-3-small。

> 原文证据（A19）：We report results where memory curation, consolidation and answer generation are backed by gpt-4.1-mini and gpt-4o-mini models. We use text-embedding-3-small for vector embedding and retrieval.

LoCoMo 的报告指标包括 LLM-as-a-judge、F1 和 BLEU；表中 LangMem、Mem0、RAG、Zep、Nemori 的基线结果取自 Nan 等人的既有研究，并非本文全部重新运行。

> 原文证据（A12）：Table 1: Performance on the LoCoMo dataset using LLM-as-a-judge, F1 and BLEU scores. Baselines LangMem, Mem0, RAG, Zep and Nemori were taken from Nan et al. \(2025\). Bold indicates the best among memory methods.

作者报告，LoCoMo 上该系统使用 gpt-4o-mini 时得分为 83.5%，使用 gpt-4.1-mini 时为 90.2%。后者仍低于 FullContext 的 91.3%，但使用的 tokens 少 87%，因此不能将本文结果概括为所有模型配置下均优于全上下文。

> 原文证据（A20）：Our system consistently outperforms all baselines when using gpt-4o-mini, achieving a score of 83.5\\% . Notably, this surpasses the FullContext baseline, empirically validating that the addition of long context can lead to performance degradation. With gpt-4.1-mini, our approach reaches 90.2\\% , a significant 6.7\\% absolute improvement over the gpt-4o-mini results. While this score is slightly below the FullContext performance of 91.3\\% , our system remains highly competitive while utilizing 87\\% fewer tokens.

作者将多跳和时间推理的提升归因于双记忆交互，并报告附录消融中，gpt-4o-mini 的多跳和时间推理分别获得 6.3 和 6.8 个百分点的提升。

> 原文证据（A20）：Appendix D provides an ablation study on the contribution of each component. The results demonstrate that the most substantial improvements \(+6.3 points in Multi-Hop and +6.8 points in Temporal reasoning on gpt-4o-mini\) emerge due to interaction between the two memory types.

LongMemEval-S 的 gpt-4.1-mini 结果显示，该方法平均得分为 0.855，高于 FullContext 的 0.656 和 Nemori 的 0.746；但在 single-session-preference 类别中，该方法为 0.500，低于 Nemori 的 0.867，表现并非所有类别都领先。

> 原文证据（A15）：single-session-preference 0.167 0.867 0.500

> 原文证据（A15）：Average 0.656 0.746 0.855 Table 2: Detailed performance comparison on LongMemEval-S \(gpt-4.1-mini\) across question types.

> 原文证据（A15）：Question Type Full-context Nemori Ours

LoCoMo 的 gpt-4.1-mini 检索预算分析中，k 从 2 增至 10 时性能明显提高；从 10 增至 20 的收益不足 1 个百分点。k=2 时得分仍为 0.811。

> 原文证据（A23）：All experiments in this section use LoCoMo.

> 原文证据（A25）：Figure 2: Effect of retrieval budget k on LLM Score with gpt-4.1-mini. Performance plateaus at k\{=\}10 . Performance increases sharply from k\{=\}2 to k\{=\}10 and then plateaus, with diminishing returns of \< 1 point between k\{=\}10 and k\{=\}20 . Notably, even at k\{=\}2 the system retains 0.811 score, indicating that retrieval is reasonably precise rather than relying on a large budget.

作者报告巩固可将记忆库缩小 16.34%，性能下降约 1%；这是一种有损压缩结果，而非完全无损的记忆维护。

> 原文证据（A22）：Furthermore, as in Table 5, our consolidation method reduces the size of the memory store by 16.34\\% with only 1% degradation in performance, demonstrating effective memory compression without much loss in accuracy.

LoCoMo 的 gpt-4.1-mini 聚类敏感性实验显示，最小簇大小为 5–20 时，巩固后的 LLM Score 为 0.892–0.898，较未巩固的 0.902 相差不超过 1 个百分点；最小簇大小为 2 时下降 2.6 个百分点，作者将其归因于相似小组被过早合并造成的过度巩固。

> 原文证据（A23）：All experiments in this section use LoCoMo.

> 原文证据（A26）：We evaluate mcs \\in\\\{2,5,10,20\\\} with gpt-4.1-mini in Table 5.

> 原文证据（A26）：Performance is largely stable for mcs \\in\[5,20\] , with LLM Score ranging from 0.892–0.898, all within 1 point of the no-consolidation baseline \(0.902\). At mcs =2 , performance drops by 2.6 points, which we attribute to over-aggressive consolidation where small groups of similar embeddings are prematurely merged.

作者报告，增大最小簇大小会使压缩率从 30.9% 单调降至 9.6%，同时将簇数及对应的 LLM 巩固调用减少至多 15 倍；中等簇大小 5–10 对应约 16%–22% 的压缩率，体现压缩、准确率与巩固调用量之间的权衡。

> 原文证据（A26）：As mcs increases, memory compression decreases monotonically from 30.9% to 9.6%, while the number of clusters \(and corresponding LLM consolidation calls\) is reduced by up to 15 \\times . This highlights a favorable trade-off: moderate cluster sizes \(mcs \\in\[5,10\] \) achieve meaningful compression \(16–22%\) with negligible accuracy loss.

本文的评估仅涉及文本对话；视觉和音频支持被列为未来工作，不能把当前实验结果外推为多模态记忆能力已获验证。

> 原文证据（A28）：First, our current evaluation focuses exclusively on textual conversational data. Although the system is modality agnostic, extending it to support non-textual modalities such as vision and audio remains an important direction for future work.

我们的判断是，骨干模型变化带来的得分差异不能仅归因于记忆整理质量：实验同时让骨干模型负责整理、巩固和答案生成，因此结果混合了多个阶段的模型能力变化，尽管作者在局限中主要以整理质量敏感性解释这一现象。

> 原文证据（A19）：We report results where memory curation, consolidation and answer generation are backed by gpt-4.1-mini and gpt-4o-mini models.

> 原文证据（A28）：Second, our experiments reveal that memory curation quality can vary substantially across different backbone LLMs, as observed shifting from gpt-4.1-mini to gpt-4o-mini resulted in a 6.7 percentage point drop.

## 资料来源与阅读范围

- [Long-Term Agent Memory through Complementary Curation and Consolidation](https://arxiv.org/abs/2610.39790v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261207-0900/items/arxiv-78f46d8ca029/original.md)。
