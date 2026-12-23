---
schema_version: 1
kind: original_snapshot
title: 'Mira-Action: Canonical Visual Action Maps for Robotic World Models'
source_id: paper-05161967-7d6f-4110-a4b8-63f63ee7ea44
source: arXiv
authors:
- He, Zeyuan
- Liu, Tianjia
- Sun, Yang-Tian
- Huang, Zehuan
- Wang, Rui
- Cao, Yan-Pei
- Jiang, Li
- Qi, Xiaojuan
published_at: '2026-12-22'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.36781v1
captured_at: '2026-12-23T13:46:45.348983+00:00'
content_sha256: f42f68ccd0b2e3b8115d06229a45fc80458db53504d255730b41cd7a78a022ac
coverage: full_text
research_coverage: full_text
---

# Mira-Action: Canonical Visual Action Maps for Robotic World Models

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.36781v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.36781v1)；响应 SHA-256：`1cbefdd3511ca437eea75fff14f7a5543e2f6b23cec0c84c1b46b258ec83a918`；抓取时间：2026-12-23T13:45:25.473739+00:00。
- [text/html](https://arxiv.org/html/2612.36781v1)；响应 SHA-256：`b65303dc25b81ab41c37c8406df739a1f4c01e3c50ca77a587cf80be63c27f70`；抓取时间：2026-12-23T13:45:28.729063+00:00。

## 抽取正文

### S1 · Mira-Action: Canonical Visual Action Maps for Robotic World Models

[原文定位](https://arxiv.org/html/2612.36781v1)

Zeyuan He

Affiliation: The University of Hong Kong

Affiliation: The Chinese University of Hong Kong, Shenzhen

Tianjia Liu

Affiliation: The University of Hong Kong

Yang-Tian Sun

Affiliation: The University of Hong Kong

Zehuan Huang

Affiliation: VAST

Rui Wang

Affiliation: Southern University of Science and Technology*Equal Contribution †Project Leader ‡Corresponding Author

Yan-Pei Cao

Affiliation: VAST

Li Jiang

Affiliation: The Chinese University of Hong Kong, Shenzhen

Xiaojuan Qi

Affiliation: The University of Hong Kong

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.36781v1#abstract1)

Pretrained video diffusion models provide rich priors over motion and interaction, but low-dimensional, embodiment-specific robot commands lack direct alignment with their visual representations. We introduce Mira-Action, a visual action representation that expresses robot motion as sequences of pixel-aligned canonical coordinate maps (CCMs). Each valid robot pixel stores the normalized coordinates of its corresponding surface point in a fixed reference pose, providing consistent surface encoding across time and views independently of texture and illumination. Mira-Action serves as both a conditioning signal for action-conditioned world modeling and a prediction target for robot action prediction. This formulation supports action recovery from RGB videos and joint prediction of future videos and visual action maps. Predicted maps are converted into executable actions through either a learned neural decoder or an optimization-based solver, with the latter exploiting canonical surface correspondences without additional training. Mira-Action also provides a common visual format for cross-embodiment training, with robot-specific action decoding. Experiments on RoboTwin2.0 demonstrate improved video prediction, action recovery, and policy performance. Real-world manipulation experiments demonstrate robustness to visual distractors and changes in object position. Additional RGB-CCM pretraining experiments further suggest that Mira-Action is scalable.

Project Page: https://vast-eden.ai/?p=mira-action

Figure 1: Mira-Action bridges robot commands and pretrained video models. Its pixel-aligned canonical coordinates preserve surface correspondence across views and time, independently of appearance. Mira-Action supports action conditioning and visual action generation, with executable actions recovered through a neural decoder or a training-free geometric solver.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.36781v1#S1)

Robotic world models aim to predict how an environment evolves under robot actions, connecting visual prediction to physical interaction. Pretrained video diffusion models offer a promising foundation: large-scale visual pretraining provides rich priors over motion, object interactions, and scene evolution [35, 27, 4, 48]. These priors are particularly valuable for robotics, where collecting interaction data is costly and typically covers only a limited range of robots and environments. An effective action interface is therefore essential for adapting video diffusion models to robotic world modeling across diverse manipulation tasks.

However, video models operate on dense visual sequences, whereas robot actions are typically specified as low-dimensional commands, such as joint angles or end-effector poses. This requires video models to learn an additional mapping between robot commands and visual observations, complicating the use of pretrained video priors for robotic world modeling [7]. Visual action representations offer a promising alternative by expressing robot motion in a dense, image-aligned form. However, existing designs have several limitations. RGB-based representations, such as Masked Visual Actions [2], are appearance-dependent, entangling motion with texture and illumination. Pointmap-based representations [42, 33] encode the current 3D positions of robot surface points, whose coordinates change as the robot moves, leaving the video model to infer surface correspondence across frames. Moreover, prior methods typically rely on additionally trained neural decoders (e.g., Action DiT) to recover executable robot commands. An ideal representation should therefore be rendering-invariant and support training-free bidirectional conversion with robot commands.

We introduce Mira-Action (Canonical Visual Action Maps), a simple yet effective visual action representation that expresses robot motion as sequences of pixel-aligned canonical coordinate maps (CCMs). Each CCM assigns every valid robot pixel the normalized 3D coordinates of its corresponding surface point in a fixed canonical pose. This design offers two key advantages. First, as a dense visual representation, Mira-Action can be encoded into the same latent space as RGB frames, enabling effective reuse of pretrained video generation priors. Second, explicit canonical surface correspondences support two action-decoding routes: a learned neural decoder and a training-free optimization-based solver (Figure 1). As reported in Table 1, Mira-Action enables more accurate solver-based action decoding than pointmaps, demonstrating its advantage in recovering executable robot commands.

Mira-Action unifies action-conditioned world modeling and robot action prediction within the same video diffusion framework by varying which RGB and CCM sequences serve as conditioning inputs or prediction targets (Figure 2).

First, for action-conditioned world modeling, CCM sequences condition a video diffusion model with dense, pixel-aligned motion cues, helping it relate robot movement to the resulting scene dynamics. Second, for robot action prediction, CCM sequences serve as prediction targets, allowing the model to generate robot motion as pixel-aligned maps using its pretrained video generation capabilities. This supports both action recovery from observed or generated RGB videos and joint prediction of future videos and CCM sequences from current observations. Predicted CCM sequences are converted into executable actions through either a learned neural decoder or an optimization-based solver. The solver recovers robot commands by fitting canonical surface correspondences using known robot geometry, kinematics, and camera calibration, without additional training. Moreover, CCMs support joint training across different embodiments, while the solver converts predicted maps into executable actions for each robot without additional decoder training.

Experiments on RoboTwin2.0 [6] demonstrate Mira-Action’s effectiveness in both action-conditioned world modeling and robot action prediction. For action-conditioned world modeling, Mira-Action achieves the highest SSIM (0.814) and PSNR (27.45 dB) among the evaluated methods. For action recovery from videos, it improves replay success from 78.5% to 88.5%. Joint prediction of future videos and CCM sequences enables policy execution, achieving 48.1% average success with a neural decoder and 35.5% with a training-free solver under out-of-distribution perturbations. Both variants outperform RGB-mask (25.5%) and pointmap (31.9%) representations, while the neural-decoder variant also surpasses OpenWAM [39] (45.1%). Furthermore, with RGB-CCM pretraining on over 500 hours of multi-embodiment data, our solver-based policy achieves 64.75% average success on RoboTwin2.0, suggesting Mira-Action’s scalability. Real-world experiments on a Unitree G1-D further demonstrate robustness to visual distractors and changes in object position.

Our contributions are threefold:

•

We introduce Mira-Action, a visual action representation that encodes robot motion as pixel-aligned maps of canonical surface coordinates. It provides consistent surface encoding across time and views, independently of texture and illumination, in a common visual format across embodiments.

•

We present a video diffusion framework that uses Mira-Action as both a conditioning signal and a prediction target, supporting action-conditioned world modeling, action recovery, and joint video-action prediction. Executable actions are recovered through a learned neural decoder or an optimization-based solver, with the latter requiring no additional training.

•

We demonstrate improved video prediction, action recovery, and policy performance on RoboTwin2.0, and validate real-world policy execution under visual distractors and changes in object positions.

### S4 · Video world models for robotic manipulation.

[原文定位](https://arxiv.org/html/2612.36781v1#S2.SS0.SSS0.Px1)

Pretrained video generative models provide visual priors over motion and interaction that can be adapted to robotic manipulation tasks [35, 27, 4, 3, 44, 9, 25, 30]. Action-conditioned world models such as Ctrl-World [12] and IRASim [49] predict future video frames given robot actions, enabling policy evaluation and improvement through imagined rollouts. Video generation also supports policy learning: DreamGen [15] uses inverse dynamics models to annotate generated videos with pseudo-actions for downstream policy training. Moreover, pretrained video generative models can serve as backbones for robotic manipulation policies [5, 22, 18, 41, 13, 26]. World-action models (WAMs) such as OpenWAM [39] adapt these models to jointly predict future observations and robot actions. However, low-dimensional robot actions are not naturally aligned with the visual representations learned by pretrained video models, requiring the models to learn an additional mapping from actions to visual observations [2, 33]. To address this challenge, our Mira-Action represents robot actions as pixel-aligned visual signals, allowing video models to model actions directly in their visual space.

### S5 · Visual action representations.

[原文定位](https://arxiv.org/html/2612.36781v1#S2.SS0.SSS0.Px2)

Visual action representations express robot actions in image space to align control signals with visual observations [33, 42, 2, 47, 38, 17, 7, 50]. Appearance-based approaches such as Masked Visual Actions [2] use masked robot RGB trajectories, but retain texture and illumination variations unrelated to motion. Rendering-based approaches, such as visual action prompts [38], represent robot motion through projected skeletons, providing structural cues but lacking dense 3D information. To address these limitations, recent works such as PointAction [33] and Kinema4D [42] represent robot motion using pointmaps, where each robot pixel stores the 3D position of the corresponding surface point. Camera-frame pointmaps change with the viewing camera. Transforming them into a shared world frame removes this dependence, but their coordinates still change as the robot moves, leaving the video model to infer surface correspondence across frames. Mira-Action instead assigns each surface point a fixed, normalized canonical coordinate, making surface correspondence explicit across time and views.

### S6 · Canonical correspondence.

[原文定位](https://arxiv.org/html/2612.36781v1#S2.SS0.SSS0.Px3)

Canonical representations establish correspondences between observations and a reference surface or coordinate space [20, 19, 8, 31]. DensePose [10] maps image pixels to a human body surface for dense pose estimation, while NOCS [37] predicts normalized object coordinates for category-level pose and size estimation. ANCSH [23] extends normalized coordinate representations to articulated object pose estimation, and CAPTRA [40] uses coordinate prediction for rigid and articulated object pose tracking. These works primarily use canonical correspondence for geometric perception. We adopt this principle as a visual action representation for video modeling: canonical coordinate sequences serve as both action conditions and generation targets, connecting video prediction to executable robot actions.

### S7 · 3 Mira-Action

[原文定位](https://arxiv.org/html/2612.36781v1#S3)

Figure 2: Overview of Mira-Action. (a) Robot motion is rendered as pixel-aligned canonical coordinate maps (CCMs), whose values identify surface points in a fixed canonical robot space. (b) A neural decoder or an optimization-based solver decodes predicted CCMs into executable actions. (c) Different RGB and CCM conditioning patterns support action-conditioned world modeling, action recovery, and joint video-action generation. Clean tokens provide conditioning, while noised tokens represent the prediction targets.

As illustrated in Figure 2, Mira-Action connects robot motion to a video model through pixel-aligned canonical coordinates. We first define the representation and connect it to a pretrained video model, then describe how learned and optimization-based decoders convert it into executable actions. Finally, we formulate its three applications and discuss multi-embodiment training.

### S8 · 3.1 Preliminaries

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS1)

We consider a robot embodiment e with known geometry and kinematics, observed by calibrated head and wrist cameras. At time t , q_{t} denotes its joint configuration and I_{t}\in\mathbb{R}^{H\times W\times 3} its RGB observation. For each arm, the executable action is a_{t}=[\Delta x_{t},\Delta\theta_{t},g_{t}]\in\mathbb{R}^{7} , where \Delta x_{t},\Delta\theta_{t}\in\mathbb{R}^{3} are end-effector translation and rotation offsets, and g_{t} specifies the gripper’s open-close state. For bimanual control, we concatenate the two arms’ actions.

### S9 · 3.2 Pixel-Aligned Canonical Coordinate Maps

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS2)

We define a fixed canonical pose for each embodiment. Let s denote a robot surface point and X_{e}^{0}(s) its 3D position in this pose. Following the canonical-correspondence principle of NOCS [37], we normalize these positions as

\phi_{e}(s)=(X_{e}^{0}(s)-b_{e})/r_{e}\in[-1,1]^{3},\qquad r_{e}>0,

(1)

where b_{e} is the canonical bounding-box center and r_{e} is half its largest side length. The coordinate system and normalization scale remain fixed for each embodiment and are shared by rendering and action decoding.

Given q_{t} , forward kinematics maps each surface point to its posed position X_{e}(s;q_{t}) . Projection into the camera and depth-based visibility determine the surface point s_{t}(u,v) visible at pixel (u,v) . We store its canonical coordinates in the map

C_{t}(u,v)=\phi_{e}(s_{t}(u,v)),\qquad M_{t}(u,v)=1,

(2)

where M_{t}\in\{0,1\}^{H\times W} marks visible robot pixels. The resulting visual action representation is \mathbf{A}_{1:T}=\{(M_{t},C_{t})\}_{t=1}^{T} , where T is the sequence length.

As the robot moves, each surface point retains its canonical coordinates while its image location changes. The maps are aligned with the RGB frames in space and time; each embodiment defines canonical coordinates on its own geometry.

### S10 · RGB and CCM tokenization.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS3.SSS0.Px1)

We adapt Wan2.2 to process aligned RGB and CCM sequences with a shared video backbone. At each timestep, we concatenate the head and wrist views into a single image, using the same layout for RGB frames and CCMs to preserve pixel alignment. Each stream is encoded separately by the same pretrained VAE and patchified into tokens. We add learned modality embeddings to distinguish RGB from CCM tokens, then concatenate the two sequences along the token dimension. Corresponding tokens use the same spatiotemporal positional encoding, and DiT attention allows information exchange between the streams. The task instruction \ell is encoded by the pretrained text encoder and supplied through cross-attention. Generated latents are decoded separately using the same VAE decoder.

### S11 · Latent noising.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS3.SSS0.Px2)

We partition RGB and CCM latents into observed conditions and prediction targets according to the task (Sec. 3.5). Condition latents remain clean and receive zero noise-level embeddings, while only target latents are noised. Let z denote the clean target latents and \mathcal{K} the observed condition latents. At noise level \tau\in[0,1] , we construct

z_{\tau}=(1-\tau)z+\tau\epsilon,\qquad\epsilon\sim\mathcal{N}(0,I).

(3)

The DiT [28] processes the clean conditions together with z_{\tau} , using the corresponding noise-level embeddings. During inference, target latents start from Gaussian noise and are iteratively denoised while conditions remain fixed.

### S12 · Training.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS3.SSS0.Px3)

We update the full DiT and modality embeddings while freezing the VAE and text encoder. We use a flow-matching objective [24], training the model to predict the target velocity \epsilon-z :

\mathcal{L}=\mathbb{E}_{z,\mathcal{K},\ell,\tau,\epsilon}\left[w(\tau)\left\|v_{\psi}(z_{\tau},\mathcal{K},\ell,\tau)-(\epsilon-z)\right\|^{2}\right],

(4)

where v_{\psi} is the DiT velocity prediction with parameters \psi , and w(\tau) is the scheduler’s timestep-dependent weight. The loss is averaged over valid target latent elements, excluding observed conditions and padded timesteps. This retains the pretrained video architecture while adapting it to CCM conditioning and generation.

### S13 · 3.4 Action Decoding

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS4)

As illustrated in Figure 3, we convert predicted CCMs into executable actions using either a neural decoder or an optimization-based solver.

Figure 3: Action decoding from predicted CCMs. (a) A neural decoder uses SigLIP and an action DiT to predict robot actions. (b) The solver matches canonical surface points for coarse initialization, then refines the joint configuration through forward kinematics and differentiable rendering, matching CCM coordinates and foreground masks without additional decoder training.

### S14 · Neural decoder.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS4.SSS0.Px1)

Following DreamGen [15], we encode CCM frames with SigLIP [34] and use an action DiT to predict action chunks conditioned on the resulting visual features and the current robot state.

### S15 · Optimization-based solver.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS4.SSS0.Px2)

Canonical surface correspondence allows us to recover executable actions from predicted CCMs without training an additional action decoder. Given the robot model, camera calibration, and current joint state, we recover the configuration sequence in two stages: coarse initialization and fine refinement.

For coarse initialization, we sample N pixels from the predicted CCM \widehat{C}_{t} , forming \Omega_{t} , and match their canonical coordinates to reference surface points \widehat{s}_{t}(p) . The core alignment objective is

q_{t}^{\mathrm{init}}=\arg\min_{q}\sum_{p\in\Omega_{t}}\rho\!\left(\pi\!\left(X_{e}(\widehat{s}_{t}(p);q)\right)-p\right),

(5)

where \pi is the calibrated camera projection and \rho measures robust reprojection error. This aligns the projected surface points with their observed pixel locations through forward kinematics.

For fine refinement, we use forward kinematics and nvdiffrast to render a CCM and foreground mask, denoted by \mathcal{R}_{e}(q) . Starting from q_{t}^{\mathrm{init}} , we refine the configuration using the rendering-matching objective

\widehat{q}_{t}=\arg\min_{q}\mathcal{D}\!\left(\mathcal{R}_{e}(q),(\widehat{C}_{t},\widehat{M}_{t})\right),

(6)

where \widehat{M}_{t} is the foreground mask of the predicted CCM and \mathcal{D} measures canonical-coordinate and foreground-mask disagreement. Gradients through rendering and forward kinematics update q . Finally, we convert the recovered configurations into end-effector motions and gripper commands.

### S16 · 3.5 Three Tasks, One Visual Action Interface

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS5)

Mira-Action supports three applications by varying which RGB and CCM streams are observed and which are generated. All three use the formulation in Sec. 3.3.

### S17 · Action-conditioned world modeling.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS5.SSS0.Px1)

Given an initial RGB observation I_{0} , a CCM sequence \mathbf{A}_{1:T} specifying robot motion, and a task instruction \ell , the model predicts future RGB frames:

p_{\psi}(I_{1:T}\mid I_{0},\mathbf{A}_{1:T},\ell).

(7)

The CCM sequence provides dense, pixel-aligned motion conditions, allowing the model to predict the corresponding scene and object dynamics. Given the corresponding joint configurations q_{1:T} , we construct the CCM sequence \mathbf{A}_{1:T} through forward kinematics and rendering, enabling imagined policy rollouts by predicting scene outcomes.

### S18 · Action recovery from RGB video.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS5.SSS0.Px2)

Given an observed RGB video I_{0:T} and a task instruction \ell , the model recovers the corresponding CCM sequence:

p_{\psi}(\mathbf{A}_{1:T}\mid I_{0:T},\ell).

(8)

The action decoder D_{e} (Sec. 3.4) then converts the predicted CCMs into executable actions a_{1:T} for embodiment e . CCMs provide an explicit geometric intermediate for recovering robot actions from videos, rather than predicting low-dimensional commands directly from RGB.

### S19 · Joint video-action generation.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS5.SSS0.Px3)

Given an initial RGB observation I_{0} , its corresponding CCM \mathbf{A}_{0} , and a task instruction \ell , the model jointly generates future RGB frames and CCMs:

p_{\psi}(I_{1:T},\mathbf{A}_{1:T}\mid I_{0},\mathbf{A}_{0},\ell).

(9)

We render \mathbf{A}_{0} from the current joint configuration q_{0} using the robot model and camera calibration. The two generated streams jointly describe robot motion and scene dynamics. To use the model as a policy, we decode the generated CCMs with either the neural decoder or the optimization-based solver and execute an action chunk. We then acquire a new RGB observation, render its CCM from the updated robot state, and repeat generation and execution.

### S20 · Multi-embodiment learning.

[原文定位](https://arxiv.org/html/2612.36781v1#S3.SS5.SSS0.Px4)

For each embodiment e in the training embodiment set \mathcal{E} , we render robot trajectories as CCMs using its canonical pose and normalization scale. This expresses motion across robots through a common pixel-aligned geometric representation with explicit surface correspondence, allowing a shared video model to train on mixed-embodiment data:

\mathcal{L}_{\mathrm{mix}}=\sum_{e\in\mathcal{E}}\lambda_{e}\mathcal{L}_{e} ,

where \lambda_{e} is the sampling proportion of embodiment e and \mathcal{L}_{e} is its training objective from Sec. 3.3. Canonical coordinates are defined within each embodiment. We choose the rest pose of one embodiment as a reference and align the rest poses of all other embodiments with it as closely as their geometry and joint limits allow. This alignment gives corresponding robot parts similar CCM colors and helps the model learn shared motion patterns.

### S21 · 4 Experiments

[原文定位](https://arxiv.org/html/2612.36781v1#S4)

We evaluate Mira-Action’s action-decoding accuracy and its effectiveness in action-conditioned world modeling, action recovery from videos, and joint video-action generation. We further examine multi-embodiment learning and real-world policy execution.

### S22 · 4.1 Experimental Setup

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS1)

We use Wan2.2-5B [35] as the video backbone and DreamGen-style neural decoders [15] with approximately 0.5B parameters. Simulation experiments use RoboTwin2.0 [6], which provides clean and random scenes; all simulation evaluations use random scenes. The three applications share eight representative tasks on Aloha-AgileX. The evaluations in Secs. 4.2 to 4.5 share the same 800 random scenes (100 per task). For action-conditioned world modeling, Mira-Action and all baselines are trained for 1 epoch on 50 clean and 500 random demonstrations per task. Action recovery uses the same data, with Wan2.2 and the neural decoders trained for 5 epochs. For policy execution in Sec. 4.5, Wan2.2 and the neural decoder are trained for 5 epochs on 50 clean demonstrations per task. We evaluate policies over 100 trials per task under this clean-to-random (C2R) setting to test generalization to out-of-distribution perturbations.

### S23 · 4.2 Action Decoding across Visual Actions

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS2)

We compare action decoding accuracy across Masked Visual Actions (MVA), robot pointmaps, and CCMs. MVA retains robot RGB pixels using foreground masks; pointmaps store 3D positions in a world frame shared by the head and wrist views; CCMs store canonical surface coordinates. We use ground-truth representations reconstructed through the VAE, excluding video-generation errors. We compare neural decoding of MVA with both neural and solver-based decoding of pointmaps and CCMs. Since pointmaps store posed positions rather than surface identity, correspondence fitting is not applicable, so the pointmap solver uses rendering refinement only.

Table 1 shows that CCMs and pointmaps achieve comparable MAE with neural decoding, while CCMs yield higher replay success (91.4% vs. 89.8%). With solver-based decoding, CCMs achieve substantially lower MAE (0.00367 vs. 0.01055) and higher replay success (93.1% vs. 90.8%), highlighting the benefit of explicit canonical surface correspondence for geometric action recovery.

Table 1: Action decoding from ground-truth visual action representations after VAE reconstruction in RoboTwin2.0. We report action MAE and full-episode replay success.

Representation + decoder

Action MAE \downarrow \pm SEM

Success (%) \uparrow

MVA (neural)

0.02293 ± 0.00073

79.0

Pointmap (solver)

0.01055 ± 0.00028

90.8

Pointmap (neural)

0.01300 ± 0.00053

89.8

CCM (solver)

0.00367 ± 0.00003

93.1

CCM (neural)

0.01315 ± 0.00058

91.4

### S24 · 4.3 Action-Conditioned World Modeling

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS3)

We compare Mira-Action with Wan2.2 image-to-video generation without action conditioning, Ctrl-World [12], MVA [2], and Pointmap under the same training and evaluation settings. MVA, Pointmap, and Mira-Action are initialized from the same pretrained Wan2.2 checkpoint. Table 2 shows that Mira-Action improves all three metrics over image-to-video generation and achieves the highest SSIM (0.8143) and PSNR (27.45 dB), with the best average rank (1.33). These results support more faithful action-conditioned scene prediction. Figure 4(a) qualitatively shows that Mira-Action predicts future scenes more accurately than MVA and Pointmap.

Figure 4: Qualitative comparisons on RoboTwin2.0. (a) Action-conditioned world modeling at the same timestep. Mira-Action generates object poses that better align with the ground truth. (b) Final states after replaying actions recovered from the same observed video. Mira-Action succeeds where RGB Direct Inverse fails.

Table 2: Comparison of action-conditioned world modeling in RoboTwin2.0. LPIPS, SSIM, and PSNR measure fidelity on a common evaluation set. Avg. Rank averages each method’s rank across the three metrics.

Method

LPIPS \downarrow \pm SEM

SSIM \uparrow \pm SEM

PSNR \uparrow \pm SEM

Avg. Rank \downarrow

Image-to-video

0.1658 ± 0.0024

0.7674 ± 0.0027

24.6573 ± 0.0936

4.00

Ctrl-World

0.2019 ± 0.0024

0.7481 ± 0.0030

24.2569 ± 0.0932

5.00

MVA

0.1094 ± 0.0016

0.8094 ± 0.0025

26.6289 ± 0.0946

2.33

Pointmap

0.1159 ± 0.0016

0.8111 ± 0.0026

27.2133 ± 0.0918

2.33

Mira-Action (Ours)

0.1153 ± 0.0016

0.8143 ± 0.0025

27.4462 ± 0.0912

1.33

### S25 · 4.4 Action Recovery from RGB Videos

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS4)

We compare direct RGB-to-action prediction (RGB Direct Inverse) with recovery through predicted CCMs (CCM Inverse with neural decoder), using the same observed videos and action space. Replay success measures task completion after executing each recovered episode.

CCM Inverse reduces MAE from 0.02229 to 0.01653 and improves replay success from 78.5% to 88.5% (Table 3), supporting CCMs as an effective intermediate for accurate action recovery. Figure 4(b) shows a successful Mira-Action replay where RGB Direct Inverse fails.

Table 3: Comparison of action recovery from RGB videos in RoboTwin2.0. Success is measured by replaying the full recovered action sequence for each episode in simulation. GT Action replay uses the recorded expert actions.

Inverse pipeline

Action MAE \downarrow \pm SEM

Success (%) \uparrow

GT Action replay

–

93.0

RGB Direct Inverse

0.02229 ± 0.00073

78.5

CCM Inverse (Mira-Action)

0.01653 ± 0.00071

88.5

### S26 · 4.5 Joint Video-Action Generation and Execution

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS5)

We evaluate original Wan2.2 initialization and robot-pretrained Wan2.2 initialization from OpenWAM Foundation [39]. Within each setting, Mira-Action’s neural and solver variants share the same video backbone.

### S27 · Comparison of visual action representations.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS5.SSS0.Px1)

We compare MVA, Pointmap, and CCMs with matched architectures, initialization, training, and evaluation settings. Mira-Action (neural) achieves 48.1% success versus 25.5% for MVA and 31.9% for Pointmap (Table 4), suggesting that CCMs better support the adaptation of pretrained video backbones for robot action prediction. Mira-Action (solver) achieves 35.5%, outperforming these baselines without additional decoder training.

### S28 · Comparison with WAM policies.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS5.SSS0.Px2)

Table 4 also compares Mira-Action with WAM policies, including Fast-WAM [45], X-WAM [11], and OpenWAM. With robot pretraining, Mira-Action (neural) surpasses OpenWAM (45.1%) by 3.0 percentage points. Without robot pretraining, both Mira-Action variants also outperform the corresponding WAM baselines. Together, these results support improved generalization to OOD perturbations under both initialization settings.

Table 4: Policy success rates (%) on eight RoboTwin2.0 tasks in randomized scenes. The first two blocks compare methods without and with robot-data pretraining, respectively, under clean-to-random setting. The final block compares two decoders with the same generator after additional RGB-CCM pretraining. Mira-Action achieves the best performance among evaluated visual action representations and remains competitive with state-of-the-art world action models.

Method

Adjust

Bottle

Beat Block

Hammer

Click

Bell

Dump Bin

Bigbin

Move Playing

Card Away

Lift

Pot

Place Burger

Fries

Place Can

Basket

Overall

w/o robot pretrain

Fast-WAM [45]

0.0

0.0

7.0

0.0

0.0

0.0

0.0

0.0

0.9

AHA-WAM [5]

0.0

0.0

19.0

27.0

0.0

0.0

0.0

2.0

6.0

Mira-Action (solver)

7.0

4.0

51.0

15.0

6.0

5.0

17.0

3.0

13.5

Mira-Action (neural)

68.0

16.0

38.0

26.0

18.0

4.0

29.0

6.0

25.6

w/ robot pretrain

X-WAM [11]

13.0

21.0

52.0

40.0

11.0

0.0

36.0

15.0

23.5

WorldScape Policy 2.0 [29]

40.0

27.0

94.0

74.0

40.0

0.0

51.0

10.0

42.0

4D-WAM [43]

36.0

28.0

77.0

57.0

35.0

9.0

72.0

51.0

45.6

OpenWAM [39]

60.0

28.0

65.0

64.0

47.0

4.0

48.0

45.0

45.1

MVA (neural)

40.0

20.0

31.0

16.0

37.0

5.0

51.0

4.0

25.5

Pointmap (solver)

46.0

11.0

35.0

13.0

17.0

1.0

5.0

2.0

16.3

Pointmap (neural)

45.0

14.0

47.0

27.0

29.0

16.0

55.0

22.0

31.9

Mira-Action (solver)

71.0

6.0

79.0

34.0

53.0

1.0

29.0

11.0

35.5

Mira-Action (neural)

75.0

50.0

61.0

46.0

52.0

16.0

62.0

23.0

48.1

w/ additional RGB-CCM pretraining (Sec. 4.9)

Mira-Action (solver)

83.0

71.0

73.0

63.0

88.0

33.0

67.0

40.0

64.75

Mira-Action (neural)

86.0

40.0

66.0

69.0

85.0

37.0

81.0

22.0

60.75

### S29 · 4.6 Cross-Embodiment Action Representations

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS6)

We compare OpenWAM [39], which predicts end-effector (EEF) poses, with Mira-Action, which decodes CCMs using a geometric solver. Both methods start from Wan2.2 and train for five epochs on 50 clean demonstrations per robot for each task. We evaluate each task on 100 random RoboTwin2.0 scenes per robot.

### S30 · Multi-embodiment training.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS6.SSS0.Px1)

We jointly train on Place Burger Fries across five robots. Mira-Action outperforms OpenWAM on all five, averaging 33.2% success compared with 2.0% (Table 5(a)). These results suggest that CCMs provide an effective shared action representation for learning a single policy across robots.

### S31 · Zero-shot generalization.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS6.SSS0.Px2)

We evaluate on three tasks: Place Burger Fries, Click Bell and Dump Bin Bigbin. For each task, we hold out either Aloha-AgileX or Piper and train on the other four robots. At test time, the solver uses the held-out robot’s geometry, kinematics, and camera calibration without training a new action decoder.

Averaged over the three tasks in Table 5(b), Mira-Action scores 29.7% on Aloha-AgileX and 13.0% on Piper, compared with 11.3% and 2.7% for OpenWAM. The consistent gains across both held-out robots highlight Mira-Action’s potential for zero-shot transfer to unseen embodiments.

Table 5: Cross-embodiment success rates (%) for OpenWAM (EEF) and Mira-Action (CCM).

(a) Joint training ( 5\!\rightarrow\!5 ) on Place Burger Fries

Embodiment

OpenWAM

Mira-Action

Aloha-AgileX

3.0

46.0

Piper

0.0

52.0

Franka-Panda

3.0

38.0

UR5-WSG

1.0

8.0

ARX-X5

3.0

22.0

Overall

2.0

33.2

(b) Zero-shot transfer ( 4\!\rightarrow\!1 )

Aloha-AgileX

Piper

Task

EEF

CCM

EEF

CCM

Place Burger Fries

6.0

22.0

0.0

3.0

Click Bell

11.0

43.0

2.0

24.0

Dump Bin Bigbin

17.0

24.0

6.0

12.0

Overall

11.3

29.7

2.7

13.0

### S32 · 4.7 Real-World Experiments

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS7)

To evaluate joint video-action generation for real-world policy execution, we evaluate Mira-Action with neural action decoding on a Unitree G1-D robot in two task settings (Figure 5), with 10 trials per task. Mira-Action’s Wan2.2 backbone and neural decoder, as well as Fast-WAM, are each trained for five epochs on 50 expert trajectories per task. Visual robustness: The robot picks up an apple and places it in a basket. Training demonstrations contain only the target apple on the table, while test scenes include other fruits as task-irrelevant distractors. Spatial generalization: The robot picks up a cup, with its position varied at test time to assess generalization across target locations.

As shown in Figure 5, Mira-Action outperforms Fast-WAM [45] in both settings, improving success from 40.0% to 80.0% for visual robustness and from 20.0% to 70.0% for spatial generalization. These results suggest stronger robustness to out-of-distribution perturbations in real-world manipulation.

Figure 5: Real-world evaluation on Unitree G1-D. Left: Two real-world task settings testing visual robustness and spatial generalization. Right: success rates over 10 trials per method and setting. Mira-Action outperforms Fast-WAM in both settings.

### S33 · Effect of joint RGB-CCM generation.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS8.SSS0.Px1)

For policy execution, generating CCMs alone is sufficient to obtain executable actions through the action decoder. We compare this variant with joint RGB-CCM generation, keeping the conditioning inputs, Wan2.2 initialization, training data, prediction horizon, and trained neural decoder fixed.

As shown in Table 6(a), joint generation improves foreground Mask IoU against ground-truth CCMs at matched timesteps from 0.8004 to 0.8183. This suggests that jointly modeling scene and object dynamics helps predict robot motion consistent with the demonstrated task. Average C2R success across eight tasks also increases from 43.1% to 48.1%, suggesting that improved CCM generation translates into better decoded actions.

### S34 · Effect of solver components.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS8.SSS0.Px2)

We compare coarse initialization alone, fine refinement initialized from the previous frame, and the full two-stage solver (Table 6(b)). The results show that fine refinement is key to successful execution, while coarse initialization adds a modest gain.

Table 6: Ablations on eight RoboTwin2.0 tasks under C2R evaluation. (a) Joint generation: foreground Mask IoU and average policy success. (b) Solver components: policy success.

(a) Joint generation

Generation

Mask IoU \uparrow \pm SEM

Success (%) \uparrow

CCM only

0.8004 ± 0.0015

43.1

RGB + CCM

0.8183 ± 0.0012

48.1

(b) Solver components

Solver variant

Success (%) \uparrow

Coarse initialization only

3.3

Previous-frame init. + refinement

33.9

Full solver

35.5

Table 7: RGB-CCM pretraining data for Mira-Action. We use DROID demonstrations with PointWorld [14] calibration and AgiBot World Beta tabletop episodes with DreamTrue [21] calibration for all cameras. Fraction is the percentage of windows from each source.

Retained data

Training windows

Source

Domain

Arms

Views per window

Episodes

Frames

Hours

Count

Fraction (%)

DROID

Real

1

External + wrist

35,758

10,447,039

290.20

2,602,738

50.25

AgiBot World Beta

Real

2

Head + two wrists

4,140

4,733,590

87.66

1,174,093

22.67

TableVerse (Franka)

Simulation

1

External + wrist

23,804

3,615,595

100.43

898,005

17.34

TableVerse (ALOHA)

Simulation

2

Head + two wrists

15,698

2,034,362

48.48

504,637

9.74

Total

79,400

20,830,586

526.77

5,179,473

100.00

### S35 · Effect of CCM prediction quality on solver success.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS8.SSS0.Px3)

Across 800 episodes, we compare generated CCMs with expert-trajectory CCMs at matched timesteps, up to expert completion. Failed solver rollouts have lower foreground IoU (0.7629 vs. 0.8634) and higher normalized L1 error (0.1674 vs. 0.1078) than successful ones. This suggests CCM prediction quality is a bottleneck, highlighting the importance of accurate CCM prediction.

### S36 · 4.9 Multi-Embodiment RGB-CCM Pretraining

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS9)

To explore Mira-Action’s scalability, we pretrain on 79,400 episodes for joint RGB-CCM prediction.

### S37 · Pretraining data.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS9.SSS0.Px1)

To encourage generalization across robots and scenes, we extend cross-embodiment training to both real and simulated trajectories (Table 7). Our real-world data include 35,758 successful single-arm DROID [16] episodes with PointWorld [14] calibration for two external cameras and one wrist camera. For dual-arm manipulation, we select 4,140 AgiBot World Beta [1] tabletop episodes with DreamTrue [21] calibration for the head and both wrist cameras.

To diversify object layouts, we use 3,992 TableVerse [36] scenes to generate manipulation trajectories for Franka and ALOHA in MuJoCo [32]. From two tabletop views and an object list, GPT-6.2 Astra proposes manipulation tasks. We vary object positions and use inverse kinematics to plan action trajectories and retain 39,502 episodes.

### S38 · Aligning canonical poses across embodiments.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS9.SSS0.Px2)

To facilitate the learning of shared motion patterns across embodiments, we align each robot’s rest pose with ALOHA’s when computing canonical coordinates (Eq. 1). This alignment assigns similar CCM colors to corresponding robot parts, encouraging the model to transfer motion knowledge across embodiments. Franka’s single arm aligns with ALOHA’s left arm. For dual-arm robots, we align both arms with their counterparts. We match arm and gripper orientations as closely as geometry and joint limits allow.

### S39 · Window sampling.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS9.SSS0.Px3)

For each trajectory, we draw an initial offset uniformly from \{0,1,2,3\} frames. Each window contains nine frames ( t,t+4,\ldots,t+32 ). We use a window stride of four to reduce training time per epoch while retaining nearly the same temporal coverage of each trajectory as a stride of one. DROID provides two external views and one wrist view per episode. To reduce training cost while preserving viewpoint diversity, we retain the wrist view and sample one external view uniformly at random for each window. Each external view appears in roughly half of the DROID windows. We shuffle all 5,179,473 windows without reweighting sources.

### S40 · Pretraining.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS9.SSS0.Px4)

We initialize Wan2.2 from OpenWAM Foundation [39] and pretrain it for one epoch on 32 NVIDIA A800 GPUs. We use FSDP [46] with hybrid sharding and a global batch size of 1,344.

### S41 · Policy performance after pretraining.

[原文定位](https://arxiv.org/html/2612.36781v1#S4.SS9.SSS0.Px5)

We finetune the pretrained backbone for five epochs on 50 clean demonstrations per RoboTwin2.0 task. Compared with direct finetuning from OpenWAM Foundation, success rises from 48.1% to 60.75% with the neural decoder and from 35.5% to 64.75% with the solver (Table 4). These gains suggest that Mira-Action can benefit from larger-scale RGB-CCM pretraining. Surprisingly, the solver’s overall success rate now exceeds that of the neural decoder by 4.0 points. We hypothesize that the pretrained video backbone can generalize to new scenes and predict accurate CCMs from the initial observation. The solver can exploit this generalization by recovering actions directly from the predicted surface correspondences and robot kinematics, whereas the neural decoder may favor motions common in its training data.

### S42 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.36781v1#S5)

We presented Mira-Action, a visual action representation that encodes robot motion as pixel-aligned canonical coordinate maps (CCMs) in a normalized canonical robot space. By encoding actions in pixel space, Mira-Action enables pretrained video models to support robotic world modeling. Mira-Action improves performance in action-conditioned world modeling, action recovery from videos, and policy execution through joint video-action prediction by providing a geometric representation with consistent surface correspondence. By decoding generated CCMs with a neural decoder or an optimization-based solver, Mira-Action can also serve as a policy, with the solver requiring no additional action-decoder training. Experiments on RoboTwin2.0 and real-world tasks demonstrate its effectiveness under out-of-distribution perturbations. Further RGB-CCM pretraining experiments suggest that Mira-Action is scalable.

### S43 · References

[原文定位](https://arxiv.org/html/2612.36781v1#bib)

[1]

AgiBot-World-Contributors, Q. Bu, J. Cai, L. Chen, et al. (2025)

AgiBot World Colosseo: a large-scale manipulation platform for scalable and intelligent embodied systems.

arXiv preprint arXiv:2503.06669.

Cited by: §4.9.

[2]

H. Alzayer, W. Huang, H. Chen, C. Luey, L. Zhang, M. Agrawala, G. Wetzstein, L. Fei-Fei, Y. Du, J. Wu, and J. Huang (2026)

Masked visual actions for unified world modeling.

arXiv preprint arXiv:2607.19343.

Cited by: §1,

§2,

§2,

§4.3.

[3]

H. Bi, H. Tan, S. Xie, Z. Wang, S. Huang, H. Liu, R. Zhao, Y. Feng, C. Xiang, Y. Rong, et al. (2026)

Motus: a unified latent action world model.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §2.

[4]

J. Bruce, M. D. Dennis, A. Edwards, J. Parker-Holder, Y. Shi, E. Hughes, M. Lai, A. Mavalankar, R. Steigerwald, C. Apps, et al. (2024)

Genie: generative interactive environments.

In Forty-first international conference on machine learning (ICML),

Cited by: §1,

§2.

[5]

J. Cai, L. Ling, S. Chu, Z. Liu, J. Kang, Z. Liang, W. Xu, Y. Mao, W. Zhang, X. Yang, R. Ying, R. Zheng, and Y. Mu (2026)

AHA-wam:asynchronous horizon-adaptive world-action modeling with observation-guided context routing.

arXiv preprint arXiv:2606.09811.

Cited by: §2,

Table 4.

[6]

T. Chen, Z. Chen, B. Chen, Z. Cai, Y. Liu, Z. Li, Q. Liang, X. Lin, Y. Ge, Z. Gu, et al. (2025)

RoboTwin 2.0: a scalable data generator and benchmark with strong domain randomization for robust bimanual robotic manipulation.

arXiv preprint arXiv:2506.18088.

Cited by: §1,

§4.1.

[7]

Y. Chen, P. Li, J. Yang, K. He, X. Wu, Y. Xu, K. Wang, J. Liu, N. Liu, Y. Huang, et al. (2026)

Bridgev2w: bridging video generation models to embodied world models via embodiment masks.

arXiv preprint arXiv:2602.03793.

Cited by: §1,

§2.

[8]

C. Chi and S. Song (2021)

Garmentnets: category-level pose estimation for garments via canonical space shape completion.

In Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV),

Cited by: §2.

[9]

Y. Du, S. Yang, B. Dai, H. Dai, O. Nachum, J. Tenenbaum, D. Schuurmans, and P. Abbeel (2023)

Learning universal policies via text-guided video generation.

Advances in neural information processing systems (NeurIPS).

Cited by: §2.

[10]

R. A. Güler, N. Neverova, and I. Kokkinos (2018)

DensePose: dense human pose estimation in the wild.

In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §2.

[11]

J. Guo, Q. Li, P. Li, Z. Chen, N. Sun, Y. Su, H. Wang, Y. Zhang, X. Li, and H. Liu (2026)

Unified 4d world action modeling from video priors with asynchronous denoising.

arXiv preprint arXiv:2604.26694.

Cited by: §4.5,

Table 4.

[12]

Y. Guo, L. X. Shi, J. Chen, and C. Finn (2026)

Ctrl-world: a controllable generative world model for robot manipulation.

In The Fourteenth International Conference on Learning Representations (ICLR),

Cited by: §2,

§4.3.

[13]

Y. Hu, Y. Guo, P. Wang, X. Chen, Y. Wang, J. Zhang, K. Sreenath, C. Lu, and J. Chen (2025)

Video prediction policy: a generalist robot policy with predictive visual representations.

In Forty-second International Conference on Machine Learning (ICML),

Cited by: §2.

[14]

W. Huang, Y. Chao, A. Mousavian, M. Liu, D. Fox, K. Mo, and L. Fei-Fei (2026)

PointWorld: scaling 3d world models for in-the-wild robotic manipulation.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §4.9,

Table 7.

[15]

J. Jang, S. Ye, Z. Lin, J. Xiang, J. Bjorck, Y. Fang, F. Hu, S. Huang, K. Kundalia, Y. Lin, L. Magne, A. Mandlekar, A. Narayan, Y. L. Tan, G. Wang, J. Wang, Q. Wang, Y. Xu, X. Zeng, K. Zheng, R. Zheng, M. Liu, L. Zettlemoyer, D. Fox, J. Kautz, S. Reed, Y. Zhu, and L. Fan (2025)

DreamGen: unlocking generalization in robot learning through video world models.

In 9th Annual Conference on Robot Learning (CoRL),

Cited by: §2,

§3.4,

§4.1.

[16]

A. Khazatsky et al. (2024)

DROID: a large-scale in-the-wild robot manipulation dataset.

arXiv preprint arXiv:2403.12945.

Cited by: §4.9.

[17]

B. Kim, T. Kim, H. Cha, and H. Joo (2026)

Robot-factored world models via robot rendering.

arXiv preprint arXiv:2607.22535.

Cited by: §2.

[18]

M. J. Kim, Y. Gao, T. Lin, Y. Lin, Y. Ge, G. Lam, P. Liang, S. Song, M. Liu, C. Finn, and J. Gu (2026)

Cosmos policy: fine-tuning video models for visuomotor control and planning.

In The Fourteenth International Conference on Learning Representations (ICLR),

Cited by: §2.

[19]

N. Kulkarni, A. Gupta, D. F. Fouhey, and S. Tulsiani (2020)

Articulation-aware canonical surface mapping.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §2.

[20]

N. Kulkarni, A. Gupta, and S. Tulsiani (2019)

Canonical surface mapping via geometric cycle consistency.

In Proceedings of the IEEE/CVF international conference on computer vision (ICCV),

Cited by: §2.

[21]

J. Li, R. Li, Y. Liu, X. Liu, M. Sun, H. Pan, M. Xu, L. Fan, and Z. Zhang (2026)

DreamTrue: action-faithful robot world model with counterfactual post-training.

arXiv preprint arXiv:2610.12468.

Cited by: §4.9,

Table 7.

[22]

S. Li, Y. Gao, D. Sadigh, and S. Song (2025)

Unified Video Action Model.

In Proceedings of Robotics: Science and Systems (RSS),

External Links: Document

Cited by: §2.

[23]

X. Li, H. Wang, L. Yi, L. J. Guibas, A. L. Abbott, and S. Song (2020)

Category-level articulated object pose estimation.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §2.

[24]

Y. Lipman, R. T. Q. Chen, H. Ben-Hamu, M. Nickel, and M. Le (2022)

Flow matching for generative modeling.

arXiv preprint arXiv:2210.02747.

Cited by: §3.3.

[25]

Y. Miao, H. Yin, Z. Liu, T. Xi, X. Pang, Q. Shou, Z. Wang, B. Gu, H. Wang, G. Zhang, P. Wan, and S. Guo (2026)

UniWAVE: unifying world as video for embodied intelligence.

arXiv preprint arXiv:2612.11656.

Cited by: §2.

[26]

P. Niu, Y. Xie, R. Peng, H. Zhao, and K. Liu (2026)

SkelWAM: a skeleton-guided world-action model for zero-shot cross-embodiment manipulation.

arXiv preprint arXiv:2609.21983.

Cited by: §2.

[27]

NVIDIA et al. (2025)

Cosmos world foundation model platform for physical ai.

arXiv preprint arXiv:2501.03575.

Cited by: §1,

§2.

[28]

W. Peebles and S. Xie (2023)

Scalable diffusion models with transformers.

In 2023 IEEE/CVF International Conference on Computer Vision (ICCV),

Cited by: §3.3.

[29]

H. Su, Z. Liu, X. Jin, H. Dou, C. Hu, B. Li, Z. Liu, R. Xu, J. Fang, X. Zhang, Z. Yang, X. Yang, C. Gao, J. Yan, Y. Li, and W. Wu (2026)

WorldScape policy 2.0: empowering steerable world action modeling with reasoning-augmented memory.

arXiv preprint arXiv:2607.18840.

Cited by: Table 4.

[30]

Y. Sun, Z. Huang, Y. Niu, L. Ma, Y. Cao, Y. Ma, and X. Qi (2026)

Stereo world model: camera-guided stereo video generation.

arXiv preprint arXiv:2603.17375.

Cited by: §2.

[31]

Y. Sun, T. Liu, Z. Huang, Y. Huang, X. Lyu, Z. Yang, Z. Zou, Y. Guo, Y. Cao, and X. Qi (2026)

Mira-scene: pixel-aligned layouts for generative 3d scene reconstruction.

arXiv preprint arXiv:2609.23796.

Cited by: §2.

[32]

E. Todorov, T. Erez, and Y. Tassa (2012)

MuJoCo: a physics engine for model-based control.

In 2012 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS),

Cited by: §4.9.

[33]

M. Tong, H. Jiang, Q. Feng, L. Liu, and J. Gu (2026)

PointAction: 3d points as universal action representations for robot control.

arXiv preprint arXiv:2606.03943.

Cited by: §1,

§2,

§2.

[34]

M. Tschannen, A. Gritsenko, X. Wang, M. F. Naeem, I. Alabdulmohsin, N. Parthasarathy, T. Evans, L. Beyer, Y. Xia, B. Mustafa, et al. (2025)

Siglip 2: multilingual vision-language encoders with improved semantic understanding, localization, and dense features.

arXiv preprint arXiv:2502.14786.

Cited by: §3.4.

[35]

Wan Team et al. (2025)

Wan: open and advanced large-scale video generative models.

arXiv preprint arXiv:2503.20314.

Cited by: §1,

§2,

§4.1.

[36]

B. Wang, Y. Zhang, X. Xue, X. Song, and Y. Sun (2026)

TableVerse: a large-scale tabletop dataset with real-world grounded layouts for generalizable manipulation.

arXiv preprint arXiv:2607.21017.

Cited by: §4.9.

[37]

H. Wang, S. Sridhar, J. Huang, J. Valentin, S. Song, and L. J. Guibas (2019)

Normalized object coordinate space for category-level 6d object pose and size estimation.

In 2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 2637–2646.

Cited by: §2,

§3.2.

[38]

Y. Wang, C. Wen, H. Guo, S. Peng, M. Qin, H. Bao, X. Zhou, and R. Hu (2025)

Precise action-to-video generation through visual action prompts.

In 2025 IEEE/CVF International Conference on Computer Vision (ICCV),

Cited by: §2.

[39]

Y. Wang, S. Huang, M. Li, C. Zhang, J. Liang, W. Jin, Y. Chen, X. Chi, D. Zhou, Q. Yu, Y. Wang, Y. Rui, S. Yao, Z. Yuan, Z. Shen, K. Zhu, Z. Zhu, N. Gao, X. Chi, G. He, S. Zhang, H. Dong, L. Shao, and H. Zhao (2026)

OpenWAM: an open, modular exploration towards systematic world-action model pretraining.

arXiv preprint arXiv:2609.07398.

Cited by: §1,

§2,

§4.5,

§4.6,

§4.9,

Table 4.

[40]

Y. Weng, H. Wang, Q. Zhou, Y. Qin, Y. Duan, Q. Fan, B. Chen, H. Su, and L. J. Guibas (2021)

CAPTRA: category-level pose tracking for rigid and articulated objects from point clouds.

In Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV),

Cited by: §2.

[41]

H. Wu, Y. Jing, C. Cheang, G. Chen, J. Xu, X. Li, M. Liu, H. Li, and T. Kong (2024)

Unleashing large-scale video generative pre-training for visual robot manipulation.

In International Conference on Learning Representations (ICLR),

Cited by: §2.

[42]

M. Xu, T. Zhang, T. Liu, Z. Chen, X. Han, and Z. Liu (2026)

Kinema4d: kinematic 4d world modeling for spatiotemporal embodied simulation.

arXiv preprint arXiv:2603.16669.

Cited by: §1,

§2.

[43]

L. Yang, W. Song, X. Wang, P. Sheng, Z. Fang, Z. Zhou, J. He, H. Yan, J. Chen, N. Sun, Q. Sun, P. Wang, L. Liu, Y. Wang, Y. Gao, F. Dayoub, and H. Li (2026)

4D-wam: infusing spatiotemporal awareness into world action models through trajectory fields.

arXiv preprint arXiv:2608.08023.

Cited by: Table 4.

[44]

S. Ye, Y. Ge, K. Zheng, S. Gao, S. Yu, G. Kurian, S. Indupuru, Y. L. Tan, C. Zhu, J. Xiang, A. Malik, K. Lee, W. Liang, N. Ranawaka, J. Gu, Y. Xu, G. Wang, F. Hu, A. Narayan, J. Bjorck, J. Wang, G. Kim, D. Niu, R. Zheng, Y. Xie, J. Wu, Q. Wang, R. Julian, D. Xu, Y. Du, Y. Chebotar, S. Reed, J. Kautz, Y. Zhu, L. ”. Fan, and J. Jang (2026)

World action models are zero-shot policies.

arXiv preprint arXiv:2602.15922.

Cited by: §2.

[45]

T. Yuan, Z. Dong, Y. Liu, and H. Zhao (2026)

Fast-wam: do world action models need test-time future imagination?.

arXiv preprint arXiv:2603.16666.

Cited by: §4.5,

§4.7,

Table 4.

[46]

Y. Zhao, A. Gu, R. Varma, L. Luo, C. Huang, M. Xu, L. Wright, H. Shojanazeri, M. Ott, S. Shleifer, A. Desmaison, C. Balioglu, P. Damania, B. Nguyen, G. Chauhan, Y. Hao, A. Mathews, and S. Li (2023)

PyTorch FSDP: experiences on scaling fully sharded data parallel.

Proceedings of the VLDB Endowment.

Cited by: §4.9.

[47]

H. Zhen, Z. Gao, Q. Sun, Y. Zhao, Y. Yang, Y. Du, P. Guo, T. Wang, Y. Qiao, and C. Gan (2026)

Action images: end-to-end policy learning via multiview video generation.

arXiv preprint arXiv:2604.06168.

Cited by: §2.

[48]

C. Zhu, R. Yu, S. Feng, B. Burchfiel, P. Shah, and A. Gupta (2025)

Unified world models: coupling video and action diffusion for pretraining on large robotic datasets.

arXiv preprint arXiv:2504.02792.

Cited by: §1.

[49]

F. Zhu, H. Wu, S. Guo, Y. Liu, C. Cheang, and T. Kong (2025)

Irasim: a fine-grained world model for robot manipulation.

In 2025 IEEE/CVF International Conference on Computer Vision (ICCV),

Cited by: §2.

[50]

X. Zhu, J. Xu, Y. Guo, X. Wu, Y. Sun, X. Ren, J. Sun, Y. Dai, and X. Ju (2026)

Dream4ACT: a shared visual action interface for multi-embodiment video-action modeling.

arXiv preprint arXiv:2609.40153.

Cited by: §2.
