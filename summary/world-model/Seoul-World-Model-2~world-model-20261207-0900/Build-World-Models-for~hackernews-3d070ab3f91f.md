---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: Build World Models for Interactive Simulation with NVIDIA Cosmos
source_url: https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/
source_id: blog-4befdf16-1134-477c-b555-e26880a4b190
collection_original: collection/world-model/world-model-20261207-0900/items/hackernews-3d070ab3f91f/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:23:57.354371+00:00'
---

# Build World Models for Interactive Simulation with NVIDIA Cosmos

作者将 Cosmos 的职责分为模型开发与应用部署：Cosmos Framework 提供世界模型训练、多模态数据处理、优化和推理的技能与配方；Cosmos NIM 则通过应用 API 提供 GPU 加速服务。

> 原文证据（A1）：Cosmos Framework provides agent skills and recipes for world model training, multimodal data processing, optimization and inference. Cosmos NIM microservices supports GPU-accelerated serving through application APIs.

作者介绍，训练适配支持 LoRA 参数高效微调和更新全部参数的监督微调；数据可通过 JSONL、WebDataset、LeRobot 或自定义适配器加载，并支持跨 GPU 训练及保存检查点以恢复运行。

> 原文证据（A2）：Use LoRA for parameter-efficient adaptation, or full supervised fine-tuning \(SFT\) to update all model parameters. Load data through JSONL, WebDataset, LeRobot, or custom adapters and train across GPUs and save checkpoints to resume runs.

作者列出的强化学习与蒸馏路径包括离线偏好优化 DPO、结合规则或模型奖励及 vLLM rollout 的 GRPO、带冻结参考模型和 critic 的 PPO、冻结教师模型的同策略蒸馏 OPD，以及用于扩散世界模型在线强化学习的 DiffusionNFT。

> 原文证据（A2）：DPO: offline preference optimization. GRPO: online RL with a rule or model reward and vLLM rollouts. PPO: actor-critic RL with frozen reference and critic, including RL for embodied policies in simulation. OPD: on-policy distillation from a frozen teacher. DiffusionNFT: online RL for diffusion world models.

作者建议将 agent 驱动的后训练限制为可审计、有预算的任务：固定版本、验证数据、分离训练与评估 episode，执行冒烟测试并保存配置，设置 GPU 小时上限；随后以三个随机种子在留出数据上比较基础模型，并在受支持的较低精度下记录质量、峰值显存和延迟。这是操作建议，而非文章已经完成的实验。

> 原文证据（A3）：Pin all revisions, validate the dataset, and keep training and evaluation episodes separate. Run the smoke test, save the configuration, and stop at \<N\> GPU-hours. Export and compare against the base model on held-out data using three seeds. Repeat evaluation at a supported lower precision; record quality, peak memory, and latency.

作者表示，Cosmos 3 Nano 仿真配方与示例检查点可用于评估示例模型，并适配自定义传感器、动作空间和数据域；这些检查点支持 PyTorch 和 vLLM-Omni，文中明确提及的测试硬件为 NVIDIA Hopper 与 Blackwell GPU。

> 原文证据（A3）：New Cosmos 3 Nano simulation recipes and example checkpoints enable developers to use agent runnable skills to evaluate our example checkpoints and adapt Cosmos 3 Nano to custom sensors, action space, and data domains. These checkpoints support PyTorch and vLLM-Omni, tested on NVIDIA Hopper and Blackwell GPUs.

作者介绍，两个自动驾驶检查点均以提示词和 World Scenario Map（WSM）为控制输入，WSM 表示车道、物体、道路标线、交通标志和道路边界；联合 RGB–LiDAR 生成还使用 HD-map rangemap 控制，并可选择输入初始 LiDAR 观测。

> 原文证据（A4）：Both AV checkpoints take a prompt and World Scenario Map \(WSM\) controls representing lanes, objects, road markings, traffic signs, and road boundaries. Joint RGB–LiDAR generation additionally uses HD-map rangemap controls and supports optional initial LiDAR observations.

作者介绍，Cosmos3-Nano-Transfer-Auto 面向离线合成数据生成，采用双向生成一次性去噪整个多视角片段；支持 30 fps 输入与输出，在 480p 或 720p 下最多生成 400 帧，更长序列可通过自回归分块生成。

> 原文证据（A4）：Cosmos3-Nano-Transfer-Auto uses bidirectional generation to denoise an entire multi-view clip at once for offline synthetic data generation . It supports 30 fps input and output video, with up to 400 frames at 480p or 720p; longer sequences can be generated through autoregressive chunking.

作者描述了一种受控场景变换用途：通过修改提示词，将白天驾驶转为雨夜，同时保持道路布局与车辆轨迹，用这些变体训练和评估不同天气、光照下的感知与驾驶模型。

> 原文证据（A4）：Change the prompt to turn a daytime drive into a rainy night while keeping the same road layout and vehicle trajectories. Use these variations to train and evaluate perception and driving models across weather and lighting conditions.

作者报告 Transfer-Auto 参考运行输出七路 720p 视频，每路为 30 FPS、297 帧，并输出 99 次 LiDAR 扫描；建议检查输出状态、距离与强度数值是否有限，以及 WSM 对齐和相机视角与 LiDAR 之间的一致性。

> 原文证据（A5）：The reference run produces seven 720p videos \(297 frames at 30 FPS\) and 99 LiDAR sweeps. Check sample\_outputs.json for success and lidar.safetensors for finite range and intensity values, then verify WSM alignment and consistency across camera views and LiDAR.

作者将 Cosmos3-Nano-Sim-Auto 定义为 Transfer-Auto 的因果、少步蒸馏变体，用于自回归流式生成；其闭环机制是由自动驾驶策略或人类驾驶输入通过 WSM renderer 更新场景，再将增量生成的相机和 LiDAR 观测返回策略。

> 原文证据（A5）：Cosmos3-Nano-Sim-Auto is the causal, few-step-distilled variant of Cosmos3-Nano-Transfer-Auto, enabling autoregressive streaming generation.

> 原文证据（A6）：It generates observations incrementally as an AV policy or human driving input updates the scenario through a WSM renderer. Generated camera and LiDAR observations return to the policy, enabling closed-loop evaluation

作者给出的 Sim-Auto 参考复现使用发布的示例检查点和预渲染 WSM 控制，自回归生成同步相机视频与 LiDAR 观测；该示例描述的是参考 rollout 的复现路径。

> 原文证据（A6）：For Sim-Auto, reproduce the reference rollout using the published Sim-Auto sample checkpoint and pre-rendered WSM controls to generate synchronized camera videos and LiDAR observations autoregressively.

作者介绍，Cosmos3-Nano-Sim-Transfer 将深度视频与提示词转换为 RGB 视频，在保持几何和运动的同时改变光照、纹理和背景；用于机器人示范时，它改变第三人称画面，但保留动作、状态和腕部相机记录。

> 原文证据（A7）：Cosmos3-Nano-Sim-Transfer converts depth video and a prompt into RGB video with varied lighting, textures, and backgrounds while preserving geometry and motion. For robot demonstrations, it changes the third-person view while retaining actions, states, and wrist-camera recordings.

作者区分了两种机器人仿真机制：Sim-Transfer 根据物理仿真器更新后的状态生成视觉画面；Sim-Bimanual 直接根据场景和机器人动作生成下一观测。后者支持 YAM 与 AgiBot 双臂形态，由策略或人工操纵杆控制。

> 原文证据（A7）：Cosmos3-Nano-Sim-Bimanual generates the next visual observation from the scene and robot actions. It supports interactive two-arm simulation for YAM and AgiBot embodiments, controlled by a policy or human-operated joysticks. Here, Sim-Transfer generates visuals from a physics simulator’s updated state; Sim-Bimanual generates the next observation directly from the scene and robot actions.

作者将手术生成式仿真定位为经典仿真的补充：不显式建模场景几何、组织形变和物理交互，而是让世界基础模型直接从同步手术视频与机器人运动学中学习视觉动态。

> 原文证据（A7）：Generative simulation offers a complementary approach: rather than explicitly modeling scene geometry, tissue deformation, and physical interactions, world foundation models learn visual dynamics directly from synchronized surgical video and robot kinematics.

作者介绍，Cosmos3-H-Embodied-Nano 基于 Cosmos3、在 Open-H-Embodiment 上后训练，可由机器人动作生成手术视频、由视频预测动作，或联合生成二者；输入包含初始 RGB 帧、任务提示词、最近 16 个已执行动作以及后续机器人动作。

> 原文证据（A8）：Cosmos3-H-Embodied-Nano , built on Cosmos3 and post-trained on Open-H-Embodiment, generates surgical video from robot actions, predicts actions from video, or generates both together. It takes an initial RGB frame, a task prompt, the last 16 executed actions, and subsequent robot actions.

作者称 Cosmos3-H-Dreams 由 Cosmos3-H-Embodied-Nano 蒸馏而来，是根据实时机器人运动学生成画面的因果少步模型，用于由人或学习策略控制的实时闭环仿真；作者将其用途定位为上实体硬件前探索手术操作和评估策略。

> 原文证据（A8）：Distilled from Cosmos3-H-Embodied-Nano, this causal, few-step model generates frames from live robot kinematics for real-time, closed-loop simulation controlled by a human or learned policy. This gives developers an interactive environment to explore surgical maneuvers and evaluate policies before testing on physical hardware.

作者列出的 Cosmos NIM 推理优化包括量化、推测解码、缓存、token 剪枝及 KV-cache 感知路由；文中报告推测解码在 H200 上的实测平均加速约为 2–3 倍，但该句未注明比较基线或具体负载，不能扩展为所有模型与硬件的性能保证。

> 原文证据（A8）：Accelerate inference through quantization, speculative decoding, caching, token pruning, and KV-cache-aware routing. Speculative decoding delivers measured mean speedups of roughly 2–3× on H200.

作者区分了 NIM 的两种服务配置：latency 优先缩短单个请求的完成时间，适合交互实验，受支持的多 GPU 配置共同处理一个请求；throughput 优先提高单位时间完成的请求数，适合数据集生成或并发用户，由独立副本并行处理请求。

> 原文证据（A10）：latency \(default\) : Prioritizes finishing one request sooner. Choose it for interactive experimentation; supported multi-GPU configurations use GPUs together on a request. throughput : Prioritizes completing more requests over time. Choose it for dataset generation or concurrent users; independent replicas process requests in parallel.

作者明确限定，以上性能配置适用于 Generator，吞吐模式的收益依赖并发请求；latency 支持 1、2、4 或 8 张 GPU，throughput 要求 2、4 或 8 张兼容 GPU，因此在单 GPU 示例中仅将 NIM\_PERF\_PROFILE 改为 throughput 会导致配置选择失败。

> 原文证据（A11）：These settings apply to Generator; throughput benefits require concurrent requests. Latency supports 1, 2, 4, or 8 GPUs, while throughput requires 2, 4, or 8 compatible GPUs. Changing only NIM\_PERF\_PROFILE to throughput in the single-GPU example will fail profile selection.

## 资料来源与阅读范围

- [Build World Models for Interactive Simulation with NVIDIA Cosmos](https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/hackernews-3d070ab3f91f/original.md)。
