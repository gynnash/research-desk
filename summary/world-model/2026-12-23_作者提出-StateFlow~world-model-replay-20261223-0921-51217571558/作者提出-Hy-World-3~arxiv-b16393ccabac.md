---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-0921-51217571558
title: 'Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation'
source_url: https://arxiv.org/abs/2612.34622v1
source_id: paper-0eb68627-fbf0-4f44-a922-b959475f910b
collection_original: collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-b16393ccabac/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T02:15:56.632552+00:00'
---

# Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation

作者提出 Hy-World 3，目标是把文字或参考图像变成清晰、可探索且可继续编辑的三维环境，而不只是生成一段观看视频。系统由生成器、重建器和组合器协作：先生成视觉观测，再建立持久三维场景，最后通过编程智能体拆分物体、替换资产。作者报告，在200个场景的第三方人工评测中，其全景图更受偏好，三维世界的五项平均评分也领先对照系统；但几何质量仍是短板，这些结果尚不能等同于物理仿真能力得到验证。

## 论文要解决什么问题

作者要解决的核心困难，是生成图像好看并不意味着它们能组成稳定、可交互的三维世界。不同视角生成的图像存在细微几何和外观差异，若直接把每张图都当成准确监督来拟合，会产生重影和模糊；即使重建出完整外观，场景仍缺少可独立操作的物体资产。此外，视频模型通常按时间排列画面，而探索场景需要识别“相隔很久却回到同一位置”的观测。方法因此分别改造空间编码、重建监督和资产编辑流程。

## 方法如何运作

作者把持久场景存储在三维高斯泼溅表示（3DGS）中，即以可渲染的高斯图元表示场景。系统接收文字、单张或多张参考图像，也可直接接收全景图；生成器能输出8K全景图，并以高斯场景、深度图和相机参数为条件，合成透视或全景新视角。重建器把这些观测写入三维表示，后续探索则读取同一场景作为空间参照，因此生成结果可以继续扩展和编辑，而非每次从头生成。

作者通过改变位置编码，把预训练视频扩散模型转成新视角生成器。旋转位置编码（RoPE）原本标记画面在时间序列中的位置，新方法改用相机位置和观看方向组成的六维位姿；训练中，将时间位置与相机位置的混合权重逐渐从前者移向后者，以保留预训练知识。这样，重访地点可以关注此前相近视角，而不受生成顺序距离限制。作者称内部测试生成了超过1200帧的连续序列，但没有给出这项测试的完整质量统计。

作者先用前馈重建建立几何底座，再优化外观，而不是从随机图元开始拟合所有生成图像。前馈重建指一次模型计算就联合预测相机位姿、深度、点云和高斯图元；已有相机参数或局部深度也能作为约束输入。由此得到贴合表面的初始场景后，生成图像只向内部修复模型提供外观参考，不直接进入逐像素的3DGS拟合损失，以减少不同视角之间的监督冲突。

作者的优化按空间位置逐步进行，让每次更新先融入共享场景，再处理下一处。在一个位置，系统从当前3DGS渲染多个互不重叠的方向，以附近生成图像为参考修复这些渲染，再拼成一张全景图，作为该位置唯一监督目标。多轮优化完成后才移动到下一位置，后续渲染便能读取前面已写入的改进。局部编辑还利用周围几何约束固定修改边界；最终除高斯场景外，也输出供交互使用的全局碰撞网格。

作者用组合器把“能观看的场景”进一步转成“可单独编辑物体的场景”。编程智能体反复编写和执行脚本、渲染结果、对照参考图修订：先对齐坐标和尺度，再调用多模态模型分离干净背景与前景物体，并合理补全遮挡区域。背景重新进入重建流程；前景由Hy3D转成带纹理网格。智能体根据轮廓和可靠标志点调整物体位置、朝向与尺度，并用简化几何代理约束支撑、附着和碰撞关系，避免漂浮或穿插。

作者通过光照校准和结构化导出保留编辑后的可用性。智能体估计场景光源，把新增网格的模拟阴影投射到周围3DGS上，使物体与背景的照明更协调；导出的Blender场景保留背景高斯、代理几何、独立资产及其标识、最终变换和支撑关系。更高层的布局控制则使用三维白模，即以简化几何规定房间连接、物体位置和相对尺度，再让其渲染深度约束新视角合成与重建，从而支持多房间或室内外场景组合。

## 结果与证据

作者报告的主要比较来自统一输入、统一协议下的人工评测，而非自动几何误差测试。基准由独立第三方构建，共200个场景，室外占58%、室内占42%；写实风格占43.5%，其余覆盖科幻奇幻、绘画插画、风格化三维、动漫和水彩。对照包括Marble 1.1-Plus、Hy-World 2.1与Lyra 2.0；Lyra不产生中间全景图，因此只参加三维世界评测。这使全景偏好与三维探索评分成为两组不同的证据，不能混算。

作者报告，全景生成的整体偏好率相对Marble为83.0%，相对Hy-World 2.1为94.0%。第三方评审对同输入生成的两张全景图进行成对比较，在输入遵循、几何一致性、细节与图像质量、整体美感四个维度打1—5分，并以场景内多数票决定偏好。优势主要体现在画质与美感；与Marble相比，输入遵循最常出现平局。几何一致性则既是优势最小的一项，也是自身得分最低的一项，因此偏好胜出不能解释为全景几何已可靠。

作者报告，三维世界评测由具有游戏美术背景的评审实际探索场景，按输入遵循、几何质量、视觉与纹理质量、空间可探索性、场景美感五项各打1—5分，再等权平均。Hy-World 3总均分为3.07，Hy-World 2.1为2.71，Marble为2.67，Lyra为1.50；它也是唯一超过量表中点3分的方法。相对Hy-World 2.1，纹理与视觉提高0.51分、几何提高0.37分；相对Marble，最大增益是输入遵循提高0.59分。但其几何仅2.66分，说明相对领先与绝对质量仍有明显差别。

作者以应用示例展示编辑与交互，但这些示例不是额外的成功率评测。局部扩展、增加或删除内容只重建受影响区域；替换为网格后，前景物体可独立移动、旋转和缩放。实时探索则把新视角模型蒸馏成自回归生成器，沿用户轨迹逐帧生成，以持久3DGS补足未观测区域或退化细节；课堂和城镇广场两段展示在回到起点时保持视觉一致。游戏示例另由Hy3D提供角色道具、Hy4实现玩法逻辑，不能归为Hy-World 3独立完成全部游戏开发。

## 适用边界与注意事项

作者承认，持久三维表示并不能消除所有观测缺口：复杂场景仍可能有未观察部分，极端视角下细节也会退化。生成式探索提供的是合理补全，不是对隐藏区域真实结构的测量。报告将几何质量列为下一步主要改进方向，把更广泛的具身智能和VR应用作为后续方向；因此现有证据主要支持静态环境生成、视觉探索和资产编辑，而非已经证明任意交互下都保持准确世界状态。

从所给正文能作出的审慎判断是：报告较有力地展示了整套系统的人工感知优势，但还不足以分离各项设计的贡献。材料未给出位置编码、逐位置优化或组合器的量化消融，也未交代评审人数、置信区间、训练与推理硬件预算，以及“实时”的帧率或延迟；8K全景和超过1200帧序列也不能替代世界面积、几何精度或交互成功率指标。本次依据完整抽取的正文及图注解读，未独立核验图像内容或公式渲染，不能把应用展示视作物理仿真和动态任务的全面验证。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 5 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。
- 第 14 段：未提供可核查的原文引文；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：Hy-World 3 brings these capabilities together through three complementary modules: generator, reconstructor, and composer.

> A21（该引文获审阅确认）：Our benchmark consists of 200 scenes spanning diverse visual styles and scene types, as summarized in Figure 5.

> A35（该引文获审阅确认）：Geometric quality, the lowest-rated dimension for Hy-World 3, is the main direction for future improvement, together with broader use in embodied AI environments and VR experiences.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A12（该引文获审阅确认）：Fitting 3DGS directly to generated views as ground truth with random updates introduces conflicting gradients, causing ghosting and blur \(top\).

> A16（该引文获审阅确认）：the scene still lacks the fine-grained, interactive mesh assets that downstream simulation requires.

> A9（该引文获审阅确认）：A video model orders its frames with temporal RoPE, which encodes when a frame appears in the sequence, whereas novel view synthesis is concerned with where each view is observed.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A7（该引文获审阅确认）：Hy-World 3 accepts a text prompt, one or more reference images, or a panorama as input and produces a navigable 3DGS scene that supports further authoring with mesh assets, as shown in Figure 1.

> A8（该引文获审阅确认）：Our panorama generation model supports conditioning on a text prompt or single/multiple reference image\(s\), and generates panoramas at 8K resolution.

> A9（该引文获审阅确认）：The model supports diverse 3D conditions, including Gaussian splats, depth maps, and camera parameters.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A9（该引文获审阅确认）：We therefore replace the temporal index of each frame with a camera-indexed position derived from its 6-D camera pose, i.e., the camera position \(x,y,z\) and the viewing direction, as illustrated in Figure 2.

> A10（该引文获审阅确认）：where t\_\{i\} is the original temporal position of the i -th frame, c\_\{i\} is its camera-indexed position, and \\alpha is gradually annealed from 0 to 1 during training.

> A10（该引文获审阅确认）：In internal tests, we generated continuous sequences of more than 1,200 frames.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A11（该引文获审阅确认）：The model retains the ability to jointly predict camera poses, depth maps, point clouds, and Gaussian splats in a single forward pass.

> A13（审阅未支持）：Rather than directly fitting these conflicting views from scratch, we first initialize a structured, surface-aligned scene via feed-forward GS prediction, and then use the generated views solely as appearance references for an internal GS restoration model, as illustrated in Figure 3.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A13（该引文获审阅确认）：Since the views do not overlap, each direction is restored exactly once, and \\hat\{P\}\_\{k\} forms a conflict-free target that serves as the exclusive supervision at location k .

> A14（该引文获审阅确认）：Additional geometric constraints anchor the updated splats to their surroundings, preserving 3D consistency and visual coherence across the boundary.

> A14（该引文获审阅确认）：In addition to the optimized 3DGS scene, the reconstructor exports a mesh of the scene geometry as part of its final output, which serves as global collision geometry for downstream interaction.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A17（该引文获审阅确认）：Within this harness, the agent works in a closed loop: it writes and executes scene-specific scripts, renders the results from the reference cameras, and revises the scripts until the renders agree with the reference observations.

> A17（该引文获审阅确认）：Hy3D \[46\] converts each isolated object into a textured mesh.

> A18（该引文获审阅确认）：every object must be supported by or attached to the background, and no object may interpenetrate the proxy or other assets.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A18（该引文获审阅确认）：The composed scene is exported as an editable Blender scene that retains the background 3DGS, the proxy geometry, and the individual assets together with their identifiers, final transforms, and support relationships.

> A32（该引文获审阅确认）：Depth maps rendered from the blockout then condition novel view synthesis and 3DGS reconstruction, helping the rendered views and reconstructed scene follow the planned geometry.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A20（该引文获审阅确认）：All methods receive the same inputs and are evaluated under a unified protocol.

> A20（该引文获审阅确认）：Since Lyra 2.0 generates 3D scenes without producing an intermediate panorama, it is included only in the evaluation of explorable 3D worlds \(Sec. 3.2\), whereas the panorama evaluation \(Sec. 3.1\) compares Hy-World 3 with Marble 1.1-Plus and Hy-World 2.1.

> A21（该引文获审阅确认）：Across scene types, outdoor scenes account for 58.0%, with the remaining 42.0% indoor.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A22（该引文获审阅确认）：The overall preference, decided by a holistic vote per scene, is 83.0% against Marble 1.1-Plus and 94.0% against Hy-World 2.1.

> A23（该引文获审阅确认）：Raters also cast an overall preference, and both the per-dimension verdict and the overall preference of a scene are decided by majority vote.

> A24（该引文获审阅确认）：Geometric consistency is the dimension where our margin is narrowest and where Hy-World 3 receives its lowest scores, though our panoramas still win more scenes than they lose.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A27（该引文获审阅确认）：all raters have professional backgrounds in game art.

> A28（该引文获审阅确认）：Its largest gains over Hy-World 2.1 are in visual and texture quality \(+0.51\) and 3D geometric quality \(+0.37\).

> A28（该引文获审阅确认）：Hy-World 3 is also the only evaluated method to achieve an overall mean score above 3.0 on the five-point rating scale, scoring 3.07 compared with 2.71 for Hy-World 2.1, 2.67 for Marble 1.1-Plus, and 1.50 for Lyra 2.0.

> A28（该引文获审阅确认）：Geometric quality remains the lowest-rated dimension for Hy-World 3 \(2.66\).

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A30（该引文获审阅确认）：These operations preserve the surrounding environment, enabling users to expand and refine a world without rebuilding the entire scene.

> A33（该引文获审阅确认）：In both examples, the view matches the initial observation when the camera returns to its starting point.

> A36（该引文获审阅确认）：Hy-World 3 supplies the 3DGS environments, Hy3D generates mesh characters and props, and Hy4 implements gameplay logic and integrates the assets.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A33（该引文获审阅确认）：Although the reconstructed 3DGS world supports exploration over a large area, parts of complex scenes can remain unobserved, and fine detail can degrade at extreme viewing angles.

> A33（该引文获审阅确认）：Generative exploration uses the 3DGS scene as a persistent spatial reference to synthesize plausible content in unobserved regions and restore detail where direct rendering degrades.

> A35（该引文获审阅确认）：Geometric quality, the lowest-rated dimension for Hy-World 3, is the main direction for future improvement, together with broader use in embodied AI environments and VR experiences.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> 未提供可核查的候选引文。

</details>

## 资料来源与阅读范围

- [Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation](https://arxiv.org/abs/2612.34622v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-b16393ccabac/original.md)。
