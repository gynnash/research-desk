---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: 'AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional
  Trajectory Regression'
source_url: https://arxiv.org/abs/2612.05524v1
source_id: paper-e79ad713-4d0c-4516-abe5-e17df3332d7b
collection_original: collection/world-model/world-model-20261207-0900/items/arxiv-717e2f707753/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:16:54.514637+00:00'
---

# AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression

本文在世界模型中的应用是对 SolarWM-H3 进行自回归视频后训练：沿用三阶段 Causal Forcing 流程，用 DTR 替换第二阶段的轨迹初始化；其他训练阶段和配方保持不变。因此，这里的贡献是既有视频世界模型的后训练方法，而非另建世界模型架构。

> 原文证据（A32）：We apply DTR to autoregressive video diffusion post-training, focusing on video world models and streaming generative rendering. Following the three-stage Causal Forcing pipeline \[37\], we replace causal ODE initialization in Stage 2 with DTR \(Figure 4\). For video world models, we follow SolarWM-H3 \[48\] and replace its AnyFlow \[9\] trajectory initialization with DTR. For streaming generative rendering, we follow SolarRenderer-H3 \[49\] and adopt the same dataset and training recipe, replacing its trajectory initialization with DTR. All other training stages and recipes remain unchanged for a fair comparison.

世界模型实验中的具体预测任务是：给定首帧和记录的相机路径，以四个采样步预测未来视频帧。这限定了文中世界模型证据的任务条件。

> 原文证据（A42）：Given the first frame and recorded camera path, all methods predict future video frames with 4 sampling steps.

作者将 DTR 的关键机制概括为：在学生自身轨迹上的同一批中间状态，同时施加轨迹监督和分布监督；通过连续参数化每个大步内部的轨迹，让监督不再只约束步末端。作者认为，缩小师生状态分布差距可使教师速度反馈更准确，并提高相对纯速度回归的生成稳定性。

> 原文证据（A2）：The key idea of DTR is that trajectory and distribution supervision complement each other when applied to the same on-policy student states. Specifically, we continuously parameterize the student’s output trajectory within each large transition and jointly apply trajectory and distribution supervision to the same intermediate states along this trajectory. By narrowing the gap between student and teacher state distributions, DTR enables more accurate teacher velocity feedback and yields more stable generation than pure velocity regression.

DTR 的两条监督分支具有不同的梯度路径：速度回归在教师查询状态处停止梯度，经学生预测速度更新参数；分布匹配则通过教师与学生的 score 差异，直接更新学生查询状态。

> 原文证据（A26）：The teacher-query state is detached, so this term updates the student through v\_\{\\theta\}\(q\) , as shown in Figure 2\(b\).

> 原文证据（A27）：The distribution-matching term directly updates student query states using the teacher–student score difference \[12, 13\].

> 原文证据（A27）：Unlike the detached teacher-query branch, this term retains gradients through the student query state x\_\{\\theta\}\(q\) , as shown in Figure 2\(c\).

连续曲率头让中间状态和速度查询复用同一次预测得到的速度基，不需要额外骨干网络评估；作者还说明，推理时可将输出投影融合为每个区间的单一输出头，保持基础模型的单步推理成本。

> 原文证据（A21）：All queries reuse the same predicted velocity bases without additional backbone evaluations, providing differentiable states and velocities at shared supervision locations for DTR in Sec. 3.2.2. At inference, the output projections can be fused into a single output head per interval, preserving the base model’s per-step inference cost.

作者认为，仅增加轨迹表达能力并不足够：在表 1 的实验中，纯速度回归把线性头换成曲率头后，中间状态分布差异 MMD² 从 10.46 增至 12.82，反而未改善分布对齐。

> 原文证据（A25）：In practice, velocity regression alone does not necessarily benefit from this added flexibility. As shown in Table 1, replacing the linear head with a curvature head increases MMD2 from 10.46 to 12.82, rather than improving intermediate-state distribution alignment.

作者指出，中间状态上的标准 fake-score 估计存在两类误差：用预测速度外推干净端点时忽略后续学生步的修正；不同学生步和查询时刻产生的外推分布又被混合学习，损害针对具体查询的 score 估计。

> 原文证据（A29）：As illustrated in Figure 3\(a\), first, extrapolating intermediate student states to the clean endpoint using predicted velocities ignores corrections from later student steps. Full-range re-noising can propagate these errors into distributional supervision. Second, clean estimates extrapolated from different student steps and query times induce distinct distributions, which standard fake-score learning mixes without distinguishing their sources, compromising query-specific score estimates.

其修正方法是局部重加噪与参数化 fake score：重加噪时刻限制在当前学生步的噪声范围内，并让 score 评估时刻控制骨干特征编码、源外推区间控制头部读出，以区分不同查询产生的分布。

> 原文证据（A30）：We restrict the re-noising time to u\\in\(r,t\) , the noise range of the enclosing student step, to limit the influence of extrapolation errors. Using the continuous curvature head described in Sec. 3.2.1, the score-evaluation time u conditions the backbone feature encoding, while the source extrapolation range \(t,q\) controls the head readout, allowing the fake model to distinguish query-dependent distributions.

世界模型中的 DTR 初始化使用与因果教师训练相同的数据，而不是教师预生成的 ODE 配对数据；因此，不能把论文在双向扩散模型上的“无数据蒸馏”表述直接套用于该世界模型后训练设置。

> 原文证据（A26）：Following Causal Forcing \[37\], we adopt a three-stage post-training pipeline. The key difference is in the second stage, where DTR replaces ODE initialization, using the same data as causal teacher training instead of teacher-generated ODE pairs.

> 原文证据（A32）：Data-Driven Trajectory Initialization for Causal Diffusion Models.

作者报告，在 SolarWM-H3 的相同训练设置下，以 4 NFE 使用 SANA-WM 和 Orbia 评估时，AnyFlow 2.0 的因果学生初始化 Orbia Overall 为 65.77，高于 Causal Forcing 的 62.75 和 AnyFlow 的 63.55；作者称收益也延续到后续双向精炼。

> 原文证据（A43）：We post-train SolarWM-H3 \[48\] for autoregressive video world modeling and compare with Causal Forcing \[37\] and AnyFlow \[9\] under the same training setup. We evaluate at 4 NFEs using the SANA-WM \[73\] and Orbia \[74\] metrics.

> 原文证据（A43）：As shown in Table 9, AnyFlow 2.0 consistently improves causal student initialization over Causal Forcing and AnyFlow, achieving an Orbia Overall score of 65.77 versus 62.75 and 63.55, respectively. These gains carry through subsequent bidirectional refinement.

在世界模型的定性比较中，作者认为 AnyFlow 2.0 比 Causal Forcing 和 AnyFlow 更好地保持记录的相机运动与场景布局；随着 rollout 推进，其视角更贴近给定路径，前景物体与背景结构的空间关系也更一致。这是作者对示例的观察，而不是独立复现结论。

> 原文证据（A43）：As shown in Figure 9, AnyFlow 2.0 better preserves the recorded camera motion and scene layout than Causal Forcing and AnyFlow. As the rollout progresses, the baselines deviate from the reference viewpoint, producing views inconsistent with the prescribed camera path. In contrast, AnyFlow 2.0 follows the camera motion more closely and maintains more consistent spatial relationships between foreground objects and background structures.

在相邻的流式生成渲染应用中，作者保留 SolarRenderer-Causal 的教师和精炼配方，仅从零初始化 LoRA 开始用 DTR 替换学生初始化；报告其 Overall Elo 从 1312 提升至 1404，且所有报告的 Gemini Elo 和自动指标均优于因果 SolarRenderer。

> 原文证据（A45）：We retain the causal teacher, bidirectional teacher, and refinement recipe of SolarRenderer-Causal, replacing its student initialization with DTR from a zero-initialized LoRA.

> 原文证据（A45）：As shown in Table 10, AnyFlow 2.0 outperforms causal SolarRenderer across all reported Gemini Elo and automatic metrics, raising Overall Elo from 1312 to 1404.

检查点选择存在需要保留的实验条件：消融实验报告最终检查点，但与既有方法比较时，作者通过视觉检查选择检查点，所选结果可能不同于基准分数偏好的检查点。

> 原文证据（A33）：For ablation studies, we use the same training configurations and report the final checkpoints, whereas for comparisons with prior methods, we select checkpoints through visual inspection, which may differ from those favored by benchmark scores.

DTR 的效率边界是训练而非只有推理：由于需要在线训练辅助 fake-score 模型，其训练成本高于纯速度回归。实验主要评估 4 NFE，作者尚未系统研究 1–2 NFE 下的质量、多样性和轨迹保持能力。

> 原文证据（A47）：DTR incurs higher training costs than pure velocity regression due to online training of an auxiliary fake-score model. Besides, our experiments primarily evaluate 4-NFE generation, and we have not systematically studied quality, diversity, and trajectory preservation at more restrictive budgets of 1–2 NFEs.

## 资料来源与阅读范围

- [AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression](https://arxiv.org/abs/2612.05524v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/arxiv-717e2f707753/original.md)。
