---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: 'Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky'
source_url: https://arxiv.org/abs/2612.05086v1
source_id: paper-8843c3ec-8a67-480b-af29-d6437aae8f2b
collection_original: collection/world-model/world-model-20261207-0900/items/arxiv-99487a646aa7/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:15:12.389547+00:00'
---

# Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky

作者将 SWM2 定位为真实城市中的智能体式世界模拟器：从自然语言查询出发，依据地形、建筑等地理记录推导情景约束，并选择适合该情景的相机路线和观察高度，而非让用户手工指定这些条件。

> 原文证据（A2）：To mitigate these limitations, we present Seoul World Model 2 \(SWM2\), an agentic world simulator that makes these decisions from a natural-language query and observes the city from street level to aerial views. Its agentic workflow derives scenario constraints from terrain, building, and other geospatial records, and plans a camera route at the altitude the scenario calls for.

作者认为，仅靠文本控制事件会受到正常状态参考图像的干扰；SWM2 因而引入“模拟草稿”，利用地理证据和物理推理编辑检索图像，在保留周围城市景观的同时显式呈现事件的位置、范围与进展。

> 原文证据（A13）：Controlling a scenario through the caption \{\\bm\{c\}\} alone is limited, because a modified caption may conflict with unmodified references \{\\bm\{z\}\}\_\{\\mathrm\{ref\}\} that depict normal conditions, and users must spell out how the events unfold.

> 原文证据（A13）：Its key idea is the simulation draft \{\\color\[rgb\]\{0,0,1\}\\tilde\{\\bm\{x\}\}\_\{\\mathrm\{ref\}\}\} , retrieved references that the agent edits, guided by geospatial evidence and physical reasoning, to show the location, extent, and progression of the change while preserving the surrounding cityscape.

工作流的五个模块通过持久化、结构化的 SceneState 交换情景约束、检索证据、路线、参考图像和模拟草稿，并能够根据下游反馈复用或修订这些结果。

> 原文证据（A14）：The workflow comprises five modules that exchange results through a persistent, structured SceneState containing scenario constraints, retrieved evidence, routes, references, and simulation drafts \(Sec. A.1\). Modules reuse or revise these results upon downstream feedback.

SWM2 将图像 RAG 扩展为多模态 RAG，加入地形高程、建筑记录、道路网络和地图属性；智能体据此选择地点、规划路线并推导情景的物理约束。

> 原文证据（A16）：We therefore move from image retrieval-augmented generation \(RAG\) to multimodal RAG, which adds terrain elevation, building records, road networks, and map attributes \(Tab. 5\). The agent uses this evidence to select sites and routes and to derive physical constraints for the scenario \(Sec. A.3\).

相机规划会验证用户提供的路线，或搜索街景与航拍全景图构成的图结构，使事件保持可见且沿途具有附近参考图像覆盖；后续模块还可以重新调整路线时序。

> 原文证据（A17）：The agent validates a supplied route or searches the street-level or aerial panorama graph for a camera trajectory that keeps the event visible and stays covered by nearby references, which it selects for drafting and generation \(Sec. A.2\). Later modules can retime the trajectory, e.g., to stop upon witnessing accidents.

模拟草稿的跨视角一致性来自共享的三维事件计划：它规定目标、空间范围和时间阶段，将物理计算所得受影响区域投影到各参考视图，再由图像编辑基础模型依照这些引导生成草稿。

> 原文证据（A18）：Using retrieved evidence and physical constraints, it constructs a shared 3D event plan specifying targets, spatial extent, and temporal stages. Physical calculations determine affected regions, which are projected into each reference as simulation guides, such as flood-extent masks \(Fig. 2\). The shared plan determines what each reference should show at its viewpoint, keeping event location and progression consistent across references. An image editing foundation model \[26, 63\] follows these guides and agent instructions to produce the drafts.

作者强调，草稿只规定离散时刻；智能体还生成描述事件演化的结构化 JSON 文本，按场景或重大变化划分时间段并描述时序、交互和转场。视频世界模型利用动态先验与 RAG 生成连续运动，而非仅把草稿当作关键帧插值。

> 原文证据（A18）：While drafts depict discrete moments, the intervening dynamics require explicit temporal evolution. The agent therefore constructs a simulation caption \{\\color\[rgb\]\{0,0,1\}\\tilde\{\\bm\{c\}\}\_\{\\mathrm\{ref\}\}\} : a structured JSON description of event evolution. The caption divides the video into temporal segments defined by scenes or major changes, detailing the timing, interactions, and transitions within each segment. Thus the video world model combines its strong dynamic prior and RAG capability to generate continuous motion and grounded interactions, not merely ‘interpolating’ reference drafts as keyframes \(Fig. 6d\).

真实城市训练数据包含覆盖首尔主要城区的 126 万张街景与地理配准航拍全景图，由当地地图服务商授权用于研究，并执行了包括去标识化在内的预处理。

> 原文证据（A21）：We collect 1.26M street-level and georeferenced aerial panoramas covering major urban areas of Seoul, provided by a local map service provider with permission for research purposes, and follow the preprocessing pipeline of SWM1, including de-identification.

为从稀疏航拍图像合成训练视频，作者构建几何条件插值器：输入中间帧相机位姿以及按深度重投影到该位姿的关键帧，将重投影对应关系注入注意力，并在视频潜变量序列中交错插入干净的关键帧潜变量。

> 原文证据（A21）：We therefore build a geometry-conditioned interpolator on Cosmos 3 that generates in-between frames along the planned camera path. It conditions on the camera pose of each in-between frame and on the keyframes reprojected into that pose with their depths. We inject these reprojection correspondences into the generator’s attention and interleave clean keyframe latents into the video latent sequence.

数据构建将飞行路径与观察方向解耦：同一路径可生成向前看、侧向摇摄或向下俯视的视频，使模型分别学习旋转与平移。

> 原文证据（A22）：Because each keyframe is a 360∘ panorama, it can be rendered in any viewing direction, so the camera path and the viewing direction can be chosen independently. Along each path, we render clips that look forward, pan sideways, or tilt downward \(Fig. 3c\), so the model learns rotation separately from translation \(Sec. B.2\).

作者指出，高分辨率航拍照片的采集位置稀疏，限制了仅靠插值能够生成的相机运动，因此额外结合 CARLA-AIR 开源模拟与真实城市重建渲染来构造数据。

> 原文证据（A22）：High-resolution aerial photographs are captured at sparse locations, which limits the camera motion that interpolation alone can produce. To address this limitation, we combine \(i\) open-source simulation \(CARLA-AIR \[95\]\) with \(ii\) renderings of reconstructed real cities \(Fig. 3\).

SWM2 联合训练街景与航拍视频，并将两个域的相机运动归一化到共享尺度，以使相同相机控制适用于地面和空中视角。

> 原文证据（A3）：The world model is trained jointly on aerial and street-level videos, with camera motion normalized to a shared scale so that the same camera control applies at both altitudes.

在联合几何重投影中，作者不再沿用由最近参考图像近似目标相机姿态的做法，而是在采集元数据的真实世界坐标系中定义目标外参，并利用参考位置和旋转拟合 Sim\(3\) 变换，对齐 DA3 的联合估计且剔除离群参考图像。

> 原文证据（A27）：For demo trajectories without target videos, SWM1 derives the target extrinsics from the references, with positions from GPS and pitch and roll copied from the nearest reference. This ad hoc approximation suits street-level driving but not the aerial training trajectories we derive in the same way. Instead, we define the target extrinsics in the real-world frame of the capture metadata and map the joint DA3 estimates into it with a Sim\(3\) transformation \[79\] fitted to the reference positions and rotations, with outlying references dropped \(Sec. C.2\).

模型实现基于 Cosmos3-Nano 16B，在 24 张 H100 上以 AdamW、基础学习率 4.3×10⁻⁵ 微调；训练由 480p 街景生成推进到每块 77 帧的 720p 多域模型，并冻结推理塔。

> 原文证据（A32）：We fine-tune Cosmos3-Nano 16B \[1\] with AdamW \[52\] on 24 H100 GPUs at a base learning rate of 4.3\\times 10^\{-5\} . Training progresses from 480p street generation to a 720p multi-domain model with 77-frame chunks, using the data described in Sec. 3.3.1, with the frozen reasoning tower.

作者报告，经过教师强制、因果教师强制、一致性模型蒸馏和自强制 DMD 后，最终学生模型在单张 H100 上以 4 步生成一个 12 帧视频块，速度为 17 fps；该速度对应 Cosmos3-Nano 视频生成骨干，而不是完整智能体工作流的端到端时延。

> 原文证据（A29）：\(i\) Bidirectional teacher forcing \(TF\) for 11K iterations with Resampling-Forcing history degradation \[28\], \(ii\) Causal TF for 1.5K iterations with Helios \[94\] frame-aware corruption, \(iii\) TF-dCM: a discrete consistency-model distillation \[73\] of \(ii\), and \(iv\) Self-forcing \(SF\) DMD \[35\]. The final student generates a 12-frame chunk in 4 steps at 17 fps for the Cosmos3-Nano backbone on a single H100.

评测覆盖 SWM1 的釜山与 Ann Arbor 街景基准、新建的 20 条不同高度和相机运动的航拍轨迹，以及含坍塌、滑坡、爆炸和环境变化的 66 个模拟情景；航拍参考图像主要来自训练未见过的全景图。

> 原文证据（A33）：For street generation, we use Busan-City-Bench and Ann-Arbor-City-Bench from SWM1 \[67\]. We construct a new aerial benchmark with 20 trajectories spanning different altitudes and camera motions, retrieving reference images mainly from panoramas unseen during training. The simulation benchmark contains 66 scenarios, including progressive events such as collapses, landslides, explosions, alongside environmental changes \(Appendix E\).

作者报告，相比 SWM1，SWM2 在教师强制设置下将街景 FVD 降低 27.3%、航拍相机误差降低 65.9%；在自强制设置下，对应降幅分别为 24.7% 和 72.0%。这些是对应基准和训练设置下的结果。

> 原文证据（A36）：We test whether one model can preserve real city geometry while following camera trajectories across street and aerial views. SWM2 improves most metrics over SWM1 in both training settings. Street FVD decreases by 27.3% under TF and 24.7% under SF, while aerial camera error decreases by 65.9% and 72.0%, respectively.

在 66 个城市场景中，作者报告模拟成功率从 SWM1 仅用文本条件时的 31.8% 提升到 SWM2 的 83.3%，并保持周边场景；作者同时说明世界模型没有使用模拟视频训练。

> 原文证据（A6）：On 66 urban scenarios, SWM2 raises scenario success from 31.8% \(SWM1 with text-only scenario conditioning\) to 83.3% while preserving the surrounding scene, even though the world model is never trained on simulation videos.

模拟评估同时考虑事件成功、场景保持、视觉质量与运动遵循，并使用 Gemma 4、DINOv2、CoTracker3 等基础模型作为评估器；因此这里的成功率应按论文的模型评估协议理解。

> 原文证据（A34）：Simulation evaluation covers simulation success, scene preservation, visual quality, and motion following \[41\], using foundation-model critics, e.g., Gemma 4 \[78\], DINOv2 \[61\], CoTracker3 \[39\].

草稿与文本条件的消融揭示了事件实现和原场景保持之间的权衡：两种条件都不提供时，模型最能保持原场景，但不会模拟目标变化；加入任一种条件会提高事件成功率，两者结合时成功率最高。

> 原文证据（A39）：For both SWM1 and SWM2, either input raises success from near zero, and their combination achieves the highest success. Without either, the model best preserves the original scene but does not simulate the requested change. Adding the draft or caption therefore trades some semantic preservation for event realization; SWM2 achieves higher success or preservation than SWM1 in each matched condition.

在航拍基准上、各变体按匹配设置训练 2000 次迭代的消融中，移除街景与航拍联合相机归一化后，FVD 从 312.0 升至 632.2，相机误差从 0.1576 升至 0.2416，支持这一归一化设计对跨尺度控制的作用。

> 原文证据（A40）：We isolate the conditioning and data choices on the aerial benchmark, training each variant for 2K iterations under matched settings. In Tab. 3, joint camera normalization improves both FVD and camera error, which increase from 312.0 to 632.2 and from 0.1576 to 0.2416 when it is removed.

几何重投影的收益具有设置依赖性：作者指出，在小数据、短视频块的早期收敛实验中，它对 SWM2 的增益有限，但在留出的长轨迹上仍然关键。

> 原文证据（A41）：Warping appears to offer limited gains for SWM2 in this small-data, short-chunk setting, but remains critical on held-out long trajectories \(Tabs. 3 and F\).

专有模型比较并非仅提供普通文本输入：为发挥这些基线的能力，作者还向它们提供了 SWM2 智能体构建的模拟草稿和详细文本描述。

> 原文证据（A35）：We further evaluate proprietary baselines with reference conditioning: Gemini Omni 1.2 Flash \[59\], Luma Ray3.2 \[54\], and HappyHorse 1.1 R2V \[6\]. To compare them at full capability, they additionally receive our agent-constructed drafts and detailed captions \(setup in Sec. E.1\).

我们的推断：这些实验主要支持“受地理证据约束的视频事件实现与场景保持”，不能仅凭所报告的模拟成功率进一步认定模型已具备经真实灾害数据验证的物理预测精度。依据是：方法由显式物理计算指导图像草稿，而模拟指标评估的是事件成功、场景、视觉与运动，并依赖基础模型评估器。

> 原文证据（A18）：Physical calculations determine affected regions, which are projected into each reference as simulation guides, such as flood-extent masks \(Fig. 2\).

> 原文证据（A34）：Simulation evaluation covers simulation success, scene preservation, visual quality, and motion following \[41\], using foundation-model critics, e.g., Gemma 4 \[78\], DINOv2 \[61\], CoTracker3 \[39\].

## 资料来源与阅读范围

- [Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky](https://arxiv.org/abs/2612.05086v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/arxiv-99487a646aa7/original.md)。
