---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261224-2231-51605248584
title: 'Rethinking World Models: Turning Intermediate Results into Premises'
source_url: https://arxiv.org/abs/2612.35533v1
source_id: paper-a4652836-e859-48e1-8b4d-8c597198538a
collection_original: collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-24T15:30:19.119798+00:00'
---

# Rethinking World Models: Turning Intermediate Results into Premises

作者研究的不是如何让世界模型生成更逼真的画面，而是如何组织预测过程中的计算。世界模型通过学习环境如何变化，为行动规划提供内部预测；本文提出让网络生成、评估、压缩和复用“中间命题”，即供后续计算使用的连续表示。作者报告，一个约180万参数、训练一轮的实现，在四项视觉控制任务的新任务集上取得82.00%的平均成功率，比LeWM高16.25个百分点。不过，这一平均优势并不覆盖每项任务，证据也主要限于本文的视觉控制设置。

## 论文要解决什么问题

作者要解决的困难是：固定深度和宽度的网络，一次前向计算未必足以整理复杂预测所需的信息；但仅增加重复计算，也没有回答中间结果是否有用、应该保留多少。视觉动力学数据通常只有观测、动作和后续状态，没有适合网络的中间推导标签。因此，本文的核心问题是：在参数共享、记忆有限的条件下，网络能否自行产生有用的中间表示，并从后续预测效果中学会取舍，而不依赖人工标注其内容。

## 方法如何运作

作者先提出一个理想状态机，把推理拆成读取、生成、比较和压缩四种操作。读取器从现有条件中组织相关信息，生成器产出新命题和当前答案，比较器考察加入新命题后是否改善后续推断，压缩器则把已有信息整理成更紧凑的表示。新结果由此成为下一轮的前提。这里的“命题”不必是文字或可解释的物理规律，也可以是人无法直接读懂的网络表示；这一区别避免了把模型的连续向量误当成人类逻辑陈述。

视觉实现从离线观测和动作序列学习，不使用奖励、任务目标或位置、速度等物理状态标签。编码器把图像和动作变成潜在表示，即供网络计算的特征，并保留图像特征的空间布局。每条命题同时携带当前状态、动作和网络自行生成的内容，便于复用时知道它产生于什么条件。预测前，模型先根据相邻历史观测、动作和实际变化生成观测命题，按时间顺序写入记忆。

作者明确区分“同一步内反复修改预测”和“跨环境步保存记忆”。在一个环境步内，写入器读取当前状态、动作、记忆和上一轮反馈，生成中间内容；世界生成器据此预测状态变化，再把候选变化和中间内容反馈给下一轮。各轮共享参数，当前状态、动作和跨步记忆保持不变，最后才提交一次状态预测。跨步更新时，压缩器先读取全部记忆组，再由各组的保留门和写入门决定保留旧内容、采用压缩内容和加入新命题的强度；训练还通过变化历史长度和校准记忆幅度减轻累积漂移。

命题价值通过受控的后续预测比较来学习，而不是直接判断向量内容对不对。作者在同一预测状态处分出“保留旧记忆”和“写入新记忆”两条分支，给它们相同的后续动作，以同一真实未来衡量误差；写入后误差更低，就说明该更新在此上下文中有价值。训练还逐一增减各个门的强度，让门网络模仿效果更好的调整方向。总目标结合未来预测、遮蔽中间状态重建、更新收益和门控模仿；比较器本身没有可训练参数，推理时也不需要访问真实未来。

训练完成后，作者冻结模型，在潜在空间中搜索行动，而不另训策略网络。交叉熵搜索反复采样动作序列，用世界模型预测终点，保留与目标图像特征最接近的候选来更新采样分布。所有候选从相同状态和记忆出发，但各自维护后续命题。随后采用模型预测控制：执行一段动作，重新观察环境，把实际变化写入记忆，再规划下一段。这样，中间命题既参与未来模拟，也随真实反馈更新。

## 结果与证据

作者在Push-T推物体、Two-Room导航、Reacher机械臂控制和Cube物体操作上评估闭环成功率，每个环境另生成100个新任务，并让模型按相同任务配对比较。对照包括LeWM、PLDM、三种目标条件控制方法和随机动作。主实验允许多帧历史，因此不能直接套用基线原论文的分数：例如LeWM在原始Reacher任务上达到100%，而其已发表分数为86%。四环境均值等权计算，缺少某项结果的方法不计算完整均值；GCBC在Two-Room还使用了本体感知信息。

独立训练的结果支持“较小模型可以取得更高平均泛化成功率”，但不支持逐任务全面领先。作者按官方Push-T权重计数，状态机约180万参数，约为LeWM的十分之一；训练一轮后，新任务上的Push-T、Two-Room、Reacher和Cube成功率依次为69%、84%、93%和82%，LeWM则为77%、48%、97%和41%。收益主要来自导航和Cube操作，而Push-T与Reacher较低。状态机平均82.00%，PLDM为58.00%；训练两轮后均值仅升至82.50%，也并非所有任务都继续改善。

共享表示实验进一步检验收益是否来自预测器，而不只是图像编码更好。作者保留并冻结LeWM的视觉编码器、动作编码器和投影头，以参数匹配的状态机替换动力学预测器；新预测器从另行预训练的状态机初始化，只用下一状态均方误差微调。配对Push-T评估中，第三轮微调的新任务成功率达到88%，高于LeWM的76%；提前30个物理步的潜在预测均方误差从0.11071降至0.07942，下降28.3%。但第一轮成功率只有70%，后续也有波动，因此这是检查点峰值，而非持续单调提升。

消融结果表明，递归和反馈对这组Push-T实验尤其重要。作者每次移除一种机制并从头训练，在同一设备和协议下比较：完整模型新任务成功率为73%，去掉内部递归降至55%，去掉记忆降至64%，去掉压缩器降至67%，去掉比较器降至69%；保留轮数但不给下一轮候选预测，成功率降至60%。在36个要求物体至少移动90像素的长距离任务上，去掉递归使成功率从69.44%降至47.22%。这些结果支持组件在该设置中的贡献，但不能直接推广为所有任务上的固定收益。

直接干预比单看表示变化更有力地说明模型确实使用了中间内容。作者报告，递归过程中候选预测平均误差下降21.8%，83%的预测位置最终优于首轮；固定权重和轮数后，强制各轮使用首轮命题，成功率从69%降至40%，跨样本打乱命题则降至9%。即使回放完全相同的动作，打乱后的均方误差仍为完整模型的3.56倍。价值监督也使有益更新比例从58.0%升至67.5%，但写入强度与收益的Spearman相关系数仅从0.001升至0.157，说明评估能力仍有限。这组干预与前述消融使用不同基线分数，不宜混算。

## 适用边界与注意事项

作者承认，这仍是视觉世界建模中的初步验证。训练数据缺乏多样性时，网络可能直接学习输入到输出的映射，没有动力发展递归过程；出现这种能力所需的最小模型规模，以及增加轮数能否持续改善小模型，都尚不清楚。当前内部深度固定，不能按问题难度决定何时停止；更长期的命题价值、多模态表示共享、跨任务迁移，以及参数量、数据量、记忆容量和递归深度之间的关系，均留待验证。

综合来看，本文更有力地支持“复用中间表示可以改善特定预测器”，尚不能证明它获得了通用推理能力，或在相同计算预算下更高效。共享参数减少参数量，却不等于减少重复推断和规划的运行成本。结果还对设备敏感：同一批Push-T新任务上，换用另一款GPU后，状态机与LeWM的优劣顺序反转；作者关于候选动作分布差异的解释仍是猜测。本次材料虽覆盖抽取正文，但不包含附录，也未独立核验图像、公式呈现、完整数据规模和规划预算，因此不能视为独立复现。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A5（该引文获审阅确认）：The machine generates, evaluates, compresses, and reuses intermediate propositions.

> A5（该引文获审阅确认）：With approximately 1.8M parameters and one epoch of training, it achieves a mean success rate of 82.00% across four generalization sets, 16.25 percentage points above LeWM’s 65.75%.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：For a complex prediction, one pass may be insufficient to organize and use the information at hand.

> A13（该引文获审阅确认）：We usually have no record of what a neural network should derive along the way.

> A5（该引文获审阅确认）：We propose to supervise their value through the improvement they bring to a later prediction.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A10（该引文获审阅确认）：At each iteration, the machine reads the available conditions, generates a new proposition, and updates the conditions according to the comparator’s evaluation.

> A11（该引文获审阅确认）：The compressor turns one or more existing propositions into a more compact representation.

> A11（该引文获审阅确认）：A proposition can be an intermediate conclusion in natural language, a mathematical expression, or a representation or regularity learned by the network that a human cannot interpret directly.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A15（该引文获审阅确认）：Learning is entirely offline and reward-free.

> A15（该引文获审阅确认）：Training requires neither the task goal nor physical states such as positions, velocities, or joint angles.

> A16（该引文获审阅确认）：For each consecutive pair of observed states, it uses the state representation, action, and observed change to generate an observation proposition. It writes these propositions in chronological order.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A17（该引文获审阅确认）：Throughout these rounds, Z\_\{t\} , U\_\{t\} , and M\_\{t\} remain fixed. All rounds share the same parameters.

> A18（该引文获审阅确认）：One update thus retains, compresses, and writes information.

> A19（该引文获审阅确认）：We calibrate the root mean square \(RMS\) magnitude of long-history memory against that of short-history memory to reduce numerical drift.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A21（该引文获审阅确认）：Both branches start from the same predicted world and receive the same subsequent actions. We measure L\_\{\\mathrm\{hold\}\} and L\_\{\\mathrm\{write\}\} against the same observed future.

> A22（该引文获审阅确认）：The comparator has no trainable parameters of its own.

> A22（该引文获审阅确认）：At inference, the machine updates memory using only currently available information.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A23（该引文获审阅确认）：Each iteration samples sequences from the current distribution, evaluates them with the world model, and updates the distribution using the lowest-cost candidates.

> A23（该引文获审阅确认）：After executing a sequence of actions, the machine observes the environment again, writes the observed changes to memory, and replans. This requires no additional policy or value network.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A26（该引文获审阅确认）：To evaluate generalization we independently generate 100 new tasks per environment and pair models by task.

> A26（该引文获审阅确认）：Our main experiments allow multiple frames of history so that models can use their respective history mechanisms.

> A26（该引文获审阅确认）：GCBC uses proprioception on Two-Room.

> A27（该引文获审阅确认）：Means weight the environments equally and require all four results.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A28（该引文获审阅确认）：It has approximately 1.8M parameters, about one tenth as many as LeWM by our count of the official Push-T weights \(Appendix H.6\).

> A27（该引文获审阅确认）：SM E1 69 84 93 82 82.00

> A28（该引文获审阅确认）：The mean reaches 82.50% after two epochs.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A24（该引文获审阅确认）：We initialize the predictor from a separately pretrained state machine of matching size.

> A24（该引文获审阅确认）：During fine-tuning we freeze every module taken from the official model and update only the new predictor.

> A29（该引文获审阅确认）：With the visual encoder, action encoder, and projection heads fixed, the state machine reaches 88% generalization success at the third fine-tuning epoch, 12 percentage points above LeWM. Its error 30 physical steps ahead falls by 28.3%.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A30（该引文获审阅确认）：To measure the contribution of each component, we remove or change one mechanism at a time and train each variant from scratch on Push-T.

> A30（该引文获审阅确认）：Long denotes the 36 generalization tasks that require at least 90 pixels of block displacement.

> A30（该引文获审阅确认）：Removing internal recursion costs 18 percentage points overall and 22.22 points on long-range tasks. Keeping all rounds but withholding the candidate prediction from the next round still costs 13 points overall.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A31（该引文获审阅确认）：Mean candidate prediction error drops by 21.8%, and the final prediction improves on the first at 83% of prediction positions.

> A31（该引文获审阅确认）：When all rounds use the first round’s proposition content, success falls from 69% to 40%. Exchanging content between samples reduces success to 9%.

> A32（该引文获审阅确认）：With comparator supervision, the fraction of updates that improve the next prediction rises from 58.0% to 67.5%. The Spearman correlation between write strength and measured benefit rises from 0.001 to 0.157.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A33（该引文获审阅确认）：When tasks and their solutions vary little, a network may learn a direct mapping and have little incentive to develop a more involved recursive procedure.

> A33（该引文获审阅确认）：Second, we do not yet know the minimum model size at which networks develop the ability to generate propositions and reason recursively.

> A33（该引文获审阅确认）：Third, the model uses a fixed internal depth.

> A34（该引文获审阅确认）：Finally, we plan to scale up the state machine and study how parameter count, data volume, proposition space capacity, and recursive depth interact.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A9（该引文获审阅确认）：Weight sharing lets additional rounds extend the depth of the computation.

> A28（该引文获审阅确认）：On the same new tasks, E1 and LeWM achieve 69% and 77% on an RTX 4090 D. On an RTX 5060 Laptop GPU, the ordering reverses to 76% and 71%.

> A28（该引文获审阅确认）：We suspect that small differences in the distribution of candidate actions during CEM search contribute to this reversal \(Appendix J.3\).

</details>

## 资料来源与阅读范围

- [Rethinking World Models: Turning Intermediate Results into Premises](https://arxiv.org/abs/2612.35533v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261224-2231-51605248584/items/arxiv-92862c9a1a0d/original.md)。
