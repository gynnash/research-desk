---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261224-2231-51605248584
title: 'Atlas: Persistent Spatial Memory for Map-Grounded World Generation'
source_url: https://arxiv.org/abs/2612.35528v1
source_id: paper-209fe986-6901-4e9e-ba3f-ed241f591f36
collection_original: collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-24T15:21:13.619351+00:00'
---

# Atlas: Persistent Spatial Memory for Map-Grounded World Generation

作者提出 Atlas，研究交互式视频世界模型如何在角色离开后返回时，仍生成同一个地方、同一类实体，而不是重新编造场景。核心办法是同时生成第一人称画面和俯视地图，再把外观记忆绑定到地图位置，让记忆随探索空间扩展，而非随视频时长不断堆积。作者报告，在 Minecraft 村庄中，地图窗口内往返后的实体种类保持率达到77%，对照方法最高为21%。这一结论主要适用于本文的受控村庄与返回测试，不能直接视为任意开放世界中的长期一致性保证。

## 论文要解决什么问题

作者认为，原有记忆方案的关键困难是按时间存储观察，而重访一致性需要按空间保存状态。检索历史帧会反复保存同一地点，存储需求随生成长度增长；实体移动后，旧画面又会过时。缓存注意力计算中的键和值也有类似问题，因为缓存内容不会随世界变化自动更新。本文要回答的是：模型能否自己生成空间参照，在正确位置读取旧信息，并用新观察原位更新，而不是每次从历史视频重新推断世界。

## 方法如何运作

Atlas 把世界状态分成布局和外观两部分。作者使用扩散 Transformer，即通过迭代去噪生成内容的网络，根据前两组画面—地图、角色动作和已存记忆，联合生成下一组画面与地图。地图只表示布局、实体位置和角色朝向，不提供颜色、纹理等外观，因此另设按世界坐标索引的外观记忆。动作包括停留、前进、左右转及其组合；地图缓存和外观缓存共同提供超出短期画面上下文的信息。

地图既约束重访布局，也承担推理时的定位。作者让局部窗口保持固定朝向，每次生成期间固定窗口中心，把重新进入窗口的旧地图单元注入去噪过程，但排除角色标记及视锥附近，以便角色移动和转向。生成结束后，检测地图中的角色标记，决定下一步窗口中心；当前读写仍使用旧中心。这样不必把“前进”动作直接当成实际位移，避免角色撞墙时仍错误推进坐标。离开窗口的布局继续保存在全局缓存中。

外观写入依赖地图特征把第一人称内容关联到位置。作者在生成完成后，把干净的画面和地图再次送入同一个网络，不加噪声，并使用空动作和中性记忆；地图特征通过注意力获取画面信息，再投影为各位置的候选外观编码。学习到的写入门控制新旧编码的混合比例，低于0.5的门值直接停止写入，防止微弱更新逐渐冲淡旧记忆。窗口外或写入门关闭的位置保持不变，因此当前看不到的内容不必被新画面覆盖。

读取记忆时，作者按地图使用的同一世界地址取回外观编码，并让记忆单元借用对应地图单元的注意力“键”，也就是决定应关注哪个位置的匹配信息；记忆自身提供承载外观的“值”。这种设计复用地图与画面的对应关系，而不是另加独立的记忆检索网络。只进入过地图、却未进入第一人称视野的位置，可以有布局缓存而没有外观记忆。每轮去噪都从同一份已读编码开始，只有完整画面生成后的独立写入操作才改变持久状态。

作者不提供标准外观记忆答案，而是通过后续生成是否正确来学习该存什么。训练先学习双向联合生成，再学习动作条件下的因果预测，最后加入记忆。长片段的各帧先独立产生候选写入，再按时间累积；预测目标帧时只读取此前观察，避免把目标自身写入答案。生成损失训练外观编码及写入特征，数据集可见性标签单独训练写入门，推理时无需这些标签。作者还遮蔽近期画面上下文，并在一半样例中使用模型生成的上下文，促使模型使用记忆并适应自身误差。

## 结果与证据

实验主要使用 Minecraft 引擎中的平坦村庄，包含建筑和静止的羊、牛、村民等实体，并将完整世界留作评测。作者记录每秒20帧、分辨率均为256×256的画面和地图；地图覆盖32×32方块，刻意使用单色，使实体种类只能从画面获知。模型从 Wan2.1-T2V-1.3B 初始化，每段81帧压缩成21个潜在帧；训练依次进行1.5万步双向训练、3000步因果训练及3.6万步记忆训练，使用 AdamW，学习率为0.0001。

返回测试衡量的是生成世界的自洽性，而不是复原真实世界的准确率。作者让角色转开再转回，或走远再返回起点；短、长转向分别让起始画面消失0.6—3秒、3—15秒，步行则区分起点是否离开地图窗口。Kept 表示返回后是否出现与起始画面同种的实体，并非细粒度个体身份识别；LPIPS 衡量返回画面与自身起始画面的感知差异，也会受到姿态漂移影响。对照包括8帧近期缓存、WorldMem 历史帧检索、PERSIST 三维体素状态和 WorldWeaver 循环隐变量；PERSIST 额外获得含实体种类的真实初始三维状态。

作者报告，Atlas 在短、长转向中的 Kept 均为100%，PERSIST 分别为76%和73%，WorldMem 为46%和43%。地图内步行时，Atlas 为77%，PERSIST 为21%，WorldMem 为10%；起点离开窗口后，Atlas 降至42%，对照最高为5%。这说明空间记忆在这些路径上更能保留实体种类，但跨窗口仍明显困难。Atlas 的步行 LPIPS 最低，转向则不及 PERSIST；其视频质量指标 FVD 为160，对照为315—437，关闭记忆后为290，均以更低为优。不能据此声称 Atlas 在所有视觉指标上都领先。

作者观察到，对照失败不只是因为历史信息完全不存在。WorldMem 转向后能检索到起始帧，却仍有超过一半情况未恢复实体；步行后则往往取回近期帧。近期缓存会随着起始画面退出上下文而遗忘，PERSIST 会在步行中丢失表示实体的少量体素。Atlas 关闭记忆并重新训练后，Kept 最高只有10%，但地图仍可恢复布局。这组结果支持将“记住位置布局”和“记住那里看起来是什么”分开处理，而不是认为有地图就自然保留了外观。

消融实验说明，记忆能否被正确训练和保护，比单纯增加存储更重要。各变体只使用相同的前7000步记忆训练预算，完整模型的转向、地图内步行 Kept 为83%、48%；取消近期上下文噪声遮蔽后降为3%、6%，取消写入门后为6%、2%，保留记忆但取消地图后为4%、0%。这些数值不能与完整训练结果直接混比。作者还报告，不设硬写入阈值时，长转向保持率从81%降至62%；取消地图缓存回填，则窗口外步行从42%降至21%，表明微弱误写和布局漂移都会损害长期保持。

动态实体和多角色共享展示了空间记忆的扩展方式，但证据强度不同。动态版本在写入前增加学习到的局部搬运步骤，根据连续地图把记忆随实体移动；作者报告，留出片段中羊离开视野再回来时，91%的返回保留生成颜色，关闭记忆则为31%。多角色版本让各角色读写同一缓存，使后来者使用先前角色看到的信息；共享只在推理时启用。后者主要提供场景示例，没有给出与动态颜色测试同等的定量成功率。

## 适用边界与注意事项

从现有材料看，Atlas 更适合被理解为受控环境中空间记忆机制的验证，而非通用世界模型的完成方案。训练地图来自引擎状态，作者也把从重建地图学习列为下一步，因此地图有误、真实场景观测不完整时的可靠性仍待验证。正文没有交代测试样本总量、误差区间或存储与速度实测，不能判断统计稳定性及实际扩展成本。本次材料覆盖已抽取正文，但未包含作者指向的限制附录，也未独立核验图像和补充视频；补充说明提到自然地形、失败案例等，不等于这些场景已经得到充分验证。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 10 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。
- 第 11 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：Atlas jointly generates the first-person view and an abstract top-down map of the world, conditioned on an expandable memory that spans the explored world.

> A2（该引文获审阅确认）：restoring the identity of the mob seen before in 77% of returns within the map, against at most 21% for the baselines.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A3（该引文获审阅确认）：The underlying problem is that all of these memories are organized by time, storing what was seen at each step, whereas consistency on revisits is a property of space.

> A3（该引文获审阅确认）：Moreover, stored frames are momentary observations of the world.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A10（该引文获审阅确认）：The map is an image that places the layout and entities at their world locations.

> A10（该引文获审阅确认）：Both the generated map and the memory are kept in caches indexed by world coordinates.

> A13（该引文获审阅确认）：the latents of the two previous joint frames

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A12（该引文获审阅确认）：After generation, we read the new marker position and use it to choose the next window center

> A14（该引文获审阅确认）：Rather than using the input actions, which ignore the world state \(e.g., moving forward while facing a wall\), we detect the character motion in the map.

> A14（该引文获审阅确认）：The current map and memory reads and writes still use r\_\{t\}

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A16（该引文获审阅确认）：map-token features attend to view tokens while retaining their spatial addresses.

> A16（该引文获审阅确认）：with no added noise, a null action, and empty memory filled with u

> A17（该引文获审阅确认）：Closed gates and cells outside the window preserve their codes.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A18（该引文获审阅确认）：Memory tokens therefore borrow the keys of the map tokens at the same cells

> A18（该引文获审阅确认）：A cell that entered the map window but never the view thus has a cached layout while its memory code is still u .

> A18（该引文获审阅确认）：The persistent memory \\mathcal\{Z\}\_\{t\} is updated only by the separate write operation on the completed joint frame.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A21（该引文获审阅确认）：Ground-truth memory is unavailable during training.

> A21（该引文获审阅确认）：the generation loss backpropagates through the accumulated writes into the candidate values and writer features

> A22（该引文获审阅确认）：We additionally mask recent RGB context to encourage memory use and train with model-generated context \(in half of the examples\) for robustness.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A25（该引文获审阅确认）：holding out entire worlds for evaluation.

> A25（该引文获审阅确认）：The map is deliberately monochrome.

> A26（该引文获审阅确认）：Training clips have 81 frames, encoded into 21 latent frames, and memory is trained over this full clip length.

> A26（该引文获审阅确认）：We first train for 15k bidirectional and 3k causal steps, then 36k steps with memory on Minecraft village data, using AdamW

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A27（该引文获审阅确认）：We score each model against itself.

> A27（该引文获审阅确认）：Kept checks whether the mob in the start view reappears with the same kind on return

> A29（该引文获审阅确认）：In Tab. 1 it is given the true initial 3D voxel state, which includes mob identities that our map does not provide.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A31（审阅未支持）：Atlas keeps the mob on every turn \(Kept 1.00\), at both short and long gaps, and on in-map walks reaches Kept .77, where the strongest baseline reaches .21

> A31（该引文获审阅确认）：It also achieves the lowest LPIPS on walks, and the second lowest on turns after PERSIST

> A32（审阅未支持）：Lastly, Atlas achieves the best FVD \(160 vs. 315–437 for the baselines\), and memory itself improves visual quality over the memory-off variant \(290\).

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A31（该引文获审阅确认）：After turns, WorldMem’s retrieval does select the start frame \(Fig. 4, insets\), yet it reproduces the mob in fewer than half of the cases.

> A31（审阅未支持）：PERSIST loses the few voxels that encode a mob over a walk.

> A31（审阅未支持）：Kept drops to at most .10, while the generated map still restores the layout.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A30（该引文获审阅确认）：all variants are trained from the same initialization with the same budget, the first 7k steps of memory training.

> A36（该引文获审阅确认）：Removing the context noise mask is equally harmful \(.03\).

> A36（该引文获审阅确认）：Without the write gate, every cell in the window is overwritten at every frame, including cells the character cannot see.

> A36（该引文获审阅确认）：Without map-cache inpainting, the full model keeps turns and in-map walks but halves Kept beyond the map \(.21 vs. .42\).

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A34（该引文获审阅确认）：before each write, a learned local transport step uses consecutive generated maps to move memory codes along with moving entities

> A34（该引文获审阅确认）：a sheep that leaves the view and returns keeps its generated color in 91% of returns, against 31% with memory withheld.

> A35（该引文获审阅确认）：Memory is never shared between characters during training: each training clip has its own memory, and sharing is applied only at inference.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A25（该引文获审阅确认）：The map is rendered from the engine’s world state

> A37（该引文获审阅确认）：Learning from reconstructed rather than engine-rendered maps is a natural next step, and further limitations are discussed in Appendix A.

> A38（该引文获审阅确认）：failure cases, ablations, natural terrain and the Memory Maze environment.

</details>

## 资料来源与阅读范围

- [Atlas: Persistent Spatial Memory for Map-Grounded World Generation](https://arxiv.org/abs/2612.35528v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)。
