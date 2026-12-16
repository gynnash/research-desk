---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: 'Pok\''eWorld: Training Video World Models for an Hours-Long Role-Playing Game'
source_url: https://arxiv.org/abs/2612.07628v1
source_id: paper-4cec4eee-448b-464f-a06d-aa9126edcfcd
collection_original: collection/world-model/world-model-20261207-0900/items/arxiv-92d3844d93e7/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:22:18.636238+00:00'
---

# Pok\'eWorld: Training Video World Models for an Hours-Long Role-Playing Game

研究场景限定为《Pokémon Emerald》从新游戏到首枚道馆徽章的流程，平均游玩时长为2.25小时，包含16个由剧情进度触发的故事场景。

> 原文证据（A14）：We study Pokémon Emerald from the beginning of the game to the first gym badge, as in the speedrunning track of the PokéAgent Challenge \[26\], averaging 2.25 hours of play with sixteen story scenes, scripted events triggered by story progress \(Appendix A\).

专用数据集包含带程序状态标注的完整流程：训练使用61次脚本玩家流程和12次人类流程，共885万个tick；另留出9次流程用于评估，每种初始伙伴各3次。

> 原文证据（A14）：A second specialized dataset contains complete playthroughs annotated with program state: 61 scripted and 12 human playthroughs for training \(8.85M ticks\), plus nine playthroughs held out for evaluation, three per partner.

PokéLogic把记忆评估定义为正确性而非视觉上的合理性：每项测试具有由游戏程序状态确定的正确结果，其条件可能来自数分钟至数小时前的游戏过程。

> 原文证据（A10）：In contrast, PokéLogic tests memory for correctness rather than plausibility. Each test has one right outcome, given by the game’s program state, that depends on play from minutes to hours earlier.

评估先用测试起点之前的全部录制画面和输入建立模型记忆，再生成闭环续接；因此它不是从空状态开始，也不是完全自主生成整段数小时流程的评估。

> 原文证据（A15）：The model builds memory from all recorded frames x and inputs before t\_\{0\} , potentially hours of play, then generates a closed-loop rollout:

> 原文证据（A41）：We study one game, from its start to the first gym badge, and initialize each test from recorded history.

持久性测试分别要求：遮挡结束后回到完全相同的地图和格子、伙伴再次出现时保持最初选择的身份，以及已完成事件在重访时不再触发。

> 原文证据（A17）：Place requires generating the player on the exact map and tile after a battle, menu UI or screen fade, where the location is hidden for a certain period. Partner requires generating the correct identity of the partner Pokémon, chosen at an early stage, when it reappears. No replay requires remembering that a certain event is completed, so that it remains inactive when its location is revisited.

History指标使用不同历史、相同触发前画面和相同后续输入的配对测试；只有两条生成续接都更接近各自历史对应的录制结果，而非另一条历史的结果，整对才算通过。测试还剔除能仅靠画面区分的配对。

> 原文证据（A18）：Each history pair consists of two independent sequences with different pasts, but the same screen just before the trigger and identical subsequent inputs, leading to different outcomes. A pair passes only when each generated continuation is closer to the recorded outcome of its own history than to that of the other history. We keep only the pairs that are not distinguishable from screens alone, testing whether the model actually recalls the fact.

作者报告，继续采用标准训练可以改善控制和事件时机，却不能同样改善长历史记忆：GDN-2的有效按键及时响应率从37%升至97%，事件及时启动率从11%升至71%；但Place仅从18%升至51%，Partner仍为31%，接近33%的随机水平，History仍低于1%。

> 原文证据（A21）：For GDN-2, effective presses on time rise from 37% to 97% and events on time from 11% to 71%. Memory does not improve in the same way: Place rises only from 18% to 51%, Partner stays at chance \(31% against 33%\), and History stays below 1% \(results by gap length in Tab. S12\).

作者将标准训练的一个问题归因于片段起始状态为空：每段最长102秒，如果伙伴上次出现早于片段起点，片段内就没有确定伙伴身份所需的信息。

> 原文证据（A23）：Each clip spans at most 102 s and starts with an empty state. If the partner last appeared before the clip begins, the model must predict its reappearances without knowing which Pokémon was chosen.

作者指出，真正需要记忆的监督非常稀疏：仅0.2%的训练tick重新显露已隐藏超过0.5秒的内容。在其训练后模型的诊断中，把历史从1秒增加到26秒，在这些tick上约降低30%的损失，而在均匀采样tick上仅降低5%。

> 原文证据（A24）：Only 0.2% of training ticks reveal content hidden for more than 0.5 s, such as the partner entering battle or the overworld returning after a menu. For our trained models, giving 26 s of history instead of one second in this diagnosis reduces loss by about 30% at these ticks, but only 5% over evenly sampled ticks \(Tab. S7\).

作者认为，录制帧作为上下文还造成了事件启动的学习捷径：事件一旦出现在画面中，后续预测只需延续可见过程，只有第一帧需要根据历史判断是否启动，因此启动决策得到的训练信号很少。

> 原文证据（A25）：Under diffusion forcing, the model predicts each frame from the preceding recorded frames. Once a story scene starts in the recording, those frames already show it, such as a character walking toward the player, so the rest of the scene can be predicted by continuing what is on screen. Only the first frame requires deciding from history whether the scene should start, so these onsets receive little training signal.

PokéWorld采用三阶段训练，而不是新增游戏专用记忆机制：在同一个具有独立通道保留机制的GDN-2骨干上，依次进行标准预训练、有状态训练和配对展开训练；后两阶段分别训练恢复离屏事实，以及根据这些事实触发事件。

> 原文证据（A26）：We train PokéWorld in three stages, all on the same GDN-2 backbone with independent channel retention \(Fig. 3\). We adopt the architecture of a recurrent video world model and add no game-specific memory mechanism. Pretraining is the standard training of Sec. 3.3. Stateful training then trains recovery of facts that have left the screen on the 73 playthroughs, combining carried state, hidden answers and supervised registers. Paired rollout training practices story events that depend on those facts, with paired histories and gradients through recurrent state.

有状态训练让每个GDN-2头用固定大小的128×128矩阵汇总历史，将完整流程切成连续的1,536-tick窗口，窗口之间原样传递状态，但在边界截断梯度。

> 原文证据（A28）：The recurrent state is compact: each GDN-2 head summarizes the entire history in a fixed-size 128\\times 128 matrix \(Eq. 5\), whereas attention would need a cache that grows with the history. We process each playthrough in successive windows of 1,536 ticks and pass these matrices unchanged from one window to the next, stopping gradients at each boundary \(truncated BPTT \[60\]\).

作者的窗口间状态消融表明，重置跨窗口记忆会使Partner从90%降至41%，History从17%降至2%；Place仅从90%降至85%，作者解释为其大部分遮挡间隔可落在单个窗口内。

> 原文证据（A28）：To verify this, an ablation that resets the state between windows reduces Partner from 90% to 41% and History from 17% to 2% \(Tab. 2a\). Place changes little \(90% to 85%\), since most of its gaps fit within a single window.

“隐藏答案”训练对离屏事实重新显露的帧施加噪声限制，使其不能作为干净上下文直接泄露答案，但仍以干净版本作为预测目标。

> 原文证据（A29）：We therefore corrupt the frames at revealing ticks R , where a fact hidden from view reappears on screen \(Sec. 4.2\). They enter memory only at noise levels \\sigma\\geq\\sigma\_\{\\min\} , while their clean versions remain prediction targets.

作者报告，去掉“隐藏答案”训练这一组合设置，即取消额外权重、噪声下限和额外窗口后，Place从90%降至60%，Partner从90%降至36%；这不能单独归因于其中某一个组成项。

> 原文证据（A29）：As an ablation, removing hidden-answer training \( \\lambda=1 , no noise floor, no added windows\) reduces Place from 90% to 60% and Partner from 90% to 36% \(Tab. 2a\).

为让生成器读取已存事实，模型在每帧150个token后追加16个寄存器token；寄存器通过与画面token相同的扫描读写循环状态，画面token在四个深度读取前一tick的寄存器，并用88个程序状态字段对寄存器进行辅助监督。

> 原文证据（A31）：To give the generator direct access to stored facts, we append sixteen register tokens \[11\] to each frame’s 150 tokens. They read and update recurrent state through the same scan as frame tokens. At four depths, frame tokens attend to the previous tick’s registers. We supervise these registers with an auxiliary readout of 88 program-state fields, including location, story progress and the team \( \\mathcal\{L\}\_\{\\text\{read\}\} \).

作者报告，监督作用位置会影响记忆使用：将寄存器监督替换为直接对循环状态读出，Partner为52%，而监督生成器实际读取的寄存器时为90%；同时移除寄存器和读出监督后为41%。

> 原文证据（A31）：Replacing the registers with a readout directly on recurrent state gives 52% on Partner, compared with 90% when the readout supervises registers that the generator reads. Without the registers and the readout, Partner falls to 41% \(Tab. 2a\).

配对展开训练先回放录制历史到事件触发前，再让模型以自身生成的帧继续展开。训练还使用模拟器构造配对：保持接近触发点的位置、输入和随机抽样相同，只改变事件应当发生还是已经完成，使正确结果只能依赖历史。

> 原文证据（A32）：For each paired-rollout example, we first replay the recorded history until just before the scene’s trigger. The model then continues from its own generated frames \(a self-rollout\).

> 原文证据（A32）：We also construct history pairs by using the emulator to repeat the approach to a trigger with the same position, inputs and random draws, once with the scene due and once with it already over. Only the history distinguishes the required outcomes.

作者报告，配对展开训练使事件及时启动率从55%升至96%，History从17%升至86%。如果只做自展开而没有历史配对，及时启动率仍达98%，但两个历史得到相同反应，History降至0.2%；保留配对而改用录制帧上下文，则分别为82%和68%。

> 原文证据（A33）：Paired rollout training raises on-time event generation from 55% to 96% and History from 17% to 86% \(Tab. 2b\). Without history pairs, self-rollout training starts events on time just as often \(98%\) but responds identically to the two pasts, and History falls to 0.2%. Keeping the pairs but using recorded frames as context on the same windows reaches 82% on time and 68% on History.

自展开时，PokéWorld在状态更新前对生成帧停止梯度，使后续决策的跨tick梯度仅经过循环状态。作者报告，允许梯度通过生成帧时，练习过的训练配对准确率相近，但留出集History为71%，低于停止该路径梯度时的86%。

> 原文证据（A34）：Gradients from later decisions reach earlier ticks only through the recurrent state, which trains the state to carry information to the trigger. The generated frame is detached before the update \(Eq. 4\). The per-tick flow loss still trains the generator. Allowing gradients through generated frames gives similar accuracy on practiced training pairs \(95% vs. 94%\) but lower held-out History \(71% vs. 86%; Fig. S5\).

在作者的录制历史初始化闭环测试中，相比同一骨干、相同数据和训练tick数的标准训练，完整方案将Partner从31%提高至91%，History从1%提高至86%；这一比较针对训练方案，不是不同规模或不同数据量模型之间的比较。

> 原文证据（A3）：In closed-loop tests initialized from recorded history, our recipe improves partner recall from 31% to 91% and the history score from 1% to 86%, compared with standard training of the same backbone on the same data and training ticks.

作者报告，伙伴离屏2—3分钟后，PokéWorld正确生成伙伴的比例为92%，标准训练为30%；离屏3—6分钟后分别为79%和40%。这些结果显示的是特定离屏间隔下的伙伴身份回忆，而非数小时完全不刷新的事实保留。

> 原文证据（A36）：It recalls the correct partner in 92% of rollouts after 2–3 min out of view and 79% after 3–6 min, compared with 30% and 40% for standard training \(Tab. S12\).

作者的状态移植与清零实验将结论限定在所研究的三类事实：对每类事实，移植单个头就能像移植整个状态一样可靠地改变生成结果；清零相应头会破坏该事实而保留其他事实。在用于干预的战斗中，清零伙伴头使正确生成率从97%降至35%。

> 原文证据（A37）：For each of the three studied facts, transplanting one head changes the generated outcome as reliably as transplanting the whole state \(Fig. 6\). A single head is responsible for each fact. Transplanting other heads has no such effect. Erasing each head also disrupts its fact while preserving the others \(Fig. S8\). On the battles used for these interventions, erasing the partner head reduces correct generation from 97% to 35% \(Tab. S15\).

作者测得，有状态训练后，每个事实头中的一个通道形成较慢的保留动态：在排除擦除作用的地图行走tick上，保留半衰期从预训练时的1—3秒增长到7—11分钟，而多数其他通道仍在1秒内遗忘并继续处理当前画面。

> 原文证据（A38）：Channel half-lives on overworld ticks, excluding erasure.

> 原文证据（A38）：During stateful training, one channel in each fact head develops a much longer retention half-life. On overworld ticks, the half-life grows from 1–3 s in the pretrained model to 7–11 min in PokéWorld, whereas standard training on the same data leaves it largely unchanged \(Tabs. S16 and S17\). Most other channels forget within a second and keep processing the current screen \(Fig. 7\).

作者明确指出，小时级决策依赖游玩中的记忆刷新，而非所有事实都被一次写入后连续保存数小时：伙伴在每场战斗出现，97%的战斗距前一场不到6分钟；作者据此认为，分钟级保留可以在更新辅助下支持小时级决策。

> 原文证据（A39）：These memories are refreshed during play: the partner appears in every battle, and 97% of battles begin within 6 min of the previous one.

> 原文证据（A39）：These updates let minute-scale retention support hour-scale decisions \(Sec. F.3\).

作者用探针与生成结果的差异说明“能解码事实”不等于“生成时会使用事实”：未采用隐藏答案训练的模型，伙伴身份可从第3层以83%的准确率解码，高于仅凭画面的28%，但生成正确率只有36%，且移植相应头不改变输出。

> 原文证据（A40）：The model trained without hidden answers \(Tab. 2a\) develops the same slow partner head as PokéWorld \(Tab. S17\). A probe decodes the partner from layer 3 with 83% accuracy, compared with 28% from the screen alone, but generation is correct in only 36% of tests. Transplanting the head also leaves the output unchanged.

程序状态只用于训练监督，不作为测试时输入；这一训练方式需要能被插桩以获取程序状态的游戏。测试时模型只接收画面和玩家输入。

> 原文证据（A41）：Training uses program-state annotations, which require an instrumented game. At test time the model receives only frames and inputs.

本文没有评估无限制自由游玩；作者指出，一旦长展开偏离录制轨迹，就无法再用录制续接作为评分依据。因此，当前基准成绩不能直接视为无限制长时间自主游玩的可靠性证明。

> 原文证据（A41）：We do not grade unrestricted free play. Once a long rollout diverges from the recording, it can no longer be graded against the recorded continuation.

## 资料来源与阅读范围

- [Pok\'eWorld: Training Video World Models for an Hours-Long Role-Playing Game](https://arxiv.org/abs/2612.07628v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/arxiv-92d3844d93e7/original.md)。
