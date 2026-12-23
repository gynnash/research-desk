---
schema_version: 1
kind: original_snapshot
title: 'StateFlow: Modeling Out-of-Sight State Evolution of Video World Model'
source_id: paper-a987331d-65f7-412c-80ed-e1255ab1ea00
source: arXiv
authors:
- Ji, Sihui
- Wang, Tianyu
- Liu, Shaoteng
- GE, Chongjian
- Di, Zonglin
- Lin, Zhe
- Zhao, Hengshuang
published_at: '2026-12-18'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.31529v1
captured_at: '2026-12-23T02:08:22.923688+00:00'
content_sha256: bb81abb226b9f184d8adfccc0a733f68775c616b9a45284f3ac64a8b0d581fef
coverage: full_text
research_coverage: full_text
---

# StateFlow: Modeling Out-of-Sight State Evolution of Video World Model

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.31529v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.31529v1)；响应 SHA-256：`971fe7fe6e43ede288d51e9ce04670b8f7fe37d5a6ae0d7f32f6576c1e04db79`；抓取时间：2026-12-23T02:07:26.852076+00:00。
- [text/html](https://arxiv.org/html/2612.31529v1)；响应 SHA-256：`f4b9ee4487346a9229689b434e382bb97bc8d430804bb414e83f08f3b8fea13d`；抓取时间：2026-12-23T02:07:31.149538+00:00。

## 抽取正文

### S1 · StateFlow: Modeling Out-of-Sight State Evolution of Video World Model

[原文定位](https://arxiv.org/html/2612.31529v1)

Sihui Ji

Tianyu Wang

Shaoteng Liu

Chongjian GE

Zonglin Di

Zhe Lin

Hengshuang Zhao

Affiliation: [

Affiliation: [

\authorbreak

1]The University of Hong Kong

2]Adobe Research \contribution[*]Work done during an internship at Adobe Research \contribution[†]Corresponding author

\adobedata[Project Page]https://sihuiji.github.io/StateFlow.github.io/

{adobeabstract}Current world models can predict future videos conditioned on control signals and historical observations, but mostly focus on static scenes and fail to model how the world evolves out of sight.

We study Out-of-Sight State Evolution, predicting how previously observed states have progressed when they return to view, requiring plausible state evolution and consistent static attributes.

To address this, we propose StateFlow. First, Space-Time Aware Memory organizes historical frames in a spatio-temporal space indexed by camera pose and time.

When generating each chunk, we select frames to maximize spatio-temporal coverage, providing spatial context and temporal evidence for consistent, plausible state prediction.

Second, we introduce a two-stage training curriculum: video-splicing pretraining inserts unrelated clips into videos to simulate camera look-away during event progression, improving generalization across diverse types of state evolution; fine-tuning on a customized dataset then enables smooth world changes along camera-revisit trajectories.

Experiments on our benchmark and public benchmarks show that our method outperforms existing baselines.

Figure 1: Out-of-sight state evolution under camera departures and returns. Given a two-second video prefix or an image, a text prompt, and a camera trajectory that looks away and returns, StateFlow evolves the states while out of sight: the balloon keeps rising, and the kitten and robot vacuum keep moving. Curves below trace the state progression, with dashed segments marking out-of-sight intervals.

### S2 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.31529v1#S1)

The real world is dynamic: objects keep moving and changing whether or not anyone is watching.

A balloon keeps rising, and a robot vacuum keeps crossing the floor, even after the observer looks away (figure 1).

The height of the balloon and the position of the robot vacuum are examples of what we call dynamic states: properties of the scene that change over time.

To serve as a real-world simulator for application, such as autonomous driving [25, 1, 33] and embodied AI [24, 7, 36, 14], a video world model must capture how dynamic states evolve, even while they are out of view.

We study this problem as out-of-sight state evolution: when the camera looks away from a region and later returns, the model must predict how the region evolves after the unobserved interval.

A correct prediction typically needs to meet two requirements.

(1) Static attributes, such as the scene layout and unchanged background, need spatial consistency. That’s to say, they should stay the same as in earlier observations.

(2) Dynamic states need plausible state evolution. When the scene comes back into view, the dynamic states should have progressed in line with the observed history and the elapsed time. In figure 1, the balloon is higher and the robot vacuum has moved farther when the camera returns.

Existing methods fall into two groups.

Two-stage methods [6, 5, 26] first generate the unseen evolution in videos from fixed auxiliary viewpoints, then transfer the evolved content to the target view, which adds generation cost and lets errors from both stages accumulate in the final video.

End-to-end methods instead generate the target view directly, typically conditioned on a memory of historically generated context.

Most of them rely on camera-based retrieval for context modeling [28, 23, 29], which is capable of keeping the static scene consistent.

However, methods that model dynamic states [2, 35] have no explicit temporal guidance in context retrieval, so the model must learn by itself which past frames reveal how a state has evolved.

Learning this ability calls for large model capacity and abundant training data that combine camera revisits with diverse state changes.

This raises a natural question: can we incorporate context retrieval based on joint camera pose and time into an end-to-end model, so that it achieves spatial consistency and plausible state evolution more effectively?

In this work, we present StateFlow, an end-to-end chunk-wise autoregressive video diffusion model designed for out-of-sight evolution. StateFlow addresses the challenge from both the memory and training designs.

On the memory side, we introduce Space-Time Aware Memory (STAM), which explicitly models context considering both space and time by selecting a fixed number of past frames that show both the scene layout and how dynamic states have changed over time.

On the training side, we design a state evolution curriculum that teaches the model to use the memory to predict how states evolve across unobserved intervals.

Specifically, STAM stores every generated frame together with its camera pose and frame index.

It measures the distance between frames in a joint space of camera pose and time, combining their differences in camera position, orientation, and frame index.

Before generating each chunk, STAM selects a fixed number of memory frames that maximize the coverage of the history in this space, so the attention cost per chunk stays constant as the video grows.

Coverage over camera poses supports spatial consistency by keeping views of regions seen earlier, and coverage over time supports plausible state evolution by keeping observations from different moments.

Each memory frame also keeps its original frame index in the temporal positional encoding, so the model knows the time elapsed since that observation.

Our curriculum builds on two observations: real-world videos that combine camera revisits with diverse state changes are rare, and learning to predict a state after an unobserved interval does not require camera motion.

These observations motivate us to first teach state evolution with ordinary videos and then add camera revisits.

In the first stage, we take real-world videos with state changes and replace the middle part of each with an unrelated clip that mimics a camera looking away. The model must then predict the evolved state from a history that also contains unrelated content. Since videos with state changes are abundant, this stage covers diverse types of state evolution.

In the second stage, we fine-tune the model on StateFlowData, which we build from 3D rendering, video reshooting, and video synthesis to combine camera revisits with evolving states. This stage teaches the model to generate smooth and consistent videos along camera-revisit trajectories.

For evaluation, the existing WRBench [18] includes only six action types, which cannot cover the diverse state changes found in the real world.

We therefore build StateFlowBench, which covers a broader range of state changes, e.g., directed motion, deformation, and filling and emptying.

In each case, the camera looks away and returns twice along a 30-second trajectory.

On StateFlowBench, StateFlow ranks first on four of the five dimensions and on the average score (+0.112 over the second best).

On WRBench [18], StateFlow also leads in the average score (+0.038 over the second best) and in both re-observation dimensions.

Our main contributions are as follows.

(1) We propose STAM, which selects memory frames by spatio-temporal coverage and keeps their global temporal indices.

(2) We introduce a two-stage state evolution curriculum that combines video-splicing pretraining with camera-revisit fine-tuning on our StateFlowData.

(3) We build StateFlowBench, and StateFlow achieves the best average score on both StateFlowBench and WRBench.

We hope that this work and StateFlowBench will help the research community build video world models that keep the world evolving out of view.

### S3 · Video world models and memory mechanisms.

[原文定位](https://arxiv.org/html/2612.31529v1#S2.SS0.SSS0.Px1)

Figure 2: Overall framework of StateFlow, an interactive video world model for out-of-sight state evolution. At each rollout step, Space-Time Aware Memory selects a fixed-size long-term memory from the global memory bank for broad spatio-temporal coverage and retains its global temporal indices (section 3.2). Together with the short-term context, it conditions the autoregressive DiT to predict the next chunk under the input camera trajectory and text prompt (section 3.1). The state evolution curriculum trains the model with video-splicing pretraining, which simulates look-away intervals, and camera-revisit fine-tuning on StateFlowData (section 3.3).

Video world models predict future observations from an input image and camera trajectories or action sequences [28, 8, 19, 43, 29].

Most existing models generate video clips autoregressively to accept streaming control signals, and achieve real-time interactivity through few-step distillation [28, 23, 13, 12, 4]. LingBot-World 2.0 [8] introduces a broader spectrum of actions and a richer variety of text-driven events, SANA-WM [44] improves the efficiency of 720p minute-scale generation with hybrid linear attention. WorldPlay [28] retrieves historical frames based on field-of-view overlap between camera poses to enhance long-term geometric consistency.

Matrix-Game 3.5 [23] proposes a unified geometry-aware memory framework, whose patch-memory combines explicit 3D patch retrieval with projective camera conditioning to enable faithful long-horizon scene recall; AlayaWorld [29] uses geometry-aligned spatial memory, which maintains historical frames, depths and camera poses and renders along the target camera trajectory for spatially consistent predictions.

These systems achieve long-horizon interactive world modeling but struggle with out-of-sight state evolution, producing inconsistent scene dynamics.

### S4 · Out-of-sight state evolution.

[原文定位](https://arxiv.org/html/2612.31529v1#S2.SS0.SSS0.Px2)

Recent works have begun to model how dynamic states evolve while out of view. Some explicitly decouple world evolution from observation rendering and introduce extra observers to track unseen evolution. LiveWorld [6]

separates the static 3D background and dynamic entities whose

temporal evolution is simulated even when the entities are not observed. World Observer [5] jointly generates an actor view and panoramic observers to track unseen evolution, while MOMENTUM [26] first generates reference-camera videos and then grounds target-camera observations in them. These approaches have limitations in efficiency due to two-stage explicit simulation of unseen dynamics.

Others, such as HyDRA [2] and ReMind [35], use dynamic memory and generative priors to continue unseen progression, but struggle to maintain long-term consistency. Neither method has explicit temporal guidance in context retrieval, so the network must learn which past frames reveal how a state has evolved.

Like this second line, StateFlow generates the target view directly, but it retrieves a fixed number of memory frames by both camera pose and time.

### S5 · 3 Method

[原文定位](https://arxiv.org/html/2612.31529v1#S3)

Figure 2 provides an overview of StateFlow. Given camera trajectories and text prompt, StateFlow generates a video chunk at each autoregressive rollout step, conditioned on previous observations. Section 3.1 describes the memory-augmented autoregressive pipeline; section 3.2 presents Space-Time Aware Memory (STAM), which retains spatio-temporal evidence of world state evolution under a bounded budget; section 3.3 introduces the two-stage training curriculum for state evolution across unobserved intervals.

### S6 · 3.1 Overall pipeline

[原文定位](https://arxiv.org/html/2612.31529v1#S3.SS1)

Baseline.

Our method builds on a chunk-wise autoregressive (AR) diffusion model [28]

\mathcal{N}_{\theta}(x_{m}\mid\mathcal{C}_{m},\mathcal{M}_{m},a_{m},y) ,

which, at each rollout step m , generates the next chunk x_{m} of n latent frames (simply frames hereafter) conditioned on previously generated frames, camera trajectory a_{m} and text prompt y .

The historical conditioning takes the form of key-value (KV) cache and combines

two sources:

1) the short-term context \mathcal{C}_{m} , comprising

the c immediately preceding frames for local continuity; and 2) a

long-term memory \mathcal{M}_{m} containing b frames for long-range consistency. Together with the n frames being generated, attention spans at most (b+c+n) frames, so the attention cost per chunk remains bounded regardless of the rollout length.

Training mechanism.

We fine-tune our memory-augmented AR-diffusion model in a block

causal manner with the flow matching loss [16]. Given a training video

clip, we partition it into history and a target chunk,

and construct the short-term context \mathcal{C}_{m} and long-term memory \mathcal{M}_{m} as at inference, keeping the conditioning consistent.

Following LongLive 2.0 [3], we then apply distribution matching distillation (DMD) [39] with the multi-step AR model as the teacher.

The student keeps the backbone of the teacher frozen and trains a low-rank (LoRA) adapter [10].

After distillation, the model generates each chunk with four sampling steps.

### S7 · 3.2 Space-Time Aware Memory (STAM)

[原文定位](https://arxiv.org/html/2612.31529v1#S3.SS2)

To maintain both spatial consistency and temporal coherence of state

evolution, our memory should preserve not only the appearance of

the scene along the camera trajectory, but also the evidence of state

evolution over time.

Most existing memory designs capture only the former.

Retrieval-based methods [28, 41, 20, 34]

condition on historical frames with the largest field-of-view overlap,

which tend to concentrate within a narrow time span and thus miss

long-horizon evolution evidence. Representation-based methods organize

the history into a scene representation, queried through learned

pose-conditioned readout [42] or depth-based

reprojection [23, 40]. Frozen at capture

time, such a representation restores outdated states upon revisits.

An effective memory should therefore spread its budget over both the

spatial extent and the temporal span of the history. Beyond such

coverage, it must satisfy two further requirements: (1) its capacity should remain bounded, i.e., while the history grows unboundedly along the rollout, the memory entering attention keeps a fixed size, which bounds the computation cost and thereby sustains efficiency; (2) it should possess global

temporal awareness, i.e., knowing where each memory frame and the

target chunk lie within the entire sequence, so as to reason about

how far states have progressed. STAM combines a full-history bank, spatio-temporal memory selection, and global temporal indexing.

Full-history storage with bounded attention.

At rollout step m , let \mathcal{O}_{m-1} denote all previously

generated frames and \mathcal{C}_{m} the short-term context,

comprising the c most recent frames. We retain every older frame in

a global bank \mathcal{B}_{m}=\mathcal{O}_{m-1}\setminus\mathcal{C}_{m} ,

together with its camera pose and global temporal index.

At the start of a rollout, the bank is empty and the generated frames

first fill the short-term context. Once the context is full, each newly

generated chunk enters it and pushes the oldest chunk therein into the

bank, where it remains available for later selection. While the bank

holds at most b frames, all of them serve as memory; once it exceeds

b frames, we reselect a subset \mathcal{M}_{m}\subseteq\mathcal{B}_{m} of

b long-term memory frames before generating each new chunk. The bank grows with the rollout, while at most b+c historical frames participate in attention.

Spatio-temporal distance.

The central question is which b frames to reselect. The memory

should provide both spatial context and the temporal evidence of

state evolution, our key idea is therefore to select the frames

that achieve maximal coverage of the spatio-temporal space formed

by all frames in the bank. We first construct this space by measuring the distance between

two frames i,j\in\mathcal{B}_{m} :

d(i,j)=\sqrt{\frac{\|\mathbf{p}_{i}-\mathbf{p}_{j}\|_{2}^{2}}{s_{p}^{2}}+\frac{\phi_{ij}^{2}}{s_{R}^{2}}+\frac{|\tau_{i}-\tau_{j}|^{2}}{s_{t}^{2}}},

(1)

where \mathbf{p}_{i} , \mathbf{R}_{i} , and \tau_{i} denote the

camera center, camera orientation, and global

temporal index of frame i , and the relative rotation angle is

\phi_{ij}=\arccos\!\left(\frac{\operatorname{tr}(\mathbf{R}_{i}^{\mathsf{T}}\mathbf{R}_{j})-1}{2}\right).

(2)

The scales s_{p} , s_{R} , and s_{t} balance the three distance components

and are calibrated per video at every rollout step: we compute s_{p}

and s_{R} as the median non-negligible translation and rotation

differences between frame pairs in \mathcal{B}_{m} separated by one

chunk ( n frames), and set s_{t}=n . The same procedure is used in

training and inference.

Coverage-maximizing selection.

Given this space, we select the b memory frames such that every

frame in the bank has a sufficiently close representative among

them, where

closeness follows the joint distance in equation 1.

We express this as minimizing the largest distance from any frame in

the global bank to its nearest selected representative:

\min_{\begin{subarray}{c}\mathcal{M}_{m}\subseteq\mathcal{B}_{m}\\

|\mathcal{M}_{m}|=\min(b,|\mathcal{B}_{m}|)\end{subarray}}\;\max_{i\in\mathcal{B}_{m}}\;\min_{j\in\mathcal{M}_{m}}d(i,j).

(3)

This objective corresponds to the classical k -center problem (with k=b ), and

we approximate it with a greedy algorithm, farthest-point sampling

(FPS) [9]. Starting from a seed frame in \mathcal{B}_{m} , we maintain a

selected set \mathcal{S} and assign each remaining candidate i a

score D_{i}=\min_{j\in\mathcal{S}}d(i,j) , its distance to the nearest

selected frame. A larger score indicates that the candidate is less

well represented by the current selection. At each iteration, we

select the candidate with the largest score:

i^{\star}=\arg\max_{i\in\mathcal{B}_{m}\setminus\mathcal{S}}D_{i},\qquad\mathcal{S}\leftarrow\mathcal{S}\cup\{i^{\star}\},

(4)

and update each remaining candidate’s score as

D_{i}\leftarrow\min\{D_{i},d(i,i^{\star})\} . We repeat this process

until b frames have been selected and set \mathcal{M}_{m}=\mathcal{S} . By repeatedly selecting the least represented frame under our joint distance metric, this procedure encourages the memory frames

to cover diverse camera positions, viewing directions, and temporal

locations across the bank. The selected memory thus offers spatial

references across previously observed regions and temporal

evidence of how states have evolved, within the fixed budget of b

frames.

Global temporal indexing.

Beyond selecting the memory, the model must also know when each

memory frame was captured. Prior work [17, 38, 37]

reassigns temporal positions to bring distant history close to the

current prediction, without preserving the original history-to-target

time gaps.

We instead use the global temporal index \tau_{i} of each frame as its

temporal coordinate in RoPE [27], so that

positional offsets equal true temporal distances. Knowing the time

elapsed since each memory frame, the model can reason about how far

states should have progressed and maintain temporal coherence in long

rollouts.

Figure 3: Qualitative comparisons under two camera departure-and-return cycles with representative video world models, where StateFlow preserves the beaker and the scene while producing a steadily rising water level at successive returns. Columns T_{1} – T_{5} show successive in-sight and out-of-sight views with the water level marked in yellow, and the curves on the right plot the measured water level over time, with dotted segments where the beaker is not visible.

### S8 · 3.3 State Evolution Curriculum

[原文定位](https://arxiv.org/html/2612.31529v1#S3.SS3)

To train the model to predict out-of-sight state evolution, we need

videos that contain both camera revisits and progressive state

evolution, however, such data is scarce and challenging to collect.

We observe that predicting how a state evolves across an unobserved

interval does not by itself require camera motion. We therefore

propose a two-stage training curriculum that decouples the two:

video-splicing pretraining first teaches state evolution on ordinary

videos without the camera-look-away phase, and camera-revisit

fine-tuning then adapts the model to look-away-and-return camera

trajectories on a controlled dataset.

Video-splicing pretraining.

In this stage, the model is expected to learn two key abilities:

first, to predict plausible state development after an unseen period;

and second, to generate future frames conditioning on an accumulated history

that mixes relevant cues with unrelated content.

Neither ability depends on camera motion. We can thus teach both with

ordinary videos, by replacing the middle portion of a video with an

unrelated clip to simulate the camera-look-away phase within a

continuous state evolution process. As this construction applies to

any video with state changes, it turns large-scale video datasets

into training data and improves the generalization of the model to

diverse types of state evolution. Moreover, such manipulation prevents

the model from relying on continuous in-sight progression to predict

the state after a time interval. Meanwhile, the injected clip acts as the irrelevant

context during the look-away phase, forcing the model to extract the

relevant cues from the mixed history to predict consistent future

states.

Table 1: Quantitative comparisons on StateFlowBench under 30-second camera-revisit trajectories. Return Spatial/State denote Return Spatial/State Consistency scores. Ours ranks first on 4/5 dimensions and has the highest average score.

Model

Cam.

Follow. \uparrow

Spatial

Consist. \uparrow

Event

Prog. \uparrow

Return

Spatial \uparrow

Return

State \uparrow

Avg. \uparrow

Interactive video world models

HY-World 1.5 [28]

0.273

0.824

0.350

0.700

0.389

0.507

LingBot-World 2.0 [8]

0.247

0.649

0.354

0.442

0.316

0.402

SANA-WM [44]

0.280

0.355

0.206

0.246

0.225

0.262

Matrix-Game 3.5 [23]

0.271

0.511

0.236

0.407

0.351

0.355

Out-of-Sight video world models

ReMind [35]

0.248

0.749

0.334

0.700

0.375

0.481

HyDRA [2]

0.199

0.204

0.084

0.307

0.125

0.184

LiveWorld [6]

0.601

0.534

0.314

0.555

0.261

0.453

StateFlow (Ours)

0.315

0.859

0.567

0.759

0.597

0.619

Table 2: Quantitative comparisons on WRBench. Following WRBench, Average excludes Camera Precision and is the mean of the remaining six dimensions, and our model ranks first on the average performance.

Model

Camera

Precision \uparrow

Camera-Intent

Alignment \uparrow

Visual

Integrity \uparrow

Visible Spatial

Consis. \uparrow

Visible State

Consis. \uparrow

Re-observation

Spatial Consis. \uparrow

Re-observation

State Consis. \uparrow

Average \uparrow

Interactive video world models

HY-World 1.5 [28]

0.8110

0.6559

0.8848

0.8031

0.6251

0.6895

0.5839

0.7070

LingBot-World 2.0 [8]

0.9065

0.8989

0.7856

0.7856

0.6168

0.6305

0.5740

0.7152

SANA-WM [44]

0.9145

0.8960

0.7602

0.7370

0.5469

0.5460

0.4988

0.6641

Matrix-Game 3.5 [23]

0.9519

0.9646

0.7913

0.7680

0.5682

0.6249

0.5445

0.7103

Out-of-Sight video world models

ReMind [35]

0.2342

0.0531

0.8704

0.8310

0.6489

0.5758

0.4714

0.5751

HyDRA [2]

0.6945

0.9985

0.6670

0.6498

0.4924

0.5080

0.4492

0.6275

LiveWorld [6]

0.9521

0.9766

0.8214

0.6927

0.4822

0.6104

0.5646

0.6913

StateFlow (Ours)

0.9153

0.9313

0.8213

0.7966

0.6582

0.7117

0.5968

0.7527

Camera revisit fine-tuning.

Since existing real-world video datasets rarely contain samples that

align with our setting, we construct a controlled synthetic dataset,

StateFlowData, from four sources.

(1) Video reshooting: we collect videos with state changes and

synthesize additional videos using Wan2.2 (14B) [30].

We reshoot these videos using Vista4D [15] with

customized revisit trajectories to simulate the camera looking away

and returning.

(2) Customized video synthesis: we design video generation prompts

with explicit camera motion instructions and use

Wan2.2 [30] to synthesize videos with specific

state and camera changes. We use GPT-6 Astra [21]

to select samples satisfying both requirements, and annotate their

camera poses using ViPE [11].

(3) UE/Blender rendering: we use Unreal Engine (UE) and Blender to

render videos with precise control over state changes and camera

movements. Specifically, after preparing scene and subject assets

and loading subject actions, we customize multiple camera

trajectories according to the subject actions and their spatial

extent, obtaining pose-annotated videos of the same dynamic process

rendered from different trajectories.

(4) Open-source datasets with camera annotations.

We use GPT-6 Astra [21] to select video

samples with clear state changes as supplementary data.

Based on StateFlowData, the second-stage fine-tuning enables the model

to generate smooth motion when the camera looks away and then

returns, while maintaining plausible state evolution.

### S9 · 4.1 Implementation details

[原文定位](https://arxiv.org/html/2612.31529v1#S4.SS1)

We build StateFlow on the AR-diffusion model HY-World 1.5 [28] and fine-tune it with Space-Time Aware Memory, using 8 memory frames and a short-term context of 12 frames. Training follows the state evolution curriculum: video-splicing pretraining on 300k spliced clips for 5k steps, followed by camera-revisit fine-tuning on StateFlowData (600k clips) for 10k steps.

This stage uses a learning rate of 1\times 10^{-5} .

We then use the resulting multi-step AR model as the teacher for DMD, keeping the backbone frozen and training rank-128 LoRA adapters. Distillation uses a student LoRA learning rate of 1\times 10^{-6} . Training and distillation use 32\times NVIDIA A100 80GB GPUs with a total batch size of 64 .

At inference, the model generates 576\times 320 videos at 16 fps with 4 sampling steps on 8\times NVIDIA H100 GPUs.

### S10 · 4.2 Comparisons

[原文定位](https://arxiv.org/html/2612.31529v1#S4.SS2)

Figure 4: Qualitative ablation for our core components, where our full model preserves the scene while producing a more consistent decrease in cube volume than other variants. Yellow boxes mark the cuboid fitted to the cube in each view, and the curves on the right plot its volume relative to the first frame on a square-root axis, with dotted segments where the cube is not visible.

### S11 · 4.2.1 Baselines

[原文定位](https://arxiv.org/html/2612.31529v1#S4.SS2.SSS1)

We conduct comprehensive comparisons against various baselines, which mainly fall into two categories: (1) interactive video world models without dedicated out-of-sight mechanisms, including HY-World 1.5 [28], LingBot-World 2.0 [8], SANA-WM [44], and Matrix-Game 3.5 [23]; and (2) video world models with explicit out-of-sight mechanisms, including ReMind [35], HyDRA [2], and LiveWorld [6].

On each benchmark, all models receive identical initial observations, event descriptions, and camera trajectories through their native interfaces, following the official protocol of the corresponding benchmark.

### S12 · 4.2.2 Evaluation on StateFlowBench

[原文定位](https://arxiv.org/html/2612.31529v1#S4.SS2.SSS2)

The existing benchmark for out-of-sight evaluation, WRBench [18], covers only six action types and evaluates models only on videos of about five seconds, and thus cannot comprehensively assess model performance across the diverse range of state changes encountered in the real world. We therefore construct StateFlowBench, a benchmark designed to evaluate a broader spectrum of out-of-sight state evolution over longer horizons.

Benchmark construction. Each case includes a 2-second video as an observation prefix, an event description, and a customized camera trajectory spanning 30 seconds as model inputs. Although StateFlow, as an autoregressive model, supports both single-image and video inputs, we adopt a video prefix because a single image leaves the progression speed of state undetermined (e.g., how fast a car moves or an ice cube melts). The prefix establishes the trend of the evolving state, so the expected state after an unobserved interval is well constrained and comparable across models.

Prefix videos and prompts are synthesized and selected by humans, spanning diverse environments and covering a wide range of dynamics.

Trajectories preserve the prefix motion and smoothly transition into two departure-and-return cycles.

Evaluation metrics. We evaluate five complementary dimensions. Camera Following measures the error between the conditioning camera trajectory and the trajectory estimated by \pi^{3} [32] from the generated video, after aligning the first pose and fitting a non-negative global translation scale. The remaining dimensions are evaluated by GPT-6 Astra [21] using a fixed rubric grounded in the observation prefix and event description.

Spatial Consistency examines whether objects and background consistently form one coherent space throughout the video and whether object motion relative to the scene is plausible. Event Progression assesses whether the described event is realized, continues the observable trend of the input prefix, and keeps progressing plausibly. To assess the re-observation capability, we introduce two return-phase metrics: Return Spatial Consistency examines whether the revisited view remains spatially coherent with earlier observations, while Return State Consistency examines whether the returned state plausibly continues the previous trend, without unjustified resets or regressions.

Results. As shown in table 1, StateFlow achieves the highest five-dimension average, exceeding the second-best HY-World 1.5 by 0.112, and ranks first on four of the five dimensions. Benefiting from the spatio-temporal memory, the model retains spatial evidence together with the historical context of event progression; the state evolution curriculum further converts this evidence into plausible state advancement across the look-away phase (figure 3).

HY-World 1.5 exhibits strong Spatial Consistency but struggles with event progression, restoring a frozen water level upon each return in figure 3, which highlights that spatial-based memory is insufficient for capturing the temporal evidence of state evolution. LiveWorld performs best on Camera Following owing to its simulate-then-project pipeline, which first simulates the dynamic evolution with 4D point clouds and then projects it onto the target camera trajectory, with StateFlow ranking second; however, its returned state is inconsistent across views and shows rendering artifacts. Other models fail to preserve even the static scene. ReMind preserves the full history yet still performs poorly on Return State Consistency, indicating that, without proper context modeling or memory management, even training on task-specific data does not guarantee plausible prediction of event progression. ReMind and HyDRA, trained only on short videos and only on UE-rendered data, respectively, yield very poor visual quality on our real-world long-video samples and are therefore omitted from figure 3.

### S13 · 4.2.3 Evaluation on WRBench

[原文定位](https://arxiv.org/html/2612.31529v1#S4.SS2.SSS3)

To verify that these advantages hold beyond our own benchmark, we further evaluate on the public WRBench [18], which evaluates models’ ability to

maintain consistent state across the requested camera motion.

It measures the camera scores by comparing the requested camera motion with the executed motion recovered by VGGT-Omega [31], and visual integrity via global and local DINOv2 [22] feature similarities across video frames. The remaining dimensions use VLM judgments to assess whether visible spatial relations and actions satisfy the prompt (Visible Spatial/State Consistency), and whether spatial and state continuity is maintained across out-of-sight intervals when returning state is judgeable (Reobservation Spatial/State Consistency).

As shown in table 2, StateFlow achieves the highest average score, and it ranks first on Visible State Consistency and on both re-observation dimensions.

ReMind attains the highest Visible Spatial Consistency, HY-World 1.5 performs best on Visual Integrity. Both metrics are easy to score high on when the viewpoint stays nearly static and the global scene barely changes. Indeed, ReMind’s and HY-World 1.5’s low camera scores indicate that they seldom execute the requested look-away motion, leaving only 17 and 58 valid re-observation cases out of 400, which explains their high scores on these two dimensions. High visible-scene scores obtained by forfeiting camera control therefore do not translate into out-of-sight capability.

LiveWorld again achieves the top Camera Precision owing to its simulate-then-project pipeline, which allows it to closely follow the requested camera trajectory; however, due to the reconstruction and projection errors of the 4D representation, it still fails to fully preserve the spatial and state consistency when the camera returns from looking away. HyDRA attains the best Camera-Intent Alignment, yet ranks lowest on both re-observation dimensions. In fact, its qualitative samples show poor state prediction on the real-world scenes of the test set: dynamic subjects often come to a standstill, or unrelated subjects appear in the frame, despite its accurate camera control.

In contrast, the videos generated by StateFlow not only follow the look-away-and-return trajectories, but also exhibit plausible state evolution upon revisits. Following WRBench, re-observation scores are evaluated only when an initially observable state becomes hidden and subsequently returns in a sufficiently identifiable form, with each metric averaged exclusively over its valid cases. Hence, although HY-World 1.5 obtains the second-highest re-observation scores, they are supported by a much lower rate of valid re-observation cases (14.5% versus our 45.8%), which indicates that its actual re-observation capability remains limited.

### S14 · 4.3 Ablation studies

[原文定位](https://arxiv.org/html/2612.31529v1#S4.SS3)

Table 3: Ablation on StateFlowBench. “w/o pretraining” drops video-splicing pretraining; “Retrieval-based memory” selects memory frames by field-of-view overlap; “Local RoPE” reassigns local temporal indices. 5-Dim Avg. includes the omitted Camera Following and Spatial Consistency.

Variant

Event Progression \uparrow

Return Spatial \uparrow

Return State \uparrow

5-Dim Avg. \uparrow

w/o pretraining

0.520

0.742

0.500

0.589

Retrieval-based memory

0.511

0.734

0.521

0.578

Local RoPE

0.486

0.735

0.504

0.568

StateFlow (full)

0.567

0.759

0.597

0.619

We ablate the three core components of StateFlow on StateFlowBench to verify the effectiveness of our designs (table 3 and figure 4).

Removing the pretraining stage substantially degrades Event Progression and Return State Consistency: in figure 4, the model fails to predict the melting of the cube, whose volume stays unchanged after the camera returns. Pretraining on spliced look-away intervals is thus essential for predicting plausible state development across unobserved periods and diverse types of state evolution.

Replacing our coverage-maximizing memory with FoV-overlap retrieval causes a moderate drop in Return Spatial Consistency and a severe drop in Return State Consistency: retrieval by view overlap still provides the spatial cues needed for revisiting, but concentrates within a narrow time span and discards the temporal evidence of evolution; in figure 4, this variant restores the previously observed state upon revisit without updating it.

Replacing the absolute global indices with reassigned local indices for RoPE severely degrades Event Progression and Return State Consistency: in figure 4, the cube first melts and then regresses to a larger volume, showing that without absolute temporal positions the model cannot reason about how far states should have progressed.

### S15 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.31529v1#S5)

In this work, we introduce StateFlow for out-of-sight state evolution. To retain both spatial context and temporal evidence of state evolution, we design Space-Time Aware Memory, which selects memory frames by spatio-temporal coverage and keeps their global temporal indices. We also introduce a state evolution curriculum that combines video-splicing pretraining with camera-revisit fine-tuning to teach the model to evolve states across unobserved intervals. StateFlow achieves the best average score on both StateFlowBench and WRBench, generating videos with spatial consistency and plausible state evolution under camera revisits.

### S16 · References

[原文定位](https://arxiv.org/html/2612.31529v1#bib)

[1]

A. Basant, A. Kar, D. Paschalidou, F. Wei, F. Ferroni, G. G. Cobo, H. Turki, H. Ling, J. Seo, J. Lucas, et al. (2026)

NVIDIA OmniDreams: real-time generative world model for closed-loop autonomous vehicle simulation.

arXiv preprint arXiv:2606.03159.

Cited by: §1.

[2]

K. Chen, D. Liang, X. Zhou, Y. Ding, X. Liu, P. Wan, and X. Bai (2026)

Out of sight but not out of mind: hybrid memory for dynamic video world models.

arXiv preprint arXiv:2603.25716.

Cited by: §1,

§2,

Table 1,

Table 2,

§4.2.1.

[3]

Y. Chen, L. Wang, W. Huang, S. Yang, B. Zhang, Y. Xiao, R. Chu, W. Mao, Q. Hu, S. Liu, et al. (2026)

LongLive-2.0: an nvfp4 parallel infrastructure for long video generation.

arXiv preprint arXiv:2605.18739.

Cited by: §3.1.

[4]

Z. Chen, L. Wang, G. Shen, D. Yan, S. Yang, T. Xu, Y. Du, W. Wang, T. Gui, L. Huang, et al. (2026)

ReWorld: an interactive world model with long-horizon memory.

arXiv preprint arXiv:2608.23565.

External Links: Document

Cited by: §2.

[5]

H. Choi, D. Chung, H. Kim, S. Jin, J. Choi, J. Seo, and S. Kim (2026)

World observer: joint actor-observer generation for persistent world modeling.

arXiv preprint arXiv:2610.02162.

Cited by: §1,

§2.

[6]

Z. Duan, J. Xia, Z. Zhang, W. Zhang, G. Zhou, C. Gou, Y. He, F. Chen, X. Zhang, and L. Liu (2026)

Liveworld: simulating out-of-sight dynamics in generative video world models.

arXiv preprint arXiv:2603.07145.

Cited by: §1,

§2,

Table 1,

Table 2,

§4.2.1.

[7]

S. Gao, W. Liang, K. Zheng, A. Malik, S. Ye, S. Yu, W. Tseng, Y. Dong, K. Mo, C. Lin, et al. (2026)

DreamDojo: a generalist robot world model from large-scale human videos.

arXiv preprint arXiv:2602.06949.

Cited by: §1.

[8]

Z. Gao, Q. Wang, J. Zhu, J. Chen, Z. Liu, Q. Bai, J. Wang, Y. Yuan, H. Wang, Y. Lu, et al. (2026)

Infinite worlds with versatile interactions.

arXiv preprint arXiv:2607.07534.

Cited by: §2,

Table 1,

Table 2,

§4.2.1.

[9]

T. F. Gonzalez (1985)

Clustering to minimize the maximum intercluster distance.

Theoretical computer science 38, pp. 293–306.

External Links: Document

Cited by: §3.2.

[10]

E. J. Hu, Y. Shen, P. Wallis, Z. Allen-Zhu, Y. Li, S. Wang, L. Wang, and W. Chen (2021)

Lora: low-rank adaptation of large language models.

arXiv preprint arXiv:2106.09685.

Cited by: §3.1.

[11]

J. Huang, Q. Zhou, H. Rabeti, A. Korovko, H. Ling, X. Ren, T. Shen, J. Gao, D. Slepichev, C. Lin, et al. (2025)

Vipe: video pose engine for 3d geometric perception.

arXiv preprint arXiv:2508.10934.

Cited by: §3.3.

[12]

J. Huang, G. Fang, S. Qian, X. Kong, Z. Zhao, W. Huang, Y. Du, Z. Zhang, J. Cui, Y. Gu, et al. (2026)

SolarWM: open data and scalable training for long-horizon video world models.

arXiv preprint arXiv:2609.02886.

External Links: Document

Cited by: §2.

[13]

S. Ji, X. Chen, S. Yang, X. Tao, P. Wan, and H. Zhao (2025)

MemFlow: flowing adaptive memory for consistent and efficient long video narratives.

arXiv preprint arXiv:2512.14699.

External Links: Document

Cited by: §2.

[14]

M. J. Kim, Y. Gao, T. Lin, Y. Lin, Y. Ge, G. Lam, P. Liang, S. Song, M. Liu, C. Finn, and J. Gu (2026)

Cosmos Policy: fine-tuning video models for visuomotor control and planning.

In International Conference on Learning Representations,

Cited by: §1.

[15]

K. H. Lin, Z. Liu, P. Salamanca, Y. Kant, R. Burgert, Y. Xu, K. Namekata, Y. Zhao, B. Zhou, M. Goldblum, P. Debevec, and N. Yu (2026)

Vista4D: video reshooting with 4D point clouds.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,

pp. 32671–32682.

Cited by: §3.3.

[16]

Y. Lipman, R. T. Chen, H. Ben-Hamu, M. Nickel, and M. Le (2022)

Flow matching for generative modeling.

arXiv preprint arXiv:2210.02747.

Cited by: §3.1.

[17]

K. Liu, W. Hu, J. Xu, Y. Shan, and S. Lu (2026)

Rolling forcing: autoregressive long video diffusion in real time.

In International Conference on Learning Representations,

Vol. 2026, pp. 91177–91196.

Cited by: §3.2.

[18]

J. Lu, D. Zhu, H. Shi, L. Cai, G. Tang, Y. Chen, J. Cao, D. Tang, Y. Zhang, Y. Dai, and X. Ju (2026)

Current world models lack a persistent state core.

arXiv preprint arXiv:2606.20545.

Cited by: §1,

§4.2.2,

§4.2.3.

[19]

S. Mo, Y. Li, Z. Leng, K. K. Singh, and B. Zhou (2026)

Streaming multi-agent autoregressive diffusion model with World State Registers.

arXiv preprint arXiv:2607.21594.

External Links: Document

Cited by: §2.

[20]

J. Nam, Y. Hong, C. P. Huang, F. Liu, J. Lee, J. Kim, S. Jin, Y. Lee, J. Jung, S. Choi, et al. (2026)

WorldCam: interactive autoregressive 3D gaming worlds with camera pose as a unifying geometric representation.

arXiv preprint arXiv:2603.16871.

External Links: Document

Cited by: §3.2.

[21]

OpenAI (2026)

GPT-6 Astra.

Note: https://developers.openai.com/api/docs/models/gpt-6-astraAccessed November 16, 2026

Cited by: §3.3,

§4.2.2.

[22]

M. Oquab, T. Darcet, T. Moutakanni, H. Vo, M. Szafraniec, V. Khalidov, P. Fernandez, D. Haziza, F. Massa, A. El-Nouby, et al. (2023)

DINOv2: learning robust visual features without supervision.

arXiv preprint arXiv:2304.07193.

Cited by: §4.2.3.

[23]

R. Qian, Z. Wang, J. Zhang, K. Zou, W. Yu, J. Li, Z. Liu, Y. Li, F. Kang, K. Huang, et al. (2026)

Matrix-Game 3.5: enhancing real-time streaming interactive world models with patch memory.

arXiv preprint arXiv:2608.29910.

Cited by: §1,

§2,

§3.2,

Table 1,

Table 2,

§4.2.1.

[24]

J. Quevedo, A. K. Sharma, Y. Sun, V. Suryavanshi, P. Liang, and S. Yang (2026)

Worldgym: world model as an environment for policy evaluation.

In International Conference on Learning Representations,

Vol. 2026, pp. 78932–78957.

Cited by: §1.

[25]

L. Russell, A. Hu, L. Bertoni, G. Fedoseev, J. Shotton, E. Arani, and G. Corrado (2025)

GAIA-2: a controllable multi-view generative world model for autonomous driving.

arXiv preprint arXiv:2503.20523.

Cited by: §1.

[26]

N. Savov, S. M. Ailuro, D. P. Paudel, Y. Du, X. Wang, and L. Van Gool (2026)

Momentum: persistent dynamics for video world models.

arXiv preprint arXiv:2610.23423.

Cited by: §1,

§2.

[27]

J. Su, M. Ahmed, Y. Lu, S. Pan, W. Bo, and Y. Liu (2024)

RoFormer: enhanced transformer with rotary position embedding.

Neurocomputing 568, pp. 127063.

External Links: Document

Cited by: §3.2.

[28]

W. Sun, H. Zhang, H. Wang, J. Wu, Z. Wang, Z. Wang, Y. Wang, J. Zhang, T. Wang, and C. Guo (2025)

Worldplay: towards long-term geometric consistency for real-time interactive world modeling.

arXiv preprint arXiv:2512.14614.

Cited by: §1,

§2,

§3.1,

§3.2,

Table 1,

Table 2,

§4.1,

§4.2.1.

[29]

A. Team, K. Zhang, C. Li, Y. Zhan, Y. Ge, Y. Yin, J. Tan, K. He, L. Fan, M. Zhai, et al. (2026)

AlayaWorld: interactive long-horizon world modeling–full technical report.

arXiv preprint arXiv:2607.18367.

Cited by: §1,

§2.

[30]

T. Wan, A. Wang, B. Ai, B. Wen, C. Mao, C. Xie, D. Chen, F. Yu, H. Zhao, J. Yang, et al. (2025)

Wan: open and advanced large-scale video generative models.

arXiv preprint arXiv:2503.20314.

Cited by: §3.3.

[31]

J. Wang, M. Chen, S. Zhang, N. Karaev, J. Schönberger, P. Labatut, P. Bojanowski, D. Novotny, A. Vedaldi, and C. Rupprecht (2026)

VGGT- \Omega .

arXiv preprint arXiv:2605.15195.

Cited by: §4.2.3.

[32]

Y. Wang, J. Zhou, H. Zhu, W. Chang, Y. Zhou, Z. Li, J. Chen, J. Pang, C. Shen, and T. He (2026)

\pi^{3} : permutation-equivariant visual geometry learning.

In International Conference on Learning Representations,

Vol. 2026, pp. 10481–10497.

Cited by: §4.2.2.

[33]

Y. Wang, J. He, L. Fan, H. Li, Y. Chen, and Z. Zhang (2024)

Driving into the future: multiview visual forecasting and planning with world model for autonomous driving.

In 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 14749–14759.

Cited by: §1.

[34]

Z. Xiao, Y. Lan, Y. Zhou, W. Ouyang, S. Yang, Y. Zeng, and X. Pan (2026)

Worldmem: long-term consistent world simulation with memory.

Advances in Neural Information Processing Systems 38, pp. 49632–49652.

Cited by: §3.2.

[35]

T. Xu, Y. Xie, D. Meng, C. Peng, Q. Herau, B. Jiang, Y. Hu, and W. Zhan (2026)

Teaching video generators to remember: eliciting dynamic memory for out-of-sight state evolution.

arXiv preprint arXiv:2605.25333.

Cited by: §1,

§2,

Table 1,

Table 2,

§4.2.1.

[36]

S. Yang, Y. Du, S. Ghasemipour, J. Tompson, L. Kaelbling, D. Schuurmans, and P. Abbeel (2024)

Learning interactive real-world simulators.

In International Conference on Learning Representations,

Vol. 2024, pp. 45210–45234.

Cited by: §1.

[37]

H. Yesiltepe, T. Meral, A. K. Akan, K. Oktay, and P. Yanardag (2026)

Infinity-rope: action-controllable infinite video generation emerges from autoregressive self-rollout.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,

pp. 40256–40265.

Cited by: §3.2.

[38]

J. Yi, W. Jang, P. H. Cho, J. Nam, H. Yoon, and S. Kim (2025)

Deep forcing: training-free long video generation with deep sink and participative compression.

arXiv preprint arXiv:2512.05081.

Cited by: §3.2.

[39]

T. Yin, M. Gharbi, R. Zhang, E. Shechtman, F. Durand, W. T. Freeman, and T. Park (2024)

One-step diffusion with distribution matching distillation.

In 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 6613–6623.

Cited by: §3.1.

[40]

Y. Yin, G. Wang, Y. Zhan, C. Li, K. Zhang, and F. Zhao (2026)

Alaya-EVOKE: from linear-scaling supervision to endless world.

arXiv preprint arXiv:2608.13546.

Cited by: §3.2.

[41]

J. Yu, J. Bai, Y. Qin, Q. Liu, X. Wang, P. Wan, D. Zhang, and X. Liu (2025)

Context as Memory: scene-consistent interactive long video generation with memory retrieval.

In Proceedings of the SIGGRAPH Asia 2025 Conference Papers,

pp. 1–11.

External Links: Document

Cited by: §3.2.

[42]

W. Yu, K. Liu, W. Hu, S. Yuan, C. Feng, H. Zhou, Y. Huang, Y. Wang, W. Zhao, Y. Luo, et al. (2026)

WorldCrafter: consistent video world model with implicit 3D-aware memory.

arXiv preprint arXiv:2609.24984.

Cited by: §3.2.

[43]

H. Zhang, W. Sun, T. Wang, J. Wu, J. Zhang, Y. Wang, Y. Qiao, and C. Guo (2026)

WorldPlay2: extending real-time interactive world models in control and horizon.

arXiv preprint arXiv:2609.35560.

External Links: Document

Cited by: §2.

[44]

H. Zhu, H. Liu, Y. Zhao, T. Ye, J. Chen, J. Yu, T. He, S. Han, and E. Xie (2026)

Sana-wm: efficient minute-scale world modeling with hybrid linear diffusion transformer.

arXiv preprint arXiv:2605.15178.

Cited by: §2,

Table 1,

Table 2,

§4.2.1.
