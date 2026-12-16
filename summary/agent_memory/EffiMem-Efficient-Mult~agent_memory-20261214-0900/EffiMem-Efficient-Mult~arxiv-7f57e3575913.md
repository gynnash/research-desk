---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261214-0900
title: 'EffiMem: Efficient Multimodal Agent Memory through Joint Fidelity and Cache
  Optimization'
source_url: https://arxiv.org/abs/2612.08451v1
source_id: paper-6405a720-92b3-4cdc-8b29-b33583cc0906
collection_original: collection/agent_memory/agent_memory-20261214-0900/items/arxiv-7f57e3575913/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-14T15:38:02.894082+00:00'
---

# EffiMem: Efficient Multimodal Agent Memory through Joint Fidelity and Cache Optimization

EffiMem 采用离线训练与校准、在线规划与执行的流程：离线适配压缩表示并校准替换损失和服务成本模型，在线在记忆与上下文预算内联合选择历史表示及改写边界；历史观察槽位和周边交互保持完整，当前观察始终保留完整保真度。

> 原文证据（A11）：The framework follows an offline-to-online workflow. Offline, visual adaptation prepares representations for different compression levels, after which a fixed reader is used to calibrate replacement-loss and serving-cost models. Online, these models jointly guide the selection of historical representations and their rewrite boundary under memory and context budgets. Finally, an in-place executor applies the selected modifications while preserving reusable cached prefixes and sharing suffix reconstruction. Throughout this process, historical observation slots and their surrounding interactions remain intact, and the current observation is retained at full fidelity.

历史观察的表示层级包括完整视觉加源文本（Full+T）、紧凑视觉特征加相同源文本（VISk+T）、纯源文本（Text）和来源占位符（PH）。各视觉层级共享源文本，以区分视觉保真度与文本可用性的影响；占位符仅保留来源身份，不保留观察载荷。

> 原文证据（A12）：Each historical observation o\_\{i\} , i\<t , retains its original slot and source identity, with representations ranging from full visual evidence and source text \(Full+T\) to compact visual features with the same text \(VISk+T\), source text alone \(Text\), and provenance placeholders \(PH\). Here, T\_\{i\} denotes available source-derived information, such as GUI text or extracted document text. Sharing the same T\_\{i\} across visual levels isolates visual fidelity from text availability, while placeholders preserve source identity without retaining the observation payload.

压缩条件视觉适配在视觉编码器后部引入轻量 LoRA，冻结原始视觉权重、原生 merger 和语言解码器；训练时通过固定的因果分配器，在不同历史预算下混合采样完整图像、紧凑视觉特征、源文本及占位符，并加入完整历史样本。

> 原文证据（A13）：We introduce lightweight LoRA parameters \\phi into late vision blocks, while the original vision weights, native merger, and language decoder remain frozen \[9\].

> 原文证据（A13）：A fixed causal allocator samples historical representation assignments s across different memory budgets, combining full images, compact visual features, source text, and placeholders. Full-history samples are also included to maintain exposure to uncompressed observations.

Qwen3-VL-8B 的适配配置为视觉块 23–26 上的 rank-16 LoRA，训练历史预算为 4K、8K、16K token，完整历史采样概率为 0.25。适配完成后，reader 检查点及表示接口固定，再校准损失预测器和服务成本模型，不进行在线参数更新。

> 原文证据（A14）：For Qwen3-VL-8B, we use rank-16 LoRA in vision blocks 23–26 and train with history budgets of 4K, 8K, and 16K tokens, with a full-history sampling probability of 0.25 .

> 原文证据（A14）：After adaptation, the reader checkpoint and representation interface are fixed before calibrating replacement-loss predictors and serving-cost profiles. This ensures that subsequent memory decisions are evaluated using the same reader and representation interface, without online parameter updates.

作者认为，表示压缩与更新时机不能分开优化：改写较早的观察可能使较长的缓存后缀失效，而一旦需要重建后缀，该范围内的其他改写可以共享重建成本。因此，保留更少历史 token 不必然意味着更低推理成本。

> 原文证据（A15）：Selecting which observations to compress cannot be separated from deciding when to update memory. Replacing an early observation may reduce retained context but invalidate a long cached suffix, whereas changing later observations may preserve more reusable context. Once a rewrite is necessary, however, additional modifications within the affected suffix can share reconstruction. EffiMem therefore evaluates memory fidelity and rewrite scope jointly.

> 原文证据（A17）：Retaining fewer historical tokens does not necessarily reduce inference cost, since memory edits may invalidate cached context.

规划区分两个硬预算：历史预算 B 包含占位符；完整输入上限 Lmax 还涵盖指令、受保护交互和当前完整观察，并预留生成容量。最早改写观察的位置只是潜在受影响槽位的起点，实际缓存复用边界仍取决于渲染后前缀的身份是否一致。

> 原文证据（A15）：where B bounds managed history, including placeholders, and L\_\{\\max\} bounds the complete input, including instructions, protected interactions, and the full current observation, with generation capacity reserved.

> 原文证据（A15）：This determines the first potentially affected history slot, while the actual cache-reuse boundary depends on rendered prefix identities.

替换损失通过固定 reader 上的离线干预获得：保持其余历史与参考轨迹不变，比较替换前后的参考输出损失。标签涉及当前决策及采样的后续参考决策，允许有符号损失差，因此既能表达信息丢失，也能表达移除冗余或干扰证据后的损失下降；未来参考信息仅用于离线监督。

> 原文证据（A16）：We estimate the downstream effect of changing a historical representation through offline interventions on a fixed reader v . For slot i and candidate r , we compare reference-output losses before and after replacement, holding the remaining history and reference trajectory fixed:

> 原文证据（A16）：where \\mathcal\{U\}\_\{t\} contains the affected current decision and sampled later reference decisions, \\ell\_\{v\} is token-normalized reference loss, and w\_\{t,u\}\\geq 0 with \\sum\_\{u\}w\_\{t,u\}=1 . The signed difference captures both detrimental and beneficial replacements, allowing compression to reduce loss when redundant or distracting evidence is removed. Future reference information is used only for offline supervision.

替换损失预测器以已观察上下文、当前表示分配、候选特征及成本为条件，而非为每条观察赋予固定重要性。完整计划还可启用交互残差，以拟合多个条目同时替换时超出单项损失之和的联合影响；未启用时该项为零。

> 原文证据（A16）：Because the value of an observation depends on evidence retained elsewhere, a predictor \\widehat\{d\}\_\{\\psi\} conditions on the observed context x\_\{t\} , current assignment S\_\{t\} , and candidate features and costs.

> 原文证据（A17）：where the optional interaction residual \\widehat\{J\}\_\{\\omega\} captures joint effects beyond the sum of individual replacements. It is learned from multi-entry intervention labels when enabled and set to zero otherwise, with \\widehat\{D\}\_\{t\}\(S\_\{t\}\)=0 .

完整计划的服务成本不仅包含保留上下文的读取成本，还计入尚未支付的表示准备、传输、控制器开销，以及新增输入和共享后缀重建的 prefill。输出负载由此前调用估计，不使用未来任务信息；即使不改写历史，当前调用仍有处理和管理成本。

> 原文证据（A17）：where \\widehat\{C\}\_\{t\}^\{\\rm aux\} accounts for unpaid representation preparation, transfers, and controller overhead. The prefill term covers newly appended input and shared suffix reconstruction, while the read term approximates context-dependent decoding over K reference reads. The output-load estimate \\widehat\{o\}\_\{t\} uses previous calls, and no future task information enters online cost estimation. Even a feasible no-op incurs current-call processing and management costs.

联合规划使用有界搜索：枚举候选最早改写位置，固定此前槽位，在可编辑后缀内以成本多样化 beam search 探索表示分配；最终候选通过实际处理器渲染，验证记忆约束和缓存身份。只要满足硬约束，不改写方案始终可选，质量—效率权重 λ 在开发数据上选择。

> 原文证据（A18）：where \\lambda controls the quality–efficiency trade-off and is selected on development data.

> 原文证据（A18）：The bounded solver enumerates candidate earliest rewrite positions and searches over representation assignments within each editable suffix. For a candidate boundary, earlier slots remain unchanged, and a cost-diversified beam search explores feasible replacements. A feasible no-op, a low-cost completion, and the prepared serial proposal are protected from ordinary pruning. Finalists are rendered through the actual processor to verify memory constraints and cache identities before selection. No-op remains available whenever it satisfies the hard constraints.

执行器在原历史槽位中一次性应用全部替换，保留观察顺序、过去动作、反馈和当前完整观察；复用首次缓存身份变化之前的前缀，仅重建一次受影响后缀。后续交互继续追加到已保留的表示分配上，且不改变 reader 原生 KV 格式。

> 原文证据（A19）：Once a memory plan is selected, EffiMem applies all replacements together in their original history slots. The observation order, past actions, feedback, and current full-fidelity observation remain unchanged. Rather than independently reconstructing each modified entry, the executor preserves the prefix preceding the first changed cache identity and rebuilds the affected suffix once. Unchanged observations within this suffix share the same reconstruction. The resulting memory assignment is retained, and subsequent interactions are appended until another update is selected, without changing the reader’s native KV format.

作者将规划预测与实测效率分开：实际缓存复用还受前缀身份、块对齐、驻留和驱逐影响；运行时间包含表示准备、传输、控制器、工具和 reader 调用，包括不改写请求。缓存复用减少 prefill，并不消除依赖上下文的解码成本。

> 原文证据（A19）：Actual cache reuse depends on prefix identities, block alignment, residency, and eviction, which may differ from the planner’s estimates.

> 原文证据（A19）：Reusing cached prefixes reduces prefill computation, but context-dependent decoding costs remain \[11\].

> 原文证据（A19）：We separately report resident KV-cache occupancy, uncached input, and complete task runtime under the specified stopping rule. Runtime includes representation preparation, transfers, controller operations, tools, and reader calls, including no-op requests.

实验的跨任务评估每个基准使用 200 个开发样本。广泛的跨 reader 结果来自未适配 reader 的固定批次控制器 EffiMem-FB，而学习型控制器和视觉适配结果另行评估，不能将这些结果视为同一完整配置的联合收益。

> 原文证据（A21）：Cross-task evaluations use 200 development items per benchmark.

> 原文证据（A21）：The broad cross-reader evaluation uses EffiMem-FB, our unadapted-reader fixed-batch controller; learned-controller and visual-adaptation results are evaluated separately under their stated configurations.

GUI 评测使用 AndroTMem-Bench 录制屏幕回放，以 first-finish 为主要完成指标，不是实时闭环评测。因此，回放中的行为差异只能说明记忆管理行为，不能直接证明真实交互环境中的因果成功。

> 原文证据（A21）：AndroTMem-Bench uses recorded-screen replay, with first-finish as the primary completion metric; it is not a live closed-loop evaluation.

> 原文证据（A32）：Because the benchmark replays recorded screens, these observations characterize memory-management behavior rather than causal success in a live environment.

作者报告，在 Qwen3-VL-8B 上，EffiMem-FB 将 AndroTMem-Bench 的 first-finish 完成率从完整历史的 7.5% 提高到 9.0%，未缓存计算量和执行时间分别降至 0.14 倍、0.13 倍；在 MMLongBench-Doc 上，准确率从 39.0% 变为 39.5%，驻留 KV 和执行时间分别为 0.73 倍、0.39 倍。表 2 的条件是每组 200 个开发样本、8K 文本表示阶梯，对照为仅图像完整历史，而非 Full+T。

> 原文证据（A25）：As shown in Tab. 2, on AndroTMem-Bench with Qwen3-VL-8B, EffiMem-FB achieves 9.0\\% first-finish completion compared with 7.5\\% for full history, while reducing uncached computation to 0.14\\times and execution time to 0.13\\times that of full history. On MMLongBench-Doc, accuracy changes from 39.0\\% to 39.5\\% , with 0.73\\times resident KV and 0.39\\times execution time.

> 原文证据（A22）：Each arm uses 200 development items and an 8K text ladder against image-only full history \(not Full+T\).

效率指标的口径需要区分：跨 reader 表中的 KV 是服务端缓存池实测驻留峰值，不是活跃 KV 或解析估计的提示词 KV；质量—记忆对比表中的 Mem 是每次调用的历史载荷 token 数，不是 KV 字节数。

> 原文证据（A23）：KV is measured resident server-pool peak rather than active-KV or analytic prompt-KV.

> 原文证据（A24）：Mem denotes historical payload tokens/call, not KV bytes.

作者报告，固定 Qwen3-VL-8B reader 时，引入池化视觉层级并未改善 GUI 完成率：AndroTMem-Bench 上从 8K 文本控制器的 9.0% 变为 8.5%。驻留 KV 相对完整历史从 0.97 倍降至 0.71 倍，但执行时间从 0.13 倍升至 0.30 倍，体现了表示处理的额外成本。

> 原文证据（A27）：We first compare historical representation levels under a fixed Qwen3-VL-8B reader. On AndroTMem-Bench, the 8K text-based controller achieves 9.0\\% first-finish completion, while introducing pooled visual levels yields 8.5\\% . The pooled setting reduces resident KV from 0.97\\times to 0.71\\times full history, but increases execution time from 0.13\\times to 0.30\\times , reflecting additional representation-processing costs.

在匹配的压缩历史条件下，混合历史视觉适配将参考动作 NLL 从原 reader 的 0.437 降至 0.277，但没有提高 GUI 完成率。因此，该实验中的参考损失改善不能直接等同于任务成功率改善。

> 原文证据（A27）：We further examine compression-conditioned vision adaptation under matched compressed histories. Mixed-history adaptation reduces reference-action NLL from 0.437 for the original reader to 0.277 , but does not improve GUI completion. These results distinguish the quality of compressed representations from their downstream task utility and serving cost.

在 AndroTMem-Bench 的匹配、未适配 reader 对照中，Learned Joint 相比串行规划，将每次调用的历史 token 从 4,740 降至 2,387，每任务未缓存计算从 57.2K 降至 37.8K token；两者 first-finish 完成率均为 8.5%。作者将额外效率归因于联合搜索表示分配与改写边界，而不是先固定表示再决定更新。

> 原文证据（A28）：Under the matched unadapted-reader comparison on AndroTMem-Bench, Learned Joint reduces historical tokens from 4\{,\}740 to 2\{,\}387 per call and uncached work from 57.2 K to 37.8 K tokens per task relative to serial planning. Both achieve 8.5\\% first-finish completion. This comparison isolates the additional efficiency achieved by searching over fidelity assignments and rewrite boundaries together, rather than fixing the representation assignment before the final update decision.

作者的启发式对照不支持 EffiMem-FB 在质量—记忆上全面占优：AndroTMem-Bench 上 FIFO 为 10.0% 完成率、每调用 5,020 token，EffiMem-FB 为 9.0%、4,795 token；MMLongBench-Doc 上，相关性淘汰策略为 40.1%、2,652 token，EffiMem-FB 为 39.5%、2,989 token。作者据此认为，没有单一启发式始终占优。

> 原文证据（A28）：For example, on AndroTMem-Bench, FIFO achieves 10.0\\% completion with 5\{,\}020 memory tokens per call, compared with 9.0\\% and 4\{,\}795 for EffiMem-FB. On MMLongBench-Doc, relevance-based retirement achieves 40.1\\% with 2\{,\}652 tokens, compared with 39.5\\% and 2\{,\}989 for EffiMem-FB. These differences indicate that no single heuristic consistently dominates, motivating the use of context-dependent replacement-loss estimates when constructing complete memory plans.

历史压缩收益可能伴随额外重建成本：作者报告 LongDocURL 的 8K 控制器将历史记忆减少 29.6%，但未缓存输入工作量增至完整历史的 1.23 倍。此外，4K/16K 与 8K 实验在不同作业中运行，作者明确不将其运行时间和驻留 KV 比值解释为受控的跨预算性能前沿。

> 原文证据（A29）：On LongDocURL, for example, the 8K controller reduces historical memory by 29.6\\% but requires 1.23\\times uncached input work relative to full history. This illustrates why execution-aware memory management must account for cache reconstruction rather than retained tokens alone. The 4K/16K and 8K budget experiments were executed in different jobs, so their measured runtime and resident-KV ratios are not interpreted as a controlled cross-budget performance frontier.

补充的紧凑视觉记忆实验冻结 reader，为每个退役页面的 16 个池化 token 训练残差压缩器 k16R，并在查询时恢复一个原生页面。在 SlideVQA 上，ColQwen2-plus-k16R 的精确匹配率为 59.9%，完整视觉历史为 53.1%；驻留 KV 降至 0.30 倍，但端到端时间升至 1.26 倍，因此 KV 节省并未转化为加速。

> 原文证据（A29）：With the reader frozen, we additionally train a residual compressor \(k16R\) for the 16 pooled tokens of each retired page and restore one retired page at query time \(Fig. 3\(b\), Tabs. S4 and S5\).

> 原文证据（A29）：On SlideVQA \[24\], the ColQwen2-plus-k16R configuration achieves 59.9\\% exact match versus 53.1\\% for full visual history, using 0.30\\times resident KV but 1.26\\times end-to-end time.

从所述机制看，EffiMem 的核心是原交互序列内的多模态历史压缩、表示分配与缓存感知上下文改写，而不是将历史移入独立检索库再召回。其记忆保留方式强调原槽位、交互顺序和可复用前缀；这一判断仅针对文中描述的核心执行路径。

> 原文证据（A19）：Once a memory plan is selected, EffiMem applies all replacements together in their original history slots. The observation order, past actions, feedback, and current full-fidelity observation remain unchanged. Rather than independently reconstructing each modified entry, the executor preserves the prefix preceding the first changed cache identity and rebuilds the affected suffix once. Unchanged observations within this suffix share the same reconstruction. The resulting memory assignment is retained, and subsequent interactions are appended until another update is selected, without changing the reader’s native KV format.

## 资料来源与阅读范围

- [EffiMem: Efficient Multimodal Agent Memory through Joint Fidelity and Cache Optimization](https://arxiv.org/abs/2612.08451v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261214-0900/items/arxiv-7f57e3575913/original.md)。
