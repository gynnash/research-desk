---
schema_version: 1
kind: original_snapshot
title: 'EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations'
source_id: paper-4af52657-22d7-4f6c-8ab5-9666f549b6b6
source: arXiv
authors:
- Cho, Kyungwon
- Kim, Byungjun
- Wang, Shengze
- Kim, Taeksoo
- Cha, Hyunsoo
- Trevithick, Alex
- De Mello, Shalini
- Joo, Hanbyul
published_at: '2026-12-22'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.37754v1
captured_at: '2026-12-23T13:46:49.208133+00:00'
content_sha256: bc1c5fb2a8994451618c17a62311e276069ee8530b2f05183f278e44e9d8d975
coverage: full_text
research_coverage: full_text
---

# EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.37754v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.37754v1)；响应 SHA-256：`f78791e0950ac962eee14f011065551af43ae0a6a0735cc6eed4f00e3b98c6ab`；抓取时间：2026-12-23T13:45:55.124774+00:00。
- [text/html](https://arxiv.org/html/2612.37754v1)；响应 SHA-256：`d0cead7714bd88108cde8402ccbb22621dc37b0e8466a3fa0c1f7b4736db4c2f`；抓取时间：2026-12-23T13:45:59.907331+00:00。

## 抽取正文

### S1 · EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations

[原文定位](https://arxiv.org/html/2612.37754v1)

Kyungwon Cho

Affiliation: Seoul National University

Byungjun Kim

Affiliation: Seoul National University

Shengze Wang

Affiliation: NVIDIAhttps://kyungwoncho.github.io/EgoUniVerse/

Taeksoo Kim

Affiliation: Seoul National University

Hyunsoo Cha

Affiliation: Seoul National University

Affiliation: NVIDIAhttps://kyungwoncho.github.io/EgoUniVerse/

Alex Trevithick

Affiliation: NVIDIAhttps://kyungwoncho.github.io/EgoUniVerse/

Shalini De Mello

Affiliation: NVIDIAhttps://kyungwoncho.github.io/EgoUniVerse/

Hanbyul Joo

Affiliation: Seoul National University

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.37754v1#abstract1)

In an egocentric video, the wearer’s motion shapes both the camera trajectory and the visual observations, inherently coupling video, camera, and full-body motion.

We present EgoUniVerse, a unified egocentric world model that jointly models video, metric head-camera trajectory, and gravity-aligned full-body motion.

A single model handles three tasks: it generates all three signals from only a first frame and a text prompt, recovers camera and body motion from a video alone, and synthesizes video that follows a given camera and body motion.

Our key idea is to represent camera and body pose as video-like 2D maps. We introduce a canonical body map that stores the full body, including the parts outside the view, and process the maps with an embodied tower coupled to a pretrained video transformer to leverage its strong priors.

We further apply flow matching on the manifold of camera and body poses, tightly coupling the three signals through these maps.

On NymeriaPlus and Ego-Exo4D, EgoUniVerse outperforms specialized estimators and video generators in reconstruction and simulation and generates consistent video, camera, and body motion.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.37754v1#S1)

Video generation models have advanced rapidly and now serve as the foundation for world models that predict how a scene evolves [25, 7, 8, 5, 1, 56]. In egocentric video [20, 21, 53], the wearer’s motion changes both the viewpoint and the scene, and the video in turn carries evidence of that motion. The video, the camera trajectory, and the full-body motion are thus inherently coupled. We ask whether a single world model can capture this coupling, learning the three signals jointly and generating the missing ones from whichever are given [4, 93, 45, 40].

Existing approaches capture only parts of this coupling. Human motion estimators recover body motion from egocentric video but do not generate video [85, 59, 52, 23, 13], and many require a metric head trajectory as input [85, 59, 13]. Body-conditioned video models generate video from a given motion but do not recover motion from video [3, 58, 73]. Chaining these models inherits the inputs each one requires and the errors each one makes. Recent world models generate video together with camera and wrist actions but omit full-body motion [56]. EgoTwin [81] jointly generates egocentric video and full-body motion, but requires a known initial body pose, which is not directly observable since most of the wearer remains outside the view.

In this paper, we present EgoUniVerse, a unified egocentric world model that jointly models video, metric head-camera trajectory, and gravity-aligned full-body motion (). A single model generates all three signals from only a first frame and a text prompt (joint generation), recovers the camera and body motion from an input video (reconstruction), and synthesizes video that follows a given camera and body motion (simulation). In joint generation and reconstruction, it infers metric scale, gravity direction, and the initial body pose from visual input alone.

A key challenge in building such a model is to jointly represent video, camera, and full-body motion while leveraging the strong priors of pretrained video models. Video is a dense grid of pixels, whereas camera and body poses are traditionally represented as compact parameter vectors [3, 58, 81], making them difficult to couple tightly with the video. Our key idea is to represent camera and body motion as video-like 2D maps. A camera raymap [27, 34] encodes the viewing ray of each pixel, while an egocentric body rendering [39] aligns the visible body with the video. However, most of the wearer’s body remains outside the egocentric view. We therefore introduce a canonical body map that represents the entire body, visible or not, as position and normal maps in a fixed, human-shaped layout. We process these maps with an embodied tower initialized from and coupled to the pretrained video transformer. This extends the video model’s spatiotemporal priors to camera and full-body motion, including the parts outside the view.

Video-like maps alone, however, do not guarantee tight coupling. Since our maps bypass the video VAE to preserve metric accuracy, directly applying flow matching to them would add independent noise to each map value. Yet each frame holds over a million such values determined by fewer than a hundred pose parameters. We find that this noise leaves the clean poses easily recoverable from the noisy maps even at high noise levels, since it averages out over this redundancy [31, 18]. The model can then denoise the maps without the video. We show that flow matching on the pose manifold [11] removes this shortcut. With the noise added to the poses and the maps rendered from the noisy poses, the maps no longer reveal the clean poses, and the model must rely on the video. Together, pixel alignment, pretrained video priors, and pose-manifold flow matching tightly couple video, camera, and full-body motion within a single model.

On NymeriaPlus [16] and Ego-Exo4D [21], EgoUniVerse outperforms specialized estimators and video generators in reconstruction and simulation, halving the world-frame joint error of the best existing estimator, and generates consistent video, camera, and body motion.

In summary, our contributions are as follows. (1) To the best of our knowledge, EgoUniVerse is the first unified egocentric world model that jointly generates video, metric head-camera trajectory, and gravity-aligned full-body motion from visual input alone, and it also performs reconstruction and simulation. (2) We introduce a canonical body map that represents the entire body, visible or not, as a video-like 2D map, and an embodied tower that extends pretrained video priors to camera and full-body motion. (3) We show that independent per-pixel noise lets a model denoise such maps without the video, and that flow matching on the pose manifold removes this shortcut and, together with the video-like maps, tightly couples the three signals. (4) We refit the NymeriaPlus SMPL-H labels to the videos, reducing the median exocentric re-projection error from 26.3 to 7.2 pixels, and will release them.

Figure 2: Overview. EgoUniVerse represents the camera as a raymap \mathbf{X}_{C} and the body as an egocentric rendering \mathbf{X}_{R} and a canonical body map \mathbf{X}_{B} (left). An embodied tower coupled to the video tower processes these maps (middle). Since independent noise on the maps leaves the pose readable, we add noise to the camera and body poses and render the maps from the noisy poses (bottom right). Each step projects the predicted map velocities \hat{\mathbf{U}}_{C} and \hat{\mathbf{U}}_{B} to a pose velocity and re-noises the resulting clean pose (top right).

### S4 · Egocentric Motion and World Models

[原文定位](https://arxiv.org/html/2612.37754v1#S2.SS0.SSS0.Px1)

Motion estimators recover the full body from head-mounted cameras, headsets, and other wearable sensors [43, 85, 59, 30, 14, 24, 83, 41, 13, 33], and recent methods also reconstruct the scene and camera from egocentric video [52, 23, 60]. These estimators do not generate video, and many require a metric, gravity-aligned head trajectory as input. Egocentric world models predict future frames from given body motion [3, 58, 22, 73, 47, 72] or from hand and camera actions [39, 26, 10, 82], using the action only as an input. We instead unify reconstruction and generation within a single model, recovering the metric head-camera trajectory and gravity-aligned full-body motion from the video alone.

### S5 · Unified Generation of Video and Motion

[原文定位](https://arxiv.org/html/2612.37754v1#S2.SS0.SSS0.Px2)

Unified diffusion models [4] such as UWM [93], UVA [45], Cosmos Policy [40], and Cosmos 3 [56], on which we build, model video and robot or wrist actions in one network through per-modality noise levels or masks. Closer to our setting, EgoM2P [42] unifies egocentric RGB, camera motion, depth, and gaze, and GENMO [44] unifies human motion estimation and generation, but neither generates video together with body motion. EchoMotion [84] does so for third-person video and EgoTwin [81] for egocentric video, but EgoTwin requires an initial body pose. In contrast, our model jointly generates egocentric video, camera trajectory, and full-body motion with no initial body pose.

### S6 · Pixel-Aligned Representations

[原文定位](https://arxiv.org/html/2612.37754v1#S2.SS0.SSS0.Px3)

Pixel-aligned maps condition generators on the camera, as raymaps [27, 19, 2] or rendered point clouds [9], and on body, hand, and robot motion, as rendered maps [95, 39, 78, 80, 38]. Recent models also generate such maps jointly with RGB, for geometry [89, 50], the camera [94, 34], and the body [91]. Among them, Rays as Pixels rescales metric rays to the input range of the video VAE, whose bounded range and reconstruction error limit metric accuracy. Since most of the wearer is out of view, egocentric models encode the body as pose vectors [3, 58, 81] or render only the part in view [39, 10, 82]. Our maps instead bypass the VAE and keep their metric values, and we represent the entire body, visible or not, as a video-like canonical body map rather than a vector.

### S7 · Generation on Pose Manifolds

[原文定位](https://arxiv.org/html/2612.37754v1#S2.SS0.SSS0.Px4)

Riemannian diffusion and flow matching define generative processes on manifolds [15, 11], with applications to rigid frames [86, 6] and human motion [55]. Generators of pixel-aligned maps instead add noise directly to the maps or their latents. Render and Diffuse [77] adds noise to the pose of a rigid robot gripper, re-renders it, and fits the pose to per-pixel predictions, without generating video. In contrast, we generate a moving head camera and an articulated full body jointly with the video, and show that noise on their poses rather than on the maps tightly couples them with the video.

### S8 · 3.1 Overview

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS1)

Given the first frame \mathbf{I}_{1}\in\mathbb{R}^{H\times W\times 3} of a T -frame egocentric video \mathbf{V}=\mathbf{I}_{1:T} and an optional text prompt, our goal is a single model that jointly generates the remaining frames \mathbf{I}_{2:T} , the head-camera trajectory \mathcal{C} , and the full-body motion \mathcal{B} of the wearer (joint generation), reconstructs \mathcal{C} and \mathcal{B} from the video \mathbf{V} (reconstruction), and simulates \mathbf{I}_{2:T} from \mathbf{I}_{1} , \mathcal{C} , and \mathcal{B} (simulation).

With known intrinsics, the camera trajectory is \mathcal{C}=\{(\mathbf{R}_{t},\boldsymbol{c}_{t})\}_{t=1}^{T} , where \mathbf{R}_{t}\in\mathrm{SO}(3) is the camera-to-world rotation and \boldsymbol{c}_{t}\in\mathbb{R}^{3} is the camera center in meters, both in a gravity-aligned world frame. The body follows the SMPL-H format [68], \mathcal{B}=\{\beta,\boldsymbol{\Phi}_{1:T},\boldsymbol{r}_{1:T},\boldsymbol{\Theta}_{1:T}\} , where \beta\in\mathbb{R}^{16} is a shape shared across frames, \boldsymbol{\Phi}_{t}\in\mathrm{SO}(3) and \boldsymbol{r}_{t}\in\mathbb{R}^{3} are the root orientation and position in a camera-centered, gravity-aligned local frame (Sec. 3.2), and \boldsymbol{\Theta}_{t}\in\mathrm{SO}(3)^{21} denotes the joint rotations with fixed finger poses. We refer to \mathcal{E}=(\mathcal{C},\mathcal{B}) as the embodied state. When the model generates \mathcal{E} , it infers the direction of gravity, the initial body pose, and the metric scale from the visual input, using the typical sizes of human bodies and scenes and the height of the head above the floor.

A pretrained video model operates on dense spatiotemporal grids, whereas \mathcal{E} is a compact set of pose parameters. To leverage its spatiotemporal priors, we bridge this gap by rendering \mathcal{E} into three video-like maps, the camera raymap \mathbf{X}_{C} , the canonical body map \mathbf{X}_{B} , and the body rendering \mathbf{X}_{R} (Sec. 3.2, Fig. 2, left). These maps share the grid structure of video but differ from RGB frames. We therefore process them with an embodied tower that is initialized from the pretrained video transformer and coupled to the video tower (Sec. 3.4, Fig. 2, middle).

We write (\mathbf{X}_{C},\mathbf{X}_{B})=\Pi(\mathcal{E}) and add noise to \mathcal{E} rather than to the maps (Sec. 3.3). The network f_{\theta} combines the video and embodied towers. It takes the noisy video latent \boldsymbol{z}_{\sigma_{V}} , the maps \Pi(\mathcal{E}_{\sigma_{E}}) rendered from the noisy state, and the body rendering \mathbf{X}_{R} , and predicts the flow-matching [49] velocities of the video latent and the two maps,

(\hat{\boldsymbol{v}}_{V},\hat{\mathbf{U}}_{C},\hat{\mathbf{U}}_{B})=f_{\theta}\big(\boldsymbol{z}_{\sigma_{V}},\Pi(\mathcal{E}_{\sigma_{E}}),\mathbf{X}_{R}\big),

(1)

where \mathbf{X}_{R} is rendered from a given or estimated clean pose (Sec. 3.3) and \sigma_{V},\sigma_{E}\in[0,1] are separate noise levels of the video and the embodied state [4, 93, 56]. The network is also conditioned on these levels, the first frame \mathbf{I}_{1} , and the text prompt. The three tasks differ only in the noise levels. Joint generation denoises both, reconstruction keeps the video clean ( \sigma_{V}=0 ), and simulation keeps the embodied state clean ( \sigma_{E}=0 ). During sampling, we update the poses \mathcal{E}_{\sigma_{E}} from the predicted map velocities and re-render the maps (Sec. 3.3, Fig. 2, right).

Figure 3: Video-like embodied representations. The camera raymap \mathbf{X}_{C} and body rendering \mathbf{X}_{R} align with the video grid (left), and the canonical body map \mathbf{X}_{B} stores full-body positions and normals on an unfolded template (bottom).

### S9 · 3.2 Video-Like Embodied Representations

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS2)

The camera is represented on the video grid by a raymap, following prior work [87, 27]. Most of the wearer’s body, however, lies outside the egocentric view and cannot be placed on this grid. We introduce a canonical body map that represents the entire body in a fixed, human-shaped layout, and add an egocentric rendering that aligns the visible body with the video (Fig. 3).

### S10 · Head-Camera Raymap

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS2.SSS0.Px1)

The camera raymap \mathbf{X}_{C}=\Pi_{C}(\mathcal{C})\in\mathbb{R}^{T\times H\times W\times 6} stores the viewing ray and the camera center in world coordinates at each pixel of the video grid (Fig. 3, left). The world frame sits at the initial camera position, with the z -axis pointing up and the x -axis along the horizontal heading of the initial camera. With the unit camera ray \boldsymbol{d}(i) of pixel i ,

\mathbf{X}_{C}(t,i)=\big[\,\mathbf{R}_{t}\,\boldsymbol{d}(i),\;\boldsymbol{c}_{t}\,\big],

(2)

where the ray channels encode the rotation and the center channels carry the metric translation.

### S11 · Canonical Body Map

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS2.SSS0.Px2)

The canonical body map \mathbf{X}_{B}=\Pi_{B}(\mathcal{B})\in\mathbb{R}^{T\times H\times W\times 6} represents the entire body, visible or not, as a video-like map. Inspired by front and back normal and position maps [37, 48], we unfold one side of the surface of the SMPL-H template, the mean-shape body mesh before posing, into a single connected layout \Omega that keeps the shape of a human (Fig. 3, bottom). We keep the side that the wearer typically sees, which alone suffices, since it determines every pose parameter and the rest of the body follows from them. Neighboring body parts remain neighbors on the map. The local frame of the body has its origin at the camera center \boldsymbol{c}_{t} , the z -axis pointing up, and the x -axis along the horizontal heading of the camera. It follows the head but stays aligned with gravity, which eases learning a motion prior [67, 85, 69]. In this frame, each pixel u\in\Omega stores the position \boldsymbol{x}_{t} and the normal \boldsymbol{n}_{t} of its fixed template point s(u) on the posed body mesh,

\mathbf{X}_{B}(t,u)=\big[\,\boldsymbol{x}_{t}\big(s(u)\big),\;\boldsymbol{n}_{t}\big(s(u)\big)\,\big].

(3)

Each location of the map thus has a fixed meaning, the same body point in every frame, and only its values vary with the pose. Full-body motion becomes a dense spatiotemporal signal like a video, on which the embodied tower learns a prior of natural body motion and relates each body part to the video (Sec. 3.4). We also store the normals, since positions alone give a weak training signal for rotations.

### S12 · Egocentric Body Rendering

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS2.SSS0.Px3)

The canonical body map has its own layout, and where each body part appears in the video has to be learned. The body rendering \mathbf{X}_{R}=\Pi_{R}(\mathcal{C},\mathcal{B})\in\mathbb{R}^{T\times H\times W\times 6} provides this correspondence directly. It draws the part of the body that the head camera sees at the pixels where it appears in the video [39] (Fig. 3, left). We denote by s_{t}(i) the surface point that the camera sees at pixel i in frame t , and the rendering stores its local-frame position and its template position \bar{\boldsymbol{x}} ,

\mathbf{X}_{R}(t,i)=\big[\,\boldsymbol{x}_{t}\big(s_{t}(i)\big),\;\bar{\boldsymbol{x}}\big(s_{t}(i)\big)\,\big].

(4)

Here, \boldsymbol{x}_{t} gives the 3D position of the surface seen at the pixel, and \bar{\boldsymbol{x}} indicates which body part it is, as it is the same in every pose. Pixels without a visible body surface remain empty. Without this rendering, the simulated video follows the given hands far less closely (Sec. 4.5). The pose update of Sec. 3.3 uses only the raymap and the body map.

### S13 · 3.3 Flow Matching on Pose Manifolds

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS3)

The straightforward way to generate such maps is to encode them with the video VAE and add noise to the latents [34]. However, rescaling the metric map values to the VAE’s bounded input range either compresses small head motions or introduces clip-dependent scales, and the VAE reconstruction error perturbs the recovered poses. We therefore bypass the video VAE and use trainable map encoders (Sec. 3.4). Directly applying flow matching to the maps would then add independent noise to each map value (Fig. 2, bottom right). Yet each frame holds over 10^{6} values determined by only 6 camera and 69 body pose parameters and the shared shape. Independent noise averages out over these redundant values [31, 18], and we find that the underlying poses remain recoverable even at high noise levels. The model can then learn to recover the poses from the noisy maps rather than the video, a shortcut that is unavailable at inference, where the initial maps contain no ground-truth pose (Sec. 4.5). With map noise, giving the poses the signal-to-noise ratio of the video latents would require a schedule shift of over 10^{3} for the camera and about 10^{2} for the body, against 5 for the video (Appendix B).

We instead add noise to the poses and render the maps from the noisy poses. A tangent vector \boldsymbol{\xi}=(\boldsymbol{\xi}_{C},\boldsymbol{\xi}_{B})\in\mathbb{R}^{75T+16} of the pose manifold stacks an axis-angle vector \boldsymbol{\omega} per rotation and a displacement per position and for the shape. The update \mathcal{E}\oplus\boldsymbol{\xi} maps each rotation \mathbf{R} to \mathbf{R}\,\mathrm{Exp}(\boldsymbol{\omega}) and adds the displacements, and the difference \mathcal{E}\ominus\mathcal{E}^{\prime} is the \boldsymbol{\xi} that satisfies \mathcal{E}^{\prime}\oplus\boldsymbol{\xi}=\mathcal{E} [70]. Let \mathcal{E}_{0} be a clean embodied state from the data and \mathcal{E}_{1} a noise state sampled from Gaussians centered at the mean training poses.

The noisy state interpolates the two with the pose velocity \boldsymbol{\xi} , linearly for positions and shape and along geodesics for rotations [11],

\mathcal{E}_{\sigma_{E}}=\mathcal{E}_{0}\oplus\sigma_{E}\,\boldsymbol{\xi},\qquad\boldsymbol{\xi}=\mathcal{E}_{1}\ominus\mathcal{E}_{0}.

(5)

The raymap and the body map rendered from \mathcal{E}_{\sigma_{E}} reflect one noisy pose and carry no independent noise to average out, which removes the shortcut and keeps every intermediate state a valid pose that can be rendered at every step.

### S14 · From Map Velocities to Pose Updates

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS3.SSS0.Px1)

The network predicts the map velocity \hat{\mathbf{U}}=(\hat{\mathbf{U}}_{C},\hat{\mathbf{U}}_{B}) , whose target is the derivative of the rendered maps along the path,

\mathbf{U}=\tfrac{d}{d\sigma_{E}}\,\Pi(\mathcal{E}_{\sigma_{E}})=\mathbf{J}(\mathcal{E}_{\sigma_{E}})\,\boldsymbol{\xi},

(6)

where \Pi=(\Pi_{C},\Pi_{B}) and \mathbf{J}(\mathcal{E})=\partial\,\Pi(\mathcal{E}\oplus\boldsymbol{\xi}^{\prime})/\partial\boldsymbol{\xi}^{\prime}\,|_{\boldsymbol{\xi}^{\prime}=\mathbf{0}} is the Jacobian of the rendering. An arbitrary dense map velocity need not correspond to a valid pose update. We therefore recover the pose velocity that best explains the prediction by a linear least-squares projection P (Fig. 2, top right), as Riemannian flow matching projects the network output onto the tangent space [11], and supervise the map velocity that it induces,

\begin{gathered}\hat{\boldsymbol{\xi}}=P(\hat{\mathbf{U}})=\operatorname{arg\,min}_{\boldsymbol{\xi}^{\prime}}\big\|\mathbf{J}(\mathcal{E}_{\sigma_{E}})\,\boldsymbol{\xi}^{\prime}-\hat{\mathbf{U}}\big\|^{2},\\

\mathcal{L}_{E}=\mathbb{E}\,\big\|\mathbf{J}(\mathcal{E}_{\sigma_{E}})\,\hat{\boldsymbol{\xi}}-\mathbf{U}\big\|^{2}.\end{gathered}

(7)

The loss \mathcal{L}_{E} compares the predicted and target pose velocities through the map changes they induce and supervises only tangent directions. Extrapolating \hat{\boldsymbol{\xi}} to \sigma_{E}=0 gives a clean estimate \hat{\mathcal{E}}_{0}=\mathcal{E}_{\sigma_{E}}\oplus(-\sigma_{E}\hat{\boldsymbol{\xi}}) . The state thus remains in pose parameters at every step, and the generated maps need no iterative body fitting afterwards.

### S15 · Self-Conditioned Body Rendering

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS3.SSS0.Px2)

We render \mathbf{X}_{R} from a clean pose, since the rendering of a highly perturbed pose is misaligned with the video. In simulation, it comes from the given pose, and in reconstruction and joint generation, from the clean estimate \hat{\mathcal{E}}_{0} of the previous step, as in self-conditioning [12], starting from an empty rendering. The network also predicts the clean rendering with an auxiliary loss \mathcal{L}_{R}=\mathbb{E}\,\|\hat{\mathbf{X}}_{R}-\Pi_{R}(\mathcal{E}_{0})\|^{2} .

### S16 · 3.4 Architecture

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS4)

We build EgoUniVerse on a pretrained video diffusion transformer (Fig. 2, middle). Since the noise is added before encoding, the maps need no generative latent, and lightweight convolutional encoders and decoders are trained with the model. The encoders turn \mathbf{X}_{C} and \mathbf{X}_{R} into screen tokens, which are spatially aligned with the video tokens, and \mathbf{X}_{B} into body-map tokens. The decoders map the output tokens to the map velocities \hat{\mathbf{U}}_{C} and \hat{\mathbf{U}}_{B} and to the rendering \hat{\mathbf{X}}_{R} . The embodied tower is a separate copy of the pretrained video transformer that learns the prior of camera and body motion, and we fine-tune both towers. In each transformer layer, self-attention runs within each tower and cross-attention then runs in both directions [34], reusing the self-attention projections of each tower. We stop the gradients at the video keys and values that the embodied tower attends to, which protects the pretrained video prior from the embodied losses [17]. The projections into the video tower are initialized to zero, which preserves the pretrained video model at the start of training.

### S17 · Video-Aligned Body Labels

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS5.SSS0.Px1)

Our maps tie the body to the video pixels, which requires body labels that align with the egocentric video. The released NymeriaPlus bodies often misalign with the wearer in the egocentric and exocentric videos (Fig. 4). We therefore refit the SMPL-H labels of 1,002 recordings, combining the wearable sensors and the motion-capture suit with exocentric keypoints [36], egocentric wrist detections [63], and a motion prior learned from AMASS [54]. Details are in Sec. C.1.

### S18 · Training

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS5.SSS0.Px2)

We train the three tasks with one objective, sampling a task for each training clip and setting the noise levels accordingly. The video follows standard flow matching [49] on the VAE latents, with the velocity loss \mathcal{L}_{V}=\mathbb{E}\,\|\hat{\boldsymbol{v}}_{V}-(\boldsymbol{\epsilon}-\boldsymbol{z}_{0})\|^{2} over the latents of generated frames, where \boldsymbol{z}_{0} is the clean latent and \boldsymbol{\epsilon} is Gaussian noise. The full objective is

\mathcal{L}=\mathcal{L}_{V}+\mathcal{L}_{E}+\lambda_{R}\,\mathcal{L}_{R},

(8)

where \mathcal{L}_{V} and \mathcal{L}_{E} apply only to the streams that the task generates, and \mathcal{L}_{R} applies in all tasks with weight \lambda_{R} . We randomly drop the text prompt during training.

### S19 · Inference

[原文定位](https://arxiv.org/html/2612.37754v1#S3.SS5.SSS0.Px3)

The generated video latent starts from Gaussian noise and the generated embodied state from a noise state. In joint generation, both advance on one noise schedule. The video latent takes the standard flow matching step, while the embodied state takes a stochastic step [71] to the next noise level \sigma_{E}^{\prime}=\sigma_{E}-\Delta\sigma_{E} with a new noise state \mathcal{E}_{1}^{\prime} ,

\mathcal{E}_{\sigma_{E}^{\prime}}=\hat{\mathcal{E}}_{0}\oplus\sigma_{E}^{\prime}\,(\mathcal{E}_{1}^{\prime}\ominus\hat{\mathcal{E}}_{0}),

(9)

which resamples the state using the same pose-space interpolation as in training (Eq. 5). The raymap and the body map are then rendered from the updated state (Fig. 2, top right). The final state directly provides the metric camera trajectory and the SMPL-H parameters. Classifier-free guidance [29] applies only to the video. Additional details are provided in Appendices A and C.3.

### S20 · Datasets

[原文定位](https://arxiv.org/html/2612.37754v1#S4.SS1.SSS0.Px1)

We train and evaluate on NymeriaPlus [53, 16] and Ego-Exo4D [21], processed into windows of T=53 frames at 10 fps and 512\times 512 resolution, which yields 134k and 68k training windows, respectively.

Each window is captioned by a vision-language model [64]. For NymeriaPlus, we use our video-aligned body labels (Sec. 3.5), which reduce the median re-projection error of the released labels from 26.3 to 7.2 pixels on the exocentric keypoints and from 11.1 to 6.5 pixels on the egocentric wrist detections (Fig. 4). For Ego-Exo4D, we convert the bodies of EE4D-Motion [59] to SMPL-H. The test wearers and locations do not appear in training. We evaluate on 800 test windows, 470 from NymeriaPlus and 330 from Ego-Exo4D.

### S21 · Implementation Details

[原文定位](https://arxiv.org/html/2612.37754v1#S4.SS1.SSS0.Px2)

We build on Cosmos3-Nano [56] and train with AdamW for 30k steps with a total batch size of 16 on 16 H100 GPUs, using a learning rate of 10^{-5} for the two towers and 10^{-4} for the map encoders and decoders. Each tower is a 7.0B-parameter copy of the Cosmos3-Nano video transformer,

and the model has 15.6B trainable parameters in total. We sample joint generation, reconstruction, and simulation with probabilities 0.5, 0.2, and 0.3, and draw both noise levels from a uniform distribution shifted with a factor of 5 [18]. At inference, we use an exponential moving average of the weights with a decay of 0.9995 and take 35 sampling steps.

Figure 4: Reprocessed NymeriaPlus labels. The released bodies drift from the wearer in the exocentric and egocentric views, while our reprocessed bodies align with both.

Figure 5: Qualitative comparison. Reconstruction (left) shows each body on the video and in 3D with the ground truth (black line). Simulation (middle) outlines the given body in white. Joint generation (right) shows ours above the two cascades. UEM is UniEgoMotion.

Table 1: Reconstruction. Methods marked with ∗ take the head trajectory that Pi3X [79] estimates from the same video.

Method

NymeriaPlus

Ego-Exo4D

W-Rot. \downarrow

W-Trans. \downarrow

W-MPJPE \downarrow

PA-MPJPE \downarrow

Wrist \downarrow

W-Rot. \downarrow

W-Trans. \downarrow

W-MPJPE \downarrow

PA-MPJPE \downarrow

Wrist \downarrow

Pi3X [79] + GeoCalib [76]

7.82

11.3

–

–

–

18.54

15.8

–

–

–

ViPE [32] + GeoCalib [76]

9.57

15.0

–

–

–

18.71

11.4

–

–

–

EgoAllo∗ [85] + HaMeR [62]

–

–

25.6

11.9

12.7

–

–

34.1

12.6

13.1

UniEgoMotion∗ [59]

–

–

24.6

9.4

28.5

–

–

29.9

7.9

28.8

re-trained on our data

–

–

22.9

7.7

26.6

–

–

31.5

9.7

26.6

OmniEgoCap∗ [13] + HaWoR [88]

–

–

23.2

9.7

13.3

–

–

32.0

11.2

13.1

ReViV [52]

12.21

20.7

30.2

9.4

29.0

21.35

21.3

34.7

13.6

42.7

EgoMo3R [60]

17.97

23.7

45.0

14.4

38.1

17.39

16.0

44.3

14.9

41.7

Ours

3.31

6.9

11.4

4.8

5.5

2.90

6.0

12.5

5.6

6.8

Table 2: Simulation. EgoControl and PEVA-XXL are re-trained on our data. Cosmos3-Nano is the public backbone without fine-tuning.

Method

NymeriaPlus

Ego-Exo4D

PSNR \uparrow

LPIPS \downarrow

FVD \downarrow

Rot. \downarrow

Trans. \downarrow

Hand \uparrow

PSNR \uparrow

LPIPS \downarrow

FVD \downarrow

Rot. \downarrow

Trans. \downarrow

Hand \uparrow

Cosmos3-Nano [56]

13.00

0.603

220

23.19

30.1

7.6

13.99

0.558

460

18.91

24.4

17.2

EgoControl [58]

14.70

0.458

74

8.42

13.0

32.4

15.49

0.412

132

7.82

13.3

41.1

PEVA-XXL [3]

14.26

0.617

151

22.62

26.5

9.5

14.90

0.588

415

20.22

22.9

11.2

Ours

16.38

0.417

79

4.01

8.1

43.5

17.38

0.349

150

4.20

8.6

47.9

Table 3: Joint generation. Ours \rightarrow EgoAllo + HaMeR estimates only the body from our generated video.

Method

NymeriaPlus

Ego-Exo4D

Hand \uparrow

Rot. \downarrow

Trans. \downarrow

Hand \uparrow

Rot. \downarrow

Trans. \downarrow

UEM \rightarrow EgoControl

5.2

11.08

19.0

14.3

9.17

14.0

Ours \rightarrow EgoAllo + HaMeR

28.9

–

–

31.7

–

–

Ours

40.9

3.21

6.6

43.1

3.90

11.4

### S22 · Metrics

[原文定位](https://arxiv.org/html/2612.37754v1#S4.SS1.SSS0.Px3)

For reconstruction, we report the camera rotation and translation errors in the gravity-aligned world frame (W-Rot., W-Trans.), the joint errors in the world frame and after Procrustes alignment (W-MPJPE, PA-MPJPE), and the error of the in-view wrists in the camera frame (Wrist), in degrees and cm. For simulation, we report PSNR, LPIPS [90], and FVD [75]. To measure how closely the video follows the given motion, we recover the camera from the generated video with Pi3X [79] and report its rotation and translation differences from the given camera (Rot. in degrees, Trans. in cm after scale alignment). We also report the percentage of the given hands that our hand detector, trained on real training videos only, finds in the video within 20 pixels of their projection (Hand, see Sec. D.1). Real test videos with their ground-truth bodies score 80.2 and 69.4 on NymeriaPlus and Ego-Exo4D, and a static video of the first frame 9.3 and 16.7. Joint generation uses Rot., Trans., and Hand between the generated video and the generated motion and takes the caption of each clip, while the other two tasks are evaluated without text.

### S23 · 4.2 Reconstruction

[原文定位](https://arxiv.org/html/2612.37754v1#S4.SS2)

We compare with prior full-body egocentric estimators.

ReViV [52] and EgoMo3R [60] recover the wearer from the video alone, while EgoAllo [85], UniEgoMotion [59], and OmniEgoCap [13] take a head trajectory, which we estimate from the same video with Pi3X [79]. We also re-train UniEgoMotion on our data. For the camera, we also compare with Pi3X and ViPE [32]. For the methods that do not predict gravity, we take it from GeoCalib [76] as the median over all frames of the window. Every method thus receives only the egocentric RGB stream.

Figure 6: Attention between the body and the video. We overlay the attention from the body-map tokens of one part (inset) to the video tokens. Each hand and foot attends to that part in the video.

Table 4: Ablation study. † is Ours with an empty body rendering at inference.

Variant

Reconstruction

Simulation

Joint generation

PA-MPJPE \downarrow

Wrist \downarrow

W-Rot. \downarrow

W-Trans. \downarrow

LPIPS \downarrow

Rot. \downarrow

Trans. \downarrow

Hand \uparrow

Hand \uparrow

Rot. \downarrow

Trans. \downarrow

Vector

6.11

11.5

5.30

9.6

0.454

8.52

15.1

14.1

13.1

5.28

10.0

Per-pixel noise

7.89

15.7

17.13

27.4

0.424

5.52

11.0

40.5

10.0

9.78

11.2

Ours

5.49

7.4

3.91

8.0

0.420

5.71

12.3

35.3

30.5

4.52

9.5

w/o rendering†

5.48

7.4

3.89

8.0

0.430

5.74

12.8

13.7

29.0

4.52

9.5

Figure 7: Qualitative ablation. (a) Pose vectors deviate from the reference body (white outline). (b) Without the body rendering, the given hands do not appear. (c) After the input video switches from A to B, ours follows B, while Per-pixel noise stays closer to A.

Our model has the lowest error in every metric on both datasets (Tab. 1). It halves the world-frame joint error of the best baseline, from 22.9 to 11.4 cm on NymeriaPlus and from 29.9 to 12.5 cm on Ego-Exo4D. Without a hand detector at inference, it also places the in-view wrists more accurately than EgoAllo and OmniEgoCap, which use one. The baselines estimate the metric scale, the gravity direction, and the floor height separately, and these estimates fail when the camera looks steeply down or the wearer sits. Our model predicts the camera and the body directly in a metric, gravity-aligned world and stays accurate on these windows. Even where gravity and the floor are correct, the baselines miss body parts that the video shows, such as the arms in Fig. 5. Our model instead predicts the canonical body map from the features of the video model, and the loss covers every point of the body surface. The tokens of each body part attend to that part in the video (Fig. 6), and pose vectors in place of the maps raise every reconstruction error (Sec. 4.5).

### S24 · 4.3 Simulation

[原文定位](https://arxiv.org/html/2612.37754v1#S4.SS3)

We compare with EgoControl [58] and PEVA-XXL [3], which we re-train with their official code on our data and splits, with the first frame as the only visual context. We also report the public Cosmos3-Nano backbone conditioned on the camera and wrist trajectories without fine-tuning.

Our model has the best PSNR and LPIPS and follows the given camera and hands most closely on both datasets, while EgoControl has a lower FVD (Tab. 2). PEVA-XXL is trained from scratch, and its frames are heavily blurred. The action conditioning of Cosmos3-Nano was trained on tabletop manipulation, and the head motion in our data exceeds its range. EgoControl builds on a pretrained video model and preserves the appearance of the scene, but it takes the motion as pose vectors, and its videos follow the given camera and hands less closely, with about twice our camera rotation difference. On our own backbone, pose vectors in place of the maps lose most of the hand accuracy (Sec. 4.5). The raymap and the body rendering instead place the motion on the video pixels (Fig. 5).

### S25 · 4.4 Joint Generation

[原文定位](https://arxiv.org/html/2612.37754v1#S4.SS4)

We measure how well the generated video agrees with the camera and the body generated alongside it (Tab. 3, Fig. 5). EgoTwin [81], the closest prior work, requires an initial body pose, and its code is unavailable.

We therefore compare with a cascade, UEM \rightarrow EgoControl, which generates the motion with UniEgoMotion [59], extended to take the caption and re-trained on our data, and simulates the video with the re-trained EgoControl. The video, camera, and body that our model generates in one pass are far more consistent with each other. The body generated alongside our video also matches its hands more closely than the body that EgoAllo reconstructs from that video with a hand detector.

### S26 · 4.5 Ablation Study

[原文定位](https://arxiv.org/html/2612.37754v1#S4.SS5)

We ablate the representation, the noise, and the body rendering on the same backbone and data at 15k steps (Tab. 4). Vector represents the camera pose and the positions and orientations of the joints, in the same coordinate frames as our maps, with one camera token and one body token per latent frame. These tokens carry the projected joint coordinates in place of the body rendering and reach the video through cross-attention. Per-pixel noise keeps our maps and network but adds independent Gaussian noise to the maps and predicts the clean maps [46]. w/o rendering runs ours with an empty body rendering \mathbf{X}_{R} .

Pose vectors have no spatial layout, even when they carry the projected joint coordinates. With them, the hands in the generated videos do not follow the body in simulation (Fig. 7a) or in joint generation, and every reconstruction error rises. Without the body rendering, the hands in simulation likewise lose the given body (Fig. 7b), while reconstruction and joint generation are nearly unchanged. Per-pixel noise follows the given motion more closely than ours in simulation, where it is given. When the motion is generated, it is the worst variant in every reconstruction and joint-generation metric, with over four times our reconstruction W-Rot. Fig. 7c confirms the shortcut behind it (Sec. 3.3). When we switch the input video at noise level 0.9, ours follows the new video, while Per-pixel noise stays closer to the first one, recovering the pose from the noisy maps instead of the video. The maps thus align motion with the video, and noise on the poses removes the shortcut.

### S27 · 5 Discussion

[原文定位](https://arxiv.org/html/2612.37754v1#S5)

We present EgoUniVerse, a unified egocentric world model that jointly generates video, metric camera trajectory, and full-body motion, reconstructs camera and body motion from video, and simulates video from them. Video-like maps and flow matching on the pose manifold couple the three signals. EgoUniVerse outperforms specialized estimators and video generators in reconstruction and simulation on NymeriaPlus and Ego-Exo4D, halving the world-frame joint error of the best existing estimator.

### S28 · Limitations

[原文定位](https://arxiv.org/html/2612.37754v1#S5.SS0.SSS0.Px1)

Our model generates a fixed window of 53 frames.

It represents the body of the wearer with fixed finger poses and does not model the objects that the hands interact with or other people in the view. Both datasets are recorded with the same glasses, and we use their known camera intrinsics. We leave longer generation, articulated fingers, and hand-object interaction as future work.

### S29 · LLM Usage Statement

[原文定位](https://arxiv.org/html/2612.37754v1#Sx1)

We used LLM-based assistants, Claude (Anthropic), Codex (OpenAI), and Gemini (Google), in both the research and the writing. In the research, they wrote and reviewed large parts of the data-processing, training, and evaluation code, launched and monitored experiments, and helped analyze the results. In the writing, they helped write and edit text in all sections, checked grammar and the consistency between the text, tables, and figures, helped survey related work, and helped prepare the figures. The captions of our training and test windows were generated by a vision-language model [64] (Sec. 4.1). The authors conceived the method, designed the experiments, and verified every claim, number, and citation in the paper, and take full responsibility for its content.

### S30 · References

[原文定位](https://arxiv.org/html/2612.37754v1#bib)

[1]

Niket Agarwal, Arslan Ali, Maciej Bala, Yogesh Balaji, Erik Barker, Tiffany Cai, Prithvijit Chattopadhyay, Yongxin Chen, Yin Cui, Yifan Ding, et al.

Cosmos world foundation model platform for physical AI.

arXiv preprint arXiv:2501.03575, 2025.

[2]

Sherwin Bahmani, Ivan Skorokhodov, Guocheng Qian, Aliaksandr Siarohin, Willi Menapace, Andrea Tagliasacchi, David B Lindell, and Sergey Tulyakov.

AC3D: Analyzing and improving 3D camera control in video diffusion transformers.

In CVPR, 2025.

[3]

Yutong Bai, Danny Tran, Amir Bar, Yann LeCun, Trevor Darrell, and Jitendra Malik.

Whole-body conditioned egocentric video prediction.

In NeurIPS, 2025.

[4]

Fan Bao, Shen Nie, Kaiwen Xue, Chongxuan Li, Shi Pu, Yaole Wang, Gang Yue, Yue Cao, Hang Su, and Jun Zhu.

One transformer fits all distributions in multi-modal diffusion at scale.

In ICML, 2023.

[5]

Amir Bar, Gaoyue Zhou, Danny Tran, Trevor Darrell, and Yann LeCun.

Navigation world models.

In CVPR, 2025.

[6]

Joey Bose, Tara Akhound-Sadegh, Guillaume Huguet, Kilian Fatras, Jarrid Rector-Brooks, Chenghao Liu, Andrei Nica, Maksym Korablyov, Michael Bronstein, and Alexander Tong.

SE(3)-stochastic flow matching for protein backbone generation.

In ICLR, 2024.

[7]

Tim Brooks, Bill Peebles, Connor Holmes, Will DePue, Yufei Guo, Li Jing, David Schnurr, Joe Taylor, Troy Luhman, Eric Luhman, et al.

Video generation models as world simulators.

OpenAI Blog, 2024.

[8]

Jake Bruce, Michael D Dennis, Ashley Edwards, Jack Parker-Holder, Yuge Shi, Edward Hughes, Matthew Lai, Aditi Mavalankar, Richie Steigerwald, Chris Apps, et al.

Genie: Generative interactive environments.

In ICML, 2024.

[9]

Chenjie Cao, Jingkai Zhou, Shikai Li, Jingyun Liang, Chaohui Yu, Fan Wang, Xiangyang Xue, and Yanwei Fu.

Uni3C: Unifying precisely 3D-enhanced camera and human motion controls for video generation.

In SIGGRAPH Asia, 2025.

[10]

Cheng Chen, Jerry Bai, Jiacheng Wei, Boyu Chen, Xiaoji Zheng, Fan Wu, Minghao Yang, Tianrun Chen, Ruibo Li, Xiaoyu Yue, et al.

AnyWorld: Factorized egocentric world models for cross-embodiment generalization.

arXiv preprint arXiv:2608.29242, 2026.

[11]

Ricky TQ Chen and Yaron Lipman.

Flow matching on general geometries.

In ICLR, 2024.

[12]

Ting Chen, Ruixiang Zhang, and Geoffrey Hinton.

Analog bits: Generating discrete data using diffusion models with self-conditioning.

arXiv preprint arXiv:2208.04202, 2022.

[13]

Kyungwon Cho, Jeonghyeon Na, and Hanbyul Joo.

OmniEgoCap: Device-Agnostic Sequence-Level Egocentric Motion Reconstruction.

arXiv preprint arXiv:2512.19283, 2025.

[14]

Peng Dai, Yang Zhang, Tao Liu, Zhen Fan, Tianyuan Du, Zhuo Su, Xiaozheng Zheng, and Zeming Li.

HMD-Poser: On-device real-time human motion tracking from scalable sparse observations.

In CVPR, 2024.

[15]

Valentin De Bortoli, Emile Mathieu, Michael Hutchinson, James Thornton, Yee Whye Teh, and Arnaud Doucet.

Riemannian score-based generative modelling.

In NeurIPS, 2022.

[16]

Daniel DeTone, Federica Bogo, Eric-Tuan Le, Duncan Frost, Julian Straub, Yawar Siddiqui, Yuting Ye, Jakob Engel, Richard Newcombe, and Lingni Ma.

NymeriaPlus: Enriching Nymeria dataset with additional annotations and data.

arXiv preprint arXiv:2603.18496, 2026.

[17]

Danny Driess, Jost Springenberg, Brian Ichter, Lili Yu, Adrian Li-Bell, Karl Pertsch, Allen Ren, Homer Walke, Quan Vuong, Lucy Xiaoyang Shi, et al.

Knowledge insulating vision-language-action models: Train fast, run fast, generalize better.

In NeurIPS, 2025.

[18]

Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim Entezari, Jonas Müller, Harry Saini, Yam Levi, Dominik Lorenz, Axel Sauer, Frederic Boesel, et al.

Scaling rectified flow transformers for high-resolution image synthesis.

In ICML, 2024.

[19]

Ruiqi Gao, Aleksander Holynski, Philipp Henzler, Arthur Brussee, Ricardo Martin-Brualla, Pratul Srinivasan, Jonathan T Barron, and Ben Poole.

CAT3D: Create anything in 3D with multi-view diffusion models.

arXiv preprint arXiv:2405.10314, 2024.

[20]

Kristen Grauman, Andrew Westbury, Eugene Byrne, Zachary Chavis, Antonino Furnari, Rohit Girdhar, Jackson Hamburger, Hao Jiang, Miao Liu, Xingyu Liu, et al.

Ego4D: Around the world in 3,000 hours of egocentric video.

In CVPR, 2022.

[21]

Kristen Grauman, Andrew Westbury, Lorenzo Torresani, Kris Kitani, Jitendra Malik, Triantafyllos Afouras, Kumar Ashutosh, Vijay Baiyya, Siddhant Bansal, Bikram Boote, et al.

Ego-Exo4D: Understanding skilled human activity from first-and third-person perspectives.

In CVPR, 2024.

[22]

Qiao Gu, Lingni Ma, Adam W Harley, Richard Newcombe, Florian Shkurti, and Julian Straub.

E3C: Video Generation with 3D Environmental Memory and Ego-Exo Human Pose Control.

arXiv preprint arXiv:2605.26316, 2026.

[23]

Kai Guan, Minchao Jiang, Ruichen WangLi, Wentao Zhu, and Lei Zhang.

Seeing the World and the Self from Egocentric Video.

arXiv preprint arXiv:2609.01276, 2026.

[24]

Vladimir Guzov, Yifeng Jiang, Fangzhou Hong, Gerard Pons-Moll, Richard Newcombe, C Karen Liu, Yuting Ye, and Lingni Ma.

HMD2: Environment-aware motion generation from single egocentric head-mounted device.

In 3DV, 2025.

[25]

David Ha and Jürgen Schmidhuber.

World models.

arXiv preprint arXiv:1803.10122, 2018.

[26]

Jinkun Hao, Mingda Jia, Ruiyan Wang, Xihui Liu, Ran Yi, Lizhuang Ma, Jiangmiao Pang, and Xudong Xu.

EgoSim: Egocentric world simulator for embodied interaction generation.

In ECCV, 2026.

[27]

Hao He, Yinghao Xu, Yuwei Guo, Gordon Wetzstein, Bo Dai, Hongsheng Li, and Ceyuan Yang.

CameraCtrl: Enabling camera control for text-to-video generation.

arXiv preprint arXiv:2404.02101, 2024a.

[28]

Yannan He, Garvita Tiwari, Tolga Birdal, Jan Eric Lenssen, and Gerard Pons-Moll.

NRDF: Neural Riemannian distance fields for learning articulated pose priors.

In CVPR, 2024b.

[29]

Jonathan Ho and Tim Salimans.

Classifier-free diffusion guidance.

arXiv preprint arXiv:2207.12598, 2022.

[30]

Fangzhou Hong, Vladimir Guzov, Hyo Jin Kim, Yuting Ye, Richard Newcombe, Ziwei Liu, and Lingni Ma.

EgoLM: Multi-modal language model of egocentric motions.

In CVPR, 2025.

[31]

Emiel Hoogeboom, Jonathan Heek, and Tim Salimans.

simple diffusion: End-to-end diffusion for high resolution images.

In ICML, 2023.

[32]

Jiahui Huang, Qunjie Zhou, Hesam Rabeti, Aleksandr Korovko, Huan Ling, Xuanchi Ren, Tianchang Shen, Jun Gao, Dmitry Slepichev, Chen-Hsuan Lin, et al.

ViPE: Video pose engine for 3D geometric perception.

arXiv preprint arXiv:2508.10934, 2025.

[33]

Inwoo Hwang, Donggeun Lim, Hojun Jang, and Young Min Kim.

EgoForce: Robust online egocentric motion reconstruction via diffusion forcing.

arXiv preprint arXiv:2605.13041, 2026.

[34]

Wonbong Jang, Shikun Liu, Soubhik Sanyal, Juan Camilo Perez, Kam Woh Ng, Sanskar Agrawal, Juan-Manuel Perez-Rua, Yiannis Douratsos, and Tao Xiang.

Rays as pixels: Learning a joint distribution of videos and camera trajectories.

In ICML, 2026.

[35]

Zeyinzi Jiang, Zhen Han, Chaojie Mao, Jingfeng Zhang, Yulin Pan, and Yu Liu.

VACE: All-in-one video creation and editing.

arXiv preprint arXiv:2503.07598, 2025.

[36]

Rawal Khirodkar, He Wen, Julieta Martinez, Yuan Dong, Zhaoen Su, and Shunsuke Saito.

Sapiens2.

In ICLR, 2026.

[37]

Byungjun Kim, Patrick Kwon, Kwangho Lee, Myunggi Lee, Sookwan Han, Daesik Kim, and Hanbyul Joo.

Chupa: Carving 3D clothed humans from skinned shape priors using 2D diffusion probabilistic models.

In ICCV, 2023.

[38]

Byungjun Kim, Taeksoo Kim, Hyunsoo Cha, and Hanbyul Joo.

Robot-factored world models via robot rendering.

arXiv preprint arXiv:2607.22535, 2026a.

[39]

Byungjun Kim, Taeksoo Kim, Junyoung Lee, and Hanbyul Joo.

Dexterous world models.

In CVPR, 2026b.

[40]

Moo Jin Kim, Yihuai Gao, Tsung-Yi Lin, Yen-Chen Lin, Yunhao Ge, Grace Lam, Percy Liang, Shuran Song, Ming-Yu Liu, Chelsea Finn, et al.

Cosmos policy: Fine-tuning video models for visuomotor control and planning.

arXiv preprint arXiv:2601.16163, 2026c.

[41]

Jiye Lee and Hanbyul Joo.

Mocap everyone everywhere: Lightweight motion capture with smartwatches and a head-mounted camera.

In CVPR, 2024.

[42]

Gen Li, Yutong Chen, Yiqian Wu, Kaifeng Zhao, Marc Pollefeys, and Siyu Tang.

EgoM2P: Egocentric multimodal multitask pretraining.

In ICCV, 2025a.

[43]

Jiaman Li, Karen Liu, and Jiajun Wu.

Ego-body pose estimation via ego-head pose estimation.

In CVPR, 2023.

[44]

Jiefeng Li, Jinkun Cao, Haotian Zhang, Davis Rempe, Jan Kautz, Umar Iqbal, and Ye Yuan.

GENMO: A generalist model for human motion.

In ICCV, 2025b.

[45]

Shuang Li, Yihuai Gao, Dorsa Sadigh, and Shuran Song.

Unified video action model.

arXiv preprint arXiv:2503.00200, 2025c.

[46]

Tianhong Li and Kaiming He.

Back to basics: Let denoising generative models denoise.

In CVPR, 2026.

[47]

Yu Li, Menghan Xia, Gongye Liu, Xintao Wang, Conglang Zhang, Lei Ke, Yuxuan Lin, Ruihang Chu, Pengfei Wan, Kun Gai, et al.

AnchorWorld: Embodied Egocentric World Simulation with View-based Evolution Customization.

arXiv preprint arXiv:2606.07326, 2026.

[48]

Zhe Li, Zerong Zheng, Lizhen Wang, and Yebin Liu.

Animatable Gaussians: Learning pose-dependent Gaussian maps for high-fidelity human avatar modeling.

In CVPR, 2024.

[49]

Yaron Lipman, Ricky TQ Chen, Heli Ben-Hamu, Maximilian Nickel, and Matt Le.

Flow matching for generative modeling.

arXiv preprint arXiv:2210.02747, 2022.

[50]

Yuanxun Lu, Jingyang Zhang, Tian Fang, Jean-Daniel Nahmias, Yanghai Tsin, Long Quan, Xun Cao, Yao Yao, and Shiwei Li.

Matrix3D: Large photogrammetry model all-in-one.

In CVPR, 2025.

[51]

Ge Ya Luo, Gian Mario Favero, Zhi Hao Luo, Alexia Jolicoeur-Martineau, and Christopher Pal.

Beyond FVD: An enhanced evaluation metrics for video generation distribution quality.

In ICLR, 2025.

[52]

Xiaozhong Lyu, Gen Li, Zhiyin Qian, Xucong Zhang, Marc Pollefeys, and Siyu Tang.

ReViV: Reconstructing the viewer and the view in 4D from monocular egocentric video.

In ECCV, 2026.

[53]

Lingni Ma, Yuting Ye, Fangzhou Hong, Vladimir Guzov, Yifeng Jiang, Rowan Postyeni, Luis Pesqueira, Alexander Gamino, Vijay Baiyya, Hyo Jin Kim, et al.

Nymeria: A massive collection of multimodal egocentric daily motion in the wild.

In ECCV, 2024.

[54]

Naureen Mahmood, Nima Ghorbani, Nikolaus F Troje, Gerard Pons-Moll, and Michael J Black.

AMASS: Archive of motion capture as surface shapes.

In ICCV, 2019.

[55]

Fangran Miao, Jian Huang, and Ting Li.

Riemannian Motion Generation: A Unified Framework for Human Motion Representation and Generation via Riemannian Flow Matching.

arXiv preprint arXiv:2603.15016, 2026.

[56]

NVIDIA.

Cosmos 3: Omnimodal world models for physical AI.

arXiv preprint arXiv:2606.02800, 2026.

[57]

Maxime Oquab, Timothée Darcet, Théo Moutakanni, Huy V. Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez, Daniel Haziza, Francisco Massa, Alaaeldin El-Nouby, Mahmoud Assran, Nicolas Ballas, Wojciech Galuba, Russell Howes, Po-Yao Huang, Shang-Wen Li, Ishan Misra, Michael Rabbat, Vasu Sharma, Gabriel Synnaeve, Hu Xu, Hervé Jégou, Julien Mairal, Patrick Labatut, Armand Joulin, and Piotr Bojanowski.

DINOv2: Learning robust visual features without supervision.

TMLR, 2024.

[58]

Enrico Pallotta, Sina Mokhtarzadeh Azar, Lars Doorenbos, Serdar Ozsoy, Umar Iqbal, and Juergen Gall.

EgoControl: Controllable egocentric video generation via 3D full-body poses.

In CVPR, 2026.

[59]

Chaitanya Patel, Hiroki Nakamura, Yuta Kyuragi, Kazuki Kozuka, Juan Carlos Niebles, and Ehsan Adeli.

UniEgoMotion: A Unified Model for Egocentric Motion Reconstruction, Forecasting, and Generation.

In ICCV, 2025.

[60]

Chaitanya Patel, Yusuke Kato, Rin Takahira, Kazuki Kozuka, Juan Carlos Niebles, and Ehsan Adeli.

EgoMo3R: Joint egocentric motion and scene reconstruction.

arXiv preprint arXiv:2611.01627, 2026.

[61]

Georgios Pavlakos, Vasileios Choutas, Nima Ghorbani, Timo Bolkart, Ahmed A. A. Osman, Dimitrios Tzionas, and Michael J. Black.

Expressive body capture: 3D hands, face, and body from a single image.

In CVPR, 2019.

[62]

Georgios Pavlakos, Dandan Shan, Ilija Radosavovic, Angjoo Kanazawa, David Fouhey, and Jitendra Malik.

Reconstructing hands in 3D with transformers.

In CVPR, 2024.

[63]

Rolandos Alexandros Potamias, Jinglei Zhang, Jiankang Deng, and Stefanos Zafeiriou.

WiLoR: End-to-end 3D hand localization and reconstruction in-the-wild.

In CVPR, 2025.

[64]

Qwen Team.

Qwen3.8-27B.

https://huggingface.co/Qwen/Qwen3.8-27B, 2026.

[65]

Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen Krueger, and Ilya Sutskever.

Learning transferable visual models from natural language supervision.

In ICML, 2021.

[66]

Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and Peter J. Liu.

Exploring the limits of transfer learning with a unified text-to-text transformer.

JMLR, 2020.

[67]

Davis Rempe, Tolga Birdal, Aaron Hertzmann, Jimei Yang, Srinath Sridhar, and Leonidas J Guibas.

HuMoR: 3D human motion model for robust pose estimation.

In ICCV, 2021.

[68]

Javier Romero, Dimitrios Tzionas, and Michael J Black.

Embodied hands: Modeling and capturing hands and bodies together.

ACM TOG (Proc. SIGGRAPH Asia), 2017.

[69]

Zehong Shen, Huaijin Pi, Yan Xia, Zhi Cen, Sida Peng, Zechen Hu, Hujun Bao, Ruizhen Hu, and Xiaowei Zhou.

World-grounded human motion recovery via gravity-view coordinates.

In SIGGRAPH Asia, 2024.

[70]

Joan Sola, Jeremie Deray, and Dinesh Atchuthan.

A micro Lie theory for state estimation in robotics.

arXiv preprint arXiv:1812.01537, 2018.

[71]

Yang Song, Prafulla Dhariwal, Mark Chen, and Ilya Sutskever.

Consistency models.

arXiv preprint arXiv:2303.01469, 2023.

[72]

Danny Tran, Roberto Martín-Martín, and Kristen Grauman.

EgoExo-WM: Unlocking Exo Video for Ego World Models.

arXiv preprint arXiv:2605.15477, 2026.

[73]

Yuanpeng Tu, Hao Luo, Xi Chen, Xiang Bai, Fan Wang, and Hengshuang Zhao.

PlayerOne: Egocentric world simulator.

In NeurIPS, 2025.

[74]

William Thomas Tutte.

How to draw a graph.

Proceedings of the London Mathematical Society, 1963.

[75]

Thomas Unterthiner, Sjoerd Van Steenkiste, Karol Kurach, Raphael Marinier, Marcin Michalski, and Sylvain Gelly.

Towards accurate generative models of video: A new metric & challenges.

arXiv preprint arXiv:1812.01717, 2018.

[76]

Alexander Veicht, Paul-Edouard Sarlin, Philipp Lindenberger, and Marc Pollefeys.

GeoCalib: Learning single-image calibration with geometric optimization.

In ECCV, 2024.

[77]

Vitalis Vosylius, Younggyo Seo, Jafar Uruç, and Stephen James.

Render and diffuse: Aligning image and action spaces for diffusion-based behaviour cloning.

arXiv preprint arXiv:2405.18196, 2024.

[78]

Yuang Wang, Chao Wen, Haoyu Guo, Sida Peng, Minghan Qin, Hujun Bao, Xiaowei Zhou, and Ruizhen Hu.

Precise action-to-video generation through visual action prompts.

In ICCV, 2025.

[79]

Yifan Wang, Jianjun Zhou, Haoyi Zhu, Wenzheng Chang, Yang Zhou, Zizun Li, Junyi Chen, Jiangmiao Pang, Chunhua Shen, and Tong He.

\pi^{3} : Permutation-Equivariant Visual Geometry Learning.

In ICLR, 2026.

[80]

Linxi Xie, Lisong C Sun, Ashley Neall, Tong Wu, Shengqu Cai, and Gordon Wetzstein.

Generated reality: Human-centric world simulation using interactive video generation with hand and camera control.

arXiv preprint arXiv:2602.18422, 2026.

[81]

Jingqiao Xiu, Fangzhou Hong, Yicong Li, Mengze Li, Wentao Wang, Sirui Han, Liang Pan, and Ziwei Liu.

EgoTwin: Dreaming body and view in first person.

In ICLR, 2026.

[82]

Zexuan Yan, Yuzhou Wu, Yue Ma, Zonghang He, Kaibo Yin, Xiaobing Tu, Yinggui Wang, Jinkui Ren, Xiantao Zhang, Shijian Wang, et al.

EgoGenesis: Egocentric World-Action Modeling with Online Anchored Projective Memory and Action-3D RoPE.

arXiv preprint arXiv:2607.28243, 2026.

[83]

Chenhongyi Yang, Anastasia Tkach, Shreyas Hampali, Linguang Zhang, Elliot J Crowley, and Cem Keskin.

EgoPoseFormer: A simple baseline for stereo egocentric 3D human pose estimation.

In ECCV, 2024.

[84]

Yuxiao Yang, Hualian Sheng, Sijia Cai, Jing Lin, Jiahao Wang, Bing Deng, Junzhe Lu, Haoqian Wang, and Jieping Ye.

EchoMotion: Unified human video and motion generation via dual-modality diffusion transformer.

In ICLR, 2026.

[85]

Brent Yi, Vickie Ye, Maya Zheng, Yunqi Li, Lea Müller, Georgios Pavlakos, Yi Ma, Jitendra Malik, and Angjoo Kanazawa.

Estimating body and hand motion in an ego-sensed world.

In CVPR, 2025.

[86]

Jason Yim, Brian L Trippe, Valentin De Bortoli, Emile Mathieu, Arnaud Doucet, Regina Barzilay, and Tommi Jaakkola.

SE(3) diffusion model with application to protein backbone generation.

arXiv preprint arXiv:2302.02277, 2023.

[87]

Jason Zhang, Amy Lin, Moneish Kumar, Tzu-Hsuan Yang, Deva Ramanan, and Shubham Tulsiani.

Cameras as rays: Pose estimation via ray diffusion.

In ICLR, 2024.

[88]

Jinglei Zhang, Jiankang Deng, Chao Ma, and Rolandos Alexandros Potamias.

HaWoR: World-space hand motion reconstruction from egocentric videos.

In CVPR, 2025a.

[89]

Qihang Zhang, Shuangfei Zhai, Miguel Angel Bautista Martin, Kevin Miao, Alexander Toshev, Joshua Susskind, and Jiatao Gu.

World-consistent video diffusion with explicit 3D modeling.

In CVPR, 2025b.

[90]

Richard Zhang, Phillip Isola, Alexei A Efros, Eli Shechtman, and Oliver Wang.

The unreasonable effectiveness of deep features as a perceptual metric.

In CVPR, 2018.

[91]

Chengfeng Zhao, Jiazhi Shu, Yubo Zhao, Tianyu Huang, Jiahao Lu, Zekai Gu, Chengwei Ren, Zhiyang Dou, Qing Shuai, and Yuan Liu.

CoMoVi: Co-generation of 3D human motions and realistic videos.

arXiv preprint arXiv:2601.10632, 2026.

[92]

Wenliang Zhao, Lujia Bai, Yongming Rao, Jie Zhou, and Jiwen Lu.

UniPC: A unified predictor-corrector framework for fast sampling of diffusion models.

In NeurIPS, 2023.

[93]

Chuning Zhu, Raymond Yu, Siyuan Feng, Benjamin Burchfiel, Paarth Shah, and Abhishek Gupta.

Unified world models: Coupling video and action diffusion for pretraining on large robotic datasets.

arXiv preprint arXiv:2504.02792, 2025a.

[94]

Haoyi Zhu, Yifan Wang, Jianjun Zhou, Wenzheng Chang, Yang Zhou, Zizun Li, Junyi Chen, Chunhua Shen, Jiangmiao Pang, and Tong He.

Aether: Geometric-aware unified world modeling.

In ICCV, 2025b.

[95]

Shenhao Zhu, Junming Leo Chen, Zuozhuo Dai, Zilong Dong, Yinghui Xu, Xun Cao, Yao Yao, Hao Zhu, and Siyu Zhu.

Champ: Controllable and consistent human image animation with 3D parametric guidance.

In ECCV, 2024.

### S31 · LLM Usage Statement

[原文定位](https://arxiv.org/html/2612.37754v1#Sx1)

Supplementary Material

This supplementary material provides method details (Appendix A), an analysis of independent noise on the maps (Appendix B), details of the data, training, and evaluation (Appendices C and D), and additional results (Appendix E). Code, pre-trained checkpoints, and our refined NymeriaPlus labels will be released.

### S32 · A.1 Video-Like Embodied Representations

[原文定位](https://arxiv.org/html/2612.37754v1#A1.SS1)

As described in Sec. 3.2 of the main paper, we render the embodied state into three video-like maps. The head-camera raymap \mathbf{X}_{C} and the egocentric body rendering \mathbf{X}_{R} are defined on the video grid, where each pixel corresponds to the same pixel of the video frame. The canonical body map \mathbf{X}_{B} instead represents the entire body, including the parts outside the view, on its own layout \Omega , which is not aligned with the video pixels.

### S33 · Coordinate Frames

[原文定位](https://arxiv.org/html/2612.37754v1#A1.SS1.SSS0.Px1)

As described in Sec. 3.2 and illustrated in Fig. 3, the raymap is expressed in a gravity-aligned world frame, and the body map and the body rendering in a camera-centered, gravity-aligned local frame. The world frame takes its origin and its horizontal heading from the first camera. Since the world frame fixes only the center and the heading of the first camera, the model generates the pitch and roll of this camera, which set the direction of gravity in the camera frame. The local frame takes its origin and its heading from the camera of each video frame. Placing the local-frame body at the center and the heading of that camera gives the body in the world frame. The horizontal direction of the optical axis becomes unstable when the camera looks down. We therefore define the heading as the yaw of the camera in a swing-twist decomposition about the vertical axis, which remains well defined when the camera looks straight down.

### S34 · Canonical Body Map

[原文定位](https://arxiv.org/html/2612.37754v1#A1.SS1.SSS0.Px2)

We design the layout \Omega of the body map to keep the spatial structure of the human body (Fig. 3). Body parts that are connected remain neighbors on the layout, while parts that are apart, such as an arm and the side of the torso, stay apart. To this end, we unfold one side of the SMPL-H template surface as a single piece without interior seams, on which the stored positions and normals vary smoothly. We keep the front side, which the wearer typically sees and which alone determines every pose parameter (Sec. 3.2). To separate nearby limbs and fingers, we unfold the mean-shape template posed with abducted limbs and spread fingers. A cut along the frontal silhouette leaves the front side as one disk, which we flatten into a low-distortion, mirror-symmetric layout, starting from a symmetric Tutte embedding [74]. Each pixel of \Omega corresponds to a fixed point of the template surface and stores the position and the normal of this point on the posed body, as in Eq. 3. The map blends the posed template vertices and normals with fixed weights, which gives \mathbf{X}_{B} and its derivatives in closed form.

### S35 · Egocentric Body Rendering

[原文定位](https://arxiv.org/html/2612.37754v1#A1.SS1.SSS0.Px3)

The canonical body map has its own layout, and where each body part appears in the video has to be learned (Sec. 3.2). The body rendering of Eq. 4 provides this correspondence by drawing the part of the body that the head camera sees at the pixels where it appears in the video. We rasterize it at the resolution of the video, and each pixel stores the value of the front-most surface. The rasterization omits the head and the neck, which matter little in the egocentric view, and the fingers, which are held in a fixed pose.

### S36 · Noise State

[原文定位](https://arxiv.org/html/2612.37754v1#A1.SS2.SSS0.Px1)

As described in Sec. 3.3, the intermediate state \mathcal{E}_{\sigma_{E}} of Eq. 5 interpolates between a clean state \mathcal{E}_{0} and a noise state \mathcal{E}_{1} , the random pose from which sampling starts. We sample the camera and body poses of \mathcal{E}_{1} independently for each frame from Gaussians in the tangent spaces of the pose manifold, with statistics from the training windows. Every frame of \mathcal{E}_{1} is thus a valid pose that can be rendered. The camera statistics depend on the frame index, since the world frame is anchored at the first camera. We draw the body shape once for each window.

### S37 · Least-Squares Projection

[原文定位](https://arxiv.org/html/2612.37754v1#A1.SS2.SSS0.Px2)

The network predicts a velocity \hat{\mathbf{U}} for every map value, and such a dense prediction generally does not correspond to a pose update. As described in Sec. 3.3, the projection P of Eq. 7 maps it to the pose velocity \hat{\boldsymbol{\xi}} that best explains it, the least-squares solution whose induced map velocity \mathbf{J}\hat{\boldsymbol{\xi}} is closest to \hat{\mathbf{U}} . This keeps the state on the pose manifold. The least-squares problem is linear and has a closed-form solution, which is algebraic for the camera. The translation velocity of a frame is an average of the predicted center velocities over its pixels, and the rotation velocity is a least-squares fit to the predicted ray velocities, without the components that move the center and the heading of the first camera. For the body, we solve

\begin{gathered}\hat{\boldsymbol{\xi}}_{B}=\operatorname*{arg\,min}_{\boldsymbol{\xi}^{\prime}_{B}}\sum_{t,u}\Big(\frac{\|\boldsymbol{e}^{x}_{t}(u)\|^{2}}{s_{P}^{2}}+\frac{\|\boldsymbol{e}^{n}_{t}(u)\|^{2}}{s_{N}^{2}}\Big),\\

\boldsymbol{e}=\mathbf{J}_{B}\,\boldsymbol{\xi}^{\prime}_{B}-\hat{\mathbf{U}}_{B},\end{gathered}

(S1)

where \mathbf{J}_{B} is the Jacobian of the body map with respect to the SMPL-H parameters, namely the joint rotations, the root pose, and the shape. The residual \boldsymbol{e} has a position part \boldsymbol{e}^{x}_{t}(u) and a normal part \boldsymbol{e}^{n}_{t}(u) at pixel u of \Omega in frame t . The standard deviations s_{P} and s_{N} of the body-map positions and normals over the training set balance the two parts. The frames couple only through the shape velocity, and we solve the problem exactly over the window.

### S38 · A.3 Architecture

[原文定位](https://arxiv.org/html/2612.37754v1#A1.SS3)

As described in Sec. 3.4, the embodied tower takes the raymap and the body rendering as screen tokens and the body map as body-map tokens. Each map has its own convolutional encoder and decoder. Since the maps carry less information than the video, their encoders use twice the spatial compression of the video. Each screen token covers 2\times 2 video tokens, and the body map has the same number of tokens. The frames follow the temporal grouping of the video VAE. The camera and rendering encodings are summed into the screen tokens. Each screen token has the rotary position at the center of the 2\times 2 video tokens it covers. The body-map tokens are assigned rotary positions to the right of the video grid in self- and cross-attention, since a body-map pixel u and an image pixel i at the same grid index refer to different places. The embodied tower receives \sigma_{E} through a copy of the backbone’s timestep embedder. Following VACE [35], every fourth layer also adds the hidden state of each screen token to the 2\times 2 video tokens it covers, through a zero-initialized gated MLP.

### S39 · Appendix B Analysis of Map Noise

[原文定位](https://arxiv.org/html/2612.37754v1#A2)

Sec. 3.3 of the main paper adds noise to the pose instead of the maps, since the maps of one frame spread its 75 pose values over more than a million map values. We analyze independent noise on the maps, first without a model and then with the Per-pixel noise variant of Tab. 4.

Table S1: Pose error under noise on the maps and on the pose. With independent noise on the map values, a least-squares fit recovers the pose from the noisy maps, without the video and with the shape known. With our noise on the pose, the error is that of the noisy pose. The pelvis-frame MPJPE removes the pelvis position and orientation.

Noise

Noise level \sigma_{E}

0.1

0.3

0.5

0.7

0.9

Camera rotation (∘)

Noise on maps

0.01

0.03

0.08

0.18

0.69

Noise on pose (ours)

5.9

17.8

29.7

41.5

53.4

Camera translation (cm)

Noise on maps

0.02

0.06

0.14

0.33

1.28

Noise on pose (ours)

8.2

24.5

40.8

57.1

73.4

Pelvis-frame MPJPE (cm)

Noise on maps

0.02

0.09

0.21

0.48

1.88

Noise on pose (ours)

2.1

6.1

10.1

13.9

17.6

Table S2: Redundancy of map noise. The redundancy factor \rho of each pose component and the shift 5\sqrt{\rho} at which map noise on it matches the signal-to-noise ratio of the video latents at shift 5.

Component

\rho

Shift 5\sqrt{\rho}

Camera rotation

3.37\times 10^{5}

2,902

Camera translation

2.07\times 10^{5}

2,277

Body joints

5.39\times 10^{2}

116

Root rotation

8.25\times 10^{3}

454

Root translation

3.32\times 10^{4}

911

### S40 · Pose Recovery from Noisy Maps

[原文定位](https://arxiv.org/html/2612.37754v1#A2.SS0.SSS0.Px1)

A least-squares fit recovers the poses from ground-truth maps of test windows whose normalized values are interpolated toward independent Gaussian noise at level \sigma_{E} (Tab. S1). At \sigma_{E}=0.9 , the fit recovers the camera rotation to 0.7∘ and the body joints to 1.9 cm, while a pose with our noise of the same level is 53.4∘ and 17.6 cm away. Independent noise averages out over the map values that repeat the same pose, whereas noise on the pose moves all of them together.

Figure S1: Noise levels of the sampling steps. The noise level over the 35 sampling steps, for the shift s=5 of the video and for the shifts s=5\sqrt{\rho} that map noise requires for the body joints and the camera rotation (Tab. S2). At the shift of the camera rotation, every step starts above 0.98. The inset enlarges the boxed range.

We quantify this redundancy with the argument behind the resolution-dependent schedule shift of SD3 [18]. When n pixels share one value, independent noise leaves an uncertainty about this value that is \sqrt{n} times smaller, and reaching the same uncertainty requires a schedule shift \sqrt{n} times larger. On the maps, the shared value is the pose. For independent noise of unit variance on the normalized map values, the least-squares estimate of the pose has, to first order, covariance (\mathbf{J}^{\top}\mathbf{J})^{-1} , where \mathbf{J} is the Jacobian of the normalized maps with respect to the pose. For a pose component k whose noise state has variance v_{1} , the redundancy factor

\rho=\frac{v_{1}}{\big[(\mathbf{J}^{\top}\mathbf{J})^{-1}\big]_{kk}}

(S2)

takes the role of n , and matching the video latents at shift 5 requires a shift of 5\sqrt{\rho} .

Tab. S2 lists \rho and this shift for each pose component. The camera rotation requires a shift of 2,902 and the body joints one of 116, against 5 for the video. No single schedule shift serves both, and even within the body map, the joints and the root translation require shifts 8 times apart. At the shift of the camera rotation, all 35 sampling steps start above the noise level 0.98 (Fig. S1). For the camera, \rho grows with the number of pixels, as n does with the resolution of an image [31].

### S41 · Video VAE

[原文定位](https://arxiv.org/html/2612.37754v1#A2.SS0.SSS0.Px2)

Encoding the maps with the video VAE (Sec. 3.3) distorts the head motion and keeps the redundancy. With the camera centers scaled to the bounded input range of the VAE, the head translation between consecutive frames has a mean error of 57% of the mean true motion after encoding and decoding. The VAE reduces the number of values 64-fold, so the latents of a window still hold hundreds of values per pose value. With the Jacobian of the latents with respect to the pose in Eq. S2, noise on the latents still requires a shift of 711 for the camera rotation and 33 for the body joints, far above the shift 5 of the video. In contrast, our noise on the pose has no such factor, and every component uses the shift 5 of the video.

### S42 · Dependence on the Input Video

[原文定位](https://arxiv.org/html/2612.37754v1#A2.SS0.SSS0.Px3)

As discussed in Sec. 3.3, a model trained with independent noise on the maps can read the pose from the noisy maps and ignore the video. We test this with two models of the ablation in Tab. 4, ours and Per-pixel noise. First, we give each model the noisy ground-truth state of a window with either its own video or the video of a paired window from a different wearer, and read the pose estimate of one network evaluation (Tab. S3). Per-pixel noise has a body error below 2.2 cm with either video, since its noisy maps already reveal the pose (Tab. S1). Our model instead follows the video, and at \sigma_{E}=0.9 its body is closer to the paired window than to the original one in 219 of 240 test windows. Second, we switch the input video from window A to window B during sampling, as in Fig. 7c, for 60 pairs of test windows (Tab. S4). After a switch at a noise level of 0.9, our model reconstructs B as accurately as when it sees B from the start, while Per-pixel noise keeps the body of A at every switch level, even at 0.98. In reconstruction, sampling starts from maps that contain no ground-truth pose. Without this shortcut, Per-pixel noise has the highest reconstruction errors among the variants of Tab. 4.

Table S3: Single-step pose estimate with either input video. Errors are against the ground truth of the window whose noisy state the model receives. Our model follows the video and has the higher error with the paired window, while Per-pixel noise reads the pose from its noisy maps and has low errors with either video.

Method

Input video

Noise level \sigma_{E}

0.5

0.7

0.9

0.95

Pelvis-frame MPJPE (cm)

Per-pixel noise

same window

1.12

1.17

1.52

2.00

paired window

1.16

1.21

1.61

2.14

Ours

same window

3.55

5.17

7.76

8.45

paired window

5.59

9.86

17.68

18.90

W-Rot. (∘)

Per-pixel noise

same window

1.51

1.52

1.65

1.90

paired window

3.53

3.61

3.97

4.61

Ours

same window

2.98

3.82

5.88

6.98

paired window

42.35

56.71

63.96

64.66

Table S4: Reconstruction after a switch of the input video. W-Rot. in degrees and pelvis-frame MPJPE in cm against windows A and B, with the closer one in bold. The video switches from A to B at the given noise level. EgoUniVerse follows B for switches down to 0.7, while the body of Per-pixel noise stays closer to A.

Method

Input video

Error to A

Error to B

W-Rot. \downarrow

MPJPE \downarrow

W-Rot. \downarrow

MPJPE \downarrow

Per-pixel noise

A only

14.0

11.0

61.7

20.5

A \rightarrow B at 0.98

36.6

12.0

34.4

19.2

A \rightarrow B at 0.9

29.2

11.3

42.0

19.7

A \rightarrow B at 0.7

21.7

11.1

50.1

20.0

A \rightarrow B at 0.5

17.3

11.0

55.4

20.2

B only

61.0

21.1

14.1

11.8

Ours

A only

3.8

8.5

63.3

20.2

A \rightarrow B at 0.98

63.5

20.1

3.9

8.5

A \rightarrow B at 0.9

63.5

20.1

3.8

8.6

A \rightarrow B at 0.7

63.2

17.2

4.0

11.8

A \rightarrow B at 0.5

56.5

10.9

9.8

17.6

B only

63.5

20.1

3.9

8.5

Figure S2: Released and refined body labels. The released NymeriaPlus bodies float in front of the seated wearer, miss the raised hands in the egocentric view, and bend less than the wearer in the kitchen. Our labels align with the wearer in both views.

### S43 · C.1 Refined NymeriaPlus Labels

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS1)

As described in Sec. 3.5, our maps require body labels that align with the egocentric video. Our refined labels for 1,002 NymeriaPlus recordings from 225 wearers align with the wearer in both the egocentric and the exocentric video (Fig. S2). They lower the median exocentric re-projection error from 26.3 to 7.2 pixels.

### S44 · Misalignment of the Released Labels

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS1.SSS0.Px1)

NymeriaPlus [53, 16] records each wearer with Project Aria glasses, two wristbands, and an Xsens suit, while an observer films the wearer with a second pair of glasses. The released bodies misalign with the wearer in both videos (Fig. 4 and Fig. S2). Their fit penalizes the distance between the wrist joints and the wristbands without the offset of the band on the forearm, and it uses neither video. In the released bodies, the head also moves relative to the glasses, and the body shape changes within a recording.

### S45 · Refining the Labels

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS1.SSS0.Px2)

We refit an SMPL-H body [68] to each recording on a 10 Hz grid, and each source enters the fit for what it measures reliably. The Aria glasses and wristbands are tracked accurately in the world, in both position and orientation, and anchor the head and the forearms. The suit provides the relation between the joints over the whole body, which the anchors alone cannot determine, but it drifts in the world and its calibration to the wearer is imperfect. The anchors and the keypoints of the observer video correct this drift and calibration error, and the detections in the egocentric video align the hands with the video. Hand-eye calibration estimates the mounts of the glasses on the head and of the wristbands on the forearms, so that the fit accounts for the offset between each device and its joint. Per wearer, we fit a fixed shape \beta to the body measurements of the suit and to the body height given by the glasses above the floor. Per frame, we optimize the rotations of the body joints, and the root position places the midpoint of the eyes at the central pupil frame of the glasses. Per recording, we optimize the slowly drifting mounts of the suit segments, a heading correction of the suit, and the height of each foot contact, and refine the mounts of the wristbands.

With Levenberg–Marquardt, we minimize

\displaystyle E={}

\displaystyle E_{\mathrm{head}}+E_{\mathrm{band}}+E_{\mathrm{suit}}+E_{\mathrm{exo}}+E_{\mathrm{ego}}

(S3)

\displaystyle+E_{\mathrm{prior}}+E_{\mathrm{floor}}+E_{\mathrm{body}},

\displaystyle E_{k}={}

\displaystyle\sum_{i}h_{k}\big(\|\boldsymbol{e}_{k,i}\|^{2}/s_{k}^{2}\big),

where each term E_{k} sums squared residuals \boldsymbol{e}_{k,i} scaled by the standard deviation s_{k} of its source, and h_{k} is a Huber loss where the source contains outliers, as in the keypoint terms, and the identity elsewhere. E_{\mathrm{head}} , E_{\mathrm{band}} , and E_{\mathrm{suit}} tie the head to the glasses, the forearms to the wristbands, and the body segments to the mounted suit segments. E_{\mathrm{exo}} and E_{\mathrm{ego}} compare the projected body with the Sapiens2 keypoints [36] in the observer video and with the WiLoR wrist and knuckle detections [63] in the egocentric video. E_{\mathrm{prior}} combines the VPoser pose prior [61] trained on AMASS [54] with a nearest-neighbor prior on AMASS poses. E_{\mathrm{floor}} keeps the heel and the forefoot on the floor at the suit’s contact events. E_{\mathrm{body}} combines joint limits, self-penetration penalties, and temporal smoothness.

### S46 · Quality of the Labels

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS1.SSS0.Px3)

Our labels also agree better with detections that the fit has not seen. In a second fit that holds out part of the detections, the median error on the held-out exocentric keypoints is 28.1 pixels for the released labels and 11.0 pixels for ours, and the held-out egocentric wrist error falls from 11.3 to 8.5 pixels. We also reconstruct the floor from the point cloud of the glasses, which the contact term of the fit does not use. In standing and walking frames, our labels lower the share of frames with a foot more than 3 cm below this floor from 83.9% to 2.1%. The median sliding speed of a foot in contact falls from 1.5 to 0.3 cm/s, and the share of frames in which a forearm penetrates the torso by more than 3 cm falls from 1.2% to 0.02%. NRDF [28], a pose prior outside the fit, places 7.1% of the released poses and 0.4% of ours beyond the 99th percentile of AMASS.

### S47 · Ego-Exo4D Labels

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS2.SSS0.Px1)

We convert the SMPL-X bodies of EE4D-Motion [59] to SMPL-H with a vertex correspondence and inverse kinematics. Their head rotation, fit to sparsely triangulated keypoints, is unstable, so we take it from the Aria glasses, which are rigidly attached to the head and tracked accurately, and drop unreliable windows.

### S48 · Splits

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS2.SSS0.Px2)

To keep the test wearers and locations out of training, we split NymeriaPlus by location, which also separates the wearers since each records at a single location. For Ego-Exo4D, we draw the test takes from the official validation and test takes so that they share no location or wearer with training. The test split holds 10 locations and 40 wearers of NymeriaPlus and 351 takes of Ego-Exo4D.

### S49 · Data and Captions

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS2.SSS0.Px3)

We sample the windows of both datasets in proportion to their counts. Qwen3.8-27B [64] captions each window in the structured caption format of the backbone, which includes a temporal description, and the model takes it as its text prompt.

### S50 · Training

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS3.SSS0.Px1)

As described in Sec. 3.5, we sample a task for each training clip and set the noise levels accordingly. We train with the settings of Tab. S5 and start the map encoders and decoders from scratch. Since the two noise levels follow one schedule at inference, we correlate them in most training samples of joint generation. Joint generation and reconstruction render \mathbf{X}_{R} from the clean estimate of an extra forward pass without gradients, as in self-conditioning. All tasks leave it empty in part of the training samples (Tab. S5), which covers the empty rendering at the initial sampling step and in the w/o rendering row of Tab. 4. As the body covers few pixels, \mathcal{L}_{R} averages separately over body and background pixels.

### S51 · Inference

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS3.SSS0.Px2)

As in the backbone, the UniPC solver [92] advances the video latent in 35 steps, and the embodied state takes the step of Eq. 9 at the same noise levels. Classifier-free guidance, applied to the video whenever the model takes text, has a scale of 6. After sampling, a temporal Gaussian filter with a standard deviation of 0.75 frames smooths the camera and body motions of our model and all ablation variants.

### S52 · Ablation Variants

[原文定位](https://arxiv.org/html/2612.37754v1#A3.SS3.SSS0.Px3)

Sec. 4.5 ablates the representation, the noise, and the body rendering (Tab. 4). All variants share the two towers and their initialization, the data, the tasks, and the noise schedule. All rows of Tab. 4, including Ours, use the EMA weights after 15k steps.

Vector encodes the camera pose and the positions, orientations, and shape of the body into its tokens with linear layers, at the temporal compression of the video latents. To give it the alignment with the video that our body rendering provides, its tokens also carry the image coordinates and the visibility of the projected joints, and it has no \mathcal{L}_{R} . It also keeps our pose noise and our projection. It predicts the velocities of the camera pose and of the joint positions and orientations, which we project onto the pose tangent space.

Table S5: Training settings. The lower rows list the values for joint generation, reconstruction, and simulation.

Initialization

\Block[l]1-3Cosmos3-Nano (both towers)

Optimizer, EMA decay

\Block[l]1-3AdamW, 0.9995

Learning rate

\Block[l]1-3 10^{-5} towers, 10^{-4} map enc./dec.

Schedule

\Block[l]1-330k steps, 1k warmup, decay from 25k

Batch size

\Block[l]1-316 on 16 H100 GPUs

Noise levels

\Block[l]1-3uniform, shift 5

Loss weights

\Block[l]1-3 \lambda_{R}=0.1 , background 0.1 in \mathcal{L}_{R}

Joint

Recon.

Sim.

Task probability

0.5

0.2

0.3

Text dropout

0.1

0.5

0.5

Empty \mathbf{X}_{R} probability

0.5

0.5

0.1

Per-pixel noise keeps our maps and network and adds independent noise to every value of the normalized raymap and body map. It has to predict the clean maps [46], since a velocity target would contain the independent noise of every map value, which the compressed map tokens cannot carry. The clean maps become a velocity for the loss, and we fit the poses to the final maps. Its clean estimate is a map rather than a pose, so it has no pose to render during sampling, and its body rendering is empty except for the given pose in simulation. With an empty rendering at inference, our model is nearly unchanged in reconstruction and joint generation (Tab. 4).

### S53 · Appendix D Evaluation Protocol

[原文定位](https://arxiv.org/html/2612.37754v1#A4)

We detail the test windows, the metrics of Sec. 4.1, and the baselines behind Tabs. 1 to 3.

### S54 · Test Windows

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS1.SSS0.Px1)

We evaluate on 470 NymeriaPlus [16] windows and 330 Ego-Exo4D [21] windows, spread over the recordings, wearers, and activities of the test split. We draw one sample per window from each generative model. The frames are rectified to pinhole images with known intrinsics \mathbf{K} , and the valid region is the fisheye field of view.

### S55 · Reconstruction Metrics

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS1.SSS0.Px2)

We place every method in the world with the ground-truth position and heading of the first camera and give no ground-truth gravity. Our model predicts gravity and metric scale. The other methods take the scale from their outputs or from the Pi3X [79] trajectory they receive, and those that do not predict gravity take it from GeoCalib [76]. W-Rot., W-Trans., and W-MPJPE (Sec. 4.1) use no further alignment, so W-Rot. includes the tilt error of the first frame under the predicted gravity. The joint errors use the 21 body joints that every method predicts, and Wrist compares the wrists in view, each in its own camera frame.

### S56 · Simulation Metrics

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS1.SSS0.Px3)

PSNR and LPIPS [90] are computed over the valid pixels, and FVD [75] follows the evaluation of EgoControl [58]. For Rot. and Trans., Pi3X recovers the camera (\mathbf{R}^{\prime}_{t},\boldsymbol{c}^{\prime}_{t}) from the generated video with \mathbf{K} . Expressing both trajectories relative to their first frame, \tilde{\mathbf{R}}_{t}=\mathbf{R}_{1}^{\top}\mathbf{R}_{t} and \tilde{\boldsymbol{c}}_{t}=\mathbf{R}_{1}^{\top}(\boldsymbol{c}_{t}-\boldsymbol{c}_{1}) , aligns them there and removes gravity from both metrics. Rot. is the mean geodesic angle between \tilde{\mathbf{R}}^{\prime}_{t} and \tilde{\mathbf{R}}_{t} , and Trans. fits one non-negative scale per window,

\displaystyle\alpha

\displaystyle=\max\!\left(0,\;\frac{\sum_{t=1}^{T}\tilde{\boldsymbol{c}}^{\prime\top}_{t}\tilde{\boldsymbol{c}}_{t}}{\sum_{t=1}^{T}\|\tilde{\boldsymbol{c}}^{\prime}_{t}\|^{2}}\right),

(S4)

\displaystyle\text{Trans.}

\displaystyle=\frac{1}{T-1}\sum_{t=2}^{T}\big\|\alpha\,\tilde{\boldsymbol{c}}^{\prime}_{t}-\tilde{\boldsymbol{c}}_{t}\big\|.

### S57 · Hand Metric

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS1.SSS0.Px4)

Hand (Sec. 4.1) takes the given body and camera as the reference in simulation and the generated ones in joint generation. The reference point of a hand is the mean of the base joints of its four fingers, excluding the thumb, projected with \mathbf{K} and the reference camera, and a hand is in view when it lies in front of the camera and projects into the valid region. The detections of a frame are matched one to one to its reference hands regardless of side, and an unmatched hand counts as a miss. Detections without a reference hand are rare, at 0.04 to 0.05 per frame for our model and 0.05 to 0.10 for the baselines. We train our own hand detector, a small head on frozen DINOv2 [57] features, since the detectors released with HaMeR [62] and HaWoR [88] do not transfer to these videos. With the released detectors, the Wrist error of EgoAllo + HaMeR on NymeriaPlus is three times as high as with ours. Our detector is trained on real training videos with the projected ground-truth hand points as labels. Hand uses this detector, and HaMeR and HaWoR run on its hand boxes.

### S58 · Joint Generation

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS1.SSS0.Px5)

In Tab. 3, the reference motion of UEM \rightarrow EgoControl is the UniEgoMotion output that EgoControl receives. For Ours \rightarrow EgoAllo + HaMeR, Hand uses the body that EgoAllo reconstructs from our video, and Rot. and Trans. do not apply, as its camera comes from Pi3X.

### S59 · Reconstruction

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS2.SSS0.Px1)

The reconstruction baselines receive only the egocentric RGB video and the known calibration of the head camera (Tab. S6). The methods that take the Pi3X head trajectory (∗) also need the gravity and the floor height, and ReViV needs the gravity. Neither is known in our setting or given to our model, so we estimate the gravity with GeoCalib and the floor with a head-height rule, which places it 1.49 m below the 90th percentile of the head height in the window, the median offset on the NymeriaPlus training set. We also re-train UniEgoMotion [59] from scratch on our training windows, with its official code and recipe and the SMPL-H body.

Table S6: Baseline protocols. Inputs and weights of the baseline rows in Tabs. 1 to 3. \mathbf{K} denotes the known intrinsics of our 512\times 512 frames, and ∗ marks the methods that take the Pi3X head trajectory.

Tab.

Method

Input in our protocol

Weights

1

Pi3X [79] + GeoCalib [76]

video at 10 fps, \mathbf{K}

released

1

ViPE [32] + GeoCalib [76]

video at 10 fps, \mathbf{K} fixed

released

1

EgoAllo∗ [85] + HaMeR [62]

head at 30 fps, gravity, floor, HaMeR hands

released

1

UniEgoMotion∗ [59]

head at 10 fps, gravity, floor, DINOv2 features at focal length 150

released

1

re-trained on our data

head at 10 fps, gravity, floor, DINOv2 features of our frames

from scratch

1

OmniEgoCap∗ [13] + HaWoR [88]

head at 30 fps, gravity, floor, HaWoR wrists

released

1

ReViV [52]

video at 16 fps in three chained 2 s segments, gravity for the tilt

released

1

EgoMo3R [60]

video at 10 fps at focal length 150, own gravity and floor

released

2

Cosmos3-Nano [56]

first frame at 640\times 640 , camera and wrist actions at its native 15 fps

released, no text

2

EgoControl [58]

first frame, 22 joints and head camera at 512\times 512

Cosmos-Predict2, 100k steps

2

PEVA-XXL [3]

first frame, 22 joints and head camera at 256\times 256

from scratch, 90k steps

3

UEM \rightarrow EgoControl

first frame, caption for UniEgoMotion

both re-trained

3

Ours \rightarrow EgoAllo + HaMeR

our generated video, \mathbf{K}

released

### S60 · Simulation

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS2.SSS0.Px2)

We re-train EgoControl [58] and PEVA-XXL [3] with their official code on our training windows. As the original EgoControl does, we start from the 2B 480p model of Cosmos-Predict2 [1]. Its action is the 22 SMPL-H joints and the head camera, and as the original takes no text, we give it a zero text embedding. PEVA-XXL trains from scratch with the same action. Our backbone, the public Cosmos3-Nano [56], runs in its action-conditioned forward-dynamics mode, with the relative poses of the camera and the two wrists between frames as actions and an empty prompt, since no method takes text in Tab. 2. Fig. S7 also shows its camera-only mode, with the relative pose of the camera as the only action.

### S61 · Joint Generation

[原文定位](https://arxiv.org/html/2612.37754v1#A4.SS2.SSS0.Px3)

Since joint generation takes the caption, the UniEgoMotion of the cascade UEM \rightarrow EgoControl also takes text. It encodes the temporal description of the caption with the T5-v1.1-XL text encoder [66] and appends the text tokens to its cross-attention context. It starts from the real first frame, and a fixed head-to-camera transform attaches the head camera to its body. EgoControl then generates the video from this motion. Ours \rightarrow EgoAllo + HaMeR takes our generated frames and \mathbf{K} and estimates every other input of Tab. 1, including the hand boxes, from them.

### S62 · E.1 Reconstruction

[原文定位](https://arxiv.org/html/2612.37754v1#A5.SS1)

Table S7: Baselines with ground-truth inputs. W-MPJPE and PA-MPJPE in cm on the 800 test windows. Each baseline runs as in Tab. 1, with the ground-truth gravity direction of the first frame (+ gravity), with the ground-truth floor height in addition (+ floor), and with the ground-truth device trajectory in addition (+ traj.). ReViV takes neither the floor nor a trajectory, and EgoMo3R, which takes none of these inputs, is left out. EgoUniVerse receives none, and the last row places its predicted body with the ground-truth camera.

Method

W-MPJPE \downarrow

PA-MPJPE \downarrow

Tab. 1

+ gravity

+ floor

+ traj.

Tab. 1

+ gravity

+ floor

+ traj.

NymeriaPlus

EgoAllo∗ [85] + HaMeR [62]

25.6

20.8

18.4

14.3

11.9

11.2

10.1

8.8

UniEgoMotion∗ [59]

24.6

20.6

19.0

16.9

9.4

9.1

8.5

8.5

re-trained on our data

22.9

18.1

15.2

12.7

7.7

7.3

6.8

6.7

OmniEgoCap∗ [13] + HaWoR [88]

23.2

18.4

15.6

12.0

9.7

9.0

8.0

7.7

ReViV [52]

30.2

27.9

–

–

9.4

9.4

–

–

Ours

11.4

–

–

–

4.8

–

–

–

placed with the ground-truth camera

–

–

–

7.8

–

–

–

4.8

Ego-Exo4D

EgoAllo∗ [85] + HaMeR [62]

34.1

26.0

23.8

16.1

12.6

11.3

10.9

9.8

UniEgoMotion∗ [59]

29.9

24.7

16.9

11.7

7.9

7.5

6.9

6.7

re-trained on our data

31.5

24.2

18.5

12.7

9.7

8.9

7.5

7.1

OmniEgoCap∗ [13] + HaWoR [88]

32.0

23.5

20.9

13.6

11.2

9.9

9.1

8.6

ReViV [52]

34.7

33.5

–

–

13.6

13.6

–

–

Ours

12.5

–

–

–

5.6

–

–

–

placed with the ground-truth camera

–

–

–

9.5

–

–

–

5.6

Look-down angle

Windows

GeoCalib

Ours

Mean

>30^{\circ}

Mean

>30^{\circ}

below 0^{\circ}

137

3.19∘

2%

2.47∘

0%

0^{\circ} – 15^{\circ}

163

1.86∘

1%

1.54∘

0%

15^{\circ} – 30^{\circ}

157

4.15∘

4%

2.03∘

1%

30^{\circ} – 45^{\circ}

159

8.77∘

8%

1.96∘

0%

45^{\circ} – 60^{\circ}

93

18.49∘

19%

2.18∘

0%

60^{\circ} – 75^{\circ}

65

47.86∘

58%

2.65∘

0%

above 75^{\circ}

26

61.08∘

69%

3.85∘

0%

All

800

11.51∘

12%

2.12∘

0.1%

Table S8: Gravity error by viewing direction. We group the 800 test windows by the angle of the optical axis below the horizon in the first frame and report the first-frame gravity error of GeoCalib and of EgoUniVerse in reconstruction, as the mean and the share of windows above 30^{\circ} .

Figure S3: Gravity in views that look down. The arrows show the gravity direction in the first frame of two test windows that look down by more than 60^{\circ} , with the gravity errors below.

Table S9: Body errors by the accuracy of the estimated gravity and floor. W-MPJPE and PA-MPJPE in cm over both datasets, on all test windows and on the subsets selected by the gravity error of GeoCalib and by the error of the estimated floor height. The number of windows is given in parentheses. The baselines are those that take the estimated gravity and floor.

Method

All (800)

Gravity \leq 5^{\circ} (643)

+ floor \leq 15 cm (396)

Gravity >30^{\circ} (97)

W-MPJPE \downarrow

PA-MPJPE \downarrow

W-MPJPE \downarrow

PA-MPJPE \downarrow

W-MPJPE \downarrow

PA-MPJPE \downarrow

W-MPJPE \downarrow

PA-MPJPE \downarrow

EgoAllo∗ [85] + HaMeR [62]

29.1

12.2

21.1

11.3

17.8

10.0

83.8

18.8

UniEgoMotion∗ [59]

26.8

8.8

20.5

8.4

15.9

7.4

69.8

11.2

re-trained on our data

26.4

8.6

18.9

7.8

15.0

6.6

78.6

14.1

OmniEgoCap∗ [13] + HaWoR [88]

26.8

10.3

18.6

9.2

14.6

7.4

82.2

17.9

Ours

11.8

5.2

11.9

5.2

11.4

4.8

11.4

5.0

Our model stays the most accurate when the baselines receive the ground-truth gravity direction of the first frame and the ground-truth floor height, the lowest point of the ground-truth body in the window (Tab. S7). With both, the best baseline has a W-MPJPE of 15.2 cm on NymeriaPlus and 16.9 cm on Ego-Exo4D, against 11.4 and 12.5 cm for our model from the video alone. With the trajectory of the device in place of their Pi3X trajectory as well, the baselines are placed with the ground-truth camera. Placed with the same camera (last row), our body has a W-MPJPE of 7.8 and 9.5 cm, against 12.0 and 11.7 cm for the best baseline.

The gap to the baselines widens where their estimated gravity and floor fail. The gravity error of GeoCalib rises as the first frame looks further below the horizon (Tabs. S8 and S3). Our model predicts the gravity direction together with the body, has the lower error in every group, and reduces the mean over all windows from 11.5^{\circ} to 2.1^{\circ} . The best baseline of each group has a W-MPJPE of 14.6 cm where the estimated gravity and floor are accurate and 69.8 cm where the gravity error of GeoCalib exceeds 30^{\circ} (Tab. S9). Ours is 11.4 cm in both groups. Fig. S5 compares all body estimators of Tab. 1 qualitatively. On the windows where the wearer kneels at a game table and plays the guitar seated, the W-MPJPE of our model is less than half that of the best baseline. Fig. S6 follows our reconstruction through whole motions.

### S63 · E.2 Simulation

[原文定位](https://arxiv.org/html/2612.37754v1#A5.SS2)

Without text, as in Tab. 2, our model follows the given motion more closely than the baselines (Fig. S7). On the stairs, it climbs in step with the reference until the last frame, while EgoControl reaches the landing within three seconds and continues onto the upper floor. The Hand scores of PEVA-XXL and Cosmos3-Nano in Tab. 2 stay near or below the level of a static video of the first frame (Sec. 4.1). In the one third of the test windows with the largest camera translation, our model has a Trans. of 16.4 cm, against 23.6 cm for EgoControl, the closest baseline.

With the caption of the window, our model also generates what the first frame does not show, such as the plates behind the closed cabinet doors (Fig. S8).

Figure S4: Attention during joint generation. We overlay the attention from the body-map tokens of each hand to the video tokens, at three of the 35 sampling steps, on the final generated video. At step 3, each hand already attends to where it appears in this video.

### S64 · E.3 Joint Generation

[原文定位](https://arxiv.org/html/2612.37754v1#A5.SS3)

We generate from the first frame of one test window with three author-written prompts, which make the wearer raise both hands, walk to the stovetop, or crouch by the kitchen island (Fig. S9). The generated body overlaps the arms and hands of the generated video (Fig. S10). In the door sample, the body in 3D walks 4.0 m to the door and extends its right arm as the hand reaches for the handle in the video. Over the test windows, the jointly generated body scores 11 to 12 points higher on Hand than the body that EgoAllo + HaMeR reconstructs from the same generated videos (Tab. 3). Over the 800 test windows, the generated cameras travel 92% of the distance of the real cameras, against 78% for the UEM \rightarrow EgoControl cascade.

Table S10: Video quality in joint generation. FVD, JEDi, and CLIP-SIM on the 800 test windows. The real videos have a CLIP-SIM of 30.03 on NymeriaPlus and 32.17 on Ego-Exo4D.

Metric

NymeriaPlus

Ego-Exo4D

UEM \rightarrow EgoControl

Ours

UEM \rightarrow EgoControl

Ours

FVD \downarrow

111

114

242

200

JEDi ( \times 100 ) \downarrow

0.170

0.119

0.225

0.102

CLIP-SIM ( \times 100 ) \uparrow

29.48

30.05

31.49

31.61

### S65 · Initial Body Pose

[原文定位](https://arxiv.org/html/2612.37754v1#A5.SS3.SSS0.Px1)

EgoTwin [81] requires the initial body pose as an input (Sec. 4.4). Our model instead infers it, together with the direction of gravity, from the first frame and the text in joint generation (Sec. 3.1), with a W-MPJPE of 11.1 cm and a gravity error of 2.7^{\circ} . On the first frame of the same windows, the re-trained UniEgoMotion, which sees the whole video, has a W-MPJPE of 20.3 cm, and GeoCalib has a gravity error of 11.5^{\circ} (Tab. S8).

### S66 · Video Quality

[原文定位](https://arxiv.org/html/2612.37754v1#A5.SS3.SSS0.Px2)

We compare the generated videos with the real videos of the same windows by FVD [75] and JEDi [51], and measure CLIP-SIM between the CLIP [65] embeddings of the caption’s temporal description and of the video frames (Tab. S10). Our model has the lower JEDi on both datasets and the lower FVD on Ego-Exo4D, and its CLIP-SIM is close to that of the real videos.

### S67 · Attention Maps

[原文定位](https://arxiv.org/html/2612.37754v1#A5.SS3.SSS0.Px3)

Fig. 6 shows the cross-attention from the body-map tokens of one body part to the video tokens of the same frame, in one reconstruction step from the ground-truth state noised to \sigma_{E}=0.6 . In joint generation, the same attention forms by step 3 of 35 (Fig. S4).

### S68 · E.4 Challenging Cases

[原文定位](https://arxiv.org/html/2612.37754v1#A5.SS4)

Fig. S11 shows challenging cases of the three tasks. In reconstruction, the W-MPJPE of our model is at most 25 cm in 768 of the 800 test windows, and that of the best baseline, the re-trained UniEgoMotion, in 565. The largest world-frame errors come from fast locomotion such as soccer and basketball, where the predicted camera drifts. With the same body placed with the ground-truth camera, most of the windows above 25 cm fall below 15 cm. Limbs that never enter the view fall back to a typical pose. In joint generation, the generated camera and the camera recovered from its video disagree most in the soccer windows of Ego-Exo4D. Without them, Trans. on Ego-Exo4D falls from 11.4 to 4.9 cm (Tab. 3).

Figure S5: Reconstruction, compared with the baselines. EgoUniVerse has the lowest W-MPJPE in all four windows. EgoAllo, UniEgoMotion (UEM), and OmniEgoCap receive the ground-truth gravity direction and floor height as in Tab. S7, ReViV receives the ground-truth gravity direction, and EgoMo3R and EgoUniVerse receive neither. For each window, the top row draws the body of each method on an input frame, and the bottom row shows it in 3D over the outline of the ground truth. The number below each 3D view is the W-MPJPE over the whole window in cm. The left margin gives the time of the frame and the mean position error of the Pi3X head trajectory in the window, aligned to the ground truth at the first frame. For display, we fit SMPL-H to the joints that UniEgoMotion, ReViV, and EgoMo3R output.

Figure S6: Reconstruction over time. For each test window, the top row shows five frames of the input video with the outline of the reconstructed body, and the bottom row shows the reconstructed body and head camera of each frame in 3D with the camera path so far. The wearers walk across a living room and extend an arm, bend over a table, and straighten up from a bicycle wheel to reach for the workbench. The first two windows are from NymeriaPlus, and the third is from Ego-Exo4D.

Figure S7: Simulation, compared with the baselines. The white outline is the given body. No method takes text, as in Tab. 2, and Cosmos3-Nano runs in both action modes (Appendix D). This window is from NymeriaPlus and the one on the next page from Ego-Exo4D.

Figure S7: Simulation, compared with the baselines (continued). A window from Ego-Exo4D. EgoUniVerse lowers the view to the mannequin with the reference, while EgoControl stays farther back.

Figure S8: Simulation with a text prompt. For each window, the rows show the reference video and the video of EgoUniVerse, which also takes the caption of the window at a text guidance scale of 6. The lines above each window quote the caption, and the white outline is the given body. In the third window, the first frame shows only shelves, and the caption adds the kitchen, the granite-topped island, and the second person with a plate. All windows are from NymeriaPlus.

Figure S9: Joint generation from one first frame with three author-written prompts. For each prompt, quoted above its block, the top row shows the first frame and four frames of the generated video with the outline of the generated body, and the bottom row shows the generated body and camera of each frame in 3D. The outline on the first frame is the initial body pose generated for each prompt.

Figure S10: Joint generation. From a text prompt and the first frame, EgoUniVerse generates the video, the body, and the camera together. Each sample shows five frames of the generated video with the outline of the generated body, and below each frame the generated body and camera in 3D. These samples are from NymeriaPlus, and the next page shows samples from Ego-Exo4D.

Figure S10: Joint generation (continued). Samples from Ego-Exo4D.

Figure S11: Challenging cases. Reconstruction (top), simulation (middle), and joint generation (bottom). In reconstruction, the wearer on a swing is reconstructed standing. Every method has a W-MPJPE above 34 cm on this window, with or without the ground-truth gravity and floor that the baselines receive here. With the arms raised out of view, no method raises them. In simulation, the wearer takes a balloon and turns around. With the caption, EgoUniVerse generates the balloon and the hand that reaches for it but loses the balloon during the turn. In joint generation, the generated camera travels farther than the camera recovered from the generated video, while the generated body still agrees with the video.
