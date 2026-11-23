---
schema_version: 1
kind: original_snapshot
title: 'Learning What Actions Change: Action Effect Matching for Dynamics-Faithful
  World Models'
source_id: paper-39555935-3eea-49dc-ab0e-8d4d06768734
source: arXiv
authors:
- Won, John
- Dong, Yonghoon
- Shin, Jinwoo
published_at: '2026-11-19'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2611.25980v1
captured_at: '2026-11-23T08:59:24.992465+00:00'
content_sha256: db2237780f9b3ab2c9aafb4d3436d513e4fd28a82d48d3fd746dfe0fe23d4f12
coverage: full_text
research_coverage: full_text
---

# Learning What Actions Change: Action Effect Matching for Dynamics-Faithful World Models

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.25980v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.25980v1)；响应 SHA-256：`a024ccc6332842a47af9c359fc39a283677d6467ac1379d923bf3fbdf0bc33ce`；抓取时间：2026-11-23T08:59:11.841598+00:00。
- [text/html](https://arxiv.org/html/2611.25980v1)；响应 SHA-256：`fd2e09f63af24cef40c4198465d1c17704dd9713ac6b2d4e69fc2b29815aeca2`；抓取时间：2026-11-23T08:59:15.069430+00:00。

## 抽取正文

### S1 · Learning What Actions Change: Action Effect Matching for Dynamics-Faithful World Models

[原文定位](https://arxiv.org/html/2611.25980v1)

John Won

Affiliation: KAIST

Yonghoon Dong

Affiliation: KAIST

Jinwoo Shin

Affiliation: KAIST

Affiliation: RLWRLD

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.25980v1#abstract1)

World models aim to predict environment dynamics under actions, enabling the prediction of action consequences without executing them in the real world.

Yet despite producing increasingly realistic videos, current world models often fail to capture how small action changes affect future observations.

This limits their use in tasks such as robotic policy evaluation and model-based planning, where nearly identical actions can lead to qualitatively different outcomes.

To address this, we propose AFFECT, an auxiliary training objective for learning the distribution of visual changes induced by action perturbations.

Specifically, we inject temporally correlated noise into the actions of a policy trained on task-agnostic human teleoperation.

We then train the world model so that its generated videos respond to this noise as the recorded videos do, without requiring repeated executions from the same initial state.

Across OGBench simulation and real-world DROID and ALOHA-2 setups, AFFECT makes world-model rollouts more faithful to real outcomes.

On DROID, the Pearson correlation between policy success rates in the world model and on the real robot rises from 0.47 to 0.79, alongside up to 23% lower FVD.

These gains carry over to planning, where selecting actions with AFFECT-trained world models improves task success by up to 8.3\% .

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.25980v1#S1)

Figure 1:

Small action perturbations lead to distinct action effects.

From the same initial state, actions drawn from a narrow distribution change the gripper’s approach only slightly, yet produce qualitatively different outcomes, where the cube is grasped, missed, or pushed away.

A faithful world model must reproduce how these outcomes shift as the action is perturbed, rather than only rendering a plausible video for generic actions.

World models (Ha and Schmidhuber, 2018; Hafner et al., 2019; Hafner et al., 2025) predict future states conditioned on action sequences without execution in the environment.

Recently, robotics world models (RWMs) (Gao et al., 2026; Agarwal et al., 2026; Guo et al., 2026) realize this by building on video diffusion foundation models (Wan et al., 2025; Ali et al., 2025; Kong et al., 2024), generating photorealistic, temporally coherent videos conditioned on robot actions.

This makes them a promising direction for diverse usage in evaluating policies (Guo et al., 2026; Jeon et al., 2026), planning manipulation trajectories (Assran et al., 2025; Gao et al., 2026), or generating training data (Jang et al., 2025).

However, serving these roles requires robotics world models to faithfully reflect how small action changes alter future outcomes. For example, slight changes in reaching motion can determine whether a gripper grasps an object, misses it, or pushes it away (Figure 1).

Yet existing models tend to produce visually plausible videos that ignore such differences (Yang et al., 2026; Jiang et al., 2026). Since such models predict similar outcomes for actions with different real consequences, they are unreliable as policy evaluators and mislead planners into selecting the wrong actions.

Addressing this requires world models to acquire action sensitivity, and by extension, learn the relationship between action variations and resulting dynamics.

We therefore treat action sensitivity as a distributional problem.

Rather than simply reproducing recorded futures with high visual fidelity, we argue that an RWM should capture how the distribution of future observations shifts as actions vary under a given observation context.

To learn such distributions, we introduce action variation directly into the training data. Specifically, we collect robot-environment interactions by running a policy trained on task-agnostic human teleoperation, in which an operator interacts freely with objects without a predefined task. Following Lynch et al. (2020), we refer to such data as play data and to this policy as the play policy.

During data collection, we inject temporally correlated noise into the action chunks produced by the play policy before rollout and log the injected perturbations.

These rollouts expose how visual outcomes vary with action changes without requiring repeated executions from the same initial state or explicit outcome labels.

Building on this data, we introduce AFFECT, an auxiliary training objective that teaches the world model the relationship between action changes and their visual consequences.

AFFECT explicitly uses the noise injected into the training actions to supervise how generated visual outcomes should change with those action perturbations.

In this way, the model is directly encouraged to respond to action variation in the same way as the real environment, rather than merely generating visually plausible futures.

Since AFFECT operates on features from frozen encoders, it can be added to existing RWMs without architectural changes.

We evaluate AFFECT on a simulated UR5e environment and two real-robot settings following the DROID (Khazatsky et al., 2024) and ALOHA-2 (Aldaco et al., 2024) configurations, and apply it to two distinct backbones, DreamDojo (Gao et al., 2026) and Cosmos3 (Agarwal et al., 2026).

To test whether the world model reflects action differences, we measure how well its predicted policy success rates correlate with real ones.

On this measure, AFFECT improves every one of the six backbone–embodiment combinations, for instance raising the correlation of DreamDojo on DROID from 0.468 to 0.790 and that of Cosmos3 on ALOHA-2 from 0.298 to 0.694 .

AFFECT also improves most visual metrics, including FVD reductions of up to 23\% on DROID and gains on every metric at both short and long horizons in simulation, suggesting that learning how actions shape outcomes also helps the model predict more realistic futures.

Finally, this improved sensitivity translates into better model-based planning, where AFFECT raises task success rates by around 8\% on both UR5e pick-and-place and ALOHA-2 long-horizon tasks.

### S4 · 2 Preliminaries

[原文定位](https://arxiv.org/html/2611.25980v1#S2)

World model training.

Our aim is to develop a world model W_{\theta} capable of visually simulating the outcomes of an arbitrary robot policy \pi .

We write vectors in bold lowercase, matrices and sequences in bold uppercase, and sets in calligraphic letters; Appendix A.3 summarizes the notation.

Formally, let \mathcal{D}=\{(\bm{o}^{(n)}_{t},\bm{a}^{(n)}_{t})_{t\geq 0}\}_{n=1}^{N} denote a dataset of N robot trajectories, each a sequence of video observations \bm{o}_{t} and corresponding actions \bm{a}_{t}\in\mathbb{R}^{D} , where t denotes the environment timestep and D the action dimension.

The world model W_{\theta}(\bm{O}_{t}\mid\bm{o}_{t},\bm{A}_{t}) is a conditional distribution over future observations, which we train to predict future states over an H -frame horizon.

Specifically, it generates a future video sequence \bm{O}_{t}:=(\bm{o}_{t+1},\dots,\bm{o}_{t+H}) conditioned on the current observation \bm{o}_{t} and action sequence \bm{A}_{t}:=(\bm{a}_{t},\dots,\bm{a}_{t+H-1})\in\mathbb{R}^{H\times D} .

Following recent robotics world models (Gao et al., 2026; Agarwal et al., 2026), we build on a conditional rectified-flow video model (Lipman et al., 2023; Liu et al., 2022). We parameterize a velocity field v_{\theta}(\bm{O}_{t}^{\tau},\tau;\,\bm{o}_{t},\bm{A}_{t}) and train it on \bm{O}_{t}^{\tau}:=(1-\tau)\bm{O}_{t}+\tau\bm{\varepsilon} , with flow timestep \tau\in[0,1] and \bm{\varepsilon}\sim\mathcal{N}(\bm{0},\bm{I}) :

\mathcal{L}_{\mathrm{flow}}=\mathbb{E}_{(\bm{o}_{t},\bm{A}_{t},\bm{O}_{t})\sim\mathcal{D},\,\tau,\,\bm{\varepsilon}}\!\left[\left\|v_{\theta}(\bm{O}_{t}^{\tau},\tau;\,\bm{o}_{t},\bm{A}_{t})-(\bm{\varepsilon}-\bm{O}_{t})\right\|_{2}^{2}\right].

(1)

During inference, we initialize \hat{\bm{O}}_{t}^{1}\sim\mathcal{N}(\bm{0},\bm{I}) and integrate v_{\theta} from \tau=1 to \tau=0 with the multistep UniPC solver (Zhao et al., 2023b) to obtain the predicted future video \hat{\bm{O}}_{t} , whose distribution defines the world model W_{\theta}(\cdot\mid\bm{o}_{t},\bm{A}_{t}) .

World model evaluation.

For policy evaluation, given an initial observation \bm{o}_{0} and a language instruction l , the generalist policy \pi instead selects actions from the generated observations.

Starting from \hat{\bm{o}}_{0}=\bm{o}_{0} , the policy outputs \bm{A}_{t}=\pi(\hat{\bm{o}}_{t},l) , and the world model predicts the resulting future \hat{\bm{O}}_{t} conditioned on \hat{\bm{o}}_{t} and \bm{A}_{t} .

The final predicted observation \hat{\bm{o}}_{t+H} is then fed back into \pi to select the next action sequence.

This forms a fully closed-loop system of interaction between the policy and the world model (Guo et al., 2026), allowing long-horizon policy rollout without executing each candidate policy on a real robot.

The usefulness of these rollouts depends on whether task progress and success in the generated videos agree with those in the real environment, so that the model supports reliable comparisons between policies.

Visual quality alone is insufficient for this purpose.

A model may preserve the scene and generate plausible arm motion while missing whether the gripper makes contact with an object or whether the object moves as commanded.

Such errors can change both the predicted task outcome and the actions selected by the policy at the next step.

Evaluation therefore also needs to measure action fidelity, whether changes in the supplied actions produce the corresponding changes in robot-object interaction and task outcome.

To this end, we utilize the Pearson coefficient of success rate between real rollouts of policies and their closed-loop rollouts within world models.

### S5 · 3 Method

[原文定位](https://arxiv.org/html/2611.25980v1#S3)

A world model trained only to reconstruct recorded videos can generate realistic futures that barely depend on the supplied actions.

We introduce AFFECT, an auxiliary training objective that targets this failure directly.

Rather than asking each generated video to match its recorded counterpart, AFFECT asks generated videos to respond to action perturbations in the same way as recorded videos.

This requires interaction data in which actions are perturbed in a known way (Section 3.1) and a loss that measures the response to these perturbations (Section 3.2).

Section 3.3 then interprets this loss statistically.

### S6 · 3.1 Data generation via perturbation play

[原文定位](https://arxiv.org/html/2611.25980v1#S3.SS1)

Play data (Lynch et al., 2020; Yin et al., 2026), in which the robot interacts freely with its environment without task instructions, covers a broad range of interactions.

We train a play policy on human-teleoperated play trajectories and roll it out autonomously, which requires no scene resets or task-specific procedures and therefore scales to large amounts of data.

To vary actions around what the policy would do, we inject temporally correlated noise into each action chunk and execute \bm{A}_{t}=\mathrm{clip}(\bar{\bm{A}}_{t}+\bm{U}_{t}) , where \bar{\bm{A}}_{t}\in\mathbb{R}^{H\times D} is the nominal chunk from the play policy and \bm{U}_{t}=(\bm{u}_{t},\dots,\bm{u}_{t+H-1})\in\mathbb{R}^{H\times D} is the injected noise.

We refer to each chunk, together with its context \bm{o}_{t} and recorded future \bm{O}_{t} , as a window.

For each window, we log the perturbation \bm{U}_{t} , its noise-distribution parameters, and the nominal and executed commands.

We log \bm{U}_{t} before clipping so that the logged samples follow the specified noise distribution.

The world model receives only \bm{o}_{t} and \bm{A}_{t} as inputs, and \bm{U}_{t} is used only in the AFFECT loss.

Because this loss compares recorded and generated videos across rollouts, each window needs a single recorded future, and no repeated executions from the same starting state are required.

Appendix A.1 details the collection protocol.

Figure 2:

Overview of AFFECT.

Frozen encoders \phi,\psi extract video features from both the recorded and generated futures, and perturbation features from the logged action perturbations.

Pairing the centered perturbations with each set of video features gives the recorded and predicted action effects ( \Phi(\bm{O}),\Phi(\hat{\bm{O}}) ), which measure how visual change moves with the perturbation across rollouts.

The AFFECT loss optimizes over the distance between the two distributions, so that generated futures respond to perturbations in the same direction and with the same strength as real ones.

### S7 · 3.2 Matching action effects with frozen encoders

[原文定位](https://arxiv.org/html/2611.25980v1#S3.SS2)

The data of Section 3.1 pair each recorded future with the perturbation that produced it.

Across many windows, these pairs reveal how the scene responds to actions.

If stronger pushes tend to move an object farther, for instance, then recorded windows with a stronger push will on average show the object farther away.

We want generated videos to show the same tendency.

To measure it, we summarize the perturbation and the video by a few features each and ask how the two sets of features vary together.

Frozen feature encoders.

We compute these features with two fixed encoders, \psi(\bm{U}_{t})\in\mathbb{R}^{K_{\psi}} for the perturbation and \phi(\bm{O}_{t})\in\mathbb{R}^{K_{\phi}} for the video.

Each output is a simple, hand-specified quantity.

A perturbation feature might be the signed or squared sum of the noise over the window, and a video feature might be a change in a per-channel mean of the video latent or a projection of the latent change.

Appendix A.5 lists the full feature bank.

We keep both encoders frozen throughout training.

If \phi were trained jointly with the world model, it could drive the loss to zero by outputting a constant, and the model would learn nothing about actions.

Centering the perturbation features.

Before relating the two sets of features, we need the perturbation features to vary around zero, and some of them do not.

The squared noise, for example, is always positive.

Multiplying it with a video feature would then reward matching that feature even when the perturbation has no effect on it, so the loss would end up supervising static content such as the background.

We avoid this by subtracting the expected value of each perturbation feature,

\bm{g}_{t}:=\psi(\bm{U}_{t})-\mathbb{E}[\psi(\bm{U}_{t})\mid\mathcal{H}_{t}]\in\mathbb{R}^{K_{\psi}},

(2)

where \mathcal{H}_{t} is the information available before the window, namely \bm{o}_{t} and the declared parameters of the perturbation distribution.

Since the noise is drawn from these declared parameters, this expected value can be computed directly from them.

After centering, each entry of \bm{g}_{t} is positive when the corresponding perturbation feature is larger than expected and negative when it is smaller.

Matching action effects.

With centered perturbation features in hand, we can measure how a video feature responds to the perturbation.

For perturbation feature i and video feature j , we define the action effect of the recorded videos as \mathbb{E}[g_{t,i}\,\phi_{j}(\bm{O}_{t})] , the average over training windows of the centered perturbation feature times the video feature.

It is positive when larger-than-expected perturbations tend to come with larger values of the video feature, and negative when they tend to come with smaller ones.

Replacing \bm{O}_{t} with a generated future \hat{\bm{O}}_{t} gives the corresponding action effect of the world model, which also averages over the model’s samples.

AFFECT trains the world model so that the two agree for every pair of features,

\mathcal{L}_{\mathrm{AFFECT}}:=\sum_{i=1}^{K_{\psi}}\sum_{j=1}^{K_{\phi}}\left(\frac{\mathbb{E}\bigl[g_{t,i}\bigl(\phi_{j}(\bm{O}_{t})-\phi_{j}(\hat{\bm{O}}_{t})\bigr)\bigr]}{s_{ij}}\right)^{2},\qquad\mathcal{L}:=\mathcal{L}_{\mathrm{flow}}+\lambda\mathcal{L}_{\mathrm{AFFECT}}.

(3)

Each scale s_{ij}>0 is the standard deviation of g_{t,i}\,\phi_{j}(\bm{O}_{t}) on recorded windows, fixed before AFFECT training, so that pairs with large raw values do not dominate the sum.

The weight \lambda>0 balances the auxiliary loss against the flow loss.

Computing the loss during training.

The loss needs generated futures, and how we produce them matters.

The rectified-flow model already predicts the clean video in one step from a noised version of \bm{O}_{t} , but this prediction is built from the recorded future itself and would match it whether or not the model uses the action.

We instead generate \hat{\bm{O}}_{t} from fresh Gaussian noise with a short differentiable Euler sampler, conditioning on the same \bm{o}_{t} and \bm{A}_{t} as the recorded window but never on \bm{O}_{t} .

Because this sampling is expensive, we apply the loss only every few iterations.

Finally, the loss squares an average over windows, and squaring a minibatch average in its place would also penalize how much the generated futures vary, which pushes the model toward mode collapse.

We therefore compute \mathcal{L}_{\mathrm{AFFECT}} on minibatches in a form that removes this extra term (Appendix A.6).

### S8 · 3.3 Statistical interpretation of AFFECT

[原文定位](https://arxiv.org/html/2611.25980v1#S3.SS3)

Section 3.2 built AFFECT from two operations, centering the perturbation features and multiplying them with video features.

Both have standard statistical readings, which we now give to make precise what the loss measures and what it leaves unconstrained.

Action effects as covariances.

Centering is what turns an action effect into a covariance.

Because \bm{g}_{t} has zero mean given \mathcal{H}_{t} , the action effect equals the conditional covariance between the perturbation feature and the video feature, averaged over contexts,

\mathbb{E}[g_{t,i}\,\phi_{j}(\bm{O}_{t})]=\mathbb{E}\!\left[\operatorname{Cov}\!\left(\psi_{i}(\bm{U}_{t}),\phi_{j}(\bm{O}_{t})\mid\mathcal{H}_{t}\right)\right].

(4)

An action effect therefore measures how strongly video feature j moves with perturbation feature i within the same scene, rather than across different scenes.

This view also makes the role of centering precise.

Any video feature whose value is fixed by the context alone has zero covariance with the perturbation, so errors that depend only on the scene, such as rendering a scene slightly too dark, cancel between recorded and generated videos (Appendix B.3.1).

Each term of Eq. 3 thus compares the direction and strength of the response to actions while largely ignoring what the scene looks like.

A simple linear model shows what matching these covariances enforces.

Suppose a video feature responds to a scalar perturbation with coefficient \beta in the recorded videos and \hat{\beta} in the generated ones.

The corresponding term of the loss is then proportional to (\beta-\hat{\beta})^{2} , so it vanishes exactly when the model reproduces the recorded response, and it grows the more the model ignores the action, overreacts, or responds in the wrong direction (Appendix B.2).

More generally, a model that reproduces the recorded distribution of futures attains zero loss whenever \bm{o}_{t} and \bm{A}_{t} carry all the information about the outcome that \bm{U}_{t} and \mathcal{H}_{t} carry.

Our data satisfy this only approximately, because the play policy observes more of the scene than the world model does (Appendix A.3).

Table 1: Simulation evaluation results

Video fidelity metrics (PSNR, LPIPS, FVD) for single-window short horizon video generation and autoregressive long horizon video generation in the simulated UR5e setting. We also report the Pearson correlation of task success rates on pick-and-place tasks in OGBench between real and generated rollouts.

Short Horizon

Long Horizon

Method

Pearson \uparrow

PSNR \uparrow

LPIPS \downarrow

FVD \downarrow

PSNR \uparrow

LPIPS \downarrow

FVD \downarrow

iVideoGPT

0.334

21.53

0.49

1134

20.20

0.53

1314

CoCo

0.130

21.69

0.49

1094

20.29

0.52

1331

Ctrl-World

0.310

24.99

0.10

156

24.27

0.11

196

Cosmos3

0.091

19.07

0.19

470

18.72

0.22

562

+ Ours

0.334

19.95

0.18

463

19.21

0.20

540

DreamDojo

0.451

26.03

0.06

85

24.87

0.08

108

+ Ours

0.686

26.78

0.05

73

25.58

0.07

93

Feature matching on action effects.

Taken together, the terms of the loss relate AFFECT to feature matching.

Standard feature matching compares the average video features of recorded and generated futures.

AFFECT instead compares how these averages change with the perturbation, and the difference matters in practice.

Consider a model that moves an object left whenever the real object moves right.

The perturbations and the object positions then have the same distributions in both cases, so matching average features cannot detect the error, while the product with the perturbation flips its sign and exposes it.

Formally, we collect the scaled products into a feature map \Phi_{t}(\bm{O})\in\mathbb{R}^{K_{\psi}K_{\phi}} with entries g_{t,i}\,\phi_{j}(\bm{O})/s_{ij} and rewrite the loss as

\mathcal{L}_{\mathrm{AFFECT}}=\left\|\mathbb{E}[\Phi_{t}(\bm{O}_{t})]-\mathbb{E}[\Phi_{t}(\hat{\bm{O}}_{t})]\right\|_{2}^{2}.

(5)

This is a finite-feature maximum mean discrepancy (MMD) (Gretton et al., 2012), the objective behind moment-matching generative models (Li et al., 2015; Dziugaite et al., 2015; Ren et al., 2016).

Two consequences follow from this view.

First, the minibatch form of Section 3.2 is the paired form of the standard unbiased estimator of the squared MMD, which avoids the variance term of a naive plug-in estimate.

Second, a small loss bounds not only each individual term but also every normalized linear combination of the terms (Appendix B.3.2).

### S9 · 4 Experiments

[原文定位](https://arxiv.org/html/2611.25980v1#S4)

We validate AFFECT on simulated and real-robot perturbation play. We design our experiments to investigate the following questions:

•

Does AFFECT improve the visual/action fidelity of generated futures? (Tables 1 and 2)

•

Does a more action-faithful world model help select better actions at test time? (Figure 3)

•

Do the frozen features actually see the action effect? (Figure 4)

Table 2: Real-world robot evaluation results

Video fidelity metrics for autoregressive long horizon video generation in the domain of real-world DROID and ALOHA-2 hardware configurations. We also report the Pearson correlation of task success rates between real and generated rollouts.

DROID (Real)

ALOHA-2 (Real)

Method

PSNR \uparrow

LPIPS \downarrow

FVD \downarrow

Pearson \uparrow

PSNR \uparrow

LPIPS \downarrow

FVD \downarrow

Pearson \uparrow

iVideoGPT

16.16

0.52

1946

0.151

16.77

0.52

3808

0.155

CoCo

18.13

0.50

1676

0.212

19.09

0.49

3959

0.225

Ctrl-World

17.48

0.36

1141

0.236

20.32

0.11

396

0.399

Cosmos3

18.69

0.24

910

0.425

22.94

0.08

333

0.298

+ Ours

19.67

0.22

744

0.583

24.05

0.05

257

0.694

DreamDojo

18.53

0.16

807

0.468

24.20

0.06

183

0.325

+ Ours

19.04

0.14

622

0.790

24.91

0.05

188

0.490

### S10 · 4.1 Robotics world models for policy evaluation

[原文定位](https://arxiv.org/html/2611.25980v1#S4.SS1)

Embodiments and Datasets.

We consider three embodiments, each collected with the perturbation play protocol of Section 3.1.

In simulation, we use a UR5e manipulation environment from OGBench (Park et al., 2025).

On real robots, we use a Franka Research 3 in the hardware configuration proposed by DROID (Khazatsky et al., 2024) and a bimanual ALOHA-2 (Aldaco et al., 2024) setup.

Every episode is a single unpaired rollout, since AFFECT never uses repeated executions from the same start.

Further details are in Appendix A.1.

Implementation details.

We apply AFFECT to two action-conditioned rectified-flow backbones, DreamDojo (Gao et al., 2026) and Cosmos3 (Agarwal et al., 2026), which represent the state-of-the-art among robotics world models.

Both are post-trained from released weights on the same windows for each embodiment.

For all baselines and AFFECT variants, they share the same training dataset, schedule, and initializations.

We fire the AFFECT term every 8 iterations and set \lambda so that it is 15\% of the flow loss on a short calibration run.

Other details are in Appendices A.2–A.9.

Baselines.

We compare against competing robot world models as baselines for AFFECT.

First, iVideoGPT (Wu et al., 2024) is an autoregressive token-based model.

CoCo (Shi et al., 2026), which adds counterfactual-consistency constraints to iVideoGPT, was reproduced by us as close as possible while following their paper. As noted in their paper, the ASC2 component of their paper is not suited for joint-space actions like in our settings, so we only implement the MSC2 component.

Ctrl-World (Guo et al., 2026) is a video-diffusion world model for policy evaluation.

We also report DreamDojo and Cosmos3 trained with the flow loss alone, which isolates the effect of AFFECT.

All baselines are trained on the same perturbation-play corpora, and have a fixed budget, where they see the same amount of samples during training.

Evaluation.

Following Ctrl-World (Guo et al., 2026), we evaluate the models in a closed loop, where policies generate actions, world models predict videos conditioned on those actions, and the generated observations are fed back into the policy.

We report PSNR, LPIPS (Zhang et al., 2018), and FVD (Unterthiner et al., 2018) for a single prediction window (short horizon) and for autoregressive rollouts chained over multiple windows (long horizon).

To measure action fidelity, we compute the Pearson correlation between real and generated rollout success rates across policy checkpoints and tasks.

Each generated video receives a binary success label from human evaluators, with success labels only given when the task is clearly succeeded in the output video and the target object and environment remain visible throughout the rollout.

For the DROID and ALOHA-2 setup, we utilize GR00T N1.5 (NVIDIA GEAR, 2025), FLARE (Zheng et al., 2025), and DUST (Won et al., 2026) as policy models for action generation. For UR5e on the OGBench setup, we utilize GCIQL and GCIVL policies, which are both defined in OGBench (Park et al., 2025).

For each embodiment, we utilize 12 episodes per 4 checkpoints across 2 tasks.

Simulation results.

Table 1 reports results on UR5e.

AFFECT improves both backbones on every reported metric, including video quality at both horizons and the correlation between real and imagined policy success rates.

For DreamDojo, Pearson correlation increases from 0.451 to 0.686 , while FVD decreases from 85 to 73 at the short horizon and from 108 to 93 at the long horizon.

DreamDojo + AFFECT achieves the best score on every metric among the evaluated methods.

For Cosmos3, correlation increases from 0.091 to 0.334 , alongside smaller FVD reductions from 470 to 463 and from 562 to 540 .

These results show that the gains extend beyond single-window visual quality to policy evaluation and autoregressive rollout.

Real robot results.

Table 2 reports results on the DROID and ALOHA-2 configurations.

On DROID, AFFECT raises Pearson correlation from 0.468 to 0.790 for DreamDojo and from 0.425 to 0.583 for Cosmos3, while reducing FVD from 807 to 622 ( 23\% ) and from 910 to 744 ( 18\% ), respectively.

Both backbones also improve in PSNR and LPIPS.

On ALOHA-2, Cosmos3’s correlation increases from 0.298 to 0.694 , the highest among the evaluated methods, while its FVD decreases from 333 to 257 .

DreamDojo’s correlation improves from 0.325 to 0.490 , with PSNR increasing from 24.20 to 24.91 and LPIPS decreasing from 0.06 to 0.05 , although FVD rises slightly from 183 to 188 .

Thus, AFFECT consistently improves agreement with real policy success rates, while generally improving visual metrics.

### S11 · 4.2 Robotics world models for planning

[原文定位](https://arxiv.org/html/2611.25980v1#S4.SS2)

Figure 3:

Planning with action-faithful world models.

Success rates (%) of plans selected with each world model on (a) UR5e and (b) ALOHA-2, where one long-horizon task consists of three consecutive subtasks.

Candidate action chunks are proposed by an ensemble of five policy checkpoints.

Uniform picks one at random, while DreamDojo and DreamDojo + AFFECT imagine each chunk and select the one whose imagined video scores highest under a learned success estimator.

Evaluation setup.

We test whether improved action fidelity helps select actions at test time using the proposal-selection scheme of DreamDojo (Gao et al., 2026).

At the start of each execution horizon, 5 policy checkpoints trained on the target task are each queried for candidate action trajectories. Using the current camera frame and the candidate actions as input, the world model imagines future video for each candidate, and a trained success estimator scores each video.

The candidate action chunk with the highest score is executed open-loop before replanning, at which we repeat the process.

We compare DreamDojo and DreamDojo + AFFECT with the same policy ensemble and success estimator.

An additional baseline, Uniform, selects a candidate action at random rather than utilizing a world model.

The score estimator uses frozen DINOv2 features with a light transformer head to predict task-success probability given video input.

Further details are in Appendix A.10.

Tasks and Results.

For the UR5e setup, we evaluate on success rate over 5 select pick-and-place tasks from OGBench, while we use a long-horizon task for ALOHA-2, consisting of 3 consecutive tasks where the robot must open a trash bin, and throw away two items on the table.

Figure 3 shows that average UR5e success increases from 46.7\% with Uniform to 60.0\% with DreamDojo and 68.3\% with DreamDojo + AFFECT, an additional gain of 8.3 percentage points.

ALOHA-2 results also show that AFFECT provides a better environment for planning over the baseline world model, with an average gain of 8.4 percentage points.

With the proposal ensemble and success estimator held fixed, the improvements show the usefulness of action-effect matching for improving model-based planning.

### S12 · 4.3 Analysis and Ablations

[原文定位](https://arxiv.org/html/2611.25980v1#S4.SS3)

Figure 4: Action-effect localization.

Frozen-feature responses on UR5e relative to shuffled pairs, where brighter cells indicate stronger responses.

Do the frozen features see the action effect?

The frozen video features detect action effects primarily where the robot changes the scene (Figure 4).

We establish this on recorded UR5e videos by measuring the consistency of perturbation–feature associations at each latent cell. We check whether products of perturbation and video features have a consistent sign across episodes, then average over feature pairs.

We also evaluate on a baseline setup that randomly pairs perturbations with videos from other windows, breaking the link between action perturbations and outcomes.

Responses are 1.6–2.2 times stronger than this shuffled baseline in regions traversed by the arm, cube, or shadow, which is where action-induced visual change is concentrated, but remain at chance on the static table and backdrop.

This confirms that the features provide a localized action-effect signal for AFFECT.

Ablation studies.

We compare six Cosmos3 configurations after 10 k training iterations on perturbation play data, evaluated on video fidelity metrics (PSNR, LPIPS, FVD) to examine the role of action–outcome correspondence, perturbation weighting, and training-data quantity (Table 3).

Alongside the flow-only baseline and Cosmos3 + AFFECT, we consider two controls.

Placebo matching shuffles perturbation features \bm{g}_{t} across episodes, isolating the importance of correct action–outcome correspondence.

Unconditional feature matching sets \bm{g}_{t}\equiv\bm{1} to match mean video features, isolating the contribution of perturbation weighting beyond generic feature matching.

Finally, we train the flow-only baseline and Cosmos3 + AFFECT on the same 20\% subset of the training data to assess the method under limited data.

Results in Table 3 show that both controls show degraded video fidelity, supporting the importance of both preserving action-outcome correspondence and using perturbation-weighted features.

Meanwhile, AFFECT trained under data constraints shows a lower performance gain on its baseline compared to the full data run, showing that its performance gain increases with further action distribution coverage as expected, while still helping at lower data scales.

Table 3: Ablations.

We report long-horizon video metrics (PSNR, LPIPS, FVD) for Cosmos3 using the same closed-loop policy evaluation system as Table 2 after 10{,}000 training iterations, varying the auxiliary objective and training-data quantity.

Method

PSNR \uparrow

LPIPS \downarrow

FVD \downarrow

Cosmos3

23.43

0.07

284

w/ Placebo matching

21.80

0.09

460

w/ Unconditional matching

21.72

0.09

451

w/ AFFECT (Ours)

24.12

0.06

256

20% training data

Cosmos3

22.58

0.08

405

w/ AFFECT (Ours)

22.97

0.08

393

### S13 · 5 Related works

[原文定位](https://arxiv.org/html/2611.25980v1#S5)

Robotics world models (RWMs).

Learned world models began as compact latent dynamics models used for planning or actor-critic learning in imagination (Ha and Schmidhuber, 2018; Hafner et al., 2019; Hafner et al., 2025; Hansen et al., 2024), and have since become large video generators conditioned on actions or text (Yang et al., 2024; Du et al., 2023; Bruce et al., 2024; Parker-Holder and Fruchter, 2025; Valevski et al., 2025; Alonso et al., 2024).

For manipulation, the dominant recipe is to post-train a general pretrained video diffusion or flow model with action conditioning (Zhu et al., 2024; Wu et al., 2024; Huang et al., 2026; Guo et al., 2026).

These models are used to generate data (Jang et al., 2025), to plan (Du et al., 2024; Bar et al., 2025), and increasingly to evaluate policies without actual real-world rollout (Li et al., 2025; Jeon et al., 2026; Team et al., 2026).

Action fidelity in world models.

A growing body of mostly concurrent work finds that RWMs often render plausible videos that ignore their action condition.

Benchmarks pair successful and failure-inducing actions from a fixed scene (Yang et al., 2026; Shi et al., 2026) or score robot-object interaction directly (Jiang et al., 2026), and position papers argue that counterfactual fidelity rather than visual quality should be the deciding criterion (Wang et al., 2026c; Yu et al., 2026).

Inverse-dynamics probes (Li et al., 2025; Wang et al., 2026b; Yeom et al., 2026) test action recoverability from generated video, and similar ideas have been turned into training objectives that reconstruct the action or separate predictions made under different actions (Ye et al., 2025; Han and Yilmaz, 2026; Gan et al., 2026).

Because these objectives can be satisfied by distinguishable robot motion alone, they do not guarantee correct robot-object interaction.

Other methods supervise outcomes directly, through replayed off-expert actions in simulation (Chen et al., 2026) or through additional outcome labels and rewards (Zhou and Zhang, 2026; Wang et al., 2026a), which limits how far they scale on real robots.

AFFECT needs neither paired counterfactual rollouts nor outcome labels.

### S14 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.25980v1#S6)

We presented AFFECT, an auxiliary training objective that trains robot world models to learn how action perturbations change future observations.

Using perturbation play rollouts with logged perturbations and action effect encoders to extract video/perturbation features, it adds action effect supervision without outcome labels, repeated executions from the same state, or architectural changes.

Across DreamDojo and Cosmos3 backbones on UR5e, DROID, and ALOHA-2 hardware, AFFECT improves the correlation between real and imagined policy success rates, with improvements in most visual metrics.

The additional model-based planning results further suggest that these gains can translate into better action selection.

### S15 · AI use statement

[原文定位](https://arxiv.org/html/2611.25980v1#S6.SSx1)

In this work, we used generative AI tools for editing and proofreading the manuscript text, including fixing typographical errors and checking the LaTeX source against the formatting instructions, and upscaling image resolutions for showcasing task settings.

We have reviewed all AI-assisted work, and every suggested edit was checked against the source and results by the authors.

We take responsibility for the final content of this work, including text, claims, and artifacts produced with the aid of generative AI.

### S16 · Ethics statement

[原文定位](https://arxiv.org/html/2611.25980v1#S6.SSx2)

This work trains video world models for robot manipulation and uses them to evaluate robot policies.

All real-robot data were collected by the authors on a Franka Research 3 and a bimanual ALOHA-2 in a laboratory setting, using the perturbation-play protocol of Section 3.1. Human involvement was limited to teleoperated play episodes used to fine-tune the data-collection policy and to resetting objects that left the workspace (Appendix A.1).

We are not aware of other ethical concerns specific to this work.

### S17 · Reproducibility statement

[原文定位](https://arxiv.org/html/2611.25980v1#S6.SSx3)

Section 3 and Appendix A specify AFFECT in full. The data-collection protocol and per-robot configurations are in Appendix A.1. The backbones, their action inputs, and warm starts are in Appendix A.2. The feature bank, estimator, scales, sampler, and training schedule are in Appendices A.5–A.9.

The planning setup is in Appendix A.10.

Appendix B states the assumptions behind the objective.

Baselines and AFFECT variants share data, initialization, and schedule, differing only in the auxiliary loss (Section 4.1).

### S18 · Acknowledgements

[原文定位](https://arxiv.org/html/2611.25980v1#S6.SSx4)

This paper was supported by RLWRLD Inc. This research was supported by the “Advanced GPU Utilization Support Program” funded by the Government of the Republic of Korea (Ministry of Science and ICT). We thank Jimin Lee and Byungjoon Yoon for their help in collecting robot demonstrations for our real-world experiments.

### S19 · References

[原文定位](https://arxiv.org/html/2611.25980v1#bib)

Agarwal et al. (2026)

N. Agarwal, A. Ali, J. Allen, M. Antolini, A. Aubame, A. Azzolini, J. Bai, M. Bala, Y. Balaji, J. Bapst, et al.

Cosmos 3: omnimodal world models for physical ai.

arXiv preprint arXiv:2606.02800.

Cited by: §A.2,

§1,

§1,

§2,

§4.1.

Aldaco et al. (2024)

J. Aldaco, T. Armstrong, R. Baruch, J. Bingham, S. Chan, K. Draper, D. Dwibedi, C. Finn, P. Florence, S. Goodrich, et al.

Aloha 2: an enhanced low-cost hardware for bimanual teleoperation.

arXiv preprint arXiv:2405.02292.

Cited by: §A.1,

§1,

§4.1.

Ali et al. (2025)

A. Ali, J. Bai, M. Bala, Y. Balaji, A. Blakeman, T. Cai, J. Cao, T. Cao, E. Cha, Y. Chao, et al.

World simulation with video foundation models for physical ai.

arXiv preprint arXiv:2511.00062.

Cited by: §A.2,

§1.

Alonso et al. (2024)

E. Alonso, A. Jelley, V. Micheli, A. Kanervisto, A. Storkey, T. Pearce, and F. Fleuret

Diffusion for world modeling: visual details matter in atari.

In Advances in Neural Information Processing Systems,

Cited by: §5.

Assran et al. (2025)

M. Assran, A. Bardes, D. Fan, Q. Garrido, R. Howes, M. Muckley, A. Rizvi, C. Roberts, K. Sinha, A. Zholus, et al.

V-jepa 2: self-supervised video models enable understanding, prediction and planning.

arXiv preprint arXiv:2506.09985.

Cited by: §1.

Bar et al. (2025)

A. Bar, G. Zhou, D. Tran, T. Darrell, and Y. LeCun

Navigation world models.

In IEEE Conference on Computer Vision and Pattern Recognition,

Cited by: §5.

Bruce et al. (2024)

J. Bruce, M. D. Dennis, A. Edwards, J. Parker-Holder, Y. Shi, E. Hughes, M. Lai, A. Mavalankar, R. Steigerwald, C. Apps, et al.

Genie: generative interactive environments.

In International Conference on Machine Learning,

Cited by: §5.

Chen et al. (2026)

S. Chen, J. Liu, J. Wu, Y. Guo, T. Wang, S. Qian, H. Chen, J. Cao, J. Tang, and S. Zhang

Do robotic world models really follow actions? diagnosing and aligning action-conditioned generation for policy learning.

arXiv preprint arXiv:2608.24885.

Cited by: §5.

Du et al. (2023)

Y. Du, S. Yang, B. Dai, H. Dai, O. Nachum, J. Tenenbaum, D. Schuurmans, and P. Abbeel

Learning universal policies via text-guided video generation.

In Advances in Neural Information Processing Systems,

Cited by: §5.

Du et al. (2024)

Y. Du, S. Yang, P. Florence, F. Xia, A. Wahid, P. Sermanet, T. Yu, P. Abbeel, J. B. Tenenbaum, L. Kaelbling, et al.

Video language planning.

In International Conference on Learning Representations,

Cited by: §5.

Dziugaite et al. (2015)

G. K. Dziugaite, D. M. Roy, and Z. Ghahramani

Training generative neural networks via maximum mean discrepancy optimization.

In Uncertainty in Artificial Intelligence (UAI),

Cited by: §3.3.

Gan et al. (2026)

Z. Gan, Z. Zeng, J. Cheng, Y. Song, Y. Tang, and X. Wang

ActSWM: action-sensitive world models for long-horizon planning in open-world games.

arXiv preprint arXiv:2607.26712.

Cited by: §5.

Gao et al. (2026)

S. Gao, W. Liang, K. Zheng, A. Malik, S. Ye, S. Yu, W. Tseng, Y. Dong, K. Mo, C. Lin, et al.

Dreamdojo: a generalist robot world model from large-scale human videos.

In International Conference on Machine Learning,

Cited by: §A.10,

§A.2,

§1,

§1,

§2,

§4.1,

§4.2.

Gretton et al. (2012)

A. Gretton, K. M. Borgwardt, M. J. Rasch, B. Schölkopf, and A. Smola

A kernel two-sample test.

The journal of machine learning research 13, pp. 723–773.

Cited by: §A.6,

§B.3.2,

§3.3.

Guo et al. (2026)

Y. Guo, L. X. Shi, J. Chen, and C. Finn

Ctrl-world: a controllable generative world model for robot manipulation.

In International Conference on Learning Representations,

Cited by: §1,

§2,

§4.1,

§4.1,

§5.

Ha and Schmidhuber (2018)

D. Ha and J. Schmidhuber

Recurrent world models facilitate policy evolution.

In Advances in Neural Information Processing Systems,

Cited by: §1,

§5.

Hafner et al. (2019)

D. Hafner, T. Lillicrap, I. Fischer, R. Villegas, D. Ha, H. Lee, and J. Davidson

Learning latent dynamics for planning from pixels.

In International Conference on Machine Learning,

Cited by: §1,

§5.

Hafner et al. (2025)

D. Hafner, J. Pasukonis, J. Ba, and T. Lillicrap

Mastering diverse control tasks through world models.

Nature 640 (8059), pp. 647–653.

Cited by: §1,

§5.

Han and Yilmaz (2026)

Y. Han and A. Yilmaz

Enhancing policy learning with world-action model.

arXiv preprint arXiv:2603.28955.

Cited by: §5.

Hansen et al. (2024)

N. Hansen, H. Su, and X. Wang

TD-MPC2: scalable, robust world models for continuous control.

In International Conference on Learning Representations,

Cited by: §5.

Huang et al. (2026)

S. Huang, J. Wu, Q. Zhou, S. Miao, and M. Long

Vid2world: crafting video diffusion models to interactive world models.

In International Conference on Learning Representations,

Cited by: §5.

Jang et al. (2025)

J. Jang, S. Ye, Z. Lin, J. Xiang, J. Bjorck, Y. Fang, F. Hu, S. Huang, K. Kundalia, Y. Lin, et al.

Dreamgen: unlocking generalization in robot learning through video world models.

In Conference on Robot Learning,

Cited by: §1,

§5.

Jeon et al. (2026)

B. Jeon, S. Ye, J. Doo, S. Kim, M. Seo, H. Son, and K. Lee

RoboWorld: fast and reliable neural simulators for generalist robot policy evaluation.

arXiv preprint arXiv:2607.01060.

Cited by: §1,

§5.

Jiang et al. (2026)

F. Jiang, Y. Chen, K. Xu, Y. Liu, H. Wang, Z. Shen, J. Lu, S. Huang, Y. Wang, C. Xie, et al.

Robowm-bench: a benchmark for evaluating world models in robotic manipulation.

arXiv preprint arXiv:2604.19092.

Cited by: §1,

§5.

Khazatsky et al. (2024)

A. Khazatsky, K. Pertsch, S. Nair, A. Balakrishna, S. Dasari, S. Karamcheti, S. Nasiriany, M. K. Srirama, L. Y. Chen, K. Ellis, et al.

Droid: a large-scale in-the-wild robot manipulation dataset.

arXiv preprint arXiv:2403.12945.

Cited by: §A.1,

§1,

§4.1.

Kong et al. (2024)

W. Kong, Q. Tian, Z. Zhang, R. Min, Z. Dai, J. Zhou, J. Xiong, X. Li, B. Wu, J. Zhang, et al.

Hunyuanvideo: a systematic framework for large video generative models.

arXiv preprint arXiv:2412.03603.

Cited by: §1.

Li et al. (2025)

Y. Li, Y. Zhu, J. Wen, C. Shen, and Y. Xu

Worldeval: world model as real-world robot policies evaluator.

arXiv preprint arXiv:2505.19017.

Cited by: §5,

§5.

Li et al. (2015)

Y. Li, K. Swersky, and R. Zemel

Generative moment matching networks.

In International Conference on Machine Learning,

Cited by: §3.3.

Lipman et al. (2023)

Y. Lipman, R. T. Q. Chen, H. Ben-Hamu, M. Nickel, and M. Le

Flow matching for generative modeling.

In International Conference on Learning Representations,

Cited by: §A.2,

§2.

Liu et al. (2022)

X. Liu, C. Gong, and Q. Liu

Flow straight and fast: learning to generate and transfer data with rectified flow.

arXiv preprint arXiv:2209.03003.

Cited by: §A.2,

§2.

Lynch et al. (2020)

C. Lynch, M. Khansari, T. Xiao, V. Kumar, J. Tompson, S. Levine, and P. Sermanet

Learning latent plans from play.

In Conference on Robot Learning,

Cited by: §1,

§3.1.

NVIDIA GEAR (2025)

NVIDIA GEAR

GR00T N1.5: an improved open foundation model for generalist humanoid robots.

Note: https://research.nvidia.com/labs/gear/gr00t-n1_5

Cited by: §A.1,

§4.1.

Oquab et al. (2023)

M. Oquab, T. Darcet, T. Moutakanni, H. V. Vo, M. Szafraniec, V. Khalidov, P. Fernandez, D. Haziza, F. Massa, A. El-Nouby, R. Howes, P. Huang, H. Xu, V. Sharma, S. Li, W. Galuba, M. Rabbat, M. Assran, N. Ballas, G. Synnaeve, I. Misra, H. Jegou, J. Mairal, P. Labatut, A. Joulin, and P. Bojanowski

DINOv2: learning robust visual features without supervision.

Cited by: §A.10.

Park et al. (2025)

S. Park, K. Frans, B. Eysenbach, and S. Levine

OGBench: benchmarking offline goal-conditioned rl.

In International Conference on Learning Representations,

Cited by: §A.10,

§4.1,

§4.1.

Parker-Holder and Fruchter (2025)

J. Parker-Holder and S. Fruchter

Genie 3: a new frontier for world models.

Note: Google DeepMind blog, https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/

Cited by: §5.

Ren et al. (2016)

Y. Ren, J. Zhu, J. Li, and Y. Luo

Conditional generative moment-matching networks.

In Advances in Neural Information Processing Systems,

Cited by: §3.3.

Shi et al. (2026)

Y. Shi, Z. Chu, J. Wei, J. Hao, J. Liu, and J. Fu

Overcoming statistical bias in action-controllable world models.

arXiv preprint arXiv:2608.04653.

Cited by: §4.1,

§5.

Team et al. (2026)

G. Team, A. Ma, B. Wang, B. Li, C. Ni, G. Li, G. Huang, G. Zhao, H. Li, H. Li, et al.

GigaWorld-1: a roadmap to build world models for robot policy evaluation.

arXiv preprint arXiv:2607.02642.

Cited by: §5.

Unterthiner et al. (2018)

T. Unterthiner, S. Van Steenkiste, K. Kurach, R. Marinier, M. Michalski, and S. Gelly

Towards accurate generative models of video: a new metric & challenges.

arXiv preprint arXiv:1812.01717.

Cited by: §4.1.

Valevski et al. (2025)

D. Valevski, Y. Leviathan, M. Arar, and S. Fruchter

Diffusion models are real-time game engines.

In International Conference on Learning Representations,

Cited by: §5.

Wan et al. (2025)

T. Wan, A. Wang, B. Ai, B. Wen, C. Mao, C. Xie, D. Chen, F. Yu, H. Zhao, J. Yang, et al.

Wan: open and advanced large-scale video generative models.

arXiv preprint arXiv:2503.20314.

Cited by: §A.2,

§1.

Wang et al. (2026a)

H. Wang, Z. Wang, S. Xue, R. Cao, F. Cheng, X. Liang, and R. K. Lee

PAVXploreRL: physical-action-visual world model reinforcement learning with action exploration.

arXiv preprint arXiv:2607.16602.

Cited by: §5.

Wang et al. (2026b)

R. Wang, Q. Liu, Y. Deng, G. Liu, Z. Liu, and K. Jia

Eva: aligning video world models with executable robot actions via inverse dynamics rewards.

arXiv preprint arXiv:2603.17808.

Cited by: §5.

Wang et al. (2026c)

X. Wang, W. Liu, T. Feng, and W. Zhu

Autonomous video generation with counterfactual controllability for self-evolving world models.

arXiv preprint arXiv:2606.24152.

Cited by: §5.

Won et al. (2026)

J. Won, K. Lee, H. Jang, D. Kim, and J. Shin

Dual-stream diffusion for world-model augmented vision-language-action model.

In International Conference on Machine Learning,

Cited by: §4.1.

Wu et al. (2024)

J. Wu, S. Yin, N. Feng, X. He, D. Li, J. Hao, and M. Long

IVideoGPT: interactive videogpts are scalable world models.

In Advances in Neural Information Processing Systems,

Cited by: §4.1,

§5.

Yang et al. (2024)

M. Yang, Y. Du, K. Ghasemipour, J. Tompson, D. Schuurmans, and P. Abbeel

Learning interactive real-world simulators.

In International Conference on Learning Representations,

Cited by: §5.

Yang et al. (2026)

T. Yang, Z. Shen, Z. Mi, Z. Zhang, J. Zhou, J. Ji, J. Dai, J. Chen, B. Chen, and Y. Yang

MiraBench: evaluating action-conditioned reliability in robotic world models.

arXiv preprint arXiv:2605.29360.

Cited by: §1,

§5.

Ye et al. (2025)

Y. Ye, T. He, S. Yang, and J. Bian

Reinforcement learning with inverse rewards for world model post-training.

arXiv preprint arXiv:2509.23958.

Cited by: §5.

Yeom et al. (2026)

J. Yeom, H. Kim, J. Park, S. Jung, J. Lee, and T. Kim

What makes video world model latents action-relevant: prediction over reconstruction.

arXiv preprint arXiv:2606.07687.

Cited by: §5.

Yin et al. (2026)

T. Yin, Z. Mei, Z. Zheng, M. Yamane, D. Wang, J. Sceats, S. M. Bateman, L. Zha, A. Badithela, O. Shorinwa, et al.

Playworld: learning robot world models from autonomous play.

arXiv preprint arXiv:2603.09030.

Cited by: §A.1,

§3.1.

Yu et al. (2026)

Y. Yu, S. Zhang, Y. Sheng, H. Ren, and H. Lin

How should world models be evaluated for embodied decision-making? a decision-making-centric position.

arXiv preprint arXiv:2606.15032.

Cited by: §5.

Zhang et al. (2018)

R. Zhang, P. Isola, A. A. Efros, E. Shechtman, and O. Wang

The unreasonable effectiveness of deep features as a perceptual metric.

In IEEE Conference on Computer Vision and Pattern Recognition,

Cited by: §4.1.

Zhao et al. (2023a)

T. Z. Zhao, V. Kumar, S. Levine, and C. Finn

Learning fine-grained bimanual manipulation with low-cost hardware.

In Robotics: Science and Systems,

Cited by: §A.1.

Zhao et al. (2023b)

W. Zhao, L. Bai, Y. Rao, J. Zhou, and J. Lu

Unipc: a unified predictor-corrector framework for fast sampling of diffusion models.

In Advances in Neural Information Processing Systems,

Cited by: §2.

Zheng et al. (2025)

R. Zheng, J. Wang, S. Reed, J. Bjorck, Y. Fang, F. Hu, J. Jang, K. Kundalia, Z. Lin, L. Magne, et al.

Flare: robot learning with implicit world modeling.

arXiv preprint arXiv:2505.15659.

Cited by: §A.1,

§4.1.

Zhou and Zhang (2026)

T. Y. Zhou and D. Zhang

Learning counterfactual world models for embodied reasoning under partial observability.

arXiv preprint arXiv:2609.05834.

Cited by: §5.

Zhu et al. (2024)

F. Zhu, H. Wu, S. Guo, Y. Liu, C. Cheang, and T. Kong

IRASim: learning interactive real-robot action simulators.

arXiv preprint arXiv:2406.14540.

Cited by: §5.

### S20 · Appendix A AFFECT implementation details

[原文定位](https://arxiv.org/html/2611.25980v1#A1)

This appendix specifies more implementation details on AFFECT. Section A.1

describes how the training corpus is collected. Section A.2 describes the two

video backbones, and Section A.3 fixes the setting and the notation of the loss.

Sections A.4–A.9 give the objective, the feature banks, the

estimator, the per-test scales, the sampler and the training schedule.

### S21 · A.1 Data collection by perturbation play on real robots

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS1)

AFFECT is trained on perturbation play. A policy is run closed-loop on the real robot, and

every command it issues is perturbed by noise drawn from a process we control and log. Neither

demonstrations of the target task nor paired rollouts are needed.

### S22 · Play policy and rollouts.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS1.SSS0.Px1)

The nominal behavior comes from a generalist imitation policy

fine-tuned on a small set of human play teleoperation episodes, in which an operator interacts

freely with a handful of tabletop objects instead of repeating one task. We use GR00T-N1.5 with the

FLARE objective (NVIDIA GEAR, 2025; Zheng et al., 2025) on both robots. At each replanning point the

policy observes the cameras and the proprioceptive state, emits a chunk of absolute joint-position

targets, and the controller executes the first H steps before the policy is queried again. Episodes

are rolled to a fixed step budget and never gated on success. Objects are left where the previous

rollout put them, and a human intervenes only to return objects that leave the workspace, so

coverage grows by drift, in the spirit of autonomous play collection (Yin et al., 2026).

Failed grasps, collisions and knocked-over objects are kept, since they are action-dependent

outcomes the model has to learn.

### S23 · Noising.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS1.SSS0.Px2)

Let \bar{\bm{a}}_{t}\in\mathbb{R}^{D} be the nominal target at step t . We draw a

perturbation \bm{u}_{t}\in\mathbb{R}^{D} and execute

\bm{a}_{t}\;=\;\mathrm{clip}\bigl(\bar{\bm{a}}_{t}+\bm{u}_{t}\bigr),

(6)

where \mathrm{clip} enforces the joint limits and a per-step velocity limit.

Stacking H consecutive steps gives the chunks \bar{\bm{A}}_{t} , \bm{U}_{t} and \bm{A}_{t} of Section 3.1. The noise is injected

after the policy, in the absolute joint-target coordinates the robot is commanded in, so its law is

specified independently of the policy. Within an episode the recipe is as follows.

•

Declared scale. Each episode declares an amplitude \rho drawn from a small ladder

(five rungs on FR3) and a fixed per-dimension shape \bm{c}\in\mathbb{R}^{D} , so that the per-dimension

scale is \bm{\sigma}=\rho\,\bm{c} . The shape is the per-dimension standard deviation of

\bar{\bm{a}}_{t}-\bar{\bm{a}}_{t-1} on the play corpus, normalized to mean one, and is frozen once for the

corpus. It is not re-fitted to the realized noise, since a scale fitted to the same \bm{u}_{t} would

turn the magnitude tests of Section A.5 into constants.

•

Temporal correlation. Per-step white noise averages out within a chunk and only makes

the arm jitter in place. We therefore draw white Gaussian noise for the whole episode, smooth it

along time with a Gaussian filter of width 4 steps, re-standardize each dimension, and multiply

elementwise by \bm{\sigma} .

•

Grippers are not perturbed. The gripper slots of \bm{u}_{t} are zero, because gripper noise produces failure modes that no policy produces.

•

Independent streams. Each episode draws from its own generator, seeded from the arm and episode indices. The \rho=0 arm is the unmodified policy.

### S24 · Logged quantities.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS1.SSS0.Px3)

For every step we log the nominal command \bar{\bm{a}}_{t} , the noise \bm{u}_{t} before clipping, the executed command \bm{a}_{t} , the number of clipped dimensions, the joint state and the position within the chunk.

For every episode we log \rho , \bm{c} , the smoothing width, the seed and one video per camera aligned with \bm{a}_{t} .

The noise is logged before clipping so that it follows the specified noise process.

Clipping is rare at our scales (on FR3, at most 10^{-4} clipped dimensions per step on average).

The scale is declared rather than estimated, because one batch mixes several amplitude rungs and a batch estimate would make the centering data-dependent.

Because the declared parameters are part of \mathcal{H}_{t} , pooling rungs keeps each perturbation feature centered within every rung.

### S25 · The two instantiations.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS1.SSS0.Px4)

FR3 (DROID rig)

ALOHA-2

Robot

Franka Research 3, 7 joints + parallel gripper (Khazatsky et al., 2024)

two 6-DoF arms + two grippers, D=14 (Zhao et al., 2023a; Aldaco et al., 2024)

Perturbed dims

7 arm joints (gripper zero)

12 arm joints (both grippers zero)

Cameras

two exterior + wrist, 256\times 192

high, low, two wrist, 480\times 640

Control rate

10 Hz

25 Hz

### S26 · A.2 Action-conditioned rectified-flow backbones

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS2)

We train AFFECT on two backbones that differ in almost every architectural respect.

Both are conditional video generators post-trained from released weights, and both consume the same windows through the same loader.

### S27 · Window and latent.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS2.SSS0.Px1)

A training example is a window of H+1 consecutive frames \bm{o}_{t:t+H} from one camera and the H executed commands \bm{A}_{t}=(\bm{a}_{t},\dots,\bm{a}_{t+H-1}) between them ( H=12 at 10 Hz on FR3, so a window is 1.2 s).

A frozen causal video tokenizer \mathrm{Enc} with temporal compression 4 maps the window to a latent \bm{Z}=\mathrm{Enc}(\bm{o}_{t:t+H})\in\mathbb{R}^{C\times(1+H/4)\times h\times w} with latent frames \bm{z}_{0},\dots,\bm{z}_{H/4} indexed by m .

For H=12 this gives four latent frames, the first of which encodes the current frame.

All video features in Section A.5 are functions of this latent, and \bm{O}_{t} and \hat{\bm{O}}_{t} there denote the recorded and generated latents \bm{Z} , including the conditioning frame \bm{z}_{0} .

### S28 · Action input.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS2.SSS0.Px2)

The loader applies a fixed operator \Delta to the executed commands and passes \Delta(\bm{A}_{t})\in\mathbb{R}^{H\times D} to the model.

The operator expresses each four-step chunk relative to the step before the chunk and standardizes each dimension by a corpus-level statistic.

The two backbones then ingest the chunk differently.

DreamDojo (Cosmos-Predict2, 2B)

Cosmos3-Edge (4B)

Architecture

video DiT, flow matching (Gao et al., 2026; Ali et al., 2025)

omnimodal mixture-of-transformers with a frozen reasoning tower and a trained generation tower

(Agarwal et al., 2026)

Latent for 480\times 640

16\times 4\times 60\times 80

48\times 4\times 30\times 40

(Wan2.2 VAE, Wan et al., 2025)

Frame conditioning

frame replacement, in which the first one or two latent frames are overwritten

with the ground truth at every denoising step and excluded from the loss

causal sequence with the

first latent frame clean and later frames generated autoregressively over the latent frames

Action conditioning

the whole chunk \Delta(\bm{A}_{t}) is written into a fixed slot of a

384 -wide vector and passed through two MLPs whose outputs are added to the timestep

embedding

the actions driving the transition \bm{z}_{m}\to\bm{z}_{m+1} are projected by an

embodiment-indexed linear map and interleaved as clean tokens before the frame they drive

Text

empty caption

one fixed sentence per embodiment

Warm start

DreamDojo GR-1 post-train

released Cosmos3-Edge

Trainable

all

generation tower and action I/O (reasoner frozen)

### S29 · Objective and sampler.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS2.SSS0.Px3)

Both are rectified-flow models (Liu et al., 2022; Lipman et al., 2023). With \bm{\varepsilon}\sim\mathcal{N}(\bm{0},\bm{I}) and a noise level \tau\in[0,1] , the

network sees \bm{O}_{t}^{\tau}=(1-\tau)\bm{O}_{t}+\tau\bm{\varepsilon} and regresses the velocity

\mathcal{L}_{\mathrm{flow}}\;=\;\mathbb{E}_{(\bm{o}_{t},\bm{A}_{t},\bm{O}_{t})\sim\mathcal{D},\,\tau,\,\bm{\varepsilon}}\,\bigl\|v_{\theta}(\bm{O}_{t}^{\tau},\tau;\,\bm{o}_{t},\bm{A}_{t})-(\bm{\varepsilon}-\bm{O}_{t})\bigr\|_{2}^{2},

(7)

where \bm{o}_{t} contains the conditioning observations and text, and \bm{A}_{t} is the executed command sequence, passed to the model as \Delta(\bm{A}_{t}) .

Training draws the noise level from a time-shifted schedule with shift \kappa=5 , and generation integrates the same probability-flow ODE with an Euler scheme on that schedule.

The two implementations of AFFECT share all settings except the pooling grid of the full-random features (Section A.5), and each baseline differs from its AFFECT counterpart only in the loss.

### S30 · Training details.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS2.SSS0.Px4)

For the play policy that was used in the FR3 and ALOHA-2 settings, we trained VLA models (GR00T-N1.5, FLARE, \pi_{0} ) using 56k frames of play teleoperation data, which is around 100 mins of data. The VLA models were trained on 2 A100 GPUs with a batch-size of 32 over 40k iterations.

For the world model training, we utilized around 10 hours of perturbed play data for UR5e, while we utilized 5 hours of data for the FR3 and ALOHA-2 settings. Each episode within perturbation play is varied, as human intervention only occurred when the setting was disturbed enough that the play policy was not able to return to a stable setting. This meant an average rollout length of 10 minutes for each episode in the perturbed play dataset.

### S31 · A.3 Setting and notation

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS3)

AFFECT adds one auxiliary training term and changes nothing else.

The architecture, the model’s inputs, the deployed sampler and the conditioning data all stay the same, so a trained model is evaluated exactly like its baseline.

The table below collects the quantities that the loss uses, grouped by where they come from.

Symbol

Name

Description

Data and perturbation

t , H , D

indices and sizes

Window start timestep, window length in steps, and action dimension.

k , \ell

indices

Step within a window and action dimension.

\bm{o}_{t}

context

The conditioning frames available to the model at the start of the window.

\bm{a}_{t}\in\mathbb{R}^{D}

command

The executed command at step t .

\bm{A}_{t}\in\mathbb{R}^{H\times D}

action

The executed command sequence (\bm{a}_{t},\dots,\bm{a}_{t+H-1}) , passed to the model as \Delta(\bm{A}_{t}) .

\bar{\bm{A}}_{t}\in\mathbb{R}^{H\times D}

nominal action

The play policy’s commands for this window, before noise.

\bm{U}_{t}\in\mathbb{R}^{H\times D}

perturbation

The noise (\bm{u}_{t},\dots,\bm{u}_{t+H-1}) assigned to the commands in this window,

logged before clipping.

\rho , \bm{c}

noise law

Episode amplitude and fixed per-dimension shape.

\bm{\sigma}=\rho\,\bm{c}\in\mathbb{R}^{D}

noise scale

The declared per-dimension noise scale of the episode.

\bm{O}_{t}

recorded future

The recorded video for this window, encoded to the model’s latent.

\mathcal{D}

dataset

The trajectory dataset.

\mathcal{H}_{t}

pre-window info

Everything fixed before the window, namely \bm{o}_{t} and the declared parameters of the noise law.

World model

W_{\theta} , v_{\theta}

world model

The conditional distribution W_{\theta}(\cdot\mid\bm{o}_{t},\bm{A}_{t}) and its velocity network.

\tau , \bm{\varepsilon}

flow variables

Flow timestep in [0,1] and Gaussian noise \bm{\varepsilon}\sim\mathcal{N}(\bm{0},\bm{I}) .

\hat{\bm{O}}_{t}

generated future

A future generated from fresh noise under the same \bm{o}_{t} and

\bm{A}_{t} .

Loss

\psi , \phi

encoders

Frozen perturbation and video feature encoders, with K_{\psi} and K_{\phi} outputs.

\bm{g}_{t}\in\mathbb{R}^{K_{\psi}}

centered features

Centered perturbation features \psi(\bm{U}_{t})-\mathbb{E}[\psi(\bm{U}_{t})\mid\mathcal{H}_{t}] .

b\in\mathcal{B}

test

One pair of a perturbation feature g_{b} and a video feature f_{b} , the pair (i,j) of the main text.

s_{b}

scale

The fixed positive scale of test b .

d_{b}

discrepancy

The per-window contribution of test b to the loss (Eq. 9).

(n) , N_{B}

data units

Index and number of the independent data units (episodes) in a batch.

\lambda

weight

Weight of \mathcal{L}_{\mathrm{AFFECT}} in the total loss.

Two aspects of this setting deserve a comment.

The first is that the perturbation \bm{U}_{t} is never a model input.

The model receives the executed command, as it would at deployment, and \bm{U}_{t} is used only to build the loss.

Each example therefore carries, in addition to its frames and commands, the logged perturbation and the declared per-dimension scale \bm{\sigma} of its episode.

No paired counterfactual futures are required, because the objective aggregates evidence across windows instead of differencing two futures from one state.

The second aspect is the relation between the auxiliary loss and the flow loss.

The flow loss is minimized by a model that reproduces the data distribution p(\bm{O}_{t}\mid\bm{o}_{t},\bm{A}_{t}) , and ideally this same model would also attain zero AFFECT loss.

It does so whenever \bm{o}_{t} and \bm{A}_{t} carry all the information about the outcome that \bm{U}_{t} and \mathcal{H}_{t} carry, that is, whenever

\bm{O}_{t}\;\perp\!\!\!\perp\;(\bm{U}_{t},\mathcal{H}_{t})\;\mid\;(\bm{o}_{t},\bm{A}_{t}).

(8)

To see why, write m_{f}(\bm{o}_{t},\bm{A}_{t})=\mathbb{E}[f(\bm{O}_{t})\mid\bm{o}_{t},\bm{A}_{t}] for the mean of a video feature f given the model’s inputs, and let g be any perturbation feature.

Under equation 8, conditioning on (\bm{U}_{t},\mathcal{H}_{t},\bm{A}_{t}) gives \mathbb{E}[g\,f(\bm{O}_{t})]=\mathbb{E}[g\,m_{f}(\bm{o}_{t},\bm{A}_{t})] .

A future generated from the data distribution depends on the window only through \bm{o}_{t} and \bm{A}_{t} , so \mathbb{E}[g\,f(\hat{\bm{O}}_{t})] equals the same quantity, and the two sides of every test agree.

In our data the condition holds only approximately.

The play policy observes all cameras and the proprioceptive state, while the world model is conditioned on its own frames.

Given \bm{o}_{t} and \bm{A}_{t} , the perturbation still reveals the nominal command, and the nominal command reflects parts of the scene that the world model’s context does not show.

The auxiliary loss can therefore shift the optimum away from that of the flow loss.

### S32 · A.4 The objective

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS4)

The loss of Section 3.2 is a sum over pairs of one perturbation feature and one video feature.

We call each such pair a test.

A test consists of a centered scalar perturbation feature g and a fixed scalar video feature f , and it checks whether the action effect \mathbb{E}[g\,f(\cdot)] of Section 3.2 is the same for recorded and generated futures.

The main text indexes the tests by a pair (i,j) .

In the appendix a single index b\in\mathcal{B} with |\mathcal{B}|=K_{\psi}K_{\phi} is more convenient, and the two notations correspond as follows.

Quantity

Main text

Appendix

Centered perturbation feature

g_{t,i}

g_{b} , or g_{b}(\bm{U}_{t};\mathcal{H}_{t}) when the arguments matter

Video feature

\phi_{j}

f_{b}

Scale

s_{ij}

s_{b}

For a single window, the discrepancy d_{b} of test b is the perturbation feature multiplied by the gap between the recorded and the generated video feature, divided by the scale.

The objective squares the expectation of each discrepancy and sums over tests,

d_{b}\;=\;\frac{g_{b}(\bm{U}_{t})}{s_{b}}\,\bigl[f_{b}(\bm{O}_{t})-f_{b}(\hat{\bm{O}}_{t})\bigr],\qquad\mathcal{L}_{\mathrm{AFFECT}}\;=\;\sum_{b\in\mathcal{B}}\bigl(\mathbb{E}[d_{b}]\bigr)^{2},\qquad\mathcal{L}\;=\;\mathcal{L}_{\mathrm{flow}}+\lambda\,\mathcal{L}_{\mathrm{AFFECT}}.

(9)

The expectation runs over training windows and, for the generated future, over the model’s sampling noise.

This is Eq. 3 of the main text in the single-index notation.

Two properties motivate this form.

First, the loss measures what the action changed rather than what the scene looked like.

Because g_{b} has zero conditional mean given the pre-window information, any additive part of f_{b} that is fixed before the window contributes nothing to \mathbb{E}[d_{b}] (Proposition 1 in Appendix B.3.1).

Second, the optimum is the observed action effect, not an extreme.

The expectation \mathbb{E}[d_{b}] is the recorded action effect minus the generated one.

For a nonzero recorded effect, an attenuated and an exaggerated generated effect therefore produce discrepancies of opposite sign, and the square increases the loss on both sides.

Objectives that reward action recoverability or the separation of futures under different actions lack this property, since a larger response always helps them.

Appendix B.2 works through both properties in a linear example.

Finally, stacking the tests into one feature map with entries \Phi_{b}=g_{b}f_{b}/s_{b} shows that the loss is the squared finite-feature MMD of Section 3.3 (Proposition 2 in Appendix B.3.2).

### S33 · A.5 The feature banks

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS5)

The tests are all pairs of one output of the perturbation encoder \psi and one output of the video encoder \phi of Section 3.2, so the bank is the full product \{g\}\times\{f\} .

Each encoder applies an elementwise nonlinearity \eta followed by a fixed matrix \bm{M} , chosen to compute the statistics below.

Nothing in either encoder is learned, and the whole bank is reproduced from two integer seeds.

### S34 · Perturbation features g .

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS5.SSS0.Px1)

Let u_{t+k,\ell} be the noise at step k\in\{0,\dots,H-1\} of the window in dimension \ell , and \sigma_{\ell} the declared scale of that dimension.

For each perturbed dimension we use a signed and a magnitude feature,

g^{\mathrm{sgn}}_{\ell}\;=\;\frac{1}{\sigma_{\ell}\sqrt{H}}\sum_{k=0}^{H-1}u_{t+k,\ell},\qquad g^{\mathrm{mag}}_{\ell}\;=\;\frac{1}{\sigma_{\ell}^{2}\sqrt{2H}}\Bigl(\sum_{k=0}^{H-1}u_{t+k,\ell}^{2}-H\sigma_{\ell}^{2}\Bigr).

(10)

The signed feature is the summed noise over the window.

It is positive when the commands in dimension \ell were pushed up on balance and negative when they were pushed down.

The magnitude feature is the summed squared noise minus its expected value H\sigma_{\ell}^{2} .

It is positive when the window was perturbed more strongly than is typical for its episode and negative when it was perturbed less, whatever the direction.

Both features are already centered in the sense of Eq. 2.

The signed sum has zero mean because the noise does, and H\sigma_{\ell}^{2} is exactly the conditional expectation that the centering subtracts, which is available in closed form from the declared scale.

In addition to the per-dimension features, we use their counterparts pooled over all perturbed dimensions,

g^{\mathrm{sgn}}\;=\;\frac{1}{\sqrt{HD_{u}}}\sum_{k,\ell}\frac{u_{t+k,\ell}}{\sigma_{\ell}},\qquad g^{\mathrm{mag}}\;=\;\frac{1}{\sqrt{2HD_{u}}}\Bigl(\sum_{k,\ell}\frac{u_{t+k,\ell}^{2}}{\sigma_{\ell}^{2}}-HD_{u}\Bigr),

(11)

where the sums run over the D_{u}\leq D perturbed dimensions ( D_{u}=7 on FR3 and 12 on ALOHA-2).

The signed features measure the directional response, and the magnitude features measure effects that depend on how large the perturbation was, which a signed feature cannot see (Appendix B.2 gives an example).

Dividing by \sigma_{\ell} makes the features comparable across dimensions and amplitudes.

The constants \sqrt{H} , \sqrt{2H} and their pooled versions are the standard deviations that the respective sums would have under white Gaussian noise of unit scale.

They only set a convenient order of magnitude, since every test is rescaled again by s_{b} (Appendix A.7).

Because \sigma_{\ell}=0 in the unperturbed episodes with \rho=0 , the features are undefined there, and the windows of these episodes do not enter the normalized tests.

### S35 · Video features f .

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS5.SSS0.Px2)

The video features are fixed reductions of the model’s own latent, of shape (channels \times time \times height \times width), and are applied identically to the recorded and generated futures.

All families except the energy summarize how the latent changes over the window.

The last column gives the number of features per family on FR3.

Family

Definition

Count

channel

For the first four channels, the change in the spatial mean from the first latent frame to

the last, and to the second.

8

projection

The same two differences, and the squared end difference, along 8 fixed unit-norm

random directions in the channel axis.

24

flow

Mean, max, path length, late-window mean and spatial spread of the absolute temporal

difference of the latent.

5

energy

Mean squared latent value over the whole window.

1

full-random

The latent is average-pooled to a fixed grid ( 12\times 16 on DreamDojo, 15\times 20 on

Cosmos3), the first-to-last difference is flattened and projected onto 8 fixed unit-norm random

directions. Both the signed projection and its square are used.

16

The signed differences and projections are linear in the latent, while the squared projections, the flow statistics and the energy are not.

This distinction matters below, both for the conditioning frames and for the choice of sampler (Appendix A.8).

### S36 · Bank size.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS5.SSS0.Px3)

On FR3 there are 16 perturbation features ( 7 signed and 7 magnitude over the arm joints, plus the two pooled) and 54 video features ( 8 channel, 24 projection, 5 flow, 1 energy and 16 full-random), for 16\times 54=864 tests.

The UR5e configuration has 192 tests.

### S37 · Conditioning frames.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS5.SSS0.Px4)

Under DreamDojo’s frame-replacement conditioning, the generated conditioning frames equal the recorded latent exactly, so their contributions cancel in the difference f_{b}(\bm{O}_{t})-f_{b}(\hat{\bm{O}}_{t}) for the linear video features.

### S38 · A.6 The estimator

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS6)

The objective squares an expectation, and during training this expectation has to be estimated from a minibatch.

Throughout this subsection we fix one test and drop the index b .

The obvious estimate squares the minibatch mean of d , but this estimate is biased.

For N_{B} independent discrepancies d^{(1)},\dots,d^{(N_{B})} ,

\mathbb{E}\Biggl[\Bigl(\frac{1}{N_{B}}\sum_{n=1}^{N_{B}}d^{(n)}\Bigr)^{2}\Biggr]\;=\;\bigl(\mathbb{E}[d]\bigr)^{2}+\frac{\operatorname{Var}(d)}{N_{B}}.

(12)

The extra term is harmful rather than merely inexact.

The discrepancy contains the generated feature f(\hat{\bm{O}}_{t}) , so part of \operatorname{Var}(d) is the variability of the generated futures, and the model can lower this part by generating less diverse futures.

Minimizing the squared batch mean therefore pushes toward mode collapse, and the push is strongest for small N_{B} .

We instead average the products of distinct units,

\widehat{\bigl(\mathbb{E}[d]\bigr)^{2}}\;=\;\frac{1}{N_{B}(N_{B}-1)}\sum_{n\neq m}d^{(n)}d^{(m)}\;=\;\frac{\bigl(\sum_{n=1}^{N_{B}}d^{(n)}\bigr)^{2}-\sum_{n=1}^{N_{B}}\bigl(d^{(n)}\bigr)^{2}}{N_{B}(N_{B}-1)}.

(13)

Each product of two different units has expectation \mathbb{E}[d^{(n)}]\,\mathbb{E}[d^{(m)}]=(\mathbb{E}[d])^{2} by independence, so this U-statistic is unbiased.

The second form shows that it only needs the sum and the sum of squares of the batch.

Leaving out the diagonal products (d^{(n)})^{2} is what removes the variance penalty, although it does not by itself guarantee sample diversity.

A single minibatch estimate can also be negative, even though the quantity it estimates is not.

Summed over tests, equation 13 is the unbiased squared-MMD estimator of Gretton et al. (2012) for the feature map \Phi , in its paired form where each recorded future is paired with the future generated for the same window.

Unbiasedness relies on the independence of the d^{(n)} , so the index n has to run over independent data units rather than over the rows of the batch.

Windows from one episode are dependent, and in our paired corpora the amplitude rungs of one family share a noise seed.

If two dependent rows were treated as separate units, their product would have expectation (\mathbb{E}[d])^{2} plus their covariance, and the estimator would be biased again.

The estimator therefore sums d within an independent unit of data, which is a single rollout episode in our case, before applying equation 13.

### S39 · A.7 Per-test scales

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS7)

Each test is divided by a constant s_{b} , the standard deviation of the product g_{b}\,f_{b}(\bm{O}_{t}) over recorded windows.

Without this division the tests would enter the sum with very different magnitudes, and those with large raw values would dominate the loss.

The constant s_{b} is the scale of the test under the recorded data alone, so it can be computed before any model is trained.

We compute it with a pass of the ordinary training loop at \lambda=0 , so the scales see exactly the windows, window length and weighting used in training, and we freeze them before AFFECT training.

The scales are frozen for a reason.

A scale recomputed in every batch would depend on the same windows as the discrepancies it divides, which would change the estimator of Appendix A.6 and its expectation.

Fixed scales, in contrast, change the relative weight of the tests but not the set of models with zero loss, since \mathbb{E}[d_{b}]=0 does not depend on the value of a positive constant s_{b} .

The video features are fixed for a similar reason.

If they were optimized jointly with the generator, the choice f_{b}\equiv 0 would make the loss zero for any generator.

Finally, tests with zero spread on the recorded data are dropped rather than floored.

### S40 · A.8 A differentiable sampler for \hat{\bm{O}}_{t}

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS8)

The loss needs a generated future \hat{\bm{O}}_{t} with two properties.

It must be a sample generated from fresh noise, and the gradient must reach the network through generation.

We obtain both with an Euler discretization of the probability-flow ODE the model is trained on.

With time shift \kappa and S steps, the sampler visits the noise levels

\tau^{\prime}_{k}=\frac{\kappa\,\tau_{k}}{1+(\kappa-1)\tau_{k}},\qquad\tau_{k}=1-\tfrac{k}{S},\quad k=0,\dots,S,

(14)

which decrease from \tau^{\prime}_{0}=1 (pure noise) to \tau^{\prime}_{S}=0 (clean latent).

Starting from \hat{\bm{O}}_{t}^{\tau^{\prime}_{0}}\sim\mathcal{N}(\bm{0},\bm{I}) , each step follows the predicted velocity to the next noise level,

\hat{\bm{O}}_{t}^{\tau^{\prime}_{k+1}}\;=\;\hat{\bm{O}}_{t}^{\tau^{\prime}_{k}}+(\tau^{\prime}_{k+1}-\tau^{\prime}_{k})\,v_{\theta}\bigl(\hat{\bm{O}}_{t}^{\tau^{\prime}_{k}},\tau^{\prime}_{k};\,\bm{o}_{t},\bm{A}_{t}\bigr),\qquad k=0,\dots,S-1,

(15)

and the last iterate is the generated future, \hat{\bm{O}}_{t}=\hat{\bm{O}}_{t}^{\tau^{\prime}_{S}} .

We use S=2 and \kappa=5 , matching the training schedule and the deployed sampler, so the sampler visits the noise levels 1 , 5/6 and 0 .

We checkpoint the gradient of each network call.

The recorded future is detached, so the gradient of the term flows only through the generated side.

Two cheaper ways of obtaining a generated future are tempting, but neither is a valid substitute.

The first reuses the forward pass of the flow loss and takes the denoiser’s clean prediction from the training-noised latent \bm{O}_{t}^{\tau} .

This latent is built from the recorded \bm{O}_{t} , so the discrepancy vanishes as \tau\to 0 whether or not the action is used.

The second takes a single Euler step from pure noise.

At \tau=1 the input carries no information about \bm{O}_{t} , so the velocity that minimizes equation 7 there is \bm{\varepsilon}-\mathbb{E}[\bm{O}_{t}\mid\bm{o}_{t},\bm{A}_{t}] , and a full step from \bm{\varepsilon} returns the conditional mean \mathbb{E}[\bm{O}_{t}\mid\bm{o}_{t},\bm{A}_{t}] at the population optimum.

This output is the same for every noise draw, so it is an average future rather than a sample, and it has no sampling variance.

The linear video features cannot tell the difference, but the squared ones can.

For a scalar projection y of the latent, \mathbb{E}[y^{2}\mid\bm{o}_{t},\bm{A}_{t}]=(\mathbb{E}[y\mid\bm{o}_{t},\bm{A}_{t}])^{2}+\operatorname{Var}(y\mid\bm{o}_{t},\bm{A}_{t}) , and the one-step prediction reproduces only the first term.

It would therefore match mean effects rather than distributions.

### S41 · A.9 Integration into training

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS9)

Putting the pieces together, one application of the term proceeds as follows.

1.

Take the 4 examples of the micro-batch, each with its logged perturbation \bm{U}_{t} and declared scale \bm{\sigma} .

2.

Generate \hat{\bm{O}}_{t} for each example with the sampler of Appendix A.8, from fresh noise and conditioned on \bm{o}_{t} and \bm{A}_{t} only.

3.

Compute the perturbation features from \bm{U}_{t} and the video features of both the recorded and the generated future (Appendix A.5).

4.

Form the discrepancy d_{b} of every test with the frozen scales (Appendix A.7), and sum the discrepancies within each episode.

5.

Apply the unbiased estimator of equation 13 to each test and sum over tests (Appendix A.6).

6.

Add \lambda times this sum to the flow loss, which is unchanged.

The term is applied every 8 iterations, because each application costs S extra forward passes.

### S42 · Proposal generation.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS10.SSS0.Px1)

Following the proposal-selection scheme of DreamDojo (Gao et al., 2026), we use five checkpoints from one policy training run to provide diverse action proposals.

On UR5e, these are goal-conditioned, state-based GCIQL policies trained on a play dataset of OGBench (Park et al., 2025).

For each candidate, the world model predicts 24 future frames; the highest-scoring chunk is executed open-loop, and selection repeats from the next observation.

### S43 · Success estimator.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS10.SSS0.Px2)

DreamDojo uses a head on frozen DINOv2 features to regress the number of steps to the next subtask boundary.

We retain the architecture but predict task-success probability, removing the need for subtask annotations.

Frames are encoded by frozen DINOv2-base (Oquab et al., 2023).

Each frame contributes 13 tokens: the CLS token and the latent patch grid average-pooled to 3\times 4 .

A clip contains four frames sampled every second frame from the 10 Hz feature stream.

Features are projected to 256 dimensions with token and time embeddings, and a learned task embedding is added to a summary token.

A two-layer transformer maps each clip to a success logit.

The chunk score is the mean clip success probability over the 25 -frame sequence comprising the current frame and 24 predicted frames.

### S44 · Comparisons.

[原文定位](https://arxiv.org/html/2611.25980v1#A1.SS10.SSS0.Px3)

DreamDojo and DreamDojo + AFFECT share the proposal ensemble and success estimator, so the comparison changes only the world model used to imagine candidate futures.

Uniform selects one proposal uniformly at random and serves as the ensemble reference without world-model selection.

The results are consistent with imagined futures providing a more useful distinction among candidate actions when trained with action-effect matching.

### S45 · Appendix B Rationale for action-effect matching

[原文定位](https://arxiv.org/html/2611.25980v1#A2)

This appendix explains why AFFECT multiplies centered perturbation features by video features, and what the resulting loss does and does not constrain.

It moves from intuition to formal statements.

Appendix B.1 shows that each product measures a covariance between the perturbation and the future.

Appendix B.2 works through a simple response model to show what matching these covariances enforces.

Appendix B.3 then states the formal results with their assumptions, together with an example showing why products are needed.

One caveat applies throughout.

AFFECT only constrains responses that the chosen features can detect, not every physically relevant response.

### S46 · B.1 Each product measures a covariance

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS1)

We use the notation of Section 3 and Appendix A.3.

Recall that the conditioning set \mathcal{H}_{t} collects everything fixed before the window, namely the context frames \bm{o}_{t} and the parameters of the perturbation law, such as the declared noise scale.

It does not contain the perturbation \bm{U}_{t} , the executed action \bm{A}_{t} , or the future.

Consider a single test, made of a scalar perturbation feature g=g(\bm{U}_{t};\mathcal{H}_{t}) , centered so that \mathbb{E}[g\mid\mathcal{H}_{t}]=0 , and a fixed scalar video feature f .

By the definition of the conditional covariance,

\operatorname{Cov}(g,f(\bm{O}_{t})\mid\mathcal{H}_{t})=\mathbb{E}[g\,f(\bm{O}_{t})\mid\mathcal{H}_{t}]-\underbrace{\mathbb{E}[g\mid\mathcal{H}_{t}]}_{=\,0}\,\mathbb{E}[f(\bm{O}_{t})\mid\mathcal{H}_{t}]=\mathbb{E}[g\,f(\bm{O}_{t})\mid\mathcal{H}_{t}],

(16)

so the expected product of a centered feature with a video feature is their covariance within a context.

The same identity holds for the generated future.

Subtracting the two and averaging over contexts gives

\mathbb{E}\!\left[g\{f(\bm{O}_{t})-f(\hat{\bm{O}}_{t})\}\right]=\mathbb{E}\!\left[\operatorname{Cov}(g,f(\bm{O}_{t})\mid\mathcal{H}_{t})-\operatorname{Cov}(g,f(\hat{\bm{O}}_{t})\mid\mathcal{H}_{t})\right].

(17)

The left side is the quantity that the loss squares, up to the scale s_{b} .

In words, each test asks whether the video feature moves with the perturbation equally strongly in recorded and generated futures, comparing within a context and then averaging over contexts.

Two consequences follow, one a strength and one a limitation.

First, any error that depends only on the context cancels.

A quantity that is fixed by the context has zero covariance with the centered perturbation feature, so it contributes to neither side of equation 17.

For example, if the model renders every window of some scene slightly too dark, that offset does not enter the test (Proposition 1 in Appendix B.3.1).

Second, the test is only as informative as its features.

A video feature that mostly tracks the arm will mostly supervise arm motion rather than object motion, and a response that no feature in the bank detects is not constrained at all.

The covariances are also estimated from finitely many windows, so finite-sample noise remains.

### S47 · B.2 A worked example with linear responses

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS2)

To see what the loss enforces, we take the simplest setting in which a response to the perturbation can be written down.

Let the perturbation be a scalar u_{t}\in\mathbb{R} with \mathbb{E}[u_{t}\mid\mathcal{H}_{t}]=0 and \mathbb{E}[u_{t}^{2}\mid\mathcal{H}_{t}]=\sigma^{2}>0 , and suppose the recorded and generated features respond linearly to it,

\displaystyle f(\bm{O}_{t})

\displaystyle=\alpha(\mathcal{H}_{t})+\beta u_{t}+\xi,

\displaystyle\mathbb{E}[u_{t}\xi\mid\mathcal{H}_{t}]

\displaystyle=0,

(18)

\displaystyle f(\hat{\bm{O}}_{t})

\displaystyle=\hat{\alpha}(\mathcal{H}_{t})+\hat{\beta}u_{t}+\hat{\xi},

\displaystyle\mathbb{E}[u_{t}\hat{\xi}\mid\mathcal{H}_{t}]

\displaystyle=0.

(19)

Here \alpha and \hat{\alpha} absorb everything the context determines, the response coefficients \beta and \hat{\beta} say how far the feature moves per unit of perturbation, and the noise terms \xi and \hat{\xi} are uncorrelated with the perturbation.

A model that responds to actions as the real scene does has \hat{\beta}=\beta .

### S48 · The signed test.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS2.SSS0.Px1)

Take the signed test g=u_{t} , and assume for now that \beta , \hat{\beta} and \sigma^{2} are constants.

Substituting the two responses and taking the expectation within a context gives three terms,

\mathbb{E}[u_{t}\{f(\bm{O}_{t})-f(\hat{\bm{O}}_{t})\}\mid\mathcal{H}_{t}]=(\alpha-\hat{\alpha})\underbrace{\mathbb{E}[u_{t}\mid\mathcal{H}_{t}]}_{=\,0}+(\beta-\hat{\beta})\underbrace{\mathbb{E}[u_{t}^{2}\mid\mathcal{H}_{t}]}_{=\,\sigma^{2}}+\underbrace{\mathbb{E}[u_{t}(\xi-\hat{\xi})\mid\mathcal{H}_{t}]}_{=\,0}.

(20)

The context terms drop out because u_{t} is centered, and the noise terms drop out because they are uncorrelated with u_{t} .

Only the gap between the two response coefficients remains, so that

\mathbb{E}[u_{t}\{f(\bm{O}_{t})-f(\hat{\bm{O}}_{t})\}]=\sigma^{2}(\beta-\hat{\beta}),\qquad\left(\mathbb{E}[u_{t}\{f(\bm{O}_{t})-f(\hat{\bm{O}}_{t})\}]\right)^{2}=\sigma^{4}(\beta-\hat{\beta})^{2}.

(21)

The squared term, which is this test’s contribution to \mathcal{L}_{\mathrm{AFFECT}} up to its scale, is zero exactly when \hat{\beta}=\beta .

When \beta\neq 0 , the three typical failures are all penalized.

A model that ignores the action ( \hat{\beta}=0 ) and a model that doubles the response ( \hat{\beta}=2\beta ) both incur \sigma^{4}\beta^{2} , and a model that responds in the wrong direction ( \hat{\beta}=-\beta ) incurs four times as much.

In each case the penalty is proportional to the squared distance of \hat{\beta} from \beta .

The target is the recorded response itself, not a larger one.

Objectives that reward separating futures under different actions behave differently, since a stronger response always helps them.

### S49 · Context-dependent responses.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS2.SSS0.Px2)

The constant coefficients were a simplification.

If the coefficients and the perturbation variance depend on the context, the same calculation gives the discrepancy \mathbb{E}[\sigma^{2}(\mathcal{H}_{t})\{\beta(\mathcal{H}_{t})-\hat{\beta}(\mathcal{H}_{t})\}] .

The average over contexts is taken before squaring, so a model that overreacts in some contexts and underreacts in others can partly cancel.

The loss therefore constrains the variance-weighted average response error, not the error in every context separately.

### S50 · Nonlinear responses and the magnitude test.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS2.SSS0.Px3)

The linear model illustrates what the statistic measures, and it is not an assumption about real dynamics.

To look one step beyond it, suppose the perturbation is symmetric about zero given \mathcal{H}_{t} , and add a quadratic term to each of the two responses,

\displaystyle f(\bm{O}_{t})

\displaystyle=\alpha(\mathcal{H}_{t})+\beta u_{t}+\gamma\,(u_{t}^{2}-\sigma^{2})+\xi,

(22)

\displaystyle f(\hat{\bm{O}}_{t})

\displaystyle=\hat{\alpha}(\mathcal{H}_{t})+\hat{\beta}u_{t}+\hat{\gamma}\,(u_{t}^{2}-\sigma^{2})+\hat{\xi},

(23)

with constant \gamma and \hat{\gamma} , and with noise that is uncorrelated with both u_{t} and u_{t}^{2}-\sigma^{2} .

The new coefficients describe an even response, one that depends on how large the perturbation is but not on its direction.

Symmetry makes all odd moments of u_{t} vanish, and this separates the signed test g=u_{t} from the magnitude test g=u_{t}^{2}-\sigma^{2} ,

\displaystyle\mathbb{E}[u_{t}\{f(\bm{O}_{t})-f(\hat{\bm{O}}_{t})\}]

\displaystyle=\sigma^{2}(\beta-\hat{\beta})

\displaystyle\text{(signed test)},

(24)

\displaystyle\mathbb{E}[(u_{t}^{2}-\sigma^{2})\{f(\bm{O}_{t})-f(\hat{\bm{O}}_{t})\}]

\displaystyle=(\gamma-\hat{\gamma})\,\mathbb{E}[\operatorname{Var}(u_{t}^{2}\mid\mathcal{H}_{t})]

\displaystyle\text{(magnitude test)}.

(25)

The signed test ignores the quadratic terms, since \mathbb{E}[u_{t}(u_{t}^{2}-\sigma^{2})\mid\mathcal{H}_{t}]=\mathbb{E}[u_{t}^{3}\mid\mathcal{H}_{t}]-\sigma^{2}\,\mathbb{E}[u_{t}\mid\mathcal{H}_{t}]=0 .

The same moment appears when the magnitude test multiplies the linear terms, so the magnitude test ignores those and retains only \mathbb{E}[(u_{t}^{2}-\sigma^{2})^{2}\mid\mathcal{H}_{t}]=\operatorname{Var}(u_{t}^{2}\mid\mathcal{H}_{t}) .

The two tests thus measure different parts of the response.

A purely even response, such as an object that is knocked over by a deviation in either direction, is invisible to the signed test, which is why the bank also contains magnitude features (Appendix A.5).

### S51 · B.3 Formal results

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3)

This subsection states the results behind the discussion above, together with their assumptions.

Proposition 1 makes precise the claim that centering removes context-only terms.

Proposition 2 shows that the loss is a squared MMD and that it bounds every linear combination of the tests.

Both results concern the population objective, meaning expectations rather than minibatch estimates, and say nothing about whether neural-network training reaches its minimum.

We make the following standing assumptions.

•

The feature maps and the positive scales s_{b} are fixed.

Since the scales are estimated from recorded windows before AFFECT training, the results strictly hold conditional on those estimates, or exactly if the scales come from a separate calibration set.

•

All displayed expectations are finite, and every feature is square-integrable wherever we use a variance or an L^{2} projection.

The conditioning set \mathcal{H}_{t} is as defined in Appendix B.1.

Following Appendix A.4, we index tests by b\in\mathcal{B} with |\mathcal{B}|=K_{\psi}K_{\phi} , where each b corresponds to one pair (i,j) of the main text and consists of a centered perturbation feature g_{b} and a video feature f_{b} .

### S52 · B.3.1 Centering removes context-only terms

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS1)

Section 3.3 claims that centering the perturbation features makes static appearance drop out of the loss.

Proposition 1 makes this precise.

It shows that a centered feature is uncorrelated with everything the context determines, and that centering removes exactly the part of a feature that the context can predict.

### S53 · Proposition 1 (centering removes context-only components).

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS1.Px1)

Let w=w(\bm{U}_{t};\mathcal{H}_{t}) be a square-integrable perturbation feature and let g=w-\mathbb{E}[w\mid\mathcal{H}_{t}] be its centered version.

(i)

The centered feature is orthogonal in L^{2} to every square-integrable function of the context, that is, \mathbb{E}[g\,\alpha(\mathcal{H}_{t})]=0 for every such function \alpha .

(ii)

The conditional mean \mathbb{E}[w\mid\mathcal{H}_{t}] is the unique (up to almost-sure equality) minimizer of \mathbb{E}[(w-\alpha(\mathcal{H}_{t}))^{2}] over square-integrable functions \alpha of \mathcal{H}_{t} .

### S54 · Interpretation.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS1.Px2)

Part (i) is the property that the loss relies on.

Whatever the context determines about a video feature has zero expected product with g , whether it appears in the recorded or in the generated future.

Part (ii) says that the conditional mean is the best prediction of w from the context.

Subtracting it therefore removes everything about the feature that is predictable before the window, and leaves only its variation within a context.

### S55 · Proof.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS1.Px3)

Write \bar{w}=\mathbb{E}[w\mid\mathcal{H}_{t}] , so that g=w-\bar{w} .

By conditional Jensen, \mathbb{E}[\bar{w}^{2}]\leq\mathbb{E}[w^{2}]<\infty , so \bar{w} and hence g are square-integrable.

Since \bar{w} is a function of \mathcal{H}_{t} , it can be taken out of the conditional expectation, which gives

\mathbb{E}[g\mid\mathcal{H}_{t}]=\mathbb{E}[w\mid\mathcal{H}_{t}]-\bar{w}=0.

(26)

For part (i), let \alpha=\alpha(\mathcal{H}_{t}) be square-integrable.

The product g\alpha is integrable by Cauchy–Schwarz, so the tower property applies.

Because \alpha is also a function of \mathcal{H}_{t} , it too can be taken out of the inner expectation, which gives

\mathbb{E}[g\alpha]=\mathbb{E}\bigl[\mathbb{E}[g\alpha\mid\mathcal{H}_{t}]\bigr]=\mathbb{E}\bigl[\alpha\,\mathbb{E}[g\mid\mathcal{H}_{t}]\bigr]=\mathbb{E}[\alpha\cdot 0]=0.

(27)

For part (ii), fix a square-integrable \alpha(\mathcal{H}_{t}) and split the residual as w-\alpha=g+(\bar{w}-\alpha) .

Expanding the square gives

\mathbb{E}[(w-\alpha)^{2}]=\mathbb{E}[g^{2}]+2\,\mathbb{E}[g\,(\bar{w}-\alpha)]+\mathbb{E}[(\bar{w}-\alpha)^{2}].

(28)

The function \bar{w}-\alpha depends only on \mathcal{H}_{t} and is square-integrable, so part (i) makes the cross term zero.

Hence

\mathbb{E}[(w-\alpha)^{2}]=\mathbb{E}[g^{2}]+\mathbb{E}[(\bar{w}-\alpha)^{2}]\;\geq\;\mathbb{E}[g^{2}]=\mathbb{E}[(w-\bar{w})^{2}].

(29)

The first term does not depend on \alpha , so the minimum is reached at \alpha=\bar{w} .

Equality holds if and only if \mathbb{E}[(\bar{w}-\alpha)^{2}]=0 , that is, if and only if \alpha=\bar{w} almost surely, which gives uniqueness. \square

### S56 · Consequence for the loss.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS1.Px4)

We now apply part (i) to a test with centered perturbation feature g and video feature f .

Suppose the generated feature contains a context-only error, so that f(\hat{\bm{O}}_{t})=f(\bm{O}_{t})+r(\mathcal{H}_{t}) with r square-integrable, as when the model renders a scene \bm{o}_{t} slightly too dark.

Then

\mathbb{E}\bigl[g\{f(\bm{O}_{t})-f(\hat{\bm{O}}_{t})\}\bigr]=-\mathbb{E}[g\,r(\mathcal{H}_{t})]=0,

(30)

so the error contributes nothing to the test.

By linearity the same holds for a context-only term added to any feature, recorded or generated.

This is the sense in which the loss measures what the action changed and not what the scene looks like.

It also means that AFFECT cannot correct context-only errors, which remain the responsibility of the flow loss.

### S57 · B.3.2 Why the loss uses products

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS2)

Section 3.3 rewrites the loss as a finite-feature MMD.

Proposition 2 states this formally and spells out what it buys.

A small loss bounds not only each individual test but every normalized linear combination of the tests.

### S58 · Proposition 2 (the loss bounds all combinations of tests).

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS2.Px1)

Let P denote the joint law of (\mathcal{H}_{t},\bm{U}_{t},\bm{O}_{t}) in the data, and let Q_{\theta} denote the same law with \bm{O}_{t} replaced by the generated \hat{\bm{O}}_{t} .

Define the feature map \Phi with entries \Phi_{b}(\mathcal{H}_{t},\bm{U}_{t},\bm{O}_{t})=g_{b}(\bm{U}_{t};\mathcal{H}_{t})\,f_{b}(\bm{O}_{t})/s_{b} , and let \bm{\mu}=\mathbb{E}_{P}[\Phi]-\mathbb{E}_{Q_{\theta}}[\Phi] .

(i)

The loss is the squared norm of \bm{\mu} , which is also the largest squared gap over unit-norm combinations of the tests,

\mathcal{L}_{\mathrm{AFFECT}}=\|\bm{\mu}\|_{2}^{2}=\sup_{\|\bm{\omega}\|_{2}\leq 1}\left(\mathbb{E}_{P}[\bm{\omega}^{\top}\Phi]-\mathbb{E}_{Q_{\theta}}[\bm{\omega}^{\top}\Phi]\right)^{2}.

(31)

(ii)

Every linear combination of the tests satisfies |\bm{\omega}^{\top}\bm{\mu}|\leq\|\bm{\omega}\|_{2}\sqrt{\mathcal{L}_{\mathrm{AFFECT}}} .

(iii)

The loss is the squared MMD between P and Q_{\theta} under the linear kernel k(\zeta,\zeta^{\prime})=\Phi(\zeta)^{\top}\Phi(\zeta^{\prime}) .

### S59 · Interpretation.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS2.Px2)

The vector \bm{\mu} collects the scaled gaps between the recorded and the generated action effects, one per test, and the loss is its squared length.

Part (i) says that the loss equals the largest squared gap that any unit-norm combination of the tests can reveal, so no such combination can hide a gap larger than \sqrt{\mathcal{L}_{\mathrm{AFFECT}}} .

Part (ii) extends the guarantee to tests that are not in the bank themselves.

For example, let g^{\prime}=\sum_{i}a_{i}\,g_{t,i} and f^{\prime}=\sum_{j}c_{j}\,\phi_{j} be a perturbation feature and a video feature built as linear combinations of the bank.

The gap between their recorded and generated action effects is \bm{\omega}^{\top}\bm{\mu} with \omega_{ij}=a_{i}c_{j}s_{ij} , so it is at most \|\bm{\omega}\|_{2}\sqrt{\mathcal{L}_{\mathrm{AFFECT}}} in absolute value.

Part (iii) is what connects the minibatch estimator of Appendix A.6 to the standard unbiased MMD estimator.

### S60 · Proof.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS2.Px3)

For part (i), we first show that \mathcal{L}_{\mathrm{AFFECT}}=\|\bm{\mu}\|_{2}^{2} .

The laws P and Q_{\theta} share the same (\mathcal{H}_{t},\bm{U}_{t}) and differ only in the future.

The b -th entry of \bm{\mu} is therefore

\mu_{b}=\frac{\mathbb{E}[g_{b}f_{b}(\bm{O}_{t})]-\mathbb{E}[g_{b}f_{b}(\hat{\bm{O}}_{t})]}{s_{b}}=\mathbb{E}\!\left[\frac{g_{b}}{s_{b}}\bigl\{f_{b}(\bm{O}_{t})-f_{b}(\hat{\bm{O}}_{t})\bigr\}\right]=\mathbb{E}[d_{b}],

(32)

with d_{b} as in equation 9.

Summing the squares gives \|\bm{\mu}\|_{2}^{2}=\sum_{b\in\mathcal{B}}(\mathbb{E}[d_{b}])^{2}=\mathcal{L}_{\mathrm{AFFECT}} .

Next, fix \bm{\omega}\in\mathbb{R}^{|\mathcal{B}|} .

By linearity of expectation,

\mathbb{E}_{P}[\bm{\omega}^{\top}\Phi]-\mathbb{E}_{Q_{\theta}}[\bm{\omega}^{\top}\Phi]=\sum_{b}\omega_{b}\bigl(\mathbb{E}_{P}[\Phi_{b}]-\mathbb{E}_{Q_{\theta}}[\Phi_{b}]\bigr)=\bm{\omega}^{\top}\bm{\mu}.

(33)

The supremum in equation 31 is thus \sup_{\|\bm{\omega}\|_{2}\leq 1}(\bm{\omega}^{\top}\bm{\mu})^{2} .

Cauchy–Schwarz gives the upper bound (\bm{\omega}^{\top}\bm{\mu})^{2}\leq\|\bm{\omega}\|_{2}^{2}\|\bm{\mu}\|_{2}^{2}\leq\|\bm{\mu}\|_{2}^{2} whenever \|\bm{\omega}\|_{2}\leq 1 .

The bound is attained.

If \bm{\mu}\neq\bm{0} , then \bm{\omega}^{\star}=\bm{\mu}/\|\bm{\mu}\|_{2} has unit norm and (\bm{\omega}^{\star\top}\bm{\mu})^{2}=\|\bm{\mu}\|_{2}^{2} .

If \bm{\mu}=\bm{0} , both sides are zero.

This proves equation 31.

For part (ii), the case \bm{\omega}=\bm{0} is trivial, and otherwise we apply the bound of part (i) to the unit vector \bm{\omega}/\|\bm{\omega}\|_{2} and multiply by \|\bm{\omega}\|_{2} .

This gives |\bm{\omega}^{\top}\bm{\mu}|\leq\|\bm{\omega}\|_{2}\|\bm{\mu}\|_{2}=\|\bm{\omega}\|_{2}\sqrt{\mathcal{L}_{\mathrm{AFFECT}}} .

For part (iii), let \zeta,\zeta^{\prime}\sim P and \hat{\zeta},\hat{\zeta}^{\prime}\sim Q_{\theta} be independent.

Under the linear kernel k(\zeta,\zeta^{\prime})=\Phi(\zeta)^{\top}\Phi(\zeta^{\prime}) , the squared MMD (Gretton et al., 2012) factorizes as

\mathbb{E}[k(\zeta,\zeta^{\prime})]-2\,\mathbb{E}[k(\zeta,\hat{\zeta})]+\mathbb{E}[k(\hat{\zeta},\hat{\zeta}^{\prime})]=\bigl\|\mathbb{E}_{P}[\Phi]\bigr\|_{2}^{2}-2\,\mathbb{E}_{P}[\Phi]^{\top}\mathbb{E}_{Q_{\theta}}[\Phi]+\bigl\|\mathbb{E}_{Q_{\theta}}[\Phi]\bigr\|_{2}^{2}=\|\bm{\mu}\|_{2}^{2},

(34)

where the first equality uses independence to factor each expectation of an inner product. \square

### S61 · Why products rather than concatenation.

[原文定位](https://arxiv.org/html/2611.25980v1#A2.SS3.SSS2.Px4)

Before per-test scaling, \Phi is the outer product of the perturbation and video feature vectors, so each entry tests an interaction between the two.

A simpler alternative would be to match the means of the concatenation [\psi(\bm{U}_{t}),\phi(\bm{O}_{t})] , but that only compares the marginal distributions of perturbations and videos separately.

A small example, the mirrored response of Section 3.3 in its simplest form, shows that this is not enough.

Let the scalar u_{t} be uniform on \{-1,1\} , and suppose the scalar recorded future is O_{t}=u_{t} while the model generates \hat{O}_{t}=-u_{t} .

Both O_{t} and \hat{O}_{t} are uniform on \{-1,1\} , so every additive test h_{1}(u_{t})+h_{2}(O_{t}) has the same expectation under both.

The single product test, however, gives \mathbb{E}[u_{t}O_{t}]=1 but \mathbb{E}[u_{t}\hat{O}_{t}]=-1 , and so detects the reversal.

### S62 · Appendix C Rollout visualizations

[原文定位](https://arxiv.org/html/2611.25980v1#A3)

We provide qualitative examples of open-loop long-horizon generation in simulation (Figure 5) and on the real-world FR3 (Figure 6).

In each example, the world models start from the same initial observation as the ground-truth rollout and are conditioned on the same action trajectory, so the generated videos can be compared frame by frame against the outcome that the actions actually produced.

Since the generation is open-loop, the models receive no ground-truth frames beyond the initial observation, and any deviation from the ground-truth rollout therefore reflects how faithfully each model follows the conditioning actions over a long horizon. The results showcase that AFFECT allows for better tracking of objects and results in higher quality representation of action effects.

Figure 5:

Open-loop long-horizon rollouts on UR5e in simulation.

(a) Ground-truth rollout obtained by executing the action trajectory in the OGBench simulator.

(b, c) Videos generated by Cosmos3 and Cosmos3 + AFFECT when conditioned on the same action trajectory.

Frames are ordered in time from left to right.

Figure 6:

Open-loop long-horizon rollouts on the real-world FR3.

Each panel shows one episode.

(a) Ground-truth rollout recorded while the FR3 executes the action trajectory.

(b, c) Videos generated by Cosmos3 and Cosmos3 + AFFECT when conditioned on the same action trajectory.

Frames are ordered in time from left to right.
