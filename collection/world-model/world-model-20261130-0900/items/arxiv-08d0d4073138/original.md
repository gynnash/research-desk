---
schema_version: 1
kind: original_snapshot
title: 'ShowNow: Fine-Grained Speculative Streaming for Responsive World Models'
source_id: paper-b77a5f76-2710-49a2-abb7-1ba55bfaae77
source: arXiv
authors:
- Song, Yiren
- Fang, Guian
- Shou, Mike Zheng
published_at: '2026-11-25'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2611.34693v1
captured_at: '2026-11-30T10:21:27.569285+00:00'
content_sha256: 2748fe584f9db5a7d110dcf8a8cef5f6325935383bc8804bb690f06fb933a4b8
coverage: full_text
research_coverage: full_text
---

# ShowNow: Fine-Grained Speculative Streaming for Responsive World Models

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.34693v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.34693v1)；响应 SHA-256：`341ba61bc1bfe19dd6e9b5b1867324bc2a22a6d24cdc150c1c9ded0bd2bb4ffb`；抓取时间：2026-11-30T10:20:48.706895+00:00。
- [text/html](https://arxiv.org/html/2611.34693v1)；响应 SHA-256：`9f6223705f5522c9ec958fbc8085773258e86e73e1480db6bda83099c4970031`；抓取时间：2026-11-30T10:20:53.900487+00:00。

## 抽取正文

### S1 · ShowNow: Fine-Grained Speculative Streaming for Responsive World Models

[原文定位](https://arxiv.org/html/2611.34693v1)

Yiren Song

Guian Fang

Mike Zheng Shou*

Affiliation: Show Lab, National University of Singapore

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.34693v1#abstract1)

Interactive world models must generate video continuously while responding promptly to user actions. Real-time throughput alone leaves input latency unresolved: coarse generation blocks delay action updates, and generation after input adds work to the response path. We introduce ShowNow, a fine-grained speculative streaming framework that uses computation available during playback to prepare action-conditioned futures before input arrives. Single-latent commitment enables frequent decisions, while configurable preparation covers one to eight actions. We construct a matched multi-future dataset to train alternative continuations from a common state; shared-history tree execution and fused commitment make their preparation efficient. On a single H100, our 5B model sustains 480p generation at 16 fps with eight prepared futures. In ViZDoom, the complete ShowNow deployment reduces median input-to-display latency from 620 to 208 ms relative to the native-block SolarWM-FT deployment. Matched-policy experiments reduce restart empty ticks from 1.56% to 0.09% (94%) and improve on-time responses to action changes. These results establish complementary roles for fine-grained commitment and advance preparation, with measured trade-offs in visual fidelity and long-horizon consistency. ShowNow turns playback-time computation into responsive visual interaction. Project: https://github.com/showlab/ShowNow.

Figure 1: Prepare before input for responsive world-model streaming. Left: matched dataset branches illustrate action-dependent outcomes. Right, top: single-H100 complete-system presentation P50/P90/P99 (log axis), including decoding and queueing. Finer commitment lowers presentation delay across trained deployments; runtime optimization enables eight-future preparation. Bottom: matched 16 fps scheduling reduces restart empty ticks; a uniform-phase switch experiment measures the deadline benefit of action coverage.

11footnotetext: Corresponding author.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.34693v1#S1)

Interactive world models must sustain visual generation and respond promptly to user actions. A stream can reach its target frame rate while still displaying the consequences of an earlier command, weakening interactive control [23]. Occasional long delays can disrupt turns or evasive actions; in embodied and teleoperated systems, stale visual feedback can reduce the margin for correction. Responsive generation therefore requires frequent action decisions and low input-to-display latency, including its tail.

Recent models produce increasingly convincing, controllable, and streamable worlds [27, 11, 26, 13]. Acceleration through fewer sampling steps and faster execution makes real-time throughput possible. Playback-paced interaction introduces another opportunity: compute can be scheduled while previously committed frames are playing. Our matched measurements reveal substantial compute slack in reactive streaming. This motivates a complementary design axis: prepare possible continuations before input arrives, then select using the latest action. Its value depends on preparing useful candidates within the playback budget and providing frequent commitment opportunities.

ShowNow develops this idea into fine-grained speculative streaming (Fig. 1). Single-latent updates shorten the commitment horizon, while configurable preparation covers one to eight possible actions. One-future preparation exploits action persistence and regenerates when the command changes [43, 36]. Broader coverage prepares alternatives from the same committed state, allowing a changed action to select a ready continuation. The selected timeline becomes the common history for the next round. This couples temporal granularity, action coverage and repeated commitment in one streaming interface. Our supported actions include movement, turning, firing, and jumping.

Making this cycle practical raises two connected challenges. The model must produce distinct, action-consistent futures from a shared state, and the runtime must prepare them before their common playback deadline. We construct matched multi-future trajectories by restoring identical simulator states, supplying aligned supervision for alternative action consequences. Building on SolarWM’s Wan2.2 5B backbone [13], teacher adaptation, AnyFlow distillation and Self-Forcing refinement yield a three-step causal generator [7, 12]. Branch-tree attention then keeps future branches isolated while reusing their historical context. Shared-prefix methods such as Hydragen [47], FlashInfer [48] and SGLang [49] accelerate language-model inference; we adapt this execution principle to action-conditioned multi-future video, where the user’s selection determines the history carried into the next cycle. Fused commitment further moves the selected history update into generation, shortening the work remaining after a decision.

The resulting system sustains eight-future streaming at 16 fps on one H100. A matched compute benchmark shows that shared-history execution reduces generation time by 10% and peak memory by 48% relative to batching eight independent sequences (Fig. 3(c)). These savings make broader action coverage affordable, while the response-window analysis identifies when that coverage matters: a prepared alternative can meet a display deadline after the opportunity to regenerate has passed. This analysis links candidate readiness to interaction outcomes and motivates continuous-stream and controlled-switch evaluation.

Our experiments show how fine-grained commitment, efficient execution and advance preparation contribute to responsive streaming. Under matched runtime and read-ahead, separately trained single- and three-latent deployments demonstrate the response benefit associated with finer commitment (Table 1). Runtime optimization lowers commit-side work and frees preparation capacity. Within the optimized student, eight-future preparation reduces restart empty ticks by 94% while preserving comparable presentation quantiles (Table 3). Uniform-phase switches show a 13-percentage-point gain in scheduled-target attainment over One Future (Fig. 3). With four actions and six sampling steps at native 16 fps, both One Future and Four Futures reduce presentation P99 relative to Reactive (Sec. 4.3). The 32 fps study evaluates 2\times playback of content trained at 16 fps and shows near-target playback with prepared futures and a shallow queue (Fig. 4). These results link commitment granularity to response time and preparation to continuity and deadline readiness.

Our contributions are:

•

A framework for generation ahead of input. We introduce ShowNow, which turns playback-time computation into timely action responses through fine-grained prepare–select–commit decisions. The framework unifies single- and multi-future preparation, providing a configurable compute–response trade-off for world models.

•

A dataset and training pipeline for multiple futures. We construct and release a matched multi-future dataset with eight action-conditioned continuations from common world states, covering held actions and action switches. Multi-future training and causal distillation equip the model to prepare alternative continuations from shared history, supporting multi-future interaction.

•

Single-GPU real-time multi-future generation. Shared-history tree execution and fused commitment enable a 5B model to sustain 480p generation at 16 fps with eight prepared futures on one H100. System evaluations demonstrate substantially lower input-to-display latency for the complete deployment, while matched-policy studies establish further gains in playback continuity and on-time response through advance preparation.

### S4 · 2.1 Interactive World Models

[原文定位](https://arxiv.org/html/2611.34693v1#S2.SS1)

GameGAN, Genie, DIAMOND, and GameNGen establish interactive visual dynamics [15, 2, 1, 27]. MineWorld, Matrix-Game, GameCraft, Yume, Matrix-Game 2.0, and WorldPlay extend action-conditioned streaming generation [8, 34, 17, 21, 11, 26]; WorldMem, VMem, and Matrix-Game 3.5 address persistence [29, 19, 22]. Sekai and SolarWM provide data and training foundations [18, 13]. OpenWorldLib [59] organizes perception, interaction and memory within a unified world-model framework. WorldWander [55] studies synchronized egocentric and exocentric video generation, broadening the viewpoints available for visual interaction. Speculative rendering in Outatime [43] anticipates game-engine outcomes; ShowNow instead prepares learned generative futures from a committed visual history. Next-frame speculation [36] motivates lightweight preparation, while ActionSplice [38] edits actions during in-flight generation. ShowNow develops configurable action coverage with matched multi-future training and shared-history execution: input selects a prepared continuation, which becomes the common history for the next round. Single-latent decisions and branch-tree execution fit this repeated prepare–select–commit cycle within a single-GPU budget.

### S5 · 2.2 Controllable Video Generation

[原文定位](https://arxiv.org/html/2611.34693v1#S2.SS2)

Camera and motion controls condition video generation on geometry, trajectories and local edits [9, 10, 28, 33]. Follow Your Pose [60] learns pose-guided video synthesis, Follow-Your-Click [61] animates selected regions with motion prompts, and MagicStick [62] edits video properties through transformed control handles. Follow-Your-Creation [63] uses video inpainting to support camera changes and edits in 4D creation. These controls provide complementary ways to specify visual dynamics.

Conditional video editing also develops data and architectures for preserving structure while changing appearance. VISTA [53] learns video stylization from aligned triplets, IC-Effect [58] uses contextual video conditions for effect editing, and PAI-Studio [57] synthesizes motion-consistent backgrounds. PAI-Actor [56] extends character replacement to multiple subjects and distills a bidirectional model into an autoregressive generator. MakeAnything [50] studies coherent procedural sequences, while Mitty [54] and OmniHumanoid [51] transfer motion across human and robot embodiments. These studies demonstrate the value of aligned supervision and task-specific conditioning for controllable visual sequences. Matched action rollouts support studying divergent futures [37]; ShowNow constructs such futures from identical ViZDoom states [14] and prepares them for repeated input-driven selection during continuous interaction.

### S6 · 2.3 Efficient and Speculative Generation

[原文定位](https://arxiv.org/html/2611.34693v1#S2.SS3)

Diffusion Forcing, CausVid, Self Forcing, Self Gradient Forcing, LongLive, and Causal Forcing++ develop causal rollouts, fine-grained generation, and distillation [4, 31, 12, 35, 42, 41]. Progressive, consistency, distribution-matching, and AnyFlow methods reduce sampling steps [24, 25, 20, 30, 32, 7]; StreamDiffusionV2 addresses streaming schedules and rolling caches [40]. StreamingEffect [52] applies causal distillation and online keyframe control to real-time video editing. These streaming designs motivate coordinating generation with incoming controls; ShowNow additionally prepares action alternatives before their selection deadline. SDVG accepts drafted video blocks through quality routing [39], whereas ShowNow selects futures by user action. Language-model speculative decoding accelerates generation through draft verification [16, 3]; SpecInfer [44], Medusa [45] and EAGLE [46] develop tree-structured proposals. ShowNow applies shared-history execution to action-conditioned video futures: user input selects a branch at a playback deadline, and fused commitment installs its clean history for subsequent generation. Partitioned attention uses the standard log-sum-exp merge. FlashAttention improves the underlying attention efficiency [5, 6].

Figure 2: Overview of ShowNow. (a) Preparation moves generation before the user action. Input-to-commit ends after selection; input-to-display includes decoding and queueing. Both rows share a presentation target; lengths are schematic. (b) Shared history conditions candidate futures; input selects one timeline, prunes alternatives and seeds new futures. Thumbnails illustrate dataset futures. (c) The 9\times 9 attention mask shares history H while isolating eight branches; causal students also restrict temporal visibility.

### S7 · 3 Method

[原文定位](https://arxiv.org/html/2611.34693v1#S3)

ShowNow prepares action-conditioned futures from shared history, then selects and commits one timeline as input arrives (Fig. 2). The following sections describe the interaction, matched data, branch-tree model and runtime.

### S8 · 3.1 Interactive Speculation

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS1)

Figure 2(a) defines the interaction task. A new command arrives while previously generated frames are playing. The system must produce its visual consequence and insert it into the continuing stream. Reactive inference reads the command before generating; speculative inference uses the preceding interval to prepare a continuation. On a candidate hit, input selects the corresponding latent immediately. The selected result is then decoded and queued for display. We measure both input-to-commit and input-to-display: the former captures model-side readiness, while the latter includes the playback schedule seen by the user. These endpoints guide generation, commitment and playback.

Let h_{n} denote committed history and \mathcal{A}=\{\mathrm{W},\mathrm{A},\mathrm{S},\mathrm{D},\mathrm{L},\mathrm{R},\mathrm{F},\mathrm{J}\} the eight supported actions. W/A/S/D move forward, left, backward and right; L/R turn, F fires, and J jumps. At step n , a candidate set \mathcal{C}_{n}\subseteq\mathcal{A} of size K is prepared from the same history:

\hat{z}_{n+1}^{(a)}=G_{\theta}(h_{n},a,c_{n+1}^{(a)},\epsilon_{n}),\quad a\in\mathcal{C}_{n},

(1)

where c_{n+1}^{(a)} is an action-derived camera condition. Input a_{n} selects a prepared future, yielding

h_{n+1}=\operatorname{append}(h_{n},\hat{z}_{n+1}^{(a_{n})}).

(2)

Only that branch is committed and decoded. An uncovered action uses a single-candidate regeneration from the current history. The next candidate set is then prepared. Our full-coverage deployment uses K=|\mathcal{A}|=8 . Restricted interfaces and partial coverage are evaluated separately.

ShowNow, One Future prepares the held action and regenerates immediately when the command changes, following action-persistence scheduling [36]. The partial-coverage heuristic at K=1 updates its proposal at selection points; the two policies are evaluated separately.

We denote the number of latent time steps generated per update by B : B1 and B3 refer to one- and three-latent blocks, respectively. This temporal block length is independent of the candidate count K . Temporal compression is four: one latent represents four frames, or \Delta=250 ms at 16 fps, compared with 750 ms for three latents. Candidate preparation must fit the playback budget. We screen configurations with Q_{0.90}(T_{\rm step})\leq\Delta , then measure actual playback rate and empty display ticks over complete streams.

### S9 · When coverage changes response.

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS1.SSS0.Px1)

Let L be the lead from a changed input to a scheduled presentation target, C_{\rm regen} the cost of regenerating an uncovered action, and C_{s}+D the selected-branch commitment and decode cost. With valid candidates ready and identical selection deadlines, the window

C_{s}+D\leq L<C_{\rm regen}+C_{s}+D

(3)

allows a prepared alternative to meet the target while regeneration cannot. Earlier inputs may let both methods meet it; later inputs may make both miss. Average gains depend on input phase, candidate availability and the playback queue.

### S10 · 3.2 Multi-Future Dataset

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS2)

We construct a matched multi-future dataset with eight action-conditioned continuations from each shared state.

Each training fork contains a common history H and futures X^{(1)},\ldots,X^{(K)} obtained from one saved simulator state. The ViZDoom pipeline restores that state in a fresh engine instance for each branch and applies the branch action sequence. A second replay must reproduce frames and state variables bit for bit. Fresh instances avoid rendering differences from unsaved engine state.

The eight-action collection covers W/A/S/D, left/right turning, firing and jumping. Training mixes 10,241 held-action forks with 11,471 switching forks from MAP01–28. Switching branches start with their respective actions and change keys every 0.25–1.5 s, with 25% held throughout. We reject damage-contaminated histories and futures. Each sample has two seconds of shared history and three seconds per future (nine history and twelve future latents). Evaluation uses separately generated states and a fixed split.

### S11 · 3.3 Branch-Tree Attention

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS3)

We use shared-prefix tree attention to generate K action-conditioned futures from one committed history. The tree enforces two structural properties: history is computed once and shared across futures, while each future remains isolated from alternative actions. This aligns computation with the prepare–select–commit cycle. Each latent slot has a lineage identifier, a temporal position, a chunk index, and a clean/noisy flag. The teacher layout permits history queries to see only history, while future queries see history and their own branch. For query i and key j , this visibility is

M_{ij}=\begin{cases}1,&i\in H,\ j\in H,\\

1,&i\in X^{(k)},\ j\in H\cup X^{(k)},\\

0,&\text{otherwise}.\end{cases}

(4)

Branches retain single-future temporal positions without concatenation offsets. Camera, action, and diffusion-time conditions are assigned per token.

History-only visibility decouples prefix representations from futures, so all branches reuse its computation. With matched masks and positions, tree evaluation preserves the outputs of independent branches using this history-restricted layout, up to numerical precision, removing redundant history computation.

For N_{H} history slots and N_{F} future slots per branch, sharing reduces the layout from K(N_{H}+N_{F}) to N_{H}+KN_{F} slots. With N_{H}=9 , N_{F}=12 , and K=8 , this reduces the joint layout from 168 to 105 slots. Section 4.2 measures the resulting generation-time savings in streaming execution.

Causal training uses chunk-causal masks within each lineage. Action embeddings condition the transformer blocks, output head and patch tokens. Action-derived camera curves use the base model's projective encoding and continue from the reached pose at each key change.

### S12 · 3.4 Multi-Future Training and Distillation

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS4)

Training combines multi-future teacher adaptation, AnyFlow causal distillation [7, 13], and Self-Forcing refinement [12]. The teacher adapts the SolarWM/Wan2.2 backbone with bidirectional branch-tree attention and branchwise flow matching. Matched branches receive common clean history and shared noise, with action-specific camera conditions. Teacher and initial student training retain a branch-difference term ( \lambda=0.25 ), with mixed cameras for deployment alignment.

For clean future x_{0}^{(k)} in branch k , we draw shared noise \epsilon and noise level \sigma , forming x_{\sigma}^{(k)}=(1-\sigma)x_{0}^{(k)}+\sigma\epsilon . The target velocity is u^{(k)}=\epsilon-x_{0}^{(k)} , and branchwise flow matching minimizes

\mathcal{L}_{\mathrm{FM}}=\frac{w(\sigma)}{K}\sum_{k=1}^{K}\|v_{\theta}^{(k)}-u^{(k)}\|_{2}^{2},

(5)

where v_{\theta}^{(k)} is the predicted velocity, w(\sigma) weights the noise level, and the norm averages over future elements. Shared history and noise align the branches while their action conditions determine distinct continuations.

AnyFlow transfers the teacher to a few-step student using tree teacher forcing. Chunk-causal attention uses one latent per chunk and up to fifteen prior chunks. Self-Forcing then refines the student on its own autoregressive histories using self-gradient forcing and distribution matching [35, 30]. The final eight-action student uses three denoising steps; validation action accuracy selects the checkpoint, with LPIPS breaking ties.

### S13 · Shared-prefix cache.

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS5.SSS0.Px1)

FastTree keeps raw, pre-positional keys and values for the most recent fifteen committed latents in a ring. As the window slides, it reapplies window-relative rotary and projective positional transformations to that prefix. This avoids recomputing committed latents.

### S14 · Partitioned attention.

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS5.SSS0.Px2)

Each candidate attends to shared-history and branch-local partitions. Let o_{H},o_{a} denote their normalized outputs and \ell_{H},\ell_{a} their log normalizers. We combine the partitions as

o=\frac{e^{\ell_{H}}o_{H}+e^{\ell_{a}}o_{a}}{e^{\ell_{H}}+e^{\ell_{a}}},

(6)

using a stable log-sum-exp merge. This recovers attention over the shared prefix and the selected branch up to numerical precision. The history cache is stored once, and each branch keeps its own future keys and values, reducing duplicated memory traffic as the candidate count grows.

### S15 · Candidate preparation and commitment.

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS5.SSS0.Px3)

Static shapes enable CUDA graphs; positional transforms are fused and transformer blocks compiled. The deployment prepares eight candidates. The selected branch supplies the committed history; in the optimized path, its clean-time K/V update is fused into the next generation pass, so decoding can begin immediately after selection. A small streaming TAEHV decoder produces its frames.

### S16 · Playback scheduling.

[原文定位](https://arxiv.org/html/2611.34693v1#S3.SS5.SSS0.Px4)

Candidate generation overlaps display of the previous block. The demo reads the held key when a short playback lead remains, then commits, decodes, and presents the selected future. We separately measure generation, commitment, decoding, and presentation.

We compare streaming and cache-free inference with matched actions and cameras in Sections 4.2 and 4.3.

### S17 · 4 Experiments

[原文定位](https://arxiv.org/html/2611.34693v1#S4)

We evaluate continuous response and compute (E1), short-horizon control and quality (E2), and one-minute generation (E3). The main experiments use GPU measurements. Appendices A–G provide training configurations, full statistical protocols and extended ablations.

### S18 · Model and controls.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS1.SSS0.Px1)

SolarWM-FT retains the native three-latent block after fine-tuning on the same data with the same teacher and post-training stages. Timing and quality evaluation use the same trained SolarWM-FT model, with FastTree execution and automatic four-frame lead. The ShowNow student uses three sampling steps, one latent per update, 15 history latents, and optimized BF16/FA3 execution with fused commitment. Within ShowNow, Reactive generates after input, One Future prepares the held action and regenerates on a change, and multi-future configurations cover supported actions. Matched comparisons share checkpoint, runtime, traces and TAEHV. A queue threshold of one or zero remaining frames triggers selection; each update appends four frames without flushing.

### S19 · Continuous streams and endpoints.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS1.SSS0.Px2)

The main continuous-stream experiments use six seeds and four refractory-Poisson input rates (0.5/1/2/4 events per second), totaling 1857 scored presses per policy. Each trace lasts 60 s: inputs in the first 50 s are scored, with the final 10 s reserved for observing responses. We report P50/P90/P99 of the equal-rate mixture F_{\rm mix}(t)=\frac{1}{4}\sum_{r}F_{r}(t) . Presentation latency includes commitment, decoding and software queueing; primary latency ends at latent commitment. Presentation marks the first displayed command-conditioned frame; action-effect detection additionally assesses visible control response. Matched ShowNow policies share checkpoints, runtime and input traces. Table 1 compares complete trained deployments, including their block sizes and runtimes. Every scored input is retained: superseded commands wait for the next served command. Confidence intervals resample paired seed clusters. Empty ticks count missing display frames during held input. Restart ticks precede the first response after idle; ongoing ticks follow it. Both are normalized by held-key ticks, excluding initial startup.

### S20 · Controlled response window.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS1.SSS0.Px3)

A separate study executes 2650 matched GPU pairs across ten scenes and six H100s. Each pair shares history, input, GPU, a 6 ms selection guard, four-frame FIFO and presentation target, with balanced method order. The final changed action is held through its response. The study includes a complete lead sweep and 500 uniform-phase pairs per interface. Target attainment is the fraction of trials whose first new-action frame is scheduled by the common display deadline, with a 2 ms tolerance.

### S21 · Control and quality protocols.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS1.SSS0.Px4)

E2 uses 48 states and eight three-second futures; E3 uses ten one-minute scenes with changes every 2 s after 15 real introductory latents. Independent testing uses 96 E2 states and 20 E3 scenes. The frozen switch-aware IDM and latent feature distance operate on latents, independently of decoding. E2 LPIPS, PSNR and SSIM use Wan VAE; runtime presentation uses TAEHV. All models share masks and scoring rules. SolarWM-FT quality and timing use the same B3 model.

Table 1: Trained-model deployment response on one H100. Input-to-display quantiles in ms, using the six-seed equal-rate protocol (1857 inputs). SolarWM-FT and ShowNow use separately trained B3 and B1 models. FastTree uses FA2; optimized B1 uses FA3 in its deployment environment, with the B1 checkpoint fixed across runtimes. Optimized rows use one-frame lead; SolarWM-FT automatic lead is four frames. Empty ticks are normalized by held-key ticks.

Deployment

P50

P90

P99

FPS

Restart / ongoing empty (%)

SolarWM-FT B3, FastTree (automatic lead)

620

983

1385

15.76

1.49 / 0.00

SolarWM-FT B3, FastTree (one-frame lead)

536

915

1370

14.50

3.48 / 5.91

ShowNow B1, FastTree (one-frame lead)

210

339

374

15.61

2.43 / 0.00

ShowNow Reactive, optimized

211

344

373

15.75

1.56 / 0.00

ShowNow Eight Futures, optimized

208

345

374

15.99

0.09 / 0.00

Figure 3: When prepared alternatives improve response. GPU measurements. (a) Median action-to-presentation latency versus input lead before a fixed target, for eight supported actions at 16 fps. (b) Fraction reaching that target within 2 ms. Each point uses 30 matched pairs; bars show 95% median-bootstrap or Wilson intervals. The 6–40 ms window exposes regeneration delay; the full phase sweep includes inputs too late for either method and early enough for both. (c) Matched GPU benchmarks: upper rows compare generation in FA2 (parentheses give peak allocated memory); lower rows compare total generation, commitment and decoding in FA3. Each uses 100 updates after ten warm-ups on one H100. The 250 ms line applies to total updates; host scheduling and display waits are excluded.

### S22 · Continuous presentation.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS2.SSS0.Px1)

SolarWM-FT records 620/983/1385 ms presentation P50/P90/P99 with automatic lead. Matching one-frame lead and FastTree execution across the trained B3 and B1 deployments gives medians of 536 and 210 ms, respectively (Table 1). B3’s shorter lead trades response against playback continuity, while optimized B1 execution frees compute for preparation. The eight-future deployment achieves 208/345/374 ms at 15.99 fps. At zero-frame threshold, matched Reactive/One/Eight presentation triples are 152/279/392, 148/279/312 and 144/277/312 ms (Table 3).

Table 2: Eight-action control and paired quality. 48 validation states used for checkpoint selection, eight futures each. Shared frozen IDM, engine-state mask and Wan VAE. Teacher evaluation uses 30 denoising steps; ShowNow uses the real-time path. Transition spans two updates after switching; delay is relative to real video in 0.25 s latents.

Model / inference

Action acc. \uparrow

Transition/settled \uparrow

Delay \downarrow /not slower \uparrow

LPIPS 0–0.5/0–1 s \downarrow

PSNR 1 s \uparrow

SSIM 1 s \uparrow

Teacher

.943

.936/.949

.00/.97

.344/.380

19.61

.574

SolarWM-FT

.793

.591/.969

+.44/.68

.355/.401

18.80

.560

ShowNow

.860

.813/.901

+.20/.82

.399/.437

17.64

.530

### S23 · Using the playback-time compute budget.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS2.SSS0.Px2)

In matched six-seed 16 fps runs, Reactive/One Future use 19%/25% GPU busy time. Eight futures use 80%, sustain 15.99 fps and reduce restart empty ticks from 1.56% to 0.09%, with comparable presentation quantiles (208/345/374 versus 211/344/373 ms; Table 3). GPU busy fraction measures generation, commitment and decoding GPU time divided by wall time. This operating point converts playback-time compute capacity into broader action coverage while preserving real-time playback.

Table 3: Preparation and playback scheduling. ShowNow policies share checkpoint, runtime and input traces: six seeds, 1857 scored presses each (first 50 s of 60 s traces), equal-rate-mixture display quantiles in ms. Lead specifies the pending-frame threshold for selection. The 32 FPS setting evaluates 2\times playback of content trained at 16 fps; FPS reports achieved playback throughput.

Policy

Lead

P50/P90/P99

FPS

Empty (%)

restart/ongoing

8 actions, 16 fps

Reactive

1

211/344/373

15.75

1.56/0.000

One Future

1

211/344/374

15.79

1.28/0.000

Eight Futures

1

208/345/374

15.99

0.09/0.000

Reactive

0

152/279/392

15.71

1.82/0.000

One Future

0

148/279/312

15.77

1.47/0.000

Eight Futures

0

144/277/312

15.99

0.09/0.000

4 actions, 32 fps playback ( 2\times speed)

Reactive

1

106/169/184

31.38

1.92/0.008

One Future

1

106/169/185

31.52

1.49/0.003

Four Futures

1

83/148/176

31.95

0.14/0.005

Reactive

0

119/199/216

25.26

5.20/15.875

One Future

0

78/141/154

31.34

1.51/0.554

Four Futures

0

73/137/153

31.96

0.14/0.000

### S24 · Readiness, coverage and presentation.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS2.SSS0.Px3)

Preparation reduces median input-to-commit from 136 ms for Reactive to 86/88 ms for one/eight futures. Queueing can align prepared and regenerated responses to the same display slot. Preparation becomes valuable near deadlines or with shallow queues, where regeneration can delay display. All three policies have no observed ongoing empty ticks at the one-frame threshold (Table 3).

Figure 3(a,b) shows how preparation covers action changes close to a presentation deadline. At tested leads from 6 to 40 ms, eight prepared alternatives meet the shared target in every measured trial, whereas one-future preparation requires regeneration and waits approximately one additional frame. Across all 500 uniform-phase pairs, coverage increases target attainment by 13.0 percentage points, from 83.8% to 96.8%, with a mean presentation gain of 9.2 ms (paired 95% CI [7.0,12.0]). This identifies the mechanism’s practical benefit: keeping the next display deadline reachable when input changes late.

Figure 4: Preparation with shallow queues. Six-seed matched GPU runs, four actions, 32 fps playback ( 2\times the training rate). (a) Input-to-display P50/P90/P99 at zero-frame threshold. (b) Ongoing empty ticks at zero-/one-frame thresholds. Lower is better; thresholds control selection timing.

### S25 · Tighter playback budgets.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS2.SSS0.Px4)

In a 32 fps accelerated-playback stress test ( 2\times playback of 16 fps-trained content), preparation allows a shallow queue while sustaining near-target throughput (Fig. 4). At zero-frame threshold, Reactive reaches 25.26 fps with 15.88% ongoing empty ticks; One Future reaches 31.34 fps, and Four Futures reaches 31.96 fps with no observed ongoing empty ticks. The optimized Reactive path starts when no undisplayed frame remains, exposing about 50.1 ms of generation with fused commitment plus 3.5 ms decoding. A display tick is 31.25 ms; prepared candidates remove generation from this empty-queue response path. Tick losses depend on scheduling phase as well as mean update cost.

Raising Reactive’s threshold to one frame restores 31.38 fps and reduces ongoing empty ticks to 0.008%, with presentation P50/P90/P99 of 106/169/184 ms. Four Futures at threshold zero gives 73/137/153 ms, illustrating the measured buffering–latency trade-off. Table 3 reports the full policy–threshold comparison on shared input traces. Quality in Table 2 is evaluated at the 16 fps training rate. At threshold zero, Four versus One Future further reduces P50/P90/P99 by 5/4/2 ms; the P90/P99 confidence intervals exclude zero. Thus preparation and buffering jointly set the response budget, with extra coverage improving readiness and continuity.

Figure 5: ShowNow at two model scales. (a) Nine eight-future 5B ViZDoom clips, labeled by action. (b) Nine single-latent ShowNow-33B sequences across indoor, outdoor and game scenes, following recorded camera trajectories at 1344\times 768 . Panels show the first frame of each sequence; videos are provided as ancillary files.

### S26 · Compute and candidate coverage.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS2.SSS0.Px5)

Shared-history execution reduces eight-candidate generation from 301.8 to 271.6 ms against batch-eight independent sequences in a matched FA2 benchmark, with peak allocated memory falling from 32.8 to 17.1 GiB. Serial independent generation takes 478.8 ms. In a separate matched FA3 benchmark, the tree fits the 250 ms GPU update budget with all deployment optimizations disabled (235.1 ms) and enabled (229.9 ms), including commitment and decoding. Fused commitment shortens the post-decision path from approximately 17.5 to 3.5 ms. Figure 3(c) separates the shared-history and runtime comparisons.

### S27 · 4.3 Control, Quality and Ablations

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS3)

Single-latent commitment performs 240 autoregressive updates per minute, compared with 80 for B3, enabling more frequent action decisions. In the first 0.5 s after a switch, accuracy is 0.813 versus 0.591 for SolarWM-FT; settled accuracy is 0.901 versus 0.969 (Table 2). Overall accuracy is 0.860, while validation LPIPS is 0.437 versus normal inference’s 0.416. On 500 isolated switches, IDM-detected action-effect median/P90 latency falls from SolarWM-FT’s 603/987 ms to ShowNow’s 297/815 ms. Figure 5(a) shows generated ViZDoom clips under changing actions.

Across nine paired noise seeds on 20 held-out one-minute scenes, the deployed path has mean FD 11.4 and key accuracy .772; disabling deployment fusions gives 8.3 and .785. The FD difference is sensitive to seed and scene variation. Three-seed normal inference and SolarWM-FT references give FD 6.3/3.4 and key accuracy .801/.912. At 80 aligned autoregressive steps, their FD is 4.0/4.1 and deployed B1 is 9.8. These results show that both deployment execution and longer autoregressive histories affect rollout quality.

### S28 · Generation cost and tail response.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS3.SSS0.Px1)

In the native 16 fps four-action sweep, six-step sampling costs 89 ms per candidate. Preparation reduces Reactive’s presentation P99 from 498 to 373–374 ms: One Future gives a paired difference of -124 ms (95% CI [-188,-100] ), and Four Futures gives -125 ms ( [-189,-103] ). Four Futures also reduces restart empty ticks from Reactive’s 2.77% to 0.03%.

### S29 · ShowNow-33B.

[原文定位](https://arxiv.org/html/2611.34693v1#S4.SS3.SSS0.Px2)

We extend ShowNow to a 33B camera-conditioned backbone by fine-tuning SolarWM-H3-33B for single-latent generation with One Future scheduling. At 1344\times 768 resolution, generation and history commitment use eight-way sequence parallelism on B300 GPUs. With measured GPU generation and 47 ms per-latent decoding modeled on a dedicated ninth GPU, ShowNow-33B reduces median input-to-display latency from 862 to 232 ms (73%) and P99 from 1202 to 330 ms (73%) relative to the native deployment, while achieving 23.94 fps against a 24 fps target. These results demonstrate the framework’s applicability to larger models and high-resolution streaming. Figure 5(b) shows nine generated sequences spanning indoor, outdoor and game scenes under recorded camera trajectories. Appendices H and J contain the full 33B timing setup and expanded visual sequences.

### S30 · 5 Conclusion

[原文定位](https://arxiv.org/html/2611.34693v1#S5)

We presented ShowNow, a streaming framework combining single-latent commitment, shared-history execution and advance preparation of action-conditioned futures. The system supports eight prepared futures at 16 fps on one H100. Matched-runtime comparisons link finer commitment to lower presentation latency. Execution optimizations reduce candidate cost and expand preparation capacity. Within the same student, preparation improves restart continuity and scheduled-target attainment while maintaining comparable presentation quantiles at the default operating point. At higher sampling cost, both single- and multi-future preparation improve presentation P99. Controlled switches and queue sweeps relate these benefits to candidate readiness, input timing and playback budgets, including shallow-buffer accelerated playback. Fine-grained autoregression also brings fidelity and long-horizon consistency trade-offs.

### S31 · References

[原文定位](https://arxiv.org/html/2611.34693v1#bib)

[1]

Eloi Alonso, Adam Jelley, Vincent Micheli, Anssi Kanervisto, Amos Storkey, Tim Pearce, and François Fleuret.

Diffusion for World Modeling: Visual Details Matter in Atari.

arXiv preprint arXiv:2405.12399, 2024.

arXiv:2405.12399.

[2]

Jake Bruce, Michael Dennis, Ashley Edwards, Jack Parker-Holder, Yuge Shi, Edward Hughes, Matthew Lai, Aditi Mavalankar, Richie Steigerwald, Chris Apps, Yusuf Aytar, Sarah Bechtle, Feryal Behbahani, Stephanie Chan, Nicolas Heess, Lucy Gonzalez, Simon Osindero, Sherjil Ozair, Scott Reed, Jingwei Zhang, Konrad Zolna, Jeff Clune, Nando de Freitas, Satinder Singh, and Tim Rocktäschel.

Genie: Generative Interactive Environments.

arXiv preprint arXiv:2402.15391, 2024.

arXiv:2402.15391.

[3]

Charlie Chen, Sebastian Borgeaud, Geoffrey Irving, Jean-Baptiste Lespiau, Laurent Sifre, and John Jumper.

Accelerating Large Language Model Decoding with Speculative Sampling.

arXiv preprint arXiv:2302.01318, 2023.

arXiv:2302.01318.

[4]

Boyuan Chen, Diego Marti Monso, Yilun Du, Max Simchowitz, Russ Tedrake, and Vincent Sitzmann.

Diffusion Forcing: Next-token Prediction Meets Full-Sequence Diffusion.

arXiv preprint arXiv:2407.01392, 2024.

arXiv:2407.01392.

[5]

Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, and Christopher Ré.

FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness.

arXiv preprint arXiv:2205.14135, 2022.

arXiv:2205.14135.

[6]

Tri Dao.

FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning.

arXiv preprint arXiv:2307.08691, 2023.

arXiv:2307.08691.

[7]

Yuchao Gu, Guian Fang, Yuxin Jiang, Weijia Mao, Song Han, Han Cai, and Mike Zheng Shou.

AnyFlow: Any-Step Video Diffusion Model with On-Policy Flow Map Distillation.

arXiv preprint arXiv:2605.13724, 2026.

arXiv:2605.13724.

[8]

Junliang Guo, Yang Ye, Tianyu He, Haoyu Wu, Yushu Jiang, Tim Pearce, and Jiang Bian.

MineWorld: a Real-Time and Open-Source Interactive World Model on Minecraft.

arXiv preprint arXiv:2504.08388, 2025.

arXiv:2504.08388.

[9]

Hao He, Yinghao Xu, Yuwei Guo, Gordon Wetzstein, Bo Dai, Hongsheng Li, and Ceyuan Yang.

CameraCtrl: Enabling Camera Control for Text-to-Video Generation.

arXiv preprint arXiv:2404.02101, 2024.

arXiv:2404.02101.

[10]

Hao He, Ceyuan Yang, Shanchuan Lin, Yinghao Xu, Meng Wei, Liangke Gui, Qi Zhao, Gordon Wetzstein, Lu Jiang, and Hongsheng Li.

CameraCtrl II: Dynamic Scene Exploration via Camera-controlled Video Diffusion Models.

arXiv preprint arXiv:2503.10592, 2025.

arXiv:2503.10592.

[11]

Xianglong He, Chunli Peng, Zexiang Liu, Boyang Wang, Yifan Zhang, Qi Cui, Fei Kang, Biao Jiang, Mengyin An, Yangyang Ren, Baixin Xu, Hao-Xiang Guo, Kaixiong Gong, Size Wu, Wei Li, Xuchen Song, Yang Liu, Yangguang Li, and Yahui Zhou.

Matrix-game 2.0: An open-source, real-time, and streaming interactive world model.

arXiv preprint arXiv:2508.13009, 2025.

arXiv:2508.13009.

[12]

Xun Huang, Zhengqi Li, Guande He, Mingyuan Zhou, and Eli Shechtman.

Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion.

arXiv preprint arXiv:2506.08009, 2025.

arXiv:2506.08009.

[13]

Junchao Huang, Guian Fang, Shengju Qian, Xianghao Kong, Zhuoran Zhao, Wei Huang, Yihua Du, Zixin Zhang, Justin Cui, Yuchao Gu, Yukang Chen, Xinting Hu, Tianyu He, Shaoshuai Shi, Zhuotao Tian, Xin Wang, Mike Zheng Shou, and Li Jiang.

SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models.

arXiv preprint arXiv:2609.02886, 2026.

arXiv:2609.02886.

[14]

Michał Kempka, Marek Wydmuch, Grzegorz Runc, Jakub Toczek, and Wojciech Jaśkowski.

ViZDoom: A Doom-based AI Research Platform for Visual Reinforcement Learning.

arXiv preprint arXiv:1605.02097, 2016.

arXiv:1605.02097.

[15]

Seung Wook Kim, Yuhao Zhou, Jonah Philion, Antonio Torralba, and Sanja Fidler.

Learning to Simulate Dynamic Environments with GameGAN.

arXiv preprint arXiv:2005.12126, 2020.

arXiv:2005.12126.

[16]

Yaniv Leviathan, Matan Kalman, and Yossi Matias.

Fast Inference from Transformers via Speculative Decoding.

arXiv preprint arXiv:2211.17192, 2022.

arXiv:2211.17192.

[17]

Jiaqi Li, Junshu Tang, Zhiyong Xu, Longhuang Wu, Yuan Zhou, Shuai Shao, Tianbao Yu, Zhiguo Cao, and Qinglin Lu.

Hunyuan-GameCraft: High-dynamic Interactive Game Video Generation with Hybrid History Condition.

arXiv preprint arXiv:2506.17201, 2025.

arXiv:2506.17201.

[18]

Zhen Li, Chuanhao Li, Xiaofeng Mao, Shaoheng Lin, Ming Li, Shitian Zhao, Zhaopan Xu, Xinyue Li, Yukang Feng, Jianwen Sun, Zizhen Li, Fanrui Zhang, Jiaxin Ai, Zhixiang Wang, Yuwei Wu, Tong He, Jiangmiao Pang, Yu Qiao, Yunde Jia, and Kaipeng Zhang.

Sekai: A Video Dataset towards World Exploration.

arXiv preprint arXiv:2506.15675, 2025.

arXiv:2506.15675.

[19]

Runjia Li, Philip Torr, Andrea Vedaldi, and Tomas Jakab.

VMem: Consistent Interactive Video Scene Generation with Surfel-Indexed View Memory.

arXiv preprint arXiv:2506.18903, 2025.

arXiv:2506.18903.

[20]

Simian Luo, Yiqin Tan, Longbo Huang, Jian Li, and Hang Zhao.

Latent Consistency Models: Synthesizing High-Resolution Images with Few-Step Inference.

arXiv preprint arXiv:2310.04378, 2023.

arXiv:2310.04378.

[21]

Xiaofeng Mao, Shaoheng Lin, Zhen Li, Chuanhao Li, Wenshuo Peng, Tong He, Jiangmiao Pang, Mingmin Chi, Yu Qiao, and Kaipeng Zhang.

Yume: An Interactive World Generation Model.

arXiv preprint arXiv:2507.17744, 2025.

arXiv:2507.17744.

[22]

Runjia Qian, Zile Wang, Jihai Zhang, Kai Zou, Wei Yu, Jiaxing Li, Zexiang Liu, Yaokun Li, Fei Kang, Kaichen Huang, Mengyin An, Haobo Zhang, Biao Jiang, Jiahua Wang, Haofeng Sun, Yang Liu, and Yangguang Li.

Matrix-Game 3.5: Enhancing Real-Time Streaming Interactive World Models with Patch Memory.

arXiv preprint arXiv:2608.29910, 2026.

arXiv:2608.29910.

[23]

Jakob Nielsen.

Response Times: The 3 Important Limits.

Nielsen Norman Group, 1993.

Online article.

[24]

Tim Salimans, and Jonathan Ho.

Progressive Distillation for Fast Sampling of Diffusion Models.

arXiv preprint arXiv:2202.00512, 2022.

arXiv:2202.00512.

[25]

Yang Song, Prafulla Dhariwal, Mark Chen, and Ilya Sutskever.

Consistency Models.

arXiv preprint arXiv:2303.01469, 2023.

arXiv:2303.01469.

[26]

Wenqiang Sun, Haiyu Zhang, Haoyuan Wang, Junta Wu, Zehan Wang, Zhenwei Wang, Yunhong Wang, Jun Zhang, Tengfei Wang, and Chunchao Guo.

WorldPlay: Towards Long-Term Geometric Consistency for Real-Time Interactive World Modeling.

arXiv preprint arXiv:2512.14614, 2025.

arXiv:2512.14614.

[27]

Dani Valevski, Yaniv Leviathan, Moab Arar, and Shlomi Fruchter.

Diffusion Models Are Real-Time Game Engines.

arXiv preprint arXiv:2408.14837, 2024.

arXiv:2408.14837.

[28]

Zhouxia Wang, Ziyang Yuan, Xintao Wang, Tianshui Chen, Menghan Xia, Ping Luo, and Ying Shan.

MotionCtrl: A Unified and Flexible Motion Controller for Video Generation.

arXiv preprint arXiv:2312.03641, 2023.

arXiv:2312.03641.

[29]

Zeqi Xiao, Yushi Lan, Yifan Zhou, Wenqi Ouyang, Shuai Yang, Yanhong Zeng, and Xingang Pan.

WorldMem: Long-term Consistent World Simulation with Memory.

arXiv preprint arXiv:2504.12369, 2025.

arXiv:2504.12369.

[30]

Tianwei Yin, Michaël Gharbi, Richard Zhang, Eli Shechtman, Fredo Durand, William T. Freeman, and Taesung Park.

One-step Diffusion with Distribution Matching Distillation.

arXiv preprint arXiv:2311.18828, 2023.

arXiv:2311.18828.

[31]

Tianwei Yin, Qiang Zhang, Richard Zhang, William T. Freeman, Fredo Durand, Eli Shechtman, and Xun Huang.

From Slow Bidirectional to Fast Autoregressive Video Diffusion Models.

arXiv preprint arXiv:2412.07772, 2024.

arXiv:2412.07772.

[32]

Tianwei Yin, Michaël Gharbi, Taesung Park, Richard Zhang, Eli Shechtman, Fredo Durand, and William T. Freeman.

Improved Distribution Matching Distillation for Fast Image Synthesis.

arXiv preprint arXiv:2405.14867, 2024.

arXiv:2405.14867.

[33]

Mark YU, Wenbo Hu, Jinbo Xing, and Ying Shan.

TrajectoryCrafter: Redirecting Camera Trajectory for Monocular Videos via Diffusion Models.

arXiv preprint arXiv:2503.05638, 2025.

arXiv:2503.05638.

[34]

Yifan Zhang, Chunli Peng, Boyang Wang, Puyi Wang, Qingcheng Zhu, Fei Kang, Biao Jiang, Zedong Gao, Eric Li, Yang Liu, and Yahui Zhou.

Matrix-Game: Interactive World Foundation Model.

arXiv preprint arXiv:2506.18701, 2025.

arXiv:2506.18701.

[35]

Junhao Zhuang, Shiyi Zhang, Yuxuan Bian, Yaowei Li, Yawen Luo, Yijun Liu, Weiyang Jin, Songchun Zhang, Xianglong He, Xuying Zhang, Haoran Li, Haoyang Huang, Zeyue Xue, and Nan Duan.

Self Gradient Forcing: Native Long Video Extrapolation.

arXiv preprint arXiv:2607.20368, 2026.

arXiv:2607.20368.

[36]

Xinle Cheng, Tianyu He, Jiayi Xu, Junliang Guo, Di He, and Jiang Bian.

Playing with Transformer at 30+ FPS via Next-Frame Diffusion.

arXiv preprint arXiv:2506.01380, 2025.

arXiv:2506.01380.

[37]

Yu Ma, Hongli Shi, and Xinran Xu.

Twin Rollouts: Noise-Coupled Counterfactual Branching in Interactive Video World Models.

arXiv preprint arXiv:2608.08982, 2026.

arXiv:2608.08982.

[38]

Pardis Taghavi, Tingyu Guo, Jonas Lossner, Gaurav Pandey, and Reza Langari.

ActionSplice: In-Flight Action Editing for Interactive World Models.

arXiv preprint arXiv:2609.08230, 2026.

arXiv:2609.08230.

[39]

Yuezhou Hu and Jintao Zhang.

Speculative Decoding for Autoregressive Video Generation.

arXiv preprint arXiv:2604.17397, 2026.

arXiv:2604.17397.

[40]

Tianrui Feng, Zhi Li, Shuo Yang, Haocheng Xi, Muyang Li, Xiuyu Li, Lvmin Zhang, Keting Yang, Kelly Peng, Song Han, Maneesh Agrawala, Kurt Keutzer, Akio Kodaira, and Chenfeng Xu.

StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation.

arXiv preprint arXiv:2511.07399, 2025.

arXiv:2511.07399.

[41]

Min Zhao, Hongzhou Zhu, Kaiwen Zheng, Zihan Zhou, Bokai Yan, Xinyuan Li, Xiao Yang, Chongxuan Li, and Jun Zhu.

Causal Forcing++: Scalable Few-Step Autoregressive Diffusion Distillation for Real-Time Interactive Video Generation.

arXiv preprint arXiv:2605.15141, 2026.

arXiv:2605.15141.

[42]

Shuai Yang, Wei Huang, Ruihang Chu, Yicheng Xiao, Yuyang Zhao, Xianbang Wang, Muyang Li, Enze Xie, Yingcong Chen, Yao Lu, Song Han, and Yukang Chen.

LongLive: Real-time Interactive Long Video Generation.

arXiv preprint arXiv:2509.22622, 2025.

arXiv:2509.22622.

[43]

Kyungmin Lee, David Chu, Eduardo Cuervo, Johannes Kopf, Sergey Grizan, Alec Wolman, and Jason Flinn.

Outatime: Using Speculation to Enable Low-Latency Continuous Interaction for Cloud Gaming.

Microsoft Research Technical Report MSR-TR-2014-115, 2014.

Technical report.

[44]

Xupeng Miao, Gabriele Oliaro, Zhihao Zhang, et al.

SpecInfer: Accelerating Generative Large Language Model Serving with Tree-based Speculative Inference and Verification.

arXiv preprint arXiv:2305.09781, 2023.

arXiv:2305.09781.

[45]

Tianle Cai, Yuhong Li, Zhengyang Geng, et al.

Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads.

arXiv preprint arXiv:2401.10774, 2024.

arXiv:2401.10774.

[46]

Yuhui Li, Fangyun Wei, Chao Zhang, and Hongyang Zhang

EAGLE: Speculative Sampling Requires Rethinking Feature Uncertainty.

arXiv preprint arXiv:2401.15077, 2024.

arXiv:2401.15077.

[47]

Jordan Juravsky, Bradley Brown, Ryan Ehrlich, et al.

Hydragen: High-Throughput LLM Inference with Shared Prefixes.

arXiv preprint arXiv:2402.05099, 2024.

arXiv:2402.05099.

[48]

Zihao Ye, Lequn Chen, Ruihang Lai, et al.

FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving.

arXiv preprint arXiv:2501.01005, 2025.

arXiv:2501.01005.

[49]

Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, et al.

SGLang: Efficient Execution of Structured Language Model Programs.

arXiv preprint arXiv:2312.07104, 2023.

arXiv:2312.07104.

[50]

Yiren Song, Cheng Liu, and Mike Zheng Shou.

MakeAnything: Harnessing Diffusion Transformers for Multi-Domain Procedural Sequence Generation.

Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 11482–11492, 2026.

CVF Open Access.

[51]

Yiren Song, Xiyao Deng, Pei Yang, Yihan Wang, and Mike Zheng Shou.

OmniHumanoid: Streaming Cross-Embodiment Video Generation with Paired-Free Adaptation.

arXiv preprint arXiv:2605.12038, 2026.

arXiv:2605.12038.

[52]

Yiren Song, Cheng Liu, Yuxin Jiang, and Mike Zheng Shou.

StreamingEffect: Real-Time Human-Centric Video Effect Generation.

arXiv preprint arXiv:2605.17019, 2026.

arXiv:2605.17019.

[53]

Yiren Song, Wangzi Yao, Haofan Wang, and Mike Zheng Shou.

VISTA: Triplet-Supervised Video Style Transfer with Diffusion Transformers.

arXiv preprint arXiv:2605.17312, 2026.

arXiv:2605.17312.

[54]

Yiren Song, Cheng Liu, Weijia Mao, and Mike Zheng Shou.

Mitty: Diffusion-based Human-to-Robot Video Generation.

arXiv preprint arXiv:2512.17253, 2025.

arXiv:2512.17253.

[55]

Quanjian Song, Yiren Song, Kelly Peng, Yuan Gao, and Mike Zheng Shou.

WorldWander: Bridging Egocentric and Exocentric Worlds in Video Generation.

arXiv preprint arXiv:2511.22098, 2025.

arXiv:2511.22098.

[56]

Bangxun Tang, Heyuan Gao, Yiren Song, Guian Fang, Zijian He, Jie Yang, and Mike Zheng Shou.

PAI-Actor: Cinematic Multi-Character Replacement in Dynamic Scenes.

arXiv preprint arXiv:2609.05918, 2026.

arXiv:2609.05918.

[57]

Heyuan Gao, Bangxun Tang, Yiren Song, Guian Fang, Zijian He, Jie Yang, and Mike Zheng Shou.

PAI-Studio: Cinematic Video Background Replacement with Camera-Aware Motion.

arXiv preprint arXiv:2606.01399, 2026.

arXiv:2606.01399.

[58]

Yuanhang Li, Yiren Song, Junzhe Bai, Xinran Liang, Hu Yang, Libiao Jin, and Qi Mao.

IC-Effect: Precise and Efficient Video Effects Editing via In-Context Learning.

arXiv preprint arXiv:2512.15635, 2025.

arXiv:2512.15635.

[59]

DataFlow Team et al.

OpenWorldLib: A Unified Codebase and Definition of Advanced World Models.

arXiv preprint arXiv:2604.04707, 2026.

arXiv:2604.04707.

[60]

Yue Ma, Yingqing He, Xiaodong Cun, Xintao Wang, Siran Chen, Ying Shan, Xiu Li, and Qifeng Chen.

Follow Your Pose: Pose-Guided Text-to-Video Generation using Pose-Free Videos.

arXiv preprint arXiv:2304.01186, 2023.

arXiv:2304.01186.

[61]

Yue Ma, Yingqing He, Hongfa Wang, Andong Wang, Chenyang Qi, Chengfei Cai, Xiu Li, Zhifeng Li, Heung-Yeung Shum, Wei Liu, and Qifeng Chen.

Follow-Your-Click: Open-domain Regional Image Animation via Short Prompts.

arXiv preprint arXiv:2403.08268, 2024.

arXiv:2403.08268.

[62]

Yue Ma, Xiaodong Cun, Sen Liang, Jinbo Xing, Yingqing He, Chenyang Qi, Siran Chen, and Qifeng Chen.

MagicStick: Controllable Video Editing via Control Handle Transformations.

arXiv preprint arXiv:2312.03047, 2023.

arXiv:2312.03047.

[63]

Yue Ma, Kunyu Feng, Xinhua Zhang, Hongyu Liu, David Junhao Zhang, Jinbo Xing, Yinhan Zhang, Ayden Yang, Zeyu Wang, and Qifeng Chen.

Follow-Your-Creation: Empowering 4D Creation through Video Inpainting.

arXiv preprint arXiv:2506.04590, 2025.

arXiv:2506.04590.

### S32 · Appendix A Evaluation Protocols

[原文定位](https://arxiv.org/html/2611.34693v1#A1)

This appendix provides the protocols, implementation details and extended measurements supporting the main paper. Sections B–C describe training and execution; Sections D–H expand the response and quality studies. Section J presents dataset examples and generated sequences. Figures and tables in the appendix carry an S prefix; citations share the bibliography with the main text.

### S33 · Evaluation sets and configurations.

[原文定位](https://arxiv.org/html/2611.34693v1#A1.SS0.SSS0.Px1)

E1 measures continuous response, E2 measures short-horizon control and paired quality, and E3 measures one-minute rollouts. E1 uses six seeds, four input rates and 60 s per trace, with 1857 scored presses per policy. The main interface has eight actions at 16 fps; the accelerated-playback interface restricts the same model to WASD at 32 fps, playing 16 fps-trained content at 2\times speed. E2 validation uses 48 states with eight three-second futures; independent testing uses 96 states. E3 validation uses ten scenes and independent testing uses 20 scenes. B1/B3 denote one-/three-latent update lengths; K denotes the number of candidate futures. One latent represents four video frames. Multi-future response comparisons use full coverage: eight of eight actions or four of four. One Future denotes held-action preparation with immediate regeneration on a key change.

### S34 · Input traces and response accounting.

[原文定位](https://arxiv.org/html/2611.34693v1#A1.SS0.SSS0.Px2)

Input events begin at 0.5 s and use gaps 0.15+\mathrm{Exp}(1/\lambda-0.15) seconds, where the exponential argument denotes its mean and \lambda\in\{0.5,1,2,4\} events/s. While a key is held, an event releases it with probability 0.2 and otherwise switches to a different key. An event during idle presses a key. New keys are sampled among the least-used eligible actions, with random tie-breaking; a key remains held until changed or released. Six trace seeds (0–5) give 120/231/505/1001 scored presses at the four respective event rates. Inputs in the first 50 s are scored; the final 10 s observe their responses. A direct response matches the requested action before it is superseded. Superseded inputs wait for the next served command, including release-to-repress intervals. An unobserved successor receives infinite latency; every scored input in the six-seed runs has an observed response.

The equal-rate-mixture CDF is F_{\rm mix}(t)=\frac{1}{4}\sum_{r}F_{r}(t) , where F_{r} is the empirical CDF within rate r . Quantiles use the generalized inverse \inf\{t:F_{\rm mix}(t)\geq p\} , equivalently assigning weight 1/(4N_{r}) to each event at rate r . Paired confidence intervals use 2000 seed-cluster bootstrap draws, retaining each seed’s four rates and all matched policies. Table S4 gives the per-rate results for the main deployments.

### S35 · Display and compute endpoints.

[原文定位](https://arxiv.org/html/2611.34693v1#A1.SS0.SSS0.Px3)

Input-to-commit ends when the selected latent is available to decode. Input-to-display includes decoding and software queueing; network and physical-display delays are excluded. Display ticks occur at the requested playback rate. A restart empty tick precedes the first response after idle; an ongoing empty tick follows it during held input. Both are normalized by held-key ticks, excluding initial startup. The queue threshold specifies the number of pending frames that triggers a decision; each committed latent appends four frames without flushing. GPU busy fraction divides recorded generation, commitment and decoding time by full-trace wall time.

### S36 · E2 control and fidelity.

[原文定位](https://arxiv.org/html/2611.34693v1#A1.SS0.SSS0.Px4)

The frozen switch-aware IDM reads three consecutive Wan latents. A shared engine-state mask confirms motion along the requested translation axis, yaw changes above 5^{\circ} , visible attack state, or jump take-off. The same real-branch mask applies to every model, covering 76.8%/77.8% of validation/test latents. Transition uses latent ages 0 and 1 within each action segment (0.5 s at 16 fps); settled accuracy uses ages \geq 2 . The same latent-index rule and real-branch mask apply to B1 and B3. Response delay compares the first generated and real recognition of the same switch, conditional on detection in both. LPIPS, PSNR and SSIM use matched real futures and Wan-VAE decoding. The teacher uses 30 denoising steps; deployed students use three.

The scorer is trained on held-action and switching clips, split by source trajectory and excluding evaluation-fork starts. It reaches 0.986/0.985 accuracy on real E2 validation/test latents. On all validation latents without masking, real/teacher/SolarWM-FT/normal/ShowNow accuracy is .951/.909/.808/.844/.818. On 1808 real switches from 80 held-out-map forks, it detects 1740 (96.2%) within the new segment, including 1649 (91.2%) at the switch latent. These calibration clips are separate from the generated-video test states.

### S37 · E3 rollout quality.

[原文定位](https://arxiv.org/html/2611.34693v1#A1.SS0.SSS0.Px5)

After 15 real introductory latents, each scene generates 60 s with a new key every 2 s; forward motion is twice as likely. Normal inference replays ShowNow’s recorded keys and nominal cameras. Key accuracy scores settled latents, at least two latent time steps (0.5 s) after switching. Feature distance (FD) compares 96-dimensional latent channel mean/std features against real video from the same scenes. Features are pooled across scenes within each five-second window; minute-average FD averages twelve windows. E3 uses TAEHV for display, while latent metrics are decoder-independent. Multi-seed results and their uncertainty appear in Sec. G.

### S38 · Appendix B Training and Implementation

[原文定位](https://arxiv.org/html/2611.34693v1#A2)

Training has three stages: multi-future adaptation, AnyFlow distillation [7, 13], and Self-Forcing refinement [12].

### S39 · Stage 1: Multi-future teacher training.

[原文定位](https://arxiv.org/html/2611.34693v1#A2.SS0.SSS0.Px1)

The teacher descends from the SolarWM/Wan2.2 backbone [13] and is adapted with bidirectional branch-tree attention. Each matched branch receives a common clean history and its own action and camera conditions. For branch k , x_{\sigma}^{(k)}=(1-\sigma)x_{0}^{(k)}+\sigma\epsilon and u^{(k)}=\epsilon-x_{0}^{(k)} . Branchwise flow matching follows Eq. 5, with the backbone scheduler’s timestep weight w(\sigma) and mean squared error over future elements. For K>1 , the shared-noise branch-difference auxiliary term is

\mathcal{L}_{\mathrm{diff}}=\frac{2w(\sigma)}{K(K-1)}\sum_{a<b}\left\|(v_{\theta}^{(a)}-v_{\theta}^{(b)})-(u^{(a)}-u^{(b)})\right\|_{2}^{2}.

(S1)

Shared noise gives u^{(a)}-u^{(b)}=x_{0}^{(b)}-x_{0}^{(a)} , so this term supervises differences between action-conditioned futures. Teacher training uses \mathcal{L}_{\mathrm{FM}}+0.25\mathcal{L}_{\mathrm{diff}} ; the auxiliary term is zero for K=1 . Switching adaptation continues from the held-action teacher.

Training mixes real, nominal and static camera conditions as described under Condition alignment below.

### S40 · Stage 2: AnyFlow causal distillation.

[原文定位](https://arxiv.org/html/2611.34693v1#A2.SS0.SSS0.Px2)

AnyFlow flow-map distillation transfers the teacher to a few-step student using tree teacher forcing [7, 13]. The ShowNow student uses one-latent causal chunks with up to fifteen history latents; the SolarWM-FT student uses three-latent chunks. Initial student training also applies 0.25\mathcal{L}_{\mathrm{diff}} on auxiliary updates, evaluating the instantaneous velocity at equal start and end times in the AnyFlow parameterization.

### S41 · Stage 3: Self-Forcing refinement.

[原文定位](https://arxiv.org/html/2611.34693v1#A2.SS0.SSS0.Px3)

We refine the student on its own autoregressive histories through Self-Forcing [12], using self-gradient forcing and distribution matching [35, 30]. Cache-free tree rollouts are replayed with teacher forcing to supply gradients; the adapted teacher and learned critic score samples using bidirectional tree attention. The critic updates each iteration and the student every fifth iteration. Unconditional teacher guidance removes both action and future camera motion. The final eight-action student uses three denoising steps.

### S42 · Training configurations.

[原文定位](https://arxiv.org/html/2611.34693v1#A2.SS0.SSS0.Px4)

SolarWM-FT and ShowNow use the same adapted teacher, training data and AnyFlow/distillation stages, with three- and single-latent blocks, respectively. Their student action learning rates are 10^{-4} and 3\times 10^{-4} , respectively; the initial student branch-difference loss weights are 0 and 0.25. Timing and quality use the same trained model within each deployment; the B1 student is fixed across scheduling policies.

### S43 · Branch conditioning.

[原文定位](https://arxiv.org/html/2611.34693v1#A2.SS0.SSS0.Px5)

Our generator uses the SolarWM/Wan2.2 5B latent video transformer backbone [13]. Action embeddings modulate transformer blocks and the output head through timestep conditioning. We also add a zero-initialized action projection to patch-embedded tokens, providing a direct residual signal.

Camera control uses the base model’s projective positional encoding. History uses recorded poses. At deployment, action-specific nominal curves specify translation and yaw, including view rotation for turning and vertical motion for jumping. At a key change, the next curve starts from the reached pose, so translation follows the updated view. Firing is represented through the action condition. Camera coordinates are rebased to the first latent and follow the base model’s frame-alignment convention. Simulator translation is scaled by 0.5; intrinsics use the base convention.

### S44 · Condition alignment.

[原文定位](https://arxiv.org/html/2611.34693v1#A2.SS0.SSS0.Px6)

To accommodate collisions and deployment conditions, training mixes real, nominal, and static future cameras. The final eight-action Stage 3 configuration uses real-camera probability 0.3 and static-camera probability 0.1. Nominal paths revert to real cameras when actual travel is below half the nominal distance. An unconditional mode removes future action and freezes the camera; single-trajectory examples use real or static/unconditional conditions. Evaluation uses nominal cameras.

### S45 · Causal training masks.

[原文定位](https://arxiv.org/html/2611.34693v1#A2.SS0.SSS0.Px7)

For causal teacher forcing, clean queries see clean tokens from their lineage up to their own chunk. Noisy queries see prior clean chunks within a bounded window and noisy tokens in their own chunk. A cache-free autoregressive window uses the corresponding chunk-causal mask for a clean prefix and candidate noisy blocks. Training uses compiled block masks.

### S46 · Appendix C Runtime and Preparation Cost

[原文定位](https://arxiv.org/html/2611.34693v1#A3)

Figure 3(c) separates shared-history savings from deployment optimizations. Both benchmarks use the B1 student, three sampling steps, 15 history latents, BF16, 864\times 480 resolution and an exclusive H100. Each benchmark uses ten warm-up updates followed by 100 CUDA-event measurements.

### S47 · Shared history.

[原文定位](https://arxiv.org/html/2611.34693v1#A3.SS0.SSS0.Px1)

Each shared-history benchmark configuration is built and freed separately. The independent batch runs eight sequences with duplicated persistent history K/V caches. Under FA2, shared-tree execution reduces generation from 301.8 to 271.6 ms and peak allocated memory from 32.8 to 17.1 GiB (Table S1). Serial independent generation takes 478.8 ms. The benchmark uses one scene. With identical history, keys, cameras and noise, tree/batched three-step outputs have mean absolute differences of .022/.027 and relative L_{2} differences of 3.7%/4.7% against serial BF16 execution. This check compares candidates from one shared history; Sec. G evaluates accumulated rollout differences.

Table S1: Matched eight-future generation. CUDA-event times in ms; peak allocated memory includes each configuration’s buffers and graph pool. These are generation-only measurements.

FA2 generation

P50

P99

GiB

Serial independent

478.8

481.0

16.0

Batched independent

301.8

304.3

32.8

Shared tree

271.6

274.3

17.1

### S48 · Complete GPU update.

[原文定位](https://arxiv.org/html/2611.34693v1#A3.SS0.SSS0.Px2)

The FA3 benchmark measures generation, commitment and TAEHV decoding jointly (Table S2). Deployment options are per-latent modulation, fused QKV projection, a fused GELU epilogue and fused commitment. Both rows retain the shared KV ring, FA3 and CUDA graphs. Both configurations complete all 100 updates within the 250 ms budget. Host preparation, scheduling and display waits are outside this GPU endpoint. The FA2 and FA3 deployment environments also differ in PyTorch version, so each table isolates its own comparison.

Table S2: Eight-future GPU budget with FA3. Times include generation, commitment and TAEHV decoding (ms); static compilation, one exclusive H100.

FA3 total update

P50

P90

P99

Deployment options off

235.1

236.8

238.0

All options on

229.9

231.2

232.8

Fused commitment moves the clean-history update into generation. With other options enabled, total GPU time is 228.6 ms with separate commitment and 229.9 ms with fused commitment. The post-decision path shortens from approximately 17.5 to 3.5 ms, including decoding. This relocation makes a prepared latent available sooner after input.

### S49 · Playback-time capacity.

[原文定位](https://arxiv.org/html/2611.34693v1#A3.SS0.SSS0.Px3)

In the main eight-action, one-frame-threshold runs, Reactive/One Future/Eight Futures use 19%/25%/80% GPU busy time and achieve 15.75/15.79/15.99 fps. Extra preparation occupies computation available while committed frames play. The next section reports both commit and display endpoints on these same traces.

### S50 · Appendix D Continuous-Stream Response

[原文定位](https://arxiv.org/html/2611.34693v1#A4)

Tables S3–S6 expand Tables 1 and 3. The six-seed runs share their scoring window and equal-rate estimator (Sec. A); they separate deployment, queue threshold and scheduling policy.

Table S3: Commit and presentation endpoints. Six seeds, same 1857 scored inputs, equal-rate-mixture all-press quantiles in ms; unobserved successors remain infinite.

Deployment

Read-ahead

Input-to-commit P50/P90/P99

Input-to-display P50/P90/P99

SolarWM-FT B3, FastTree

Auto (4 frames)

453/823/1336

620/983/1385

SolarWM-FT B3, FastTree

1 frame

493/871/1313

536/915/1370

ShowNow B1, FastTree

Auto (3 frames)

169/298/328

340/468/499

ShowNow B1, FastTree

1 frame

163/292/327

210/339/374

ShowNow Reactive, optimized

1 frame

136/269/298

211/344/373

ShowNow One Future, optimized

1 frame

86/221/258

211/344/374

ShowNow Eight Futures, optimized

1 frame

88/222/250

208/345/374

The FastTree one-frame comparison gives B3/B1 display medians of 536/210 ms. B3 achieves 14.50 fps with 5.91% ongoing empty ticks; four-frame automatic lead restores 15.76 fps with a 620 ms median. Within B1, optimized execution reduces busy time from 28% to 19% and input-to-commit median by 27 ms (95% CI [18,33]). The main table reports the full deployment contrast.

Table S4: Response by input rate. Input-to-display P50/P90/P99 (ms) from the main six-seed runs. The mixture column reproduces the equal-rate estimator; each remaining column scores one input rate on the same traces.

Deployment

Equal-rate mixture

0.5 events/s

1 event/s

2 events/s

4 events/s

ShowNow, Reactive

211/344/373

207/334/371

224/346/371

199/342/374

215/349/498

ShowNow, One Future

211/344/374

211/343/373

213/341/370

207/347/374

213/347/475

ShowNow, Eight Futures

208/345/374

226/338/371

207/352/371

209/355/521

197/331/453

SolarWM-FT, automatic lead

620/983/1385

587/934/1035

613/1012/2423

627/1014/1602

654/969/1087

### S51 · Where time is spent.

[原文定位](https://arxiv.org/html/2611.34693v1#A4.SS0.SSS0.Px1)

Table S5 decomposes directly served inputs into decision wait, post-decision generation, decoding and queue wait. Component means weight rates equally within the directly served subsets; all-press quantiles also include successor waits. One Future can regenerate before the logged selection decision, so its zero post-decision generation entry captures only the remaining work.

Table S5: Directly served input decomposition at 16 fps. Entries are equal-rate-weighted means in ms over directly served inputs in the first 50 s of the six-seed traces. Components sum per event; rounded entries can differ by 1 ms. The all-press quantiles additionally include successor waits. Generation is measured after the selection decision.

Deployment

Served inputs

Decision wait

Generation

Decode

Queue wait

Presentation

ShowNow Reactive

1730

92

49

3

63

208

ShowNow One Future

1732

104

0

4

100

207

ShowNow Eight Futures

1741

93

0

3

99

196

B1 FastTree Reactive, threshold 1

1725

89

78

3

41

211

SolarWM-FT, automatic threshold

1032

218

144

10

135

506

Automatic-lead SolarWM-FT serves 1032 inputs directly, 595 through a successor without idle and 230 across idle. Eight Futures gives 1741/89/27; both total 1857. SolarWM-FT minus Eight Futures display differences are 412/638/1011 ms, with paired 95% intervals [392,425]/[622,650]/[687,2051].

### S52 · Policy and queue effects.

[原文定位](https://arxiv.org/html/2611.34693v1#A4.SS0.SSS0.Px2)

At one-frame threshold, Eight minus One Future display differences are -3/+1/0 ms. At zero-frame threshold, Eight minus Reactive differences are -8/-2/-79 ms. Table S6 gives their intervals. The accelerated 32 fps runs use the same model restricted to four actions, playing 16 fps-trained content at 2\times speed. At zero threshold, Four minus One Future differences are -5/-4/-2 ms. Main-paper Table 3 reports all policy–threshold operating points, including FPS and both empty-tick rates.

Table S6: Six-seed paired presentation differences (ms). Equal-rate-mixture quantiles, 2000 paired seed-cluster bootstrap draws. Negative values favor multiple futures. The 32 fps result uses accelerated playback and zero-frame threshold.

Setting / contrast

\Delta P50 [95% CI]

\Delta P90 [95% CI]

\Delta P99 [95% CI]

16 fps, lead 1: Eight minus One Future

-3 [-8,+4]

+1 [-9,+7]

+0 [-1,+94]

16 fps, lead 0: Eight minus Reactive

-8 [-22,+7]

-2 [-8,+6]

-79 [-154,+35]

32 fps, lead 0: Four minus One Future

-5 [-8,+0]

-4 [-6,-1]

-2 [-3,-1]

### S53 · Protocol and endpoints.

[原文定位](https://arxiv.org/html/2611.34693v1#A5.SS0.SSS0.Px1)

The controlled study comprises 2650 matched pairs (5300 four-second model traces) on six H100s on a shared node: 600 eight-action lead-sweep pairs, 450 four-action lead-sweep pairs, 1000 uniform-phase pairs and 600 brief-input burst pairs. The evaluation uses the eight-action, three-step student, 15 real history latents, optimized BF16/FA3 CUDA graphs and TAEHV. Four-action runs restrict the same model to WASD. Method order is counterbalanced and configuration order reversed on alternate GPUs; each pair shares a scene, input and device. Ten scenes, all trial counts and input seeds are fixed before measurement. Both policies share a 6 ms selection guard and four-frame FIFO. The final changed command arrives L before a 2 s target and remains held through the end of the trace. We count a target hit when its first selected frame is scheduled no later than target +2 ms. Software presentation includes generation, commitment, decoding and queues. Both policies use the same input availability and commit rules. Every final command is served; unserved commands are assigned infinite latency.

The eight-action sweep tests leads of 0, 2, 4, 6, 8, 10, 15, 20, 30, 40, 50, 60, 80, 100, 125, 150, 175, 200, 225 and 250 ms, with 30 pairs per point. The four-action sweep uses the same grid through 125 ms. Separate controls sample L uniformly over the complete period, with 500 pairs per interface. Paired bootstrap intervals use 5000 resamples stratified by GPU; scene-cluster intervals provide a sensitivity check. Pointwise target-hit intervals are Wilson intervals.

Table S7: Uniform-phase response controls. Each interface uses 500 paired GPU switches. Input lead is uniform over the full four-frame period: 250 ms at 16 fps and 125 ms at 32 fps. The latter plays 16 fps-trained content at 2\times speed.

Interface

Preparation

Display P50/P90/P99 (ms)

Target met (%)

Eight actions, 16 fps

One Future

139.5/236.6/253.8

83.8

Eight Futures

139.3/235.4/253.2

96.8

Four actions, 32 fps

One Future

71.1/115.8/129.5

64.0

Four Futures

67.0/117.2/130.7

89.0

For eight actions, the paired mean latency reduction is 9.25 ms (95% CI [7.00,12.00]; scene-cluster CI [6.75,11.75]), and target attainment increases by 13.0 percentage points [10.2,16.0]. Four actions give 9.19 ms [7.44,10.94] and 25.0 points [20.6,29.6]. The full-distribution percentiles in Table S7 remain close; the improvement is concentrated in meeting the display deadline.

Figure S1 extends the eight-action lead sweep in the main text to the four-action, 32 fps interface. With stationary arrivals and independent display phase, lead to a periodic target is uniform over the period. The 6–40 ms window therefore occupies 13.6% of a 250 ms period and 27.2% of a 125 ms period. The uniform-phase control measures the average over the complete period. At leads of 50–125 ms, Four Futures has some lower target-hit estimates than One Future. Its 119.5 ms fused update plus 3.45 ms decode leaves approximately 2 ms within the 125 ms period; the sweep retains candidate-readiness and scheduling misses.

### S54 · Brief-input bursts.

[原文定位](https://arxiv.org/html/2611.34693v1#A5.SS0.SSS0.Px2)

The 600 burst pairs cover both interfaces at mean inter-command gaps of 30, 50 and 80 ms, with 100 pairs per setting. Each burst has five commands; the final command arrives 10–40 ms before the target and remains held. Eight Futures meets that target in all trials, versus 0–8% for One Future; the four-action rates are 92–99% versus 0–2%. At 16 fps and 30/50 ms gaps, neither policy displays any of the 400 intermediate commands before their successors. These trials measure final-command settling; the uniform-phase controls in Table S7 cover the complete arrival period.

Figure S1: Measured four-action response window at a 32 fps playback target. Thirty paired trials per lead, with the same checkpoint and scheduling rules as Figure 3. Error bars show median-bootstrap or Wilson 95% intervals. The lead sweep measures target attainment across input phases; beyond 50 ms lead, single-future preparation often meets the target too. Playback is 2\times the 16 fps training rate.

### S55 · Appendix F Generation Cost at Native Playback

[原文定位](https://arxiv.org/html/2611.34693v1#A6)

We run the student on an exclusive H100 with optimized execution, four actions (W/S/A/D), one-frame queue threshold and native 16 fps playback. Each policy receives identical traces at the four input rates in Sec. A, 60 s per trace and three seeds (921 scored inputs per policy per sampling-step setting). Increasing sampling steps from three to four to six raises single-candidate generation plus fused commitment from 50 to 63 to 89 ms; four-candidate updates cost 121/156/226 ms. Those update costs include generation and fused commitment. The presentation measurements below additionally include TAEHV decoding and queueing.

Table S8: Measured native-playback cost sweep. Presentation quantiles in ms from equal-rate mixtures over 921 scored inputs (first 50 s of 60 s traces). Superseded inputs retain successor waiting. All configurations have zero ongoing empty ticks. Four Futures achieves 16.00 fps at six steps, versus 15.56/15.64 for Reactive/One Future.

Steps

ShowNow policy

P50

P90

P99

Restart empty ticks (%)

GPU busy (%)

3

Reactive

219

345

373

1.56

19

3

One Future

216

348

373

1.24

25

3

Four Futures

226

349

373

0.05

43

4

Reactive

215

345

374

1.78

23

4

One Future

216

346

373

1.54

31

4

Four Futures

223

349

373

0.06

56

6

Reactive

217

348

498

2.77

32

6

One Future

215

344

374

2.24

43

6

Four Futures

211

345

373

0.03

81

With increasing sampling cost, Four Futures’ paired commit-median advantage over Reactive grows from 43 to 54 to 84 ms (95% CIs for Four minus Reactive: [-48,-37] , [-57,-48] , [-107,-74] ). Presentation P50 differences are +7\,[2,13] , +8\,[4,14] and -6\,[-25,4] ms. Broader preparation incurs a small median cost at three and four steps while improving restart continuity. At six steps, its presentation P99 difference is -125\,[-189,-103] ms; One Future minus Reactive also gives a P99 difference of -124\,[-188,-100] ms. Bootstrap estimates use 2000 paired resamples of three seed clusters. Differences are computed before rounding displayed quantiles.

### S56 · Independent states and conditioning.

[原文定位](https://arxiv.org/html/2611.34693v1#A7.SS0.SSS0.Px1)

Table S9 reports the fixed eight-action student on validation and independent test states. Normal inference recomputes history with a cache-free tree sampler; real-time inference caches history and prepares eight candidates. Conditioning controls remove actions and/or camera motion at inference without retraining. Removing the action input at inference reduces validation accuracy from .874 to .200; additionally freezing the future camera gives .139. The independent test uses 96 states disjoint from the validation states used for model selection.

Table S9: E2 quality and conditioning. Validation/test use 48/96 states with eight futures each, the frozen switch-aware IDM and Wan VAE. LPIPS and PSNR cover the first second. Input-removal controls are evaluated on validation states.

Validation

Independent test

Inference / condition

Accuracy \uparrow

LPIPS \downarrow

PSNR \uparrow

Accuracy \uparrow

LPIPS \downarrow

PSNR \uparrow

SolarWM-FT

.793

.401

18.80

.791

.394

18.96

ShowNow, normal

.874

.416

18.06

.852

.415

18.02

ShowNow, real time

.860

.437

17.64

.853

.427

17.87

Normal, no action, static camera

.139

.494

16.83

—

—

—

Normal, camera only

.200

.495

16.68

—

—

—

### S57 · Runtime decoder.

[原文定位](https://arxiv.org/html/2611.34693v1#A7.SS0.SSS0.Px2)

Using TAEHV on the same saved E2 validation rollouts, while keeping the Wan-decoded real reference, gives one-second LPIPS/PSNR/SSIM of .407/19.63/.572 for the teacher, .422/18.89/.559 for SolarWM-FT and .456/17.76/.530 for ShowNow. TAEHV increases LPIPS by .019–.034 across models and horizons; PSNR changes by at most .13 dB and SSIM by at most .002. Model ordering is preserved. Real latents decoded by TAEHV versus Wan VAE give LPIPS .141, PSNR 30.39 dB and SSIM .834. Latent IDM scores are unchanged.

### S58 · Feature distance.

[原文定位](https://arxiv.org/html/2611.34693v1#A7.SS0.SSS0.Px3)

For each latent z\in\mathbb{R}^{48\times H\times W} , concatenate its per-channel spatial means and standard deviations into \phi(z)\in\mathbb{R}^{96} . Each five-second generated window contributes 20 latents per scene, pooled across 20 scenes. The fixed real pool contains all stored latents from the eight recorded branches of those scenes and is shared across windows. With empirical means and sample covariances, we compute

\begin{split}\mathrm{FD}={}&\|\mu_{g}-\mu_{r}\|_{2}^{2}+\mathrm{tr}(\Sigma_{g}+\Sigma_{r})\\

&-2\sum_{i}\sqrt{\max(\mathrm{Re}\,\lambda_{i}(\Sigma_{g}\Sigma_{r}),0)},\end{split}

(S2)

where \lambda_{i} are eigenvalues. Features use float-converted latents without further normalization. Minute-average FD averages twelve window scores, then noise seeds; endpoint FD uses the final five-second window at the specified update count.

### S59 · One-minute rollouts.

[原文定位](https://arxiv.org/html/2611.34693v1#A7.SS0.SSS0.Px4)

Table S10 expands the long-horizon results in the main text on 20 held-out scenes. Deployed and fusions-off configurations use nine paired noise seeds; normal inference and SolarWM-FT use three seeds. Fusions-off disables the four options listed in Sec. C, retaining the KV ring and FA3. Quality rollouts execute with explicit noise tensors; runtime benchmarks use CUDA graphs. FD intervals use 1000 two-level scene-and-seed percentile bootstrap draws, rebuilding feature pools after resampling scenes. Scene draws are shared across configurations; deployed/fusions-off seeds are paired and reference seeds are resampled independently.

Table S10: One-minute E3 quality across noise seeds. Same 20 test scenes, keys and nominal cameras. FD pools scenes within each five-second window and averages twelve windows. Ranges span noise seeds; intervals use the two-level bootstrap described in the text.

E3 configuration

Noise seeds

Mean FD (seed range)

FD 95% CI

Mean key accuracy (seed range)

ShowNow, real time

9

11.4 (6.2–17.3)

[6.16, 22.83]

.772 (.735–.794)

ShowNow, fusions off

9

8.3 (5.5–11.4)

[5.21, 16.10]

.785 (.766–.807)

ShowNow, normal inference

3

6.3 (4.3–9.8)

[4.21, 13.52]

.801 (.790–.813)

SolarWM-FT

3

3.4 (3.3–3.5)

[3.25, 5.10]

.912 (.904–.922)

Relative to deployment, fusions-off, normal inference and SolarWM-FT have FD differences of -3.06 , -5.12 and -7.94 , with two-level 95% intervals [-11.08,1.70] , [-14.89,1.18] and [-18.30,-2.38] . The corresponding nine-seed fusions-off key-accuracy difference is +.014 (two-level interval [-.012,.047] ). Short-horizon deployed/fusions-off accuracy is .860/.854 on validation and .853/.851 on test, with test LPIPS .427/.427. Long-horizon fidelity varies across inference paths and rollout depths; the intervals report the observed seed and scene variation.

### S60 · Aligned autoregressive depth.

[原文定位](https://arxiv.org/html/2611.34693v1#A7.SS0.SSS0.Px5)

B1 performs 240 updates per minute; B3 performs 80. At 80 updates, three-seed endpoint FD is 4.0 for normal B1, 9.8 for deployed B1 and 4.1 for SolarWM-FT. These endpoints represent 20 s for B1 and 60 s for B3, using five-second endpoint windows across the same 20 scenes. Their scripted histories contain approximately ten/thirty switches. This diagnostic aligns update count while duration and encountered actions differ.

### S61 · G.1 Detected Action-Effect Latency

[原文定位](https://arxiv.org/html/2611.34693v1#A7.SS1)

We additionally evaluate the same 96 held-out E2 test states used in the independent quality evaluation, disjoint from the main-table validation scenes. Each 8 s episode starts with a press at 0.5 s, followed by isolated changes every 1.0–1.25 s; only presses through 6 s are scored, giving 500 events per configuration. ShowNow runs at 16 fps with eight actions and one-frame lead; the three policies are interleaved by scene, with reversed order for the second half. SolarWM-FT uses trained B3 with automatic lead. Both columns in Table S11 use the same 500 events.

Table S11: Offline action-response proxy on isolated switches. P50/P90/P95 in ms. The IDM endpoint assigns recognition to the central latent and retains successor waiting; display uses the same 500 inputs.

Configuration

IDM / successor

Display

ShowNow, Reactive

297/711/1061

229/348/361

ShowNow, One Future

302/700/1072

230/349/362

ShowNow, Eight Futures

297/815/1238

230/348/361

SolarWM-FT

603/987/1027

603/962/1008

SolarWM-FT minus Eight Futures has detected-effect differences of 306/173/ -210 ms, with paired scene-cluster 95% intervals [282,336] / [34,288] / [-377,142] (2000 resamples). Median and P90 favor ShowNow; the P95 point estimate favors SolarWM-FT and its interval crosses zero.

Detection uses a frozen IDM over latents (t-1,t,t+1) and assigns the result to the first displayed frame of latent t . Detection is quantized to one latent (250 ms); the t+1 context can assign an effect up to one latent early. Successor timing measures the wait until a later command appears when the original command is superseded. Unobserved successors retain +\infty . The fractions without an observed effect or successor are 0.8%, 0.4%, 0.2% and 0.0% for Reactive, One Future, Eight Futures and SolarWM-FT, respectively. The endpoint therefore combines action detection with successor waiting.

### S62 · Appendix H ShowNow-33B Extension

[原文定位](https://arxiv.org/html/2611.34693v1#A8)

ShowNow-33B fine-tunes the released five-latent, four-step SolarWM-H3 generator for single-latent, three-step generation with an optimized engine. Generation and commitment are timed with eight-way B300 sequence parallelism at 1344\times 768 . The evaluation models an additional, independent decoder GPU: decoding is represented by a fixed 47 ms per latent, calibrated from a separate B300 SolarRenderer demo using the same H3 VAE and resolution. Generation and decoding overlap in this model.

A single-latent result becomes available at commitment time plus 47 ms. For a five-latent block, latent j becomes available at commitment time plus (j+1)47 ms, for j=0,\ldots,4 . A playback thread consumes available frames in order at 24 fps and records empty ticks when the next frame is unavailable. Latency runs from input to scheduled presentation of the first frame conditioned on that input, retaining successor waiting for superseded commands. The protocol uses six seeds, four refractory-Poisson rates, 60 s traces and 1862 scored inputs in the first 50 s; quantiles use an equal-rate mixture. Inter-GPU transfer, client networking and physical display delay are excluded.

Table S12: ShowNow-33B hybrid timing study. GPU generation and commitment are measured; an independent ninth GPU is modeled with fixed 47 ms decoding per latent. Empty time is normalized by held-key time. The single-latent rows use the single-latent inference engine; the native model uses four sampling steps and the adapted model three. Working points vary selection lead.

Deployment

Selection lead

P50/P90/P99 (ms)

Empty time (%)

Playback FPS

SolarWM-H3, native Reactive

Automatic

862/1138/1202

0.0

24.06

ShowNow-33B, Reactive

Automatic

311/396/413

0.0

24.12

ShowNow-33B, One Future

1 frame

167/229/249

8.4

22.08

ShowNow-33B, One Future

2 frames

196/269/290

2.2

23.58

ShowNow-33B, One Future

3 frames

232/307/330

0.8

23.94

The single-latent Reactive working point reduces median modeled-pipeline latency by 64% relative to the native deployment. One Future with three-frame lead further lowers the median from 311 to 232 ms, with 0.8% empty time. Block size, sampling steps, runtime and selection policy contribute jointly to these deployment differences. A one-frame lead is 41.7 ms, below the assumed decode time; two and three frames provide 83.3 and 125 ms. The calibration demo measures about 47 ms for the first latent and 49 ms after startup; the timing model uses the fixed first-latent value throughout.

Quality evaluation on 32 videos reports PSNR gaps of 1.5–2.1 dB relative to the native model. From static history, action directions are generally correct with weaker forward motion; conflicting commands can fail to override existing motion history. Latency tracks newly conditioned frames independently of whether the commanded motion is correctly expressed. Timing and the 32-video quality diagnostic use different adaptation checkpoints. Figure S5 is a separate recorded-camera showcase; these measurements and selected visuals describe their respective evaluations.

### S63 · Response and command retention.

[原文定位](https://arxiv.org/html/2611.34693v1#A9.SS0.SSS0.Px1)

Response can exceed one 250 ms update when a command is superseded before commitment: successor waiting can span later inputs or released-key intervals. Decoding and queueing add to presentation latency. All such events remain in the continuous-stream estimator. At rapid input rates, multiple changes can occur within one latent, so the committed stream follows the selected command and may omit intermediate commands.

### S64 · Scene memory and fidelity.

[原文定位](https://arxiv.org/html/2611.34693v1#A9.SS0.SSS0.Px2)

The framework optimizes response scheduling and supports short-horizon action changes. It uses bounded visual history, with no explicit persistent scene memory or revisit-consistency objective. Long rollouts can drift in appearance or reconstruct revisited regions differently. The multi-seed results in Sec. G quantify the accompanying quality changes. Shared attention is algebraically equivalent over the allowed partitions; cached and cache-free autoregressive executions can still accumulate numerical and history differences.

### S65 · Data and action coverage.

[原文定位](https://arxiv.org/html/2611.34693v1#A9.SS0.SSS0.Px3)

Matched training futures require a simulator or game engine that can restore a common state and record alternative outcomes and camera poses. Multi-action evidence covers eight mutually exclusive ViZDoom controls and synthetic input traces; the 33B extension evaluates single-future camera-conditioned generation across broader scenes. Larger discrete or continuous control spaces call for limited candidate budgets guided by action predictions or sampled proposals. Real-player traces and perceptual evaluation would connect scheduled-frame gains to user experience.

### S66 · Appendix J Qualitative Examples

[原文定位](https://arxiv.org/html/2611.34693v1#A10)

The following pages separate simulator observations, multi-future predictions and continuous generated streams. The ViZDoom panels emphasize readable scenes and retain their original brightness. The 33B showcase uses selected sequences across indoor, outdoor and game scenes; its source selection filters collapsed or severely blurred outputs and ranks LPIPS within each source.

Figure S2 shows eight shared simulator states under all eight actions. Figure S3 shows predictions at two times from common histories. Figure S4 shows generated streams under changing keys. Figure S5 expands nine ShowNow-33B sequences at four timestamps, following recorded camera trajectories. The galleries illustrate matched data, action-conditioned futures, changing-input sequences and scene diversity. Quantitative timing is evaluated in Sections D–F.

Figure S2: Matched dataset futures. Each row shares one simulator state; columns show eight fixed actions at 1.5 s (frame 47 of the 32 fps source). All panels are simulator observations.

Figure S3: Eight predictions from one history. Each state appears at 0.75 and 1.5 s; columns hold eight distinct actions throughout. Normal inference with Wan-VAE decoding; all panels are generated.

Figure S4: Generated sequences under changing input. Sixteen branches across five scenes from the real-time path, decoded with Wan VAE. Snapshots are 0.25 s apart; labels show the action conditioning each displayed latent. These saved rollouts illustrate visual changes across inputs.

Figure S5: ShowNow-33B expanded sequences. The nine cases from Figure 5(b), in row-major order, with scene descriptions and source IDs. Columns sample clip-relative times 0, 2, 4 and 6 s under recorded camera trajectories. The single-latent 33B variant uses three sampling steps at 1344\times 768 .
