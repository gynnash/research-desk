---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-2056-51337659317
title: 'Mira-Action: Canonical Visual Action Maps for Robotic World Models'
source_url: https://arxiv.org/abs/2612.36781v1
source_id: paper-05161967-7d6f-4110-a4b8-63f63ee7ea44
collection_original: collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-8c27019e6099/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:50:02.028674+00:00'
---

# Mira-Action: Canonical Visual Action Maps for Robotic World Models

作者提出 Mira-Action，研究如何让预训练视频模型既预测机器人动作造成的场景变化，又生成可执行动作。核心是规范坐标图（CCM）：图中每个机器人像素记录其对应表面点在固定参考姿态下的三维坐标，而不是外观颜色或当前空间位置。作者报告，这种表示改善了仿真中的视频预测、动作恢复与策略执行，并在少量真实任务中表现出对干扰物和位置变化的适应能力。其几何解码路线依赖已知机器人模型、运动学和相机标定，不能理解为无需先验的通用控制。

## 论文要解决什么问题

作者要解决的是机器人控制量与视频表示不对齐的问题：关节角或末端位姿是低维数字，视频模型却处理密集图像，因此还要学习控制量如何对应视觉变化。已有视觉动作表示也存在取舍：保留机器人 RGB 像素会混入纹理和光照；骨架投影缺少密集三维信息；点图虽然记录表面点的三维位置，但机器人一动，坐标就改变，模型仍需判断前后两帧中的哪些点属于同一表面位置。本文因此把固定的表面身份作为动作接口。

## 方法如何运作

作者提出的 CCM 把运动写在像素位置变化中，把表面身份保存在不变的坐标值中。每种机器人先选定参考姿态，以其包围盒中心和最长边的一半，把表面坐标归一化到三个分量均在 −1 至 1 的范围。给定当前关节状态，再用正向运动学、相机投影和深度可见性，确定每个像素看到了哪个表面点，写入该点的参考坐标，并用掩码标记有效机器人区域。同一点移动后会落到不同像素，但其坐标值不变；不同机器人的坐标仍分别定义在各自几何上。

作者用共享视频骨干处理 RGB 与 CCM，而不是另建一套动作生成网络。头部和腕部视角按相同布局拼接，两路序列分别经过同一个预训练变分自编码器（VAE）压缩，再切成模型输入单元；模态标记区分两路，相同的时空位置编码保持对应，注意力负责交换信息，文字指令提供任务条件。训练时仅给预测目标加噪，观测条件保持不变；更新扩散 Transformer 和模态标记，冻结 VAE 与文字编码器，以流匹配目标学习去噪过程。

作者通过切换已知条件和生成目标，让同一接口承担三项任务：给初始图像、动作 CCM 和指令，预测未来视频；给观测视频和指令，恢复动作 CCM；给当前图像、当前 CCM 和指令，同时生成未来视频与 CCM。执行策略时，系统解码并执行一段动作，再获取新图像、根据更新后的关节状态渲染当前 CCM，重复生成与执行。因此，控制循环中的状态由实际观测和机器人关节状态更新，而不是只沿着模型想象的视频一直运行。

作者提供学习式与几何式两条动作读取路线。神经解码器用 SigLIP 提取 CCM 特征，再结合当前机器人状态，由动作扩散 Transformer 预测动作片段。几何求解器则先采样预测 CCM 的像素，根据规范坐标匹配参考表面点，通过投影误差粗估关节状态；随后用可微渲染同时匹配 CCM 坐标与前景掩码，细化关节状态，最后转成末端运动和夹爪命令。“无需训练”只指无需额外训练动作解码器，并不免除视频模型训练或几何标定。

## 结果与证据

作者的主要仿真比较覆盖 RoboTwin2.0 中 Aloha-AgileX 的八项任务，共用每任务 100 个、合计 800 个随机场景。骨干为 Wan2.2-5B，神经动作解码器约 5 亿参数。视频预测每任务使用 50 条干净场景和 500 条随机场景示范训练一轮；视频动作恢复使用同样数据训练五轮。策略执行则每任务只用 50 条干净示范训练五轮，再到随机场景测试，即“干净到随机”的分布外泛化设置。这些训练预算不同，不能把三项任务的成绩当成同一种实验。

作者先隔离视频生成误差，测试真实视觉动作图经过 VAE 重建后能否正确解码。CCM 几何求解器的动作平均绝对误差为 0.00367，整段回放成功率为 93.1%；点图求解器对应为 0.01055 和 90.8%。神经解码时两种表示的误差接近，CCM 与点图回放成功率分别为 91.4% 和 89.8%。真正从 RGB 视频恢复动作时，CCM 加神经解码器相对直接预测动作，将误差从 0.02229 降至 0.01653，成功率从 78.5% 升至 88.5%。原文未给混合动作误差指定单一物理单位，这些结果支持的是表示与恢复管线的有效性。

作者报告，动作条件视频预测在结构相似度 SSIM 和峰值信噪比 PSNR 上取得被比较方法中的最佳值，分别为 0.8143 和 27.45 dB；无动作条件的视频生成对应为 0.7674 和约 24.66 dB。比较还包括 Ctrl-World、掩码视觉动作 MVA 和点图，其中后三种视觉表示使用同一 Wan2.2 初始化。优势并非覆盖每个指标：感知距离 LPIPS 越低越好，MVA 为 0.1094，优于 Mira-Action 的 0.1153。因此证据支持较好的综合图像保真度，不等于所有视觉指标领先，也不直接证明长期物理预测正确。

作者报告，在采用机器人数据预训练初始化的八任务策略比较中，CCM 神经解码成功率为 48.1%，高于 MVA 的 25.5%、点图神经解码的 31.9% 和 OpenWAM 的 45.1%；CCM 求解器为 35.5%，并未超过 OpenWAM。没有机器人预训练时，两种 CCM 路线分别只有 25.6% 和 13.5%，说明初始化影响很大。消融中，同时生成 RGB 与 CCM 比只生成 CCM 将成功率从 43.1% 提至 48.1%；求解器仅做粗初始化为 3.3%，加入细化后为 35.5%，表明几何细化比粗初始化更关键。

作者用跨机器人实验检验“共同格式”是否有用，而不是假设不同机器人天然共享同一坐标空间。训练时尽量对齐各机器人参考姿态，使对应部位有相近 CCM 颜色；每机器人每任务用 50 条干净示范训练五轮，并在 100 个随机场景测试。五机器人联合学习摆放汉堡与薯条时，CCM 求解器平均成功率为 33.2%，OpenWAM 为 2.0%。另在三项任务中留出一种机器人，未见过的 Aloha-AgileX 和 Piper 分别达到 29.7% 和 13.0%，对照为 11.3% 和 2.7%；测试仍需提供目标机器人的几何、运动学和标定。

作者报告，大规模 RGB-CCM 预训练进一步改善策略表现。数据混合 DROID、AgiBot World Beta 和两类 TableVerse 仿真轨迹，共 79,400 段、526.77 小时，形成约 518 万个九帧窗口；从 OpenWAM Foundation 初始化，在 32 张 A800 上预训练一轮，再按原有每任务 50 条干净示范微调五轮。神经解码成功率从 48.1% 升至 60.75%，求解器从 35.5% 升至 64.75%。作者认为求解器更能利用改善后的表面对应，但这只是解释性假设；实验直接支持的是该扩展数据方案带来了收益。

作者的真实机器人证据来自 Unitree G1-D 上两项任务，均使用神经解码，每任务每方法测试 10 次；Mira-Action 与 Fast-WAM 都用每任务 50 条专家轨迹训练五轮。苹果入篮任务在测试时增加其他水果干扰，成功率由对照的 40% 提至 80%；抓杯任务改变杯子位置，成功率由 20% 提至 70%。这说明方法在这两类具体扰动下有收益，但样本很小，且没有在这些真实实验中验证几何求解器或未见机器人迁移。

## 适用边界与注意事项

从已提供证据看，主要边界仍是预测 CCM 的质量，以及几何先验和测试范围。作者在 800 段轨迹中发现，求解失败组的前景交并比低于成功组（0.7629 对 0.8634），归一化坐标误差更高（0.1674 对 0.1078）；这是相关性证据，不能单凭它确定失败原因。正文未给出标定误差、严重遮挡或控制延迟的系统测试，也未报告推理耗时，因而不能据此判断实时部署能力。本文解读依据完整抽取的正文及表格文字，并不代表图像、公式排版和附录已被独立核验；所有性能数字仍是作者报告，而非外部复现。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：Mira-Action serves as both a conditioning signal for action-conditioned world modeling and a prediction target for robot action prediction.

> A6（该引文获审阅确认）：The solver recovers robot commands by fitting canonical surface correspondences using known robot geometry, kinematics, and camera calibration, without additional training.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：This requires video models to learn an additional mapping between robot commands and visual observations, complicating the use of pretrained video priors for robotic world modeling

> A10（该引文获审阅确认）：Mira-Action instead assigns each surface point a fixed, normalized canonical coordinate, making surface correspondence explicit across time and views.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A14（该引文获审阅确认）：The coordinate system and normalization scale remain fixed for each embodiment and are shared by rendering and action decoding.

> A14（该引文获审阅确认）：As the robot moves, each surface point retains its canonical coordinates while its image location changes.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A15（该引文获审阅确认）：Corresponding tokens use the same spatiotemporal positional encoding, and DiT attention allows information exchange between the streams.

> A16（该引文获审阅确认）：Condition latents remain clean and receive zero noise-level embeddings, while only target latents are noised.

> A17（该引文获审阅确认）：We update the full DiT and modality embeddings while freezing the VAE and text encoder.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A22（该引文获审阅确认）：Mira-Action supports three applications by varying which RGB and CCM streams are observed and which are generated.

> A25（该引文获审阅确认）：We then acquire a new RGB observation, render its CCM from the updated robot state, and repeat generation and execution.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A19（该引文获审阅确认）：Following DreamGen \[15\], we encode CCM frames with SigLIP \[34\] and use an action DiT to predict action chunks conditioned on the resulting visual features and the current robot state.

> A20（该引文获审阅确认）：Given the robot model, camera calibration, and current joint state, we recover the configuration sequence in two stages: coarse initialization and fine refinement.

> A21（该引文获审阅确认）：Finally, we convert the recovered configurations into end-effector motions and gripper commands.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A28（该引文获审阅确认）：We use Wan2.2-5B \[35\] as the video backbone and DreamGen-style neural decoders \[15\] with approximately 0.5B parameters.

> A28（该引文获审阅确认）：The evaluations in Secs. 4.2 to 4.5 share the same 800 random scenes \(100 per task\).

> A28（该引文获审阅确认）：For policy execution in Sec. 4.5, Wan2.2 and the neural decoder are trained for 5 epochs on 50 clean demonstrations per task.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A29（该引文获审阅确认）：We use ground-truth representations reconstructed through the VAE, excluding video-generation errors.

> A29（该引文获审阅确认）：With solver-based decoding, CCMs achieve substantially lower MAE \(0.00367 vs. 0.01055\) and higher replay success \(93.1% vs. 90.8%\), highlighting the benefit of explicit canonical surface correspondence for geometric action recovery.

> A33（该引文获审阅确认）：CCM Inverse reduces MAE from 0.02229 to 0.01653 and improves replay success from 78.5% to 88.5% \(Table 3\), supporting CCMs as an effective intermediate for accurate action recovery.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A31（该引文获审阅确认）：Table 2 shows that Mira-Action improves all three metrics over image-to-video generation and achieves the highest SSIM \(0.8143\) and PSNR \(27.45 dB\), with the best average rank \(1.33\).

> A32（该引文获审阅确认）：MVA 0.1094 ± 0.0016

> A32（该引文获审阅确认）：Mira-Action \(Ours\) 0.1153 ± 0.0016

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A35（该引文获审阅确认）：Mira-Action \(neural\) achieves 48.1% success versus 25.5% for MVA and 31.9% for Pointmap \(Table 4\), suggesting that CCMs better support the adaptation of pretrained video backbones for robot action prediction.

> A36（该引文获审阅确认）：With robot pretraining, Mira-Action \(neural\) surpasses OpenWAM \(45.1%\) by 3.0 percentage points.

> A36（该引文获审阅确认）：Mira-Action \(solver\) 7.0 4.0 51.0 15.0 6.0 5.0 17.0 3.0 13.5

> A36（该引文获审阅确认）：Mira-Action \(neural\) 68.0 16.0 38.0 26.0 18.0 4.0 29.0 6.0 25.6

> A42（该引文获审阅确认）：Average C2R success across eight tasks also increases from 43.1% to 48.1%, suggesting that improved CCM generation translates into better decoded actions.

> A43（该引文获审阅确认）：Coarse initialization only 3.3 Previous-frame init. + refinement 33.9 Full solver 35.5

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A26（该引文获审阅确认）：Canonical coordinates are defined within each embodiment.

> A38（该引文获审阅确认）：Both methods start from Wan2.2 and train for five epochs on 50 clean demonstrations per robot for each task.

> A39（该引文获审阅确认）：Mira-Action outperforms OpenWAM on all five, averaging 33.2% success compared with 2.0% \(Table 5\(a\)\).

> A40（该引文获审阅确认）：Averaged over the three tasks in Table 5\(b\), Mira-Action scores 29.7% on Aloha-AgileX and 13.0% on Piper, compared with 11.3% and 2.7% for OpenWAM.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A44（该引文获审阅确认）：Total 79,400 20,830,586 526.77 5,179,473 100.00

> A49（该引文获审阅确认）：Each window contains nine frames

> A50（该引文获审阅确认）：We initialize Wan2.2 from OpenWAM Foundation \[39\] and pretrain it for one epoch on 32 NVIDIA A800 GPUs.

> A51（该引文获审阅确认）：Compared with direct finetuning from OpenWAM Foundation, success rises from 48.1% to 60.75% with the neural decoder and from 35.5% to 64.75% with the solver \(Table 4\).

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A41（该引文获审阅确认）：To evaluate joint video-action generation for real-world policy execution, we evaluate Mira-Action with neural action decoding on a Unitree G1-D robot in two task settings \(Figure 5\), with 10 trials per task.

> A41（该引文获审阅确认）：As shown in Figure 5, Mira-Action outperforms Fast-WAM \[45\] in both settings, improving success from 40.0% to 80.0% for visual robustness and from 20.0% to 70.0% for spatial generalization.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A45（该引文获审阅确认）：Failed solver rollouts have lower foreground IoU \(0.7629 vs. 0.8634\) and higher normalized L1 error \(0.1674 vs. 0.1078\) than successful ones.

> A20（该引文获审阅确认）：Given the robot model, camera calibration, and current joint state, we recover the configuration sequence in two stages: coarse initialization and fine refinement.

</details>

## 资料来源与阅读范围

- [Mira-Action: Canonical Visual Action Maps for Robotic World Models](https://arxiv.org/abs/2612.36781v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-8c27019e6099/original.md)。
