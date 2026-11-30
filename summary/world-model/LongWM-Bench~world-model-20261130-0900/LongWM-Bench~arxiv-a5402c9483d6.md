---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261130-0900
title: 'LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon
  Interaction'
source_url: https://arxiv.org/abs/2611.36088v1
source_id: paper-b1ce19af-a09a-4db2-944f-10fb2ba4eb20
collection_original: collection/world-model/world-model-20261130-0900/items/arxiv-a5402c9483d6/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T10:24:15.970948+00:00'
---

# LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction

LongWM-Bench 包含150个复杂控制案例和150个重访案例，要求的生成时长为60–180秒；这里的时长是任务目标，而非所有模型均完成的实际时长。

> 原文证据（A13）：LongWM-Bench contains 150 complex-control cases and 150 revisit cases, with requested durations of 60–180 seconds.

作者将长期可靠性理解为持续可控与世界持久性的共同要求：复杂控制测试组合动作、方向反转和反复切换控制，重访记忆测试场景长期离开视野并反复返回后的视觉一致性。

> 原文证据（A5）：Complex control tests whether models remain responsive under combined actions, direction reversals, and repeated changes in control. Revisit memory tests whether previously observed scenes remain visually consistent after extended periods out of view and repeated returns. Together, the two suites assess sustained controllability and visual persistence during prolonged interaction.

作者强调，一致性不等于静止：动作引起的变化应持续存在，除非后续事件提供改变的理由；正在发生的过程也应连贯演化。

> 原文证据（A6）：Importantly, consistency does not require the world to remain static: action-induced changes should persist unless later events justify otherwise, while ongoing processes should continue to evolve coherently.

基准的数据构建结合多模型生成、自动校验和人工审查；轨迹自动检查覆盖动作结构、时长、重访有效性和多样性，约5%的轨迹经人工修改。

> 原文证据（A11）：Figure 2 summarizes our three-stage data construction pipeline, which combines multi-model generation, automated verification, and human review to construct diverse interaction trajectories and reliable evaluation checklists.

> 原文证据（A11）：Generated trajectories are automatically checked for action structure, duration, revisit validity, and diversity, followed by human revision of invalid, repetitive, or degenerate sequences; approximately 5% are modified.

检查项经人工剔除冗余、推测性、歧义或无法视觉验证的内容，约78%的候选项被保留；每个样本的检查清单配有共同证据要求与1–5分评分规则。

> 原文证据（A12）：Human reviewers remove redundant, speculative, ambiguous, or visually unverifiable items, while ensuring that the retained checks are grounded in observable evidence and relevant to the target capability; approximately 78% of the candidates are retained. The final per-sample checklists are supplemented with shared evidence requirements and 1–5 scoring rules for consistent evaluation across models.

感知评测中，VQ使用MUSIQ逐帧打分并取平均；DD基于稠密光流估计运动幅度，进行时间采样和图像尺度归一化及极端值修剪。作者明确限定：DD衡量运动量，不衡量物理正确性。

> 原文证据（A15）：Visual Quality \(VQ\) uses MUSIQ \(Ke et al., 2021\) to score individual frames and averages the frame-level predictions, providing a reference-free measure of visual fidelity throughout the rollout. Dynamic Degree \(DD\) estimates motion magnitude from dense optical flow, with normalization for temporal sampling and image scale and trimming to reduce the influence of extreme flow estimates.

> 原文证据（A15）：Reporting VQ and DD together distinguishes visually convincing but nearly static generations from outputs with sustained visual dynamics, while DD itself reflects motion magnitude rather than physical correctness.

时间一致性包含三种不同测量：JP用TransNetV2检测突兀的切镜式变化；SC结合相邻帧DINOv2相似度和相对初始观测的CLIP相似度；BC在背景区域比较相邻帧及初始观测。

> 原文证据（A16）：Jump-Based Continuity \(JP\) uses TransNetV2 \(Soucek and Lokoc, 2024\) to detect abrupt cut-like transitions, with the strongest predicted cut probability used to measure temporal continuity. Subject Consistency \(SC\) measures the stability of the foreground subject by combining adjacent-frame DINOv2 similarity with CLIP similarity to the initial observation, capturing both short-term appearance consistency and accumulated subject drift. Background Consistency \(BC\) separately measures the stability of the background using adjacent-frame and initial-observation comparisons over background regions.

重访记忆区分原始场景保留与连续返回间的稳定性：GMS使用DINOv2特征比较每次重访和锚点初始观测；LMS比较连续两次重访，排除初始到首次重访的配对，因此要求至少三次观测。两者均按距初始观测的时间加权。

> 原文证据（A17）：Global Memory Score \(GMS\) uses DINOv2 features \(Oquab et al., 2024\) to compare each revisit with the anchor’s initial observation, measuring retention of the originally observed scene. Local Memory Score \(LMS\) instead compares consecutive revisits, excluding the initial-to-first-revisit pair, and therefore applies to trajectories with at least three observations. Both scores weight comparisons by the elapsed time since the initial observation, emphasizing consistency over longer intervals.

物理与因果评测区分物理合理性PC、场景支持的因果效果CC，以及自发过程和状态变化的演化一致性EC；三者由Gemini 3.1 Pro Preview依据逐案例检查清单和视觉证据按1–5分评分。

> 原文证据（A18）：Physical Causality \(PC\) assesses physical plausibility through properties and responses such as gravity, support, buoyancy, collision, deformation, material behavior, thermodynamics, and non-penetration of solid boundaries. Content Causality \(CC\) evaluates whether a scene-supported cause produces a visually consistent effect on another object or region, such as illumination inducing corresponding shadows or reflections. Evolution Consistency \(EC\) measures whether spontaneous processes and state changes, such as drifting, flowing, or melting, evolve coherently over time rather than remaining unnaturally static. PC, CC, and EC are evaluated by Gemini 3.1 Pro Preview \(Google, 2026a\) using case-specific checklists, with each item scored on a 1–5 scale based on visual evidence.

动作可控性基于ViPE恢复的相机轨迹：TR判断动作片段的净位移方向是否符合初始相机坐标系中的平移指令，CR判断偏航和俯仰变化是否符合旋转方向且达到足够角度。两者报告正确动作片段比例，因此其直接测量对象是方向性相机响应。

> 原文证据（A19）：Using camera trajectories recovered by ViPE \(Huang et al., 2025\), Translation Response \(TR\) measures whether the net camera displacement of each action segment agrees with the commanded translation direction in the action segment’s initial camera coordinate system. Camera Rotation Response \(CR\) measures whether the estimated yaw and pitch changes follow the commanded rotation directions with sufficient angular magnitude. Both metrics report the proportion of correctly executed action segments, with combined translation–rotation commands contributing to both TR and CR. TR and CR measure directional camera response.

实验对每个案例固定初始输入、任务要求和交互预算，并将控制映射到各模型原生接口；复杂控制和重访记忆均使用预先指定的动作序列。

> 原文证据（A23）：For each case, the initial input, task requirements, and interaction budget are held fixed across models, with controls mapped to each model’s native interface. Complex control and revisit memory use prescribed action sequences.

模型间的长时程覆盖并不完整：Genie 3通过官方托管接口评估，最长生成时长为60秒，不可用的长时程指标标为N/A。

> 原文证据（A22）：† Genie 3 is evaluated through its official hosted interface with a maximum rollout duration of 60 seconds; unavailable long-horizon metrics are denoted by “N/A”.

作者报告，持续场景演化是被测模型的共同弱点：12个模型中有8个EC低于20，最高也只有35.70；Alaya-EVOKE的物理和内容因果得分均超过60，但EC仅29.67。

> 原文证据（A25）：Models generally struggle when a scene process must continue to evolve. Eight models score below 20 on evolution consistency \(EC\), and the highest score is 35.70. Alaya-EVOKE scores above 60 on both physical and content causality checks but reaches only 29.67 on EC.

作者用Lyra 2.0与Matrix-Game 2.0说明帧间外观一致性不能替代重访保持能力：二者SC均约79.4，但相对初始观测的GMS分别为79.81和24.78。

> 原文证据（A26）：Lyra 2.0 and Matrix-Game 2.0 show nearly identical subject consistency across frames, both scoring about 79.4 on SC. When the revisited scene is compared with its first observation, however, their global memory scores \(GMS\) are 79.81 and 24.78, respectively \(Table 2\).

作者报告，在有重访分数的11个模型中，10个模型重访场景与上一次重访的相似度高于与首次观测的相似度；因此选取哪个参考观测会影响对记忆保持的判断。

> 原文证据（A26）：The reference observation also matters across models. For 10 of the 11 models with revisit scores, the scene more closely resembles the preceding revisit \(LMS\) than the first observation \(GMS\).

作者报告控制与世界保持能力可以明显分离：Cosmos 3的GMS为79.27，高于Matrix-Game 3.0的39.41，但CR分别为23.64和95.55；Matrix-Game 3.0的物理因果、内容因果和演化检查又均低于10。

> 原文证据（A27）：Cosmos 3 preserves the initially observed scene more closely on revisit, scoring 79.27 on GMS compared with 39.41 for Matrix-Game 3.0. Their order reverses on camera rotation response, where they score 23.64 and 95.55, respectively \(Table 2\). Matrix-Game 3.0 also scores below 10 on each of the physical causality, content causality, and evolution checks.

自动评测的人类一致性证据限于模型级聚合排名：作者分层抽取40个任务，由三名标注者评估十个开放权重模型；12项指标的模型排名Spearman相关均至少为0.900，平均0.945，映射评分尺度后的平均Pearson相关为0.933。

> 原文证据（A28）：To assess whether automatic evaluation reproduces human model rankings, we sampled 40 tasks stratified by suite and target duration. Three annotators independently evaluated outputs from ten open-weight models. For each metric, we aggregated automatic and human scores over the same evaluated videos within each model and compared the rankings of the ten models. Spearman rank correlation was at least 0.900 for all twelve metrics and averaged 0.945 \(Table 3\). After mapping automatic scores to the human rating scale, the mean Pearson correlation between automatic and human model scores was 0.933.

我们的推断是，时长分组结果不能单独证明延长交互造成记忆退化，因为各组的场景和轨迹不同。作者观察到四个模型中的三个在150–180秒组的LMS低于60–90秒组，但这不是同场景、同轨迹的纯时长对照。

> 原文证据（A31）：The groups contain different scenes and trajectories. Three of the four models have lower LMS in the 150–180-second group than in the 60–90-second group.

作者报告各指标提供互补信息：两两Spearman相关的平均绝对值为0.22，GMS与LMS相关最强，为0.76；在被评估样本中，较大视觉运动量倾向于伴随较低的主体外观或重访相似度，这一结果是相关关系而非因果证明。

> 原文证据（A32）：To examine how much information the metrics share, we computed pairwise Spearman correlations \(Appendix C.1, Figure 11\). The mean absolute correlation was 0.22. The two revisit metrics, GMS and LMS, showed the strongest association \( \\rho=0.76 \). Motion magnitude \(DD\) correlated negatively with subject consistency and both revisit metrics. In the evaluated samples, greater visual motion tended to accompany lower appearance or revisit similarity.

错误模式分析使用Gemini 3.1 Pro Preview，对五个模型在同一100个任务上生成的500段视频标注25类预定义错误；每段视频仅以20张均匀采样、带时间戳的帧及控制指令表示，输出仅为视频级标签，不包含错误发生时间定位。

> 原文证据（A34）：We use Gemini 3.1 Pro Preview to annotate 500 videos generated by five models on the same 100 tasks using 25 predefined error labels. Each video is represented by 20 uniformly sampled frames, each tagged with its source timestamp, together with the camera-control instructions. The judge outputs video-level failure labels only and does not produce temporal localizations.

作者报告外观漂移与几何或布局漂移经常共同出现：五个模型的500段视频中，203段同时带有这两类标签，占至少出现其中一类错误的视频的60%，Jaccard系数为0.60。

> 原文证据（A36）：Within individual videos, appearance drift frequently accompanied geometry or layout drift. Across the 500 videos generated by five models, 203 carried both labels, accounting for 60% of the videos with at least one of the two errors \(Jaccard coefficient of 0.60, Figure 12\(e\)\).

## 资料来源与阅读范围

- [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261130-0900/items/arxiv-a5402c9483d6/original.md)。
