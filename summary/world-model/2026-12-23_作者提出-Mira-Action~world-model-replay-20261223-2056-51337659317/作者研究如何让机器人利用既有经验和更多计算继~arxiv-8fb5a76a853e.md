---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-2056-51337659317
title: 'Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied
  Intelligence'
source_url: https://arxiv.org/abs/2612.34257v1
source_id: paper-765484d2-17b4-4242-b65b-507900027ac4
collection_original: collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-8fb5a76a853e/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:59:47.956228+00:00'
---

# Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied Intelligence

作者研究如何让机器人利用既有经验和更多计算继续提升能力，而不只是模仿示范动作。技术报告提出三层方案：Rehearsal负责分布式训练调度；Saros作为世界模型，根据动作预测未来画面和机器人状态；RIMPO利用任务评分细则，从短段想象执行中优化视觉—语言—动作策略，即根据图像和指令输出动作的模型。作者报告，在三种机器人、200项真实操作任务上，平均成功率从62.3%升至87.4%。这一结论来自离线数据训练和特定任务评测，并不意味着模型能够可靠模拟任意环境。

## 论文要解决什么问题

作者要解决的是反馈质量、预测误差和训练成本之间的矛盾。模仿学习只能追随示范，示范本身可能不够好，执行误差还会逐步累积；真实机器人在线强化学习又需要设备、人力复位和故障恢复。世界模型可以从历史状态尝试其他动作，但完整想象轨迹容易积累预测错误，短轨迹则可能尚未完成任务，无法得到成功奖励。若借助价值模型估计剩余收益，又会引入估值误差。因此，报告的核心问题是：能否只评估短段执行中的有效进展，同时把这种学习高效扩展到大规模计算？

## 方法如何运作

作者把Rehearsal设计为反复交替的“生成经验—优化策略”闭环。从记录中的观察和任务指令出发，策略输出一段动作，世界模型生成后续多视角画面及机器人状态，再把这些预测作为下一次策略决策的输入；奖励模型评分后，轨迹进入策略训练。策略、世界模型、奖励模型和学习算法分别封装，通过统一轨迹格式交换数据，机器人模块规定观察、状态和动作约定。训练后的策略权重再同步到生成端，因此系统不是一次性制作固定合成数据集，而是随策略更新持续生成新经验。

作者让Saros在预训练视频模型Wan2.2-TI2V-5B上增加动作和机器人类型条件。动作使用末端执行器相对运动、夹爪指令以及底座和躯干速度，表示实际下达的命令，而不是事后观察到的位移，以便学习命令与执行效果的差别。全局注意力读取整段动作，局部调制明确动作与画面变化的时间对应。各摄像头画面独立编码后联合处理，通过各自的视角描述区分相机；机器人状态作为与视频时间对齐的额外标记共同预测。这样，下一轮策略可以同时读取视觉和状态，而不只读取生成视频。

作者用5,000小时异构机器人交互数据继续预训练Saros，再用目标机器人数据微调；这与后续扩展实验使用的2,000小时内部数据不是同一个规模概念。训练数据包含仿真和真实操作，重点保留接触、抓取及其直接结果，删除动作视频错位、模糊和无法从输入解释的人为干预片段。训练时改变分辨率、历史长度、预测长度和视角数量，并按标记预算打包样本。模型能够一次预测可变长度未来，但同一样本内各视角仍须同步且分辨率相同，灵活输入不等于没有格式约束。

作者用任务评分细则替代单一成功奖励，使“抓空”和“抓起后掉落”获得不同反馈。细则分别评价任务进展与执行质量，例如是否有效抬起物体、对齐是否准确、运动是否稳定，并明确每项标准何时适用。生成代理查看成功和失败轨迹后拟定细则，经验证代理及人工审核，每项任务固定使用一套。评分模型读取短段多视角画面，对适用项目打分并加权平均；不适用项目不计入分母，而本应执行却遗漏的操作不能因此免评。这使尚未完成子任务的片段也能提供训练信号。

作者提出的RIMPO把计算集中到关键决策，并直接优化短分支的评分。训练前由代理筛选、人工复核抓取、放置和插入等关键帧，形成固定起点集合；策略从这些真实记录状态生成短段替代执行，以限制连续预测误差。每条分支整体评分作为收益，训练一个价值评估器预测起点对应的分支收益，再用实际评分减去预测值形成优势，供近端策略优化算法PPO更新。这里“不做价值自举”不是不用价值网络，而是不在分支终点估计并接续尚未发生的长期收益；同一分支的动作块共享优势。

## 结果与证据

作者报告，系统加速主要来自并行推进多条轨迹和减少视频传输，而不只是更换推理引擎。Rehearsal通过SGLang服务世界模型和奖励模型，将不同进度轨迹的请求动态合批；生成帧留在本节点供策略和奖励模型读取，只把优化所需输入传给训练端。从4张扩展到256张GPU时，轨迹生成吞吐的扩展效率为94.2%；相对RLinf，端到端训练加速2.30倍。前者是相对理想线性增长的效率，后者是特定对照下的训练速度，不应解读为机器人任务成功率的提升。

作者报告，Saros在已适配机器人上的预测指标优于同数据后训练的Cosmos3-Edge和GigaWorld-1 Pro。评测使用RoboCasa、RoboDojo的留出轨迹及每种真实机器人50条留出轨迹，比较图像信噪比PSNR、结构相似度SSIM、感知距离LPIPS和状态归一化均方根误差nRMSE。Saros的仿真结果依次为26.99、0.8576、0.0790、0.0383，真实结果为25.74、0.8081、0.1242、0.1523；前两项越高越好，后两项越低越好。这支持其对记录动作的预测保真度优势，但尚不能单独证明它能正确评价所有替代动作。

作者还检验了新机器人适配，但没有把它表述为零样本迁移。Saros先适配未参与继续预训练的AgiBot G1，再在EWMBench的七项任务、21个留出回合上评估，综合得分5.74，略高于EnerVerse-AC的5.67，动力学一致性较强。比较条件并不完全一致：EnerVerse-AC读取同一末端轨迹的渲染投影，部分其他模型分数来自既有研究，通用视频模型只读取指令和初始观察。因此，这项结果支持有限样本下的适配能力，而不是严格同输入条件下的普遍排名。

作者用统一学习算法检验世界模型是否真正帮助策略，而不仅比较视频质量。从同一基础策略出发，各世界模型均配合VLA-MBPO训练100次更新，在2,500个RoboCasa回合上评测。成功率从基础策略的39.44%，分别升至Cosmos3-Edge的50.72%、GigaWorld-1 Pro的54.08%和Saros的56.96%。重要反例是：Cosmos的记录轨迹预测指标全部优于GigaWorld，下游成功率却更低。作者据此指出，记录动作的预测质量不能完全代表世界模型对不断变化的策略所提出动作的预测能力。

作者报告，奖励评分和完整任务评测都出现改善，但两者属于不同证据。微调后的奖励模型在仿真、真实片段上的逐项评分准确率为91.8%和96.7%，高于未微调Qwen3.8-27B的76.3%和81.2%。策略评测中，各方法从相同监督微调策略出发；离线数据为RoboCasa的2,500条轨迹和RoboDojo的4,200条轨迹，每项任务按三个随机种子各评测50回合。RIMPO的整体成功率分别为59.7%和14.1%，高于初始策略的39.4%和9.3%，也高于VLA-MBPO的57.0%和11.5%。不过RoboDojo绝对成功率仍低，说明从部分进展学习有效并不等于困难任务已解决。

作者最主要的扩展证据来自2,000小时真实机器人经验，包含专家和非专家轨迹，覆盖三种机器人与200项泛化、长时序和精细操作任务。研究按每项任务轨迹的10%、25%、50%、75%、100%构建嵌套子集；每个规模分别微调世界模型、用专家示范训练初始策略，再从同一子集的专家及非专家轨迹启动RIMPO训练。每种策略每项任务评测10次。作者报告，随着数据增加，模仿学习收益趋缓，而后训练继续提升，全量数据时差距达25.1个百分点。由于世界模型、示范量和分支起点随数据同时改变，这支持整套流程的数据扩展收益，不能单独归因于某个模块。

## 适用边界与注意事项

从所给正文看，结论边界仍在离线经验附近的机器人操作，而不是开放世界中的通用可靠性。作者明确承认，记录轨迹的预测指标不足以衡量替代动作的价值；短分支只是限制误差累积，并未证明消除分布偏移或策略利用模型漏洞。正文也未给出关键帧选择、评分细则、预测长度等因素的独立消融，无法拆分各自贡献；评分和起点筛选仍依赖人工审核。所给材料包含正文及表格文本，但没有附录和可核验图像，若干训练预算、置信区间和失败分布仍不清楚。因此，更稳妥的判断是该报告展示了可扩展流程及其任务内收益，而非已经确立普遍的机器人能力扩展规律。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 10 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：To support effective policy learning within Rehearsal, we develop Saros, a unified action-conditioned world model trained on 5,000 hours of heterogeneous robot experience, and RIMPO, a rubric-guided policy optimization algorithm.

> A3（该引文获审阅确认）：RIMPO leverages 2,000 hours of robot experience to improve average task success from 62.3% to 87.4% across 200 real-world manipulation tasks and 3 embodiments.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：The behavior being imitated is itself often sub-optimal, placing a practical ceiling on the performance achievable through imitation alone

> A31（该引文获审阅确认）：Short-horizon branched rollouts limit this accumulation, but may rely on value bootstrapping to estimate returns beyond the rollout horizon

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A10（该引文获审阅确认）：These trajectories are scored by the reward model and used to optimize the policy, which then interacts with the world model to generate the next round of imagined experience.

> A11（该引文获审阅确认）：A common trajectory representation standardizes the data exchanged among these modules during rollout generation, reward assignment, and policy optimization.

> A14（该引文获审阅确认）：updated policy weights are synchronized for subsequent rollouts.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A16（该引文获审阅确认）：These chunk-level offsets encode commanded motion rather than displacements reconstructed from observed states

> A17（该引文获审阅确认）：The global pathway reuses the pretrained cross-attention layers, allowing each video and state token to attend to the full command sequence of the clip.

> A18（该引文获审阅确认）：Robot states join this sequence as additional tokens aligned with the video timeline, allowing information to be exchanged between state and visual tokens during prediction.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A22（该引文获审阅确认）：The continued pretraining \(CPT\) mixture comprises 5,000 hours of robotic interaction

> A24（该引文获审阅确认）：We then fine-tune the resulting checkpoint on downstream robot data

> A20（该引文获审阅确认）：Within each sample, all views share the same resolution, remain temporally synchronized, and are conditioned on the same action sequence.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A29（该引文获审阅确认）：The resulting rubrics undergo review by both a validation agent and human reviewers before use.

> A29（该引文获审阅确认）：retain one fixed rubric per task across rollout contexts and branches

> A30（该引文获审阅确认）：Inapplicable criteria are excluded from both the weighted score and its normalization, rather than treated as failures

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A33（该引文获审阅确认）：Prior to training, we combine agent-based screening with human review to select a fixed set of decision-centric keyframes from offline trajectories for rollout initialization.

> A34（该引文获审阅确认）：We use the resulting rubric score R\_\{\\sigma\}=r\_\{\\phi\}\(\\sigma,q\) \(Eq. 2\) as the branch return, without value bootstrapping at the endpoint.

> A34（该引文获审阅确认）：We train a critic V\_\{\\psi\} to predict R\_\{\\sigma\}

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A13（该引文获审阅确认）：Rehearsal advances multiple trajectories concurrently and dynamically batches their pending requests to each model.

> A14（该引文获审阅确认）：retaining 94.2\\% rollout throughput scaling efficiency when scaling from 4 to 256 GPUs

> A14（该引文获审阅确认）：Improvements in these stages contribute to a 2.30\\times end-to-end speedup

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A38（该引文获审阅确认）：Saros outperforms the other evaluated world models on all four metrics in both simulation and real-world evaluations

> A38（该引文获审阅确认）：26.99 0.8576 0.0790 0.0383

> A38（该引文获审阅确认）：25.74 0.8081 0.1242 0.1523

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A39（审阅未支持）：The evaluation uses 21 held-out episodes spanning seven tasks

> A39（该引文获审阅确认）：Scores for the remaining models are taken from prior work

> A40（该引文获审阅确认）：5.67 Saros \(Ours\)

> A40（该引文获审阅确认）：0.9365 5.74

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A42（该引文获审阅确认）：we train for 100 updates using imagined rollouts generated by each world model

> A42（该引文获审阅确认）：39.44 VLA-MBPO Cosmos3-Edge 50.72 GigaWorld-1 Pro 54.08 Saros 56.96

> A42（该引文获审阅确认）：Despite outperforming GigaWorld-1 Pro across all prediction metrics, Cosmos3-Edge yields a smaller improvement in task success.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A43（该引文获审阅确认）：76.3 81.2 Ours 91.8 96.7

> A36（该引文获审阅确认）：We run 50 episodes per task for each of three seeds

> A44（该引文获审阅确认）：RIMPO \(Ours\) 74.0 51.7 59.7 20.5 13.3 8.8 23.2 / 14.1

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A46（该引文获审阅确认）：construct nested subsets containing 10%, 25%, 50%, 75%, and 100% of the trajectories from each task

> A46（该引文获审阅确认）：with 10 trials per task under matched evaluation conditions.

> A47（该引文获审阅确认）：reaching 25.1 percentage points in average task success with the full dataset.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A42（该引文获审阅确认）：prediction fidelity on recorded trajectories alone may not fully capture the utility of a world model for policy learning

> A32（该引文获审阅确认）：We truncate each rollout to a short horizon to limit error accumulation across successive model-generated transitions.

> A29（该引文获审阅确认）：The resulting rubrics undergo review by both a validation agent and human reviewers before use.

</details>

## 资料来源与阅读范围

- [Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied Intelligence](https://arxiv.org/abs/2612.34257v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-2056-51337659317/items/arxiv-8fb5a76a853e/original.md)。
