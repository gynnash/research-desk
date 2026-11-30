---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261130-0900
title: 'ShowNow: Fine-Grained Speculative Streaming for Responsive World Models'
source_url: https://arxiv.org/abs/2611.34693v1
source_id: paper-b77a5f76-2710-49a2-abb7-1ba55bfaae77
collection_original: collection/world-model/world-model-20261130-0900/items/arxiv-08d0d4073138/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T10:26:42.318783+00:00'
---

# ShowNow: Fine-Grained Speculative Streaming for Responsive World Models

作者将交互式世界模型的响应性与实时吞吐区分开：达到目标帧率仍可能展示旧指令的结果，因此需要频繁的动作决策，以及较低的输入到显示延迟和尾延迟。

> 原文证据（A4）：A stream can reach its target frame rate while still displaying the consequences of an earlier command, weakening interactive control \[23\].

> 原文证据（A4）：Responsive generation therefore requires frequent action decisions and low input-to-display latency, including its tail.

ShowNow 的核心是利用播放期间的计算，在输入到达前从共享历史准备动作条件未来，再按输入选择并提交一条时间线；它不是等待输入后才开始生成。

> 原文证据（A2）：We introduce ShowNow, a fine-grained speculative streaming framework that uses computation available during playback to prepare action-conditioned futures before input arrives.

> 原文证据（A14）：ShowNow prepares action-conditioned futures from shared history, then selects and commits one timeline as input arrives \(Fig. 2\).

候选命中时，系统立即选择对应潜变量，再解码并排队显示。因此，输入到提交衡量模型侧就绪程度，而输入到显示还包含用户实际经历的播放调度。

> 原文证据（A15）：On a candidate hit, input selects the corresponding latent immediately. The selected result is then decoded and queued for display. We measure both input-to-commit and input-to-display: the former captures model-side readiness, while the latter includes the playback schedule seen by the user.

动作覆盖是可配置的：完整部署准备八个动作候选；未覆盖的动作需要从当前历史重新生成。One Future 策略只预备当前持续动作，指令变化时立即重新生成。

> 原文证据（A16）：An uncovered action uses a single-candidate regeneration from the current history. The next candidate set is then prepared. Our full-coverage deployment uses K=\|\\mathcal\{A\}\|=8 . Restricted interfaces and partial coverage are evaluated separately.

> 原文证据（A16）：ShowNow, One Future prepares the held action and regenerates immediately when the command changes, following action-persistence scheduling \[36\].

时间提交粒度与候选数量是两个独立参数。B1、B3 分别表示每次更新一个、三个潜变量；在四倍时间压缩和 16 fps 下，其对应时长分别为 250 ms、750 ms。

> 原文证据（A16）：We denote the number of latent time steps generated per update by B : B1 and B3 refer to one- and three-latent blocks, respectively. This temporal block length is independent of the candidate count K . Temporal compression is four: one latent represents four frames, or \\Delta=250 ms at 16 fps, compared with 750 ms for three latents.

多未来数据通过恢复同一 ViZDoom 模拟器状态，为每个分支启动新的引擎实例并施加不同动作序列；作者要求第二次回放逐位复现帧与状态变量，以避免未保存引擎状态带来的渲染差异。

> 原文证据（A18）：Each training fork contains a common history H and futures X^\{\(1\)\},\\ldots,X^\{\(K\)\} obtained from one saved simulator state. The ViZDoom pipeline restores that state in a fresh engine instance for each branch and applies the branch action sequence. A second replay must reproduce frames and state variables bit for bit. Fresh instances avoid rendering differences from unsaved engine state.

该数据集覆盖移动、左右转向、开火和跳跃八种动作，包含 MAP01–28 的 10,241 个持续动作分叉与 11,471 个切换分叉；每个样本有两秒共享历史和每个未来三秒的轨迹，并剔除受到伤害事件污染的历史与未来。

> 原文证据（A18）：The eight-action collection covers W/A/S/D, left/right turning, firing and jumping. Training mixes 10,241 held-action forks with 11,471 switching forks from MAP01–28.

> 原文证据（A18）：We reject damage-contaminated histories and futures. Each sample has two seconds of shared history and three seconds per future \(nine history and twelve future latents\). Evaluation uses separately generated states and a fixed split.

分支树注意力只计算一次共享历史，并隔离不同动作的未来分支。作者指出，在匹配注意力掩码和位置的条件下，它与采用同样历史限制布局的独立分支计算在数值精度范围内保持输出一致。

> 原文证据（A19）：The tree enforces two structural properties: history is computed once and shared across futures, while each future remains isolated from alternative actions.

> 原文证据（A19）：With matched masks and positions, tree evaluation preserves the outputs of independent branches using this history-restricted layout, up to numerical precision, removing redundant history computation.

训练结合多未来教师适配、AnyFlow 因果蒸馏和 Self-Forcing 精炼；教师基于 SolarWM/Wan2.2，使用双向分支树注意力和逐分支 flow matching，匹配分支共享干净历史与噪声，但使用动作特定的相机条件。最终八动作学生采用三步去噪。

> 原文证据（A21）：Training combines multi-future teacher adaptation, AnyFlow causal distillation \[7, 13\], and Self-Forcing refinement \[12\]. The teacher adapts the SolarWM/Wan2.2 backbone with bidirectional branch-tree attention and branchwise flow matching. Matched branches receive common clean history and shared noise, with action-specific camera conditions.

> 原文证据（A22）：The final eight-action student uses three denoising steps; validation action accuracy selects the checkpoint, with LPIPS breaking ties.

运行时的 FastTree 环形缓存保存最近十五个已提交潜变量的位置变换前 K/V，并在窗口滑动时重新施加窗口相对位置变换，避免重新计算已提交历史。

> 原文证据（A23）：FastTree keeps raw, pre-positional keys and values for the most recent fifteen committed latents in a ring. As the window slides, it reapplies window-relative rotary and projective positional transformations to that prefix. This avoids recomputing committed latents.

优化提交路径将选中分支的 clean-time K/V 更新融合到下一次生成中，使选择后可以立即开始解码；部署使用小型流式 TAEHV 解码器。

> 原文证据（A25）：The selected branch supplies the committed history; in the optimized path, its clean-time K/V update is fused into the next generation pass, so decoding can begin immediately after selection. A small streaming TAEHV decoder produces its frames.

作者报告，5B ShowNow 在单张 H100 上可于 480p、16 fps 条件下维持八个预备未来。

> 原文证据（A7）：Shared-history tree execution and fused commitment enable a 5B model to sustain 480p generation at 16 fps with eight prepared futures on one H100.

在匹配的 FA2 基准中，共享历史执行将八候选生成时间从独立 batch-eight 的 301.8 ms 降至 271.6 ms，峰值已分配显存从 32.8 GiB 降至 17.1 GiB；串行独立生成需要 478.8 ms。另一个匹配 FA3 基准中，融合提交将决策后路径从约 17.5 ms 缩短至 3.5 ms。

> 原文证据（A39）：Shared-history execution reduces eight-candidate generation from 301.8 to 271.6 ms against batch-eight independent sequences in a matched FA2 benchmark, with peak allocated memory falling from 32.8 to 17.1 GiB. Serial independent generation takes 478.8 ms.

> 原文证据（A39）：In a separate matched FA3 benchmark, the tree fits the 250 ms GPU update budget with all deployment optimizations disabled \(235.1 ms\) and enabled \(229.9 ms\), including commitment and decoding. Fused commitment shortens the post-decision path from approximately 17.5 to 3.5 ms.

连续流主实验采用六个种子和每秒 0.5、1、2、4 次事件的四种输入率，每个策略评分 1,857 次按键。显示延迟包含提交、解码和软件排队，以首个显示的指令条件帧为终点；可见动作效果另行检测。

> 原文证据（A29）：The main continuous-stream experiments use six seeds and four refractory-Poisson input rates \(0.5/1/2/4 events per second\), totaling 1857 scored presses per policy.

> 原文证据（A29）：Presentation latency includes commitment, decoding and software queueing; primary latency ends at latent commitment. Presentation marks the first displayed command-conditioned frame; action-effect detection additionally assesses visible control response.

完整部署对比中，SolarWM-FT 自动提前量下的显示延迟 P50/P90/P99 为 620/983/1385 ms，八未来部署为 208/345/374 ms、15.99 fps。这是分别训练的 B3 与 B1 部署比较，不能当作仅改变候选覆盖数量的消融结果。

> 原文证据（A33）：SolarWM-FT records 620/983/1385 ms presentation P50/P90/P99 with automatic lead.

> 原文证据（A33）：The eight-future deployment achieves 208/345/374 ms at 15.99 fps.

> 原文证据（A31）：SolarWM-FT and ShowNow use separately trained B3 and B1 models.

在匹配六种子、16 fps 运行中，Reactive、One Future 的 GPU 忙碌比例分别为 19%、25%，八未来为 80%。八未来将重启空显示时刻比例从 Reactive 的 1.56% 降至 0.09%，但默认配置下显示延迟分位数基本相当，主要收益是连续性而非显著降低这些分位数。

> 原文证据（A34）：In matched six-seed 16 fps runs, Reactive/One Future use 19%/25% GPU busy time. Eight futures use 80%, sustain 15.99 fps and reduce restart empty ticks from 1.56% to 0.09%, with comparable presentation quantiles \(208/345/374 versus 211/344/373 ms; Table 3\).

预备未来将输入到提交中位延迟从 Reactive 的 136 ms 降至单未来的 86 ms、八未来的 88 ms，但排队可能使预备结果与重新生成结果落入同一个显示时刻；因此收益更容易在临近截止时刻或浅队列时显现。

> 原文证据（A36）：Preparation reduces median input-to-commit from 136 ms for Reactive to 86/88 ms for one/eight futures. Queueing can align prepared and regenerated responses to the same display slot. Preparation becomes valuable near deadlines or with shallow queues, where regeneration can delay display.

受控切换实验中，在测试的 6–40 ms 提前量下，八个预备候选在所有已测试验中赶上共同显示目标，而单未来需要重新生成并多等待约一帧；500 对均匀相位试验中，覆盖将目标达成率从 83.8% 提高至 96.8%，平均显示收益为 9.2 ms。此结果限于所测试输入相位与目标设置。

> 原文证据（A36）：At tested leads from 6 to 40 ms, eight prepared alternatives meet the shared target in every measured trial, whereas one-future preparation requires regeneration and waits approximately one additional frame. Across all 500 uniform-phase pairs, coverage increases target attainment by 13.0 percentage points, from 83.8% to 96.8%, with a mean presentation gain of 9.2 ms \(paired 95% CI \[7.0,12.0\]\).

作者明确指出，候选覆盖的平均收益依赖输入相位、候选可用性和播放队列：输入足够早时，两种方法都可能赶上目标；输入过晚时，两者都可能错过。

> 原文证据（A17）：Earlier inputs may let both methods meet it; later inputs may make both miss. Average gains depend on input phase, candidate availability and the playback queue.

32 fps 实验是对 16 fps 训练内容进行两倍速播放的压力测试，而非原生 32 fps 训练验证。零帧阈值下，Reactive 达到 25.26 fps、持续空显示比例为 15.88%；One Future 达到 31.34 fps，Four Futures 达到 31.96 fps，且未观察到持续空显示。

> 原文证据（A37）：In a 32 fps accelerated-playback stress test \( 2\\times playback of 16 fps-trained content\), preparation allows a shallow queue while sustaining near-target throughput \(Fig. 4\). At zero-frame threshold, Reactive reaches 25.26 fps with 15.88% ongoing empty ticks; One Future reaches 31.34 fps, and Four Futures reaches 31.96 fps with no observed ongoing empty ticks.

细粒度提交伴随控制指标的取舍：每分钟自回归更新次数由 B3 的 80 次增至 240 次；动作切换后首 0.5 秒准确率由 SolarWM-FT 的 0.591 升至 0.813，但稳定阶段准确率由 0.969 降至 0.901。

> 原文证据（A40）：Single-latent commitment performs 240 autoregressive updates per minute, compared with 80 for B3, enabling more frequent action decisions. In the first 0.5 s after a switch, accuracy is 0.813 versus 0.591 for SolarWM-FT; settled accuracy is 0.901 versus 0.969 \(Table 2\).

单分钟生成暴露了质量与长期一致性代价：在九个配对噪声种子、20 个留出场景上，部署路径的平均 FD 为 11.4、按键准确率为 0.772，关闭部署融合后分别为 8.3、0.785；作者同时提醒 FD 差异对种子和场景变化敏感。

> 原文证据（A40）：Across nine paired noise seeds on 20 held-out one-minute scenes, the deployed path has mean FD 11.4 and key accuracy .772; disabling deployment fusions gives 8.3 and .785. The FD difference is sensitive to seed and scene variation.

> 原文证据（A40）：These results show that both deployment execution and longer autoregressive histories affect rollout quality.

在原生 16 fps、四动作、六步采样的较高生成成本配置中，每候选耗时 89 ms；One Future 和 Four Futures 均将 Reactive 的显示 P99 从 498 ms 降至 373–374 ms，说明预备未来对尾延迟的收益也取决于生成成本。

> 原文证据（A41）：In the native 16 fps four-action sweep, six-step sampling costs 89 ms per candidate. Preparation reduces Reactive’s presentation P99 from 498 to 373–374 ms: One Future gives a paired difference of -124 ms \(95% CI \[-188,-100\] \), and Four Futures gives -125 ms \( \[-189,-103\] \).

33B 扩展采用相机条件骨干、单潜变量生成和 One Future 调度，而非八动作完整覆盖；在 1344×768 下使用 B300 GPU 的八路序列并行。其显示延迟结果结合实测 GPU 生成时间与专用第九张 GPU 上每潜变量 47 ms 的解码建模：相对原生部署，中位延迟从 862 ms 降至 232 ms，P99 从 1202 ms 降至 330 ms，达到 23.94 fps、目标为 24 fps。

> 原文证据（A42）：We extend ShowNow to a 33B camera-conditioned backbone by fine-tuning SolarWM-H3-33B for single-latent generation with One Future scheduling. At 1344\\times 768 resolution, generation and history commitment use eight-way sequence parallelism on B300 GPUs.

> 原文证据（A42）：With measured GPU generation and 47 ms per-latent decoding modeled on a dedicated ninth GPU, ShowNow-33B reduces median input-to-display latency from 862 to 232 ms \(73%\) and P99 from 1202 to 330 ms \(73%\) relative to the native deployment, while achieving 23.94 fps against a 24 fps target.

## 资料来源与阅读范围

- [ShowNow: Fine-Grained Speculative Streaming for Responsive World Models](https://arxiv.org/abs/2611.34693v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261130-0900/items/arxiv-08d0d4073138/original.md)。
