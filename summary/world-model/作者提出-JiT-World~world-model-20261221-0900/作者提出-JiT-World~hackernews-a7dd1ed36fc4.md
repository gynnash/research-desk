---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261221-0900
title: 'Just-in-Time Worlds: An Agentic World Model That Grows Where You Go'
source_url: https://arxiv.org/abs/2612.22951v1
source_id: paper-c95ba665-b555-4561-a655-354dc350cf82
collection_original: collection/world-model/world-model-20261221-0900/items/hackernews-a7dd1ed36fc4/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-21T07:28:55.188588+00:00'
---

# Just-in-Time Worlds: An Agentic World Model That Grows Where You Go

作者提出 JiT-World，研究如何让可探索的虚拟世界随用户移动即时扩展，同时保留交互后果并继续更新视野外的事件。这里的世界模型不仅生成画面，还需要维护“什么物体在哪里、发生了什么”。方法让编程智能体负责布局和行为，让世界引擎保存状态，再用二维框引导视频模型生成细节。作者报告，这种分工比粗网格降低了构建成本，并在测试场景中呈现了视野外的位置变化；这些结果支持该框架的可行性，但不等于已经验证无限规模探索或任意复杂交互。

## 论文要解决什么问题

作者认为，已有方法的主要困难是画面记忆、显式状态与构建速度不能兼得。视频模型可以回忆看过的画面，却没有可回忆的观察来记录视野外发生的搬动；编程智能体能维护三维世界，但实时编写每个表面和动作代价过高。粗网格等中间表示又要求智能体制作几何，并增加训练视频配对的难度。因此，论文要回答的是：能否用足够简单、又能从真实视频学习的接口，把持久状态与细致画面连接起来？

## 方法如何运作

作者提出用框表达物体级空间意图，而不把粗糙几何误当作必须遵循的形状。每个实体都有持久身份、文字描述和三维包围框，即表示其位置与占据范围的长方体；形状、纹理、关节姿态和次级运动交给视频模型生成。例如搬运物体时，人物框和物体框规定相对位置与运动，文字说明“搬运”，模型补出手部动作。世界状态保存实体描述、框及运动和物体关系等交互状态；视觉历史另行保存生成过的外观。

新区域通过“先规划、再局部落位”写入世界。构建智能体读取世界描述和邻近上下文，制定包含物体模板、建筑内部及活动地点的区域规划；引擎检查支撑、碰撞和通行约束，不可行的室内布局退回修改，合格实体获得持久身份。同一区域复用缓存规划。构建在用户周围及前进方向异步执行，优先补齐最近的未建空间块，并限制可视距离，把施工藏在视野外；完成的空间块从下一视频块开始可见，重访时加载保存状态而非重新生成。

交互的持久性来自可执行程序改变状态，而不是只让画面看起来发生动作。非玩家角色，即 NPC，读取附近已加载世界的结构化信息，包括物体身份、位置、尺寸、支持操作、可达点与房间轮廓，再结合角色设定、对话和执行反馈编写导航、操作与交流程序。查询不受用户相机和遮挡限制。搬凳子时，引擎检查路径与落点、执行搬运并保存新位置；各视频块之间场景和实体文字保持固定，变化通过更新后的框传给视频模型。

视频生成读取的是二维框轨迹，而非三维几何本身。引擎按相机投影三维框，去除被其他框遮住的部分，再用紧贴剩余可见区域的二维矩形作为条件，完全遮挡的实体不输入。框轮廓视频经变分自编码器压缩后送入模型；区域注意力把实体文字绑定到对应框覆盖的视频区域，同时保留跨区域视觉联系。每次生成还读取首帧、上一视频块和按相机位置及朝向检索的两个历史块，使当前框规定“现在在哪里”，历史画面提供“以前长什么样”。

作者用真实视频中的检测与跟踪结果训练框接口，避免配套重建三维场景。训练集约含来自 Sekai、Sekai2 和 OmniWorld 的十万段视频，由 Qwen3.8 提供场景描述和物体类别，SetCon 跟踪实例并把掩码转成紧框。视频骨干为 MiniMax-H3，冻结原权重、训练秩为128的低秩适配器，分辨率为832×480。训练先用124帧片段学习框与文字控制，再适配为17帧一块的因果生成，最后通过分布匹配蒸馏压缩至四步去噪；推理首帧由 GPT-Image 提供，历史则来自此前生成结果。

## 结果与证据

作者在30个场景中比较五个视频生成基线，但只有三者属于相同框条件对照：SolarRenderer、LynnReal-Omni 和 EdenLive 接收相同二维框；LingBot-World-Fast 与 SANA-WM 只接收相机轨迹，属于参考对照。空间跟随采用交并比 IoU，即目标框与检测框的重叠程度：按每秒2帧采样移动轨迹，漏检记零。GPT Astra 对匿名帧序列的动作完成度和视觉质量打0—4分，另报 VBench-I2V 指标。这些评价分别衡量空间跟随、自动评分和视频质量，不能相互替代。

作者报告的优势集中在指定运动跟随和动作评分，并非所有视觉指标都最好。JiT-World 的 IoU 为0.691，高于最强基线 EdenLive 的0.512；动作完成度为3.80分，视觉质量为3.53分，LynnReal-Omni 对应为3.60和3.33分。但 JiT-World 的 VBench 综合质量为77.34分，低于 SolarRenderer 的78.95分。因此，结果更直接支持“更好遵循框条件”，而不是“整体画质全面领先”。

构建实验显示，框主要节省了智能体输出和准备时间。在30组成对、每场96个物体的测试中，DeepSeek Flash 首次响应平均输出981.0个框表示词元，而 Three.js 粗网格需11,214.3个，为前者11.43倍；探索时空间块平均构建耗时分别为1.52秒与14.09秒。64物体森林案例提前16米启动构建，框在用户到达时已就绪，粗网格仍需等待7.69秒。抬起搬运和托盘交接的框准备时间分别为1.21、1.03秒，粗网格为4.53、6.56秒；这些是构建或交互准备耗时，不是视频端到端延迟。

框条件消融支持两种输入分工：轮廓视频提供主要空间约束，区域注意力进一步绑定物体语义。作者在双向模型中同时使用两者时，关键帧几何 IoU 为0.960；去掉区域注意力降至0.874，去掉框轮廓视频降至0.695，而 VBench 质量最多变化0.37分。这说明空间控制改善并不只是整体画质变化的伴随现象。不过，该消融使用双向模型，其关键帧几何 IoU 不应与流式基线比较中的检测 IoU 混为一谈。

历史检索和视野外更新提供了互补证据。相机位姿检索在重访视角的四项外观一致性指标上最好：DINO 为0.825，LPIPS 为0.154，PSNR 为20.10，SSIM 为0.504；但其 IoU 为0.592，略低于仅用上一块的0.600，说明外观一致性最优不等于空间指标最优。视野外动态则主要由案例展示：NPC 离开视野后登上石凳或走到红凳旁，相机返回时按新位置出现；折毛巾案例展示了不用细致动画资产生成布形和手部动作的可能性，并非大规模成功率测试。

## 适用边界与注意事项

作者明确承认，资源限制压缩了视频模型训练规模，外观和细粒度运动仍有缺陷。论文据此主张的是按需构建与持久交互可以纳入同一个框架，而非已经解决精确形变、接触或所有复杂行为的生成。框接口有意不规定详细形状与动作，因此这些细节仍依赖视频模型的生成能力。

从所提供正文看，更稳妥的判断是：JiT-World 验证了低成本状态接口的潜力，尚未充分验证长期运行的可靠性。正文未给出端到端生成帧率、长时探索的状态与存储增长、视野外交互的系统成功率，也未报告主要比较的误差区间；提前构建还依赖限制视距和异步准备，不能据此保证任意移动速度下都无等待。本次材料包含完整抽取的正文和表格文本，但不含补充材料实质内容，图像与公式呈现也未独立核验，因此不能把文中提到的补充实验当作已核查证据。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A40（该引文获审阅确认）：A box interface connects the world state that agents construct and modify to the video model that generates its visual detail.

> A40（该引文获审阅确认）：In our experiments, boxes reduce the cost of constructing regions and interactions compared with coarse meshes.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：Memory mechanisms can recall past observations \[32, 30\], but an object moved while out of view leaves no observation to recall.

> A5（该引文获审阅确认）：Writing mesh geometry slows construction when new regions and interactions must be ready as the user arrives.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A12（该引文获审阅确认）：Each entity has a persistent identity, a semantic description, and a 3D bounding box.

> A14（该引文获审阅确认）：World state stores object states, while visual history stores their generated appearance.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A16（该引文获审阅确认）：The world engine adjusts placements to satisfy support, collision, and passage constraints and returns infeasible interior layouts for revision.

> A17（该引文获审阅确认）：When users revisit a region, the world engine loads its saved state instead of constructing it again.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A18（该引文获审阅确认）：These queries ignore the user’s camera and occlusion, so NPCs can act on objects outside the current view.

> A18（该引文获审阅确认）：The world engine checks the path and placement, executes the transport, and saves the stool’s new location after release.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A19（该引文获审阅确认）：Fully hidden entities are omitted.

> A20（该引文获审阅确认）：To give box conditions semantic control, we bind each entity description d\_\{i\} to the video region traced by its box through regional attention.

> A23（该引文获审阅确认）：The first frame supplies initial appearance, the preceding block supports local continuity, and two retrieved blocks provide context beyond the recent window.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A26（该引文获审阅确认）：Our training set contains approximately 100,000 clips from Sekai \[23\], Sekai2 \[15\], and OmniWorld \[54\].

> A28（该引文获审阅确认）：We adapt the box-conditioned model to causal generation in 17-frame blocks \[17, 12\].

> A29（该引文获审阅确认）：We distill the causal model to four denoising steps with DMD \[45\] and timestep shift 3.

> A23（该引文获审阅确认）：The first frame comes from the real video in training and from GPT-Image at inference.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A31（该引文获审阅确认）：SolarRenderer \[7\], LynnReal-Omni \[26\], and EdenLive \[18\] receive the same 2D box conditions.

> A31（该引文获审阅确认）：IoU measures overlap between projected target boxes and Grounding DINO detections \[24\] on moving tracks, sampled at 2 fps, with missed detections scored zero.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A24（该引文获审阅确认）：0.691 3.80 3.53

> A31（该引文获审阅确认）：Its VBench quality score is within 1.61 points of the best baseline.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A32（该引文获审阅确认）：We average DeepSeek Flash’s first responses over 30 paired scenes.

> A33（该引文获审阅确认）：During exploration, a chunk takes 1.52 s to construct with boxes and 14.09 s with coarse meshes on average

> A35（该引文获审阅确认）：For lift-and-carry and tray handover, box setup takes 1.21 and 1.03 s.

> A34（该引文获审阅确认）：In the forest example \(Fig. 4\), boxes are ready on arrival and coarse meshes take another 7.69 s.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A38（该引文获审阅确认）：We use bidirectional models for the box-conditioning ablation.

> A38（该引文获审阅确认）：Removing regional attention lowers keyframe IoU from 0.960 to 0.874, and removing the box-outline video lowers it to 0.695, while VBench quality changes by at most 0.37 points \(Tab. 3\).

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A39（该引文获审阅确认）：Pose-based retrieval 0.592 0.825 0.154 20.10 0.504

> A37（该引文获审阅确认）：When the camera returns, the video model renders their updated positions from the projected boxes.

> A30（该引文获审阅确认）：For example, the towel-folding case represents the changing object extent with boxes, leaving cloth shape and hand motion to generation.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A41（该引文获审阅确认）：Limited resources constrained the scale of our video model training, which contributes to imperfections in appearance and fine-grained motion.

> A12（该引文获审阅确认）：Shape, texture, articulated pose, and secondary motion remain open to generation, guided by the supplied text and visual history.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A17（该引文获审阅确认）：We limit the viewing range and build new regions outside it to keep construction out of sight.

> A37（该引文获审阅确认）：Supplementary Sec. A varies only the NPC action within the same scene.

</details>

## 资料来源与阅读范围

- [Just-in-Time Worlds: An Agentic World Model That Grows Where You Go](https://arxiv.org/abs/2612.22951v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261221-0900/items/hackernews-a7dd1ed36fc4/original.md)。
