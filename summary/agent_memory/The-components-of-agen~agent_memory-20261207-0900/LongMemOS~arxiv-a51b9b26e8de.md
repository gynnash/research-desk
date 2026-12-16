---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261207-0900
title: 'LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI
  Agents'
source_url: https://arxiv.org/abs/2612.04831v1
source_id: paper-349401ae-2396-4eb9-baa0-710642faecfe
collection_original: collection/agent_memory/agent_memory-20261207-0900/items/arxiv-a51b9b26e8de/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T09:46:30.341458+00:00'
---

# LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents

作者将 LongMemOS 定位为单可执行文件的 Rust 记忆系统：写入路径不调用 LLM、不计算学习式嵌入，也不访问外网；这是一种写入路径约束，并非整个问答系统不使用模型。

> 原文证据（A2）：We present LongMemOS, a single-executable Rust deterministic memory operating system built around a zero-LLM, zero-learned-embedding write path.

> 原文证据（A9）：On every POST /v2/memories/ingest request, LongMemOS executes zero LLM calls, zero learned embedding computations, and zero outbound network calls.

> 原文证据（A26）：All tested write paths execute zero embedded ML models and zero write-time LLM calls \(USD 0 in write-time model charges; host compute, storage, Reader, and Judge costs are accounted separately\).

作者描述的持久化机制保留原始 UTF-8 内容，采用加密、追加式本地账本；超过 32 KiB 的负载按 UTF-8 字符边界切分，并以服务端单调逻辑序号和 UTC 提交时间确定事件顺序，避免依赖多主机客户端时钟。

> 原文证据（A9）：Incoming UTF-8 payloads are stored verbatim in an encrypted append-only local ledger. Payloads exceeding 32 KiB are split strictly on UTF-8 character boundaries so multi-byte CJK or Unicode code points are never corrupted. Each committed event receives a server-assigned monotonic logical sequence number and UTC commit timestamp, insulating event ordering from multi-host client clock drift.

作者提供的证据校验接口以事件标识、可选 UTF-8 字节区间和独立保存的预期 SHA-256 摘要为输入，读取不可变存储中的精确字节并重新计算摘要；其校验对象是提交后字节是否改变，而不是记忆内容的事实正确性。

> 原文证据（A9）：To support evidence integrity checks, the UAMP v0.2.0 POST /v2/memories/verify interface accepts an event identifier, optional UTF-8 byte span \[a,b\) , and an independently retained expected\_sha256 digest, reading the exact immutable bytes from storage and returning recomputed\_sha256 and a boolean match verdict. Any byte-level alteration between commit and verification is detected against the retained digest.

作者描述的默认检索融合词法与形态匹配、轻量图索引的确定性结构锚点、离线跨语言概念桥接和时间邻域信号；语义插件是可选扩展，不属于默认零依赖路径。

> 原文证据（A10）：Multi-Path Deterministic Hybrid Retrieval: The local query engine combines lexical-morphological matching, deterministic structural anchors from an embedded lightweight graph index, offline cross-lingual concept bridging, and temporal neighborhood signals. An optional semantic plugin interface is retained without altering the zero-dependency default path.

作者将记忆更新设计为保留旧版本、延后解析当前有效状态：通过显式 supersedes 边区分有效记录与被替代历史，保留时间旅行审计能力；跨会话整合可以在非高峰期异步执行，不占用关键写入路径。

> 原文证据（A10）：Rather than destructively overwriting historical entries at write time, LongMemOS retains prior versions and resolves active truth at query and consolidation time:

> 原文证据（A10）：Explicit supersedes Chains and Async Consolidation: Policy or fact revisions are linked via explicit supersedes edges separating Active records from Superseded history while preserving Time-Travel auditability. Cross-session consolidation can optionally run asynchronously during off-peak windows \(Deep-Dream\), off the critical write path.

作者将访问控制置于召回排序之前：候选打分或图遍历前，先按授权读取作用域、ABAC 分类上限和可选的历史快照时间进行过滤。

> 原文证据（A10）：Mandatory Pre-Filtering: Prior to candidate scoring or graph traversal, queries filter strictly by authorized read\_scopes, ABAC classification ceilings \(public \< internal \< confidential \< restricted\), and optional Time-Travel snapshot timestamps \(as\_of\).

作者称 UAMP 为多智能体写入提供原子幂等与强提交可见性：重复重试返回缓存回执，载荷冲突返回 HTTP 409；已确认的写入立即对同一已提交存储上的后续授权召回可见。

> 原文证据（A11）：For multi-agent consistency, UAMP v0.2.0 defines atomic Idempotency-Key handling \(replaying cached receipts on duplicate retries and returning HTTP 409 on tampered payload conflicts\) and strong commit visibility \(X-LMOS-Consistency: strong\): an acknowledged write is immediately visible to an authorized subsequent recall against the same committed store.

作者提供按作用域配置子密钥的可选机制，用于对退役作用域实施定向密码学擦除；这与追加式历史保留机制并存。

> 原文证据（A12）：Optional per-scope sub-keys support targeted cryptographic erasure \(Crypto-Shredding\) for retired scopes.

> 原文证据（A9）：Incoming UTF-8 payloads are stored verbatim in an encrypted append-only local ledger.

作者报告六个评测集合使用相同冻结引擎摘要，但下游读取模型并非经过证明完全相同：LongMemEval 与其余基准记录了不同的供应商模型标识，运行锁文件没有另行证明两者为等价别名。10,957 次评测中，9,286 项由 GPT-4o 评分，1,671 项采用确定性官方指标。

> 原文证据（A13）：All six sets share the engine SHA-256 prefix 6fe5dc92.

> 原文证据（A14）：\(Note: LongMemEval logs record the literal vendor ID deepseek-v4-1-flash-261017, whereas the other four benchmarks record deepseek-v4.1-flash-1017; provider-side alias equivalence is not separately proven in the lock files.\) Across all 10,957 evaluations, 9,286 items were scored by gpt-4o-2024-08-06 and 1,671 MemoryAgentBench items used deterministic official metrics.

作者称其防泄漏设计在写入、索引、检索和选择阶段排除答案及裁判结果等 oracle 字段；PersonaMem-v2 128k 的记录还注明，写入前移除了全部 200 个 system 角色的人设档案头。

> 原文证据（A14）：Anti-Leakage Guardrails: Ingestion, indexing, retrieval, and selection paths are engineered to exclude oracle fields \(answer, expected\_answer, has\_answer, answer\_session\_ids, judge\_verdict\) and to keep internal event IDs corpus-neutral. On PersonaMem-v2 128k, project preflight and run receipts record stripping all 200 role=system persona profile headers prior to ingestion in accordance with the RAG evaluation protocol \[5\].

作者明确区分公开评判结果的离线核验与独立重跑：发布材料可用于核验已有预测、逐项分数和汇总分数，但这不等于可以独立重放未公开的原始提示词转录。

> 原文证据（A14）：We explicitly distinguish offline verification of published judgments and aggregate scores from independent replay of unpublished raw prompt transcripts.

作者没有在统一协议下重跑外部系统，因此文中其他论文的参考分数不能作为受控头对头优势的证据；这些参考结果使用各自的读取模型、指标和聚合约定。

> 原文证据（A17）：For contextual orientation, Table 3 lists published system-level reference results from original papers under their own readers, metrics, and aggregation conventions; we did not rerun external systems under a shared protocol and do not assert controlled head-to-head dominance across mismatched protocols.

作者报告，在复用相同 500 个题目 ID 的 LongMemEval-S 与 M 上，历史长度由约 11.5 万 token 增至约 150 万 token，准确率从 95.40%（477/500）降至 92.40%（462/500），下降 3 个百分点；M 的结果基于完整标准题集，没有注入 oracle 会话。

> 原文证据（A20）：Across LongMemEval \[13\], LongMemOS achieves 95.40% \(477/500\) on LongMemEval-S \(approximate scale \\sim 115k tokens per instance\) and 92.40% \(462/500\) on LongMemEval-M \(approximate scale \\sim 1.5M tokens per instance\)—a 3.00 percentage-point decrease across an approximately 13 \\times increase in history length on the same 500 item IDs. Because benchmark evaluations vary substantially with context truncation, prompting \(e.g., Chain-of-Note\), and reader choice \[13, 11\], our 92.40% result is reported strictly on the full canonical 500-question LongMemEval-M corpus without oracle session injection.

作者报告 PersonaMem-v2 128k 的 5,000 道开放式题目平均分为 75.92%，以分数不低于 0.5 为通过条件时，通过率为 80.36%。

> 原文证据（A21）：On PersonaMem-v2 128k \[5\] \(5,000 open-ended questions\), LongMemOS achieves a mean score of 75.92% \(3,796.0/5,000\) and a pass rate \( \\geq 0.5 \) of 80.36% \(4,018/5,000\).

作者观察到 PersonaMem-v2 128k 中，偏好已更新题目的平均分为 80.27%，静态偏好题目为 74.77%；这是不同题目子集间的 5.50 个百分点差异，而非同一题目的受控更新消融。

> 原文证据（A21）：Between preference-update groups, updated items \(updated=True\) average 80.27% \( n=1,047 \) versus 74.77% \( n=3,953 \) for static items \(updated=False\), a difference of +5.50 pp across distinct question subsets.

作者报告 MemoryAgentBench 的结果高度依赖聚合口径：2,071 项的微平均为 75.9210%，按论文子任务分组并使用 ReDial@10 为 64.7529%，改用 ReDial@5 后为 63.6383%；这些数值不能不加区分地统称为总体准确率。

> 原文证据（A23）：Micro-average across all 2,071 items 75.9210% Equal capabilities; equal sources within each cap 70.4529% Equal capabilities; item-pooled within each cap 66.9565% Paper subtask-grouped \(ReDial@10\) 64.7529% Five pooled buckets \(CR-SH & CR-MH separate\) 63.6652% Cutoff sensitivity: Paper grouped w/ ReDial@5 63.6383%

作者报告冲突处理能力存在明显跨度：MemoryAgentBench 单跳冲突解决为 91.00% SubEM（91/100），多跳仅为 10.00% SubEM（10/100）；作者明确将多跳冲突解决列为冻结版本的局限。

> 原文证据（A24）：Single-hop conflict resolution \(CR-SH\): LongMemOS scores 91.00% SubEM \(91/100; 90.00% EM, 90.33% token F1\) on factconsolidation\_sh\_262k.

> 原文证据（A24）：Multi-hop conflict resolution \(CR-MH\): LongMemOS scores 10.00% SubEM \(10/100; 10.00% EM, 11.45% token F1\).

> 原文证据（A24）：Multi-hop conflict resolution remains a clear limitation of our frozen binary \(Section 6\).

作者报告 LoCoMo 总体得分为 86.61%，其中第 1—4 类为 92.86%，第 5 类对抗题为 65.02%，显示对抗题表现明显较弱。

> 原文证据（A25）：On LoCoMo \[8\] \(1,986 items total\), LongMemOS scores 86.61% overall \(1,720/1,986\), breaking down into 92.86% across Categories 1–4 \(1,430/1,540: Cat 1 90.43%, Cat 2 93.15%, Cat 3 75.00%, Cat 4 95.60%\) and 65.02% on Category 5 adversarial questions \(290/446\).

作者的 BEAM 结果仅覆盖完整基准中的 45 段会话、900 道题，而非全部 100 段会话、2,000 道题；所测子集中总体通过率为 71.22%，1M 子集为 73.86%，10M 子集为 62.00%。

> 原文证据（A25）：On the official BEAM \[10\] 1M and 10M subsets evaluated here \(45 conversations, 900 questions out of the 100-conversation / 2,000-question full benchmark\), LongMemOS achieves 71.22% overall pass rate \(641/900; mean rubric score 65.24%\), comprising 73.86% pass rate \(67.56% mean\) on BEAM-1M \( n=700 \) and 62.00% pass rate \(57.13% rubric mean\) on BEAM-10M \( n=200 \).

作者在固定检索提示的 225 项配对实验中比较两种读取模型；其中 25 项长程理解任务上，Gemini 为 65.54%，Flash 为 57.38%，相差 8.16 个百分点。作者据此强调综合生成任务仍受读取模型影响，不能宣称系统普遍独立于读取模型。

> 原文证据（A28）：To inspect downstream reader sensitivity while holding frozen retrieval outputs strictly fixed, we conducted a paired pre-run comparison \(LM-R46-AB225, 225 items verified byte-identical in Stage-S prompt SHA-256 across both arms\) between deepseek-v4.1-flash-1017 and gemini-4-carbon \(Flex service tier; recorded output caps adjusted from 16,384 to 32,768 across completed batches of 122, 49, and 54 items\).

> 原文证据（A28）：LRU 25 57.38% 65.54% -8.16

> 原文证据（A29）：57.38%\), demonstrating that generation quality remains influential on synthesis-heavy tasks and precluding any general claim of reader independence.

作者对 LoCoMo 第 5 类的诊断显示：156 个失败项目中，155 个历史读取材料已包含全部标注正确轮次，且没有读取模型 token 预算截断；69 个错误答案包含对抗干扰字符串。作者没有将这些观察直接归因于某个模块，认为仍需配对反事实测试来区分拒答门控与读取模型生成行为。

> 原文证据（A30）：Across the 156 failed items, the historical Reader dossier already contained all annotated gold turns for 155 items, with zero reader token-budget truncations. Yet 69 of 156 incorrect answers contained the adversarial distractor string \(0 exact matches to the distractor; 0 matches to narrow explicit English abstention phrases\). While this indicates that missing annotated turns were rarely the bottleneck, separating abstention gating from Reader generation behavior requires paired counterfactual tests.

作者报告长文摘要失败具有“流畅但漏要点”的特征：MemoryAgentBench 的 100 项 infbench\_sum 摘要流畅度子指标达到 100%，但宏平均关键点召回仅为 35.91%；合并全部标注关键点后，恢复了 2,594 个中的 935 个。

> 原文证据（A30）：MAB infbench\_sum Long-Document Summarization \(F1 33.32%, n=100 \): Generated summaries achieved 100.00% on the rubric fluency sub-metric, while macro key-point recall was 35.91%. Pooling all annotated key points across the 100 summaries, 935 of 2,594 points were recovered \(36.04%\) and 1,659 were missed.

作者尚未确定多跳冲突失败的根因：90 个失败项目中，30 份读取材料包含至少四字符的合格参考答案字面匹配，60 份不包含；首跳桥接证据、次跳更新证据的可用性，以及检索、综合和版本传播各自的因果贡献均未测量。

> 原文证据（A31）：MAB CR-MH Multi-Hop Conflict Resolution \(10.00%, 90/100 failed\): Among the 90 failed items, 30 dossiers contained a qualifying literal reference-answer match \( \\geq 4 characters\) and 60 dossiers did not. Hop-level availability \(first-hop bridge vs. second-hop updated evidence\) and the respective causal contributions of retrieval, synthesis, and version propagation remain unmeasured.

作者对全部 156 个失败的 LoCoMo 第 5 类问题进行独立检索深度回放，K 从 20 增至 50、100 时，160 个标注轮次的覆盖率由 76.250% 升至 83.125%、88.125%；该实验只测轮次覆盖，没有记录延迟或下游回答分数，因此不能将覆盖改善等同于回答质量提升。

> 原文证据（A32）：Independently of the historical Reader pipeline, we replayed all 156 failed LoCoMo Cat 5 questions \(160 annotated gold turns\) directly against frozen binary 6fe5dc92 on isolated per-dialogue databases at K\\in\\\{20,50,100\\\} . This replay measured turn-level coverage only \(latency and downstream Reader score deltas were not recorded in this replay\). Annotated turn coverage increased monotonically from 76.250% \(122/160 at K=20 \) to 83.125% \(133/160 at K=50 \) and 88.125% \(141/160 at K=100 \), recovering +19 gold turns \(+11.875 pp, 19 questions improved, 0 lost\).

## 资料来源与阅读范围

- [LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents](https://arxiv.org/abs/2612.04831v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261207-0900/items/arxiv-a51b9b26e8de/original.md)。
