---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-2056-51337659317
title: 'VoxWM: A Self-Evolving Voxel World Model'
source_url: https://arxiv.org/abs/2612.37697v1
source_id: paper-483a13b3-1abd-4d15-91c0-6eceef41d9c7
collection_original: collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-cba10a6bfa9f/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:54:46.569470+00:00'
---

# VoxWM: A Self-Evolving Voxel World Model

作者提出 VoxWM，研究交互式世界模型怎样在探索、编辑和环境变化同时发生时，仍能记住世界并生成一致画面。核心做法是把记忆交给显式三维体素地图，再让三个独立神经模块分别生成地形、推进物理变化和渲染图像。作者报告，该设计在受控方块世界中显著改善返回旧地点时的一致性、编辑保留和局部屏外演化；但这里的“持续世界”不等于任意远处都持续运行物理模拟。

## 论文要解决什么问题

作者要解决的是空间记忆、编辑保真、环境演化和观察稳定性难以兼得的问题。视频模型把世界压进有限的历史帧或缓存，长距离离开再返回时可能忘记场景；检索旧图像也不能直接更新看不见的三维区域。作者认为，已有 PERSIST 虽加入体素状态，却仍把生成、动力学和自回归渲染耦合在局部窗口内。因此，关键问题不是单帧是否逼真，而是世界状态能否跨越观察窗口持续存在，并独立于图像生成被更新。

## 方法如何运作

作者把全局体素地图设为唯一的持久状态接口。体素就是记录材料及局部物理状态的三维小格；每个区块含16×16×16个体素，词表有1,670种状态。地图用整数区块坐标索引的稀疏字典保存，不设固定空间窗口。每步依次执行外部交互、补齐新区块、推进动力学和渲染；放置、挖掘、碰撞等由程序处理。模拟按24 Hz组织，神经计算仅覆盖观察者周围27个区块，即48³体素，离开的区块仍留在地图中。

三个模块共享冻结的体素变分自编码器，但不通过它共享隐藏记忆。这个编码器把区块压缩为较小的连续潜变量，供各模块内部计算，再解码回离散体素；跨模块交换和跨步保存的仍是地图中的离散状态。动力学模块可读取滑动历史，但潜变量本身不作为跨步持久接口。这个区分使压缩计算与精确状态保存分离，避免把神经网络内部表示误当作世界存档。

作者的 VoxGen 只填补未探索区块，不重画已经保存的地形。它读取目标周围最多26个邻居，以邻居内容和相对位置为条件，从高斯噪声经20步欧拉积分生成新区块；没有邻居时则使用空条件，支持从空世界起步。多个新区块按中心到角落的顺序生成并写入空位置，使后生成的区块可以利用已落盘的周边结构。

作者的 VoxEvolve 预测“变化量”，而不是重新生成整个区块。它从同一份更新前快照并行读取27个活动区块，结合当前状态、最多48步历史差分及六个面邻居，预测潜变量增量。写回还要通过双重门控：区块变化概率超过0.5才解码，体素预测置信度超过0.8且类别确有变化才提交。这样既能跨区块传播水流、燃烧和凝固，又尽量不让解码噪声改坏静态地形。

作者的 Vox2Pix 将观察与世界更新彻底分开：输入只有局部48³体素和相机姿态，不读取过去的RGB帧，也不修改地图。它先把体素投影为包含不透明与半透明表面的屏幕条件，再用20步图像潜空间生成过程输出640×360画面。因此，渲染错误不会反向污染物理状态；对素材固定的应用，也可以在同一接口换用确定性图形引擎。这里消除的是历史画面递归反馈造成的漂移，不代表每帧都准确或连续帧毫无抖动。

## 结果与证据

作者在 Craftium 的留出种子上测试完整系统，并采用配对置换检验、95%配对自助置信区间和多重比较校正。静态返回测试含48条30秒轨迹，每条720帧，观察者离开至少32格后返回。相比 PERSIST-S/XL 及三个视频或视频记忆基线，VoxWM 的自返回感知距离LPIPS为0.1093，基线为0.4542—0.8595；该指标越低，返回前后画面越相似。作者报告，相对较强基线降幅约76%—81%，崩溃率为0，单进程显存为3.80 GB，对比 PERSIST 的33.4—38.1 GB；这些不是无限时长或实时吞吐测试。

编辑与屏外演化测试包含48个25秒回合，其中32个为单物理过程、16个为多物理过程，并与 PERSIST-S/XL 施加相同编辑和动态注入。作者报告，VoxWM 放置与挖掘保留率均为100%，编辑交并比为0.999，背景保留率94.2%；交并比衡量预测区域与目标区域的重合程度。动态交并比为0.395，对照为0.115和0.090，约提高3.4—4.4倍。但总体F1和节点准确率差异未达显著；作者将此归因于缓慢、随机的火灾过程，不能据动态交并比断言所有物理事件都预测准确。

动力学组件测试覆盖400条核心序列和100条长序列，包含水、熔岩、火和凝固，分别测试无历史启动与48步历史启动，最长190步。48步冷启动时，VoxEvolve 动态交并比为0.8558，PERSIST-S/XL为0.5323和0.5153；作者报告，至190步仍保持99.7%—99.9%的静态结构。诊断也显示，冻结编码器不加门控会带来约3.4%的逐帧静态闪烁，稀疏火状态的编码交并比仅约0.46，低于流体和凝固的0.68—0.93。这支持门控的必要性，同时暴露了表示能力的瓶颈。

空间生成测试使用3,000个留出48³世界，涵盖边界扩展、部分补全和无条件生成，对照 Dream-Cubed 与 PERSIST-S/XL。边界扩展任务中，VoxGen 的三维分布距离FID为10.90，三个对照为59.84—100.99，支持其生成分布更接近目标世界。但接缝指标并非全面最优：该任务中 VoxGen 为0.566，Dream-Cubed 为0.346，均为越低越好。作者指出，大量生成空气等退化输出也可能得到较低接缝分数；因此应结合分布质量和结构完整性判断，且 Dream-Cubed 的比较还受到跨域迁移及未提供生物群系标签的影响。

渲染组件在相同真实体素和姿态下比较，使用500个场景的2,500个视角，以及80段96帧视频。作者报告，Vox2Pix 将静态图像FID从148.53降至56.37，视频LPIPS从0.477降至0.391，静态自漂移从0.228降为0。但它不是所有指标都更好：静态SSIM从0.669降至0.610，洞穴LPIPS从0.528升至0.553；总体三维重投影一致性差异也不显著。结果更具体地支持“减少长程漂移”，而非全面改善短程平滑、几何一致性和各类场景画质。

## 适用边界与注意事项

作者明确区分了无限扩展的存储与局部运行的动力学。所谓屏外演化，只发生在观察者附近27个活动区块内；离开该范围的状态会冻结，返回后才恢复，不是全世界异步演化。火灾等缓慢、稀疏、随机过程尤其困难：训练中的过渡事件不足，加上确定性预测和保守门控，容易漏触发。渲染也仍有短程抖动和多步生成延迟，因此24 Hz的模拟设定不能直接理解为已经证明端到端实时运行。

作者将结论限定在能够提供精确三维真值的体素沙盒，而不是完整物理现实。向照片级连续场景、多智能体和刚体系统扩展仍属未来工作，开放词表与真实扫描也只是架构动机，不是已验证能力。因此，现有证据最有力地支持“外部离散状态加专用神经模块”在这一受控环境中的价值，尚不足以证明通用真实世界模拟。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：We introduce VoxWM \(Self-Evolving Voxel World Model\), a decoupled paradigm centered on an unbounded, explicit Global Voxel Map as the sole cross-module and cross-frame state interface.

> A32（该引文获审阅确认）：departing chunks freeze losslessly in \\mathcal\{M\} and resume upon re-entry rather than evolving asynchronously at arbitrary distances.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A7（该引文获审阅确认）：retrieved images remain lossy, view-dependent 2D projections that cannot reconcile unseen viewpoints or propagate physical updates outside the camera frustum.

> A8（该引文获审阅确认）：PERSIST confines its voxel state to a bounded local window, entangles spatial synthesis and dynamics within one autoregressive backbone, and retains autoregressive RGB rendering

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A11（该引文获审阅确认）：The persistent world state is an unbounded sparse dictionary \\mathcal\{M\} mapping integer chunk coordinates to non-overlapping 16\\times 16\\times 16 voxel chunks over a K=1\{,\}670 vocabulary encoding material identity and local physical state \(e.g., fluid level, orientation, or combustion state\).

> A11（该引文获审阅确认）：Each step executes four stages strictly via discrete reads and writes on \\mathcal\{M\}

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A11（该引文获审阅确认）：a shared frozen 3D Voxel VAE \(Kingma and Welling, 2014\) acts strictly as an internal per-module codec

> A12（该引文获审阅确认）：Once frozen, no latent crosses module boundaries or persists across steps \(Appendix A\).

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A15（该引文获审阅确认）：Conditioned on whatever persisted chunks exist among the 26 surrounding neighbors, VoxGen predicts a velocity field over the target chunk’s 64 standardized latent cells.

> A16（该引文获审阅确认）：Multi-chunk synthesis proceeds center-to-corner, writing strictly to unoccupied chunks in \\mathcal\{M\} \(Appendix A\).

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A13（该引文获审阅确认）：VoxEvolve predicts residual latent increments from each chunk’s current latent

> A14（该引文获审阅确认）：a category-agnostic dual gate with thresholds \(\\tau\_\{c\},\\tau\_\{v\}\)=\(0.5,0.8\) filters writebacks:

> A14（该引文获审阅确认）：skipping static decoding altogether and committing only high-confidence changes.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A17（该引文获审阅确认）：Because observation is stateless and read-only, temporal coherence inherits structurally from \\mathcal\{M\} , visual errors never corrupt dynamics, and closed-asset deployments can alternatively attach a deterministic engine renderer via the same interface.

> A31（该引文获审阅确认）：stateless single-frame decoding eliminates long-horizon drift at the cost of short-range jitter

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A18（该引文获审阅确认）：All evaluations run in Craftium \(Malagón et al., 2025\) over held-out seeds using two-sided paired permutation tests \(10,000 draws\), 95% paired bootstrap CIs, and Holm–Bonferroni correction \(Holm, 1979\).

> A21（该引文获审阅确认）：cutting self-revisit LPIPS by 76%–81%

> A21（该引文获审阅确认）：3.80 vs. 33.4–38.1 GB

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A19（该引文获审阅确认）：Track B tests online editing and off-screen evolution against PERSIST-S/XL over 48 25 s Y-shaped episodes \(32 single-, 16 multi-physics\)

> A21（该引文获审阅确认）：VoxWM retains 100% of placed and excavated edits \(0.999 edit IoU vs. \<0.02 \) with 94.2% background preservation

> A22（该引文获审阅确认）：Aggregate F1 and node accuracy miss significance solely due to slow, stochastic fire

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A24（该引文获审阅确认）：400 held-out core chains \(balanced across water, lava, fire, and solidification\) and 100 long-horizon chains

> A25（该引文获审阅确认）：sustaining 99.7%–99.9% static preservation through 190 steps.

> A25（该引文获审阅确认）：adds \\sim 3.4% ungated per-frame flicker—making dual gating essential

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A26（该引文获审阅确认）：We evaluate 3D world completion and synthesis on 3,000 held-out 48^\{3\} worlds

> A27（该引文获审阅确认）：cutting Face-9 3D-FID by 5 \\times –9 \\times

> A27（该引文获审阅确认）：Dream-Cubed suffers from cross-domain shift, fair omission of biome labels

> A27（该引文获审阅确认）：air-heavy outputs rather than higher realism.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A28（该引文获审阅确认）：500 static scenes \(2,500 surface, cave, and underwater views\) and 80 continuous 96-frame clips

> A29（该引文获审阅确认）：Vox2Pix cuts static FID by 62.0%

> A29（该引文获审阅确认）：Overall 3D reprojection consistency \( N=62 \) shows no significant gap

> A29（该引文获审阅确认）：lacking frame-to-frame context leaves Vox2Pix weaker in confined caves and translation FVD

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A32（该引文获审阅确认）：VoxEvolve advances only the active 27-chunk \( 48^\{3\} \) neighborhood around the observer \(including off-screen space\)

> A32（该引文获审阅确认）：causing deterministic dynamics with conservative gating to under-trigger.

> A31（该引文获审阅确认）：short-range jitter \(most visible in caves and translation\) and multi-step latency.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A33（该引文获审阅确认）：Our voxel sandbox provides exact 3D ground truth for rigorous evaluation of persistence, editing, and evolution rather than capturing full physical reality.

> A33（该引文获审阅确认）：Extending decoupled external state and self-evolution to photorealistic, continuous, multi-agent, and rigid-body domains via hierarchical or open-vocabulary 3D representations remains future work.

</details>

## 资料来源与阅读范围

- [VoxWM: A Self-Evolving Voxel World Model](https://arxiv.org/abs/2612.37697v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-cba10a6bfa9f/original.md)。
