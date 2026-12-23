---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-2056-51337659317
title: 'EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations'
source_url: https://arxiv.org/abs/2612.37754v1
source_id: paper-4af52657-22d7-4f6c-8ab5-9666f549b6b6
collection_original: collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-a4cb0bb5e84f/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:52:30.128796+00:00'
---

# EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations

作者提出 EgoUniVerse，研究如何让一个第一人称世界模型同时生成视频、以米为尺度的头戴相机轨迹，以及与重力方向对齐的全身动作。关键是把相机和人体姿态改写成类似视频的二维图，再与预训练视频模型共同处理，并在姿态空间中加噪和去噪。作者报告，同一模型能够联合生成、从视频重建动作、按动作模拟视频，在两个数据集上显著降低重建误差；这些结论目前限于短片段、已知相机内参和固定手指姿态的设置。

## 论文要解决什么问题

作者要解决的不是单独生成逼真画面，而是让画面、视角移动和身体动作彼此一致。第一人称视频中，佩戴者运动同时改变相机轨迹和可见内容，但大部分身体又在视野之外。既有动作估计器通常不生成视频，有些还需要额外提供真实尺度的头部轨迹；动作条件视频模型则不能反向恢复动作。把它们串联会继承各自的输入要求和误差，已有联合生成方法 EgoTwin 还要求不可直接从画面观察的初始身体姿态。

## 方法如何运作

作者用三种六通道二维图连接视频与运动。相机射线图在每个视频像素上存储世界坐标中的观看方向和相机中心，分别携带旋转与真实尺度的位移。规范人体图把人体模板表面展开为固定的人形布局，每个位置始终对应同一个身体表面点，记录其三维位置和法线，因此也能保存视野外的身体。第一人称人体渲染图则只画出当前可见部分，记录表面位置和模板位置，把身体部位直接对应到视频像素。

作者用双塔网络让视频与这些运动图交换信息。视频塔和具身塔都来自预训练视频 Transformer；轻量卷积编码器将射线图、人体渲染图转换为与视频空间对齐的特征单元，将规范人体图转换为另一组特征单元。每层先在塔内计算注意力，再进行双向跨塔注意力。两塔共同微调，但具身塔读取视频特征时会阻断相应梯度，以保护预训练视频先验。运动图不经过视频变分自编码器，避免其有界输入范围和重建误差破坏尺度精度。

作者认为，加噪的位置决定模型是否真正利用视频。每帧运动图有超过一百万个数值，却主要由6个相机参数、69个人体姿态参数和共享体形决定；若逐像素独立加噪，模型可以利用这种冗余平均掉噪声，从图中读回姿态，而不必看视频。作者改为先对姿态加噪，再渲染运动图。这里的“姿态流形”指遵守旋转等几何约束的姿态空间：位置和体形线性插值，旋转沿相应几何路径插值，使中间状态始终能渲染为有效姿态。

作者在采样中始终保存姿态参数，而不是仅保存二维图。网络先预测射线图和规范人体图的变化速度，再用线性最小二乘投影求出最能解释这些变化的姿态更新，得到干净姿态估计，按下一噪声等级重新加噪并渲染。最终可直接读出相机轨迹与 SMPL-H 人体参数，无需另做迭代人体拟合。用于对齐可见身体的渲染图则来自干净姿态：模拟任务使用给定姿态，重建和联合生成使用上一步估计，初始为空。

作者用两路噪声等级切换任务，而不是训练三个独立模型。联合生成以首帧和可选文字为条件，同时去噪视频与具身状态；重建保持输入视频干净，只生成相机和身体；模拟保持给定相机与身体干净，只生成后续视频。训练时逐片段抽取任务，合并视频速度损失、姿态诱导的图速度损失和人体渲染辅助损失，并随机丢弃文字提示。模型从视觉推断尺度、重力和初始姿态，依赖人体、场景典型尺寸及头部离地高度等先验。

## 结果与证据

作者的实验覆盖 NymeriaPlus 和 Ego-Exo4D，分别提供约13.4万、6.8万个训练窗口；每窗53帧、10帧/秒、512×512像素。800个测试窗口分别来自两者的470和330个窗口，测试佩戴者与地点不出现在训练中。作者还重拟合1,002段 NymeriaPlus 记录，使外部视角关键点的中位重投影误差从26.3降至7.2像素，第一人称手腕误差从11.1降至6.5像素。模型基于 Cosmos3-Nano，共156亿可训练参数，用16张H100训练3万步、总批量16，推理采用35步采样。

作者报告，重建任务中所有方法最终只接收第一人称RGB视频，需要头轨迹的基线由 Pi3X 从同一视频补足输入，且另行重训了 UniEgoMotion。世界坐标平均关节位置误差衡量身体在全局空间中是否放对：EgoUniVerse 在两数据集上分别为11.4和12.5厘米，最佳基线分别为22.9和29.9厘米。其相机旋转误差为3.31°和2.90°，平移误差为6.9和6.0厘米。作者还指出，基线在相机陡峭朝下或佩戴者坐下时，容易分别估错尺度、重力或地板高度；这些案例解释了联合估计的潜在价值，但不是独立的分组统计验证。

作者报告，模拟视频更贴合给定动作，但并非所有画质指标最优。EgoControl 和 PEVA-XXL 均在相同数据与划分上重训；未微调的 Cosmos3-Nano 另作参照。EgoUniVerse 在两数据集的PSNR为16.38和17.38，LPIPS感知距离为0.417和0.349，均优于这些基线。生成视频中恢复出的相机旋转与给定轨迹相差4.01°和4.20°，EgoControl为8.42°和7.82°。但衡量视频分布差异的FVD越低越好，EgoControl取得74和132，优于本方法的79和150，因此不能把动作跟随优势概括成全面的视频质量优势。

作者用跨模态一致性评价联合生成，而不是把生成动作与唯一真实未来逐帧比较。Hand指标是在给定手部投影20像素范围内检测到对应手的百分比；联合生成时，“给定”指模型同时生成的身体。两数据集上，本方法为40.9%和43.1%，UniEgoMotion接EgoControl的串联系统为5.2%和14.3%；从本方法视频另用 EgoAllo加HaMeR恢复身体，则为28.9%和31.7%。这些结果支持联合输出更一致，但真实测试视频对应得分仍为80.2%和69.4%。最接近的 EgoTwin 因要求初始姿态且代码不可用，没有直接比较。

作者在同一骨干、同一数据、训练1.5万步的消融中，把表示和加噪机制的作用分开检验。模拟任务中，用姿态向量替代二维图使Hand从35.3%降至14.1%；只在推理时去掉人体渲染图则降至13.7%，而重建几乎不变。逐像素加噪在已知动作的模拟中反而更好，但在需要生成动作的重建和联合生成中最差：重建相机旋转误差为17.13°，完整方法为3.91°。在噪声等级0.9切换输入视频后，完整方法跟随新视频，逐像素加噪版本仍更接近旧视频，支持作者关于去噪捷径的解释。

## 适用边界与注意事项

作者承认，这仍是固定窗口的第一人称人体—相机模型，而不是完整的交互世界模型。它只生成53帧，手指姿态固定，也不显式建模手中交互物体或画面里的其他人。两个数据集均由同款眼镜采集，实验使用已知相机内参，因此尚未验证跨设备、未知内参的泛化。更长生成、可活动手指和手物交互均被列为后续工作；短片段上的一致性提升不能直接证明长期物理一致性。

从现有材料可判断，证据主要来自作者报告的基准实验、消融和定性案例，而非独立复现。输入包含抽取正文与表格文本，但附录只有内容介绍，没有实际展开，因此不能声称已核验附录中的完整数据处理、评价细节或额外结果，也不能把图注视为对图像本身的核验。代码、预训练权重与修订标签在材料中仍表述为将来发布，复现可行性还需要发布后的实际检查。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：We present EgoUniVerse, a unified egocentric world model that jointly models video, metric head-camera trajectory, and gravity-aligned full-body motion.

> A41（该引文获审阅确认）：Our model generates a fixed window of 53 frames.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A3（该引文获审阅确认）：Chaining these models inherits the inputs each one requires and the errors each one makes.

> A3（该引文获审阅确认）：EgoTwin \[81\] jointly generates egocentric video and full-body motion, but requires a known initial body pose, which is not directly observable since most of the wearer remains outside the view.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A16（该引文获审阅确认）：where the ray channels encode the rotation and the center channels carry the metric translation.

> A17（该引文获审阅确认）：Each location of the map thus has a fixed meaning, the same body point in every frame, and only its values vary with the pose.

> A19（该引文获审阅确认）：Pixels without a visible body surface remain empty.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A25（该引文获审阅确认）：In each transformer layer, self-attention runs within each tower and cross-attention then runs in both directions \[34\], reusing the self-attention projections of each tower.

> A25（该引文获审阅确认）：We stop the gradients at the video keys and values that the embodied tower attends to, which protects the pretrained video prior from the embodied losses \[17\].

> A20（该引文获审阅确认）：We therefore bypass the video VAE and use trainable map encoders \(Sec. 3.4\).

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A20（该引文获审阅确认）：Yet each frame holds over 10^\{6\} values determined by only 6 camera and 69 body pose parameters and the shared shape.

> A21（该引文获审阅确认）：The raymap and the body map rendered from \\mathcal\{E\}\_\{\\sigma\_\{E\}\} reflect one noisy pose and carry no independent noise to average out, which removes the shortcut and keeps every intermediate state a valid pose that can be rendered at every step.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A22（该引文获审阅确认）：We therefore recover the pose velocity that best explains the prediction by a linear least-squares projection P

> A23（该引文获审阅确认）：The state thus remains in pose parameters at every step, and the generated maps need no iterative body fitting afterwards.

> A24（该引文获审阅确认）：In simulation, it comes from the given pose, and in reconstruction and joint generation, from the clean estimate

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A14（该引文获审阅确认）：The three tasks differ only in the noise levels.

> A27（该引文获审阅确认）：We train the three tasks with one objective, sampling a task for each training clip and setting the noise levels accordingly.

> A13（该引文获审阅确认）：using the typical sizes of human bodies and scenes and the height of the head above the floor.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A29（该引文获审阅确认）：We evaluate on 800 test windows, 470 from NymeriaPlus and 330 from Ego-Exo4D.

> A29（该引文获审阅确认）：reduce the median re-projection error of the released labels from 26.3 to 7.2 pixels on the exocentric keypoints and from 11.1 to 6.5 pixels on the egocentric wrist detections

> A26（该引文获审阅确认）：We therefore refit the SMPL-H labels of 1,002 recordings

> A30（该引文获审阅确认）：and the model has 15.6B trainable parameters in total.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A34（该引文获审阅确认）：Every method thus receives only the egocentric RGB stream.

> A35（该引文获审阅确认）：It halves the world-frame joint error of the best baseline, from 22.9 to 11.4 cm on NymeriaPlus and from 29.9 to 12.5 cm on Ego-Exo4D.

> A31（该引文获审阅确认）：3.31 6.9 11.4 4.8 5.5 2.90 6.0

> A35（该引文获审阅确认）：these estimates fail when the camera looks steeply down or the wearer sits.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A36（该引文获审阅确认）：Our model has the best PSNR and LPIPS and follows the given camera and hands most closely on both datasets, while EgoControl has a lower FVD \(Tab. 2\).

> A31（该引文获审阅确认）：16.38 0.417 79 4.01 8.1 43.5 17.38 0.349 150 4.20 8.6 47.9

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A32（该引文获审阅确认）：40.9 3.21 6.6 43.1 3.90 11.4

> A33（该引文获审阅确认）：finds in the video within 20 pixels of their projection

> A33（该引文获审阅确认）：Real test videos with their ground-truth bodies score 80.2 and 69.4

> A37（该引文获审阅确认）：EgoTwin \[81\], the closest prior work, requires an initial body pose, and its code is unavailable.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A38（该引文获审阅确认）：We ablate the representation, the noise, and the body rendering on the same backbone and data at 15k steps \(Tab. 4\).

> A38（该引文获审阅确认）：Per-pixel noise follows the given motion more closely than ours in simulation, where it is given.

> A39（该引文获审阅确认）：When we switch the input video at noise level 0.9, ours follows the new video, while Per-pixel noise stays closer to the first one

> A34（该引文获审阅确认）：0.430 5.74 12.8 13.7

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A41（该引文获审阅确认）：It represents the body of the wearer with fixed finger poses and does not model the objects that the hands interact with or other people in the view.

> A41（该引文获审阅确认）：Both datasets are recorded with the same glasses, and we use their known camera intrinsics.

> A41（该引文获审阅确认）：We leave longer generation, articulated fingers, and hand-object interaction as future work.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A43（该引文获审阅确认）：This supplementary material provides method details \(Appendix A\), an analysis of independent noise on the maps \(Appendix B\), details of the data, training, and evaluation \(Appendices C and D\), and additional results \(Appendix E\).

> A43（该引文获审阅确认）：Code, pre-trained checkpoints, and our refined NymeriaPlus labels will be released.

</details>

## 资料来源与阅读范围

- [EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations](https://arxiv.org/abs/2612.37754v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-a4cb0bb5e84f/original.md)。
