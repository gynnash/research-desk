---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: New NVIDIA Cosmos 3 Open Models for Interactive World Simulation
source_url: https://huggingface.co/blog/nvidia/cosmos-interactive-world-simulation
source_id: blog-1768c9bc-af8b-46e3-8f0d-c19f35fe0509
collection_original: collection/world-model/world-model-20261207-0900/items/huggingface-blog-42c14f7b5f11/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:25:45.196542+00:00'
---

# New NVIDIA Cosmos 3 Open Models for Interactive World Simulation

作者介绍，四个新检查点均由 Cosmos 3 Nano 后训练而来，各有 160 亿个可训练参数；权重采用 OpenMDW1.1，商业与非商业使用均须遵守该许可条款。

> 原文证据（A1）：All four models are post-trained examples of Cosmos 3 Nano and have 16B trainable parameters. The models use OpenMDW1.1, permitting commercial and non-commercial use under its terms.

作者将 Transfer-Auto 定位为离线合成驾驶数据的双向模型：最多生成 11 路同步相机视频，支持鱼眼相机及 RGB–LiDAR 联合生成；逐相机 WSM 控制场景结构与交通运动，文本提示控制外观。

> 原文证据（A3）：Cosmos3-Nano-Transfer-Auto is a bidirectional model for offline synthetic driving data generation. It generates synchronized video across up to 11 camera views, including fisheyes, and supports joint RGB–LiDAR generation. Per-camera World Scenario Map \(WSM\) controls specify scene structure and traffic motion, while text prompts guide appearance.

Transfer-Auto 可通过改变环境条件扩展训练与评估场景，也可用初始 RGB 图像锚定场景外观；联合生成 LiDAR 时还需要对齐的 HD-map 距离图控制。

> 原文证据（A3）：Developers can vary environmental conditions to expand training and evaluation coverage, with optional initial RGB images to anchor scene appearance. Joint LiDAR generation additionally uses aligned HD-map range-map controls.

作者给出的驾驶域适配路径是先用自有数据后训练 Transfer-Auto，以适应相机布局、LiDAR 配置及目标环境；适配后既可直接离线生成数据，也可进一步通过因果训练与少步蒸馏转为流式模拟，这也是 Sim-Auto 的开发路径。

> 原文证据（A3）：Start by post-training it on your data to accommodate your camera layout, LiDAR configuration, and target environment. The adapted model can be used directly for offline data generation or undergo causal training and few-step distillation for fast streaming simulation—the development path used to create Cosmos3-Nano-Sim-Auto.

Sim-Auto 被描述为 Transfer-Auto 经因果训练和蒸馏得到的流式变体：利用已生成历史与更新后的驾驶控制，以少量去噪步连续生成同步相机视频和 LiDAR 小片段，用于长时交互 rollout。

> 原文证据（A3）：Cosmos3-Nano-Sim-Auto is the causally distilled streaming variant of Transfer-Auto.

> 原文证据（A4）：It generates successive small chunks of synchronized camera video and LiDAR in just a few denoising steps, using generated history and updated driving controls to support fast streaming and long, interactive rollouts.

Sim-Auto 的闭环交互并非只靠模型完成：作者明确要求额外的仿真运行时和 WSM 渲染器，根据驾驶输入更新控制；迁移到新传感器配置或新域时，需要先适配 Transfer-Auto，再蒸馏为 Sim-Auto。

> 原文证据（A4）：Closed-loop interaction requires a simulation runtime and WSM renderer to update those controls from driving inputs. For a new sensor rig or domain, adapt Transfer-Auto first, then distill it into Sim-Auto.

Sim-Transfer 的职责是将仿真器空间控制与文本提示转为策略可消费的彩色观测，而不是取代物理仿真：运动、接触、物理状态和真值仍由仿真器负责。

> 原文证据（A4）：Your simulator computes motion, contacts, and physical state. Sim-Transfer uses its spatial controls and a text prompt to render color observations that a policy can consume.

> 原文证据（A4）：Text guides appearance; physics and ground-truth state stay with the simulator.

Sim-Transfer 列出的空间控制包括深度、分割、边缘与模糊图，分别表达相机相对距离、区域及物体边界、场景轮廓、粗略外观与布局。

> 原文证据（A4）：Depth: relative distance from the camera. Segmentation: regions and object boundaries. Edges: scene contours. Blur: coarse appearance and layout.

作者称 Sim-Bimanual 支持 YAM 和 AgiBot 具身形态的交互式双臂模拟，可由策略或人工操纵杆控制；从一张图像开始，模型根据机器人或相机运动生成后续观测，同一控制序列可切换视角变化与操作动作。

> 原文证据（A5）：It supports interactive two-arm simulation for YAM and AgiBot embodiments, controlled by a policy or human-operated joysticks. Start with an image, move the robot or camera, and generate the next observations. One control sequence can switch between viewpoint changes and manipulation.

Sim-Bimanual 的混合动作示例使用 59 个控制值，训练时填充至 64 个；动作模式明确规定坐标系、旋转、夹爪标定、有效性掩码及控制域，因此控制值需按这些约定解释。

> 原文证据（A5）：The mixed-action example uses 59 control values, padded to 64 during training. Its schema defines coordinate frames, rotations, gripper calibration, validity masks, and control domains. Follow those conventions so each value describes the intended motion.

Sim-Bimanual 的数据对齐要求是 T 次状态转换对应 T+1 个观测；训练流程会把原始采集数据转为模型动作表示，而发布的推理动作已经归一化。

> 原文证据（A5）：Keep timing aligned: T transitions need T+1 observations. Training transforms raw captures into the model’s action representation; released inference actions are already normalized.

作者明确区分了两种机器人世界模拟方式：Sim-Transfer 从物理仿真器更新后的状态生成视觉结果，Sim-Bimanual 则直接依据场景与机器人动作生成下一次观测。

> 原文证据（A5）：Here, Sim-Transfer generates visuals from a physics simulator’s updated state; Sim-Bimanual generates the next observation directly from the scene and robot actions.

Cosmos 3 的 Mixture-of-Transformers 主干通过注意力连接独立的文本处理网络与视觉生成网络；流式生成器根据提示、可用控制和已生成历史预测短片段。

> 原文证据（A6）：Cosmos 3’s Mixture-of-Transformers backbone connects separate text-processing and visual-generation networks through attention. The generator predicts each short segment from the prompt, available controls, and generated history.

流式生成在压缩视频表示上去噪；时间因果注意力允许读取已有历史与控制，但屏蔽未来目标观测，键值缓存则保留注意力信息供下一次预测使用。

> 原文证据（A6）：Denoising refines noisy, compressed video representations into a segment. Temporal-causal attention lets it read available history and controls while blocking future target observations. A key/value cache retains attention information for the next prediction.

作者说明，初始图像之后，每个 latent 时间步对应 4 帧 RGB；Transfer 每片段预测 1 个时间步，报告中的优化 Bimanual 配置预测 2 个。较小片段使新控制能更频繁地影响生成。

> 原文证据（A6）：After the initial image, each latent time step represents four RGB frames. Transfer predicts one step per chunk; the optimized Bimanual setup in the report predicts two. Smaller chunks let new controls affect generation more often.

四阶段训练的前两步分别是双向适配与教师强制：先从完整录制片段学习领域及控制到视频的关系，再根据较早的真实观测和可用控制预测各片段，同时屏蔽干净答案与未来目标。

> 原文证据（A6）：Stage 0 — Bidirectional adaptation: learn the domain and its control-to-video relationships from complete recorded clips.

> 原文证据（A7）：Stage 1 — Teacher forcing: predict each chunk from earlier recorded observations and available controls, with the clean answer and future targets masked out.

第三步是一致性蒸馏，用冻结教师训练学生以 4 次去噪生成每个片段；第四步为 self-forcing，在学生自身生成的历史上训练，并由冻结教师和辅助评分模型提供分布匹配信号。

> 原文证据（A7）：Stage 2 — Consistency distillation: use a frozen teacher to train a student that generates each chunk in four denoising steps. Stage 3 — Self-forcing: train on the student’s generated history. A frozen teacher and an auxiliary score model supply the distribution-matching signal.

作者给出 self-forcing 的动机是递归生成的误差累积：稍有偏差的物体预测会成为后续帧的上下文。该训练阶段让模型接触自己生成的历史；作者另称蒸馏与缓存可降低每次观测的生成成本。

> 原文证据（A7）：Why the final stage matters: a slightly mispredicted object becomes context for later frames, so errors can compound. Self-forcing exposes training to that generated history. Distillation and caching reduce the cost of producing each observation.

发布的后训练配方从 Cosmos3-Nano 或兼容基础权重出发，覆盖全部四个阶段；恢复训练需要保留完整检查点，因为导出的推理权重不含优化器等训练状态。

> 原文证据（A7）：The post-training recipes start from Cosmos3-Nano or compatible base weights and cover all four stages. Keep full training checkpoints to resume; exported inference weights omit optimizer and other training state.

硬件证据的适用范围有限：作者仅称已发布的 vLLM-Omni 配置在单个 GB200 上测试过，并明确指出这不等于最低显存要求。

> 原文证据（A6）：The published vLLM-Omni setup was tested on one GB200; this is not a minimum-memory specification.

作者明确将模型是否能可靠支持策略学习和评估列为仍待测量的问题，而非已经完成的验证结论。

> 原文证据（A2）：These problems remain hard: the work ahead is to measure where the models faithfully support policy learning and evaluation, understand their limits, and improve where they fall short.

作者建议在留出的完整 episode 上评估质量，并强调短程训练成功只能验证流程能够执行，不能证明模型已经收敛。

> 原文证据（A8）：Evaluate quality on held-out episodes: a successful short run verifies execution, not convergence.

## 资料来源与阅读范围

- [New NVIDIA Cosmos 3 Open Models for Interactive World Simulation](https://huggingface.co/blog/nvidia/cosmos-interactive-world-simulation)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/huggingface-blog-42c14f7b5f11/original.md)。
