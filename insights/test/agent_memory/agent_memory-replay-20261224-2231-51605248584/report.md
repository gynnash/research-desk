---
schema_version: 1
topic: agent_memory
cycle_id: agent_memory-replay-20261224-2231-51605248584
backend: codex
review_policy: advisory_review
review_status: advisory
simulation: false
production_accepted: false
kind: codex_insight_report
title: 保存完整历史不等于有效记忆：找回细节、压缩读取与正确计权需要分别解决
outcome: ready
---

> TEST：审阅意见随结果保留，尚未正式入库。

# 保存完整历史不等于有效记忆：找回细节、压缩读取与正确计权需要分别解决

## 先看主要结论

这批材料共同研究智能体怎样以较低成本使用不断增长的历史，但答案落在不同环节。GrepMem 用完整日志补救摘要遗漏；MemFolder 先合并记录，再压缩每组内容；RAA 将历史渲染为图片，按当前决策的重要性调整清晰度；证据融合研究则发现，即使模型完全遵守每个来源只算一次的规则，判断也可能变差。共同启示是，记忆质量不能只看保存量或压缩率，还要检查信息能否找回、能否读清、是否被正确使用。这些结果来自不同受控任务，不能拼成统一的性能排名，也尚未验证完整的跨会话记忆生命周期。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第4条引文被独立审阅判为未支持本段，请核对原文。

## 这些研究要解决什么问题

首先要分清工作上下文与外部记忆：前者是模型当前直接读取的内容，后者可以保留暂时不读的历史。困难在于，压缩时往往不知道未来需要哪个细节；但保存更多记录又扩大检索空间，合并记录还可能让每次取回的文本更长。因此，GrepMem 主要解决被摘要省略的信息还能否恢复，MemFolder 主要解决已建记忆库怎样缩小，两者不是互相否定。它们也不只是对外部知识文档做检索，而是在管理智能体过去的交互或由交互生成的记录。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 方法怎样运作

GrepMem 把有损摘要和无损存档分开：每条消息、工具调用、返回内容及摘要都追加到文本日志；上下文接近上限时生成摘要，从原始提示、任务和摘要继续。首次压缩后，智能体可调用 grep\_history，用正则表达式，也就是文本匹配规则，查找旧内容。工具返回命中行、周边内容及原位置，支持分页和只计数。方法不需要向量索引或额外模型，但智能体必须想出能匹配原文的搜索词。作者用同一任务奖励联合训练行动、摘要与检索，没有单独标注正确搜索式；所谓无损只保证存档不丢内容，不保证每次都能找对。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第1条引文被独立审阅判为未支持本段，请核对原文。

MemFolder 改写的是检索前的持久记录。RecordFolder 先统一同一实体的不同称呼，再挑选兼顾代表性和互补性的锚点作为组代表；其余记录先按语义相似度归组，再结合共享实体和时间关系修正。匹配算法限制每条记录最多连接一个前驱和后继，形成不分叉的时间链，最后由模型按时间顺序合并。ContextFolder 复用这些组，却重新读取组内原始记录：先提取事实并生成核查问答，再按比例预算编码日期、状态变化和否定等内容，最后让看不到原文及参考答案的盲读器尝试恢复事实，依据反馈改写。它检查压缩后的可恢复性，而非证明全部原文信息都保留。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第1条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第2条引文被独立审阅判为未支持本段，请核对原文。

RAA 则保留历史，只改变每一步看得多清楚。它为过去交互保存不变的原始图片，用任务说明和最新交互查询一个小型相关性模型，再把分数映射成各张图片的缩放比例；每次都从原始图片缩放，旧内容以后可以重新放大，最新交互保留为文本。训练先让估计器学习教师判断的决策相关性，再通过强化学习平衡原动作的一致性与视觉 token 节省，主智能体始终冻结。这里的 token 是模型处理输入的单位；降低分辨率能减少视觉 token，也会让文字更难辨认。训练目标因此是尽量保持原决策，而非直接优化最终任务成功。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第2条引文被独立审阅判为未支持本段，请核对原文。

证据融合论文提醒，记忆读出来以后还存在计权问题：复制或改写不增加信息，但同源且带独立噪声的新报告仍可能增加证据。作者构造两个来源、每源三条报告的二元状态任务，固定单条可靠性为0.65，改变同源依赖程度，并公开生成参数以计算精确后验，即给定全部报告后的正确条件概率。实验比较原始呈现、来源分组、每源只取最早报告的指令，以及提醒同时避免多算和少算的说明。指标把遵从规则与判断改善分开：后者用回答概率到精确后验的平方距离衡量，原始距离减去指令后距离才是收益。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第1条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第2条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

## 结果说明了什么

GrepMem 的优势集中在摘要难以保留的精确细节。作者分别训练 Qwen3.5-9B 的五种策略，统一使用32,768 token 上下文和交互预算。ContextBench 在输入结束后才给问题，测试33K至968K token 的键值记录和服务日志；强化学习后，GrepMem 的精确查值、日志回答准确率分别为97.4%和95.3%，摘要与遮蔽基线仅为6.6%至20.7%。但不能据此声称它全面胜过结构化记忆：MemGPT 在键值任务为99.9%，高于 GrepMem；GrepMem 的突出优势在日志查找与计数，MemGPT 该项为50.0%。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

完整存档的价值取决于任务，而不只是问题是否提前可见。BCP-Multi 在十万文档语料上，把三道已知问题放在同一会话、60轮内回答；GrepMem 达到46.9%准确率，比摘要方法 SUPO 高8.8个百分点。但 AMA-Bench 流式轨迹问答中，两者只差0.9个百分点，超过上下文长度的轨迹子集也未显示显著收益；GrepMem 却用了 SUPO 的2.3倍 token。作者解释，这类问题更多涉及摘要能够保留的因果和状态变化。因此，需要恢复精确旧细节时值得检索，不意味着所有历史推理都值得反复搜索。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

MemFolder 的结果支持分别压缩记录数量和内容长度，但不支持压缩没有损失。实验从相同记忆库出发，合并使用 gpt-4o-mini，取三次运行平均。在 Mem0 的 LoCoMo、LongMemEval、PersonaMem 三基准上，RecordFolder 减少50%记录后保留原平均准确率的99.0%，MemForest 为97.1%；换到 MemOS，同样减少一半记录只保留91.0%。再加 ContextFolder 后，LoCoMo、LongMemEval 分别得到56.6%、51.8%准确率，每条12.31、13.40 token；它进一步节省文本，却低于仅做记录合并的59.3%、55.0%。因此，记录保留率、准确率保留率和文本节省率必须分开解释。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第5条引文被独立审阅判为未支持本段，请核对原文。

RAA 的主要证据来自 ClawGym-Bench 的200个长任务，质量采用代码验证与评分规则结合的平均分，成本统计整项任务累计历史 token。以冻结的 Qwen-3.8-27B 为例，完整历史基线为78.23分、89,733 token，RAA 为78.69分、38,169 token，历史 token 减少57.5%；另两个未参与训练的模型也有超过一半的节省。消融说明关键不是一味缩图：统一缩放从1.00降到0.70时，成本从约47,800降到36,200 token，分数也从77.22降到75.81。文字识别错误仍存在；按相关性保留五段完整文本可得78.98分，但需约61,100 token。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第2条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

融合实验最有警示性的结果是，遵从来源规则不等于更准确。在2,976个合成世界中，依赖程度为零时，Opus 与 Sol 在各744例中全部符合每源取首条规则，后验平方失配却增加约0.044；Luna 仅165例遵从，反而获得0.0140收益，95%区间为0.0064至0.0219。原因是同源标签并不等于报告完全重复，取首条会丢掉独立增量。Haiku 的收益从零依赖时的−0.0295变为完全依赖时的0.0302，进一步说明同一指令是否有益，取决于依赖程度和模型原本的融合能力。这些属于已测配置的描述性结果。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第1条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第2条引文被独立审阅判为未支持本段，请核对原文。

## 放在一起如何理解

综合来看，较合理的工程方向是分别测量存档、检索、呈现和融合，再决定哪些层值得增加复杂度。历史材料 RepeatMem 已指出，取回内容未必暴露遗漏，系统可能不知道自己没有找全；本批则进一步展示，找回后仍可能因分辨率不足或计权规则错误而失败。成本也必须保持各自口径：GrepMem 统计全部模型调用的输入输出，MemFolder 测记录长度和检索延迟，RAA 主要统计历史输入。历史 EffiMem 还指出，改写早期内容可能使缓存失效。因此，压缩率无法直接换算成端到端费用或响应加速。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 哪些边界不能忽略

这些论文都留下影响部署判断的缺口。GrepMem 只测一个主模型，词面搜索难以处理缺少明确搜索线索的内容；MemFolder 的核查依赖模型先提取哪些事实，且选择规则明确允许为缩短文本而遗漏必保事实；RAA 保留原始图片，因而没有解决持久存储增长，也不能恢复上游已删除的内容。融合研究每次使用全新上下文，不带工具或记忆，并公开来源生成参数，尚未验证真实记忆库中未知相关性和错误来源映射的情形。本次阅读的是已采集抽取文本，不能视为实验复现；持续更新、事实冲突、主动遗忘与跨会话个性化仍需另外验证。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第5条引文被独立审阅判为未支持本段，请核对原文。

## 研究洞察：压缩后的按需回查，可能比统一提高记忆保真度更划算

原文观察是，GrepMem 对精确查值和日志计数帮助很大，对因果轨迹问答却收益有限；RAA 又证明，可以保留原始材料，只降低当前读取精度。据此推测，系统可以先读紧凑表示，在缺少精确数字、日期或状态依据时，再搜索原文或提高局部清晰度，而非让所有历史长期占据高成本上下文。

这意味着下一步应研究回查触发条件，而不只比较压缩算法。替代解释是，收益主要来自基准题型，部署中模型未必能识别自己缺少证据。可验证的问题是：固定原始存档、最终任务和总费用后，按需回查能否同时减少无效检索，并保持精确事实题的正确率；目前这些论文没有联合验证这一流程。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 研究洞察：记忆压缩应保留来源内部的证据差异，而非仅保留一个来源标签

MemFolder 会把相关记录合成同一检索单元，而融合实验表明，同源新报告与复制品的信息增量不同。据此推测，如果合并后只留下平滑叙述和来源标签，读取器可能无法区分重复表达、独立观察和状态变化；文本虽然更短，证据计权却可能更差。这不是两篇论文已经证实的联合效应，而是由它们的机制接口推出的风险。

对系统设计的意义是，压缩时可考虑保留每项事实对应的原始记录、时间与重复关系，再让读取器按任务使用。替代解释是，这些标记会增加长度，模型也未必善用；融合实验公开依赖参数，真实记录并无同等条件。应在固定来源集合和文本预算下，比较保留与去掉这些差异后，冲突判断及概率校准是否变化。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第2条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

## 原文依据

<details>
<summary>展开查看引文及核验状态</summary>

- **导读第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：In GrepMem, summaries provide context for ongoing reasoning, while the lossless log preserves all details omitted during compaction.
- **导读第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：We introduce MemFolder, a structure-guided memory folding framework that sequentially reduces record count and context length.
- **导读第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：RAA renders past interactions as images and dynamically adjusts their resolution at every step according to their relevance to the agent’s upcoming decision, preserving fine-grained information for critical interactions while reducing visual-token consumption for less relevant ones.
- **导读第1段第4条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：full agreement can come with a loss, and near-zero agreement with a gain.
- **问题与背景第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：An identifier or fact encountered early may become relevant only after several later searches, making it difficult to decide which details to retain when reducing context.
- **问题与背景第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：A larger record count requires more storage, increases the size of the index, and expands the retrieval search space. Once the records have been retrieved, their combined context length determines how much memory text the agent processes per query.
- **方法与机制第1段第1条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：an append-only log preserves all interactions, including messages, tool calls, outputs, and summaries, making the interaction history lossless: nothing is discarded, even after the working context is compacted.
- **方法与机制第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：The tool searches the persistent history log using case-insensitive regular expressions. By default, it returns matching lines in chronological order, with surrounding context and their original locations in the history, enabling recovery of details omitted during compaction.
- **方法与机制第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：jointly optimizing task actions, context summarization, and memory retrieval through a shared episode-level reward, without separate supervision for summaries or grep queries.
- **方法与机制第2段第1条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：RecordFolder maps N records to K units by grounding entities, selecting complementary anchors, and refining assignments with entity-aware affinity and temporal links. Hungarian matching restricts these links to non-branching chains. An LLM then consolidates each multi-record group chronologically, while singleton records remain unchanged.
- **方法与机制第2段第2条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：ContextFolder compresses the original records within each assigned group guided by a target fraction of source tokens, without changing group membership. A planner labels facts by importance and inferability and prepares QA checks. A compressor generates candidate encodings, and a blind verifier tests whether a reader can recover the facts from the encoding alone.
- **方法与机制第3段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：Each resizing starts from the canonical image rather than its last rendering, so that every interaction is perceived at a resolution commensurate with its current relevance.
- **方法与机制第3段第2条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：In the first stage, the relevance estimator is fine-tuned to match the relevance scores assigned by a teacher model on high-scoring trajectories. In the second stage, the estimator and the mapping are jointly calibrated with reinforcement learning, which rewards preserving the agent’s original decisions with fewer visual tokens.
- **方法与机制第3段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：At inference time, each past interaction is resized to its predicted scale, except for the latest one, which forms the query and is kept as text.
- **方法与机制第4段第1条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：A noisy report from a shared source has a finite increment, so counting once discards some evidence, and an instruction can err by over-counting or over-discounting.
- **方法与机制第4段第2条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：a binary state is reported by two sources through three child reports each. The prompt discloses the generating parameters by design
- **方法与机制第4段第3条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：Paired gain is MR − MCO, the fall in mismatch with b relative to the receiver's own R answer, where M is the natural-distribution weighted mean squared distance from b.
- **结果与比较第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：All strategies use a 32,768-token context window and the same interaction budgets.
- **结果与比较第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：We evaluate input sequences ranging from 33K to 968K tokens across 11 length levels, with four random seeds per level.
- **结果与比较第1段第3条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：MemGPT 39.9 46.4 45.4 99.9 50.0 56.3 GrepMem 46.9 46.3 46.1 97.4 95.3 66.4
- **结果与比较第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：After RL, GrepMem achieves 97.4% accuracy on KV Store and 95.3% on Log Triage, compared with just 6.6–20.7% for SUPO and Masking.
- **结果与比较第2段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：All three questions are provided together in the initial prompt and are answered together within 60 turns over the original 100K-document corpus.
- **结果与比较第2段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：On BCP-Multi, the RL-trained GrepMem achieves 46.9% accuracy, outperforming SUPO by 8.8 percentage points and MemGPT by 7.0 points.
- **结果与比较第2段第3条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：GrepMem’s lead over SUPO narrows from 4.1 points before RL to 0.9 points after RL. Even on trajectories exceeding the context window, the gain is not statistically significant.
- **结果与比较第2段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：The notable exception is AMA-Bench stream, where GrepMem uses 2.3× as many tokens as SUPO for a small improvement in accuracy and calls grep roughly 19 times per trajectory.
- **结果与比较第3段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：We use gpt-4o-mini for memory node merging.
- **结果与比较第3段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：All experimental results are averaged over three runs.
- **结果与比较第3段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：At 50% reduction, it retains 99.0% of original performance, compared with 97.1% for MemForest.
- **结果与比较第3段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：On MemOS, it retains 91.0% and 84.8% of original performance with 50% and 70% fewer records.
- **结果与比较第3段第5条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：Merging 59.3 55.0 57.2
- **结果与比较第3段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：The full model achieves 56.6 and 51.8 accuracy with 12.31 and 13.40 tokens per record on LoCoMo and LongMemEval.
- **结果与比较第4段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：We primarily evaluate Resolution as Attention on ClawGym-Bench \[1\], a long-horizon benchmark comprising 200 agentic tasks across six categories.
- **结果与比较第4段第2条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：78.23 89733 12561
- **结果与比较第4段第3条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：78.69 38169 \( \\boldsymbol\{\\downarrow\} 57.5%\)
- **结果与比较第4段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：reducing the history tokens per task by 57.5%, 51.5%, and 55.9% on Qwen-3.8-27B, Qwen-3.6-27B, and Kimi-K3, respectively.
- **结果与比较第4段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：Decreasing s from 1.00 to 0.70 reduces the tokens per task from 47.8K to 36.2K at the cost of a drop in average score from 77.22 to 75.81
- **结果与比较第4段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：Increasing k from 3 to 5 raises the average score from 77.63 to 78.98 but inflates the tokens per task from 42.6K to 61.1K
- **结果与比较第5段第1条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：At δ = 0, claude-opus-5-5 and gpt-6.1-sol agreed with the rule within 0.001 in 744 of 744, and the instruction raised their posterior mismatch by 0.044; gpt-6-luna agreed in 165 of 744 and gained 0.0140 \(95% interval 0.0064 to 0.0219\); claude-haiku-5-5's gain moved from −0.0295 \(δ = 0\) to +0.0302 \(δ = 1\) \(descriptive\).
- **结果与比较第5段第2条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：A noisy report from a shared source has a finite increment, so counting once discards some evidence
- **综合判断第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：Iterative retrieval also cannot reliably detect omissions when the retrieved context provides no indication that relevant evidence is missing.
- **综合判断第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：We report total token cost across all model calls, including summarization and recall
- **综合判断第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：Figure 4 reports retrieval latency across three text-based and two multimodal settings.
- **综合判断第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：To quantify token cost, we report the average values of two metrics across all tasks: \(1\) the total number of history tokens consumed and \(2\) the peak number of history tokens in a single agent call.
- **综合判断第1段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-20261214-0900/items/arxiv-7f57e3575913/original.md)：Retaining fewer historical tokens does not necessarily reduce inference cost, since memory edits may invalidate cached context.
- **适用边界第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：Our evaluation focuses on controlled benchmarks and a single model, leaving open how GrepMem generalizes to broader agent settings.
- **适用边界第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：GrepMem also relies on lexical search, which may be less effective when relevant information cannot be identified through explicit search patterns.
- **适用边界第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：If the selected encoding is no shorter than S\_\{G\} , we use the shortest candidate below S\_\{G\} , even if it misses required facts.
- **适用边界第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：The canonical images are thus preserved throughout the task, while their perception adapts at every step.
- **适用边界第1段第5条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：Each request is the full rendered prompt as a user message in a fresh context, with no study-supplied system message, tools or memory.
- **适用边界第1段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：Disclosure separates evidence weighting from the estimation of source reliability and correlation
- **洞察：压缩后的按需回查，可能比统一提高记忆保真度更划算第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：These results suggest that the value of lossless recall depends more on whether a question requires details omitted by summarization than on when the question is revealed.
- **洞察：压缩后的按需回查，可能比统一提高记忆保真度更划算第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)：Each resizing starts from the canonical image rather than its last rendering
- **洞察：压缩后的按需回查，可能比统一提高记忆保真度更划算第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)：GrepMem uses 2.3× as many tokens as SUPO for a small improvement in accuracy
- **洞察：记忆压缩应保留来源内部的证据差异，而非仅保留一个来源标签第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)：An LLM consolidates each multi-record group in one call, reading members chronologically and resolving relative dates from their timestamps.
- **洞察：记忆压缩应保留来源内部的证据差异，而非仅保留一个来源标签第2条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)：A noisy report from a shared source has a finite increment, so counting once discards some evidence, and an instruction can err by over-counting or over-discounting.
- **洞察：记忆压缩应保留来源内部的证据差异，而非仅保留一个来源标签第3条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-20261109-0900/items/arxiv-e05d9eb84420/original.md)：Address representations should be compact, discriminative, and broad enough to support reliable recall, whereas reader evidence should preserve relevant qualifications, connect complementary facts, and avoid unnecessary context.

</details>

## 参考资料

- [Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.25123v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-71ceb4b6707d/original.md)
- [MemFolder: Structure-Guided Memory Folding for Efficient Agent Memory Management](https://arxiv.org/abs/2611.26427v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-fae7c4756d09/original.md)
- [Double counting in LLM evidence fusion: exact posteriors separate rule compliance from posterior gain](https://arxiv.org/abs/2611.27138v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-b428be3094dc/original.md)
- [Resolution as Attention for Efficient Agent Memory Perception](https://arxiv.org/abs/2611.24422v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)
- [RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory](https://arxiv.org/abs/2612.34253v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)
- [EffiMem: Efficient Multimodal Agent Memory through Joint Fidelity and Cache Optimization](https://arxiv.org/abs/2612.08451v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-20261214-0900/items/arxiv-7f57e3575913/original.md)
- [From Memory Hits to Answerable Evidence: Query-Conditioned Memory Compilation for Long-Term Agent Memory](https://arxiv.org/abs/2610.23313v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-20261109-0900/items/arxiv-e05d9eb84420/original.md)

## 内容完整性提示

- MemFolder 的结果段缺少 ContextFolder 与其他内容压缩方法的关键对照，读者只能看到相对不压缩内容时的损失，无法判断该方法的比较优势。R2 §4.2 给出：在 RecordFolder 减少50%记录后的 LongMemEval 设置中，ContextFolder 为51.8%准确率、13.4 token/条，BabelTele 为45.8%、17.2 token/条；相对 LLMLingua-2，ContextFolder 在 LoCoMo、LongMemEval 上分别提高12.2、4.0个百分点，代价是每条约增加1.5 token。
- 融合实验没有解释“遵从”的操作定义及统计口径，却将744/744表述为全部符合规则。R3 §4.1 明确这只是回答概率与规则输出相差不超过0.001；遵从次数来自配额样本，风险和收益则按自然分布加权。R3 §6.2 还指出 Luna 的165次匹配中164次发生在规则输出等于先验时。这些缺项影响读者理解数值匹配与实际执行规则的区别。
- 融合实验列出了来源分组和依赖提示两种对照，却未报告它们的结果，遗漏了判断问题究竟来自来源呈现还是强制取首条规则的重要比较。R3 §5 报告来源分组的端点效应差为0.0004，95%区间为−0.0023至0.0031，未检出差异；在来源分组及依赖提示条件下，Opus、Sol 至少在2970/2976个世界中仍接近精确后验。
