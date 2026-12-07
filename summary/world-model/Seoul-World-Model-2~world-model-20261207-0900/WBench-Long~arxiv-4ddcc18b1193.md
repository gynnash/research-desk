---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: 'WBench-Long: Benchmarking Interactive World Models from Minute to Hour'
source_url: https://arxiv.org/abs/2612.05396v1
source_id: paper-475c5749-82b1-4b37-a892-faeba7734d23
collection_original: collection/world-model/world-model-20261207-0900/items/arxiv-4ddcc18b1193/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:19:43.912463+00:00'
---

# WBench-Long: Benchmarking Interactive World Models from Minute to Hour

WBench-Long 将交互式世界模型评测扩展到分钟至小时尺度：设有1、3、5、10、20、40、60分钟七档时长，每档120个会话，每个被测模型合计840个会话、278小时的指令视频。

> 原文证据（A13）：To evaluate interaction across diverse temporal scales, sessions are structured into seven duration tiers, denoted L1 through L6 and H, spanning 1, 3, 5, 10, 20, 40, and 60 minutes. Each tier comprises 120 sessions, one per scene, yielding a cumulative total of 840 sessions and 278 hours of commanded video per evaluated model.

评测任务是在线第一人称导航：模型接收初始图像、文本提示和因果导航指令流，逐块生成视频，不能访问未来输入；同一速度指令分别转换为位姿条件模型的6自由度相机位姿和动作条件模型的键鼠信号。

> 原文证据（A10）：Given an initial image, a text prompt, and a causal stream of navigation commands, each model generates video chunk by chunk without access to future inputs. Each navigation script specifies a sequence of constant translational and rotational velocities. These commands are converted into 6-DoF camera poses for pose-conditioned models and discrete keyboard and mouse signals for action-conditioned models, as detailed in Section 4.1.

基准包含120个合成场景，覆盖10类环境及写实和八种风格化渲染；这些场景从250个候选场景中按初始帧路径清晰、深度线索强、地标鲜明等条件筛选。

> 原文证据（A12）：WBench-Long includes 120 synthesized scenes distributed across 10 categories, covering natural landscapes, architectural interiors, and fantasy environments. These scenes are rendered in a photorealistic style and eight stylized styles, with one example of each shown in Figure 2\(a\). These environments are curated from 250 candidate scenes based on initial frames with clear paths, strong depth cues, and distinct landmarks.

预定返回路径采用等时长逆动作脚本，以适配模型间不同的原生移动速度；轨迹闭合依赖正向与反向运动速率稳定这一条件，实际离开和恢复原视图则从生成视频中另行验证。

> 原文证据（A11）：To account for differences in native movement speeds across models, scheduled return paths employ equal-duration inverse actions. Reversing an action sequence naturally closes the spatial trajectory under steady forward and reverse rates, enabling identical action scripts and synchronized revisit timestamps across models. Camera departure and subsequent recovery of the previously visited view are then verified directly from the generated video, as described in Section 4.3.

为限制长时间位姿估计漂移，评测使用Depth Anything 3在短窗口内按0.5秒步长估计相对相机运动，并在互不重叠的10秒片段内从指令起始位姿积分，而不是累计整小时的全局轨迹。

> 原文证据（A16）：Depth Anything 3 \[37\] estimates relative camera motion over 0.5 s steps within short windows, and we integrate these estimates from the commanded start pose within non-overlapping 10 s segments to limit estimator drift.

Revisit Success 不直接把外观相似视为成功：离开门控结合测得旋转与DINOv2共视性验证相机确实离开，合法性门控以图块自相似性排除坍塌帧；两道门控通过且DreamSim距离不超过0.1才算成功。

> 原文证据（A19）：To prevent degenerate shortcuts, a departure gate combines measured rotation with DINOv2 \[38\] covisibility to verify that the camera actually left the original view, while a validity gate uses patch self-similarity to reject collapsed frames. A pair is considered successful when both gates pass and the DreamSim \[39\] distance between its two frames is at most 0.1, as shown by t\_\{a\} and t\_\{b\} in Figure 3.

为扣除同一场景不同视角的泛化外观相似性，Revisit Excess 给预定返回配置一个时间相距不超过30秒、指令视角至少偏离45度的离视对照，并以返回通过率减去离视对照通过率；主表按这一差值排名。

> 原文证据（A20）：A revisit may also pass due to generic similarity between two views of the same scene. To account for this, we pair each planned return \(a,b\) with an off-view pair \(a,o\) , where frame o is within 30 s of b but corresponds to a commanded viewpoint at least 45^\{\\circ\} away. An off-view pair passes only if its return passed the departure gate and both of its frames pass the same validity and DreamSim gates. Revisit Excess is the session-averaged pass rate of returns minus that of off-view pairs, as shown in Figure 3, and the main tables rank models by this margin.

Closed 指标进一步排除“忽略前进、只转回起始朝向”的捷径：两次访问之间的测得旋转须在20度以内，测得位移须低于行走距离的12%。

> 原文证据（A19）：Closed. A model that ignores forward walks may still match the first view by turning back. Hence, Closed requires the measured rotation between the 2 visits to be within 20^\{\\circ\} and the measured displacement to remain below 12% of the distance walked and thus counts only a measured return.

作者用已知轨迹的渲染世界注入受控故障验证指标：省略全部前进动作时，外观重访成功率仍为62.86%，但Closed降至7.74%，而无故障参照的Closed为94.97%；这支持为外观匹配附加位姿闭合检查的必要性。

> 原文证据（A22）：Without forward walks a camera that turns back still faces the start view, so Revisit Success stays at 62.86%, whereas Closed, which also requires the measured pose to close between the 2 visits, falls to 7.74% while the oracle keeps 94.97%, and it keeps the model ranking at a rank correlation of 0.94.

作者的人类验证显示指标可信度并不均衡：10名评审与多数指标在模型对比较上的一致率为82.86%至99.17%，但RRE为73.91%、RTE为87.18%、Geometry仅为59.48%；作者指出Geometry和RRE得到的验证最弱。

> 原文证据（A22）：In Table 14 in the appendix, 10 human raters agree with the metric on 82.86% to 99.17% of model pairs for most metrics, and on 73.91% for RRE, 87.18% for RTE and 59.48% for Geometry, with Geometry and RRE the least validated.

作者强调，重访通过应解释为地点恢复，而不是精确视角或内容保持：即使最精确的模型，其通过样本中也只有约62%至73%被判为同一视角；在每30秒移动一半箱体的受控世界中，规则仍通过63.2%的样本对，但人工未将任何一对判为同一视角。

> 原文证据（A24）：Even the most precise models, Lyra 2.0 at 73.21%, WorldPlay2 at 69.75% and WorldCrafter, show the same view on only 62% to 73% of their passes, so we read Revisit Success as recovery of the place rather than the exact view and compare all models on Revisit Excess and the labeled view rate.

> 原文证据（A24）：When half of the boxes in a rendered world move every 30 s, the rule still passes 63.2% of pairs and geometric verification supports 99.3% of those passes, while raters call none of them the same view, as Table 17 in the appendix shows. A pass is thus evidence of the same place, weaker evidence of the same view, and no evidence of preserved content.

超过模型原生推理上限后，协议从最后生成帧重启并清空模型状态，保留全部预定重访；分析区分连续生成与重启维持的会话，动作条件和位姿条件模型也因控制信号不同而分组排名。

> 原文证据（A15）：When a session exceeds a model’s native inference limit, generation restarts from the last generated frame with a cleared model state. All scheduled revisits remain in the evaluation, and the temporal analysis separates continuous hour-long rollouts from sessions sustained by restarts. Since their control signals differ, action- and pose-conditioned models are ranked in separate groups.

在作者采用的发布配置下，8个模型于150至512秒之间停止；跨越重启的52,492个已到达模型—样本对观测中，Lyra 2.0重访成功率最高也只有0.4%，其余模型低于0.1%。作者明确将其归于不保留早期视图的发布配置，而非架构的固有限制。

> 原文证据（A31）：As evaluated, 8 models stop between 150 s and 512 s. We continue them from their last frame, and across the 52,492 reached model–pair observations that span a restart, revisit success is at most 0.4% for Lyra 2.0 and below 0.1% for every other model, far below their within-segment rates in Table 8 in the appendix. A restart keeps no earlier view, so this result reflects the released configurations rather than an inherent limit of the architectures.

作者通过匹配相同指令运动的10秒片段，比较每个小时会话最初与最后10分钟：9个连续生成一小时的模型中，6个在Holm校正后测得RRE显著增加，换用VGGT估计位姿后这6个模型仍呈增加。

> 原文证据（A32）：Because duration tiers in Figure 4 use different scripts, Table 3 compares the first and last 10 minutes of each hour session by matching 10 s segments with identical commanded motion. Among the 9 continuous-hour models, 6 show a significant increase in RRE after Holm correction, and the increase holds for all 6 when poses are estimated with VGGT \[42\].

测得旋转误差增加不能一概归因于控制退化：作者发现，已知位姿渲染世界中的渐进模糊本身即可使匹配RRE增加2.85度，且清晰度变化解释了DreamX-World增加量中的4.59度。

> 原文证据（A33）：Image degradation alone can raise measured error. On a rendered world with known poses, progressive blur raises matched RRE by 2.85^\{\\circ\} . On each model’s own frames, a known homography pan raises the error by at most 0.44^\{\\circ\} except for DreamX-World, and matching early sharpness to late sharpness explains 4.59^\{\\circ\} of its increase and at most 0.25^\{\\circ\} for the others.

不依赖位姿估计的RAFT光流分析进一步支持三个模型存在晚期转向方向丢失：DreamX-World、SolarWM、HelixWorld分别下降21.56、10.47、7.23个百分点；ABot-World-0、Alaya-EVOKE和Echo-WM的增加则只出现在位姿误差中。

> 原文证据（A33）：RAFT optical flow, which needs no pose estimate, confirms a late loss of turn direction for DreamX-World, SolarWM and HelixWorld, by 21.56, 10.47 and 7.23 points. For ABot-World-0, Alaya-EVOKE and Echo-WM, the increase appears only in pose error.

作者报告所有模型都随重访间隔增加而丢失大部分重访。WorldCrafter在0.5至2分钟、2至10分钟、超过10分钟间隔下的通过率分别为82.52%、40.08%、19.39%；超过10分钟时再要求位姿闭合，其通过率仅为5.58%，其他模型均低于1%。

> 原文证据（A35）：Every model loses most of its revisits as the gap grows in Table 41 in the appendix. WorldCrafter passes 82.52% of pairs at 0.5 to 2 minutes, 40.08% at 2 to 10 minutes and 19.39% \[14.49,24.91\] beyond 10 minutes, and AlayaWorld and Alaya-EVOKE fall to 7.22% and 2.55% beyond 10 minutes. With the measured pose also closed, WorldCrafter keeps 5.58% beyond 10 minutes and every other model stays below 1%.

长间隔Closed结果还受估计漂移限制：作者指出，已知轨迹的渲染参照在小时会话中也只有62.22%的返回满足闭合，因此这些Closed比例应视作下界。

> 原文证据（A36）：Pose estimates drift over an hour, so even the rendered oracle closes only 62.22% of its hour-session returns and these Closed rates are lower bounds.

恢复输入图像不等于恢复自己生成过的世界：作者报告AlayaWorld对输入视图的重访通过率为29.14%，对生成视图仅为1.53%；WorldCrafter两者则较接近，分别为61.92%和57.84%。

> 原文证据（A34）：The gap is largest for AlayaWorld, which passes 29.14% of revisits at input views but only 1.53% at generated views, and Alaya-EVOKE falls from 23.27% to 10.61%, whereas WorldCrafter keeps 57.84% at generated views against 61.92% at input views, recovering its own views almost as well as the input image.

记忆检索消融提供了一个限定范围内的机制证据：在Matrix-Game 3.0原生上限内、最长5分钟的36个会话中，关闭检索使发布生成循环和2秒适配器的重访成功率分别从3.44%和5.31%降至0；离开率仍为99.83%，作者据此将损失归于检索关闭。

> 原文证据（A36）：Table 44 in the appendix disables memory retrieval in Matrix-Game 3.0 \[18\] on 36 sessions up to 5 minutes, all within its native limit, which lowers Revisit Success from 3.44% to 0.00% for the released loop and from 5.31% to 0.00% for the 2 s adapter. Its departure rate stays at 99.83%, so the loss comes from retrieval itself.

视觉质量不是空间记忆的可靠代理：作者报告Quality与Revisit Excess的相关性仅为0.29，Echo-WM的Quality排名第二，但Excess只有0.62；重复首帧的静态基线也能获得76.38的Quality，因此该指标必须结合控制和重访结果解读。

> 原文证据（A30）：Quality is a poor proxy for memory, with a correlation of only 0.29 with Revisit Excess, as Echo-WM has the second highest Quality but an Excess of only 0.62.

> 原文证据（A31）：The Static Baseline scores 76.38 on Quality by never changing its frame, so Quality must be read with control and revisit.

在本文评测配置下，较强重访能力伴随较高计算成本：Excess超过5的五个模型，每生成1秒视频至少需要3.43秒计算和45 GB显存，其延迟为4.18至52.83秒，没有一个能在1秒内响应新指令。

> 原文证据（A31）：Revisit ability currently comes at a high compute cost, as all 5 models with Excess above 5 need at least 3.43 s of compute per generated second and 45 GB of GPU memory. Only Matrix-Game 2.0 runs faster than real time. Latency correlates with Runtime at 0.84, and among these 5 models it ranges from 4.18 s for WorldPlay2 to 52.83 s for Lyra 2.0, so none responds to a new command within a second, as Section E.7 in the appendix details.

小时尺度评测会改变短时排名：作者报告1分钟与1小时Revisit Success的整体相关性为0.89，但主要因为12个模型在1小时仍低于1%；在文中超过5%阈值的五个模型中，相关性降至0.60，10组两两排序有3组反转。

> 原文证据（A37）：Revisit Success at 1 minute and 1 hour has a correlation of 0.89, largely because 12 models remain below 1% at 1 hour. Among the 5 models exceeding 5%, the correlation drops to 0.60, with 3 of 10 pairwise rankings reversed. For example, Alaya-EVOKE leads AlayaWorld by 9.65 points at 1 minute but trails by 13.14 at 1 hour.

WBench-Long的适用范围限于合成静态场景中的相机导航，不包含动态环境或物体交互；作者同时承认，学习式视觉评审会引入额外不确定性。

> 原文证据（A39）：Limitations. WBench-Long focuses on camera navigation in synthesized static scenes, excluding dynamic environments and object interactions.

> 原文证据（A39）：Visual degradation can also affect measured control fidelity, while learned visual judges introduce additional uncertainty.

## 资料来源与阅读范围

- [WBench-Long: Benchmarking Interactive World Models from Minute to Hour](https://arxiv.org/abs/2612.05396v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/arxiv-4ddcc18b1193/original.md)。
