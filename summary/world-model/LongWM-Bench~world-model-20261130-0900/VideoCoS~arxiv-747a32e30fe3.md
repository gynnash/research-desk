---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261130-0900
title: 'VideoCoS: When Do Executable World States Help Video Reasoning and Generation?'
source_url: https://arxiv.org/abs/2611.35375v1
source_id: paper-cc1fd875-be76-4f11-a0e0-7f5cd236cb25
collection_original: collection/world-model/world-model-20261130-0900/items/arxiv-747a32e30fe3/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T10:33:34.510159+00:00'
---

# VideoCoS: When Do Executable World States Help Video Reasoning and Generation?

VideoCoS 将世界状态拆分为实体、三维几何和相机轨迹，并以可执行场景程序承载；视频推理被定义为不改变状态的读取，视频生成则是编辑或模拟目标状态分量、保持其他分量不变。

> 原文证据（A6）：we first formalize the world state as decoupled components \(entities, 3D geometry, and camera trajectory\) instantiated as an executable scene program, and unify video reasoning as state reads \(querying the state without changing it\) and video generation as state writes \(editing or simulating targeted components while keeping the rest fixed\).

该表示由 Python 程序实例化为 Blender 场景，可在指定帧执行；物体几何与相机状态共同决定渲染中的可见性和遮挡。

> 原文证据（A14）：It is realized as a Python program P \(scene.py\) whose execution instantiates a live Blender scene \(scene.blend in Figs. 1 and 3\) at any frame t , where g\_\{t\} and c\_\{t\} jointly determine object visibility and occlusion during rendering.

VideoCoS 解耦了场景构建与下游推理：先利用深度、相机姿态和物体轨迹等感知线索迭代构建可复用 Blender 程序，再由独立推理代理仅操作该程序，不读取原始帧或渲染图像，以隔离状态表示本身的作用。

> 原文证据（A7）：First, we extract diverse perception cues \(such as depth, camera poses, and object tracks\) with off-the-shelf perception models \[Chen et al., 2026b, Lin et al., 2025, Qwen Team, 2026, Carion et al., 2026\], and then a codification agent iteratively writes and refines a Blender program using this evidence. This produces a persistent, executable world representation that is shared and reused across downstream queries and edits. Second, a reasoning agent loads this saved program and operates solely on this representation without accessing raw frames or renders, which amortizes one reconstruction across tasks while isolating performance to the state itself.

重建流程通过诊断和真实帧对比检查语法、物体碰撞、不合理轨迹以及缺失或悬浮实体，再迭代修复；作者明确指出，通过检查不代表重建准确，因此另行评估状态准确性。

> 原文证据（A20）：Check: Diagnostics and visual comparisons against the real frames flag invalid syntax, inter-object collisions, implausible trajectories, and missing or floating entities. 3. Fix: The agent edits P to resolve the flagged errors and repeats the cycle until all checks pass or the time and iteration budget is exhausted. Passing these checks does not guarantee an accurate reconstruction, so we evaluate state accuracy separately in Fig. 7.

写入操作受到任务级约束：新视角合成只修改相机，保留物体几何和轨迹；目标条件规划与未来预测则固定相机及已观测几何。这是定向编辑而非任意重生成。

> 原文证据（A21）：To preserve factorization, each task specifies which state components may be edited. For NVS, only the camera is changed to match the target poses \\hat\{c\}^\{\\prime\}\_\{1:T\} ; all non-camera scene components, including object geometry and trajectories, remain fixed. For GCP and FP, the camera and the observed geometry \( \\hat\{g\}\_\{1\} or \\hat\{g\}\_\{1:T\} \) must remain fixed.

研究覆盖七类任务：读取包括物体计数、度量几何、视角推理和出现顺序；写入包括新视角合成、目标规划和未来预测。由于基准没有真实场景程序，实验中的状态均从原始视频推断，而非直接使用真实状态。

> 原文证据（A6）：Next, we organize existing benchmarks into seven task families probing distinct state components \(from T1 to T7 in Fig. 2\): four read tasks \(object counting, metric geometry, viewpoint, and appearance order\) and three write tasks \(novel-view synthesis, goal planning, and future prediction\). Because benchmarks lack ground-truth programs, every state must be inferred directly from raw video, which allows us to test whether noisy reconstructions still benefit downstream tasks.

该世界状态的建模范围主要是刚体和场景结构，对人类及非刚体对象着墨较少；作者将原因归于它们难以恢复成可模拟代码。

> 原文证据（A13）：Our state mainly covers rigid objects and scene structure and puts less emphasis on humans and non-rigid objects, which are hard to recover as simulatable code.

作者报告，三种推理器的视角问答准确率均因可执行状态而提高，其中 GPT 和 Gemini 分别提高 21.9 和 17.5 个百分点；其解释是，将物体和观察者放在统一三维坐标系后，想象视角变化可转化为显式坐标变换。

> 原文证据（A26）：On reads \(Tab. 2\), viewpoint accuracy \(View.\) improves for all three reasoners, by +21.9 and +17.5 points for GPT and Gemini. A video reasoner must infer the imagined viewpoint or route implicitly, whereas the executable scene keeps objects and observers in one 3D coordinate system, where a viewpoint change is a simple transform.

在所测新视角合成任务中，作者报告 VideoCoS 在全部相机偏移幅度下均领先于扩散基线的两项指标；相机旋转从 42° 增至 128° 时，其物体 mIoU 保持在 0.224–0.254。

> 原文证据（A26）：In NVS \(Tab. 3\), a camera write changes only \\hat\{c\} and re-renders the same scene. VideoCoS leads on both metrics at all camera shifts, and its object mIoU stays at 0.224–0.254 from 42^\{\\circ\} to 128^\{\\circ\} while diffusion baselines produce distorted views \(Fig. 4\).

作者报告，在 Ego2Act 目标条件规划中，Blender 渲染的 VideoCoS 在短任务与长任务上的任务得分分别为 81.3 和 64.2，均仅次于 Seedance-2.0；在未来预测中，其刚体轨迹误差为 11.1，接近 Cosmos3-Super 的 10.3 和 Cosmos3-Nano 的 10.5，并低于 MiniMax-H3 的 16.9。

> 原文证据（A27）：On GCP \(Tab. 4\), VideoCoS rendered in Blender has the second-highest task score after the state-of-the-art Seedance-2.0 on both short and long tasks \(81.3 and 64.2, Fig. 5\). On FP \(Tab. 5\), its rigid trajectory error is 11.1, close to Cosmos3-Super and Cosmos3-Nano \(10.3 and 10.5\) and well below MiniMax-H3 \(16.9, Fig. 6\).

用 MiniMax-H3 重渲染 Blender 规划可改善部分任务表现：作者报告，相比单独使用 MiniMax-H3，目标条件规划任务得分从 54.3 提高到 63.5，Physics-IQ 得分从 38.6 提高到 51.9。这是特定混合方案的结果，并不意味着所有质量维度均改善。

> 原文证据（A27）：Re-rendering the Blender plan with full MiniMax-H3 raises its GCP task score from 54.3 to 63.5 and its Physics-IQ score from 38.6 to 51.9.

> 原文证据（A30）：Diffusion does not close this gap, as conditioning full H3 on the Blender plan lowers its GCP physical score from 79.2 to 69.4.

出现顺序查询暴露了多项状态估计组合后的误差累积：作者报告，所有推理器的历史查询准确率都下降；在 Gemini 的分析中，排序对象数从 2 增至 4 时，代码输入准确率下降 20.1 个百分点，视频输入下降 13.5 个百分点，代码相对视频的差距由落后 6.6 扩大至落后 13.2 个百分点。

> 原文证据（A29）：History accuracy \(Hist. in Tab. 2\) drops for every reasoner. An appearance-order answer combines four first-appearance estimates, one per object, each computed from the estimated objects and camera path. We score the sub-orders of k objects inside each Gemini answer \(Fig. 7, top left\). As k grows, code accuracy falls more steeply than video accuracy \(20.1 vs. 13.5 points from k\{=\}2 to k\{=\}4 \). The gap to video input therefore widens from -6.6 points at k\{=\}2 to -13.2 at k\{=\}4 , while the code error stays 1.6 – 1.75\\times the video error.

作者将目标条件规划中的低物理真实性部分归因于状态未表示手部：物体看起来自行运动，VideoCoS 的物理得分为 50.0，在比较方法中最低。

> 原文证据（A30）：4\), VideoCoS has the lowest physical score \(50.0\), since hands are not captured in the state and objects move on their own \(Fig. 5\).

未来预测中的刚体控制优势并未转化为整体物理表现领先：作者报告 VideoCoS 的 Physics-IQ 得分为 37.5，低于 Cosmos3-Super 的 59.3；非刚体轨迹误差为 9.9，高于其他比较结果的 5.3–8.0，并将此局限归因于所用刚体模拟未能捕捉流体或电磁现象。

> 原文证据（A30）：On FP \(Tab. 5\), its Physics-IQ score \(37.5\) trails Cosmos3-Super \(59.3\) and its non-rigid trajectory error is the highest \(9.9 vs. 5.3–8.0\), since rigid-body simulation cannot capture fluid or electromagnetism.

作者报告，将相同感知结果直接以原始 JSON 输入 Gemini 仅得 56.3，低于视频输入的 63.1；作者认为逐帧深度、姿态和掩码是碎片化信息，需要通过工具组织和查询，而非仅靠文本读取完成融合。

> 原文证据（A31）：As shown in the bottom left of Fig. 7, the same perception as raw JSON gives Gemini 56.3, below video \(63.1\). Per-frame depth, poses, and masks are fragments. They cannot be fused by simple reading, while our method uses tools to organize and look up this evidence, outperforming the video input.

在每个房间的三种代码化重建之间，作者观察到问答准确率与被查询属性的准确性相关，相关系数为 0.26–0.56；与视觉相似度的相关性则很弱，LS 为 +0.07，DV 为 −0.03。因此论文支持的是任务相关状态准确性的重要性，而非将视觉逼真度视为下游推理能力的充分代理。

> 原文证据（A31）：Across the three codified scenes of each room \(Fig. 9\), QA accuracy tracks the accuracy of the queried attribute \( \\rho of 0.26–0.56; Fig. 7, middle\) but not visual similarity \( +0.07 for LS and -0.03 for DV\).

作者在按重建误差分组的分析中报告，尺寸和距离问题具有一定误差容忍度：场景误差低于 10% 时，代码输入比视频高 28.8 个百分点；误差为 10–25% 时高 11.3 个百分点，超过该范围则落后。相对方向任务在方向误差不超过 90° 时仍占优。

> 原文证据（A31）：For sizes and distances, code input beats video input by 28.8 points when the scene error is below 10% and by 11.3 points at 10–25% error, and loses beyond that. For relative direction, it wins until the direction is off by more than 90∘.

在作者的误差分组分析中，计数和出现顺序只有在对应状态完全正确时才优于视频输入；错计一个物体后落后 8.1 个百分点，交换一对物体顺序后落后 21.8 个百分点。

> 原文证据（A31）：For counts and orders, it wins only when the scene is exactly right. One miscounted object puts it 8.1 points behind video, and one swapped pair 21.8.

上述误差容忍度分析使用自然发生的重建误差分组，各组包含不同问题，并不是对同一输入进行受控扰动的实验；因此这些阈值应理解为该分组分析中的观察，而非已验证的普适因果边界。

> 原文证据（A29）：Right: Code and video accuracy within groups defined by naturally occurring reconstruction errors. These groups contain different questions and are not controlled perturbations of the same inputs.

作者测得单场景构建 API 成本为 1.52 美元，后续每次查询为 0.033 美元，SpatialClaw 则为每次 0.180 美元；按这些平均成本推算，包含初次构建成本后，从同一场景的第 11 次查询起 VideoCoS 更便宜。直接视频推理仍更便宜，为每次 0.011 美元，且该成本比较仅涵盖读取查询，不包括编辑和重渲染。

> 原文证据（A33）：Building one scene costs $1.52 in API usage, after which each query costs $0.033, compared with $0.180 for SpatialClaw \[Cho et al., 2026\]. Using these measured average costs, our cumulative API cost, including the one-time build, becomes lower than SpatialClaw’s from the 11th query to the same scene \(Fig. 8\).

> 原文证据（A33）：Direct video inference remains cheaper at $0.011 per query. The same state also supports edits and re-rendering, although this cost comparison measures read queries only.

作者提出的混合世界模型方向是分工协作：可执行代码维护持久三维场景结构并支持规划，扩散模型承担照片级真实感和非刚体渲染。这是论文基于实验提出的研究建议，而不是已经全面验证的统一解决方案。

> 原文证据（A3）：We hope our study motivates hybrid world models that combine the complementary strengths of executable code and diffusion models, where code maintains persistent scene structure and supports planning, and diffusion models handle photorealistic and non-rigid rendering.

## 资料来源与阅读范围

- [VideoCoS: When Do Executable World States Help Video Reasoning and Generation?](https://arxiv.org/abs/2611.35375v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261130-0900/items/arxiv-747a32e30fe3/original.md)。
