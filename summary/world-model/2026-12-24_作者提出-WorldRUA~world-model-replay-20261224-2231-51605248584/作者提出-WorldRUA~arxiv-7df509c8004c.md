---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261224-2231-51605248584
title: 'WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model'
source_url: https://arxiv.org/abs/2612.38306v1
source_id: paper-bbbdd709-af62-4882-86c6-d5dd3fd7d2f3
collection_original: collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-24T15:18:52.212157+00:00'
---

# WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model

作者提出 WorldRUA，让无需机器人数据或专门训练的语言模型智能体，在操控机器人时建立自己的世界模型。这里的世界模型主要是可查询、可检查运动可行性的场景与机器人状态表示，而不是生成未来视频的模型。核心办法是先在模型中预演程序，只执行通过检查的步骤，并把观察和接触反馈写回模型。作者报告，在相同语言模型下，RoboTwin 2.0 的平均成功率从基线的85.0%升至90.6%；但这些结论对应指定机械臂、相机和操作任务，不能视为任意环境中的安全保证。

## 论文要解决什么问题

作者要解决的是：机器人如何在不能撤销错误的物理世界里试验计划，同时避免每个任务都重新认识场景。现有机器人使用智能体通常采取“行动、观察、纠正”的循环，碰撞或掉落却无法像代码修改那样回滚。作者认为，先重建数字孪生再规划也不充分：全场景重建成本高，执行中暴露的抓取偏差未必写回模型，模型也往往不能随任务积累。因此，研究问题不仅是有没有模型，还包括建到多精细、何时补看，以及哪些知识应当保留。

## 方法如何运作

作者把系统组织成三个程序接口，共同读写一个场景模型。输入是语言任务以及头部、腕部RGB-D相机提供的彩色图像和深度信息；机器人配置为一个或多个机械臂及平行夹爪。智能体通过 arms 控制机械臂和夹爪，通过 model 查询抓取位置等几何信息，通过 look 选择相机获取观察。程序不写死目标位姿，而是在运行时查询模型，因此同一段程序既能预演，也能实际执行；相较直接调用机器人工具，新增的是统一的执行前检查层。

作者用运动路径与障碍物之间的净空，决定每一步能否执行。程序先声明允许发生的接触，预演则检查运动部件与其他实体的间距。安全余量等于物体表面位置不确定性、机械臂误差和手持物不确定性之和，再乘置信系数，实验中系数固定为2。所有净空超过余量才判为可行；存在负净空则不可行；其余情况为尚不能判断。机器人只执行到首个未通过步骤之前，后续步骤须在观察更新模型后重新检查，而不是一次通过就整段开环执行。

作者通过“接触后放宽误差、重看后收紧误差”维持模型与现实同步。夹爪闭合或松开时，模型先写入预期结果，同时扩大相关物体的位置不确定性，以容纳接触造成的位姿变化；再次看见物体后，系统重新配准，也就是把新观察与已有几何对齐，并用配准残差更新不确定性。如果抓取落空或受保护运动遇到阻力，程序停止，模型记录失败揭示的信息，智能体再从实际状态继续。因此，模型既供规划读取，也持续接受执行反馈。

作者以“计划充分性”决定精度：只要剩余误差不会改变当前步骤的可行性判断，模型就已经够用。模型从一帧头部相机观察开始，为每个物体保存观测点、位姿和表面位置不确定性；误差包含随距离平方增长的深度误差，以及接触引入的误差。远离路径的物体保持粗糙表示，狭窄接触附近才补看。检查无法判断时，系统告诉智能体哪个物体需要看得多精确，由它选择腕部视角和距离。若近看仍无法达到要求，就应增加净空或声明接触；遮挡区域则可能依靠常识猜测，并以遇阻即停的运动探索。

作者把跨任务记忆分成机器人、工作区和文字笔记三部分。机器人部分通过带接触保护的关节检查，记录说明书未体现的实际运动限制；工作区部分保留物体几何和位姿，新任务用一帧头部图像核对，未变物体沿用、移动物体重新定位、新物体加入模型；文字笔记保存夹爪抓细物体、选择相机等经验，在任务结束时写入、下次开始时读取。因而，持久状态不只是聊天记录，还包括能直接约束下一次规划的度量几何。

## 结果与证据

实验设置覆盖两套仿真基准和一台实体双臂机器人。RoboTwin 2.0有50项任务，干净、随机化场景各用5个固定种子，共各250回合，每回合限时30分钟；LIBERO-PRO选取10项长时程任务的位置扰动版本，每项50次，共500回合，限时40分钟。成功按各基准标准判定，超时算失败，平均时间包括失败回合。对照为无场景模型的OpenRUA和ORA，其中ORA另用与WorldRUA相同的Opus 5.5运行；除专门的记忆实验外，各回合均从空模型和空笔记开始。

作者报告，固定语言模型后，成功率提升在两套基准上幅度不同。使用Opus 5.5时，WorldRUA在RoboTwin干净和随机化场景分别达到96.4%和84.8%，ORA为88.8%和81.2%，平均提升5.6个百分点；LIBERO-PRO则是82.0%对80.6%，仅提升1.4个百分点。换成DeepSeek后，WorldRUA在两套基准的平均成功率为77.0%和71.4%，ORA为73.4%和66.4%。LIBERO位置扰动下，榜单训练策略中最好结果仅8.0%，但这只能支持该扰动设置下的比较，不能推出所有训练策略都不如语言智能体。

作者报告，效率收益不只是成功率变化，也体现为较少的环境交互。LIBERO-PRO同用DeepSeek时，WorldRUA每回合平均1061个环境步，ORA为2533个，减少58%；时间从19.2降至12.9分钟，模型调用从65.7降至54.9次。RoboTwin同用Opus 5.5时，平均时间从12.7降至8.0分钟，约减少37%。在WorldRUA内部，DeepSeek相对Opus 5.5约需两倍模型调用，但LIBERO环境步只增加约一成。作者据此解释，较弱模型的额外试错更多发生在预演中；这并不意味着其总推理成本也更低。

作者报告，实体ARX X5双臂机器人无需修改运行框架和手册，就能执行移液、鸡蛋放置和积木堆叠，但完整任务仍会失败。三类任务各4次，WorldRUA无人工干预完成率分别为75%、50%、75%，合计8次成功；ORA合计5次，OpenRUA合计3次。WorldRUA子任务成功43/48次，高于ORA的32/48和OpenRUA的27/48，但子任务失败后会重置场景再测后续阶段，不能把43/48解释为连续长任务成功率。此外，实体基线使用各自官方语言模型，不是固定模型的纯框架比较。

作者用接触次数、净空和观测前后误差分析局部精细建模的作用。需要至少五次接触的任务成功率仍为86%，净空小于5毫米时为82%。远离交互的物体通常保留3—6毫米的头部相机不确定性，首次腕部近看约能将不确定性减半，后续观察收益递减。这些记录与“只精化关键区域”的机制一致，但原文没有在此给出各分组样本数，也没有通过逐项移除局部精细建模和主动观察，分别量化二者的独立贡献。

作者的持久记忆消融在同一实体工作区连续进行20项任务，显示复用知识可摊薄建模成本。从第11项任务起，无记忆平均每回合8.3分钟，仅保留实测关节限制降至6.5分钟，再保留工作区和物体几何降至4.8分钟，约为无记忆速度的1.7倍。收益在前十项内趋于饱和。这项结果支持熟悉工作区内的几何复用价值，但实验分组没有单独隔离文字笔记的效果，也没有证明换场景后仍有同样加速。

## 适用边界与注意事项

从所给正文判断，WorldRUA的“通过安全检查”应理解为在当前几何表示、误差界和已声明接触下可行，而非现实中绝不会碰撞：接触结果可能偏离预期，隐藏几何还可能依靠猜测。已展示任务主要是配备RGB-D相机的机械臂操作，尚不足以验证对快速动态环境、复杂形变或长期场景变化的适应性；实体实验每类仅4次，也限制了稳定性判断。本文解读覆盖已抽取正文，但不代表图像、公式排版及附录均已核验；主要结果仍是作者报告，而非独立复现。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：WorldRUA, which rehearses every program in this model and runs on the robot only the steps that the rehearsal certifies as safe.

> A33（该引文获审阅确认）：With the agent model fixed, it succeeds in 90.6% of RoboTwin 2.0 episodes, against 85.0% for the strongest agent without a world model.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A5（该引文获审阅确认）：The physical world, however, has no undo.

> A5（该引文获审阅确认）：First, the twin mostly serves to check a plan before execution.

> A5（该引文获审阅确认）：Third, the twin is built before the tasks and is not refined by them

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A12（该引文获审阅确认）：arms moves the arms and grippers. model answers geometric queries, such as where an object can be grasped. look captures from the cameras the agent chooses.

> A13（该引文获审阅确认）：The same program therefore serves both rehearsal and execution.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A13（该引文获审阅确认）：A step is feasible if every clearance exceeds its margin, infeasible if some clearance is negative, and undecided otherwise.

> A13（该引文获审阅确认）：Only the steps up to the first one that is not feasible run on the robot.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A14（该引文获审阅确认）：When a camera sees the object again, \\mathcal\{W\} re-registers it and narrows the uncertainty to the registration residual.

> A14（该引文获审阅确认）：The agent then continues from the real state.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A15（该引文获审阅确认）：Each entity e\_\{i\} has observed points, a pose, and an uncertainty \\sigma\_\{i\} that bounds the position error of its surface.

> A17（该引文获审阅确认）：If \\sigma^\{\\star\}\_\{j\} is below what a close look can deliver, the step needs more room or a declared contact instead of a look.

> A17（该引文获审阅确认）：There, the agent guesses from common sense \[51\] and moves into the guessed space with a guarded motion that stops at the first resistance.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A18（该引文获审阅确认）：Entities that agree need not be looked at again, entities that have moved are re-posed, and new ones are added.

> A18（该引文获审阅确认）：The agent adds to it at the end of a task and reads it at the start of the next.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A21（该引文获审阅确认）：On RoboTwin 2.0, every task runs with 5 fixed seeds in clean and in randomized scenes, 250 episodes each, with 30 minutes per episode.

> A21（该引文获审阅确认）：An episode that reaches its limit counts as a failure, and Time is the mean over all episodes, failed ones included.

> A21（该引文获审阅确认）：outside Sec. 5.3 every episode starts with an empty model and notebook.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A22（该引文获审阅确认）：On RoboTwin 2.0, WorldRUA succeeds in 96.4% of clean and 84.8% of randomized episodes, and ORA with the same Opus 5.5 in 88.8% and 81.2%

> A22（该引文获审阅确认）：On LIBERO-PRO \(LIBERO-10\) the two are closer, 82.0% against 80.6%

> A22（该引文获审阅确认）：With DeepSeek, WorldRUA reaches 77.0% on RoboTwin 2.0 and 71.4% on LIBERO-PRO, against 73.4% and 66.4% for ORA.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A23（该引文获审阅确认）：WorldRUA takes 1,061 environment steps per episode where ORA takes 2,533, 58% fewer, and finishes in 12.9 minutes instead of 19.2, with 54.9 model calls instead of 65.7.

> A29（该引文获审阅确认）：on LIBERO-PRO its environment steps rise by only a tenth

> A29（该引文获审阅确认）：makes about twice the model calls

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A25（该引文获审阅确认）：WorldRUA completes pipetting in 75% of trials, egg placement in 50%, and block stacking in 75%, with no human intervention

> A25（该引文获审阅确认）：When a subtask fails, we reset the scene and evaluate the later stages, so every subtask is scored over all four trials.

> A25（该引文获审阅确认）：Counted per subtask, WorldRUA succeeds in 43 of 48 attempts, ORA in 32, and OpenRUA in 27.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A27（该引文获审阅确认）：WorldRUA maintains 86% success even on tasks requiring five or more touches

> A27（该引文获审阅确认）：WorldRUA stays at 82% even under \<5 mm clearances

> A28（该引文获审阅确认）：the first wrist-camera look \(Eq. 2\) cuts uncertainty roughly in half.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A31（该引文获审阅确认）：Without memory, per-episode time stays flat, averaging 8.3 minutes from the eleventh task onward. Retaining the measured joint limits reduces this to 6.5 minutes

> A32（该引文获审阅确认）：Additionally retaining the workspace and object geometries reduces it to 4.8 minutes, 1.7 \\times faster than without memory

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A14（该引文获审阅确认）：When the robot disagrees with \\mathcal\{W\} , for example when a grasp misses or a guarded move meets resistance, the program stops

> A17（该引文获审阅确认）：Some space cannot be seen until an object is moved, such as the back of a mug.

> A24（该引文获审阅确认）：Real-robot success rates \(%\), 4 trials per task.

</details>

## 资料来源与阅读范围

- [WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model](https://arxiv.org/abs/2612.38306v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)。
