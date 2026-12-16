---
schema_version: 1
kind: original_snapshot
title: Real-Time VLAs with World Model Foresight
source_id: paper-f88bb9d9-9183-495a-986f-31f4a402e226
source: arXiv
authors:
- Ji, Kangye
- Bai, Lei
- Liu, Huanan
- Li, Ye
- Cui, Hanyun
- Song, Liuyang
- Wu, Chenglei
- Zhang, Hongbo
- Meng, Yuan
- Wang, Zhi
published_at: '2026-12-10'
source_version: v2
topics:
- world-model
source_url: https://arxiv.org/abs/2612.17132v2
captured_at: '2026-12-14T16:10:01.901498+00:00'
content_sha256: 37abd3e3eb9953ef5037070efbe675d02b7366100467290d132338810da2548a
coverage: full_text
research_coverage: full_text
---

# Real-Time VLAs with World Model Foresight

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.17132v2)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.17132v2)；响应 SHA-256：`5111373530046729aa3a10bcce4a442f63b3660424cf27e5faff6bc134c50742`；抓取时间：2026-12-14T16:08:32.317556+00:00。
- [text/html](https://arxiv.org/html/2612.17132v2)；响应 SHA-256：`5c14ddb36ca2aa72117c1e52b598c51f8c908dfc11f5a520245a6569126d6866`；抓取时间：2026-12-14T16:08:51.900655+00:00。

## 抽取正文

### S1 · Real-Time VLAs with World Model Foresight

[原文定位](https://arxiv.org/html/2612.17132v2)

Kangye Ji

Lei Bai

Huanan Liu

Ye Li

Hanyun Cui

Liuyang Song

Chenglei Wu

Hongbo Zhang

Yuan Meng\corresponding

Zhi Wang\corresponding

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.17132v2#abstract1)

The high inference latency of vision-language-action (VLA) policies remains a

major obstacle to real-time robot control. Asynchronous action chunking overlaps

VLA inference with robot execution, but each new chunk is still planned from a

stale visual observation, causing observation–execution misalignment. We propose

WM4VLA, a real-time VLA inference framework that mitigates this

misalignment by forecasting the execution-time observation. WM4VLA follows an execution-aligned

schedule that coordinates ongoing robot execution with sequential world-model

forecasting and VLA inference. As the robot executes committed actions, the

world model first forecasts the execution-time observation, and the VLA then

plans the next chunk from that forecast. Because forecasting precedes VLA inference, every

millisecond of world-model latency extends the required forecast horizon,

tightly coupling forecasting accuracy and speed. WM4VLA addresses this

coupling through two key designs, namely a horizon-conditioned world model that learns

action-conditioned dynamics and directly forecasts the observation at the

scheduled horizon without generating intermediate frames, and an end-to-end acceleration scheme that reduces latency from 4.18\,\mathrm{s} to 31.3\,\mathrm{ms} on a single consumer-grade NVIDIA RTX 4090 GPU.

To evaluate WM4VLA, we conduct challenging experiments in simulation

on Kinetix and Meta-World, and on a real-world dynamic conveyor-picking task. Our method outperforms real-time asynchronous VLA baselines

both without and with policy retraining, demonstrating the

feasibility of world-model foresight for high-fidelity real-time control.

1Tsinghua University 2Velabot AI 3Peking University

https://wm4vla.github.io

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.17132v2#S1)

Figure 1: Overview of WM4VLA. Synchronous inference stalls robot

execution. Although asynchronous inference avoids these stalls, it

introduces observation–execution misalignment due to visual staleness.

WM4VLA bridges this misalignment by forecasting the execution-time

observation before VLA inference.

Vision-language-action (VLA) policies map language instructions and visual

observations directly to robot actions, enabling a wide range of manipulation

tasks (Zitkovich et al. 2023; Kim et al. 2024; Cui et al. 2026). Yet their high inference latency remains a major

obstacle to real-time control, as generating one action chunk can take on the

order of 100 ms. Under synchronous execution, the robot remains idle during

this interval, causing motion to stop and restart at every replanning step.

Recent real-time VLA systems therefore use asynchronous inference, generating

the next chunk while the current one is still being

executed (Black et al. 2025a; Black et al. 2025b; Wang et al. 2026a; Tang et al. 2025; Lu et al. 2026).

Asynchronous inference removes inter-chunk stalls but introduces visual

staleness. Each new chunk is planned from the frame available when

inference begins, and by the time that chunk takes control, both the robot and the

scene may have moved. Existing approaches reduce this temporal gap by

conditioning on the committed action prefix (Black et al. 2025a; Black et al. 2025b; Wang et al. 2026a) or by

propagating the proprioceptive state to the expected execution

time (Tang et al. 2025). Neither refreshes the visual observation. Instead, they update what

the policy knows about the robot, not what it sees (Tang et al. 2025; Zhu et al. 2026). In

Figure 1, the target moves along the belt while the next chunk

is generated, causing the robot to reach for where the target used to be. We

refer to the gap between the planning observation and the scene at execution as

observation–execution misalignment.

World models forecast how observations evolve under

actions (Wu et al. 2022; Barcellona et al. 2025), offering a natural way to mitigate

this misalignment. In asynchronous control, the actions executed during

inference are already committed, so the conditioning signal is available in

advance. From the current observation and these actions, a world model can

predict the execution-time observation, letting the VLA plan from what the robot

is about to see rather than what it saw when inference started. Realizing this

idea requires a schedule specifying when forecasting starts and which future

observation it targets.

In this paper, we propose WM4VLA, a real-time VLA inference framework

that mitigates observation–execution misalignment by forecasting the

execution-time observation. WM4VLA follows an execution-aligned

schedule that coordinates ongoing robot execution with sequential world-model

forecasting and VLA inference. As the robot executes committed actions, the

world model first forecasts the execution-time observation, and the VLA then

plans the next chunk from that forecast.

However, this scheduling pipeline poses two challenges for the world model. First, it

must forecast the execution-time observation at the exact horizon specified

by the schedule, because a forecast at a mismatched horizon is still temporally

misaligned when the next chunk begins. Second, forecasting accuracy and speed

are tightly coupled. Because world-model forecasting precedes VLA inference in

the pipeline, every millisecond of world-model latency extends the required

forecast horizon and makes accurate forecasting harder. We therefore ask whether

a world model can forecast the execution-time observation accurately and fast

enough for real-time VLA inference.

WM4VLA addresses these challenges through two core designs. First, a

horizon-conditioned world model directly predicts the scheduled future

observation from the committed action prefix, bypassing intermediate-frame

generation. The prefix specifies how the scene evolves, while horizon

conditioning specifies when the forecast lands, allowing one model to serve the

varying horizons of the scheduler. Second, an end-to-end acceleration scheme

optimizes the complete image-to-image path, cutting latency from 4.18 s to 31.3 ms on one NVIDIA RTX 4090 GPU for a

133.5\times speedup.

To further adapt the VLA to predicted observations, we introduce

WM4VLA+, which pairs each forecast with the robot state and expert

action at its target time. Training on these predicted inputs narrows the

distribution gap between real-observation training and forecast-conditioned

inference.

In summary, our main contributions are threefold.

•

We propose WM4VLA, an execution-aligned VLA inference

framework that mitigates observation–execution misalignment by forecasting

execution-time observations.

•

We realize this framework through a

horizon-conditioned world model that directly predicts the scheduled future

observation, and an end-to-end acceleration scheme that makes forecasting

practical for real-time VLA inference. We further introduce

WM4VLA+ to adapt the policy to the forecast distribution.

•

We conduct experiments on Kinetix, Meta-World MT50, and a real-world

dynamic conveyor-picking task with a Franka Research 3 robot, showing

consistent gains in delay robustness with both frozen and adapted policies.

### S4 · Asynchronous VLA Execution.

[原文定位](https://arxiv.org/html/2612.17132v2#S2.SS0.SSS0.Px1)

Asynchronous VLA execution overlaps inference with ongoing control, but the next

chunk is conditioned on earlier information. RTC inpaints the uncommitted action

tail at inference time, whereas Training-Time RTC, REMAC, and Legato incorporate

continuation during training (Black et al. 2025a; Black et al. 2025b; Wang et al. 2026a; Liu et al. 2026b). VLASH propagates

proprioceptive state, while other methods adapt the execution horizon, correct

stale chunks, or reduce serving latency (Tang et al. 2025; Liang et al. 2026; Zhu et al. 2026; Lu et al. 2026; Li et al. 2026c; Li et al. 2026d; Li et al. 2026e; Ji et al. 2026a; Ji et al. 2026b; Ji et al. 2026c; Wang et al. 2026b; Liu et al. 2026a). F2F-AP predicts

object flow from image history to construct future-aware observations for a

jointly trained diffusion policy (Wei et al. 2026), while EagleVLA predicts

execution-time features within a VLM backbone (Yang et al. 2026).

WM4VLA instead forecasts full RGB from a source frame and committed

actions at a latency-calibrated horizon.

### S5 · World Models for Visual Foresight.

[原文定位](https://arxiv.org/html/2612.17132v2#S2.SS0.SSS0.Px2)

Classical visual foresight, latent imagination, and vision-language model

predictive control use action-conditioned prediction inside a planner or

training loop (Finn and Levine 2017; Wu et al. 2022; Barcellona et al. 2025; Zhao et al. 2024).

Recent VLA methods move prediction closer to the policy. ForeAct provides

subgoal images, PACT-WAM and LingBot-VA jointly generate future video and

actions in unified models, and VPP and FoMoVLA supply predictive visual

features for policy learning (Zhang et al. 2026; Liu et al. 2026c; Hu et al. 2025; Li et al. 2026a; Li et al. 2026b).

Fast-LeWM and LaWAM instead forecast compact latent

representations (Gao and Xu 2026; Chen et al. 2026). These approaches couple prediction with

planning or policy-specific training rather than supplying execution-aligned

RGB inputs for general VLAs.

### S6 · VLA Inference Delay.

[原文定位](https://arxiv.org/html/2612.17132v2#S3.SS0.SSS0.Px1)

We consider a language-conditioned action-chunking policy

U_{q}=\pi_{\theta}(o_{q},s_{q},x),

(1)

where o_{q} and s_{q} are the visual observation and robot state available when

policy inference starts at controller step q , and x is the task instruction.

Following previous works (Black et al. 2025a; Wang et al. 2026a; Lu et al. 2026), let

\Delta t denote the control period and \delta_{\mathrm{VLA}} the

end-to-end latency from submitting the policy input until the corresponding

action chunk becomes available. We define the discrete VLA inference delay as

d=\left\lceil\frac{\delta_{\mathrm{VLA}}}{\Delta t}\right\rceil.

(2)

Thus, an inference call submitted at step q can first be used by the

controller at step q+d .

### S7 · Asynchronous Execution.

[原文定位](https://arxiv.org/html/2612.17132v2#S3.SS0.SSS0.Px2)

Unlike synchronous execution, asynchronous execution launches inference for the

next action chunk before the committed actions are exhausted (Black et al. 2025a; Tang et al. 2025).

The controller continues executing these actions during the d -step inference

delay, so action generation and execution overlap. Although U_{q} is conditioned

on o_{q} , it is used from step q+d , after the robot and environment may have

evolved. Consequently, o_{q} may no longer represent the state encountered when

U_{q} begins execution, producing

observation–execution misalignment (Tang et al. 2025; Zhu et al. 2026; Yang et al. 2026).

### S8 · 4 Method

[原文定位](https://arxiv.org/html/2612.17132v2#S4)

We propose WM4VLA, a real-time VLA inference framework that mitigates

observation–execution misalignment by forecasting the execution-time

observation. We first establish an execution-aligned scheduling pipeline that

links forecasting latency to the required future horizon. To directly predict

the scheduled observation across varying horizons, we design a

horizon-conditioned world model, with real-time efficiency enabled by an

end-to-end acceleration scheme. Finally, we adapt the VLA on these forecasts to

close the visual gap.

### S9 · 4.1 Execution-Aligned Scheduling Pipeline

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS1)

Figure 2: Execution-aligned WM4VLA pipeline. During committed-action

execution, the world model forecasts the execution-time observation at

horizon h from an earlier observation and the committed action prefix.

The VLA then plans the next action chunk from this forecast.

Asynchronous methods hide VLA latency by executing committed actions while

the next chunk is generated (Black et al. 2025a). However, the observation used to start

inference becomes stale before that chunk is executed. WM4VLA

addresses this misalignment by placing world-model forecasting before VLA

inference. For a chunk that starts at step t , forecasting begins at

q=t-h from observation o_{t-h} and targets o_{t} . The robot continues

executing the committed h -step action prefix during both inference stages.

Let \delta_{\mathrm{WM}} and \delta_{\mathrm{VLA}} denote the end-to-end

world-model and VLA latencies, and let \Delta t be the control period. The

forecast horizon must cover their serial computation time,

\displaystyle T_{\mathrm{comp}}

\displaystyle=\delta_{\mathrm{WM}}+\delta_{\mathrm{VLA}},\qquad h_{\min}=\left\lceil\frac{T_{\mathrm{comp}}}{\Delta t}\right\rceil,

(3)

\displaystyle T_{\mathrm{stall}}

\displaystyle=\left[T_{\mathrm{comp}}-h\Delta t\right]_{+},\qquad\left[\,\cdot\,\right]_{+}=\max(\cdot,0).

A feasible schedule therefore requires h\geq h_{\min} under continuous

launch, and stalls for T_{\mathrm{stall}} when h<h_{\min} . Under

step-aligned execution, each stage starts on a step boundary, giving

h=d_{\mathrm{WM}}+d\geq h_{\min} , where

d_{\mathrm{WM}}=\lceil\delta_{\mathrm{WM}}/\Delta t\rceil and d is the

discrete VLA delay from Eq. (2). Faster

world-model inference therefore reduces the required horizon and avoids

control stalls.

The two inference stages are

\displaystyle\hat{o}_{t}

\displaystyle=\mathcal{W}_{\phi}\bigl(o_{t-h},M_{t,h},\bar{h},x\bigr),

(4)

\displaystyle U_{t}

\displaystyle=\pi_{\theta}\bigl(\hat{o}_{t},\tilde{s}_{t},x\bigr),

where M_{t,h} is the committed action prefix, \bar{h} is the normalized

horizon, and x is the task instruction. We forecast only RGB observations,

while \tilde{s}_{t} is an execution-time robot state available causally to the

VLA, for example through controller propagation as in VLASH (Tang et al. 2025).

Execution-aligned forecasting starts once the required observation and action

history is available. Before then, each benchmark uses the fallback in

Appendix D.1 or D.2.

### S10 · 4.2 Horizon-Conditioned World Model

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS2)

The scheduler needs the execution-time observation for the next chunk, not a

video of every intermediate state. We therefore train a skip-dynamics world

model that directly predicts this target observation from a source image, the

actions that will be executed, and the desired horizon. Figure 3

shows how these two conditions enter each DiT block.

Figure 3: Horizon and action conditioning in the DiT block.

The normalized forecast horizon is injected through AdaLN modulation pathways, while the masked committed-action prefix

is encoded into action tokens for cross-attention.

### S11 · Execution-Aligned Prediction.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS2.SSS0.Px1)

At step t , we learn

\left(o_{t-h},M_{t,h},\bar{h},x\right)\longmapsto o_{t},\qquad h\in\mathcal{F}_{\mathrm{WM}},

(5)

where \mathcal{F}_{\mathrm{WM}} is the set of training horizons. Each

training pair uses the expert actions over [t-h,t) and only o_{t} as the

visual target. This supervision matches the next chunk boundary and avoids

rolling out intermediate frames, where prediction errors can accumulate.

### S12 · Horizon and Action Conditioning.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS2.SSS0.Px2)

At step t-h , the actions over [t-h,t) have not yet been executed, but the

controller has already committed to them. We store these actions in a

fixed-length masked sequence. Let D\geq\max\mathcal{F}_{\mathrm{WM}} be the

maximum sequence length and m the action dimension. We define

M_{t,h}\in\mathbb{R}^{D\times(m+1)} as

M_{t,h}[j]=\begin{cases}[a^{\mathrm{com}}_{t-h+j};1],&0\leq j<h,\\

[\mathbf{0}_{m};0],&h\leq j<D.\end{cases}

(6)

The final value marks whether a slot is valid and separates a real zero action

from padding. A shared encoder maps each slot to an action token and adds

positional embeddings. We concatenate the sequence with the task-text tokens,

C_{t,h}=[E_{x}(x);E_{A}(M_{t,h})],

(7)

and supply the concatenated tokens to every DiT block through cross-attention.

The action sequence specifies what the robot will do, whereas the horizon

specifies when the target observation should occur. We normalize the horizon as

\bar{h}=\frac{h-1}{D-1},\qquad 1\leq h\leq D,

(8)

and map it to an embedding that modulates the flow-timestep and adaptive

layer-normalization pathways. Explicit horizon conditioning thus lets one model

predict across horizons while keeping a fixed-length action input.

### S13 · Multi-Horizon Training.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS2.SSS0.Px3)

We initialize the action-conditioned rectified-flow (Liu et al. 2023) DiT

\mathcal{W}_{\phi} from Cosmos-Predict2.5-2B (Ali et al. 2025). To reuse its video

backbone for direct prediction, we represent each source–target pair as a

five-frame pseudo-video

X_{t,h}=[o_{t-h},o_{t},o_{t},o_{t},o_{t}],

(9)

in which the target frame is repeated to fill the temporal window the backbone

expects.

Temporal compression produces a source condition z_{c} and a target latent

z_{0} . For noise \epsilon\sim\mathcal{N}(\mathbf{0},\mathbf{I}) and flow time

\sigma , we optimize

\displaystyle z_{\sigma}

\displaystyle=(1-\sigma)z_{0}+\sigma\epsilon,

(10)

\displaystyle\mathcal{L}_{\mathrm{RF}}(\phi)

\displaystyle=\mathbb{E}\bigl[\|v_{\phi}(z_{\sigma},\sigma;z_{c},C_{t,h},\bar{h})-(\epsilon-z_{0})\|_{2}^{2}\bigr].

Sampling h across \mathcal{F}_{\mathrm{WM}} trains one model to predict at

all supported forecast horizons.

### S14 · 4.3 End-to-End Acceleration Scheme

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS3)

Each forecast requires VAE encoding of the input observation, repeated DiT

evaluations over multiple denoising steps, and VAE decoding of the predicted

latents back to pixels, and framework execution and kernel launches introduce

additional overhead. We address these costs jointly through guidance-free

inference, DMD2 distillation, a lightweight VAE, full-graph compilation,

source-only encoding, and selective decoding. Together, these techniques reduce

image-to-image latency from 4.18\,\mathrm{s} to 31.3\,\mathrm{ms} on a

single NVIDIA RTX 4090, yielding a 133.5\times speedup.

### S15 · Guidance-Free Inference.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS3.SSS0.Px1)

Every inference call already supplies image, text, action, and horizon

conditions. We therefore train and distill without classifier-free guidance

and evaluate only the conditional branch, removing one DiT forward pass from

each denoising step.

### S16 · DMD2 Distillation.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS3.SSS0.Px2)

We distill the post-trained rectified-flow teacher with DMD2 (Yin et al. 2024). The

student is trained with one to four denoising steps, which supports different

compute budgets.

### S17 · LightVAE.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS3.SSS0.Px3)

We distill the Wan2.1 tokenizer (Wan et al. 2025) into a LightVAE on robot observations

while preserving the latent space expected by the DiT. This lowers both

encoding and decoding cost without changing the denoiser.

### S18 · Full-Graph Compilation.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS3.SSS0.Px4)

The profiled configuration fixes the batch size, resolution, latent grid, and

conditioning shapes. We therefore compile the complete student DiT as a static

graph and reuse it after warm-up, reducing framework and kernel-launch

overhead.

### S19 · Source-Only Encoding.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS3.SSS0.Px5)

Only the source image is available when forecasting starts. We encode this

image once and zero-pad the remaining latent slots required by the fixed DiT

layout, avoiding VAE computation on unused pixel inputs.

### S20 · Selective Decoding.

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS3.SSS0.Px6)

The VLA consumes only the first forecast, so we decode that image rather than

the full pseudo-video. The resulting frozen student

\mathcal{W}_{\phi_{S}} is used for both offline VLA adaptation and

evaluation-time forecasting.

### S21 · 4.4 Foresight-Aware VLA Adaptation

[原文定位](https://arxiv.org/html/2612.17132v2#S4.SS4)

Although WM4VLA supports a frozen VLA, deployment replaces real camera

observations with world-model forecasts, creating a visual input-distribution

gap. Following related work that trains action prediction on world-model

latents (Chen et al. 2026; Chi et al. 2025), WM4VLA+ post-trains the VLA with forecasts

from the same frozen student \mathcal{W}_{\phi_{S}} used at inference.

For each target step t in demonstration episode e , we assign a horizon

h_{e,t}\in\mathcal{F}_{\mathrm{adapt}}\subseteq\mathcal{F}_{\mathrm{WM}}

and generate the forecast \hat{o}_{e,t} with the frozen student. Replacing

only RGB while keeping s_{e,t} , x_{e} , and U^{\star}_{e,t} , we optimize

\theta^{\star}=\arg\min_{\theta}\mathbb{E}_{(e,t)}[\mathcal{L}_{\mathrm{VLA}}(\pi_{\theta}(\hat{o}_{e,t},s_{e,t},x_{e}),U^{\star}_{e,t})].

(11)

This deployment-matched supervision further narrows the distribution gap between real and predicted observations.

Figure 4: Kinetix solve rates across policy delay, world-model delay, and

execution horizon s . All panels except top-center share the top-right legend.

Per-task panels and top-right compare WM4VLA against baselines across

policy delays, top-center evaluates WM4VLA+ after multi-delay

adaptation, and bottom-right varies s at d_{\pi}=1 and d_{\mathrm{WM}}=1 .

### S22 · 5 Experiments

[原文定位](https://arxiv.org/html/2612.17132v2#S5)

We evaluate WM4VLA and WM4VLA+ on Kinetix, Meta-World MT50,

and real-world dynamic conveyor picking to test delay robustness, policy

adaptation, and real-time inference efficiency.

Appendix A evaluates transfer across

world models and VLA backbones, and the remaining appendices report design

analyses, statistical tests, protocols, and training details.

Method

Easy

Med.

Hard

V. Hard

Macro

Pretrained (no delay)

78.21

55.45

65.00

52.00

62.67

VLA Inference Delay d=1

Naive Async

74.05

51.82

55.56

39.33

55.19

RTC

75.48

54.85

55.00

42.00

56.83

WM4VLA

73.09

55.76

58.89

48.00

58.93

VLA Inference Delay d=2

Naive Async

72.38

49.09

60.56

32.67

53.67

RTC

73.10

46.67

52.22

41.33

53.33

WM4VLA

73.79

54.85

54.44

43.33

56.61

VLA Inference Delay d=3

Naive Async

73.09

45.76

50.56

36.67

51.52

RTC

74.64

46.36

46.67

39.33

51.75

WM4VLA

67.14

41.82

62.78

49.33

55.27

VLA Inference Delay d=4

Naive Async

72.74

44.85

37.78

42.67

49.51

RTC

72.26

43.94

37.78

38.67

48.16

WM4VLA

68.57

46.36

51.67

44.67

52.82

Table 1: Success rates (%) on Meta-World MT50 without policy

adaptation across four VLA inference delays. The macro average is the

unweighted mean over four difficulty levels and is computed before rounding.

Shading marks best and second-best results.

Method

Easy

Med.

Hard

V. Hard

Macro

VLA Inference Delay d=1

Training-Time RTC

76.66

51.21

57.22

42.00

56.77

VLASH

67.02

37.27

55.00

32.67

47.99

REMAC

75.60

56.06

63.89

42.67

59.55

WM4VLA+

77.98

58.48

74.44

57.33

67.06

VLA Inference Delay d=2

Training-Time RTC

77.26

47.27

51.67

39.33

53.88

VLASH

67.74

41.52

63.89

34.67

51.95

REMAC

72.98

55.45

61.67

42.00

58.02

WM4VLA+

75.00

61.82

67.78

58.00

65.65

VLA Inference Delay d=3

Training-Time RTC

77.50

40.30

48.33

43.33

52.37

VLASH

67.26

40.30

67.22

38.67

53.36

REMAC

72.38

50.91

54.44

40.67

54.60

WM4VLA+

71.55

51.52

65.56

55.33

60.99

VLA Inference Delay d=4

Training-Time RTC

76.07

40.30

40.56

36.67

48.40

VLASH

63.69

30.61

67.22

32.00

48.38

REMAC

72.86

48.18

49.44

32.67

50.78

WM4VLA+

72.74

51.52

65.56

46.00

58.95

Table 2: Success rates (%) on Meta-World MT50 with policy adaptation.

The delay settings and averaging convention follow

Table 1. Shading marks best and second-best results.

### S23 · Kinetix.

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS1.SSS0.Px1)

Following prior work (Black et al. 2025a; Tang et al. 2025; Wang et al. 2026a), we evaluate 12 dynamic Kinetix

environments (Matthews et al. 2025) with one shared world model over

2,048 episodes per setting, reporting task solve rates and their unweighted

mean. Writing d_{\pi} for policy delay d , we vary

d_{\mathrm{WM}}\in\{1,2,3,4\} and d_{\pi}\in\{0,\ldots,8\} , spanning

forecast horizons h=d_{\mathrm{WM}}+d_{\pi}\in\{1,\ldots,12\} in control

steps.

### S24 · Meta-World MT50.

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS1.SSS0.Px2)

We evaluate all 50 Meta-World tasks (Yu et al. 2020) over 10 trials across

three seeds in four difficulty groups and report their unweighted macro

average (Shukor et al. 2025). We test delays d\in\{1,2,3,4\} and map

discrete delay–horizon pairs from the measured 31.3\,\mathrm{ms}

world-model and 63.7\,\mathrm{ms} VLA latencies, with the full

conversion in Appendix D.2.

### S25 · Real-world deployment.

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS1.SSS0.Px3)

We evaluate dynamic conveyor picking on a Franka Research 3 robot using two RGB

views, with 50 trials per method. The \pi_{0.5} VLA (Physical Intelligence et al. 2025) and accelerated world

model share a single NVIDIA RTX 4090 GPU. The controller runs at

20\,\mathrm{Hz} , the VLA predicts H=50 actions, and replanning occurs after

s=16 executed actions, with the full protocol in

Appendix D.3.

### S26 · Baselines.

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS1.SSS0.Px4)

We use two comparison groups to separate forecasting from policy training.

Naive Async, RTC (Black et al. 2025a), and WM4VLA share a frozen VLA.

Training-Time RTC (Black et al. 2025b), VLASH (Tang et al. 2025), REMAC (Wang et al. 2026a), and

WM4VLA+ adapt the VLA to their deployment inputs.

### S27 · Kinetix

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS2.SSSx1)

Kinetix isolates temporal alignment under controlled policy delay. We compare

WM4VLA with Naive Async using the same frozen policy. At d_{\pi}=8 and d_{\mathrm{WM}}=1 in Figure 4, their solve rates are 68.3\% and about

36\% , respectively. Naive Async still acts on the state observed

before inference, whereas WM4VLA predicts the environment state

expected when the next action chunk begins. The methods remain close on

chain lander but diverge on faster-changing tasks. This task-level

pattern is the expected signature of better temporal alignment, as forecasting

matters most when the scene changes substantially during inference.

### S28 · Meta-World MT50

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS2.SSSx2)

We first keep the VLA frozen so that the comparison isolates forecasting.

WM4VLA achieves the highest macro average at every delay in

Table 1. Relative to RTC, its across-delay advantage is

concentrated on Hard tasks, rising from 47.92\% to 56.95\% , and Very Hard

tasks, rising from 40.33\% to 46.33\% . This pattern is informative because

a real but stale image can be sufficient for simple tasks, whereas harder

interactions benefit when temporal alignment matters more than forecast error.

We then adapt only the VLA. In Table 2,

WM4VLA+ ranks first at every delay and raises the across-delay macro

average over its frozen counterpart from 55.91\% to 63.17\% , from

58.93\% to 67.06\% at d=1 and from 52.82\% to 58.95\% at d=4 ,

confirming that policy adaptation complements execution-time forecasting by

helping the policy interpret predicted images. With the same \pi_{0.5}

backbone and across-delay protocol including forecasting cost, WM4VLA+

reaches 63.17\% macro success versus 58.92\% for

F2F-AP (Wei et al. 2026), 34.39\% for AHEAD (Syed et al. 2026), and 31.06\% for

EagleVLA (Yang et al. 2026), as summarized in

Appendix B.6.

### S29 · Real-World Evaluation

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS2.SSSx3)

Method

Success Rate \uparrow

Completion Time (s) \downarrow

Sync

23/50 (46%)

26.15

Naive Async

20/50 (40%)

25.36

RTC

26/50 (52%)

19.72

WM4VLA

31/50 (62%)

18.04

Table 3: Real-world conveyor picking over 50 trials, with completion time

averaged over successful trials. Shading marks best and second-best results.

Real hardware makes the timing trade-off concrete. Sync uses a fresh image but

pauses while the ball keeps moving. Naive Async removes these pauses, yet both its

observation and the first actions in the returned chunk are already stale

when execution resumes. Continuous motion therefore does not fix stale

perception.

RTC improves the action boundary by matching the returned chunk to the actions

already in progress, raising success from 40\% to 52\% . It still lacks a

fresh visual estimate at that boundary. WM4VLA instead predicts both

camera views at the next chunk start and combines them with the propagated

robot state, reaching 62\% success in Table 3.

Figure 5 illustrates these failures beside a

successful WM4VLA grasp, while

Figure 6 shows Sync pauses as trajectory breaks

and the earliest completion for WM4VLA.

### S30 · 5.3 Ablation Studies

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS3)

Figure 5: Qualitative real-world comparison on a Franka Research 3 robot.

Time progresses from left to right, and rows show synchronous execution (Sync),

naive asynchronous execution (Naive Async), RTC, and WM4VLA. The

illustrated Sync, Naive Async, and RTC rollouts fail, whereas the

WM4VLA rollout succeeds.

Figure 6: End-effector translation and rotation in successful real-world trials.

Each curve is one rollout, breaks mark gaps above 75\,\mathrm{ms} ,

shading shows the 10th–90th percentiles, and dashed lines mark

completion times.

### S31 · Isolating visual forecasting.

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS3.SSS0.Px1)

Holding the frozen policy, schedule, and execution horizon fixed, we swap only

the VLA observation among the stale frame o_{t-h} , the WM4VLA

forecast \hat{o}_{t} , and the oracle future observation o_{t} . On Meta-World

averaged over d=1 – 4 , macro success rises from 47.56\% with stale images

to 55.91\% with forecasts and 60.53\% with oracle images, recovering

64.4\% of the oracle gain. On Kinetix at d_{\pi}=8 , averaging over

d_{\mathrm{WM}}=1 – 4 raises the solve rate from 12.05\% with stale states

o_{t-h} , which incur the full scheduler delay h=d_{\mathrm{WM}}+d_{\pi} rather than d_{\pi} alone,

to 66.80\% with forecasts against 87.59\% with oracle states, as

detailed in Appendix B.5.

### S32 · Effect of policy adaptation.

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS3.SSS0.Px2)

Holding the world model, scheduler, and delay calibration fixed, updating only

the VLA on world-model forecasts raises the across-delay macro average from

55.91\% to 63.17\% across d=1 – 4 , with positive task-level gains across

all three seeds in Appendix C.3.

With GR00T-N1.6 (NVIDIA et al. 2025), adaptation also raises the macro average at every delay while

some difficulty groups decline, as reported in

Table 6. The gain thus reflects aggregate compatibility with predicted images rather

than uniform improvement per group.

### S33 · Multi-horizon versus horizon-specific training.

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS3.SSS0.Px3)

Under a matched data budget, one shared multi-horizon predictor improves PSNR

by 1.74 – 2.80\,\mathrm{dB} and SSIM by 0.0036 – 0.0094 over six

horizon-specific models, as shown in Table 7.

One checkpoint therefore serves every scheduler horizon while outperforming

dedicated models at each, though longer forecasts remain harder,

as illustrated in Figure 7.

### S34 · 5.4 Inference Efficiency

[原文定位](https://arxiv.org/html/2612.17132v2#S5.SS4)

In Table 4, the full acceleration pipeline cuts

image-to-image latency from 4178.7 to 31.3\,\mathrm{ms} for a

133.5\times speedup, while raising PSNR from 34.43 to 37.33\,\mathrm{dB}

and SSIM from 0.959 to 0.981 . Remaining below half of the 64\,\mathrm{ms}

VLA latency keeps the required forecast horizon short. Under the same adapted

VLA and Meta-World protocol over d=1 – 4 , the 31.3\,\mathrm{ms} student

reaches 63.17\% macro success, closely matching the 63.40\% achieved by the

4.18\,\mathrm{s} teacher.

Configuration

Latency

(ms) \downarrow

PSNR

(dB) \uparrow

SSIM \uparrow

Base world model

4178.7

34.4253

0.9589

+ No classifier-free guidance

2259.7

34.6639

0.9598

+ DMD2 distillation

127.4

35.1295

0.9637

+ LightVAE

96.2

37.3378

0.9807

+ Full-graph compilation

42.9

37.3296

0.9807

+ Source-only encoding

34.9

37.3297

0.9807

+ Selective decoding

31.3

37.3296

0.9807

Table 4: Acceleration ablation on an NVIDIA RTX 4090. Rows from DMD2 onward use

one denoising step, with PSNR and SSIM measured against real future frames.

### S35 · 6 Limitations

[原文定位](https://arxiv.org/html/2612.17132v2#S6)

Co-deploying the world model and VLA increases GPU memory requirements, which

may complicate deployment on resource-constrained edge devices, and model

compression or memory-efficient co-deployment could help extend the framework

to such platforms. Conditioning the world model on a single visual frame also

limits explicit velocity perception for independently moving objects, while

longer forecast horizons can accumulate prediction error. Multi-frame history or streaming KV caches offer a promising direction for

richer motion cues under tight latency budgets.

### S36 · 7 Conclusion

[原文定位](https://arxiv.org/html/2612.17132v2#S7)

We introduce a new paradigm for real-time VLA execution that shifts asynchronous

control from compensating for stale frames to aligning perception with action

execution. Realizing this paradigm through fast world-model foresight, we show

that visual prediction in the real-time loop is already practical and yields

strong gains under staleness. Because it decouples foresight from the policy

backbone, this paradigm holds broad potential and will continue to benefit as

world models grow faster, sharper, and physically grounded.

### S37 · Acknowledgments

[原文定位](https://arxiv.org/html/2612.17132v2#Sx1)

This work is supported by the National Natural Science Foundation of China (Grant No. 92467204, 62472249, and 62402264), and the Shenzhen Science and Technology Program (Grant No. JCYJ20220818101014030 and KJZD20240903102300001).

### S38 · References

[原文定位](https://arxiv.org/html/2612.17132v2#bib)

Ali et al. (2025)

A. Ali, J. Bai, M. Bala, Y. Balaji, A. Blakeman, T. Cai, J. Cao, T. Cao, E. Cha, Y. Chao, et al.

World simulation with video foundation models for Physical AI.

External Links: 2511.00062

Cited by: §4.2.

Barcellona et al. (2025)

L. Barcellona, A. Zadaianchuk, D. Allegro, S. Papa, S. Ghidoni, and E. Gavves

Dream to manipulate: compositional world models empowering robot imitation learning with imagination.

In International Conference on Learning Representations,

Vol. 2025, pp. 56729–56763.

Cited by: §1,

§2.

Black et al. (2025a)

K. Black, M. Galliker, and S. Levine

Real-time execution of action chunking flow policies.

Advances in Neural Information Processing Systems 38, pp. 33383–33407.

Cited by: §1,

§1,

§2,

§3,

§3,

§4.1,

§5.1,

§5.1.

Black et al. (2025b)

K. Black, A. Z. Ren, M. Equi, and S. Levine

Training-time action conditioning for efficient real-time chunking.

External Links: 2512.05964

Cited by: §1,

§1,

§2,

§5.1.

Chen et al. (2026)

J. Chen, K. Wang, K. Chen, S. Chen, F. Gao, W. Tang, Z. Li, W. Liu, Z. Yao, B. Li, et al.

LaWAM: latent world action models for efficient dynamics-aware robot policies.

External Links: 2606.15768

Cited by: §2,

§4.4.

Chi et al. (2025)

X. Chi, K. Ge, J. Liu, S. Zhou, P. Jia, Z. He, Y. Liu, T. Li, L. Han, S. Han, S. Zhang, and Y. Guo

MinD: learning a dual-system world model for real-time planning and implicit risk analysis.

External Links: 2506.18897

Cited by: §4.4.

Cui et al. (2026)

H. Cui, L. Cao, K. Ji, Y. Meng, and Z. Wang

The illusion of success: why valid demonstrations break visuomotor policies.

External Links: 2612.10781

Cited by: §1.

Finn and Levine (2017)

C. Finn and S. Levine

Deep visual foresight for planning robot motion.

In 2017 IEEE International Conference on Robotics and Automation (ICRA),

pp. 2786–2793.

Cited by: §2.

Gao et al. (2026)

S. Gao, W. Liang, K. Zheng, A. Malik, S. Ye, S. Yu, W. Tseng, Y. Dong, K. Mo, C. Lin, et al.

DreamDojo: a generalist robot world model from large-scale human videos.

External Links: 2602.06949

Cited by: §A.1.

Gao and Xu (2026)

Y. Gao and X. Xu

Fast LeWorldModel.

External Links: 2606.26217

Cited by: §B.4,

§2.

Hu et al. (2025)

Y. Hu, Y. Guo, P. Wang, X. Chen, Y. Wang, J. Zhang, K. Sreenath, C. Lu, and J. Chen

Video prediction policy: a generalist robot policy with predictive visual representations.

In International Conference on Machine Learning,

pp. 24328–24346.

Cited by: §2.

Ji et al. (2026a)

K. Ji, Y. Meng, H. Cui, Y. Li, J. Zhou, S. Hua, L. Chen, and Z. Wang

Block-wise adaptive caching for accelerating diffusion policy.

In International Conference on Learning Representations,

Cited by: §2.

Ji et al. (2026b)

K. Ji, Y. Meng, J. Zhou, Y. Li, C. Tang, and Z. Wang

Test-time sparsity for extreme fast action diffusion.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,

Cited by: §2.

Ji et al. (2026c)

K. Ji, J. Zhou, Y. Meng, Y. Li, H. Cui, and Z. Wang

Sparse ActionGen: accelerating diffusion policy with real-time pruning.

In International Conference on Machine Learning,

Cited by: §2.

Kim et al. (2024)

M. J. Kim, K. Pertsch, S. Karamcheti, T. Xiao, A. Balakrishna, S. Nair, R. Rafailov, E. Foster, G. Lam, P. Sanketi, et al.

OpenVLA: an open-source vision-language-action model.

In Conference on Robot Learning,

pp. 2679–2713.

Cited by: §1.

Li et al. (2026a)

L. Li, Q. Zhang, Y. Luo, S. Yang, R. Wang, F. Han, M. Yu, Z. Gao, N. Xue, X. Zhu, Y. Shen, and Y. Xu

Causal world modeling for robot control.

External Links: 2601.21998

Cited by: §2.

Li et al. (2026b)

W. Li, P. Jia, Y. Ma, X. Jiang, T. Jiang, S. Sun, Y. Li, X. Wen, H. Hong, Z. Liu, et al.

FoMoVLA: bridging visual foresight and motion guidance for vision-language-action models.

External Links: 2607.14739

Cited by: §2.

Li et al. (2026c)

Y. Li, J. Feng, Y. Meng, K. Ji, C. Tang, J. Fan, X. Wen, J. Li, W. Zhu, S. Xia, X. Wang, and Z. Wang

TS-DP: reinforcement speculative decoding for temporal adaptive diffusion policy acceleration.

IEEE Transactions on Multimedia.

Cited by: §2.

Li et al. (2026d)

Y. Li, H. Liu, K. Ji, Y. Meng, J. Fan, Y. Wang, S. Qin, C. Wu, S. Xia, and Z. Wang

ElegantVLA: learning when to think for efficient vision-language-action models.

In Advances in Neural Information Processing Systems,

Cited by: §2.

Li et al. (2026e)

Y. Li, Y. Meng, Z. Sun, K. Ji, C. Tang, J. Fan, X. Ma, S. Xia, Z. Wang, and W. Zhu

SP-VLA: a joint model scheduling and token pruning approach for VLA model acceleration.

In International Conference on Learning Representations,

Cited by: §2.

Liang et al. (2026)

Y. Liang, X. Wang, K. Wang, S. Wang, X. Peng, H. Chen, D. K. H. Chua, and P. Vadakkepat

Adaptive action chunking at inference-time for vision-language-action models.

External Links: 2604.04161

Cited by: §2.

Liu et al. (2026a)

H. Liu, Y. Li, K. Ji, X. Chen, H. Cui, Y. Shen, Y. Meng, C. Wu, J. Jiang, B. Li, and Z. Wang

RealtimeWAM: how fast can I run my world action model?.

External Links: 2610.10079

Cited by: §2.

Liu et al. (2023)

X. Liu, C. Gong, and Q. Liu

Flow straight and fast: learning to generate and transfer data with rectified flow.

In International Conference on Learning Representations,

Cited by: §4.2.

Liu et al. (2026b)

Y. Liu, H. Yu, J. Zhao, B. Li, D. Zhang, M. Li, W. Wu, Y. Hu, J. Xie, J. Guo, et al.

Learning native continuation for action chunking flow policies.

External Links: 2602.12978

Cited by: §2.

Liu et al. (2026c)

Y. Liu, J. Fan, S. Li, Y. Xie, X. Zhang, and W. Ding

PACT-WAM: predicting actions and visual foresight with compact temporal encoding for robot manipulation.

External Links: 2602.15882

Cited by: §2.

Lu et al. (2026)

Y. Lu, Z. Liu, X. Fan, Z. Yang, J. Hou, J. Li, K. Ding, and H. Zhao

FASTER: rethinking real-time flow VLAs.

External Links: 2603.19199

Cited by: §1,

§2,

§3.

Matthews et al. (2025)

M. Matthews, M. Beukman, C. Lu, and J. Foerster

Kinetix: investigating the training of general agents through open-ended physics-based control tasks.

In International Conference on Learning Representations,

Vol. 2025, pp. 58515–58564.

Cited by: §5.1.

NVIDIA et al. (2025)

NVIDIA, J. Bjorck, F. Castañeda, N. Cherniadev, X. Da, R. Ding, L. Fan, Y. Fang, D. Fox, F. Hu, et al.

GR00T N1: an open foundation model for generalist humanoid robots.

External Links: 2503.14734

Cited by: §5.3.

Physical Intelligence et al. (2025)

Physical Intelligence, K. Black, N. Brown, J. Darpinian, K. Dhabalia, D. Driess, A. Esmail, M. Equi, C. Finn, N. Fusai, et al.

\pi_{0.5} : A vision-language-action model with open-world generalization.

External Links: 2504.16054

Cited by: §5.1.

Shukor et al. (2025)

M. Shukor, D. Aubakirova, F. Capuano, P. Kooijmans, S. Palma, A. Zouitine, M. Aractingi, C. Pascal, M. Russi, A. Marafioti, et al.

SmolVLA: a vision-language-action model for affordable and efficient robotics.

External Links: 2506.01844

Cited by: §5.1.

Syed et al. (2026)

S. N. Syed, A. Jakobsson, H. Hao, and J. Ichnowski

Intercepting the future: latent-space predictive world model for dynamic VLA manipulation.

External Links: 2606.02486

Cited by: §B.6,

Table 13,

§5.2.

Tang et al. (2025)

J. Tang, Y. Sun, Y. Zhao, S. Yang, Y. Lin, Z. Zhang, J. Hou, Y. Lu, Z. Liu, and S. Han

VLASH: real-time VLAs via future-state-aware asynchronous inference.

External Links: 2512.01031

Cited by: §1,

§1,

§2,

§3,

§4.1,

§5.1,

§5.1.

Wan et al. (2025)

T. Wan, A. Wang, B. Ai, B. Wen, C. Mao, C. Xie, D. Chen, F. Yu, H. Zhao, J. Yang, et al.

Wan: open and advanced large-scale video generative models.

External Links: 2503.20314

Cited by: §4.3.

Wang et al. (2026a)

H. Wang, G. Zhang, Y. Yan, Y. Shang, R. R. Kompella, and G. Liu

Real-time robot execution with masked action chunking.

External Links: 2601.20130

Cited by: §1,

§1,

§2,

§3,

§5.1,

§5.1.

Wang et al. (2026b)

S. Wang, K. Ji, D. Wang, and F. Cheng

Evolving cache schedules for fast diffusion policy inference.

In Chinese Conference on Pattern Recognition and Computer Vision (PRCV),

Cited by: §2.

Wei et al. (2026)

H. Wei, X. Xu, Z. Cheng, H. Yin, A. Ma, B. Yu, J. Zhou, and J. Lu

F2F-AP: flow-to-future asynchronous policy for real-time dynamic manipulation.

External Links: 2604.02408

Cited by: §B.6,

Table 13,

§2,

§5.2.

Wu et al. (2022)

P. Wu, A. Escontrela, D. Hafner, K. Goldberg, and P. Abbeel

DayDreamer: world models for physical robot learning.

In Conference on Robot Learning,

pp. 2226–2240.

Cited by: §1,

§2.

Yang et al. (2026)

Z. Yang, Q. Wang, Y. Wang, X. Guo, B. Yu, S. Liu, J. Xu, H. Dong, and M. Li

EagleVLA: towards onboard real-time robot control via foresight-aligned asynchronous inference.

External Links: 2607.12659

Cited by: §B.6,

Table 13,

§2,

§3,

§5.2.

Yin et al. (2024)

T. Yin, M. Gharbi, T. Park, R. Zhang, E. Shechtman, F. Durand, and W. T. Freeman

Improved distribution matching distillation for fast image synthesis.

In Advances in Neural Information Processing Systems,

Vol. 37, pp. 47455–47487.

Cited by: §D.3,

§E.3,

§4.3.

Yu et al. (2020)

T. Yu, D. Quillen, Z. He, R. Julian, K. Hausman, C. Finn, and S. Levine

Meta-World: a benchmark and evaluation for multi-task and meta reinforcement learning.

In Conference on Robot Learning,

pp. 1094–1100.

Cited by: §5.1.

Zhang et al. (2026)

Z. Zhang, S. Yang, Q. Hu, L. J. Huang, J. Hou, Y. Sun, Y. Lu, and S. Han

ForeAct: steering your VLA with efficient visual foresight planning.

External Links: 2602.12322

Cited by: §2.

Zhao et al. (2024)

W. Zhao, J. Chen, Z. Meng, D. Mao, R. Song, and W. Zhang

VLMPC: vision-language model predictive control for robotic manipulation.

In Robotics: Science and Systems (RSS),

Cited by: §2.

Zhu et al. (2026)

Y. Zhu, Y. Chen, Z. Yang, Y. Hu, and X. Chen

DEFLECT: temporal counterfactual preference learning for delay-robust asynchronous VLAs.

External Links: 2605.19294

Cited by: §1,

§2,

§3.

Zitkovich et al. (2023)

B. Zitkovich, T. Yu, S. Xu, P. Xu, T. Xiao, F. Xia, J. Wu, P. Wohlhart, S. Welker, A. Wahid, et al.

RT-2: vision-language-action models transfer web knowledge to robotic control.

In Conference on Robot Learning,

pp. 2165–2183.

Cited by: §1.

### S39 · Organization.

[原文定位](https://arxiv.org/html/2612.17132v2#A0.SS0.SSS0.Px1)

We evaluate transferability across world models and VLA backbones in

Appendix A, analyze world-model design choices in

Appendix B, report Meta-World statistical analyses in

Appendix C, and detail experimental protocols and

training pipelines in Appendices D

and E.

### S40 · Appendix A Transferability Analysis

[原文定位](https://arxiv.org/html/2612.17132v2#A1)

We evaluate how WM4VLA transfers beyond our main Meta-World pairing of

Cosmos-Predict2.5-2B and \pi_{0.5} by substituting one component at a time

under the same evaluation protocol. Appendix A.1

replaces the world model with DreamDojo while retaining \pi_{0.5} , and

Appendix A.2 retains Cosmos-Predict2.5-2B

while replacing \pi_{0.5} with GR00T-N1.6.

### S41 · A.1 World-Model Capability Transfer

[原文定位](https://arxiv.org/html/2612.17132v2#A1.SS1)

We test whether capabilities acquired through broader action-aware world-model

pretraining transfer to downstream control. We transfer WM4VLA from

Cosmos-Predict2.5-2B to DreamDojo (Gao et al. 2026) while retaining the same

Meta-World post-training and forecast-then-act deployment procedure. DreamDojo

is initialized from Cosmos-Predict2.5 and subsequently pretrained on human

interaction videos using latent-action conditioning.

d

World Model

Easy

Med.

Hard

V. Hard

Macro Avg.

Frozen VLA (WM4VLA)

1

Cosmos

73.09

55.76

58.89

48.00

58.93

DreamDojo

75.71

56.36

65.00

52.00

62.27

2

Cosmos

73.79

54.85

54.44

43.33

56.61

DreamDojo

73.93

47.27

53.33

50.00

56.13

3

Cosmos

67.14

41.82

62.78

49.33

55.27

DreamDojo

70.00

45.45

68.33

46.00

57.45

4

Cosmos

68.57

46.36

51.67

44.67

52.82

DreamDojo

71.43

60.00

50.00

50.00

57.86

Avg.

Cosmos

70.65

49.70

56.95

46.33

55.91

DreamDojo

72.77

52.27

59.17

49.50

58.43

Adapted VLA (WM4VLA+)

1

Cosmos

77.98

58.48

74.44

57.33

67.06

DreamDojo

79.29

58.18

78.33

56.00

67.95

2

Cosmos

75.00

61.82

67.78

58.00

65.65

DreamDojo

77.14

57.27

66.67

50.00

62.77

3

Cosmos

71.55

51.52

65.56

55.33

60.99

DreamDojo

77.50

53.64

70.00

38.00

59.78

4

Cosmos

72.74

51.52

65.56

46.00

58.95

DreamDojo

75.00

52.73

76.67

38.00

60.60

Avg.

Cosmos

74.32

55.83

68.33

54.17

63.17

DreamDojo

77.23

55.46

72.92

45.50

62.78

Table 5: Meta-World success (%) after transferring WM4VLA from the

Cosmos-Predict2.5-2B (Cosmos) world model to DreamDojo at four VLA inference

delays. Each two-row group compares world models under a fixed policy variant.

The best value of each pairwise comparison is highlighted. Avg. averages each difficulty group across delays; the macro average is the

unweighted mean over four difficulty groups and is computed before rounding.

World-model capability transfer improves downstream control when the VLA is

held fixed. In Table 5, transferring from

Cosmos-Predict2.5-2B to DreamDojo raises the across-delay macro average from

55.91\% to 58.43\% , improving at three of the four delay settings. Across

delays, Easy rises from 70.65\% to 72.77\% , Medium from 49.70\% to

52.27\% , Hard from 56.95\% to 59.17\% , and Very Hard from 46.33\% to

49.50\% . The broader action-aware pretraining of DreamDojo therefore carries

into downstream control.

After policy adaptation, the two world models reach comparable macro averages,

63.17\% versus 62.78\% , with DreamDojo raising Hard success from 68.33\%

to 72.92\% while trailing on Very Hard, 45.50\% versus 54.17\% , as

switching the world model also shifts the forecast distribution used during

adaptation.

### S42 · A.2 Generalization Across VLA Backbones

[原文定位](https://arxiv.org/html/2612.17132v2#A1.SS2)

We next test generalization across VLA backbones by replacing \pi_{0.5} with

GR00T-N1.6,11

1

https://research.nvidia.com/labs/gear/gr00t-n1˙6/

the VLA model from NVIDIA for generalist humanoid robots. GR00T-N1.6 combines a

vision-language module with a diffusion-transformer action head, making it

architecturally distinct from \pi_{0.5} .

Method

Easy

Med.

Hard

V. Hard

Macro Avg.

Base policy (no delay)

72.50

50.91

41.67

44.00

52.27

VLA Inference Delay d=1

RTC

58.10

16.97

12.22

15.33

25.66

VLASH

63.81

20.30

20.00

23.33

31.86

WM4VLA

64.64

40.00

32.22

48.00

46.22

WM4VLA+

67.86

33.33

40.00

46.00

46.80

VLA Inference Delay d=2

RTC

59.88

17.88

14.45

14.00

26.55

VLASH

64.16

21.82

20.55

34.67

35.30

WM4VLA

61.55

38.79

36.11

44.67

45.28

WM4VLA+

65.71

34.55

40.00

47.33

46.90

VLA Inference Delay d=3

RTC

56.07

15.15

6.11

17.33

23.67

VLASH

64.76

16.36

20.56

38.67

35.09

WM4VLA

61.79

36.66

31.67

34.67

41.20

WM4VLA+

62.86

35.76

30.56

42.00

42.79

VLA Inference Delay d=4

RTC

55.83

16.97

10.42

12.00

23.80

VLASH

61.79

17.88

20.55

41.33

35.39

WM4VLA

58.45

32.72

30.55

40.00

40.43

WM4VLA+

62.14

33.94

35.56

44.00

43.91

Table 6: Meta-World success (%) with GR00T-N1.6 as the VLA under the

10-trial-per-task protocol. Group headers give the VLA inference delay. The

macro average is the unweighted mean over four difficulty groups, and

Base policy (no delay) denotes the same Meta-World-adapted GR00T-N1.6

policy evaluated without injected delay.

Shading marks best and second-best results.

Table 6 compares RTC, VLASH,

WM4VLA, and WM4VLA+ with GR00T-N1.6 as the VLA, with

results averaged over seeds 0,1,2 . Across all tested delays, the two

WM4VLA variants occupy the top two positions in macro average, with

WM4VLA+ ranking first and WM4VLA second, followed by

VLASH and RTC. Across d=1 – 4 , WM4VLA+ reaches

42.79\% – 46.90\% macro success, compared with 31.86\% – 35.39\% for

VLASH and 40.43\% – 46.22\% for frozen WM4VLA, with the

largest adaptation gain at d=4 . Together with the \pi_{0.5} results, these

comparisons confirm that adaptation complements execution-time forecasting and

that the forecast-then-act scheduling principle transfers across

architecturally distinct VLA backbones.

### S43 · Appendix B World-Model Design Analysis

[原文定位](https://arxiv.org/html/2612.17132v2#A2)

Execution-aligned scheduling depends on both the forecast horizon, which fixes

when the next action chunk begins, and the committed action prefix, which

specifies what the controller executes before that boundary. Below, we analyze

multi-horizon training, action and horizon conditioning, action-prefix

formulations, visual-forecast isolation, foresight baselines, and the

relationship between world-model fidelity and downstream VLA performance.

### S44 · B.1 Multi-Horizon Forecasting

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS1)

Multi-horizon training lets one predictor serve every scheduler horizon. We

compare this shared model against six horizon-specific models under a matched

per-horizon data budget and track its convergence over training.

### S45 · Per-Horizon Breakdown.

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS1.SSS0.Px1)

Table 7 reports per-horizon PSNR and SSIM under the

matched data budget. The shared model outperforms the dedicated models on both

metrics at every horizon, showing that joint training improves both short-range

fidelity and long-range coverage.

PSNR ( \uparrow )

SSIM ( \uparrow )

Forecast Horizon

Multi-horizon

Horizon-specific

Multi-horizon

Horizon-specific

h=1

38.4753

36.7360

0.9832

0.9796

h=2

37.8439

36.1040

0.9820

0.9771

h=3

37.3862

34.5991

0.9809

0.9734

h=4

36.9518

34.5207

0.9796

0.9702

h=5

36.5775

34.2675

0.9785

0.9714

h=6

36.1238

33.3191

0.9771

0.9677

Table 7: Multi-horizon training versus a separate horizon-specific model at

each forecast horizon h . The best value of each pairwise comparison is highlighted.

### S46 · Training Convergence across Forecast Horizons.

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS1.SSS0.Px2)

Figure 7 tracks the multi-horizon teacher model over

training. PSNR and SSIM improve at all six horizons, so the shared model learns

short- and long-range forecasts concurrently, although longer-range prediction

remains consistently harder.

Figure 7: World-model forecast quality over training for forecast horizons

h\in\{1,\ldots,6\} .

### S47 · B.2 Ablations on Action Conditioning

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS2)

Action conditioning makes each forecast specific to the planned robot motion.

We isolate its effect by removing only action tokens from cross-attention while

keeping the source image, task text, and horizon conditioning fixed.

### S48 · Effect of Action Conditioning.

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS2.SSS0.Px1)

In Table 8, removing action tokens lowers

PSNR by 5.60 – 9.91\,\mathrm{dB} and SSIM by 0.0213 – 0.0529 at every

horizon. Both gaps are narrowest at the intermediate horizon h=3 and widen

toward either end of the range, with the largest SSIM gap at the longest

horizon h=6 . Without action information, the same observation can

correspond to multiple possible futures, forcing the model to average over

incompatible dynamics.

PSNR ( \uparrow )

SSIM ( \uparrow )

Forecast Horizon

w/ Action

w/o Action

w/ Action

w/o Action

h=1

38.4753

28.5667

0.9832

0.9364

h=2

37.8439

30.5036

0.9820

0.9512

h=3

37.3862

31.7842

0.9809

0.9596

h=4

36.9518

31.1154

0.9796

0.9554

h=5

36.5775

28.9440

0.9785

0.9405

h=6

36.1238

26.9461

0.9771

0.9242

Avg.

37.2264

29.6434

0.9802

0.9446

Table 8: Forecast quality with and without action conditioning across different

forecast horizons. The best value of each pairwise comparison is highlighted.

### S49 · B.3 Ablations on Explicit Horizon Embedding

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS3)

We ablate the explicit horizon embedding while keeping all other conditioning

fixed. In Table 9, explicit horizon

conditioning improves every evaluated horizon, raising PSNR by

0.20 – 1.13\,\mathrm{dB} and SSIM by 0.0004 – 0.0039 .

PSNR ( \uparrow )

SSIM ( \uparrow )

Forecast Horizon

w/ Horizon

w/o Horizon

w/ Horizon

w/o Horizon

h=1

38.4753

38.2724

0.9832

0.9828

h=2

37.8439

37.2938

0.9820

0.9805

h=3

37.3862

36.5087

0.9809

0.9782

h=4

36.9518

35.9510

0.9796

0.9763

h=5

36.5775

35.4984

0.9785

0.9748

h=6

36.1238

34.9906

0.9771

0.9732

Avg.

37.2264

36.4192

0.9802

0.9776

Table 9: Forecast quality with and without horizon conditioning across different

forecast horizons. The best value of each pairwise comparison is highlighted.

### S50 · Conditioning Designs.

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS4.SSS0.Px1)

We compare two ways to represent the committed action prefix. The default

Masked design predicts one requested horizon per forward pass, storing

its prefix in six fixed slots and masking unused slots. The alternative

Causal design feeds the complete sequence [a_{1},\ldots,a_{6}] and

predicts all six horizon-specific futures [F_{1},\ldots,F_{6}] in one forward

pass alongside the source observation O , with each F_{h} self-attending only

to O and itself and cross-attending causally to the task text and

a_{1:h} (Gao and Xu 2026). Causal shares the action encoder and horizon

modulation with Masked while avoiding padded slots, changing both the output

layout and cross-attention normalization.

Table 10 shows that Masked outperforms Causal at

every horizon on both PSNR and SSIM, raising mean PSNR from 33.0801 to

37.2264\,\mathrm{dB} and mean SSIM from 0.9656 to 0.9802 . The PSNR margin

widens from 2.8100\,\mathrm{dB} at h=1 to 5.0791\,\mathrm{dB} at h=6 ,

and the SSIM margin grows from 0.0067 to 0.0219 , showing that single-target

Masked prediction achieves substantially stronger fidelity, especially at longer

horizons.

Figure 8: Causal action-prefix cross-attention mask.

Rows denote visual queries [O,F_{1},\ldots,F_{6}] and columns denote task-text

and action keys [\mathrm{T},A_{1},\ldots,A_{6}] . The observation query O

attends only to task text, each future query F_{h} attends to task text and

A_{1:h} , and later keys A_{h+1:6} are masked with -\infty to predict all

six horizons causally in one pass.

PSNR ( \uparrow )

SSIM ( \uparrow )

Forecast Horizon

Masked

Causal

Masked

Causal

h=1

38.4753

35.6653

0.9832

0.9765

h=2

37.8439

34.4866

0.9820

0.9725

h=3

37.3862

33.0513

0.9809

0.9664

h=4

36.9518

32.4207

0.9796

0.9631

h=5

36.5775

31.8120

0.9785

0.9597

h=6

36.1238

31.0447

0.9771

0.9552

Avg.

37.2264

33.0801

0.9802

0.9656

Table 10: Forecast quality for the single-target Masked and multi-target Causal conditioning designs across different forecast horizons. The best value of each pairwise comparison is highlighted.

### S51 · Downstream Policy Performance.

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS4.SSS0.Px2)

We next examine whether the forecast-quality difference translates into control

performance. This comparison uses the adapted VLA throughout.

Table 11 shows that Masked achieves a higher

macro average at every delay and raises the across-delay macro success rate

from 54.16\% to 63.78\% . It also outperforms Causal in 13 of the 16

delay–difficulty pairs, with its largest difficulty-wise average improvement

on Very Hard tasks, rising from 40.00\% to 55.00\% . Thus, the

forecast-fidelity advantage of Masked consistently carries over to downstream

policy execution.

d

Design

Easy

Med.

Hard

V. Hard

Macro Avg.

1

Masked

79.64

56.36

71.67

48.00

63.92

Causal

73.21

57.27

60.00

36.00

56.62

2

Masked

75.71

61.82

75.00

66.00

69.63

Causal

71.79

55.45

51.67

38.00

54.23

3

Masked

72.50

50.91

65.00

60.00

62.10

Causal

74.64

32.73

60.00

42.00

52.34

4

Masked

70.71

54.55

66.67

46.00

59.48

Causal

66.79

36.36

66.67

44.00

53.45

Avg.

Masked

74.64

55.91

69.59

55.00

63.78

Causal

71.61

45.45

59.59

40.00

54.16

Table 11: Meta-World success (%) of the adapted VLA when using Masked or Causal action conditioning at four inference delays. Each two-row group compares the designs under a fixed inference delay. The best value of each pairwise comparison is highlighted. Avg. averages each difficulty group across delays; the macro average is the

unweighted mean over four difficulty groups and is computed before rounding.

Masked also predicts only the single horizon requested by the scheduler,

matching our acceleration pipeline in Table 4,

whereas Causal denoises all six futures despite consuming only one. We adopt

Masked across our main experiments.

### S52 · B.5 Isolating Visual Forecasting

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS5)

To isolate the effect of execution-time visual forecasting, we hold the frozen

policy, execution horizon, and scheduler fixed and vary only the observation

passed to the VLA. Under the stale baseline, the policy receives the delayed

observation o_{t-h} from when forecasting begins. Under WM4VLA, it

receives the forecast \hat{o}_{t} . Under the oracle upper bound, the simulator

rolls the committed action prefix forward by h steps from a saved state to

render the true future observation o_{t} before restoring the simulator state.

Table 12 summarizes the results on Meta-World and

Kinetix. On Meta-World MT50 averaged over d=1 – 4 , replacing stale images

with WM4VLA forecasts raises macro success from 47.56\% to

55.91\% , compared with 60.53\% for oracle future images, recovering

64.4\% of the oracle gain. On Kinetix at d_{\pi}=8 averaged over

d_{\mathrm{WM}}=1 – 4 , forecasts raise the solve rate from 12.05\% with

stale states to 66.80\% against 87.59\% with oracle states. These controls

confirm that temporal alignment of the visual input accounts for a major share

of the improvement.

Benchmark / Setting

Stale

Forecast

Oracle

Meta-World MT50 ( d=1 – 4 macro)

47.56

55.91

60.53

Kinetix ( d_{\pi}=8 , d_{\mathrm{WM}}=1 – 4 )

12.05

66.80

87.59

Table 12: Controlled observation-isolation results (%) with fixed frozen policy,

schedule, and execution horizon, varying only between the stale input, the

WM4VLA forecast, and the oracle future frame.

### S53 · B.6 Comparison with Visual-Foresight Baselines

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS6)

We also compare WM4VLA+ against recent visual-foresight approaches for

delayed execution using the same \pi_{0.5} VLA backbone on Meta-World MT50

averaged over inference delays d=1 – 4 , accounting for forecasting overhead.

Table 13 reports the across-delay macro success

rates. WM4VLA+ achieves 63.17\% , outperforming F2F-AP (Wei et al. 2026)

at 58.92\% , AHEAD (Syed et al. 2026) at 34.39\% , and

EagleVLA (Yang et al. 2026) at 31.06\% . Unlike methods relying on

policy-specific latent features, WM4VLA+ supplies execution-aligned

RGB forecasts directly to the VLA and adapts it to predicted frames.

Method

Macro Avg. (%)

EagleVLA (Yang et al. 2026)

31.06

AHEAD (Syed et al. 2026)

34.39

F2F-AP (Wei et al. 2026)

58.92

WM4VLA+

63.17

Table 13: Visual-foresight baselines on Meta-World MT50 with the \pi_{0.5}

backbone, reporting macro success averaged over d=1 – 4 with forecasting

cost included. Shading marks best and second-best results.

### S54 · B.7 World-Model Quality and Downstream Performance

[原文定位](https://arxiv.org/html/2612.17132v2#A2.SS7)

To examine how world-model quality relates to downstream policy performance, we

evaluate five teacher checkpoints trained for 4,000, 8,000, 12,000, 16,000, and

20,000 updates. For each checkpoint, we pair mean PSNR over horizons h=1 – 6

with Meta-World VLA macro success averaged over delays d=1 – 4 .

As shown in Figure 9, world-model quality and

downstream task success increase monotonically. From 4,000 to 20,000 updates,

mean PSNR over h=1 – 6 rises from 34.51 to 35.45\,\mathrm{dB} while mean

VLA success over d=1 – 4 rises from 58.09\% to 65.37\% . Both metrics

induce the exact same checkpoint ranking, yielding Spearman \rho=1.00 with

exact two-sided p=0.017 , confirming that higher forecast fidelity consistently

translates into stronger downstream control.

Figure 9: Relationship between teacher world-model quality and downstream

VLA performance across five teacher checkpoints. World-model quality is

measured by PSNR averaged over horizons h=1 – 6 , and VLA performance is

measured by macro success rate averaged over delays d=1 – 4 (Spearman

\rho=1.00 , exact two-sided p=0.017 ).

### S55 · C.1 Multi-Seed Evaluation

[原文定位](https://arxiv.org/html/2612.17132v2#A3.SS1)

We repeat the evaluation of WM4VLA and WM4VLA+ using three

independent evaluation seeds ( 0 , 1 , and 2 ).

Table 14 reports the mean and sample standard

deviation across seeds. WM4VLA+ leads at every latency by margins exceeding the seed-level

standard deviation of either method, confirming consistent ordering across

seeds. Variability concentrates in Hard and Very Hard, which contain only 6 and 5

tasks.

Method

Delay

Easy

Medium

Hard

Very Hard

Macro Avg.

WM4VLA

d=1

73.09\pm 0.54

55.76\pm 1.89

58.89\pm 5.36

48.00\pm 2.00

58.93\pm 1.32

WM4VLA

d=2

73.79\pm 1.12

54.85\pm 5.01

54.44\pm 6.31

43.33\pm 9.87

56.61\pm 4.22

WM4VLA

d=3

67.14\pm 0.36

41.82\pm 3.28

62.78\pm 9.18

49.33\pm 9.87

55.27\pm 0.76

WM4VLA

d=4

68.57\pm 0.36

46.36\pm 3.28

51.67\pm 1.67

44.67\pm 6.11

52.82\pm 0.58

WM4VLA+

d=1

77.98\pm 1.61

58.48\pm 3.68

74.44\pm 3.47

57.33\pm 8.08

67.06\pm 2.74

WM4VLA+

d=2

75.00\pm 0.62

61.82\pm 0.91

67.78\pm 6.73

58.00\pm 7.21

65.65\pm 3.56

WM4VLA+

d=3

71.55\pm 1.35

51.52\pm 5.48

65.56\pm 4.19

55.33\pm 4.16

60.99\pm 2.61

WM4VLA+

d=4

72.74\pm 1.84

51.52\pm 5.25

65.56\pm 1.93

46.00\pm 6.00

58.95\pm 2.13

Table 14: Multi-seed Meta-World success rates (%). Each entry reports

mean \pm sample standard deviation over three evaluation seeds

( 0 , 1 , and 2 ). Macro Avg. is the unweighted mean over the four

difficulty groups.

### S56 · Statistical protocol.

[原文定位](https://arxiv.org/html/2612.17132v2#A3.SS2.SSS0.Px1)

We treat each of the 50 Meta-World tasks as one paired unit. For each method

and task, we average success rates across all four delays and three evaluation

seeds, compute paired differences between WM4VLA+ and WM4VLA,

and run a two-sided Wilcoxon signed-rank test discarding zero differences. We

report the matched-pairs rank-biserial correlation r_{\mathrm{rb}} and a 95%

bootstrap confidence interval over 100,000 resamples.

### S57 · Main result.

[原文定位](https://arxiv.org/html/2612.17132v2#A3.SS2.SSS0.Px2)

In Table 15, WM4VLA+ raises task-averaged

success from 61.97\% to 67.52\% , a mean paired gain of +5.55\% with a

95% bootstrap confidence interval of [2.53\%,8.72\%] . The Wilcoxon test

gives W=153.0 and p<0.001 , with a large task-level effect size of

r_{\mathrm{rb}}=0.608 . Unlike the difficulty-balanced macro averages reported

elsewhere, this task-level test weights all 50 tasks equally.

WM4VLA

WM4VLA+

\boldsymbol{\Delta}

95% CI

\boldsymbol{W}

\boldsymbol{p}

\boldsymbol{r_{\mathrm{rb}}}

61.97

67.52

+5.55

[2.53,\,8.72]

153.0

<0.001

0.608

Table 15: Task-level comparison of WM4VLA+ versus WM4VLA on

Meta-World MT50 (success rate, %). Per-task rates average across four delays

and three seeds. \Delta is the mean paired gain, the 95% CI uses 100,000

bootstrap resamples, and p uses a two-sided Wilcoxon test over n=50 tasks.

### S58 · C.3 Per-Seed Sensitivity Analysis

[原文定位](https://arxiv.org/html/2612.17132v2#A3.SS3)

Repeating the paired comparison separately for seeds 0 , 1 , and 2 yields

positive task-level gains on every seed, ranging from +4.20\% to +6.80\% in

Table 16, confirming consistency across

evaluation seeds.

Evaluation seed

Paired difference (%)

\boldsymbol{p}

0

+5.65

0.0139

1

+6.80

<0.001

2

+4.20

0.0191

Table 16: Per-seed paired comparison of WM4VLA+ versus WM4VLA,

reporting mean success-rate gain and two-sided Wilcoxon p -value for each

evaluation seed.

### S59 · D.1 Kinetix

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS1)

Kinetix exposes low-dimensional physical state rather than pixels, so the

world model predicts the state observation instead of RGB, while the

execution-aligned inference of Eq. (4) is

otherwise unchanged. Throughout, h denotes the forecast horizon, d_{\pi}

the policy delay, and d_{\mathrm{WM}} the world-model delay, all measured in

control steps.

### S60 · World-Model Training.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS1.SSS0.Px1)

A starting point is valid when the action prefix does not cross an episode

boundary. For every valid expert transition, the world model receives the

current observation o_{t} , the action prefix a_{t:t+h-1} , and the forecast

horizon h . During each epoch, the horizon is sampled independently for every

example and normalized following Eq. (8),

h\sim\mathcal{U}(\mathcal{F}_{\mathrm{WM}}),\quad\mathcal{F}_{\mathrm{WM}}=\{1,\ldots,12\},\quad D=12.

(12)

Observations and actions are normalized using statistics computed from up to

one million valid expert transitions. Let \bar{o} and \bar{a} denote the

normalized observation and action, respectively. The training objective is

\displaystyle\mathcal{L}_{\mathrm{WM}}

\displaystyle=\mathbb{E}\!\left[\frac{\bigl\|m_{\mathrm{env}}\odot\bigl(\hat{\bar{o}}_{t+h}-\bar{o}_{t+h}\bigr)\bigr\|_{2}^{2}}{\|m_{\mathrm{env}}\|_{1}}\right],

(13)

\displaystyle\hat{\bar{o}}_{t+h}

\displaystyle=\mathcal{W}_{\phi}(\bar{o}_{t},\bar{a}_{t:t+h-1},\bar{h}),

where m_{\mathrm{env}}=1-m_{\mathrm{robot}} masks out robot state dimensions.

Each action is concatenated with a validity indicator and projected into a

latent representation. Learned positional embeddings preserve the ordering

of the action prefix. Two temporal MLP-Mixer blocks exchange information

across action slots, after which masked attention pooling produces a

fixed-dimensional prefix representation. The encoded horizon is added to this

representation, concatenated with the current observation, and processed by

a four-layer MLP with a hidden dimension of 512.

The world model is trained for 55 epochs with a batch size of 4096, using

AdamW with a learning rate of 3\times 10^{-4} , weight decay of 10^{-4} ,

and global gradient clipping at 10. Five percent of valid rollout starts are

held out for validation, and we report the model with the lowest validation

loss.

### S61 · Frozen-Policy Evaluation with WM4VLA .

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS1.SSS0.Px2)

WM4VLA reuses the original task-specific behavior-cloning policies

without updating their parameters. Consider a replanning event at time t .

Because world-model computation takes d_{\mathrm{WM}} steps, the latest

observation available to the world model is o_{t-d_{\mathrm{WM}}} . The

action prefix supplied to the world model contains the d_{\mathrm{WM}}

actions already executed since that observation and the d_{\pi} actions

queued during policy inference. The world model therefore predicts the

environment state at time t+d_{\pi} over the forecast horizon

h=d_{\mathrm{WM}}+d_{\pi},

(14)

which is the step-aligned schedule of

Eq. (3).

The robot-related part of the future observation is obtained by propagating

the queued action prefix from the current robot state, playing the role of

the causally available state \tilde{s}_{t} in

Eq. (4). It is combined with the

world-model environment prediction before being passed to the frozen policy.

During the first d_{\mathrm{WM}} steps, action history is unavailable, so the

policy falls back to o_{t} .

### S62 · Multi-Horizon Offline Adaptation with WM4VLA+ .

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS1.SSS0.Px3)

To train WM4VLA+, we generate 200,000 examples per task, resulting in

2.4 million examples in total. Each example draws its horizon uniformly from

\{0\}\cup\mathcal{F}_{\mathrm{adapt}} , where

\mathcal{F}_{\mathrm{adapt}}=\mathcal{F}_{\mathrm{WM}} and the additional

value h=0 marks a delay-free example that keeps the real observation.

A source transition is valid only when both the action prefix and the target

action chunk remain within the same episode. For h>0 , the environment state

is predicted from (o_{t},a_{t:t+h-1},\bar{h}) , while the robot state is taken

from the expert trajectory at t+h . For h=0 , the original observation o_{t}

is used directly. We write \tilde{o}_{t+h} for the resulting policy input.

The target is an expert action chunk of length H=16 beginning at t+h ,

A_{t+h}=(a_{t+h},\ldots,a_{t+h+H-1}).

(15)

Each task-specific policy is initialized from the same behavior-cloning

weights used by WM4VLA. The policy is an MLP-Mixer flow-matching model

with a channel dimension of 256, a channel hidden dimension of 512, a token

hidden dimension of 64, and four Mixer blocks. The sampled horizon is not

explicitly provided to the policy.

Given Gaussian noise \epsilon\sim\mathcal{N}(0,I) and flow time

\tau\sim\mathcal{U}[0,1] , we construct

x_{\tau}=(1-\tau)\epsilon+\tau A

(16)

and optimize

\mathcal{L}_{\mathrm{FM}}=\mathbb{E}\left[\left\|v_{\theta}(x_{\tau},\tilde{o}_{t+h},\tau)-(A-\epsilon)\right\|_{2}^{2}\right].

(17)

We fine-tune for 32 epochs with per-task batch size 256, AdamW at learning rate

10^{-4} and weight decay 10^{-2} , 200 warm-up steps, and gradient clipping

at 10.

### S63 · Latency-Aware Execution.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS1.SSS0.Px4)

The policy produces an action chunk of length H=16 . At each replanning

event, d_{\pi} actions from the previously generated chunk remain queued.

For an execution horizon s , the agent executes these queued actions followed

by the first s-d_{\pi} new actions, subject to

\max(1,d_{\pi})\leq s\leq\min(H-d_{\pi},8).

(18)

The remaining new actions are shifted forward to form the queued prefix for

the next replanning event. Action chunks are sampled by drawing an initial

Gaussian action sequence and integrating the learned flow field using five

Euler steps.

### S64 · Metrics and Aggregation.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS1.SSS0.Px5)

Within each of the 2,048 parallel evaluation environments we score only the

first completed episode, so every environment contributes exactly one binary

solved indicator regardless of how quickly it terminates.

The execution-horizon plots report the solve rate as a function of s ,

grouped by policy latency. The latency plots use the dynamic execution rule

s=\max(d_{\pi},1) . Cross-method execution-horizon comparisons fix the policy

latency to one step. Baseline delay and WM4VLA policy delay share the horizontal axis, with

d_{\mathrm{WM}} reported separately.

### S65 · Experiment Hardware.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS1.SSS0.Px6)

Kinetix experiments are conducted on NVIDIA RTX 4090 GPUs (24 GB each) with two Intel Xeon Platinum 8563C CPUs. The server runs Ubuntu 24.04.3 LTS and uses Python 3.13.5, JAX 0.4.35, Flax 0.10.2, CUDA 12.8, and cuDNN 9.7.

### S66 · Tasks and Aggregation.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS2.SSS0.Px1)

The difficulty partition contains 28 Easy, 11 Medium, 6 Hard, and 5 Very Hard

tasks. For seeds 0,1,2 , we evaluate each task over 10 trials and average

success rates across seeds.

### S67 · Policies and Baselines.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS2.SSS0.Px2)

The delay-free reference row, labeled Pretrained (no delay) in the main

results, evaluates the same Meta-World-adapted \pi_{0.5} policy used in

the delayed frozen-policy comparisons, but without injected delay. The policy

is implemented with OpenPI,22

2

https://github.com/Physical-Intelligence/openpi

the open-source repository of Physical Intelligence for its \pi -series robot

policies. Within the frozen-policy group, Naive Async plans from the stale

observation and RTC additionally inpaints the uncommitted action-chunk tail.

Within the adapted-policy group, each method is retrained on the inputs it will

encounter at deployment, with Training-Time RTC and REMAC trained on continued

action prefixes, VLASH on propagated proprioceptive states, and

WM4VLA+ on world-model forecasts constructed as described in

Appendix E.4.

### S68 · Forecast Horizon from Measured Runtime.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS2.SSS0.Px3)

The forecast horizon is calibrated directly from measured runtime. We

evaluate the VLA delays d\in\{1,2,3,4\} of

Eq. (2). In our deployment, \pi_{0.5} inference takes

62.9\,\mathrm{ms} , while observation upload and action download take

approximately 0.2\,\mathrm{ms} and 0.6\,\mathrm{ms} , respectively, so one

VLA inference cycle takes \delta_{\mathrm{VLA}}=63.7\,\mathrm{ms} against

\delta_{\mathrm{WM}}=31.3\,\mathrm{ms} for one world-model prediction. A

d -step VLA delay corresponds to a control period

\Delta t=\delta_{\mathrm{VLA}}/d , so d_{\mathrm{WM}}=\lceil\rho d\rceil and

\displaystyle\rho

\displaystyle=\frac{\delta_{\mathrm{WM}}}{\delta_{\mathrm{VLA}}}=0.491,

(19)

\displaystyle h(d)

\displaystyle=\lceil(1+\rho)d\rceil=\lceil 1.491d\rceil.

This gives (d,h)\in\{(1,2),(2,3),(3,5),(4,6)\} , the tightest feasible horizon

h=h_{\min} of Eq. (3) at every setting.

### S69 · Forecasted Policy Input.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS2.SSS0.Px4)

Until the required observation and executed-action history is available, we

fall back to the current RGB observation. Afterwards, the world model predicts

the execution-time RGB observation from an earlier image and the intervening

executed actions.

### S70 · Training Hardware.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS2.SSS0.Px5)

Unless otherwise specified, visual-tokenizer distillation, teacher training,

few-step world-model distillation, and VLA adaptation are conducted on NVIDIA

A100-SXM4-80GB GPUs. All experiments are conducted on Ubuntu 22.04.5 LTS with

Linux kernel 5.15.0. Our software stack uses Python 3.10.19, PyTorch 2.6.0 with CUDA 12.4 and cuDNN

9.1.0, and custom CUDA extensions built with GCC/G++ 11.4.0.

### S71 · Task and Data.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS3.SSS0.Px1)

The robot observes a tennis ball moving on a conveyor, grasps it, and places

it into a target bowl. The two RGB views come from a fixed frontal Intel

RealSense D435i and a wrist-mounted D435i, and the arm is driven by Cartesian

impedance control.

We collect 200 teleoperated demonstrations containing 69,225 control steps,

with an average duration of 17.31 s per trajectory. Each demonstration

contains synchronized dual-view RGB observations, robot proprioception, and

Cartesian actions, paired with the instruction “Place the tennis ball into

the bowl.” The recorded action consists of end-effector translation,

axis-angle rotation, and a scalar gripper command. During training, axis-angle rotation is converted to a continuous 6D

representation, yielding the 10D action vector

a_{t}=[x_{t},y_{t},z_{t},r_{t}^{(1)},\ldots,r_{t}^{(6)},g_{t}]\in\mathbb{R}^{10}.

(20)

Before execution, the predicted action is converted back to the absolute

Cartesian command

(x,y,z,q_{x},q_{y},q_{z},q_{w},g) expected by the robot controller.

### S72 · Model Training.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS3.SSS0.Px2)

The real-world policy is initialized from a public \pi_{0.5} checkpoint

provided through OpenPI and adapted using the dual-view demonstrations. It

predicts an action chunk of length H=50 , corresponding to 2.5 s at the

20 Hz control frequency. We train the policy on 8 NVIDIA A100-80GB GPUs using

FSDP and a global batch size of 96. AdamW is used with a learning rate of

10^{-5} , weight decay 0.01, and 500 warm-up steps followed by cosine decay.

We deploy the model obtained after 9,000 optimization steps.

The world model follows the training pipeline of

Appendix E. Starting from

Cosmos-Predict2.5-2B, we post-train all parameters of the horizon-conditioned

teacher on the dual-view demonstrations to predict both camera views at

256\times 256 resolution over the forecast horizons

\mathcal{F}_{\mathrm{WM}}=\{1,\ldots,8\} , then distill the few-step student

with the distribution-matching component of DMD2 (Yin et al. 2024). The deployed

student uses the exponential-moving-average (EMA) weights at 30,000 steps.

World-model training runs on 4 A100-80GB GPUs with FSDP, global batch size 8,

and AdamW at learning rate 10^{-6} and weight decay 0.01.

### S73 · Latency-Aware Execution.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS3.SSS0.Px3)

All methods use the same policy and execute s=16 actions before

triggering the next policy request. Sync pauses execution until the next

action chunk becomes available. Naive Async continues executing the previous

chunk for a fixed d=3 steps and then begins executing the returned chunk at

its first action, without correcting for staleness. RTC estimates the elapsed steps and applies action inpainting to align the

returned chunk.

WM4VLA follows the same asynchronous execution protocol as the

baselines, with the world model and VLA evaluated serially at each policy

request. From the current observation o_{t} and the committed action prefix

a_{t:t+h-1} , the frozen student \mathcal{W}_{\phi_{S}} predicts the

observation \hat{o}_{t+h} expected when the new actions begin execution, and

the VLA then plans the chunk A_{t+h}\in\mathbb{R}^{H\times 10} from that

forecast and the propagated robot state \tilde{s}_{t+h} , as in

Eq. (4).

The robot continues executing the previously committed actions while this

forecast-then-act computation is performed. If additional steps elapse before the new chunk arrives, its stale prefix is

skipped at execution.

The horizon is initialized at h=3 and subsequently re-estimated online from

the number of 20 Hz controller ticks between the start of observation

processing and the arrival of the corresponding action chunk, so the estimate

reflects the delay experienced during closed-loop execution. The estimate is

not clamped. When it falls below

the initial three steps, the shorter prefix is handled directly by the masked

action-prefix construction of Eq. (6). On a single

NVIDIA RTX 4090, the warmed world-model forward pass takes 31.3\,\mathrm{ms} in

isolation.

### S74 · End-to-End Latency Breakdown.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS3.SSS0.Px4)

Table 17 measures full deployment latency from

observation preparation through model inference, communication, and action

deserialization.

The serial world-model prediction lengthens the path relative to Sync and

Naive Async, but WM4VLA still runs at less than half the latency of

RTC, whose action inpainting requires a longer denoising trajectory per

request. Controller timing separates the methods more sharply, as Naive Async,

RTC, and WM4VLA miss no deadlines, whereas synchronous execution

misses 27.24\% of scheduled 20 Hz controller slots while waiting for the

next action chunk.

Metric

Sync

Naive

Async

RTC

WM4VLA

End-to-End Latency (ms) \downarrow

Mean

109.33

106.08

341.18

144.71

Median

111.91

114.53

348.12

146.05

P95

125.20

128.85

403.19

157.74

P99

129.75

143.80

425.77

163.28

Selected Latency Components (ms)

Obs. processing

5.54

5.27

4.20

4.53

World model

–

–

–

31.30

VLA/backend

101.8

99.6

334.4

106.60

Communication

1.99

1.72

2.59

2.28

Observed Controller Timing

Deadline miss (%)

27.24

0.00

0.00

0.00

Table 17: End-to-end latency and component breakdown.

End-to-end latency is measured from observation processing to the first

corresponding controller action. Component rows report representative

processing, inference, and communication latency. The controller deadline

is 50 ms.

### S75 · Evaluation Protocol.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS3.SSS0.Px5)

We evaluate Sync, Naive Async, RTC, and WM4VLA over 50 trials each

using the same robot, policy, conveyor setting, and reset

procedure. A trial is successful only when the robot grasps the moving tennis

ball and places it into the target bowl. Success counts and completion times

are reported in Table 3.

### S76 · Trajectory Analysis.

[原文定位](https://arxiv.org/html/2612.17132v2#A4.SS3.SSS0.Px6)

For an executed end-effector position \mathbf{p}_{t} , we measure translation

relative to the initial pose as

e_{\mathrm{trans}}(t)=\left\|\mathbf{p}_{t}-\mathbf{p}_{0}\right\|_{2}.

(21)

For normalized orientation quaternions \mathbf{q}_{t} , the

corresponding rotation is measured using the quaternion geodesic angle

e_{\mathrm{rot}}(t)=2\arccos\left(\left|\mathbf{q}_{t}^{\top}\mathbf{q}_{0}\right|\right).

(22)

The solid curves in Figure 6 show the complete

raw samples from representative successful episodes without smoothing. The

shaded regions show the pointwise 10th–90th percentile over a separately

logged successful-trajectory subset. To form this band, trajectories are resampled onto a common progress axis

within each method without normalizing time across methods, keeping completion

times directly comparable.

### S77 · Pipeline Overview.

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS0.SSS0.Px1)

Training proceeds in the four stages summarized in

Table 18. Here, LightVAE refers to the public

LightX2V lightvaew2_1

model,33

3

https://huggingface.co/lightx2v/Autoencoders

which applies 75% channel pruning to the Wan2.1 VAE while retaining its

16-channel latent space.

The first stage adapts this visual tokenizer to Meta-World observations. A

horizon-conditioned teacher is then post-trained to predict the target

observation directly from the source image and committed action prefix. The

teacher is distilled into the few-step student \mathcal{W}_{\phi_{S}} using the

distribution-matching objective of DMD2, and the final stage adapts the VLA on

forecasts from this student.

Stage

Input

Output

Used by

LightVAE distillation

Robot videos

Tokenizer

Teacher, student

WM teacher

Image, actions, h

Multi-horizon teacher

Distillation

Distribution-matching distillation

Frozen teacher

Few-step student

Adaptation, rollout

VLA adaptation

Forecasted images

WM4VLA+

Adapted evaluation

Table 18: Stages of the Meta-World training pipeline.

### S78 · Dataset and Input Construction.

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS1.SSS0.Px1)

We train LightVAE on Meta-World MT50 stored as Parquet files following the

LeRobot v2.1 dataset schema,44

4

https://github.com/huggingface/lerobot

using the single-camera observation

observation.image and including all task indices.

The dataset is partitioned at the episode level, with 10\% of the episodes

held out using split seed 0 and the remaining 90\% used for training.

For each valid timestep t , we sample a discrete temporal offset

\ell\sim\mathcal{U}\{0,1,\ldots,8\},

(23)

and construct the five-frame pseudo-video

\displaystyle\mathbf{x}^{\mathrm{LV}}_{t,\ell}

\displaystyle=[I_{t},I_{t+\ell},I_{t+\ell},I_{t+\ell},I_{t+\ell}]

(24)

\displaystyle\in[0,1]^{5\times 3\times 256\times 256}.

Unlike the strictly positive forecast horizon h , \ell may equal zero.

Images are converted to RGB, bilinearly resized to 256\times 256 , and mapped

to [-1,1] before VAE encoding.

### S79 · Teacher and Student Models.

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS1.SSS0.Px2)

The teacher is the original, unpruned Wan2.1 VAE and remains frozen. The

student follows the LightX2V lightvaew2_1 architecture, whose

0.75 pruning rate scales the encoder and decoder hidden widths by 0.25 ,

and is initialized from its public pretrained weights.

Both models encode the input into a posterior mean and log-variance

(\boldsymbol{\mu},\log\boldsymbol{\sigma}^{2}) , and reconstruct

deterministically from the posterior mean.

### S80 · Distillation Objective.

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS1.SSS0.Px3)

Let (\boldsymbol{\mu}_{s},\mathbf{l}_{s}) and

(\boldsymbol{\mu}_{t},\mathbf{l}_{t}) denote the student and teacher latent

statistics, respectively, where

\mathbf{l}=\log\boldsymbol{\sigma}^{2} .

Let \hat{\mathbf{x}}_{s} and \hat{\mathbf{x}}_{t} be their corresponding

reconstructions. The complete training loss is

\displaystyle\mathcal{L}={}

\displaystyle\operatorname{MSE}\left(\boldsymbol{\mu}_{s},\boldsymbol{\mu}_{t}\right)+0.1\,\operatorname{MSE}\left(\mathbf{l}_{s},\mathbf{l}_{t}\right)

\displaystyle+\left\lVert\hat{\mathbf{x}}_{s}-\mathbf{x}\right\rVert_{1}+0.1\,\operatorname{MSE}\left(\hat{\mathbf{x}}_{s},\mathbf{x}\right)

\displaystyle+0.25\,\left\lVert\hat{\mathbf{x}}_{s}-\hat{\mathbf{x}}_{t}\right\rVert_{1}+10^{-6}\mathcal{L}_{\mathrm{KL}},

(25)

where

\mathcal{L}_{\mathrm{KL}}=-\frac{1}{2}\operatorname{mean}\left(1+\mathbf{l}_{s}-\boldsymbol{\mu}_{s}^{2}-\exp(\mathbf{l}_{s})\right).

(26)

All loss terms use mean reduction in float32 precision.

Setting

Value

Dataset

Meta-World MT50 (LeRobot v2.1)

Train / Val Split

90\% / 10\%

Input Resolution

256\times 256

Temporal Offset

\ell\sim\mathcal{U}\{0,1,\ldots,8\}

Teacher

Wan2.1 VAE (frozen)

Student

LightX2V lightvaew2_1 (16 latent ch.)

Distributed

8 GPUs, DDP

Global Batch Size

128

Training Steps

10,000

Precision / Seed

BFloat16 / 42

Optimizer / LR

AdamW / 1.0\times 10^{-4}

LR Scheduler

1,000-step warm-up, cosine decay

Betas / Decay / Clip

(0.9,\,0.999) / 0.01 / 1.0

Table 19: Settings for LightVAE distillation on Meta-World.

### S81 · Execution-Aligned Prediction.

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS2.SSS0.Px1)

The teacher directly models the skip-dynamics transition of

Eq. (5),

\hat{o}_{t+h}=\mathcal{W}_{\phi}\left(o_{t},\,M_{t,h},\,\bar{h},\,x\right),

(27)

where M_{t,h} is the masked action prefix, x is the task instruction,

whose text tokens are precomputed once per task, and \bar{h} follows

Eq. (8) with D=6 . We index each training pair by

its source step, so the pair (o_{t},o_{t+h}) here corresponds to

(o_{t-h},o_{t}) in the main text.

### S82 · Horizon and Action Conditioning.

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS2.SSS0.Px2)

Meta-World actions are four-dimensional, so we instantiate

Eq. (6) with D=6 slots and action dimension

m=4 , where the prefix M_{t,h}\in\mathbb{R}^{6\times 5} holds [a_{t+j};1] in

slots j<h and [\mathbf{0}_{4};0] in the remaining slots.

Each slot is processed by a shared MLP together with a learned positional

embedding. The resulting action tokens are concatenated with the task-text

tokens and injected into every DiT block through cross-attention. The horizon

scalar is encoded separately through the timestep and AdaLN modulation

pathways.

### S83 · Multi-Horizon Training.

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS2.SSS0.Px3)

The teacher uses our action- and horizon-conditioned rectified-flow DiT. We

initialize its inherited DiT weights from Cosmos-Predict2.5-2B

and perform full-parameter post-training on Meta-World MT50, including the

added conditioning pathways.

Each training example is represented as the five-frame pseudo-video of

Eq. (9),

X_{t,h}=[o_{t},o_{t+h},o_{t+h},o_{t+h},o_{t+h}],

(28)

whose RGB frames are bilinearly resized to 256\times 256 . The adapted

LightVAE temporally compresses this sequence into two latent frames. The first

latent frame provides the observation condition, whereas the second is the

prediction target. Across all 20,000 teacher updates we uniformly sample

h\sim\mathcal{U}\{1,2,3,4,5,6\} , keeping the six-slot action-prefix shape

fixed and marking only its first h slots valid.

The teacher is optimized with the rectified-flow velocity-matching objective

of Eq. (10), whose conditioning comprises the source

observation, task text, action prefix, and forecast horizon. Flow times

\sigma are sampled from a logit-normal distribution, and the

velocity-matching errors use uniform loss weights. Training and sampling omit

classifier-free guidance, using one DiT forward pass per step.

Setting

Value

Dataset

Meta-World MT50 ( 90\% / 10\% episode split)

Prediction Target

(o_{t},a_{t:t+h-1},h)\rightarrow o_{t+h}

Horizon Sampling

h\sim\mathcal{U}\{1,2,3,4,5,6\}

Denoiser

Rectified-flow DiT (Cosmos-Predict2.5-2B)

Visual Tokenizer

Meta-World-adapted LightVAE

Conditioning

6-slot action prefix (cross-attn), horizon (AdaLN)

CFG

None at training and inference

Distributed

8 GPUs, FSDP

Batch / Updates

512 / 20,000 (BFloat16)

Optimizer / LR

Fused AdamW / 4.32\times 10^{-5}

LR Scheduler

100-step warm-up, linear to 1.73\times 10^{-5}

Betas / Decay / Clip

(0.9,\,0.999) / 0.1 / 0.1

Table 20: Meta-World world-model teacher settings.

### S84 · E.3 Few-Step World-Model Distillation

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS3)

We use the distribution-matching component of DMD2 (Yin et al. 2024), together

with the TrigFlow time/noise parameterization, to distill the world-model

teacher into the few-step student \mathcal{W}_{\phi_{S}} , resampling the

number of denoising steps N\sim\mathcal{U}\{1,2,3,4\} at every student

update. The teacher is frozen, while both the student and an auxiliary

fake-score network are initialized from the teacher weights. The student is

optimized using the normalized distribution-matching gradient defined by the

frozen teacher and the learned fake-score model, while the fake-score network

is trained to denoise re-noised student samples. The two losses are equally

weighted, and we omit the adversarial GAN loss of DMD2.

Setting

Value

Dataset

Meta-World MT50

Horizon / Steps

h\sim\mathcal{U}\{1,\ldots,6\} , N\sim\mathcal{U}\{1,\ldots,4\}

Student / Teacher

Same setup as Table 20

CFG

Condition dropout 0 , teacher guidance 0

Distributed

8 GPUs, FSDP

Batch / Iterations

512 / 1,000 (BFloat16)

Update Ratio

1{:}4 (200 / 800 student / fake-score)

Optimizers / LRs

Fused AdamW / 1.0{\times}10^{-6} / 2.0{\times}10^{-7}

LR Schedulers

100-step warm-up, linear to 4.0{\times}10^{-7} / 8.0{\times}10^{-8}

Betas / Decay / Clip

(0.9,\,0.999) / 0.01 / 1.0

Table 21: Settings for Meta-World world-model distillation.

### S85 · E.4 Foresight-Aware VLA Adaptation

[原文定位](https://arxiv.org/html/2612.17132v2#A5.SS4)

Offline post-training implements

Eq. (11). For each eligible target frame

(e,t) , we sample and fix one horizon h_{e,t} uniformly from

\mathcal{F}_{\mathrm{adapt}}=\mathcal{F}_{\mathrm{WM}}=\{1,\ldots,6\} ,

covering all horizons supported by the world model. We generate the

corresponding

forecast once with the frozen student from the in-episode source image,

intervening actions, and task, and reuse that forecast throughout adaptation.

Training substitutes only the RGB input, preserving the target-time state,

prompt, and expert action, while frames without sufficient history keep the

real observation. Training starts from the same Meta-World-adapted \pi_{0.5}

policy used in the frozen-policy evaluation and updates all policy

parameters.

Setting

Value

Dataset

Meta-World MT50

Horizon Sampling

h\sim\mathcal{U}\{1,\ldots,6\} (fixed per frame)

Policy

\pi_{0.5} (Meta-World-adapted init)

Trainable Params

All (no adapters, unfrozen vision)

Distributed

8 GPUs, FSDP (full shard)

Batch / Updates

32 / 30,000 (seed 0)

Optimizer / LR

AdamW / 2.5\times 10^{-5}

LR Scheduler

1,000-step warm-up, cosine to 2.5\times 10^{-6}

\beta / \epsilon / Decay / Clip

(0.9,\,0.95) / 10^{-8} / 10^{-10} / 1.0

Table 22: Settings for Meta-World VLA adaptation.
