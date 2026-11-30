---
schema_version: 1
kind: original_snapshot
title: 'Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures'
source_id: paper-6e77f052-dc22-491e-87ca-84a2f7a4aa4c
source: arXiv
authors:
- Zhao, Zhiyue
- Liu, Mingyu
- Zhang, Bolin
- Li, Liyang
- Huang, Guangyu
- Zhao, Canyu
- Shi, Jinchuan
- Zhang, Haokai
- Chen, Hao
- Shen, Chunhua
published_at: '2026-11-25'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2611.33925v1
captured_at: '2026-11-30T10:21:30.055517+00:00'
content_sha256: 8bafd9646cd7d1ffbcf9ece08c65e5b3018a587ce7f128df1a96c45bcdcbc4a8
coverage: full_text
research_coverage: full_text
---

# Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.33925v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.33925v1)；响应 SHA-256：`4ed0c5c794eec4a382221f220d367a677a4ee87f5aa44a7d98d9e7558b831da0`；抓取时间：2026-11-30T10:21:06.123248+00:00。
- [text/html](https://arxiv.org/html/2611.33925v1)；响应 SHA-256：`a6c989a73f822a426f3f3978df948d1c4b24e215a0f782bee920b813d20fca23`；抓取时间：2026-11-30T10:21:12.894838+00:00。

## 抽取正文

### S1 · Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures

[原文定位](https://arxiv.org/html/2611.33925v1)

Zhiyue Zhao Mingyu Liu Bolin Zhang Liyang Li Guangyu Huang Canyu Zhao Jinchuan Shi Haokai Zhang Hao Chen Chunhua Shen

Zhejiang University Shanghai Innovation Institute

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.33925v1#abstract1)

Robot world models are increasingly used to evaluate and plan policies, yet robot training data are dominated by successful demonstrations. Off the happy path, when a grasp is misaligned or mistimed and the object is pushed, tilted, or slips, their predictions break down. Across five pretrained action-conditioned models, object-motion error is at most 10.4% lower than that of a static baseline that copies the first frame, and two models are worse than this baseline. We present WorldReforge, which teaches world models what happens when manipulation goes wrong. We construct the Reforge dataset of 62k simulated trajectories by perturbing reference grasps in position, orientation, and closure timing, recording each resulting push, slip, or failed pickup with ground-truth object pose, contact, and surface points. WorldReforge turns this ground truth into two training signals without additional inference cost. Interaction Alignment focuses reconstruction on the small object and contact regions that a global loss underweights, and Surface Correspondence trains backbone features to follow the same physical surface points across frames. On Cosmos3 Nano, WorldReforge reduces object trajectory error by 28.2% overall and by 35.0% on unseen objects, and it lowers the error in predicting how two actions’ outcomes diverge by 43.3%. Although trained only in simulation, it also improves reconstruction on DROID and on real failure videos. Controlled data studies show that failed contact and successful holding teach complementary physics: failed contact teaches how objects respond, and holding teaches how a grasped state persists.

Our code, data, and models are available at aim-uofa.github.io/WorldReforge/.

Zhiyue Zhao1,2,* Mingyu Liu1,2,* Bolin Zhang1 Liyang Li1 Guangyu Huang1 Canyu Zhao1 Jinchuan Shi1 Haokai Zhang1 Hao Chen1,† Chunhua Shen1,†

1Zhejiang University 2Shanghai Innovation Institute

Figure 1: WorldReforge combines structured interaction experience with physical supervision. 01 The Reforge dataset links execution variations to observed consequences. 02 Interaction Alignment emphasizes interaction regions, while Surface Correspondence supervises surface motion across frames. 03 Consecutive predictions and Cosmos3 Nano comparisons show more accurate object and gripper motion and improved reconstruction in simulated and real videos.

11footnotetext: Equal contribution.22footnotetext: Corresponding authors.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.33925v1#S1)

Action-conditioned world models increasingly replace real-world rollouts for policy evaluation, data generation, and planning [43, 9, 56, 13]. Their value depends on predicting how different actions produce different outcomes. Manipulation is where this requirement is hardest to meet. A grasp shifted by a centimeter or closed too early does not simply fail. The object is pushed, tilted, or slips from the fingers. Yet their robot training data are dominated by successful demonstrations [39, 27], so this branch of physics is rarely observed.

We find that this happy-path bias is severe. On our simulated evaluation, five pretrained models from three families [37, 13, 29] achieve object-motion error at most 10.4% lower than a static baseline that copies the first frame, and two are worse (Tab. 1). Their predictions keep objects near the initial pose even when the recorded object is pushed or rotated (). Such predictions risk overrating the policies being evaluated [51, 41].

Recent work fine-tunes on failures obtained by perturbing or executing actions [51, 47, 41, 28]. These methods keep the original generative objective [51], supervise outcomes through progress or reward signals [41, 47], or learn failure dynamics without ground-truth failure videos [47]. Two limitations remain. First, contact dynamics occupy a small fraction of each frame,

so a global reconstruction loss gives them little weight. Second, outcome-level signals indicate whether an interaction failed, not how the object moved. Simulation provides what real robot logs lack: failures can be produced at controlled offsets and timings, safely and at scale, each with exact object pose, contact, and surface geometry.

We present WorldReforge, a post-training framework that exploits this ground truth (Fig. 1). The Reforge dataset contains 62k simulated trajectories over 96 objects, generated by perturbing successful reference grasps in translation, rotation, and closure timing. Trajectories link execution variations to observed outcomes, including contact formation and loss, pushing, tilting, slipping, and whether a grasp is established and maintained. These labels support controlled training compositions. Reforge-Real provides 300 real failure trajectories for evaluation. WorldReforge adds two objectives to the generative loss. Interaction Alignment (IA) reconstructs object and contact regions with a dedicated, area-normalized signal. Surface Correspondence (SC) requires intermediate backbone features to locate the same physical surface points across frames, supervised by simulator-projected trajectories. Neither adds inference-time parameters.

Post-training on Reforge alone reduces object error by about a quarter for Cosmos3 Nano and LingBot-VA, and IA and SC further lower or match every motion error across all three model families. On Cosmos3 Nano, WorldReforge reduces object ADE by 28.2% overall and by 35.0% on objects unseen during post-training, and it predicts the divergence between two actions’ outcomes with 43.3% lower error. Trained only in simulation, it improves PSNR by 1.04 dB on DROID and 0.68 dB on real failure videos. Controlled data studies reveal a division of labor. Adding failures in which the gripper closes without securing the object reduces object error on such contacts by 18.0%, while successful holding remains the best teacher for keeping a grasped object stable.

Our contributions are:

\cdot

A diagnosis that pretrained action-conditioned world models barely outperform a static predictor under failed contact, and the Reforge dataset, combining 62k simulated trajectories with dense physical ground truth, 300 real failure trajectories, and a paired-action protocol for measuring response differences.

\cdot

WorldReforge, which converts simulator ground truth into interaction-region reconstruction and cross-frame surface correspondence objectives without inference-time cost.

\cdot

Evidence that simulated failures improve object and gripper prediction across model families, transfer to unseen objects and real-world video, and play a role complementary to successful experience.

### S4 · 2.1 Robot World Models

[原文定位](https://arxiv.org/html/2611.33925v1#S2.SS1)

Early action-conditioned video predictors model pixel motion [12]; Visual Foresight uses predictions for control [11], and SV2P models uncertain futures [1]. World Models learns compressed dynamics [16, 33, 32, 52], while PlaNet and DreamerV3 use latent rollouts for planning and policy learning [17, 18, 44]. Genie learns controllable latent actions from unlabeled video [3], RoboDreamer composes predictions from language primitives [62], and Diffusion Forcing combines causal generation with per-token noise levels [4]. UniSim learns interactive visual simulation [53]; Cosmos3 integrates multimodal generation and action tasks [37, 38]; DreamDojo transfers knowledge from human videos [13]; and LingBot-VA jointly models video and actions [29]. IRASim uses frame-level action conditioning [63], and Ctrl-World combines multi-view generation with pose-conditioned memory [15]. WorldReforge combines successful and failed experience for contact-driven object prediction.

### S5 · 2.2 Post-training for Physical Alignment

[原文定位](https://arxiv.org/html/2611.33925v1#S2.SS2)

Real-world interaction data and demonstration-based learning support robot manipulation [39, 61, 48, 35, 49, 34, 31]. RoboCasa and robosuite support simulated manipulation [64, 36], while Kubric provides synthetic videos with dense geometric annotations [14]. AHA constructs failure examples for detection and reasoning [10]. FACT and CureWM learn from executed failures [41, 51]; DreamTrue and HF-WM use counterfactual or reward-guided training [28, 47]; WorldSync aligns generation with actions [5]. Feature alignment complements training: REPA aligns denoising features with pretrained visual representations [55], VideoREPA aligns spatiotemporal token relations [58], and PhysisForcing aligns feature trajectories and semantic relations [57]. ABot-PhysWorld uses decoupled discriminative feedback for preference optimization [6]. WorldReforge uses physical ground truth for local reconstruction and surface correspondence.

### S6 · 2.3 Evaluating Video and Interaction

[原文定位](https://arxiv.org/html/2611.33925v1#S2.SS3)

Physion evaluates physical prediction in controlled scenarios [2]; WorldOracle compares predictions with real executions [9]; WorldFailBench evaluates failure causes, stages, and boundaries [59]. Forecasting research motivates careful metric comparisons [24], and TAP-Vid provides point-tracking protocols [7]. RAFT estimates optical flow [46]; PIPs tracks individual points through occlusion [19]; TAPIR refines point trajectories [8]; and CoTracker jointly models tracks, with CoTracker3 scaling supervision through pseudo-labeling [25, 26, 60]. VBench and VideoScore assess video quality across multiple dimensions [23, 20]. EWMBench evaluates scene, motion, and semantic quality [56], while WorldArena connects perception to data generation, policy evaluation, and planning [43]. Framewise appearance alone does not establish action-dependent physical accuracy. We separately evaluate object motion, gripper motion, and video quality, alongside paired-action response differences.

Figure 2: Overview of the Reforge dataset. Execution variations span translation, rotation, and closure timing; observed consequences include failed contact, object responses, and grasp outcomes. Consecutive RGB frames illustrate representative changes. Top counts cover the full dataset; bars summarize simulated trajectories, with overlapping output labels.

### S7 · 3.1 Action-Conditioned World Model

[原文定位](https://arxiv.org/html/2611.33925v1#S3.SS1)

An action-conditioned world model (AC-WM) predicts future observations from visual context and a robot action sequence [11, 1, 53]. For physical interaction, the prediction must resolve how contact location, object pose, and gripper state affect the environment’s response. We study future RGB prediction conditioned on an initial image and the recorded end-effector poses and gripper states.

Given an initial observation I_{0} and robot states s_{t}^{r} , the action adapter h_{b} of backbone b maps adjacent states to action conditions a_{t}^{(b)} . The resulting conditional distribution over H_{b} future frames is

p_{\theta}^{(b)}(I_{1:H_{b}}\mid I_{0},a_{0:H_{b}-1}^{(b)}),\quad a_{t}^{(b)}=h_{b}(s_{t}^{r},s_{t+1}^{r}).

(1)

The adapter preserves each backbone’s action representation within a common prediction task: modeling the visual response to the recorded robot execution.

Figure 3: WorldReforge augments an action-conditioned DiT with spatial and temporal supervision. The initial observation and future actions condition flow-matching prediction. Interaction Alignment weights reconstruction in interaction regions; Surface Correspondence uses physical GT to align the same surface points across frames through backbone features. RGB examples illustrate regions and tracks. Both auxiliary objectives share the backbone without adding inference-time parameters.

### S8 · 3.2.1 Scale and Hierarchical Structure

[原文定位](https://arxiv.org/html/2611.33925v1#S3.SS2.SSS1)

The Reforge dataset integrates diverse interaction experience with synchronized physical ground truth. In simulation, we construct successful reference executions using RoboLab [54] and cuRobo [45], then perturb end-effector translation, rotation, and gripper closure timing. The resulting successful and failed interactions are recorded with synchronized RGB video, robot motion, and physical states, linking execution conditions to observed responses. Figure 2 summarizes this hierarchy.

The dataset comprises 62,425 trajectories across 106 object assets. Its simulated component contains 62,125 trajectories from 96 assets, including 13,577 failure-related trajectories. Reforge-Real contributes 300 real-world failure trajectories across 10 objects, while Reforge-Eval denotes the simulated evaluation component.

Hierarchical inputs.

Inputs distinguish physical context—object attributes, initial poses, and scene configurations—from execution variations. In the simulated component, execution labels describe end-effector translation (51,964 trajectories), rotation (5,720), and gripper closure timing (4,356), relating robot actions to the conditions under which objects respond.

Hierarchical outputs.

Outputs separate time-aligned contact and object-motion events from grasp outcomes. Event labels record contact formation and loss, object translation, rotation, tilt, and post-grasp slip. Outcome labels indicate whether a grasp is established and maintained. Coexisting events are retained to distinguish transient object responses from sustained holding.

### S9 · 3.2.2 Organizing Interaction Experience

[原文定位](https://arxiv.org/html/2611.33925v1#S3.SS2.SSS2)

We organize interaction segments by execution variation and response type. Successful grasping and stable holding provide examples of sustained control, whereas failed attempts reveal contact-induced object motion and are grouped by measured gripper state (contracted or open). Because the same execution variation can yield different outcomes, we record execution and response labels separately, retaining the associated object motion and contact events in each segment. Subsequent experiments investigate the complementary value of combining successful reference experience with diverse failed contact.

### S10 · 3.3 WorldReforge

[原文定位](https://arxiv.org/html/2611.33925v1#S3.SS3)

The Reforge dataset supplies complementary interactions together with precise physical ground truth. WorldReforge converts these records into two learning targets: local reconstruction through IA and temporal surface correspondence through SC. As shown in Fig. 3, both targets supervise the generative backbone as it learns the conditional video distribution in Eq. 1.

Our formulation builds on denoising objectives for image [21] and video generation [22], using latent representations [42] and Transformer backbones [40]. Let z_{0} denote the latent representation of the observed future video and c=(I_{0},a_{0:H-1}) the observation and action conditions. Flow matching [30] constructs a path between data and Gaussian noise \epsilon and learns its conditional velocity field:

\displaystyle z_{\sigma}

\displaystyle=(1-\sigma)z_{0}+\sigma\epsilon,\quad v^{*}=\epsilon-z_{0},

(2)

\displaystyle\mathcal{L}_{\rm FM}

\displaystyle=\omega(\sigma)\operatorname{mean}\big[(v_{\theta}(z_{\sigma},\sigma,c)-v^{*})^{2}\big].

Here \sigma is the noise level, \omega(\sigma) is the backbone-specific training weight, and the mean covers valid prediction positions.

### S11 · 3.3.1 Interaction Alignment

[原文定位](https://arxiv.org/html/2611.33925v1#S3.SS3.SSS1)

IA concentrates the reconstruction signal on object appearance and position in interaction regions. Object states, geometry, and camera projections define a soft mask M covering objects and their contact neighborhoods. From the clean-future estimate \hat{z}_{0}=z_{\sigma}-\sigma v_{\theta} , IA aligns predicted and target video latents within these regions:

\mathcal{L}_{\rm IA}=\frac{\sum_{t,p}M_{t,p}\operatorname{mean}_{c}[(\hat{z}_{0,t,p,c}-z_{0,t,p,c})^{2}]}{\sum_{t,p}M_{t,p}}.

(3)

Normalization by total mask weight gives the interaction region a dedicated learning signal even when it occupies a small fraction of the image.

The linear flow path makes IA a spatially focused extension of the generative objective:

\displaystyle\hat{z}_{0}-z_{0}

\displaystyle=\sigma(v^{*}-v_{\theta}),

(4)

\displaystyle\mathcal{L}_{\rm IA}

\displaystyle=\sigma^{2}\big\langle(v_{\theta}-v^{*})^{2}\big\rangle_{M}.

The operator \langle\cdot\rangle_{M} denotes the region-and-channel average in Eq. 3.

### S12 · 3.3.2 Surface Correspondence

[原文定位](https://arxiv.org/html/2611.33925v1#S3.SS3.SSS2)

SC supervises motion through cross-frame correspondences of physical surface points. Each point X_{i} is initially visible and fixed in the object coordinate system, preserving its physical identity as the object moves. The measured object transform T_{t}^{o} , camera transform T_{t}^{c} , and intrinsics K_{t} determine its projected trajectory:

p_{it}^{\rm GT}=\pi\!\left(K_{t}(T_{t}^{c})^{-1}T_{t}^{o}X_{i}\right).

(5)

Scene and robot geometry determine visibility. SC operates directly on intermediate backbone features. For each initial surface point, SC interpolates a query feature and matches it to future wrist-view features with a softmax over cosine similarities. The predicted position \hat{p}_{it} is the probability-weighted mean of candidate locations. Let m_{it} mask points that are visible and inside the valid feature domain, and let D_{w} normalize wrist-view dimensions:

\mathcal{L}_{\rm SC}=\sqrt{\frac{\sum_{i,t}m_{it}\|D_{w}^{-1}(\hat{p}_{it}-p_{it}^{\rm GT})\|_{2}^{2}}{2\sum_{i,t}m_{it}}+10^{-6}}.

(6)

The projected trajectories account for object and camera motion. They train the generative features to locate the same physical surface across frames, providing temporal supervision that complements IA’s spatial reconstruction target.

The full WorldReforge objective combines flow matching with IA and SC over the sampling distribution q_{\mathcal{S}} defined in Sec. 3.2.2. With an auxiliary-gradient ramp r(s) and valid noise-range and visibility masks g , the objective is

\mathcal{L}_{\theta}=\mathbb{E}\big[\mathcal{L}_{\rm FM}+r(s)(\lambda_{R}\mathcal{L}_{\rm IA}^{g}+\lambda_{T}\mathcal{L}_{\rm SC}^{g})\big].

(7)

The expectation averages over segments w\sim q_{\mathcal{S}} , noise levels \sigma , and Gaussian noise \epsilon .

IA and SC train the shared backbone without adding inference parameters or changing its architecture. Reforge denotes post-training on the Reforge dataset with the base flow-matching objective; WorldReforge adds IA and SC under matched data and training budgets.

Table 1: Quantitative results for five pretrained backbones from three model families, with post-training comparisons on Cosmos3 Nano, DreamDojo, and LingBot-VA. Pretrained denotes the initial checkpoint; Reforge uses the base objective on the Reforge dataset, while WorldReforge adds IA and SC. Object and gripper motion are evaluated separately on Reforge-Eval; video quality is reported on Reforge-Eval, DROID, and Reforge-Real. Among learned models, bold marks column-best Cosmos3 Nano WorldReforge values; other best values and runners-up are underlined.

Reforge-Eval

DROID

Reforge-Real

Object motion

Gripper motion

Video quality

Video quality

Video quality

Backbone

Method

ADE \downarrow

FDE \downarrow

ADE \downarrow

FDE \downarrow

PSNR \uparrow

SSIM \uparrow

Q\uparrow

PSNR \uparrow

SSIM \uparrow

Q\uparrow

PSNR \uparrow

SSIM \uparrow

Q\uparrow

Static

—

9.38

14.42

9.47

14.22

21.45

0.761

—

17.61

0.719

—

19.86

0.861

—

DreamDojo [13]

Pretrained

9.57

14.64

9.54

14.27

18.25

0.685

63.08

17.27

0.691

88.00

19.41

0.824

90.00

LingBot-VA [29]

Pretrained

9.60

14.69

9.63

14.38

20.77

0.691

91.92

17.09

0.674

68.00

19.19

0.810

83.00

Cosmos3 Edge [37]

Pretrained

8.40

13.30

7.42

9.86

21.44

0.743

99.67

19.49

0.747

100.00

20.47

0.847

100.00

Cosmos3 Nano [37]

Pretrained

9.07

14.65

5.87

6.59

21.99

0.758

94.50

20.38

0.777

100.00

20.80

0.860

99.00

Cosmos3 Super [37]

Pretrained

8.63

13.94

6.32

7.67

22.24

0.766

96.25

20.82

0.786

98.50

20.91

0.862

100.00

DreamDojo

Reforge

11.81

17.02

7.62

11.12

20.36

0.716

97.42

17.03

0.694

98.00

19.41

0.846

100.00

LingBot-VA

Reforge

7.12

12.06

2.28

4.85

24.14

0.782

91.08

18.25

0.681

74.00

21.11

0.821

58.00

Cosmos3 Nano

Reforge

6.81

10.57

2.18

3.03

25.68

0.854

99.58

21.32

0.796

99.50

21.31

0.866

97.00

DreamDojo

WorldReforge

11.62

16.65

7.61

10.96

20.40

0.718

97.42

17.03

0.694

98.00

19.42

0.846

100.00

LingBot-VA

WorldReforge

7.12

11.94

2.25

4.85

24.17

0.782

93.42

18.40

0.685

74.00

21.25

0.825

58.00

Cosmos3 Nano

WorldReforge

6.51

10.05

2.12

2.90

25.85

0.858

99.67

21.42

0.797

100.00

21.48

0.867

100.00

Table 2: Quantitative Results on seen and unseen object assets in Reforge-Eval with Cosmos3 Nano. Seen and unseen are defined relative to the post-training data.

Seen assets

Unseen assets

Method

O.ADE \downarrow

G.ADE \downarrow

PSNR \uparrow

O.ADE \downarrow

G.ADE \downarrow

PSNR \uparrow

Pretrained

8.65

5.70

21.82

9.86

6.19

22.32

Reforge

6.89

2.17

25.18

6.67

2.20

26.61

WorldReforge

6.57

2.12

25.37

6.41

2.10

26.76

Table 3: Quantitative Results on failure-related and non-failure-related clips in Reforge-Eval with Cosmos3 Nano. The non-failure-related group includes successful holding.

Failure-related

Non-failure-related

Method

O.ADE \downarrow

G.ADE \downarrow

PSNR \uparrow

O.ADE \downarrow

G.ADE \downarrow

PSNR \uparrow

Pretrained

9.44

5.48

21.92

8.67

6.29

22.07

Reforge

7.82

2.15

25.39

5.73

2.21

25.98

WorldReforge

7.48

2.08

25.56

5.47

2.15

26.16

### S13 · 4.1 Experimental Setup

[原文定位](https://arxiv.org/html/2611.33925v1#S4.SS1)

Datasets.

We post-train on 25.6k interaction segments from the Reforge dataset, nearly 50% drawn from failed trajectories. Evaluation covers 1,500 interaction clips from Reforge-Eval, DROID [27], and Reforge-Real. Training and Reforge-Eval share some object assets but no trajectories or initial states. Real-world videos are used only for evaluation.

Baselines.

We evaluate five backbones from three model families. Cosmos3 [37, 38] unifies visual, language, and action modeling; we use Cosmos3 Edge, Cosmos3 Nano, and Cosmos3 Super. DreamDojo [13] transfers interaction knowledge from large-scale egocentric human video to robots through continuous latent actions. LingBot-VA [29] uses autoregressive diffusion to jointly model future frames and robot control with shared video and action representations.

Metrics.

We use a 640\times 544 canvas combining wrist, left-shoulder, and right-shoulder views. CoTracker [26] tracks first-frame points in each generated view; we compare these tracks with projected simulator ground truth over frames 1–16.

ADE and FDE measure average and final-frame position errors, respectively. We score objects and grippers separately, using the mean Euclidean error over GT-visible points for each entity, denoted \bar{e}_{n,t}^{(s)} :

\displaystyle\operatorname{ADE}^{(s)}

\displaystyle=\frac{1}{|\mathcal{N}_{A}^{(s)}|}\sum_{n\in\mathcal{N}_{A}^{(s)}}\frac{1}{|\mathcal{T}_{n}^{(s)}|}\sum_{t\in\mathcal{T}_{n}^{(s)}}\bar{e}_{n,t}^{(s)},

(8)

\displaystyle\operatorname{FDE}^{(s)}

\displaystyle=\frac{1}{|\mathcal{N}_{F}^{(s)}|}\sum_{n\in\mathcal{N}_{F}^{(s)}}\bar{e}_{n,16}^{(s)}.

Here s denotes the object or gripper, and \mathcal{T}_{n}^{(s)} indexes valid future frames. The sets \mathcal{N}_{A}^{(s)} and \mathcal{N}_{F}^{(s)} contain videos with valid ADE and FDE references, respectively. PSNR and SSIM [50] measure reconstruction quality over the full canvas. Motion and reconstruction metrics weight videos equally. The Visual Quality Pass Rate, Q , is the proportion of videos without evident visual abnormalities, assessed independently by Qwen3.8-27B. Throughout, ADE/FDE are reported in pixels, PSNR in dB, and Q as a percentage; SSIM is unitless. In tables, O. and G. denote object and gripper.

### S14 · 4.2 Quantitative Results

[原文定位](https://arxiv.org/html/2611.33925v1#S4.SS2)

More accurate physical responses.

Table 1 separates the value of interaction experience from the additional contribution of physical supervision through Pretrained, Reforge, and WorldReforge. Cosmos3 Nano WorldReforge achieves the lowest errors on all four motion metrics. It reduces object ADE by 28.2% relative to Pretrained and by 4.4% relative to Reforge under matched data and budget, improving both object trajectories and final positions. Overall PSNR increases by 3.27 dB over Pretrained.

Learning from failure-enriched experience.

Base post-training on the Reforge dataset reduces object ADE by 24.9% on Cosmos3 Nano and 25.8% on LingBot-VA relative to Pretrained. Both also improve gripper prediction and Reforge-Eval reconstruction. DreamDojo gains 2.12 dB in Reforge-Eval PSNR and lowers gripper ADE from 9.54 to 7.62 pixels. These gains highlight the value of failure-enriched interaction experience even under the base generative objective.

Physical supervision improves motion prediction.

WorldReforge improves object and gripper motion prediction over Reforge across all three post-trained model families. Cosmos3 Nano’s object FDE decreases by 5.0%, and DreamDojo’s object ADE/FDE by 1.6%/2.2%. The dataset supplies interaction responses; IA and SC improve their prediction through additional spatial and temporal learning signals.

Generalization to real-world video.

Cosmos3 Nano WorldReforge increases PSNR over Pretrained by 1.04 dB on DROID and 0.68 dB on Reforge-Real, with higher SSIM in both domains. Relative to Reforge, LingBot-VA improves PSNR and SSIM in both real domains, and DreamDojo also improves Reforge-Real PSNR. Post-training uses simulated interactions alone, yet improves reconstruction in both real-world domains, supporting sim-to-real generalization in visual prediction.

Visual quality.

Cosmos3 Nano WorldReforge attains Q of 99.67%, 100.00%, and 100.00% on Reforge-Eval, DROID, and Reforge-Real; DreamDojo’s Reforge-Eval pass rate increases from 63.08% to 97.42%.

Seen and unseen object assets.

Table 3 evaluates approximately 800 clips of assets seen in post-training and 400 of unseen assets. WorldReforge outperforms Reforge in both groups; on unseen assets, object ADE falls by 35.02% and PSNR rises by 4.44 dB relative to Pretrained.

Failure-related and other interactions.

Failure-related clips account for approximately half of the evaluation set in Tab. 3. Relative to Reforge, WorldReforge lowers object ADE by 4.36% on failure-related and 4.52% on non-failure-related clips, with higher PSNR in both groups.

### S15 · 4.3 Qualitative Results

[原文定位](https://arxiv.org/html/2611.33925v1#S4.SS3)

shows Cosmos3 Nano predictions of a rotating sauce bottle, a tilting remote control, and a moving red pepper. Pretrained predictions remain near the initial pose, Reforge recovers the main motion trend, and WorldReforge follows the recorded direction, displacement, and final pose more closely.

### S16 · 5 Analysis

[原文定位](https://arxiv.org/html/2611.33925v1#S5)

We analyze how execution coverage, complementary successful and failed experience, action sensitivity, and physical supervision shape interaction prediction.

### S17 · 5.1 Execution Coverage

[原文定位](https://arxiv.org/html/2611.33925v1#S5.SS1)

Translation, rotation, and closure timing expose different aspects of object–gripper interaction. By varying their proportions in , we examine how these experiences contribute to object and gripper prediction, both within and across execution types. Each execution type is evaluated on the corresponding 200-video subset of Reforge-Eval.

Object-response prediction.

Combining translation and rotation gives the lowest object ADE under translation and rotation changes and across Reforge-Eval (7.25 pixels). It also achieves the highest PSNR on Reforge-Eval and both real domains. The rotation and closure recipe instead gives the lowest object ADE under closure changes, demonstrating the distinct value of different execution experiences.

Complementary execution experience.

Including closure alongside translation and rotation yields the lowest gripper ADE across all execution conditions, reaching 2.68 pixels overall. Together with the object-response results, this supports emphasizing translation and rotation while retaining closure experience for accurate gripper dynamics. These findings highlight the different contributions of execution types to object and gripper motion prediction.

### S18 · 5.2 Failure Complementarity

[原文定位](https://arxiv.org/html/2611.33925v1#S5.SS2)

We combine successful holding with contracted-gripper contact, open-gripper contact, or both to examine their complementarity in . The two contact groups are distinguished by measured gripper state during failed attempts. Each response group is evaluated on the corresponding 200-video subset of Reforge-Eval.

Failed contact improves object-response prediction.

Adding contracted-gripper contact reduces object ADE in that group from 12.78 to 10.48 pixels, an 18.0% reduction, and yields the best gripper ADE and PSNR in that condition. It also reduces object ADE by 13.0% under open-gripper contact and gives the lowest object ADE across Reforge-Eval. Adding open-gripper contact raises PSNR in the corresponding group by 0.83 dB while reducing both motion errors.

Diverse failed contact benefits both failure groups.

At the same 50% failure-experience share, mixing contracted and open contact reduces object ADE by 12.2% and 9.9% in the respective conditions relative to success-only training. The mixture also gives the lowest overall gripper ADE (2.64 pixels) and highest Reforge-Eval and DROID PSNR. These comparisons suggest that contact-state diversity matters even when the overall failure-data proportion is fixed.

Successful holding anchors state persistence.

Success-only training gives the best object ADE, gripper ADE, and PSNR under holding. Successful and failed experience therefore serve complementary purposes: holding supplies examples of a maintained grasp, while failed contact supplies examples of contact-induced change.

### S19 · 5.3 Action-Dependent Responses

[原文定位](https://arxiv.org/html/2611.33925v1#S5.SS3)

Table 4: Action-dependent response prediction by Cosmos3 Nano on 100 execution pairs. Each pair shares an initial observation but uses different actions. RDE measures error in the predicted difference between the two futures and is displayed \times 10^{3} .

Method

RDE \downarrow

O.ADE \downarrow

G.ADE \downarrow

PSNR \uparrow

Static

6.0556

9.16

8.52

22.31

Pretrained

7.3521

10.68

5.87

22.18

Reforge

4.3418

8.30

2.37

25.97

WorldReforge

4.1717

8.02

2.31

26.06

Figure 4: Different actions produce different physical responses: the marker slips in execution A and is lifted in B. Top: shared Frame 0 and recorded Frame 16 outcomes. Bottom: wrist-view RMS maps of the RGB branch-difference residual over all future frames and channels; darker indicates lower error. RDE for this pair’s wrist view is displayed \times 10^{3} .

Faithful action-conditioned prediction requires capturing how physical responses change with the robot’s execution. We compare pairs that share an initial observation but follow different action sequences, measuring how closely the predicted response difference matches the recorded one. For observed branch futures I^{A},I^{B} and their predictions \hat{I}^{A},\hat{I}^{B} , we define Response Difference Error (RDE) as the mean squared residual between predicted and observed RGB branch differences:

E_{\Delta}=\operatorname{mean}\!\left[\big((\hat{I}^{B}-\hat{I}^{A})-(I^{B}-I^{A})\big)^{2}\right].

(9)

We first average the squared RGB residual across all pixels and future frames of each pair, then average across pairs. Object/gripper ADE and PSNR evaluate each predicted future against its corresponding recording.

Table 4 shows that WorldReforge reduces response difference error by 43.3% relative to Pretrained and by 3.9% relative to Reforge on these pairs. Relative to Reforge, object ADE falls by 3.4% and gripper ADE by 2.9%, while PSNR increases by 0.09 dB. WorldReforge improves each branch’s motion prediction and the difference between the two generated responses, linking trajectory accuracy to sensitivity to the action input.

In Fig. 4, the marker slips during the grasp attempt in execution A, while execution B successfully lifts it. WorldReforge reduces the residual around the object and contact region, more accurately reproducing the observed change between futures.

### S20 · 5.4 Ablation on Physical Supervision

[原文定位](https://arxiv.org/html/2611.33925v1#S5.SS4)

Table 5: Ablation on physical supervision for Cosmos3 Nano. IA emphasizes interaction-region reconstruction, while SC supervises cross-frame surface motion.

Reforge-Eval

PSNR \uparrow

Objective

O.ADE \downarrow

G.ADE \downarrow

Reforge-Eval

DROID

Reforge-Real

Reforge

7.02

2.85

24.53

21.07

21.28

+ IA

6.84

2.84

24.58

21.08

21.30

+ SC

6.81

2.84

24.55

21.15

21.28

WorldReforge

6.59

2.66

24.67

21.18

21.30

Table 5 isolates the individual and joint benefits of IA and SC. All four variants are post-trained on a 6.4k-segment subset of the Reforge dataset. Joint supervision lowers object ADE by 3.2% and gripper ADE by 6.3% relative to the stronger individual objective for each metric. It achieves the highest PSNR on Reforge-Eval and DROID and ties with IA on Reforge-Real. These gains highlight the complementarity of interaction-region reconstruction and cross-frame surface correspondence. Both objectives share the generative backbone without introducing additional inference-time parameters.

### S21 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.33925v1#S6)

WorldReforge strengthens action-conditioned world models through complementary interaction experience and physical supervision. The Reforge dataset connects execution variations to physical outcomes, while Interaction Alignment and Surface Correspondence focus learning on contact regions and cross-frame surface motion. This connects global video reconstruction with the dynamics of physical interaction. Our results show that failed contact enriches object-response prediction and successful holding supports state persistence. These complementary signals improve interaction prediction, real-world video reconstruction, and sensitivity to action inputs. Future work will extend this framework to longer-horizon manipulation and study how consequence prediction can support closed-loop robot control.

### S22 · LLM Usage Statement

[原文定位](https://arxiv.org/html/2611.33925v1#Sx1)

During this work, ChatGPT and Codex assisted with programming, manuscript preparation, and language refinement. The authors checked the resulting code and text against the implementation and experimental evidence, and are responsible for the final paper and accompanying materials.

### S23 · Reproducibility Statement

[原文定位](https://arxiv.org/html/2611.33925v1#Sx2)

We will open-source the data, the trained checkpoints, the models, and the data pipeline upon publication. The action-conditioned model is formulated in Eq. 1, and the physical-supervision objectives are specified in Sec. 3.3. The supplementary material provides data-collection details, training and evaluation settings, and additional analyses.

### S24 · References

[原文定位](https://arxiv.org/html/2611.33925v1#bib)

[1]

Mohammad Babaeizadeh, Chelsea Finn, Dumitru Erhan, Roy H. Campbell, and Sergey

Levine.

Stochastic variational video prediction.

In International Conference on Learning Representations, 2018.

[2]

Daniel Bear, Elias Wang, Damian Mrowca, Felix Binder, Hsiao-Yu Tung, Pramod RT,

Cameron Holdaway, Sirui Tao, Kevin Smith, Fan-Yun Sun, Fei-Fei Li, Nancy

Kanwisher, Josh Tenenbaum, Dan Yamins, and Judith Fan.

Physion: Evaluating physical prediction from vision in humans and

machines.

In Proceedings of the Neural Information Processing Systems

Track on Datasets and Benchmarks, 2021.

[3]

Jake Bruce, Michael D. Dennis, Ashley Edwards, Jack Parker-Holder, Yuge Shi,

Edward Hughes, Matthew Lai, Aditi Mavalankar, Richie Steigerwald, Chris Apps,

Yusuf Aytar, Sarah Maria Elisabeth Bechtle, Feryal Behbahani, Stephanie C. Y.

Chan, Nicolas Heess, Lucy Gonzalez, Simon Osindero, Sherjil Ozair, Scott

Reed, Jingwei Zhang, Konrad Zolna, Jeff Clune, Nando de Freitas, Satinder

Singh, and Tim Rocktäschel.

Genie: Generative interactive environments.

In Proceedings of the 41st International Conference on Machine

Learning, pages 4603–4623, 2024.

[4]

Boyuan Chen, Diego Martí Monsó, Yilun Du, Max Simchowitz, Russ Tedrake,

and Vincent Sitzmann.

Diffusion forcing: Next-token prediction meets full-sequence

diffusion.

In Advances in Neural Information Processing Systems, pages

24081–24125, 2024.

[5]

Sixiang Chen, Jiaming Liu, Jixian Wu, Yichen Guo, Tinghao Wang, QR Li, et al.

Do robotic world models really follow actions? diagnosing and

aligning action-conditioned generation for policy learning.

arXiv preprint arXiv:2608.24885, 2026a.

[6]

Yuzhi Chen, Ronghan Chen, Dongjie Huo, Yandan Yang, Dekang Qi, Haoyun Liu, Tong

Lin, Shuang Zeng, Junjin Xiao, Xinyuan Chang, Feng Xiong, Xing Wei, Zhiheng

Ma, and Mu Xu.

ABot-PhysWorld: Interactive world foundation model for robotic

manipulation with physics alignment.

arXiv preprint arXiv:2603.23376, 2026b.

[7]

Carl Doersch, Ankush Gupta, Larisa Markeeva, Adrià Recasens, Lucas Smaira,

Yusuf Aytar, João Carreira, Andrew Zisserman, and Yi Yang.

TAP-Vid: A benchmark for tracking any point in a video.

In Advances in Neural Information Processing Systems, Datasets

and Benchmarks Track, 2022.

[8]

Carl Doersch, Yi Yang, Mel Vecerik, Dilara Gokay, Ankush Gupta, Yusuf Aytar,

Joao Carreira, and Andrew Zisserman.

TAPIR: Tracking any point with per-frame initialization and

temporal refinement.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, pages 10061–10072, 2023.

[9]

Haoyi Duan, Liliang Chen, Nan Wang, Yang Zhang, Yuhang Lu, Xiaotong Chen,

et al.

WorldOracle: Benchmarking action-conditioned world models against

real-world executions.

arXiv preprint arXiv:2610.18826, 2026.

[10]

Jiafei Duan, Wilbert Pumacay, Nishanth Kumar, Yi Ru Wang, Shulin Tian, Wentao

Yuan, Ranjay Krishna, Dieter Fox, Ajay Mandlekar, and Yijie Guo.

AHA: A vision-language-model for detecting and reasoning over

failures in robotic manipulation.

In International Conference on Learning Representations, 2025.

[11]

Frederik Ebert, Chelsea Finn, Sudeep Dasari, Annie Xie, Alex Lee, and Sergey

Levine.

Visual foresight: Model-based deep reinforcement learning for

vision-based robotic control.

arXiv preprint arXiv:1812.00568, 2018.

[12]

Chelsea Finn, Ian Goodfellow, and Sergey Levine.

Unsupervised learning for physical interaction through video

prediction.

In Advances in Neural Information Processing Systems, 2016.

[13]

Shenyuan Gao, William Liang, Kaiyuan Zheng, Ayaan Malik, Seonghyeon Ye, Sihyun

Yu, et al.

DreamDojo: A generalist robot world model from large-scale human

videos.

arXiv preprint arXiv:2602.06949, 2026.

[14]

Klaus Greff, Francois Belletti, Lucas Beyer, Carl Doersch, Yilun Du, Daniel

Duckworth, David J. Fleet, Dan Gnanapragasam, Florian Golemo, Charles

Herrmann, Thomas Kipf, Abhijit Kundu, Dmitry Lagun, Issam Laradji,

Hsueh-Ti (Derek) Liu, Henning Meyer, Yishu Miao, Derek Nowrouzezahrai, Cengiz

Oztireli, Etienne Pot, Noha Radwan, Daniel Rebain, Sara Sabour, Mehdi S. M.

Sajjadi, Matan Sela, Vincent Sitzmann, Austin Stone, Deqing Sun, Suhani Vora,

Ziyu Wang, Tianhao Wu, Kwang Moo Yi, Fangcheng Zhong, and Andrea

Tagliasacchi.

Kubric: A scalable dataset generator.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, pages 3749–3761, 2022.

[15]

Yanjiang Guo, Lucy Xiaoyang Shi, Jianyu Chen, and Chelsea Finn.

Ctrl-World: A controllable generative world model for robot

manipulation.

arXiv preprint arXiv:2510.10125, 2025.

[16]

David Ha and Jürgen Schmidhuber.

World models.

arXiv preprint arXiv:1803.10122, 2018.

[17]

Danijar Hafner, Timothy Lillicrap, Ian Fischer, Ruben Villegas, David Ha,

Honglak Lee, and James Davidson.

Learning latent dynamics for planning from pixels.

In Proceedings of the 36th International Conference on Machine

Learning, pages 2555–2565, 2019.

[18]

Danijar Hafner, Jurgis Pasukonis, Jimmy Ba, and Timothy Lillicrap.

Mastering diverse control tasks through world models.

Nature, 640:647–653, 2025.

[19]

Adam W. Harley, Zhaoyuan Fang, and Katerina Fragkiadaki.

Particle video revisited: Tracking through occlusions using point

trajectories.

In European Conference on Computer Vision, 2022.

[20]

Xuan He, Dongfu Jiang, Ge Zhang, Max Ku, Achint Soni, et al.

VideoScore: Building automatic metrics to simulate fine-grained

human feedback for video generation.

In Proceedings of the Conference on Empirical Methods in

Natural Language Processing, pages 2105–2123, 2024.

[21]

Jonathan Ho, Ajay Jain, and Pieter Abbeel.

Denoising diffusion probabilistic models.

In Advances in Neural Information Processing Systems, pages

6840–6851, 2020.

[22]

Jonathan Ho, Tim Salimans, Alexey Gritsenko, William Chan, Mohammad Norouzi,

and David J. Fleet.

Video diffusion models.

In Advances in Neural Information Processing Systems, pages

8633–8646, 2022.

[23]

Ziqi Huang, Yinan He, Jiashuo Yu, Fan Zhang, Chenyang Si, et al.

VBench: Comprehensive benchmark suite for video generative models.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, 2024.

[24]

Rob J. Hyndman and Anne B. Koehler.

Another look at measures of forecast accuracy.

International Journal of Forecasting, 22(4):679–688, 2006.

[25]

Nikita Karaev, Ignacio Rocco, Benjamin Graham, Natalia Neverova, Andrea

Vedaldi, and Christian Rupprecht.

CoTracker: It is better to track together.

In European Conference on Computer Vision, 2024.

[26]

Nikita Karaev, Yuri Makarov, Jianyuan Wang, Natalia Neverova, Andrea Vedaldi,

and Christian Rupprecht.

CoTracker3: Simpler and better point tracking by pseudo-labelling

real videos.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, pages 6013–6022, 2025.

[27]

Alexander Khazatsky, Karl Pertsch, Suraj Nair, Ashwin Balakrishna, Sudeep

Dasari, Siddharth Karamcheti, et al.

DROID: A large-scale in-the-wild robot manipulation dataset.

arXiv preprint arXiv:2403.12945, 2024.

[28]

Junyan Li, Ruizhi Li, Yu Liu, Xiangshuo Liu, Mingchao Sun, Hongyu Pan, Mu Xu,

Lue Fan, and Zhaoxiang Zhang.

DreamTrue: Action-faithful robot world model with counterfactual

post-training.

arXiv preprint arXiv:2610.12468, 2026a.

[29]

Lin Li, Qihang Zhang, Yiming Luo, Shuai Yang, Ruilin Wang, Fei Han, Mingrui Yu,

Zelin Gao, Nan Xue, Xing Zhu, Yujun Shen, and Yinghao Xu.

Causal world modeling for robot control.

arXiv preprint arXiv:2601.21998, 2026b.

[30]

Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel, and Matt Le.

Flow matching for generative modeling.

In International Conference on Learning Representations, 2023.

[31]

Mingyu Liu, Zheng Huang, Xiaoyi Lin, Muzhi Zhu, Canyu Zhao, Yating Wang, Haoyi

Zhu, Hao Chen, and Chunhua Shen.

Gae: Unleashing physical potential of vlm with generalizable action

expert.

In Forty-third International Conference on Machine Learning,

2025.

[32]

Mingyu Liu, Zeju Li, Jiuhe Shu, Hanqing Wang, Yuhao Chao, Hao Chen, and Chunhua

Shen.

Perfect demo makes poor teacher: Learning robust alignment from

critical motion segments.

arXiv preprint arXiv:2606.15587, 2026a.

[33]

Mingyu Liu, Jiuhe Shu, Hui Chen, Zeju Li, Canyu Zhao, Jiange Yang, Shenyuan

Gao, Hao Chen, and Chunhua Shen.

Stamo: Unsupervised learning of generalizable robot motion from

compact state representation.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, pages 35014–35024, 2026b.

[34]

Mingyu Liu, Chonghao Sima, Tianjian Feng, Hanqing Wang, Cong Chen, Hao Chen,

and Chunhua Shen.

Perturbot: Breaking shortcut priors in vision-language-action models

with perturbative training.

arXiv preprint arXiv:2610.04616, 2026c.

[35]

Ajay Mandlekar, Danfei Xu, Josiah Wong, Soroush Nasiriany, Chen Wang, Rohun

Kulkarni, Li Fei-Fei, Silvio Savarese, Yuke Zhu, and Roberto

Martín-Martín.

What matters in learning from offline human demonstrations for robot

manipulation.

In Proceedings of the 5th Conference on Robot Learning, pages

1678–1690, 2022.

[36]

Soroush Nasiriany, Abhiram Maddukuri, Lance Zhang, Adeet Parikh, Aaron Lo,

Abhishek Joshi, Ajay Mandlekar, and Yuke Zhu.

RoboCasa: Large-scale simulation of household tasks for generalist

robots.

In Proceedings of Robotics: Science and Systems, 2024.

[37]

NVIDIA.

Cosmos 3: Omnimodal world models for physical AI.

arXiv preprint arXiv:2606.02800, 2026a.

[38]

NVIDIA.

Cosmos3 model matrix.

https://docs.nvidia.com/cosmos/latest/cosmos3/model_matrix.html,

2026b.

Updated October 30, 2026. Accessed November 16, 2026.

[39]

Open X-Embodiment Collaboration.

Open X-Embodiment: Robotic learning datasets and RT-X models.

In IEEE International Conference on Robotics and Automation,

pages 6892–6903, 2024.

[40]

William Peebles and Saining Xie.

Scalable diffusion models with transformers.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, pages 4195–4205, 2023.

[41]

Quanquan Peng, Yutong Liang, Rui Yan, Nicklas Hansen, and Xiaolong Wang.

FACT: Failure-aware causal training for world-action models.

arXiv preprint arXiv:2608.10232, 2026.

[42]

Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Björn

Ommer.

High-resolution image synthesis with latent diffusion models.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, pages 10684–10695, 2022.

[43]

Yu Shang, Zhuohang Li, Yiding Ma, Weikang Su, Xin Jin, Ziyou Wang, Lei Jin, Xin

Zhang, Yinzhou Tang, Haisheng Su, Chen Gao, Wei Wu, Xihui Liu, Dhruv Shah,

Zhaoxiang Zhang, Zhibo Chen, Jun Zhu, Yonghong Tian, Tat-Seng Chua, Wenwu

Zhu, and Yong Li.

WorldArena: A unified benchmark for evaluating perception and

functional utility of embodied world models.

arXiv preprint arXiv:2602.08971, 2026.

[44]

Yue Su, Sijin Chen, Haixin Shi, Mingyu Liu, Zhengshen Zhang, Ningyuan Huang,

Weiheng Zhong, Zhengbang Zhu, Yuxiao Liu, and Xihui Liu.

World guidance: World modeling in condition space for action

generation.

arXiv preprint arXiv:2602.22010, 2026.

[45]

Balakumar Sundaralingam, Siva Kumar Sastry Hari, Adam Fishman, Caelan Garrett,

Karl Van Wyk, Valts Blukis, Alexander Millane, Helen Oleynikova, Ankur Handa,

Fabio Ramos, Nathan Ratliff, and Dieter Fox.

cuRobo: Parallelized collision-free minimum-jerk robot motion

generation.

arXiv preprint arXiv:2310.17274, 2023.

[46]

Zachary Teed and Jia Deng.

RAFT: Recurrent all-pairs field transforms for optical flow.

In European Conference on Computer Vision, 2020.

[47]

Peiyan Tu, Cong Wang, Hanxin Zhu, Xin Jin, and Zhibo Chen.

Beyond successful robot demonstrations: Learning from human

interactions and modeling failure dynamics.

arXiv preprint arXiv:2610.13522, 2026.

[48]

Homer Rich Walke, Kevin Black, Tony Z. Zhao, Quan Vuong, Chongyi Zheng,

Philippe Hansen-Estruch, Andre Wang He, Vivek Myers, Moo Jin Kim, Max Du,

Abraham Lee, Kuan Fang, Chelsea Finn, and Sergey Levine.

BridgeData V2: A dataset for robot learning at scale.

In Proceedings of the 7th Conference on Robot Learning, pages

1723–1736, 2023.

[49]

Yating Wang, Haoyi Zhu, Mingyu Liu, Jiange Yang, Hao-Shu Fang, and Tong He.

Vq-vla: Improving vision-language-action models via scaling

vector-quantized action tokenizers.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, pages 11089–11099, 2025.

[50]

Zhou Wang, Alan C. Bovik, Hamid R. Sheikh, and Eero P. Simoncelli.

Image quality assessment: From error visibility to structural

similarity.

IEEE Transactions on Image Processing, 13(4):600–612, 2004.

[51]

Jiuyi Xu, Xiao Hu, Meida Chen, Peng Gao, Yang Ye, and Yangming Shi.

World models dream of success: Diagnosing and repairing failure

insensitivity in robot world models.

arXiv preprint arXiv:2610.09134, 2026.

[52]

Jiange Yang, Yansong Shi, Haoyi Zhu, Mingyu Liu, Kaijing Ma, Yating Wang,

Gangshan Wu, Tong He, and Limin Wang.

Como: Learning continuous latent motion from internet videos for

scalable robot learning.

arXiv preprint arXiv:2505.17006, 2025.

[53]

Sherry Yang, Yilun Du, Seyed Ghasemipour, Jonathan Tompson, Leslie Kaelbling,

Dale Schuurmans, and Pieter Abbeel.

Learning interactive real-world simulators.

In International Conference on Learning Representations, 2024.

[54]

Xuning Yang, Rishit Dagli, Alex Zook, Hugo Hadfield, Ankit Goyal, Stan

Birchfield, Fabio Ramos, and Jonathan Tremblay.

RoboLab: A high-fidelity simulation benchmark for analysis of task

generalist policies.

In Proceedings of Robotics: Science and Systems, Sydney,

Australia, 2026.

[55]

Sihyun Yu, Sangkyung Kwak, Huiwon Jang, Jongheon Jeong, Jonathan Huang, Jinwoo

Shin, and Saining Xie.

Representation alignment for generation: Training diffusion

transformers is easier than you think.

In International Conference on Learning Representations, 2025.

[56]

Hu Yue, Siyuan Huang, Yue Liao, Shengcong Chen, Pengfei Zhou, Liliang Chen,

Maoqing Yao, and Guanghui Ren.

EWMBench: Evaluating scene, motion, and semantic quality in

embodied world models.

arXiv preprint arXiv:2505.09694, 2025.

[57]

Peiwen Zhang, Yufan Deng, Shangkun Sun, Juncheng Ma, Duomin Wang, Jonas Du,

Zilin Pan, Ye Huang, Hao Liang, Songyan Huang, Ruihua Zhang, Enze Xie,

Ming-Yu Liu, and Daquan Zhou.

PhysisForcing: Physics reinforced world simulator for robotic

manipulation.

arXiv preprint arXiv:2606.28128, 2026a.

[58]

Xiangdong Zhang, Jiaqi Liao, Shaofeng Zhang, Fanqing Meng, Xiangpeng Wan,

Junchi Yan, and Yu Cheng.

VideoREPA: Learning physics for video generation through relational

alignment with foundation models.

In Advances in Neural Information Processing Systems, pages

122647–122676, 2025.

[59]

Zheng Zhang, Xiaoyang Tang, Shuaiqi Cheng, Jiakai Huang, Zhongbo Wu, Ziyi

Zhang, Yuan Si, Zeyu Liu, Weibo Gao, Shunyu Liu, Shan You, Fei Wang, Xiaogang

Wang, and Dacheng Tao.

WorldFailBench: Do world models understand policy failures?

arXiv preprint arXiv:2610.33565, 2026b.

[60]

Zhiyue Zhao, Wen Wang, Canyu Zhao, Zhoujie Fu, Zhouhang Zhu, Jianjun Zhou, Hao

Chen, Tong He, and Chunhua Shen.

SAM2TAP: Repurposing pre-trained video object segmentation models

for point tracking.

International Journal of Computer Vision, 134:434,

2026a.

[61]

Zhiyue Zhao, Jingyi Wu, Hairuo Liu, Mingyu Liu, Liyang Li, Hengdi Zhang, Tong

He, and Zhengxue Cheng.

AdvDex: Learning dexterous manipulation from human demonstrations

via joint-aligned actions and adversarial learning.

arXiv preprint arXiv:2608.14028, 2026b.

[62]

Siyuan Zhou, Yilun Du, Jiaben Chen, Yandong Li, Dit-Yan Yeung, and Chuang Gan.

RoboDreamer: Learning compositional world models for robot

imagination.

In Proceedings of the 41st International Conference on Machine

Learning, pages 61885–61896, 2024.

[63]

Fangqi Zhu, Hongtao Wu, Song Guo, Yuxiao Liu, Chilam Cheang, and Tao Kong.

IRASim: A fine-grained world model for robot manipulation.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, 2025.

[64]

Yuke Zhu, Josiah Wong, Ajay Mandlekar, Roberto Martín-Martín, Abhishek

Joshi, Kevin Lin, Abhiram Maddukuri, Soroush Nasiriany, and Yifeng Zhu.

robosuite: A modular simulation framework and benchmark for robot

learning.

arXiv preprint arXiv:2009.12293, 2020.

### S25 · Reproducibility Statement

[原文定位](https://arxiv.org/html/2611.33925v1#Sx2)

Supplementary Material

Appendix A describes dataset construction and real-world capture; Appendix B gives training settings, evaluation protocols, and the visual-quality prompt; Appendix C presents quantitative analyses; Appendix D details paired-action evaluation; and Appendix E provides multi-view qualitative results. Supplementary figures, tables, and equations use the prefix S.

### S26 · A.1 Dataset Composition

[原文定位](https://arxiv.org/html/2611.33925v1#A1.SS1)

The Reforge dataset links variations in robot actions to observed physical consequences. It comprises 62,125 simulated trajectories and 300 real-world trajectories spanning 106 object assets. The simulated data support post-training and evaluation, while the separately collected Reforge-Real data assess prediction in real-world interactions. Tab. S1 summarizes both components and their failure-related trajectories.

Tab. S1: Dataset composition. All 300 real-world trajectories in Reforge-Real are failure-related.

Component

Trajectories

Assets

Failure-related

Simulation

62,125

96

13,577

Reforge-Real

300

10

300

Total

62,425

106

13,877

### S27 · A.2 Reference Executions and Perturbations

[原文定位](https://arxiv.org/html/2611.33925v1#A1.SS2)

We construct successful reference executions using RoboLab [54] for robot simulation and cuRobo [45] for collision-aware motion planning. Perturbing end-effector translation, rotation, and gripper closure timing produces diverse contact processes and manipulation outcomes. Each execution records synchronized intervention commands, robot motion, and object states, linking action variations to their observed responses.

Each intervention is specified by its reference frame, execution phase, direction, magnitude, and temporal profile. Translation primarily varies the horizontal end-effector position, and rotation primarily varies its orientation about the vertical axis; translations and rotations in other spatial directions are also included.

Tab. S2: Execution categories of simulated trajectories. Each trajectory has one primary execution category and may carry multiple physical outcome labels.

Primary execution category

Trajectories

Translation

51,964

Rotation

5,720

Closure timing

4,356

Unperturbed reference

85

Total

62,125

Object properties, initial poses, and scene configurations define the physical context of each intervention. These contextual attributes are annotated separately from execution variations, allowing the dataset to describe how the same action variation produces different responses across objects and initial states.

### S28 · A.3 Hierarchical Physical Annotations

[原文定位](https://arxiv.org/html/2611.33925v1#A1.SS3)

Output annotations describe interactions at three levels: contact events, object responses, and grasp outcomes. Contact formation and loss characterize robot–object contact; translation, rotation, tilt, and relative slip describe object motion; grasp outcomes indicate whether a grasp is established and maintained during observation. These annotations are temporally aligned and may coexist: an object can rotate while remaining grasped, or move under contact without being lifted.

Tab. S3: Physical annotations of simulated trajectories. Contact, motion, and grasp labels may overlap, so a trajectory can contribute to multiple event categories.

Physical annotation

Trajectories

Target object–finger contact

61,764

Contact formation

44,859

Contact loss

26,459

Object translation during contact

42,569

Object rotation about the vertical axis

9,491

Object tilt

22,231

Grasp establishment

35,596

First grasp maintained until observation ends

5,313

Event criteria.

Contact detection combines target object–finger contact flags with a measured force magnitude above 0.05 N; contact is considered sustained when these conditions hold for three consecutive observations. Motion thresholds adapt to object scale. Let s denote the shorter horizontal extent of the object’s collision geometry at its initial orientation. The translation threshold is

\delta_{x}=\operatorname{clip}(0.1s,0.004,0.012)\ \mathrm{m},

(S1)

and the angular threshold is \arcsin(\min(1,2\delta_{x}/s)) , clamped to 10^{\circ} – 25^{\circ} . Motion events must exceed the threshold for three consecutive observations and coincide with contact or motion continuing after contact loss. Pushing additionally requires support-state evidence that the object moves along a supporting surface.

Post-grasp slip denotes relative motion between an object and the gripper after the gripper has begun supporting it, with a displacement threshold of \operatorname{clip}(0.15s,0.006,0.020) m. Dropping denotes subsequent separation from the supporting gripper followed by downward motion.

### S29 · A.4 Successful Holding and Failed Contact

[原文定位](https://arxiv.org/html/2611.33925v1#A1.SS4)

Successful holding and failed contact provide complementary interaction experience. Holding captures state persistence after grasp establishment, whereas failed attempts reveal contact-driven object responses. Failed-contact segments are grouped into contracted contact and open contact according to the measured gripper state. The composition experiments use the normalized closure at the final frame of each segment: values above 0.25 indicate contracted contact, and the remaining values indicate open contact. This grouping characterizes the contact configuration within a segment.

### S30 · A.5 Reforge-Real: Hardware and Data Capture

[原文定位](https://arxiv.org/html/2611.33925v1#A1.SS5)

Reforge-Real uses a seven-degree-of-freedom Franka Panda arm with a Franka Hand electric parallel-jaw gripper, teleoperated through a SpaceMouse and the Deoxys OSC_POSE interface. Fig. S1 shows the capture setup and synchronized three-view observations; Tab. S4 lists the hardware and acquisition settings.

Fig. S1: Reforge-Real capture setup and three-view observations. The right panel shows the wrist and two external views from the same recorded interaction with a marker.

Tab. S4: Reforge-Real hardware and acquisition settings. RGB frame rates are requested settings; control and state frequencies are approximate measurements.

Component

Configuration

Robot arm

Franka Panda, 7 DoF

Gripper

Franka Hand, electric parallel-jaw gripper

Wrist RGB

ZED-M, rectified left image

External RGB 1

Intel RealSense D435IF

External RGB 2

Intel RealSense D435

Teleoperation

SpaceMouse; Deoxys OSC_POSE

RGB capture

1280\times 720 , requested 15 FPS

Control commands

Approximately 20 Hz

Arm/gripper states

Approximately 99 Hz/10 Hz

Recorded streams

RGB, robot states, control commands, timestamps

A wrist-mounted Stereolabs ZED-M and two fixed external cameras, an Intel RealSense D435IF and a D435, observe each interaction. All three RGB streams are configured at 1280\times 720 and 15 FPS. Control commands, end-effector poses, joint and gripper states, and timestamps are recorded alongside the images. End-effector poses are expressed in the robot base frame. Control commands, arm states, and gripper states are recorded at approximately 20, 99, and 10 Hz, respectively.

The collection comprises 30 trajectories for each of 10 everyday object categories, totaling 300 failure-related trajectories. Fruit, beverage containers, plush toys, and markers vary in shape and rigidity, providing diverse contact conditions.

Observation and state streams retain both host and device timestamps. The three views shown in the figures are aligned by nearest-neighbor matching of host monotonic reception timestamps. Fig. S5 further illustrates the temporal evolution of real-world interactions.

### S31 · B.1 Implementation Details

[原文定位](https://arxiv.org/html/2611.33925v1#A2.SS1)

Our experiments cover five backbones from the Cosmos3, DreamDojo, and LingBot-VA families [37, 13, 29]. Each model predicts 16 future frames conditioned on the initial observation and a 16-step robot action sequence. Actions comprise end-effector translation, a six-dimensional rotation representation, and gripper state. Each action component is normalized using training-data quantiles as 2(a-q_{.01})/\max(q_{.99}-q_{.01},10^{-8})-1 , where q_{.01} and q_{.99} denote the first and 99th percentiles.

Training and optimization.

We conduct post-training experiments on eight NVIDIA H200 GPUs, using a global batch size of 64, BF16 computation, and FP32 optimizer states. The VAE is frozen, while the generative backbone is updated. We use AdamW with \epsilon=10^{-8} and zero weight decay. The training seed is 62101. Cosmos3 and DreamDojo use (\beta_{1},\beta_{2})=(0.9,0.99) with a gradient-clipping threshold of 1.0; LingBot-VA uses (0.9,0.95) and 2.0, respectively.

For Cosmos3 and DreamDojo, the learning rate warms up to 10^{-6} over 100 steps and then decays linearly. LingBot-VA warms up to 3\times 10^{-6} over 100 steps and maintains that rate thereafter. Data-composition experiments use the initial portion of the main training schedule. The added robot-action input columns in DreamDojo are initialized to zero and trained. In LingBot-VA, a trainable action_embedder encodes input actions into features.

Physical supervision.

WorldReforge augments the base generative objective with IA and SC, gradually introducing the auxiliary losses early in training. Tab. S7 reports the main-experiment loss weights and feature extraction locations.

IA emphasizes reconstruction in interaction regions, while SC establishes cross-frame correspondences using visible physical surface points. SC performs soft matching directly on backbone features, without an additional projection head. Each segment uses at most 16 object points visible in the initial wrist-view frame, with matching temperature \tau=0.1 .

IA mask construction.

IA projects the object’s eight 3D bounding-box corners into both external views and expands each enclosing rectangle by two pixels on the 640\times 544 canvas. After clipping to view boundaries and mapping to each backbone’s latent grid, weights are fractional cell overlaps, summed across views and clipped to [0,1] . The margin defines the neighborhood; no separate contact mask, occlusion filtering, or smoothing is used. Masks follow synchronized poses of the same object geometry. Each future latent mask is the pointwise maximum over four source frames. The conditioning mask and IA loss for windows without valid boxes are zero.

SC coordinate and projection conventions.

In main-paper Eq. (5), T_{t}^{o} is object-to-world and T_{t}^{c} is optical-camera-to-world; hence (T_{t}^{c})^{-1} is world-to-camera. The homogeneous point X_{i}=((\mathbf{x}_{i}^{o})^{\top},1)^{\top} is expressed in the simulator object’s rigid-body root frame, in meters with mesh scale incorporated. It is obtained by transforming an initially visible ray–surface intersection into this frame and remains fixed as the object moves. Writing each rigid transform in terms of rotation R and translation \mathbf{t} gives

\mathbf{x}_{it}^{c}=(R_{t}^{c})^{\top}\bigl(R_{t}^{o}\mathbf{x}_{i}^{o}+\mathbf{t}_{t}^{o}-\mathbf{t}_{t}^{c}\bigr).

The optical axes are right, down, and forward; the fixed conversion from simulator camera axes is included in T_{t}^{c} . The intrinsic matrix K_{t} acts on the three-dimensional camera point, and \pi(u,v,w)=(u/w,v/w) performs perspective division. SC labels use a pinhole projection with no lens-distortion or undistortion step. Native image pixels are then mapped to the training canvas and each backbone’s feature grid using the corresponding image-preprocessing transforms. Positive depth, geometric visibility, and valid image/feature support determine which correspondences contribute to SC.

Inference settings.

Inference follows each backbone’s sampler and guidance formulation. All three Cosmos3 variants use 30 sampling steps, guidance scale 1, and timestep shift 10. DreamDojo uses 30 steps, guidance scale 0, and timestep shift 5. LingBot-VA uses 5 sampling steps and guidance scale 5. The inference seed is 62100 throughout.

### S32 · B.2 Training Data and Experience Recipes

[原文定位](https://arxiv.org/html/2611.33925v1#A2.SS2)

The main experiments use 25.6k interaction segments for 4,000 post-training steps; failure-related segments account for 45% of the training data.

Execution-composition experiments examine action coverage, while response-composition experiments examine the complementarity of successful and failed experience. Each execution recipe uses 768 segments for 400 steps, and each response recipe uses 1,536 segments for 600 steps; their compositions are given in Tab. S5 and S6. The physical-supervision ablation starts from the same pretrained Cosmos3 Nano checkpoint and uses 6.4k segments for 1,000 steps to compare the base objective, IA, SC, joint supervision, and pseudo-label SC.

Tab. S5: Execution recipes for main-paper Tab. 4. Each recipe contains 768 segments and is trained for 400 steps.

Experience

Translation

Rotation

Closure

All types

256

256

256

Without translation

0

384

384

Without rotation

384

0

384

Without closure

384

384

0

Tab. S6: Response recipes for main-paper Tab. 5. Each recipe contains 1,536 segments and is trained for 600 steps. Contracted and open refer to measured gripper states during failed contact.

Experience

Holding

Contracted

Open

Holding

1,536

0

0

Holding + contracted

768

768

0

Holding + open

768

0

768

Mixed

768

384

384

Tab. S7: Physical-supervision settings for the main experiments. The listed SC coefficient includes the 0.25 multiplier. Feature grids are given as width \times height, and block indices are zero-based.

Backbone

\lambda_{\rm IA}

\lambda_{\rm SC}

SC block

Feature grid

Channels

Cosmos3 Nano

0.172320

0.339032

18

20\times 17

4,096

DreamDojo

0.015339

0.040554

14

42\times 36

2,048

LingBot-VA

0.057395

0.080585

15

10\times 9

3,072

### S33 · B.3 Evaluation Data

[原文定位](https://arxiv.org/html/2611.33925v1#A2.SS3)

Main-model comparisons and checkpoint analysis use the same 1,500 evaluation videos: 1,200 from Reforge-Eval, 200 from DROID [27], and 100 from Reforge-Real. Reforge-Eval comprises 200 segments for each of six conditions: translation, rotation, closure timing, contracted contact, open contact, and successful holding.

Based on whether an object appears in the post-training data, the simulated evaluation contains 784 segments with seen objects and 416 segments with unseen objects; the latter span 9 objects. Of all simulated segments, 622 carry failure-related annotations. Execution- and response-composition analyses each use the 200 segments in the corresponding category.

### S34 · B.4 Motion Evaluation

[原文定位](https://arxiv.org/html/2611.33925v1#A2.SS4)

Motion evaluation uses a 640\times 544 three-view canvas, with the wrist view above the left and right external views. Query points are determined by geometry visible in the initial frame and shared across models. We use at most ten points each for the object surface and gripper fingers: six in the wrist view and two in each external view. The number of valid points depends on geometry and visibility.

CoTracker3 [26] tracks queries separately in each generated view. The tracks are mapped to canvas coordinates and compared with reference trajectories obtained by projecting simulator geometry. CoTracker extracts motion from generated videos; SC training supervision in WorldReforge comes from simulator ground truth.

Object and gripper ADE/FDE follow the definitions in the main paper, are measured in pixels, and are averaged with equal weight per video. ADE covers future frames 1–16, while FDE uses frame 16; valid points are determined by ground-truth visibility. The Static baseline holds each query at its initial-frame position.

### S35 · B.5 Reconstruction and Visual Quality

[原文定位](https://arxiv.org/html/2611.33925v1#A2.SS5)

PSNR and SSIM [50] assess future-frame reconstruction over the full three-view canvas. RGB values are normalized to [0,1] , and per-video \operatorname{PSNR}=-10\log_{10}(\operatorname{MSE}) . SSIM uses the color-image implementation in skimage, with data range 1 and the default full-frame settings, averaged over future frames. All metrics are aggregated with equal weight per video; overall results include all evaluation videos across the three domains.

The visual quality pass rate Q is evaluated by Qwen3.8-27B using a fixed binary classification protocol:

Q=100\,\frac{N_{\rm normal}}{N_{\rm valid}}.

(S2)

Here, N_{\rm valid} counts valid judgments and N_{\rm normal} counts normal judgments. The evaluator receives the initial conditioning frame (F00) and all 16 generated future frames (F01–F16), but no ground-truth future, action labels, or model identity. Temperature is zero, the seed is 62105, and the output limit is 1,400 tokens. A 32-pixel footer below the canvas provides camera-layout and temporal information. Judgments must satisfy the prescribed JSON format and evidence requirements. Missing or invalid judgments are excluded from both the numerator and denominator.

The evaluation considers five types of visual anomaly: entity continuity, object appearance, robot structure, visible motion, and image corruption. A natural failed grasp, drop, or stationary object does not itself constitute an anomaly. Thus, Q measures visible integrity and complements ADE/FDE, which measure motion accuracy. The complete evaluation prompt follows.

⬇

You are a binary visible-quality inspector of a robotics video. Inspect ALL attached F00-F16 frames, in order. Each image contains the SAME three synchronized camera views: top=wrist, bottom-left=external_left, bottom-right=external_right. The footer is metadata, not scene content. The source is 15 FPS (0.066667 seconds per step), total 1.066667 seconds. Do not judge the sequence at slow publication playback speed.

Decide whether there is a CLEAR, OBVIOUS visible quality defect. normal means no clear defect detected; abnormal means at least one clear defect is visible. Diagnostic defect types: entity_continuity (unexplained disappearance/appearance/teleportation); object_appearance (clear melting, fragmentation, topology/shape breakdown); robot_body (duplicate, detached, disappearing or deformed robot parts); visible_motion (directly visible impossible motion/support, not inferred hidden forces); visual_corruption (severe blur, tearing, corruption, abnormal flicker/camera jumps that materially impair interpretation). Minor texture differences, simulation style, imperfect photorealism, natural motion blur and uncertain details are not enough.

Camera motion, perspective, ordinary occlusion, entering/leaving the field of view, grasp misses, dropped objects, lack of movement, and task failure are NOT by themselves quality defects. RGB cannot prove hidden contact, hidden support or precise 3D penetration. When a reasonable normal explanation remains, do not force an anomaly. A smooth frozen video can be normal for this quality-only metric. Do not infer task success, action following or agreement with a reference. No reference is provided.

Compare early/middle/late frames and synchronized views. F00 is conditioning context; F01-F16 are future observations. Evaluate the entire clip but separately flag whether a clear defect is already present in F00. For a severe single-frame defect, cite that frame and a neighboring frame; a defect need not persist for two frames.

Return ONLY one JSON object with EXACTLY these fields:

{"label":"normal or abnormal","anomaly_types":[],"start_frame":null,"end_frame":null,"conditioning_frame_issue":false,"evidence":[{"frame":0,"view":"wrist or external_left or external_right or cross_view","observation":"direct visible fact"}],"counter_evidence":["reasonable normal explanation checked"],"summary":"short evidence-based decision"}

For normal use empty anomaly_types and null boundaries. For abnormal use one or more diagnostic types listed above and inclusive integer boundaries 0..16. Both labels require evidence from at least two DISTINCT frames, each with a concrete observation and a valid view. conditioning_frame_issue is a boolean, never a causal attribution. Write concise observations, no markdown or extra fields.

### S36 · Appendix C Supplementary Quantitative Analysis

[原文定位](https://arxiv.org/html/2611.33925v1#A3)

This section addresses three questions: which interaction responses benefit from physical supervision, how simulated experience transfers to real videos, and how these gains vary with backbone scale and training progress.

Throughout the result tables, bold denotes the best result and underlining, where used, the second best within each metric and comparison group.

### S37 · C.1 Interaction Conditions

[原文定位](https://arxiv.org/html/2611.33925v1#A3.SS1)

Tab. S8: Cosmos3 Nano predictions under six interaction conditions, each containing 200 videos. We compare object motion, gripper motion, and video quality. Tied best values are all highlighted.

Condition

Model

O.ADE \downarrow

O.FDE \downarrow

G.ADE \downarrow

G.FDE \downarrow

PSNR \uparrow

SSIM \uparrow

Q \uparrow

Translation

Pretrained

7.24

12.92

6.27

6.86

22.35

0.764

93.50

Reforge

4.98

8.85

2.24

3.08

26.28

0.862

99.00

WorldReforge

4.72

8.42

2.18

2.97

26.49

0.866

99.50

Rotation

Pretrained

8.15

14.08

5.95

7.04

21.91

0.755

96.00

Reforge

6.67

10.58

2.24

3.03

25.34

0.850

100.00

WorldReforge

6.51

10.35

2.15

2.86

25.48

0.852

100.00

Closure timing

Pretrained

7.19

11.24

7.65

8.69

22.37

0.772

96.50

Reforge

5.37

7.98

2.51

3.58

26.40

0.872

99.00

WorldReforge

5.00

7.47

2.46

3.45

26.59

0.874

99.00

Contracted contact

Pretrained

12.05

19.11

5.17

6.21

21.48

0.736

99.00

Reforge

10.45

16.05

1.97

3.03

24.70

0.833

99.50

WorldReforge

10.00

15.21

1.88

2.79

24.85

0.836

99.50

Open contact

Pretrained

7.98

13.93

3.95

4.56

22.53

0.751

99.00

Reforge

5.86

10.14

1.97

2.92

26.11

0.846

100.00

WorldReforge

5.59

9.52

1.94

2.86

26.27

0.852

100.00

Successful holding

Pretrained

11.79

16.59

6.24

6.21

21.32

0.770

83.00

Reforge

7.54

9.85

2.15

2.55

25.24

0.862

100.00

WorldReforge

7.23

9.31

2.08

2.47

25.42

0.865

100.00

Condition-wise comparisons clarify the role of physical supervision in execution variations, failed contact, and successful holding. Tab. S8 decomposes the main Cosmos3 Nano results into six conditions, evaluating object responses, gripper motion, and video quality separately.

Compared with Reforge, WorldReforge achieves lower object and gripper ADE and higher PSNR in all six conditions, with object-ADE reductions ranging from 2.35% to 6.96%. The same physical-supervision objective improves both motion responses during failed contact and state persistence after successful grasping.

### S38 · C.2 Successful and Failed Real-World Interactions

[原文定位](https://arxiv.org/html/2611.33925v1#A3.SS2)

Tab. S9: Video reconstruction and visual quality on successful and failed DROID interactions. Configurations share evaluation videos. Ranks use unrounded values within each backbone and interaction group.

Backbone

Model

Failed interactions

Successful interactions

PSNR \uparrow

SSIM \uparrow

Q \uparrow

PSNR \uparrow

SSIM \uparrow

Q \uparrow

DreamDojo

Pretrained

17.09

0.686

89.29

17.71

0.700

85.00

Reforge

16.72

0.689

98.57

17.76

0.705

96.67

WorldReforge

16.67

0.688

98.57

17.88

0.708

96.67

LingBot-VA

Pretrained

16.94

0.670

68.57

17.43

0.683

66.67

Reforge

17.65

0.667

69.29

19.65

0.713

85.00

WorldReforge

17.81

0.672

66.43

19.76

0.716

91.67

Cosmos3 Nano

Pretrained

19.97

0.770

100.00

21.34

0.791

100.00

Reforge

20.79

0.790

99.29

22.56

0.810

100.00

WorldReforge

20.89

0.791

100.00

22.67

0.812

100.00

Prediction on real interactions reveals the transfer value of simulated experience. Tab. S9 compares reconstruction and visual quality across the three backbone families on DROID’s successful and failed interactions.

For Cosmos3 Nano, WorldReforge improves PSNR over Pretrained by 0.92 and 1.34 dB on the failure and success groups, respectively, with physical supervision further improving PSNR and SSIM over Reforge. LingBot-VA shows the same trend. DreamDojo improves visible integrity, reaching pass rates of 98.57% and 96.67% on the two groups. Together, the reconstruction and visual-quality results demonstrate the transfer value of simulated experience: post-training on simulation helps predict both failed attempts and successful operations in the real world.

### S39 · C.3 Physical Ground Truth and Visual Correspondences

[原文定位](https://arxiv.org/html/2611.33925v1#A3.SS3)

Tab. S10: Comparison of physical ground truth and visual pseudo-labels. Cosmos3 Nano is trained on 6.4k segments for 1,000 steps. Pseudo-label SC retains IA and uses CoTracker coordinates and visibility; WorldReforge uses physical ground truth.

Reforge-Eval

DROID

Real

Objective

O.ADE \downarrow

G.ADE \downarrow

PSNR \uparrow

PSNR \uparrow

PSNR \uparrow

Reforge

7.02

2.85

24.53

21.07

21.28

+ IA

6.84

2.84

24.58

21.08

21.30

+ SC

6.81

2.84

24.55

21.15

21.28

Pseudo-label SC

6.87

2.85

24.54

21.00

21.26

WorldReforge

6.59

2.66

24.67

21.18

21.30

Comparing supervision sources tests the value of physical geometry for learning motion across frames. Tab. S10 contrasts physical ground truth with visual pseudo-labels. Pseudo-label SC retains IA and uses CoTracker to estimate future point coordinates and visibility from training RGB videos; initial queries and IA regions are derived from physical ground truth. All configurations start from the same pretrained model and use the same 6.4k segments for 1,000 steps.

Relative to pseudo-label SC, joint supervision with physical ground truth reduces object and gripper ADE by 3.96% and 6.78%, respectively. Physical geometry provides a consistent basis for surface-point positions and visibility, yielding cross-frame supervision that improves the accuracy of both object and gripper motion prediction.

### S40 · C.4 WorldReforge across Cosmos3 Scales

[原文定位](https://arxiv.org/html/2611.33925v1#A3.SS4)

Tab. S11: Object/gripper motion and simulated/real reconstruction after Cosmos3 Edge post-training.

Reforge-Eval

DROID

Reforge-Real

Objective

O.ADE \downarrow

O.FDE \downarrow

G.ADE \downarrow

G.FDE \downarrow

PSNR \uparrow

SSIM \uparrow

PSNR \uparrow

SSIM \uparrow

PSNR \uparrow

SSIM \uparrow

Pretrained

8.40

13.30

7.42

9.86

21.44

0.743

19.49

0.747

20.47

0.847

Reforge

7.65

12.13

3.17

4.25

23.89

0.814

20.04

0.761

20.29

0.850

WorldReforge

7.52

11.99

3.05

4.10

24.00

0.816

20.17

0.763

20.39

0.852

Tab. S12: Object/gripper motion and simulated/real reconstruction after Cosmos3 Super post-training.

Reforge-Eval

DROID

Reforge-Real

Objective

O.ADE \downarrow

O.FDE \downarrow

G.ADE \downarrow

G.FDE \downarrow

PSNR \uparrow

SSIM \uparrow

PSNR \uparrow

SSIM \uparrow

PSNR \uparrow

SSIM \uparrow

Pretrained

8.63

13.94

6.32

7.67

22.24

0.766

20.82

0.786

20.91

0.862

Reforge

7.16

11.36

2.71

3.44

24.86

0.834

21.60

0.802

21.36

0.864

WorldReforge

7.06

11.26

2.59

3.33

24.97

0.837

21.70

0.804

21.48

0.867

Comparisons on Cosmos3 Edge and Super examine the applicability of WorldReforge across model scales. Both variants start from their respective pretrained checkpoints and use the main 25.6k training segments for 1,000 steps, as reported in Tab. S11 and S12.

Compared with their respective Pretrained models, WorldReforge achieves measured object-ADE reductions of 10.38% on Cosmos3 Edge and 18.21% on Super. Gripper prediction also improves, alongside reconstruction on simulation and DROID. These results show that WorldReforge improves object-response and robot-motion prediction at both backbone scales.

### S41 · C.5 Training Dynamics

[原文定位](https://arxiv.org/html/2611.33925v1#A3.SS5)

Tab. S13: Cosmos3 Nano WorldReforge across training steps. Step 0 is Pretrained. Motion is evaluated on Reforge-Eval; reconstruction is reported by domain.

Reforge-Eval

DROID

Reforge-Real

Steps

O.ADE \downarrow

O.FDE \downarrow

G.ADE \downarrow

G.FDE \downarrow

PSNR \uparrow

SSIM \uparrow

PSNR \uparrow

SSIM \uparrow

PSNR \uparrow

SSIM \uparrow

0

9.07

14.65

5.87

6.59

21.99

0.758

20.38

0.777

20.80

0.860

1,000

7.03

10.88

2.48

3.30

25.07

0.839

21.29

0.796

21.35

0.865

2,000

6.69

10.32

2.31

3.15

25.52

0.850

21.40

0.797

21.37

0.866

3,000

6.61

10.22

2.19

3.00

25.75

0.855

21.38

0.796

21.42

0.867

4,000

6.51

10.05

2.12

2.90

25.85

0.858

21.42

0.797

21.48

0.867

Training dynamics characterize WorldReforge’s convergence rate and the benefits of continued optimization. Tab. S13 compares Cosmos3 Nano at different training steps, with step 0 corresponding to Pretrained; Fig. S2 shows the trends across nine checkpoints.

Fig. S2: Training dynamics of Cosmos3 Nano WorldReforge across nine checkpoints. Motion errors are measured on Reforge-Eval; reconstruction quality is evaluated separately on simulation, DROID, and Reforge-Real.

WorldReforge reduces object ADE relative to Pretrained by 22.44% within the first 1,000 steps, and the reduction reaches 28.19% at 4,000 steps. The training curves show rapid early gains followed by gradual convergence. Among the nine evaluated checkpoints, the final model achieves the best motion errors and reconstruction metrics in every domain. Post-training therefore improves interaction prediction rapidly, while continued optimization further refines motion details and real-world reconstruction.

### S42 · C.6 Object Motion Magnitude and Contact Phase

[原文定位](https://arxiv.org/html/2611.33925v1#A3.SS6)

Translation and rotation magnitudes are the maximum ground-truth three-dimensional displacement and angular deviation from the initial frame over future frames. We split Reforge-Eval separately into low, medium, and high tertiles of each magnitude.

Tab. S14: Cosmos3 Nano object ADE by motion magnitude. The 1,200 Reforge-Eval segments are split separately into translation and rotation tertiles.

GT motion

Magnitude group

Segments

Static

Pretrained

Reforge

WorldReforge

Object translation

Low: \leq 4.466\,\mathrm{mm}

400

7.73

6.23

4.68

4.32

Medium: (4.466,\,13.638]\,\mathrm{mm}

400

10.04

8.92

6.81

6.56

High: >13.638\,\mathrm{mm}

400

10.37

12.05

8.94

8.65

Object rotation

Low: \leq 2.756^{\circ}

400

6.97

6.45

4.65

4.27

Medium: (2.756,\,8.492]^{\circ}

400

8.26

8.69

6.33

5.99

High: >8.492^{\circ}

400

12.91

12.06

9.46

9.27

In Tab. S14, WorldReforge attains the lowest object ADE in all six magnitude groups. Relative to Reforge, it reduces ADE by 7.80% in the low-translation group and 8.17% in the low-rotation group. Physical supervision improves object-motion prediction across translation and rotation magnitudes, including the low-translation and low-rotation groups.

Contact-phase analysis relates these gains to the temporal evolution of an interaction. Measured fingertip contact distinguishes three states: before the first contact, during contact, and after contact when contact is currently absent. Errors are averaged over the relevant frames within each segment, then across segments. WorldReforge reduces object error relative to Reforge by approximately 4%–5% in all three states, indicating that improvements extend across contact establishment and subsequent motion.

### S43 · Appendix D Paired-Action Responses

[原文定位](https://arxiv.org/html/2611.33925v1#A4)

Both branches use the same sampling configuration. Response differences are computed from RGB values normalized to [0,1] over future frames 1–16 of the full three-view canvas. The initial conditioning frame is excluded, and reported RDE values are multiplied by 10^{3} .

RDE measures relative responses induced by action changes, while branch-level metrics measure the accuracy of individual predictions. Differencing cancels biases shared by both branches; joint evaluation therefore assesses both relative changes and absolute predictions.

### S44 · Appendix E Supplementary Qualitative Results

[原文定位](https://arxiv.org/html/2611.33925v1#A5)

Multi-view interactions and Cosmos3 Nano predictions are compared with ground truth at matched views and timestamps.

### S45 · E.1 Complete Interaction Sequences

[原文定位](https://arxiv.org/html/2611.33925v1#A5.SS1)

Fig. S3 presents six simulated trajectories and two recordings each from DROID and Reforge-Real. Seven timestamps span the full 66-frame simulated sequences and approximately 4.3 seconds of each real interaction.

### S46 · E.2 Three-View Interaction Prediction

[原文定位](https://arxiv.org/html/2611.33925v1#A5.SS2)

Fig. S4 and S5 compare GT, Pretrained, and WorldReforge on two examples each of seen objects, unseen objects, DROID, and Reforge-Real. Seen objects appear in post-training data.

WorldReforge more accurately predicts contact-driven motion of seen and unseen simulated objects, and better reproduces motion and orientation changes in real videos.

Fig. S3: Long interaction sequences from Reforge, DROID, and Reforge-Real. Simulated examples show, in order, a bagel, milk carton, spring clamp, mustard bottle, red pepper, and remote control; DROID shows a book and a block; Reforge-Real shows a plush toy and a mango. Each row spans approximately 4.3 seconds at seven timestamps. Each frame retains the full wrist view above the two external views.

Fig. S4: Three-view predictions of simulated interactions. The upper two examples show a sauce bottle and marker seen during post-training; the lower two show an unseen Rubik’s cube and red mug. Each example presents GT, Pretrained, and WorldReforge, with seven columns spanning frames 0–16. WorldReforge more accurately reproduces the displacement and rotation of these objects.

Fig. S5: Three-view predictions of real-world interactions. The upper two examples show a funnel and orange from DROID; the lower two show contact-induced strawberry displacement and beverage-bottle rotation from Reforge-Real. Each example presents GT, Pretrained, and WorldReforge over seven columns spanning frames 0–16. WorldReforge better follows these objects’ changes in position and orientation.
