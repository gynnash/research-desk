---
schema_version: 1
topic: agent_memory
cycle_id: agent_memory-replay-20261223-2056-51337659317
backend: codex
review_policy: advisory_review
review_status: advisory
simulation: false
production_accepted: false
kind: codex_insight_report
title: 记忆找得更多，为什么仍可能答得更差
outcome: ready
---

> TEST：审阅意见随结果保留，尚未正式入库。

# 记忆找得更多，为什么仍可能答得更差

## 先看主要结论

这批四篇论文研究智能体如何把过去的信息转化为当前可用的证据，但分别处理不同障碍：RepeatMem补回查询范围内漏掉的会话；多智能体记忆不一致研究追踪证据在汇报中的丢失；RegimeCouncil决定过期事实是否应继续进入回答；GuardAgent把检测错误转成可复用规则。共同发现是，保存、检索、传递和使用记忆必须分别检查。检索改善不必然带来任务改善，使用更多记忆也可能增加错误；目前证据来自不同的受控任务，不能合成一张通用性能排行榜。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第1条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第4条引文被独立审阅判为未支持本段，请核对原文。

## 这些研究要解决什么问题

首先要区分三种看似相近的失败。范围完整查询要求找齐指定范围内的证据，例如汇总实验数量，遗漏一次记录就可能改变答案；已取回的内容却未必透露还有遗漏。协作文档审查还多一道交接：不同工作智能体各自读到了数字，负责人却可能只收到其中一条。事实过期则是另一问题：负反馈能说明旧记忆造成损失，却不提供新值，也不说明其他事实是否一起变化。因此，继续搜索、改进汇报和暂停使用旧事实，解决的是不同环节。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 方法怎样运作

RepeatMem通过提前建立访问路径减少漏检，而不改写宿主记忆。新会话到达时，模型提取项目、实体、动作等关键词，检查它们确实出现在会话中，再建立关键词对应会话的清单。提问时，模型查看全部索引词，把范围编译成包含且、或、非的受限表达式；解析器拒绝非法语法，并允许一次修复。系统保留部分匹配，按违反范围条件的数量排序，再用稀有词权重打破平局，最后与原检索排名融合。保留部分匹配很关键，因为所需证据可能散在多段会话中，不能要求每段独自满足全部条件。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

与补回会话不同，多智能体记忆不一致论文先提供诊断工具。作者在文档中保留数值A，并把指定位置改成B，制造可追踪冲突；分析器沿来源读取、工作汇报、负责人证据和最终报告四站检查两条陈述是否都出现。完整证据对召回率只衡量是否齐全，另用模型裁判判断报告是否明确指出冲突并正确比较数字。实验比较单智能体、自主委派和强制委派；强制委派同时划分文档并禁止负责人读取原文，因此不是仅增加助手的单变量实验。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

另外两篇都用反馈，但更新对象不同。GuardAgent在良性与恶意文本配对检测出错后，批量比较误报、漏报及原推理，修订文字规则；长期记忆保存历史案例，推理时检索相似的样本—标签对，并按当前规则重新解释，避免直接沿用旧推理。RegimeCouncil则不改事实，只决定是否注入：比较同题有记忆与无记忆的效用差，局部顾问追踪当前事实最近反馈，全局顾问汇总近期反馈，仲裁器仅在全局近期收益严格更高时覆盖局部建议。前者学习判别规则，后者管理事实尚未刷新时的使用风险。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 结果说明了什么

RepeatMem的主要检索实验覆盖LongMemEval-S的500题、BEAM排除无标准证据题后的355题，以及MemBench聚合切片的1000题，接入Mem0、A-Mem和LightMem。作者报告九组组合的前十项召回率及排序指标nDCG平均提高16.0和14.2个百分点；全部标准证据进入前十项的完整覆盖率仅八组改善。Mem0在LongMemEval上的完整覆盖率从17.8%升至80.0%，在MemBench上却仍为0%。下游用前五条会话回答，再由模型比较答案，平均胜率54.8%；这说明收益能部分传到回答端，但不是人工核验准确率，更不是完整性保证。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

协作研究揭示了更直接的指标脱节。作者在11项Harvey LAB尽职调查任务中植入73组数值冲突，三种模型各运行两遍，共198次执行，并采用近似等额生成支出。强制委派的来源证据对召回率为68.7%，高于单智能体的50.2%，冲突检出率却从16.2%降至13.2%；自主委派达到24.2%。强制委派已读齐的301对证据中，仅106对继续出现在工作汇报，保留率35.2%。这把主要可见损失定位在汇报环节，但分工、访问权限和模型运行框架同时变化，仍不能把下降全部归因于证据分散。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

GuardAgent的优势成立于有标签适配后的推荐文本检测。作者在Amazon乐器商品和Yelp商家数据上，仅保留可实施语义保持扰动且攻击成功的样本，按7∶3划分训练与测试。反思和最终检测采用GPT-5，适配动作采用GPT-3.5-turbo，批量与检索数量均为3。Amazon上，GuardAgent的召回率、误报率、F1分别为0.88、0.03、0.92，检索示例基线为0.79、0.05、0.86；Yelp上的F1为0.81，对照0.77。作者指出词级改写更难检测。因此，这些结果支持规则与案例互补，不能直接推成自然流量中的误报表现或无标签自学习能力。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

RegimeCouncil的收益依赖变化日程与反馈时机。作者用GPT-4o和Qwen3-30B-A3B缓存相同生成结果，在移除明确时间线索的LongMemEval更新流上比较路由策略。主要16事实、352次交互设置中，相对较强固定顾问，顾问分歧子集准确率提高5.2—7.3个百分点，全流仅提高2.0—2.3个百分点，部分全流置信区间包含零。延迟实验还反驳了无条件稳健的解读：16事实池延迟96步时，保守版分歧收益为负24.4个百分点；把局部未决情况交给全局顾问的RC-TD为正6.2个百分点。避免使用坏记忆与保留好记忆的覆盖率，存在实际取舍。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 放在一起如何理解

工程上更合理的组合是分别维护证据访问、交接保留和使用决策，而不是用一个检索分数包办。历史研究也提供了相邻证据：DebateGraph比较把冲突集合交给辩论者与提前只留赢家，说明下游可能需要看到分歧；但这不是本批协作任务的修复实验证据。成本同样要分层：RepeatMem在开源模型计时中每题1.2秒，相对全扫13.1秒更快，却慢于原生级联检索的0.02—0.12秒；RegimeCouncil的2.29微秒仅是本地路由耗时，后台配对评估仍可能产生生成成本。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第1条引文未在本批已采集原文中逐字找到，请核对出处或文字提取结果。

## 哪些边界不能忽略

这些论文尚未组成完整的记忆生命周期方案。RepeatMem不能直接表达顺序、数值比较或关系约束，关键词关联还可能放大隐私风险；协作研究只测人工植入的数值冲突，并累计记录证据出现，不能保证两条陈述曾同时可用；GuardAgent仍需验证较弱监督、解释忠实性和部署扩展；RegimeCouncil主要对单项事实作使用决策，多条记忆的贡献归因仍是后续工作。本报告依据采集原文分析，未复现实验；本批抽取正文明确移除了附录，因此不能把正文中的理论陈述当作已独立核验的完整证明。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第6条引文未在本批已采集原文中逐字找到，请核对出处或文字提取结果。

## 研究洞察：记忆系统可能需要按判断所需的证据组交接

RepeatMem保留部分匹配，是因为答案证据可能分散在多段会话；协作研究则发现，集体找齐的冲突对经常在汇报时残缺。据此推测，检索和交接若始终以孤立片段为单位，会反复破坏计数、更新判断和冲突比较所需的组合关系。

系统可以尝试把同一问题所需的候选证据组成带来源的交接单元，并标明尚缺哪些部分。其价值应通过固定证据内容、只改变汇报组织方式来验证；另一种解释是负责人缺乏比较能力，即使证据成组到达也未必改善结果，而且真实任务通常没有预先已知的完整证据清单。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 研究洞察：可复用的记忆内容与可复用的使用许可应分开更新

GuardAgent保留历史样本与标签，却不直接复用可能过时的推理；RegimeCouncil保留事实记录，同时动态决定是否注入。两者共同提示：一条记录仍值得保存，不等于它当前值得被模型采纳。据此推测，事实内容、历史解释和使用状态采用不同更新节奏，可能比统一覆盖或统一遗忘更稳妥。

这种分离有望让系统暂停危险使用，同时保留审计和恢复依据。但它依赖可靠反馈，也可能增加状态复杂度；应比较统一更新与分离更新在反馈稀疏、反复变化及多条记忆共同影响结果时的错误率和维护成本，不能由两篇不同任务的结果直接认定组合方案有效。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

## 原文依据

<details>
<summary>展开查看引文及核验状态</summary>

- **导读第1段第1条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：We introduce RepeatMem, an attachable retrieval module that materializes reusable, query-independent key-to-session access paths as sessions arrive.
- **导读第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Pooled across three models with comparable generation spending, requiring delegation increases retrieval of both conflicting claims from 50.2% to 68.7% relative to single-agent execution, yet conflict detection falls from 16.2% to 13.2%.
- **导读第1段第3条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：propose RegimeCouncil, a lightweight router that arbitrates between a fact-local advisor and a store-wide advisor without retraining the LLM.
- **导读第1段第4条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：GuardAgent continually learns and self-evolves to adapt to unseen threat patterns while generating explainable reasoning traces and outcomes.
- **问题与背景第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：However, iteration does not resolve C2: if omitted evidence leaves no trace in the retrieved documents, the system cannot know that another search is necessary.
- **问题与背景第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：As Figure 1 illustrates, a worker can accurately summarize its assigned documents yet omit a claim needed to detect a conflict with another worker’s findings.
- **问题与背景第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：a delayed complaint, thumbs-down, or failed task reveals that acting on a stored record hurt, without yet providing the replacement value.
- **方法与机制第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：RepeatMem attaches to an existing AML without modifying M\_\{t\}
- **方法与机制第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：\\mathrm\{LLMCompile\}\(q,\\mathcal\{I\}\_\{t\}\) generates \\pi\_\{q\} by examining all keys in \\mathcal\{I\}\_\{t\} .
- **方法与机制第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：Expressions outside this restricted language are rejected, and the LLM is prompted once to repair invalid expressions.
- **方法与机制第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：Second, Logic Ranking ranks these candidates by their logical distance to the nearest satisfying condition, retaining partial matches since the evidence required by a query may be distributed across multiple sessions.
- **方法与机制第2段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Source Reads captures endpoints visible in source-tool outputs; Worker Reports captures outgoing worker messages and completion reports, including peer-directed messages. Lead Evidence combines incoming evidence with the lead’s permitted source reads. Final Report contains endpoints in the selected, graded deliverable.
- **方法与机制第2段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Judge Pass requires both criteria, including an explicit flag for the specified conflict; its rate measures conflict detection.
- **方法与机制第2段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：In our document tasks, this policy combines mandatory delegation, partitioned source assignments, and restricted lead access.
- **方法与机制第3段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：Patterns that consistently appear in omitted adversarial content are strengthened, while patterns frequently observed in benign content are suppressed or qualified.
- **方法与机制第3段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：Since some components \(e.g., reasoning traces\) are inherently time-dependent and reflect past decision contexts that may no longer be consistent with the current policies, they are not directly suitable for retrieval at inference time. Therefore, we rely on example–label pairs as stable retrieval units to provide concrete evidence to complement the abstract policies.
- **方法与机制第3段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：the governor applies an asymmetric rule that keeps the safer Local default unless Global demonstrates strictly positive recent net gain
- **结果与比较第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：For LongMemEval Wu et al. \(2025\), we use all 500 questions from the cleaned LongMemEval-S split, treating each original session as a retrieval document; each query has one to six oracle documents.
- **结果与比较第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：45 queries without predefined oracle sessions are excluded from retrieval evaluation.
- **结果与比较第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：covering the roles and events branches \(yielding 1,000 questions\).
- **结果与比较第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：Recall@10 and nDCG@10 increase in all nine benchmark–baseline combinations, with average gains of 16.0 and 14.2 percentage points, respectively.
- **结果与比较第1段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：31.6 27.4 17.8 15.4 13.8 6.8 8.3 11.0 0.0 + RepeatMem \(ours\) 90.3 71.6 80.0 45.6 32.3 28.7 31.6 34.1 0.0
- **结果与比较第1段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：Across all evaluated settings, RepeatMem consistently outperforms the native baselines, achieving win rate greater than 50% with an average of 54.8%.
- **结果与比较第2段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：We construct 73 controlled numerical conflicts across 11 Harvey LAB document-review tasks
- **结果与比较第2段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Each model runs each policy twice on all 11 tasks, yielding 198 task executions and 1,314 conflict observations.
- **结果与比较第2段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Pooled across models and runs, Required increases Source Reads Pair Recall to 68.7%, compared with 50.2% under None, but Judge Pass falls from 16.2% to 13.2% \(Figure 3b\). Optional reaches 62.8% Source Pair Recall and 24.2% detection.
- **结果与比较第2段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Of the 301 pairs present at Source Reads, 106 also appear in Worker Reports \(35.2%\).
- **结果与比较第2段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Required combines mandatory delegation, partitioned source assignments, and restricted lead access, while model families use different SDKs.
- **结果与比较第3段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：we focus on benign–malicious pairs where semantics-preserving perturbations are feasible and attacks are successful, ensuring effective learning and evaluation.
- **结果与比较第3段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：We use a 7:3 train–test split while maintaining balanced sample sizes across all attack categories
- **结果与比较第3段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：both the number of retrieved memories and the batch size are set to 3.
- **结果与比较第3段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：Retrieval-based ICL 0.87∗ 0.79∗ 0.05 0.21∗ 0.94 0.86∗
- **结果与比较第3段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：GuardAgent 0.93 0.88 0.03 0.12 0.97 0.92
- **结果与比较第3段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：GuardAgent 0.84 0.68 0.01∗ 0.32 0.99∗ 0.81
- **结果与比较第3段第7条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：In contrast, performance on word-level attacks is relatively lower
- **结果与比较第4段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：We test GPT-4o and Qwen3-30B-A3B \(Qwen, about 3B active parameters\), caching completions per item once so all policies observe identical generations.
- **结果与比较第4段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：we remove explicit temporal cues with a deterministic lexical filter and govern validity changes through a hidden schedule.
- **结果与比较第4段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：by +5.2 to +7.3 disagreement-slice points \(+2.0 to +2.3 full-stream\)
- **结果与比较第4段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：+2.3 \[–0.3, 4.0\]
- **结果与比较第4段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：16-key pool \(refresh 96\) RC +5.8 +3.6 –1.2 –4.9 –11.1 –24.4 RC-TD +8.3 +7.7 +6.9 +5.9 +10.4 +6.2
- **综合判断第1段第1条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-0921-51217571558/items/arxiv-53d1888f4bc0/original.md)：Surface returns the whole ranked set with provenance attached and leaves adjudication to the agents.
- **综合判断第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：Cascading methods are fastest at 0.02 – 0.12 seconds per query
- **综合判断第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：RepeatMem reduces this cost to 1.2 seconds per query, providing a 10.9 \\times speedup over full-scan.
- **综合判断第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：an off-the-critical-path background response without memory is evaluated against that same feedback signal
- **综合判断第1段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：2.29 µs of CPU time per decision.
- **适用边界第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：does not directly express richer predicates such as ordering, numerical comparison, or relational constraints.
- **适用边界第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：it may make sensitive information easier to identify or infer by linking otherwise fragmented memory contents.
- **适用边界第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：The profiler measures cumulative evidence presence; tracing when both claims become jointly available would extend this analysis.
- **适用边界第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：Future work will further improve explanation faithfulness, robustness under weaker supervision, and deployment scalability.
- **适用边界第1段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：multi-step tool trajectories requiring credit assignment across multiple retrieved memories from a terminal task outcome
- **适用边界第1段第6条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：已从模型输入中移除可识别的参考文献、致谢和附录。
- **洞察：记忆系统可能需要按判断所需的证据组交接第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)：retaining partial matches since the evidence required by a query may be distributed across multiple sessions.
- **洞察：记忆系统可能需要按判断所需的证据组交接第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Of the 301 pairs present at Source Reads, 106 also appear in Worker Reports \(35.2%\).
- **洞察：记忆系统可能需要按判断所需的证据组交接第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)：Supplying identical evidence while varying which agents receive it would help separate the effect of distribution from retrieval difficulty.
- **洞察：可复用的记忆内容与可复用的使用许可应分开更新第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)：Therefore, we rely on example–label pairs as stable retrieval units to provide concrete evidence to complement the abstract policies.
- **洞察：可复用的记忆内容与可复用的使用许可应分开更新第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：the agent must decide whether to inject that record under hidden validity.
- **洞察：可复用的记忆内容与可复用的使用许可应分开更新第3条（待核实）** · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)：trading a marginal increase in exposure for higher cold-start coverage under long delays

</details>

## 参考资料

- [GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation](https://arxiv.org/abs/2611.22274v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)
- [RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory](https://arxiv.org/abs/2612.34253v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-b3c029bf0fd6/original.md)
- [Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents](https://arxiv.org/abs/2611.22245v3) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-8ebf6eb64b07/original.md)
- [RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents](https://arxiv.org/abs/2611.22113v4) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-9a878fae4ab1/original.md)
- [Surfacing Disagreement Beats Resolving It: A Gated Ablation Study of Provenance-Weighted Memory for Multi-Agent Debate](https://arxiv.org/abs/2611.22461v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-replay-20261223-0921-51217571558/items/arxiv-53d1888f4bc0/original.md)

## 内容完整性提示

- 协作研究遗漏了影响核心结论的同案例对照。R3 §4.4报告：由同一工作智能体读到两条证据时，强制委派检出率为34.2%，对应单智能体为22.5%；证据分散时则为10.0%对18.9%。报告只给总体下降和汇报保留率，未呈现委派效果随证据分布反转的关键结果，也未说明这些分组来自观察到的行为而非随机分配。
- RegimeCouncil遗漏了区分动态仲裁与简单冷启动回退的关键对照。R4 §4.3表4显示，在54事实的Sync-Multi设置中，无仲裁器的局部顾问加冷启动回退准确率为66.3%，完整方案为94.2%；Sync-Switch中的有害暴露分别为91次与37—40次。缺少这项比较，读者难以理解为什么仅在局部未决时转交全局仍不够，以及仲裁器针对哪类变化发挥作用。
- RepeatMem强调部分匹配机制，却遗漏了直接验证该机制的关键对照和词法检索例外。R2表7中，不加IDF时，严格匹配改为Hamming部分匹配使nDCG@10从51.1%升至58.6%、完整覆盖率从28.1%升至35.4%；这是RepeatMem单独运行、跨三个基准平均的设置。表8还显示BEAM上单独BM25的nDCG@10为47.1%，高于单独RepeatMem的39.5%。这些结果有助于区分部分匹配的贡献、与宿主融合的收益及其适用边界。
