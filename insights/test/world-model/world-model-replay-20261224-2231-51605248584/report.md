---
schema_version: 1
topic: world-model
cycle_id: world-model-replay-20261224-2231-51605248584
backend: codex
review_policy: advisory_review
review_status: advisory
simulation: false
production_accepted: false
kind: codex_insight_report
title: 世界模型的关键分歧：该保存什么，又该把计算花在哪里
outcome: ready
---

> TEST：审阅意见随结果保留，尚未正式入库。

# 世界模型的关键分歧：该保存什么，又该把计算花在哪里

## 先看主要结论

本批五篇论文共同研究如何利用内部状态预测或约束未来，但回答不同：Atlas把外观记忆绑定到地图位置，WorldRUA按下一次接触的需要建立机器人场景模型，状态机复用中间计算结果，L2WM保留丰富状态而降低更新成本，储层模型则从监测起点推进地下二氧化碳状态。共同发现是，保存状态与计算变化可以分开设计；但重访一致、动作安全、规划成功和物理预测各有实验条件，不能互相替代证明。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第1条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第4条引文被独立审阅判为未支持本段，请核对原文。

## 这些研究要解决什么问题

首先要区分记住世界与预测变化。Atlas针对返回旧地点后实体身份改变的问题；历史材料StateFlow则提醒，返回时背景应一致，动态状态却应继续发展。因此，恢复旧画面有时正确，有时恰好是失败。视觉规划还有另一层要求：模型必须区分候选动作的后果，画面逼真本身不足以支持决策；历史AFFECT研究也明确指出，微小动作变化可能对应完全不同的结果。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

## 方法怎样运作

Atlas用空间地址解决外观记忆的重复和过期问题。它根据近期视图、地图和动作，同时生成下一张第一人称图像与俯视地图；地图保存布局，另一个按世界网格索引的记忆保存颜色等外观。生成后，模型再读取干净的图像与地图，用写入门选择更新哪些位置，避免覆盖看不见的内容；生成地图中的角色标记决定下一步读取窗口。推理无需真实位姿，但训练仍依赖引擎地图和可见性监督。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

WorldRUA把模型用于执行前检查，而非生成未来视频。语言智能体编写程序，模型预演机器人运动，检查非预期接触对象的间隙是否超过不确定性要求的余量。程序只执行到首个不能通过检查的步骤；若几何精度不足，系统指出需要看清的对象，智能体移动相机补充观察。接触会扩大对象位置的不确定性，再观察则重新配准并缩小它，形成预演、执行、更新、复查的闭环。模型属于场景，可供后续任务复用。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

状态机与L2WM都在潜在空间中预测，即把图像转成供网络计算的特征，但计算安排不同。状态机针对同一个未来反复生成中间表示和候选变化，将上一轮结果反馈给下一轮，最后才推进一次世界状态；跨步记忆另由保留、压缩和写入门更新。训练通过比较写入与不写入后的未来误差学习取舍，这些表示不等于人类可读的逻辑命题。L2WM则从近期历史生成低维读写方向，让动作只负责混合坐标，再把增量加回完整状态；动作部分可预先并行计算，方向随预测历史逐步调整。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

储层模型处理的是给定地下状态之后的演化，不负责从地震资料反演状态。输入包括起点饱和度、压力、气体密度、静态地质和注入控制。编码器只横向压缩，保留全部263层；转移网络递推潜在状态，再解码到约199万个网格。细化模块把起点压缩时丢失的细节按门控补回，帮助保留薄层羽流。起点之后不再输入模拟器真值，训练也使用自身递推，因此实验检验的是传播能力。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 结果说明了什么

Atlas的证据主要来自留出Minecraft村庄的脚本化返回测试，地图窗口覆盖32×32方块。Kept指标检查返回时是否恢复起始实体种类，并非整个世界状态完全正确。作者报告，短、长转身测试均为100%；窗口内走远再返回为77%，最强基线为21%；离开地图窗口后再返回降至42%，基线最高5%。这说明空间记忆改善了所测重访，但窗口外仍明显退化。移动羊实验增加了记忆运输步骤，颜色保留率为91%，关闭记忆为31%，不能据此认定任意屏外动态都已解决。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

> 证据提示：第2条引文被独立审阅判为未支持本段，请核对原文。

> 证据提示：第3条引文被独立审阅判为未支持本段，请核对原文。

WorldRUA的优势需要按仿真和实体分别看。RoboTwin 2.0包含50项双臂任务，每项用五个固定种子，在干净与随机场景各运行250回合，单回合限时30分钟。相同Opus 5.5下，作者报告平均成功率90.6%，ORA为85.0%；平均耗时8.0分钟，对照12.7分钟。实体机器人三类多阶段任务各四次，完整无人工干预完成8次，对照最佳5次，但实体基线使用各自官方模型，不能完全隔离系统贡献。同一工作区连续20项任务中，第11项起完整记忆使平均时间从8.3分钟降到4.8分钟，支持熟悉场景中的成本摊薄。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

状态机在推物、双房间导航、机械臂到达和方块操作四项视觉控制中，每项另生成100个新任务。作者报告，约180万参数训练一轮后平均成功率82.00%，LeWM为65.75%，但收益集中于导航和方块操作，并非逐项领先。冻结并共享LeWM表征、匹配预测器参数的Push-T实验中，第三轮微调达到88%，对照76%；这是检查点峰值。固定权重与轮数后，强制各轮沿用首轮命题使成功率从69%降至40%，打乱内容降至9%，支持模型确实使用中间结果；但更换GPU后Push-T排序反转，结果仍受搜索实现影响。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

L2WM在同名四任务上采用另一套协议，不能与状态机直接排名。主实验每任务200个配对回合、三个训练种子，采用192维状态、32维更新和五步训练跨度；搜索后执行一段动作，再重规划一次。作者报告平均成功率93.3%、每次求解59.3毫秒，比LeWM快9.66倍，但计时从缓存特征开始，不含图像编码或模拟器推进。Cube上L2WM为84.3%，低于SALT的89.8%。固定权重并保持更新长度后，允许方向自适应带来平均5.9个百分点收益，支持方向调整有用，而非仅靠增加状态容量。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

储层实验用35组模拟训练、六组开发和六组测试，覆盖两个成熟羽流区间，各递推四步、最长约四年。空间质量误差将各网格质量差取绝对值后求和，再除以真实总质量，能惩罚位置错放。作者报告测试误差1.90%，保持起点并叠加训练平均趋势为12.04%，总量误差则只有0.38%；总量较准不能代替空间较准。压力和密度反而是平均趋势对照更好，因为开放边界与相同注入率使其变化高度相似。完整区间预测耗时0.7秒、显存1.3 GB，但与数小时全程模拟的覆盖时段不同，不能换算成同任务加速倍数。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 放在一起如何理解

这些结果支持按决策用途评价模型，而不能只看平均预测误差。Atlas的消融显示，不设写入门会覆盖不可见位置并丢失实体身份；L2WM则发现，保留响应方差并不保证动作排序正确，改进单步拟合也未必改善多步规划。状态机的内容干预提供了中间结果有用的证据，但参数更少不等于重复计算成本更低。因此，空间记忆、递归计算和低秩更新分别解决不同瓶颈，目前尚无统一实验说明哪种组合最优。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 哪些边界不能忽略

主要未决问题是训练条件变化后，这些结构还能否可靠工作。Atlas仍需验证从重建地图学习；WorldRUA对隐藏几何会使用猜测并以遇阻停止的运动试探，预演通过不构成现实零碰撞保证。状态机内部深度固定，最小有效规模未知；L2WM只覆盖四个模拟任务，复杂环境所需更新维数未知。储层结果仅来自单一结构、恒定注入和精确起点，没有强制质量守恒，也没有分离各模块贡献的消融；真实监测起点噪声可能被细化模块继续传递。以上均为原文阅读所得的作者报告，未独立复现实验。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 研究洞察：记忆更新可能应由决策风险决定，而不只由位置或时间决定

Atlas需要阻止不可见内容被误写，WorldRUA则只有在不确定性影响下一步判断时才补充观察。两者提示，保存更多信息与获取更多观察并不自动有利，关键是它们能否改变当前决策。

据此推测，可以把记忆可信度、观测成本与候选动作的敏感性联动：只精化会改变动作选择的状态。这可能减少无效读取和错误覆盖，但空间生成与机器人几何的不确定性形式不同，尚不能直接迁移。需要在相同计算预算下比较固定更新、可见性更新与风险驱动更新，并观察漏检和过度保守是否增加。

## 研究洞察：递归推理与低秩更新可能互补，但应按动作排序收益分配计算

状态机通过多轮反馈改善预测，L2WM通过并行动作处理降低递推成本；不过L2WM剩余误差主要位于已经选中的子空间内部。这意味着进一步增加方向数量，未必比改善坐标预测更有效。

据此推测，可只对接近最优、排序不稳定的候选追加递归修正，尝试结合两种设计。意义是把计算集中到可能改变决策的分歧上，而非统一增加深度。但已有联合预测器改善单步误差却没有可靠规划收益，构成替代解释：瓶颈可能在误差累积或目标距离。验证应同时报告候选排序、闭环成功率和完整延迟。

> 证据提示：独立审阅认为整段关键判断缺少足够依据，请对照原文核实。

## 原文依据

<details>
<summary>展开查看引文及核验状态</summary>

- **导读第1段第1条（待核实）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Atlas jointly generates the first-person view and an abstract top-down map of the world, conditioned on an expandable memory that spans the explored world.
- **导读第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：How much to model: only enough to decide the next step, a criterion we call plan sufficiency, which yields a foveated model, coarse everywhere and precise where the next contact depends on it.
- **导读第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：The machine generates, evaluates, compresses, and reuses intermediate propositions.
- **导读第1段第4条（待核实）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：We show that these two requirements need not share the same dimensionality.
- **导读第1段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：A time-conditioned latent transition advances the latent field under the prescribed controls.
- **问题与背景第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：when returning to a previously explored area, they generate a different world from the one observed before.
- **问题与背景第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-edc9c2302646/original.md)：We study Out-of-Sight State Evolution, predicting how previously observed states have progressed when they return to view, requiring plausible state evolution and consistent static attributes.
- **问题与背景第1段第3条（待核实）** · [已采集原文](../../../../collection/world-model/world-model-20261123-0900/items/arxiv-6c1cde3e03e1/original.md)：Yet despite producing increasingly realistic videos, current world models often fail to capture how small action changes affect future observations.
- **方法与机制第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Both the generated map and the memory are kept in caches indexed by world coordinates.
- **方法与机制第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：The generated pair supplies the clean writer with appearance information to update memory, while the map updates cached layout. Reads and writes use the same crop centered at r\_\{t\} \(blue boxes\), and the generated character marker determines r\_\{t+1\} , which centers the next step’s crop.
- **方法与机制第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Dataset visibility annotations provide binary labels y\_\{t+1\}\(p^\{l\}\) , with 1 indicating a cell to write and 0 a cell to preserve.
- **方法与机制第2段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：During rehearsal, \\mathcal\{W\} moves the robot along each step and measures the clearance h\_\{j\} between the moving body and every entity j the step does not intend to touch;
- **方法与机制第2段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：Only the steps up to the first one that is not feasible run on the robot.
- **方法与机制第2段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：When a gripper closes or opens on an object, \\mathcal\{W\} applies the expected outcome and widens that object’s uncertainty by a bound on what such a contact can do to its pose. When a camera sees the object again, \\mathcal\{W\} re-registers it and narrows the uncertainty to the registration residual.
- **方法与机制第3段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：It can thus revise its prediction of the same future state several times before advancing the world once.
- **方法与机制第3段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：We prescribe no semantics or physical interpretation for F\_\{t\} .
- **方法与机制第3段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：Both branches start from the same predicted world and receive the same subsequent actions. We measure L\_\{\\mathrm\{hold\}\} and L\_\{\\mathrm\{write\}\} against the same observed future.
- **方法与机制第3段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：The predicted state enters the next history, so the update subspace evolves over time.
- **方法与机制第3段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：MuLO precomputes all candidate mixing matrices in one batched pass per CEM iteration and reserves sequential rollouts for the history-conditioned factors
- **方法与机制第4段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：A geology-conditioned state codec compresses the state laterally but keeps all 263 layers, because the plume is stored in thin layers.
- **方法与机制第4段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：The anchor is encoded once, each latent step is decoded to the native grid and refined, and no simulator state enters after the anchor.
- **方法与机制第4段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：a lightweight native-resolution refinement head R\_\{\\phi\} \( \\approx 0.1 M parameters\) re-injects the uncompressed anchor detail.
- **方法与机制第4段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：the model advances a given reservoir state to the next survey, whereas inferring that state from seismic and well data is a separate inverse problem.
- **结果与比较第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Kept checks whether the mob in the start view reappears with the same kind on return
- **结果与比较第1段第2条（待核实）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Atlas keeps the mob on every turn \(Kept 1.00\), at both short and long gaps, and on in-map walks reaches Kept .77, where the strongest baseline reaches .21
- **结果与比较第1段第3条（待核实）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Atlas reaches Kept .42, while the baselines reach at most .05.
- **结果与比较第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：On held-out clips, a sheep that leaves the view and returns keeps its generated color in 91% of returns, against 31% with memory withheld.
- **结果与比较第2段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：On RoboTwin 2.0, every task runs with 5 fixed seeds in clean and in randomized scenes, 250 episodes each, with 30 minutes per episode.
- **结果与比较第2段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：On RoboTwin 2.0, WorldRUA succeeds in 90.6% of episodes, against 85.0% for the strongest robot-use agent with the same agent model
- **结果与比较第2段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：episodes of WorldRUA average 8.0 minutes with Opus 5.5 and 9.5 with DeepSeek, against 12.7 and 16.7 for ORA
- **结果与比较第2段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：the same system completes 8 of 12 trials across three multi-stage tasks without human intervention, against 5 for the best prior robot-use agent
- **结果与比较第2段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：Without memory, per-episode time stays flat, averaging 8.3 minutes from the eleventh task onward. Retaining the measured joint limits reduces this to 6.5 minutes
- **结果与比较第2段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：Additionally retaining the workspace and object geometries reduces it to 4.8 minutes
- **结果与比较第3段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：To evaluate generalization we independently generate 100 new tasks per environment and pair models by task.
- **结果与比较第3段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：After one epoch, the state machine achieves 82.00% mean success on the four generalization sets, exceeding LeWM by 16.25 percentage points
- **结果与比较第3段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：the state machine reaches 88% generalization success at the third fine-tuning epoch, 12 percentage points above LeWM.
- **结果与比较第3段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：When all rounds use the first round’s proposition content, success falls from 69% to 40%. Exchanging content between samples reduces success to 9%.
- **结果与比较第3段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：On the same new tasks, E1 and LeWM achieve 69% and 77% on an RTX 4090 D. On an RTX 5060 Laptop GPU, the ordering reverses to 76% and 71%.
- **结果与比较第4段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：averaging across three training seeds over 200 paired episodes per task
- **结果与比较第4段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：d=192 , r=32 , H=4 heads, history length L=3 , training horizon K=5 steps
- **结果与比较第4段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：Solve latency times the search from cached embeddings, excluding image encoding and simulator stepping
- **结果与比较第4段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：L2WM reaches 93.3% mean success at 59.3 ms per solve
- **结果与比较第4段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：running 9.66\\times faster than LeWM
- **结果与比较第4段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：\\mathbf\{89.8\\pm 0.8\} / 66.6
- **结果与比较第4段第7条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：84.3\\pm 1.0 / 60.3
- **结果与比较第4段第8条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：Adapting the update directions raises mean planning success in Table 4 by 5.9 pp over the length-matched start-fixed control
- **结果与比较第5段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：the remaining 47 were split into 35 training, six development and six held-out test realizations
- **结果与比较第5段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：On six held-out realizations, the mean absolute total CO2 inventory error is 0.38%, and the mean cell-wise inventory error is 1.90%, compared with 12.04% for persistence plus the training-ensemble tendency.
- **结果与比较第5段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：For pressure and density, it is more accurate than persistence and the compact latent model but not than persistence plus tendency
- **结果与比较第5段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：a complete interval forecast takes 0.7 s and 1.3 GB of memory
- **结果与比较第5段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：The timings are not a like-for-like speed-up, because a simulation restarted at the survey would cover only part of that period
- **综合判断第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Without the write gate, every cell in the window is overwritten at every frame, including cells the character cannot see.
- **综合判断第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：although retaining variance alone does not guarantee accurate action ranking.
- **综合判断第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：the joint MLP cuts one-step centered error substantially on both TwoRoom and PushT, yet fails to improve five-step PushT error and yields negligible planning changes
- **综合判断第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：When all rounds use the first round’s proposition content, success falls from 69% to 40%.
- **适用边界第1段第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Learning from reconstructed rather than engine-rendered maps is a natural next step
- **适用边界第1段第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：the agent guesses from common sense \[51\] and moves into the guessed space with a guarded motion that stops at the first resistance.
- **适用边界第1段第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：Third, the model uses a fixed internal depth.
- **适用边界第1段第4条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：a fixed rank budget may limit capacity in environments with more complex local dynamics
- **适用边界第1段第5条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：All quantitative findings refer to a synthetic ensemble with one structural model, constant injection and exact initial states.
- **适用边界第1段第6条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：mass conservation and the flow equations are not enforced.
- **适用边界第1段第7条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)：The refinement head passes the anchor residual into the forecast \(Eq. \(5\)\) and may transmit anchor errors more directly than the latent transition.
- **洞察：记忆更新可能应由决策风险决定，而不只由位置或时间决定第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)：Without the hard write cutoff, soft gates leak small writes into unseen cells, which slowly erode stored content.
- **洞察：记忆更新可能应由决策风险决定，而不只由位置或时间决定第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)：a model suffices for a step when its remaining uncertainty cannot change whether the step is safe
- **洞察：递归推理与低秩更新可能互补，但应按动作排序收益分配计算第1条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)：Keeping all rounds but withholding the candidate prediction from the next round still costs 13 points overall.
- **洞察：递归推理与低秩更新可能互补，但应按动作排序收益分配计算第2条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：Under true history, 71.0% to 92.2% of centered error lies inside the learned subspace, making coordinate error dominant
- **洞察：递归推理与低秩更新可能互补，但应按动作排序收益分配计算第3条（逐字匹配且审阅支持）** · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)：the joint MLP cuts one-step centered error substantially on both TwoRoom and PushT, yet fails to improve five-step PushT error and yields negligible planning changes

</details>

## 参考资料

- [Atlas: Persistent Spatial Memory for Map-Grounded World Generation](https://arxiv.org/abs/2612.35528v1) · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-354d56bd9bc2/original.md)
- [WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model](https://arxiv.org/abs/2612.38306v1) · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7df509c8004c/original.md)
- [Rethinking World Models: Turning Intermediate Results into Premises](https://arxiv.org/abs/2612.35533v1) · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)
- [An autoregressive latent world model for forecasting three-dimensional CO2 storage states between monitoring surveys](https://arxiv.org/abs/2612.33459v1) · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-3f52c9534d7a/original.md)
- [The Geometry of Action-Induced Change in World Models](https://arxiv.org/abs/2612.39633v1) · [已采集原文](../../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-7e0e57577d75/original.md)
- [StateFlow: Modeling Out-of-Sight State Evolution of Video World Model](https://arxiv.org/abs/2612.31529v1) · [已采集原文](../../../../collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-edc9c2302646/original.md)
- [Learning What Actions Change: Action Effect Matching for Dynamics-Faithful World Models](https://arxiv.org/abs/2611.25980v1) · [已采集原文](../../../../collection/world-model/world-model-20261123-0900/items/arxiv-6c1cde3e03e1/original.md)

## 内容完整性提示

- 状态机与L2WM的方法介绍没有交代如何从预测得到动作选择，读者难以理解预测误差与规划成功率的关系。R3第4.4节与R5第4节说明：搜索候选动作序列，以预测终点和目标图像表征的平方距离评分，执行动作后重新观察、重新规划。
- L2WM部分遗漏支撑核心设计的几何实验及重要对照。R5第2.1—2.3节、表1通过恢复相同模拟器状态并测试不同动作，发现局部响应所需维数明显低于整体状态，且方向随状态变化；第4.1节、表2还以相同WEMReg正则化的LeWM作对照，其平均成功率85.8%，L2WM为93.3%。这些内容关系到低秩设计的依据，以及收益能否归于动力学结构。
- WorldRUA只报告RoboTwin平均结果，遗漏另一主要任务设置中的较小收益，影响对优势适用范围的理解。R2第4.1—4.2节、表1在LIBERO-PRO的LIBERO-10位置扰动任务上，相同Opus 5.5下成功率为82.0%对80.6%；同节还分别报告RoboTwin干净场景96.4%对88.8%、随机场景84.8%对81.2%，说明收益随设置变化。
- 储层部分未说明质量指标只计算学习窗口内的游离相CO2，不包含溶解CO2，容易将“总量误差”理解为全部封存碳的误差；依据为R4第2.2节。此外，第2.5节和表2说明平均趋势及紧凑潜在模型使用20组训练实现，而完整模型转移使用35组；报告遗漏紧凑学习基线的测试空间误差9.61%及训练数据差异，使关键比较条件不完整。
