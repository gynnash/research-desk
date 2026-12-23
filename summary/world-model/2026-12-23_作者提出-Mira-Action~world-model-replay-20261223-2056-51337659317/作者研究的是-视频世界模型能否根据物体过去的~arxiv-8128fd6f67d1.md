---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-2056-51337659317
title: 'Experience Prompting: In-context Adaptation to Object Physics in Video Models'
source_url: https://arxiv.org/abs/2612.34022v1
source_id: paper-fb8a8e0f-c074-43b3-bc15-345518a9d616
collection_original: collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-8128fd6f67d1/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:57:16.058504+00:00'
---

# Experience Prompting: In-context Adaptation to Object Physics in Video Models

作者研究的是：视频世界模型能否根据物体过去的真实表现，而不只是当前外观，预测它在新动作下会怎样变化。这里的世界模型，是供智能体预演动作后果的视频生成器。作者提出 Experience Prompting，把参考视频作为物体物理性质的记忆，交给预训练视频模型读取。作者报告，该方法仅用合成数据训练，就能在真实场景中跨动作、跨操作者迁移物理表现，并组合两个物体的证据；机器人应用则还需要针对任务微调。这些结论主要涉及是否回弹、变形或破碎等定性行为，而非精确物理模拟。

## 论文要解决什么问题

作者指出，外观相同的物体可能具有不同物理性质，而常规图像到视频模型主要依靠预训练中学到的外观先验。保留历史帧的自回归模型虽然可能利用过去行为，却通常要求历史与当前预测属于同一条连续事件流，难以自然接入异地、异时或其他操作者录下的经验。因此，本文的问题不是复制参考动作，而是从参考视频识别同一物体的行为特点，再推断新动作的后果；例如，受挤压会收窄的软陶罐，被书砸中时应发生另一种方向的变形。

## 方法如何运作

作者把任务输入定义为一张查询图像、一段描述新交互的文字，以及一个或多个参考视频；每段参考展示查询图像中某个物体此前受到物理作用的过程。输出视频从查询图像开始，执行文字指定的交互，同时保持参考所揭示的物理表现。这里的记忆直接保存为原始视频，不必先写成材料标签或模拟器参数；读取时由模型提取行为证据。参考可以来自不同场景、动作和操作者，但本文实际聚焦于最多两个参考。

作者以冻结的 Wan2.2-5B 视频生成器为主体，用 ControlNet 条件分支读取参考。ControlNet 在这里是把额外视觉信息注入生成过程的模块：每个参考各走一条分支，分支之间共享权重。参考同时经 VAE 视频编码器和 V-JEPA 2 编码，两组特征通过卷积投影到相同维度后相加，再送入分支的扩散 Transformer 模块。作者假设，V-JEPA 特征有助于描述动态，VAE 特征有助于匹配参考与查询中的物体；这属于机制解释，而非已单独验证的功能分工。

作者用交叉注意力解决参考与查询布局不一致、多个物体容易读错参考的问题。不同参考分支的特征先拼接，生成器中的位置再按内容检索这些特征，而不是像标准 ControlNet 那样按空间位置直接相加；注意力输出经一个初始为零的可学习门控加入主干。训练时，物体掩码标出每个物体的位置，交叉熵损失鼓励它关注自己的参考。监督只作用于首个潜在帧，因为后续物体位置并非输入已经确定；作者报告，监督后续帧反而降低了表现。推理时不需要物体掩码。

作者通过让相同外观对应不同物理性质，迫使模型使用参考而非猜材质。数据包含590个物体网格和700个三维场景，变化因素包括刚体回弹程度、塑性变形程度，以及脆性物体的碎块和碎屑数量。单参考集有4,300组参考—目标视频对，涉及落地、机械臂释放、按压、挤压和被另一刚体砸中，最后一种只出现在目标中；双参考集有4,800段参考及2,400段目标视频，覆盖两物体碰撞或坠落接触。参考与目标可采用不同交互，因此单纯照搬运动不能完成训练任务。

作者报告，训练只更新 ControlNet 的扩散 Transformer 模块，主生成器、VAE 和 V-JEPA 编码器均冻结。训练采用流匹配目标，即学习生成过程中的视频表示变换，并加入权重0.01的注意力损失；批量大小为4，共训练14万步，在4张 NVIDIA B200 上耗时47小时。视频统一为81帧、480×832像素、每秒16帧。数据增强包括水平翻转、单参考中的参考与目标互换，以及多参考顺序置换。

作者把机器人规划实现为“探测—预测—筛选—执行”流程。机器人先通过遥操作提起物体，留下揭示软硬程度的参考；规划时，将当前图像、参考和候选高层动作文字输入模型，为每个候选生成未来视频。轻量卷积网络把结果判为成功或失败；如果候选得到相同标签，就更换随机种子重新生成。选定的视频再由逆动力学模型转换为机器人动作。该流程因此不仅依赖视频模型，也依赖结果分类器、动作转换器和重复采样。

## 结果与证据

作者的主基准分别测试单参考下的相同动作、相似动作、不同动作，以及双参考下的物体交互，并纳入手挤、脚踩、锤击等训练分布之外的交互。评价依靠人工判断：视频准确率衡量生成结果是否在新动作下体现参考中的物理性质；真实感采用两两比较，但先检查物理表现是否正确，只有双方都正确时才比较运动真实程度。每题由5人回答并以多数票汇总。因此，这里的真实感胜率并不是脱离物理正确性的纯画质评价；所给正文也没有明确列出主基准各分组的测试样本数。

作者报告，Experience Prompting 在三个单参考分组上的准确率均为96.7%，双参考为82.5%。对照包括运动定制模型 DisMo、特效迁移模型 VAP 和 VFXMaster、统一视频模型 OmniWeaving，以及先由多模态模型写提示词、再交给视频模型生成的 Qwen-Wan 两种配置。DisMo 从相同动作的70.0%降至不同动作的43.3%；除 GPT-6 Astra 外，其他基线双参考准确率最高为45.0%。不过，该方法并非所有设置都领先：GPT-6 Astra 在相似动作上同为96.7%，双参考为85.0%，略高于本文方法。

作者的比较还显示，正确描述物理结果不等于能够正确生成视频。与使用相同 Wan2.2-5B 生成骨干的 Qwen-Wan-S 相比，Experience Prompting 在单参考真实感比较中胜出68.9%，双参考胜出75.0%。定性案例中，Qwen-Wan 两种配置有时能写出正确或合理的提示词，生成阶段却出现不合理运动；运动迁移模型则可能把参考中的下落或变形错误套到其他物体上。与此同时，作者指出更大骨干的 Qwen-Wan-L 在真实感上更有竞争力，不能把物理准确率优势直接等同于全面视觉优势。

作者在 Franka Panda 机械臂上测试了仿真搭桥、仿真堆叠和真实搭桥：前者要求选硬杆横跨支撑，堆叠要求把软块放在硬块上。每个仿真任务采集300条轨迹，真实任务采集240条，每项设置16个含未见颜色物体的测试案例，并分别微调2万步。三项任务的视频计划准确率依次为93.8%、96.9%、90.6%，执行成功率为93.8%、62.5%、100.0%；同架构但只用机器人数据训练的模型，成功率均为50.0%。作者将这一差异归于合成数据预训练带来的适应能力。真实搭桥的100%还受益于平局后重新生成，不能解释成每次预测都正确。

## 适用边界与注意事项

论文明确把目标限定为少量参考下的直观定性物理表现，不做参数标定或精确仿真。尽管作者称框架设计可扩展到任意参考数量，本文测试聚焦于最多两个参考，不能据此确认多物体、大规模记忆或长期交互的表现。机器人实验也仅覆盖两个仿真任务和一个真实搭桥任务，而且都需要针对机器人环境微调；现有结果不等于无需适配就能用于任意真实机器人。

从证据强度看，这项研究更能支持“参考行为有助于调整定性预测”，尚不能证明模型已学得通用物理定律。仿真堆叠中96.9%的视频计划准确率只对应62.5%的执行成功率，提示预测正确与机器人完成任务之间仍有差距，但正文不足以确定差距来自哪个模块。所给正文未见完整的特征模块消融、置信区间或重复采样成本报告，因而难以分别量化各设计的贡献与稳定性。本次解读依据已抽取正文及表格文字，不能视为图像、公式呈现和补充材料均已核验。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A35（该引文获审阅确认）：Trained on synthetic data, it transfers demonstrated physical properties across actions and embodiments in real-world scenarios and combines evidence about multiple objects.

> A12（该引文获审阅确认）：We do not aim to calibrate physical parameters or to simulate scenarios exactly.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A5（该引文获审阅确认）：Experience recorded at another time, in another place, or by another agent has no natural place in such a stream, even when it shows the very object in question.

> A11（该引文获审阅确认）：a wet clay pot that narrows under a squeeze flattens under a dropped book

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A12（该引文获审阅确认）：The model generates a video V that starts from I and follows the interaction described by p , with the objects’ physical responses consistent with the evidence in \\mathcal\{R\} .

> A6（该引文获审阅确认）：This treats video as a memory of object physics, which can hold a single sparse clip or grow as an agent keeps interacting with its environment.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A13（该引文获审阅确认）：Separate convolutional layers project the VAE and V-JEPA features to the same dimension, and their element-wise sum is passed to the DiT blocks of the branch.

> A13（该引文获审阅确认）：We hypothesize that the V-JEPA features capture dynamics, while the VAE features let the model match objects in the references with objects in the query.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A14（该引文获审阅确认）：We instead compute cross-attention with the main-branch tokens as queries and the control tokens as keys and values, so that tokens belonging to different objects can attend to different references.

> A15（该引文获审阅确认）：Supervising later frames lowered performance in preliminary experiments, because object positions after the first frame are not fixed by the inputs.

> A16（该引文获审阅确认）：Object masks are used only during training and are not needed at inference.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A17（该引文获审阅确认）：Its appearance therefore carries no information about which property applies.

> A17（该引文获审阅确认）：This gives 4,300 reference-target pairs.

> A18（该引文获审阅确认）：We generate 4,800 reference videos and 2,400 target videos.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A19（该引文获审阅确认）：We train only the DiT blocks of the ControlNet and keep the main branch, the VAE, and the V-JEPA encoders frozen.

> A19（该引文获审阅确认）：It takes 47 hours on 4 NVIDIA B200 GPUs.

> A19（该引文获审阅确认）：All videos have 81 frames at 480\\times 832 resolution and 16 FPS.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A21（该引文获审阅确认）：It generates a video plan for each candidate, and a lightweight CNN classifies the predicted outcome as a success or failure.

> A21（该引文获审阅确认）：If both candidates receive the same label, we regenerate the videos with new seeds.

> A21（该引文获审阅确认）：An inverse dynamics model \[34\] then converts the selected video plan into robot actions.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A24（该引文获审阅确认）：If both do, participants judge which video shows more realistic motion.

> A24（该引文获审阅确认）：Each evaluation question is answered by five participants, whose answers are aggregated by majority vote.

> A23（该引文获审阅确认）：The fourth uses two references per test case.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A27（该引文获审阅确认）：In Table 1\(a\), Experience Prompting reaches 96.7% on all three single-reference splits.

> A27（该引文获审阅确认）：DisMo, a motion customization model, drops from 70.0% on same action to 43.3% on different actions

> A19（该引文获审阅确认）：GPT-6 Astra 86.7 96.7 86.7 85.0 Experience Prompting 96.7 96.7 96.7 82.5

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A27（该引文获审阅确认）：It beats Qwen-Wan-S, which has the same video generator backbone, in 68.9% single-reference cases and 75.0% multi-reference cases.

> A28（该引文获审阅确认）：Both Qwen-Wan variants produce plausible prompts in the first stage, with errors arising during video generation, generating implausible motion.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A32（该引文获审阅确认）：collected 300 trajectories on each simulated task and 240 trajectories on the real robot.

> A33（该引文获审阅确认）：We construct 16 test cases for each task, with every one containing one or two objects in held-out colors.

> A29（该引文获审阅确认）：Experience Prompting 93.8 93.8 96.9 62.5 90.6 100.0

> A34（该引文获审阅确认）：As our planning pipeline redoes video generation when there is a tie in the video plans, Experience Prompting completes all the bridge test cases on the real robot even though there are minor mistakes in video plans.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A12（该引文获审阅确认）：We focus on N\\leq 2 and target intuitive, qualitative behavior, such as whether an object rebounds, deforms, or shatters on impact.

> A33（该引文获审阅确认）：For all models, fine-tuning Wan is needed to adapt to the robotic environments.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A29（该引文获审阅确认）：Experience Prompting 93.8 93.8 96.9 62.5 90.6 100.0

> A12（该引文获审阅确认）：We do not aim to calibrate physical parameters or to simulate scenarios exactly.

</details>

## 资料来源与阅读范围

- [Experience Prompting: In-context Adaptation to Object Physics in Video Models](https://arxiv.org/abs/2612.34022v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-8128fd6f67d1/original.md)。
