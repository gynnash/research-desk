# The Geometry of Action-Induced Change in World Models

> TEST：运行中间产物，未正式入库。

作者研究视觉世界模型能否保留丰富的环境状态，同时低成本预测大量候选动作的后果。世界模型在这里指根据图像和动作预测未来状态、辅助规划的模型。作者提出局部线性世界模型L2WM：不压缩完整状态，只限制每步更新所占的方向，并让这些方向随状态变化、动作计算并行执行。在四个模拟任务中，作者报告平均规划成功率93.3%、求解耗时59.3毫秒。其结论是在所测条件下，状态容量与即时变化的维数可以分开设计，而非所有环境都适合固定的小更新空间。

## 论文要解决什么问题

作者指出，已有方法的困难是保留状态细节与降低轨迹预测成本之间的取舍。机械臂手部位置相同，完整姿态仍可能不同，关节动作的效果也随之改变，因而不能随意丢掉姿态信息。但规划要模拟数千条轨迹，逐步用稠密网络更新完整状态很昂贵；直接从动作前缀预测终点虽省去中间更新，却失去沿途状态反馈。本文追问的是：能否保留高维状态，仅把当前动作带来的变化限制在随状态调整的少量方向内？

## 方法如何运作

作者先用反事实模拟探测同一状态下不同动作的后果，而非只分析日志中发生的一次转移。在TwoRoom、PushT、Reacher和Cube中，每任务恢复96个状态，每状态施加256个五控制动作块，128个用于拟合基底、128个用于留出评估。冻结的LeWM编码器把图像转为192维潜在状态；后继状态减去初始状态得到响应，再减去跨动作平均值，隔离候选动作之间的差别。“遗漏能量”指投影丢失的响应方差比例，衡量动作后果被压缩后损失多少差异，但不保证动作优劣排序正确。

作者提出的MuLO，即多头低秩算子，把预测拆为读取、混合和写回：近期状态历史生成读取矩阵V与写入矩阵U，V从当前状态读出少量特征，动作编码器生成矩阵D混合这些特征，U把结果写回高维空间，再加到原状态上。预测状态进入下一步历史，读写方向随之重算。这比只限制中心化响应更强，因为平均位移也必须落入同一子空间。作者为此报告：仅用中心化响应拟合的子空间，已捕获超过98%的留出平均位移能量；L2WM学习到的子空间在四任务中均捕获超过91%。

作者把可并行的动作处理从顺序状态更新中拆开：D只依赖动作，因此每轮搜索可批量预计算全部候选序列的混合矩阵，再逐步计算历史相关的U和V。多头结构把读写通道分组，但D仍跨组混合；主配置相对稠密算子减少九倍残差乘加运算。训练时，图像编码器与预测器共同优化最多五步的自回归预测，并用WEMReg正则项防止表征坍缩，即不同观测被编码成近乎相同的状态。模型保留递归反馈，却避免反复顺序编码动作。

## 结果与证据

作者报告，响应在单个状态附近呈低秩，即主要沿少量方向变化，但这些方向会随配置旋转。覆盖95%方差时，四任务的状态维数依次为87、87、73、99，平均局部响应维数仅18.4、5.2、4.5、13.6；跨状态汇总响应后则升至83、71、66、93。在32维预算下，方向不对齐解释共享基底额外损失的94%以上。作者还报告，局部基底优势在均匀随机控制、RGB图像块、DINOv2和Fast-LeWM表征中仍存在，却在未训练的视觉Transformer中消失，因此不能把它理解为与表征方式无关的普遍规律。

作者通过理论构造和受控实验区分局部更新秩与多步表达能力。理论命题表明，两次随状态变化的秩一更新可以产生满秩终点协方差，但不是任意动力学都可如此建模的保证。两个响应平面夹角55度的实验中，共享平面损失10.7%响应能量；五步轨迹能够跨区时，固定初始平面选中最佳序列的比例仅41.6%，起点远到无法跨区后则为100%。用沿途离开初始子空间的“路径遗漏能量”预测自适应收益，平均绝对误差从全局共享代价指标的20.1降至5.6个百分点，说明轨迹实际经过哪里比全局差异更关键。

主实验采用三个训练随机种子、每任务200个配对回合，对照包括PLDM、两种正则化的LeWM、Fast-LeWM和SALT。L2WM使用ViT-Tiny编码器，状态维数192、更新秩32、四个头、三步历史和五步训练跨度。交叉熵方法CEM通过反复采样筛选动作序列，每轮评估300条五块序列，共30轮；执行25个控制后重规划一次，总计50个控制。求解耗时从缓存图像表征开始，不含图像编码和模拟器推进，因而不是完整系统的端到端延迟。

作者报告L2WM平均成功率与速度均优于对照，但不是每任务都最佳。其平均成功率93.3%±0.1%，比LeWM的SIGReg版本高10.0个百分点，比同用WEMReg的版本高7.5个百分点；59.3毫秒平均耗时相对LeWM加速9.66倍，相对Fast-LeWM加速2.43倍。前三个任务由L2WM领先，但Cube上其84.3%低于SALT的89.8%。动作预计算耗时9.2毫秒、五步低秩递归43.0毫秒，对照LeWM顺序Transformer展开559.8毫秒，支持计算拆分是速度收益的重要来源。

作者在超过训练跨度的测试中报告外推优势。每任务使用1,024条互不重叠的50控制步日志轨迹，不重规划地评估预测，L2WM误差增长斜率最低；由于原始潜在均方误差受编码尺度影响，正文还报告了尺度归一化误差对照。十步开环规划中，L2WM平均成功率80.8%±0.6%，高于Fast-LeWM的58.0%和LeWM WEMReg版本的74.2%。这些结果支持所测十步范围的外推能力，不能据此保证任意长时域稳定性。

状态维数消融支持保留状态容量与限制更新秩是不同选择。作者冻结编码器，在嵌套主成分空间中重新拟合预测器并匹配计算量。更新秩均为32时，192维状态比32维状态使PushT成功率提高8.2个百分点、Cube提高5.2个百分点；TwoRoom与Reacher的95%区间跨零，没有可靠差异。在PushT上，把更新秩从8提高至32明显改善成功率，继续到64则收益较小。因此，丰富状态主要在所测接触配置复杂的任务中体现价值，并非四任务都需要同等容量。

固定权重干预支持更新方向自适应有用，但动作排序收益不能只归因于方向。作者保持权重、编码器和搜索样本不变，把更新投影到起始子空间，并保持状态更新长度；自适应成功率93.4%，该对照87.5%，配对增益5.9个百分点，95%区间4.0至7.8，Reacher单项区间则跨零。每任务96个状态、32个目标和224条序列的五步排序中，前五名重合率从49.5%升至54.6%，相对遗憾从13.2%降至9.3%。但另一项不同的干预——保持预测误差方向、统一候选误差长度——使平均重合率优势反转为−2.0个百分点，表明排序改善涉及误差大小和结构。

作者发现，剩余误差主要来自已选子空间内的坐标预测，而非单纯漏选方向。真实历史条件下，子空间内误差占中心化响应误差的71.0%至92.2%，Cube仍有改善方向选择的空间。作者冻结编码器和写入方向，改用参数量匹配、同时读取历史与动作的多层感知机预测坐标。虽然TwoRoom和PushT单步误差下降，五步PushT误差未改善，规划成功率变化仅+1.0和−1.8个百分点，95%区间均跨零。这未显示值得放弃并行动作预计算的规划收益，也说明单步拟合改善不等于多步决策改善。

## 适用边界与注意事项

作者承认，证据仅覆盖四个模拟视觉控制任务，测量的是表征中的响应方差，而非可达状态流形的内在维数；固定更新秩能否应对更复杂环境、所需秩如何增长仍未知。遗漏能量也不是目标导向排序的充分指标：路径遗漏能量与排序收益在三个任务中相关，在Reacher却不相关；TwoRoom联合训练后甚至接近全局方向对齐，稠密全局投影的规划表现略胜自适应模型。因此，本文支持有任务与表征条件的结构设计原则，而不是“低秩自适应总是更好”的普遍结论。

本次材料覆盖已抽取的正文，但未提供正文多次援引的附录，也不代表图形、排版与数学渲染已经核验。因此，上述附录实验只能按正文中的作者报告解读，不能视为对其实现、证明和统计细节的独立复核。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 15 段：未提供可核查的原文引文；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A3（该引文获审阅确认）：This separation lets candidate actions be encoded in parallel without discarding recurrent state updates.

> A8（该引文获审阅确认）：We show that L2WM reaches 93.3% mean planning success at 59.3 ms per solve and 80.8% in ten-step open-loop planning across three seeds,

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A5（该引文获审阅确认）：Discarding pose yields wrong motion predictions, yet once the pose is known, immediate responses to joint rotations span far fewer directions than all possible arm configurations.

> A6（该引文获审阅确认）：We ask whether visual WMs can retain a high-dimensional state while restricting local action-induced updates to a low-dimensional, state-dependent subspace.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A9（该引文获审阅确认）：we restore each simulator to 96 reset states per task and apply 256 diverse five-control action blocks per state, using 128/128 splits for held-out basis evaluation

> A10（该引文获审阅确认）：although retaining variance alone does not guarantee accurate action ranking.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A18（该引文获审阅确认）：Restricting the full residual update is stronger than constraining centered action responses alone because it also confines the mean displacement to the same rank- r subspace.

> A18（该引文获审阅确认）：rank- r subspaces fitted strictly to centered responses already capture over 98% of held-out mean-displacement energy, and learned L2WM subspaces recover over 91% across all four tasks.

> A19（该引文获审阅确认）：The predicted state enters the next history, so the update subspace evolves over time.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A19（该引文获审阅确认）：MuLO precomputes all candidate mixing matrices in one batched pass per CEM iteration and reserves sequential rollouts for the history-conditioned factors

> A24（该引文获审阅确认）：cutting residual multiply-accumulate operations by 9\\times over a dense d\\times d operator

> A23（该引文获审阅确认）：Encoder and predictor are trained jointly against encoded targets with WEMReg

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A13（该引文获审阅确认）：r\_\{95\} counts the directions capturing 95% of variance, with local values averaged over states.

> A13（该引文获审阅确认）：At rank r=32 , Figure 2\(b\) shows that directional misalignment explains over 94% of the sharing cost,

> A13（该引文获审阅确认）：this local advantage persists under uniform random controls and across RGB patches, DINOv2 \(Oquab et al., 2024\), and Fast-LeWM \(Gao and Xu, 2026\), whereas it vanishes for an untrained vision transformer \(ViT\).

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A22（该引文获审阅确认）：two applications of a smooth state-dependent residual operator of rank at most one can yield endpoint covariance I\_\{d\}/d

> A15（该引文获审阅确认）：holding the initial plane fixed selects the best sequence in only 41.6% of cases, whereas moving starts beyond the five-step reachable distance restores top-1 agreement to 100% at the same global sharing cost.

> A16（该引文获审阅确认）：cuts mean absolute error from 20.1 to 5.6 percentage points \(pp\) relative to global sharing cost.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A24（该引文获审阅确认）：averaging across three training seeds over 200 paired episodes per task

> A24（该引文获审阅确认）：evaluating 300 five-block sequences across 30 iterations before executing 25 controls and replanning once for 50 controls total.

> A24（该引文获审阅确认）：Solve latency times the search from cached embeddings, excluding image encoding and simulator stepping,

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A26（该引文获审阅确认）：L2WM still surpasses LeWMWEMReg by 7.5 pp and Fast-LeWM by 7.9 pp while running 9.66\\times faster than LeWM and 2.43\\times faster than Fast-LeWM.

> A26（该引文获审阅确认）：L2WM precomputes candidate action mixers in 9.2 ms in parallel and spends 43.0 ms on five recurrent low-rank steps, compared with 559.8 ms of sequential transformer rollouts in LeWM.

> A27（该引文获审阅确认）：SALT leads overall on Cube while L2WM leads all baselines on TwoRoom, PushT \(Chi et al., 2023\), and Reacher

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A28（该引文获审阅确认）：On 1,024 disjoint 50-step logged trajectories per task,

> A28（该引文获审阅确认）：Because raw MSE reflects encoder scale, Table 10 in Appendix B confirms that L2WM also maintains lower scale-normalized ten-step error than LeWM across all tasks.

> A28（该引文获审阅确认）：L2WM reaching 80.8% mean success across three seeds, surpassing every baseline on average and widening its margin to 22.8 pp over Fast-LeWM and 6.6 pp over LeWMWEMReg.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A29（该引文获审阅确认）：On PushT at d=192 , raising r from 8 to 32 lifts success substantially with smaller returns at r=64

> A29（该引文获审阅确认）：At matched computation and r=32 , Figure 7\(b\) shows d=192 improving PushT by 8.2 pp and Cube by 5.2 pp over d=32 , whereas TwoRoom and Reacher show no reliable difference with 95% intervals spanning zero.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A31（该引文获审阅确认）：Adapting the update directions raises mean planning success in Table 4 by 5.9 pp over the length-matched start-fixed control

> A32（该引文获审阅确认）：Ranking 224 sequences against 32 held-out goals at 96 states per task under identical weights with and without length-matched start-fixed projection.

> A33（该引文获审阅确认）：Equalizing candidate error lengths at fixed error directions reverses the mean top-5 advantage to -2.0 pp in Appendix F.3, showing adaptation improves ranking through both error magnitude and structure.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A34（该引文获审阅确认）：Under true history, 71.0% to 92.2% of centered error lies inside the learned subspace

> A35（该引文获审阅确认）：the joint MLP cuts one-step centered error substantially on both TwoRoom and PushT, yet fails to improve five-step PushT error and yields negligible planning changes of +1.0 pp on TwoRoom and -1.8 pp on PushT with 95% intervals spanning zero.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A39（该引文获审阅确认）：Our geometric study covers four simulated visual control benchmarks and measures response variance rather than intrinsic reachable manifold dimension.

> A39（该引文获审阅确认）：a fixed rank budget may limit capacity in environments with more complex local dynamics, leaving how required update rank scales with environment complexity open.

> A33（该引文获审阅确认）：but not on Reacher at \\rho=-0.15 .

> A31（该引文获审阅确认）：On TwoRoom, dense global projection slightly edges out L2WM

</details>

<details>
<summary>查看第 15 段原文依据</summary>

> 未提供可核查的候选引文。

</details>

## 资料来源与阅读范围

- [The Geometry of Action-Induced Change in World Models](https://arxiv.org/abs/2612.39633v1)：已阅读完整抽取正文，未独立复现实验。
