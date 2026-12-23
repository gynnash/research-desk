---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-0921-51217571558
title: 'StateFlow: Modeling Out-of-Sight State Evolution of Video World Model'
source_url: https://arxiv.org/abs/2612.31529v1
source_id: paper-a987331d-65f7-412c-80ed-e1255ab1ea00
collection_original: collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-edc9c2302646/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T02:11:06.086547+00:00'
---

# StateFlow: Modeling Out-of-Sight State Evolution of Video World Model

作者提出 StateFlow，研究视频世界模型在“看不见时”如何继续演化场景：镜头离开后再返回，背景应保持一致，气球高度、水位等动态状态却应随时间推进。方法把按空间和时间选取的历史画面，与模拟视线离开的两阶段训练结合起来，直接生成目标视角的视频。作者报告，其在自建 StateFlowBench 和公共 WRBench 上都取得最高平均分；结论主要适用于这些受控镜头离开—返回任务，不能直接等同于掌握了通用物理规律。

## 论文要解决什么问题

作者要解决的不是简单的“记住旧画面”，而是同时保留不变的场景、更新已经变化的状态。先从辅助视角生成事件、再转换到目标视角的两阶段方法，会增加生成成本并累积误差；直接生成目标视角的方法虽可利用历史记忆，却往往主要按相机位置寻找相似画面，缺少时间线索。因此，重访时恢复旧背景可能是正确的，恢复旧水位却可能是错误的。论文的问题是：把相机姿态和时间共同纳入历史检索，能否更有效地区分这两种需求？

## 方法如何运作

作者以 HY-World 1.5 为基础，采用分块自回归扩散生成：每次根据已有观察、当前相机轨迹和文字提示生成下一小段，再把结果作为后续历史。历史条件通过注意力键值缓存输入，分成负责局部连续性的近期上下文，以及负责远距离参照的长期记忆。实现使用12个近期帧和8个记忆帧；这里的帧指模型处理的潜在表示帧，而非直接等同于输出视频帧。

时空感知记忆 STAM 的写入规则是保留全部生成历史，但只读取固定数量的帧参与注意力。生成开始时先填满近期上下文；新片段进入后，被挤出的旧片段连同相机姿态、全局时间索引进入历史库。库中帧数超过预算后，每次生成前重新挑选8帧。因而受限的是送入注意力的历史规模，不是整个历史库的存储量，视频越长，库本身仍会增长。

作者选择记忆帧时追求覆盖历史，而非只找与当前视角最相似的画面。两帧的距离同时考虑相机位置差、朝向差和时间间隔；位置与旋转分量按每段视频的变化尺度归一化，时间尺度设为一个生成块。选择过程从种子帧出发，每次加入距已有代表帧最远的候选，直到预算用满。这是对“让每个历史帧都有较近代表”这一覆盖目标的贪心近似，旨在同时留下不同区域和不同时间的证据。

选到不同时间的画面之后，模型还必须知道它们离当前有多久。作者把每个记忆帧的原始全局时间索引用于旋转位置编码 RoPE，即注意力中表达位置关系的编码机制，而不把遥远历史重新编号到当前附近。这样保留的是原始时间间隔，模型才有条件结合过去的变化趋势判断此次返回时应推进多少；这并不是另设一个显式物理状态模拟器。

作者用两阶段课程缓解“既有镜头重访、又有丰富状态变化”的训练数据稀缺问题。第一阶段把普通事件视频的中间部分替换为无关片段，模拟暂时看向别处，要求模型从混合历史中找出相关证据并续接变化。第二阶段用 StateFlowData 学习真实的离开—返回轨迹；其四类来源是视频重拍、定制视频合成、UE/Blender渲染和带相机标注的开源视频。前一阶段重在跨不可见间隔预测，后一阶段重在把这种能力接入平滑的相机运动。

作者报告的训练规模为30万条拼接片段预训练5千步，再用60万条 StateFlowData 片段微调1万步；随后通过分布匹配蒸馏，把多步教师模型压缩为每块4步采样的学生，冻结主干，只训练秩128的低秩适配器 LoRA。训练和蒸馏使用32张80GB A100，总批量64；推理使用8张H100，生成576×320、16帧/秒的视频。这里16帧/秒是输出视频帧率，原文没有给出可据以判断实时性的生成吞吐或延迟。

## 结果与证据

作者的主要长时测试要求模型在30秒轨迹中经历两次离开和返回，输入包含2秒视频前缀、事件描述和相机轨迹。前缀用于约束变化速度，因为单张图片无法说明车开多快或冰融多快。StateFlowBench覆盖定向运动、形变、填充和排空等变化；相机跟随由生成视频估计的轨迹衡量，空间一致性、事件推进、返回空间一致性和返回状态一致性则由 GPT-6 Astra 按固定规则评分。七个基线涵盖通用交互世界模型及专门处理不可见演化的方法，均接收相同输入。

作者报告，StateFlow在StateFlowBench的五维平均分为0.619，高于第二名HY-World 1.5的0.507。其空间一致性、事件推进、返回空间和返回状态得分依次为0.859、0.567、0.759、0.597，四项均第一；相机跟随为0.315，低于LiveWorld的0.601。因此优势主要在场景保持和事件续接，并非镜头控制全面领先。作者描述的水位案例也呈现这种区别：HY-World返回时恢复冻结水位，StateFlow则生成继续上涨的水位；这些是作者的定量报告与定性观察，并非独立复现。

公共WRBench提供了另一种测试条件：仅六类动作，视频约5秒，不能与30秒自建测试合并理解。作者报告StateFlow平均分0.7527，高于第二名LingBot-World 2.0的0.7152；该平均不含相机精度，而是另外六维的均值。StateFlow的可见状态一致性为0.6582，重观察空间与状态一致性为0.7117和0.5968，三项均第一。不过，重观察分数只对满足有效返回条件的案例求平均：其有效比例为45.8%，HY-World为14.5%，说明高条件分数还需结合成功执行重访的覆盖率阅读。

消融实验支持三个组件都有贡献，但不能单独证明模型已学会一般性的时间推理。完整模型平均分0.619；去掉拼接预训练、改用视野重叠检索、改用局部时间编码后，分别降为0.589、0.578、0.568，返回状态分则从0.597降为0.500、0.521、0.504。作者描述，去掉预训练后冰块返回时不再融化；只按视野检索会恢复旧状态；局部时间编码会使冰块先缩小、后又变大。这些对照把总体增益具体关联到跨间隔续接、历史时间覆盖和时间索引保留。

## 适用边界与注意事项

从现有证据看，StateFlow更适合被理解为一种改善受控视频续写的方法，而非已验证的通用世界模拟器。部分关键评分依赖视觉语言模型，自建测试的前缀与提示也经过合成和人工选择；所给正文未交代StateFlowBench样本总数、评分不确定性，以及更长不可见间隔或更复杂交互下的表现。注意力预算固定也不代表总存储和检索成本固定。此次材料覆盖抽取正文和表格文本，但不包含附录，也未独立核验图像与公式排版，因此定性案例只能按作者描述转述。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A34（该引文获审阅确认）：StateFlow achieves the best average score on both StateFlowBench and WRBench, generating videos with spatial consistency and plausible state evolution under camera revisits.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：Two-stage methods \[6, 5, 26\] first generate the unseen evolution in videos from fixed auxiliary viewpoints, then transfer the evolved content to the target view, which adds generation cost and lets errors from both stages accumulate in the final video.

> A4（该引文获审阅确认）：However, methods that model dynamic states \[2, 35\] have no explicit temporal guidance in context retrieval, so the model must learn by itself which past frames reveal how a state has evolved.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A12（该引文获审阅确认）：generates the next chunk x\_\{m\} of n latent frames \(simply frames hereafter\)

> A23（该引文获审阅确认）：We build StateFlow on the AR-diffusion model HY-World 1.5 \[28\] and fine-tune it with Space-Time Aware Memory, using 8 memory frames and a short-term context of 12 frames.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A15（该引文获审阅确认）：Once the context is full, each newly generated chunk enters it and pushes the oldest chunk therein into the bank, where it remains available for later selection.

> A15（该引文获审阅确认）：The bank grows with the rollout, while at most b+c historical frames participate in attention.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A16（该引文获审阅确认）：The scales s\_\{p\} , s\_\{R\} , and s\_\{t\} balance the three distance components

> A17（该引文获审阅确认）：This objective corresponds to the classical k -center problem \(with k=b \), and we approximate it with a greedy algorithm, farthest-point sampling \(FPS\) \[9\].

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A18（该引文获审阅确认）：We instead use the global temporal index \\tau\_\{i\} of each frame as its temporal coordinate in RoPE \[27\], so that positional offsets equal true temporal distances.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A19（该引文获审阅确认）：ordinary videos, by replacing the middle portion of a video with an unrelated clip to simulate the camera-look-away phase within a continuous state evolution process.

> A21（该引文获审阅确认）：we construct a controlled synthetic dataset, StateFlowData, from four sources.

> A22（该引文获审阅确认）：\(4\) Open-source datasets with camera annotations.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A23（该引文获审阅确认）：video-splicing pretraining on 300k spliced clips for 5k steps, followed by camera-revisit fine-tuning on StateFlowData \(600k clips\) for 10k steps.

> A23（该引文获审阅确认）：Training and distillation use 32\\times NVIDIA A100 80GB GPUs with a total batch size of 64 .

> A23（该引文获审阅确认）：At inference, the model generates 576\\times 320 videos at 16 fps with 4 sampling steps on 8\\times NVIDIA H100 GPUs.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A26（该引文获审阅确认）：Each case includes a 2-second video as an observation prefix, an event description, and a customized camera trajectory spanning 30 seconds as model inputs.

> A27（该引文获审阅确认）：The remaining dimensions are evaluated by GPT-6 Astra \[21\] using a fixed rubric grounded in the observation prefix and event description.

> A25（该引文获审阅确认）：On each benchmark, all models receive identical initial observations, event descriptions, and camera trajectories through their native interfaces, following the official protocol of the corresponding benchmark.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A20（该引文获审阅确认）：StateFlow \(Ours\) 0.315 0.859 0.567 0.759 0.597 0.619

> A27（该引文获审阅确认）：exceeding the second-best HY-World 1.5 by 0.112, and ranks first on four of the five dimensions.

> A28（该引文获审阅确认）：HY-World 1.5 exhibits strong Spatial Consistency but struggles with event progression, restoring a frozen water level upon each return

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A21（该引文获审阅确认）：Following WRBench, Average excludes Camera Precision and is the mean of the remaining six dimensions

> A21（该引文获审阅确认）：StateFlow \(Ours\) 0.9153 0.9313 0.8213 0.7966 0.6582 0.7117 0.5968 0.7527

> A31（该引文获审阅确认）：a much lower rate of valid re-observation cases \(14.5% versus our 45.8%\)

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A32（该引文获审阅确认）：w/o pretraining 0.520 0.742 0.500 0.589

> A32（该引文获审阅确认）：Local RoPE 0.486 0.735 0.504 0.568

> A33（该引文获审阅确认）：the cube first melts and then regresses to a larger volume

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A26（该引文获审阅确认）：Prefix videos and prompts are synthesized and selected by humans, spanning diverse environments and covering a wide range of dynamics.

> A27（该引文获审阅确认）：The remaining dimensions are evaluated by GPT-6 Astra \[21\] using a fixed rubric grounded in the observation prefix and event description.

> A15（该引文获审阅确认）：The bank grows with the rollout, while at most b+c historical frames participate in attention.

</details>

## 资料来源与阅读范围

- [StateFlow: Modeling Out-of-Sight State Evolution of Video World Model](https://arxiv.org/abs/2612.31529v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-edc9c2302646/original.md)。
