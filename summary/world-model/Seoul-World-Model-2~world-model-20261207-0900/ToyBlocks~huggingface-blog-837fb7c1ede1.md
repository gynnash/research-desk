---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: 'ToyBlocks: A controlled world for robot learning and evaluation'
source_url: https://huggingface.co/blog/allenai/toyblocks
source_id: blog-2fe8ca01-ad1d-47cc-81ef-66bf825ce776
collection_original: collection/world-model/world-model-20261207-0900/items/huggingface-blog-837fb7c1ede1/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:27:09.077010+00:00'
---

# ToyBlocks: A controlled world for robot learning and evaluation

ToyBlocks 是围绕机械臂和桌面积木构建的开放仿真框架，可自动生成任务演示，无需人工遥操作；它为世界模型研究提供的是一个刻意简化的操作环境。

> 原文证据（A2）：Our first foundation world is ToyBlocks : an open simulation framework built around a robot arm and blocks on a tabletop. The setting is deliberately simple, but the robot must still reason about how the blocks interact and how to arrange them while pushing, flipping, and stacking. ToyBlocks automatically generates demonstrations, which are recordings of a robot completing tasks in simulation, without requiring time-consuming teleoperation, in which a person remotely controls the robot.

作者将动作条件世界模型定义为预测场景如何随机器人动作变化的模型，并指出其能否替代传统模型式仿真器来训练和评估策略，取决于对物理交互的预测准确性。ToyBlocks 提供仿真场景真实状态，用于受控评估低层物体操作中的预测能力。

> 原文证据（A13）：Action-conditioned world models are trained to predict how a scene changes in response to a robot’s actions. Using them as an alternative to model-based simulators for training and evaluating robot policies is an active area of research. How well they serve this purpose depends on how accurately they predict physical interactions, which is hard to measure without knowing the true state of the scene. ToyBlocks provides this ground truth – the actual simulated scene state – enabling highly controlled tests of how recently developed world models perform in low-level object manipulation.

ToyBlocks 用强化学习与运动规划生成短时程技能，再由任务与运动规划器选择、串联技能并规划衔接动作；执行这些计划可生成带任务或技能标签的演示数据。

> 原文证据（A4）：ToyBlocks uses reinforcement learning \(RL\) and motion planning, which computes how the robot should move, to generate skills for short-horizon tasks, which involve brief sequences of actions.

> 原文证据（A4）：To generate demonstration data, a task-and-motion planner \(TAMP\) automatically selects and sequences the skills needed to solve a task and plans the robot’s movements between them. Running each plan in simulation produces a dataset of recorded demonstrations along with labels describing which task or skill the robot performs.

世界模型实验涵盖抓取放置、翻转、旋转和混合任务四类技能，每类生成900条轨迹；其中成功与失败各占50%，失败来自空间配置的小幅变化，因此恒定预测成功的基线准确率仅为50%。

> 原文证据（A14）：To do so, we chose four different skills \(pick-and-place, flip, rotate, and a mixed task\) and generated 900 trajectories – sequences of robot states and actions over time – for each skill. 50% of these trajectories were successful demonstrations of the skill, and 50% were unsuccessful because of small changes to spatial configurations. With equal numbers of successful and unsuccessful executions, a model that always predicts success would be correct only half the time.

这些世界模型在演示数据上微调，随后预测相同技能类别的动作序列结果；该实验设定并非对未见技能类别的泛化测试。

> 原文证据（A14）：The models were fine-tuned on these demonstrations and then tested on their ability to predict the outcome of action sequences of the same skills.

比较对象包括50亿参数的视频预测模型 Wan 2.2、自行创建并按演示数据调校物理仿真器的智能体模型 Astra，以及潜在世界模型 LeWM。

> 原文证据（A15）：We tested three types of models: a video prediction model with 5 billion parameters \( Wan 2.2 \), an agentic model that created its own physics simulator tuned to match the demonstration data \(Astra\) , and a latent world model \(LeWM\) .

测试时，三类模型都以初始图像和动作序列为条件，但预测表示不同：Wan 2.2 预测未来图像，Astra 预测仿真器状态，LeWM 预测潜在状态。

> 原文证据（A15）：We tested three types of models: a video prediction model with 5 billion parameters \( Wan 2.2 \), an agentic model that created its own physics simulator tuned to match the demonstration data \(Astra\) , and a latent world model \(LeWM\) . During testing, each trained model has to predict future images, simulator states, or latent states \(learned internal representations\), respectively, based on an initial image and a sequence of actions.

评估区分完整轨迹和单次交互片段：完整轨迹只提供起始图像及动作序列，用于观察长时程误差累积；单次抓取、放置、翻转或旋转则从该交互前的真实图像重新开始，用于隔离单次交互的预测误差。

> 原文证据（A15）：For full trajectories, models use the initial image as the only observed image, along with the action sequence. For short interaction segments – a single pick, place, flip, or rotate – models start from the real image immediately before that interaction. Full trajectories show how errors accumulate over long horizons, while interaction segments isolate a single interaction, such as the gripper making contact with a block, and show how well the model predicts it.

为比较不同输出表示的模型，评估从预测中读出轨迹各时刻的积木与夹爪位置，以及任务结束时是否成功，而非只比较生成图像。

> 原文证据（A15）：To compare models fairly, we probe each model’s predictions, reading out where it expects the blocks and gripper to be at different points in the trajectory and whether it expects the task to succeed at the end.

作者报告，在这组实验中，Wan 2.2 对积木运动和任务结果的预测最准确；Astra 能较好跟踪夹爪，但难以模拟接触；LeWM 速度快、短交互片段预测较准确，但在完整轨迹上发生漂移。

> 原文证据（A14）：We find that Wan 2.2 predicts block motion and task outcomes most accurately. Astra tracks the gripper well but struggles to simulate contact. LeWM is fast and more accurate over short interaction segments, though it drifts over full trajectories.

作者报告，位姿与成功预测得分更高的模型也产生了更好的训练数据；在额外实验中，加入最佳视频生成模型产生的100条轨迹，使某策略在未见区域的成功率从19%升至78%。这项结果针对该策略的区域泛化实验。

> 原文证据（A14）：In additional experiments, we also showed that models that score higher on pose and success prediction also produce better training data: adding 100 model-generated trajectories \(rollouts\) from the best video-generation model raises a policy’s success in an unseen region from 19% to 78%.

作者强调，ToyBlocks 的可控性依赖其狭窄任务范围：开放域需要建模大量对象和交互，难以同时满足真实物理与外观、规模化自动生成、推理与灵巧性结合、以及域内任务广覆盖四项要求。

> 原文证据（A2）：As a FoundationWorld, ToyBlocks is designed around four requirements: \(1\) realistic physics and appearance, \(2\) automatic generation of tasks and demonstrations at scale, \(3\) challenges that combine reasoning with dexterity, and \(4\) broad coverage of the tasks possible within a domain.

> 原文证据（A3）：Open-ended domains require modeling a wide range of objects and interactions, making it infeasible to fulfill all these requirements. ToyBlocks’ narrow scope, on the other hand, makes it possible to fulfill them all.

作者宣布发布仿真资产、程序化任务与演示生成器、自动生成的演示、基于 Molmo 2 和 ManiFlow 的两个训练模型，以及训练代码、评估代码和验证集；当前软件包尚不包含完全整合的强化学习训练能力。

> 原文证据（A18）：We’re releasing simulation assets, procedural task and demonstration generators, automatically generated demonstrations, two trained models showcasing what the framework can do \(one based on Molmo 2 and one based on ManiFlow \), training code, and evaluation code and validation sets.

> 原文证据（A19）：We’ll also add fully integrated RL training capability that is not contained in the current package.

## 资料来源与阅读范围

- [ToyBlocks: A controlled world for robot learning and evaluation](https://huggingface.co/blog/allenai/toyblocks)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/huggingface-blog-837fb7c1ede1/original.md)。
