---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-0921-51217571558
title: 'ExecWorld: Sim-Ready World Modeling from Embodied Videos via Task-Execution
  Feedback'
source_url: https://arxiv.org/abs/2612.31059v1
source_id: paper-3f9d3741-1c40-4f23-8412-73b76b223af0
collection_original: collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-fed22e3ac331/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T02:20:55.918819+00:00'
---

# ExecWorld: Sim-Ready World Modeling from Embodied Videos via Task-Execution Feedback

作者提出 ExecWorld，把机器人或人手操作视频转换为可运行的三维仿真世界，并生成对应的机器人控制程序。这里的“世界模型”不是生成未来画面，而是构建带物理属性的物体、机器人配置、任务和策略，服务于机器人数据合成与策略评估。核心办法是反复执行任务，用视觉、物理和任务约束三类反馈共同修改世界与策略。作者报告其在 Video2World 上取得 68.14 分，主要优势体现在操作成功率和执行动态；这一结论来自视频到仿真的基准实验，不等于已经证明真实机器人部署有效。

## 论文要解决什么问题

作者要解决的难题是：场景看起来正确，并不意味着机器人能在其中完成操作。视频和估计深度可能无法确定插孔尺寸、关节结构或摩擦系数，而这些早期建模选择会影响后续装配和抓取。单纯报告执行成功或失败，也无法判断应修改物体还是控制程序。因此，研究关注的不是再增加一次视觉检查，而是把失败定位到具体物体、属性和执行步骤，为有针对性的修正提供依据。

## 方法如何运作

作者先把输入视频组织成可编辑的分层场景。输入可以是单目或多视角 RGB 视频，并可附带任务指令；场景树的叶节点表示物体，上层节点记录空间关系和功能依赖。系统用 SAM2 辅助分割物体，用 Blender 脚本或 TRELLIS 生成几何，再赋予质量、惯量、摩擦和关节属性，组装成 USD 场景并加载到 Isaac Sim。无法由画面确定的属性不会被视为已知真值，而是作为待验证的建模假设保存为文字列表，供后续读取和更新。

作者用示范任务和额外探测任务共同检验世界。探测任务针对视频未充分揭示的碰撞形状、关节活动或重心，也可以操作视频中没有被触碰的物体。每个任务都有可执行的评价函数和控制程序；系统指定末端执行器的关键路径点，再用 cuRobo 求解关节姿态并规划避碰运动。为避免通过不合理设置“做成”任务，系统只允许调整机器人基座与初始关节位置，固定其内在物理参数，并禁止用人工关节把物体直接连接到机器人上。

作者设计的反馈模块把原始仿真轨迹转换为可定位的检查结果，而不是只给总体评价。视觉层按物体比较掩码重叠率、轮廓、深度和姿态；物理层检查静止稳定性、关节限位、速度、跟踪误差、接触力和穿透。任务层再判断是否真正插到底、容器能否装下目标物等功能要求，并检查安全边界。每条反馈尽可能带上相关物体或关节、时间、测量值和阈值；只有功能条件及相关物理约束同时满足，当前执行才算成功。

作者通过版本记录和重新执行闭合修正循环。智能体把反馈关联到原有假设，选择修改资产、空间布局、机器人配置或策略，并记录依据及更新后的假设。每次提交世界修改后，系统保存新版本，从全部输入视角重新渲染，检查功能性修改是否破坏视觉一致性，必要时纠正或回退；随后再次执行策略。系统鼓励分开修改世界和策略以便归因。如果同一目标连续三次修改仅有微小改善，就停止继续尝试，并从历史版本中选择结果、记录未解决差异。

## 结果与证据

作者的主要实验使用 GPT-6 Astra 和 Isaac Sim 5.1，物理时间步长为 4 毫秒，并用沙箱阻止智能体读取真值标注及私有评价条件。Video2World 包含机器人和人手操作视频；用于重复比较与消融的 V2W-18 覆盖九个数据来源、16 类任务，分为 6 个简单实例和 12 个困难实例。综合指标 V2WScore 汇总几何、功能和动态表现；PSNR、SSIM 只补充衡量图像相似度，不计入综合分数。

作者在全基准比较中报告，ExecWorld 的综合得分为 68.14，世界构建率为 100%，操作成功率为 58.8%；同用 GPT-6 Astra 的 V2WAgent 分别为 43.55、93.1% 和 10.7%。ExecWorld 的平移绝对轨迹误差为 6.97 厘米，旋转绝对轨迹误差为 71.04 度。作者认为主要收益来自功能和执行动态，而几何质量总体与基线相当；因此，这些结果不支持“每个物体形状都更准确”的解释。全基准的编码智能体对照结果来自 Video2World 的既有报告。

作者在 V2W-18 上与 Real2Gym 使用相同骨干模型、评价流程及时间和模型令牌预算限制进行比较。ExecWorld 的综合得分为 76.67，对照为 55.61；任务成功率为 72.2%，对照为 38.9%。困难集优势更明显：综合分数增加 27.57 分，成功率从 25.0% 提高到 66.7%。全子集 PSNR 从 12.54 提高到 16.74 分贝。另用 GPT-6.3 Astra 时，ExecWorld 得分为 84.04，Codex 为 76.99；这属于另一模型设置，不能与前组数字混成统一增益。

作者的消融显示，视觉更像不一定任务做得更好。各变体仍能读取全部原始仿真记录，移除的是将记录整理为可追溯证据的模块。在困难集上，无结构化反馈、仅视觉、视觉加物理、完整反馈的综合得分依次为 45.34、46.10、59.87、70.49；成功率依次为 27.3%、8.3%、41.7%、66.7%。仅视觉反馈改善几何却降低成功率，完整反馈则可能引入约 0.2—1.0 厘米的尺寸偏差来解决卡住等问题。这支持三类反馈协作的价值，但简单集并未随反馈增加而单调改善。

作者提供的充电器案例说明，反馈可以把控制失败定位为世界建模错误：插入后充电器仍高出就位位置 11 毫米，松手即倾倒；智能体发现插脚与插座碰撞代理的开口错位，将开口旋转 90 度后，插脚进入且充电器保持直立。碰撞代理是物理引擎实际用于接触计算的简化形状，不一定等同于显示网格。完整流程平均每实例执行策略 34.7 次、修改策略 10.9 次、修改世界 5.9 次，说明其效果依赖多次测试，而非一次生成。

作者报告，收益伴随更高的模型调用费用。按 API 标价，ExecWorld 每实例在简单集平均花费 16.0 美元、困难集 20.1 美元，Real2Gym 对应为 12.4 和 17.4 美元。ExecWorld 在全部 18 个实例上，世界构建、反馈获取与诊断、任务及策略生成执行的平均费用分别为 6.8、7.4、4.5 美元。反馈诊断约占相对无反馈版本新增费用的一半；这些数字描述 API 开销，不能直接作为包含仿真硬件和运行时间的总成本。

## 适用边界与注意事项

作者的执行问题统计表明，完整反馈仍不能消除所有失败。在 V2W-18 上，8 个出现运动学可行性问题的实例中有 3 个最终未解决，14 个出现动态可行性问题的实例中有 2 个未解决。这里的“解决”仅指保留的世界和策略重新评价后满足相应条件。作者还说明，受重复运行成本限制，主要细粒度比较采用覆盖约束下抽样并人工划分难度的 18 个实例，因此小子集优势仍需要更大规模重复实验检验。

从所提供正文及补充文字看，ExecWorld 更适合被理解为针对任务修正仿真世界的工程框架，而不是从视频唯一恢复真实物理参数的方法。任务条件由智能体编写，成功还可能依赖调整不可见区域的尺寸或碰撞代理，因此仿真内可完成任务，不足以证明恢复了真实结构或能迁移到真实机器人。材料未提供实机迁移验证，也未提供重复运行的统计不确定性；现有文本虽覆盖正文及多项补充内容，仍不能据此声称已独立核验图像或全部公式呈现。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 5 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。
- 第 6 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A4（该引文获审阅确认）：Real-to-Sim offers a scalable alternative by transforming real-world manipulation videos from robot and human demonstrations into realistic, task-relevant simulation worlds for data synthesis and policy development

> A6（该引文获审阅确认）：an agentic framework that transforms embodied manipulation videos into simulation-ready worlds comprising 3D scene assets, robot configurations, manipulation tasks, and policies.

> A2（该引文获审阅确认）：ExecWorld achieves a state-of-the-art V2WScore of 68.14

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A5（该引文获审阅确认）：Assets reconstructed solely from RGB frames and noisy depth may appear valid in isolation yet fail during assembly due to inaccurate relative dimensions, incompatible articulation, or improper friction.

> A5（该引文获审阅确认）：a binary success or failure signal cannot isolate whether an error stems from the modeled world, the executed policy, or both.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A14（该引文获审阅确认）：Leaf nodes describe each individual object in the scene, while non-leaf nodes explicitly encode their spatial configurations and functional dependencies

> A15（该引文获审阅确认）：The harness maintains a list of textual descriptions of these hypotheses, which the agent can access and update throughout the refinement process.

> A15（该引文获审阅确认）：Finally, the object assets and their grounded attributes are assembled into a unified USD scene and loaded into Isaac Sim

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A16（该引文获审阅确认）：These tasks examine visually underconstrained asset properties and interaction capabilities, such as articulation, collision geometry, and center of mass.

> A16（该引文获审阅确认）：It also prohibits the introduction of artificial joints that attach scene objects to the robot, ensuring that grasping relies on simulated physical contact.

> A17（该引文获审阅确认）：generates corresponding robot motion sequences using cuRobo-based inverse kinematics and collision-aware motion planning

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A51（该引文获审阅确认）：Each feedback item identifies the relevant object or robot joint and provides, where applicable, the execution timestep t , measured value, threshold, and assessment outcome, rather than reporting a binary result alone.

> A21（审阅未支持）：During refinement, the agent considers a rollout successful only when

> A19（该引文获审阅确认）：using mask IoU, bounding-box IoU, area ratio, centroid distance, and boundary F1.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A23（该引文获审阅确认）：Each committed world revision is frozen as a new version and re-rendered from all input viewpoints.

> A52（该引文获审阅确认）：the agent is encouraged to revise the world and policies separately to facilitate attribution of changes in subsequent execution outcomes.

> A52（审阅未支持）：If three consecutive revisions yield only marginal improvements in the targeted measurements

> A53（该引文获审阅确认）：It selects a version from the retained revision history based on the recorded feedback and documents any unresolved discrepancies.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A27（该引文获审阅确认）：GPT-6 Astra serves as the backbone model.

> A27（该引文获审阅确认）：a default physics timestep of 4 ms

> A54（该引文获审阅确认）：The resulting subset spans 16 task families across all nine data sources.

> A28（该引文获审阅确认）：We additionally report PSNR and SSIM as supplementary metrics of visual fidelity, without incorporating them into V2WScore.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A24（该引文获审阅确认）：ExecWorld GPT-6 Astra 68.14 100.0 58.8

> A24（该引文获审阅确认）：V2WAgent \[37\] GPT-6 Astra 43.55 93.1 10.7

> A31（该引文获审阅确认）：On geometry metrics, our method achieves quality comparable to that of the baselines.

> A29（该引文获审阅确认）：we also include the results reported by Video2World for its coding-agent baselines

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A24（该引文获审阅确认）：Real2Gym and ExecWorld run under the same time and model token budget limitation.

> A31（该引文获审阅确认）：ExecWorld outperforms Real2Gym in V2WScore \(76.67 vs. 55.61\) and task success \(72.2% vs. 38.9%\).

> A31（该引文获审阅确认）：with PSNR increasing from 12.54 to 16.74 dB.

> A25（该引文获审阅确认）：Codex GPT-6.3 Astra 76.99

> A25（该引文获审阅确认）：ExecWorld GPT-6.3 Astra 84.04

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A33（该引文获审阅确认）：the agent retains full access to the raw numerical records underlying all three feedback dimensions throughout refinement.

> A33（该引文获审阅确认）：visual-only feedback improves geometry, but reduces task success and progress.

> A34（该引文获审阅确认）：These adjustments introduce size deviations of approximately 0.2–1.0 cm.

> A30（该引文获审阅确认）：w/ visual & physics 59.87 100.0 41.7

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A35（该引文获审阅确认）：The charger stopped 11 mm above its seated position and toppled when the gripper released it.

> A35（该引文获审阅确认）：It rotated the pair of openings by 90^\{\\circ\} and retried the insertion.

> A35（该引文获审阅确认）：ExecWorld averages 34.7 policy executions, 10.9 policy revisions, and 5.9 world revisions per instance.

> A48（该引文获审阅确认）：PhysX uses collision proxies rather than visual meshes.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A61（该引文获审阅确认）：ExecWorld costs an average of $16.0 on Easy and $20.1 on Hard, compared with $12.4 and $17.4 for Real2Gym, respectively.

> A61（该引文获审阅确认）：ExecWorld spends $6.8 on world construction, $7.4 on feedback acquisition and diagnosis, and $4.5 on task and policy generation and execution.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A59（该引文获审阅确认）：Kinematic and dynamic feasibility issues remain unresolved in three of eight and two of fourteen instances, respectively.

> A54（该引文获审阅确认）：Due to the computational cost of repeated agentic runs on the full Video2World benchmark, we construct an 18-instance subset, V2W-18.

> A54（该引文获审阅确认）：We randomly sample instances subject to these coverage requirements

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A51（该引文获审阅确认）：The agent formulates task-specific functional conditions

> A49（该引文获审阅确认）：Proxy geometry in occluded or visually underconstrained regions is treated as a modeling hypothesis

> A34（该引文获审阅确认）：the agent uses task-constraint feedback to refine dimensions that are difficult to infer from visual observations alone

</details>

## 资料来源与阅读范围

- [ExecWorld: Sim-Ready World Modeling from Embodied Videos via Task-Execution Feedback](https://arxiv.org/abs/2612.31059v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-fed22e3ac331/original.md)。
