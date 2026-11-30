---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261130-0900
title: 'Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures'
source_url: https://arxiv.org/abs/2611.33925v1
source_id: paper-6e77f052-dc22-491e-87ca-84a2f7a4aa4c
collection_original: collection/world-model/world-model-20261130-0900/items/arxiv-765e3b115f7c/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T10:31:08.502236+00:00'
---

# Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures

本文研究的动作条件世界模型任务是：以初始图像、记录的末端执行器位姿和夹爪状态为条件，预测未来 RGB 视频，而不是直接学习闭环控制策略。

> 原文证据（A11）：We study future RGB prediction conditioned on an initial image and the recorded end-effector poses and gripper states.

作者报告，在其模拟评估中，三个模型家族的五个预训练模型对物体运动的预测误差，相比复制首帧的静态基线最多仅降低 10.4%，其中两个模型甚至更差；这一结果针对该模拟评估，而不是所有机器人任务。

> 原文证据（A4）：On our simulated evaluation, five pretrained models from three families \[37, 13, 29\] achieve object-motion error at most 10.4% lower than a static baseline that copies the first frame, and two are worse \(Tab. 1\).

Reforge 的构建方式是在模拟中生成成功参考执行，再扰动末端执行器的平移、旋转和夹爪闭合时机，同时记录 RGB、机器人运动和物理状态，以关联执行条件与实际响应。

> 原文证据（A12）：In simulation, we construct successful reference executions using RoboLab \[54\] and cuRobo \[45\], then perturb end-effector translation, rotation, and gripper closure timing. The resulting successful and failed interactions are recorded with synchronized RGB video, robot motion, and physical states, linking execution conditions to observed responses.

数据集共包含 62,425 条轨迹、106 个物体资产；其中模拟部分为 96 个资产的 62,125 条轨迹，含 13,577 条失败相关轨迹；Reforge-Real 则包含 10 个真实物体的 300 条失败轨迹。

> 原文证据（A12）：The dataset comprises 62,425 trajectories across 106 object assets. Its simulated component contains 62,125 trajectories from 96 assets, including 13,577 failure-related trajectories. Reforge-Real contributes 300 real-world failure trajectories across 10 objects, while Reforge-Eval denotes the simulated evaluation component.

Reforge 将接触形成与丢失、物体平移、旋转、倾斜和抓取后滑落作为事件标签，并把抓取是否建立和维持作为结果标签；共存事件会被保留，以区分瞬时响应与持续持握。

> 原文证据（A13）：Event labels record contact formation and loss, object translation, rotation, tilt, and post-grasp slip. Outcome labels indicate whether a grasp is established and maintained. Coexisting events are retained to distinguish transient object responses from sustained holding.

WorldReforge 的 Interaction Alignment（IA）利用物体状态、几何和相机投影生成覆盖物体及接触邻域的软掩码，在这些区域内对齐预测与目标视频潜变量；按掩码总权重归一化，使面积较小的交互区域也获得专门的学习信号。

> 原文证据（A16）：IA concentrates the reconstruction signal on object appearance and position in interaction regions. Object states, geometry, and camera projections define a soft mask M covering objects and their contact neighborhoods.

> 原文证据（A16）：Normalization by total mask weight gives the interaction region a dedicated learning signal even when it occupies a small fraction of the image.

> 原文证据（A16）：From the clean-future estimate \\hat\{z\}\_\{0\}=z\_\{\\sigma\}-\\sigma v\_\{\\theta\} , IA aligns predicted and target video latents within these regions:

Surface Correspondence（SC）用同一物理表面点的跨帧对应关系监督运动：表面点固定在物体坐标系中，SC 直接在骨干中间特征上，将初始点的查询特征与未来腕部视角特征进行余弦相似度 softmax 匹配，再以候选位置的概率加权均值预测位置。

> 原文证据（A17）：SC supervises motion through cross-frame correspondences of physical surface points. Each point X\_\{i\} is initially visible and fixed in the object coordinate system, preserving its physical identity as the object moves.

> 原文证据（A17）：SC operates directly on intermediate backbone features. For each initial surface point, SC interpolates a query feature and matches it to future wrist-view features with a softmax over cosine similarities. The predicted position \\hat\{p\}\_\{it\} is the probability-weighted mean of candidate locations.

论文把仅使用基础流匹配目标的后训练称为 Reforge，把相同数据和训练预算下加入 IA、SC 的版本称为 WorldReforge；两项辅助目标训练共享骨干，不改变架构，也不增加推理参数。

> 原文证据（A18）：IA and SC train the shared backbone without adding inference parameters or changing its architecture. Reforge denotes post-training on the Reforge dataset with the base flow-matching objective; WorldReforge adds IA and SC under matched data and training budgets.

主实验后训练使用 25.6k 个交互片段，近一半来自失败轨迹；评估覆盖 Reforge-Eval、DROID 和 Reforge-Real 的 1,500 个片段。训练与模拟评估共享部分物体资产，但不共享轨迹或初始状态；真实视频仅用于评估。

> 原文证据（A21）：We post-train on 25.6k interaction segments from the Reforge dataset, nearly 50% drawn from failed trajectories. Evaluation covers 1,500 interaction clips from Reforge-Eval, DROID \[27\], and Reforge-Real. Training and Reforge-Eval share some object assets but no trajectories or initial states. Real-world videos are used only for evaluation.

运动评估使用 CoTracker 跟踪生成视图中的首帧点，并在第 1—16 帧与模拟器投影真值比较；因此，这里的运动误差证据对应有限时域的图像点轨迹评估。

> 原文证据（A21）：CoTracker \[26\] tracks first-frame points in each generated view; we compare these tracks with projected simulator ground truth over frames 1–16.

作者报告，Cosmos3 Nano 上的 WorldReforge 相对预训练模型将物体 ADE 降低 28.2%；在相同数据与训练预算下，相对仅用基础目标的 Reforge 进一步降低 4.4%。

> 原文证据（A23）：Cosmos3 Nano WorldReforge achieves the lowest errors on all four motion metrics. It reduces object ADE by 28.2% relative to Pretrained and by 4.4% relative to Reforge under matched data and budget, improving both object trajectories and final positions.

基础目标本身也能受益于失败增强数据：作者报告，Reforge 后训练相对预训练模型使 Cosmos3 Nano 和 LingBot-VA 的物体 ADE 分别降低 24.9% 和 25.8%。

> 原文证据（A23）：Base post-training on the Reforge dataset reduces object ADE by 24.9% on Cosmos3 Nano and 25.8% on LingBot-VA relative to Pretrained.

作者报告，Cosmos3 Nano 上 WorldReforge 相对预训练模型，在后训练未见物体上的物体 ADE 降低约 35.0%；这里的“未见”是相对于后训练数据定义的。

> 原文证据（A6）：On Cosmos3 Nano, WorldReforge reduces object ADE by 28.2% overall and by 35.0% on objects unseen during post-training, and it predicts the divergence between two actions’ outcomes with 43.3% lower error.

> 原文证据（A24）：WorldReforge outperforms Reforge in both groups; on unseen assets, object ADE falls by 35.02% and PSNR rises by 4.44 dB relative to Pretrained.

仅用模拟交互后训练后，Cosmos3 Nano WorldReforge 相对预训练模型在 DROID 和 Reforge-Real 上的 PSNR 分别提高 1.04 dB 和 0.68 dB，两个域的 SSIM 也提高；作者据此支持的是现实视频视觉预测的迁移，而不是直接报告真实机器人控制收益。

> 原文证据（A24）：Cosmos3 Nano WorldReforge increases PSNR over Pretrained by 1.04 dB on DROID and 0.68 dB on Reforge-Real, with higher SSIM in both domains.

> 原文证据（A24）：Post-training uses simulated interactions alone, yet improves reconstruction in both real-world domains, supporting sim-to-real generalization in visual prediction.

失败数据组成实验表明，在失败经验占比同为 50% 时，混合收拢夹爪接触与张开夹爪接触，相对仅成功数据训练，分别使这两类条件下的物体 ADE 降低 12.2% 和 9.9%；作者据此认为，接触状态多样性具有独立价值。

> 原文证据（A28）：At the same 50% failure-experience share, mixing contracted and open contact reduces object ADE by 12.2% and 9.9% in the respective conditions relative to success-only training.

> 原文证据（A28）：These comparisons suggest that contact-state diversity matters even when the overall failure-data proportion is fixed.

失败经验并非全面替代成功经验：在持握条件下，仅成功数据训练取得最佳物体 ADE、夹爪 ADE 和 PSNR。作者将二者解释为互补信号——成功持握提供抓取状态维持示例，失败接触提供接触诱发变化示例。

> 原文证据（A28）：Success-only training gives the best object ADE, gripper ADE, and PSNR under holding.

> 原文证据（A29）：Successful and failed experience therefore serve complementary purposes: holding supplies examples of a maintained grasp, while failed contact supplies examples of contact-induced change.

动作敏感性评估使用 Cosmos3 Nano 的 100 对执行：每对共享初始观测但采取不同动作，以 RDE 衡量预测的两条未来之差与真实 RGB 未来之差之间的误差。WorldReforge 的 RDE 相对预训练模型降低 43.3%，相对 Reforge 降低 3.9%。

> 原文证据（A30）：Table 4: Action-dependent response prediction by Cosmos3 Nano on 100 execution pairs. Each pair shares an initial observation but uses different actions.

> 原文证据（A30）：For observed branch futures I^\{A\},I^\{B\} and their predictions \\hat\{I\}^\{A\},\\hat\{I\}^\{B\} , we define Response Difference Error \(RDE\) as the mean squared residual between predicted and observed RGB branch differences:

> 原文证据（A31）：Table 4 shows that WorldReforge reduces response difference error by 43.3% relative to Pretrained and by 3.9% relative to Reforge on these pairs.

在 Cosmos3 Nano 的 6.4k 片段子集消融中，IA 与 SC 联合监督相对各运动指标上更强的单项监督，将物体 ADE 和夹爪 ADE 分别降低 3.2% 和 6.3%；这支持两种监督在该实验设置下的互补性。

> 原文证据（A32）：Table 5: Ablation on physical supervision for Cosmos3 Nano.

> 原文证据（A32）：All four variants are post-trained on a 6.4k-segment subset of the Reforge dataset. Joint supervision lowers object ADE by 3.2% and gripper ADE by 6.3% relative to the stronger individual objective for each metric.

论文将更长时域操作，以及利用后果预测支持闭环机器人控制，列为未来工作；这些不应被视为本文已经验证的能力。

> 原文证据（A33）：Future work will extend this framework to longer-horizon manipulation and study how consequence prediction can support closed-loop robot control.

## 资料来源与阅读范围

- [Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures](https://arxiv.org/abs/2611.33925v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261130-0900/items/arxiv-765e3b115f7c/original.md)。
