---
schema_version: 1
kind: original_snapshot
title: 'VoxWM: A Self-Evolving Voxel World Model'
source_id: paper-483a13b3-1abd-4d15-91c0-6eceef41d9c7
source: arXiv
authors:
- Tian, Xingjian
- Tan, Zhehan
- Chen, Hongyi
- Xie, Guohuan
- Zhang, Haoqin
- Huang, Xinhao
published_at: '2026-12-22'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.37697v1
captured_at: '2026-12-23T13:46:53.329827+00:00'
content_sha256: 567175f69d1492c75cb13db82dc8409118fbb38a78eb996e0064f77e860324a6
coverage: full_text
research_coverage: full_text
---

# VoxWM: A Self-Evolving Voxel World Model

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.37697v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.37697v1)；响应 SHA-256：`c3bc2601d1fd9f3bac84089b807470c6b728693a952b35ea43cc2d447878ff29`；抓取时间：2026-12-23T13:46:04.661237+00:00。
- [text/html](https://arxiv.org/html/2612.37697v1)；响应 SHA-256：`fdfe5a955440ea0751e2206332c134ffe72e55932c90cf65eb512b7f3ba94242`；抓取时间：2026-12-23T13:46:14.906351+00:00。

## 抽取正文

### S1 · VoxWM: A Self-Evolving Voxel World Model

[原文定位](https://arxiv.org/html/2612.37697v1)

Xingjian Tian

Zhehan Tan

Hongyi Chen

Affiliation: Guohuan Xie

Haoqin Zhang

Xinhao Huang

Affiliation: Tsinghua University

Email: tianxingjian0520@gmail.com

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.37697v1#abstract1)

Interactive world models struggle to combine unbounded spatial persistence, faithful editing, autonomous dynamics, and drift-free observation because existing video and coupled 3D-state pipelines entangle memory, physics, and appearance inside bounded rollouts. We introduce VoxWM (Self-Evolving Voxel World Model), a decoupled paradigm centered on an unbounded, explicit Global Voxel Map as the sole cross-module and cross-frame state interface. Deterministic external storage handles spatial addressing and user interaction exactly, while independent neural operators—communicating strictly via discrete voxel reads and writes—perform neighbor-conditioned spatial expansion (VoxGen), autonomous off-screen physical evolution with static-preservation gating (VoxEvolve), and stateless single-frame rendering (Vox2Pix). On closed-loop end-to-end benchmarks, VoxWM cuts long-horizon revisit LPIPS by 76%–81%, retains 100% of live structural edits after extended excursions, and improves off-screen dynamic evolution IoU by 3.4 \times –4.4 \times , with component benchmarks confirming strong evolution stability, coherent 3D completion, and drift-free rendering. These results highlight explicit external 3D state paired with modular neural operators as an effective, promising design for persistent, self-evolving world models.

Figure 1: End-to-end 30 s interactive rollout of VoxWM from an empty world. VoxWM progresses through five milestones—(1) empty-world genesis ( t=0 ), (2) interactive landmark building, excavation, and separated water and lava injection ( t=150 ), (3) frontier terrain expansion ( t=460 ), (4) extended exploration ( t=510 ), and (5) closed-loop return ( t=720 )—shown in 3D voxels with embedded first-person neural RGB views. The bottom-left Global Voxel Map tracks the closed camera path as the world grows from 27 to 132 chunks. With zero edits after t=150 , the built landmark returns intact while water and lava autonomously spread into sustained contact.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.37697v1#S1)

Interactive world models aim to simulate open-ended 3D environments where an agent explores uncharted space, modifies the scene interactively, and observes coherent visual feedback over extended horizons. Realizing such simulators demands maintaining exact spatial consistency across arbitrary excursions, faithfully preserving user edits, supporting autonomous off-screen environmental dynamics, and generating drift-free views from any viewpoint—a combination that remains difficult for neural world models.

Existing paradigms struggle to satisfy these requirements jointly because they entangle memory, dynamics, and appearance inside bounded rollouts. Pixel-history and memory-augmented video models (Campbell et al., 2024; Xiao et al., 2025; He et al., 2025) rely on sliding frame buffers or retrieved 2D tokens, suffering forgetting, geometric drift, and visual collapse beyond the context window. Coupled 3D-state models such as PERSIST (Garcin et al., 2026) pair explicit voxels with video diffusion, yet intertwine synthesis, dynamics, and autoregressive rendering within a bounded local window, leaving long-horizon persistence fragile and autonomous evolution stalled.

We instead separate deterministic state bookkeeping from learned neural computation, echoing programmatic world representations (Tang et al., 2024; Chen et al., 2026). We introduce VoxWM (Self-Evolving Voxel World Model), a decoupled paradigm centered on an unbounded, explicit persistent 3D Global Voxel Map \mathcal{M} as the sole state interface across modules and across time. An external programmatic layer manages unbounded storage, terrain immutability, and deterministic interaction with zero approximation error, while independent neural operators for expansion (VoxGen), autonomous dynamics (VoxEvolve), and stateless rendering (Vox2Pix) interact strictly via local discrete reads and writes on \mathcal{M} .

Together, these choices unlock four core capabilities within a single live simulation, as exemplified by the 30 s empty-world rollout in Figure 1. First, the world expands seamlessly on demand from an empty map without degrading visited terrain. Second, interactive structural modifications persist losslessly across extended excursions, even after prolonged absence from the active neighborhood. Third, environmental physics evolves autonomously without user intervention—including outside the camera frustum—sustaining continuous fluid spread and interaction. Fourth, loop-closing revisits yield coherent, drift-free observations faithful to both preserved edits and evolved physical state.

We evaluate VoxWM end-to-end as an interactive system alongside targeted component benchmarks. Our contributions are threefold:

•

Decoupled persistent-state paradigm. We propose VoxWM, offloading unbounded spatial storage and deterministic interaction to an external 3D Global Voxel Map \mathcal{M} so discrete 3D state serves as the sole interface among independent neural operators.

•

Decoupled modular design and end-to-end system. Around \mathcal{M} , we design specialized decoupled modules for neighbor-conditioned spatial generation (VoxGen), deterministic external interaction, autonomous off-screen evolution (VoxEvolve), and history-free single-frame rendering (Vox2Pix), integrating them into one closed-loop simulator capable of continuous world creation, live editing, autonomous evolution, and drift-free observation.

•

Comprehensive end-to-end and component validation. On end-to-end benchmarks, VoxWM cuts long-horizon static revisit LPIPS by 75.9%–81.4% with zero visual collapse over strong video-memory and coupled 3D-state baselines, while achieving near-perfect static edit retention (0.9990 IoU) and a 3.4 \times –4.4 \times gain in off-screen dynamic evolution IoU. Component-level evaluations further confirm decisive complementary advantages across autonomous physics, seamless cross-boundary expansion, and zero-drift rendering.

### S4 · 2.1 Interactive video world models and long-horizon memory

[原文定位](https://arxiv.org/html/2612.37697v1#S2.SS1)

Early neural world models learned latent dynamics for planning and policy optimization in reinforcement learning (Ha and Schmidhuber, 2018; Hafner et al., 2025). Recent generative simulators scale to action-conditioned interactive video synthesis via autoregressive diffusion or transformers (Bruce et al., 2024; Parker-Holder et al., 2024; Alonso et al., 2024; Valevski et al., 2025; Chen et al., 2024; Campbell et al., 2024; Guo et al., 2025; He et al., 2025). While achieving strong short-horizon fidelity, encoding the entire environment inside a bounded frame buffer or key-value cache induces compounding error: revisited scenes drift, user edits disappear, and long trajectories frequently collapse. Memory-augmented video models retrieve past frames by camera pose or spatial proximity (Xiao et al., 2025; Google DeepMind, 2025), yet retrieved images remain lossy, view-dependent 2D projections that cannot reconcile unseen viewpoints or propagate physical updates outside the camera frustum. VoxWM resolves this bottleneck by replacing pixel-history memory with an explicit, view-independent 3D persistent state.

### S5 · 2.2 Persistent 3D world models and volumetric scene generation

[原文定位](https://arxiv.org/html/2612.37697v1#S2.SS2)

Volumetric approaches model 3D geometry directly for spatial coherence—via sparse-voxel diffusion (Ren et al., 2024), tri-plane extrapolation (Wu et al., 2024), interactive 3D Gaussians (Yu et al., 2025), or point-cloud-guided video synthesis (Ren et al., 2025)—but target static scenes or view-conditioned rendering proxies rather than autonomous physical change. Within discrete block worlds, Dream-Cubed (Merino et al., 2026) trains a masked discrete diffusion model for controllable 3D synthesis and inpainting, yet omits temporal evolution and closed-loop visual simulation. Closest to our work is PERSIST (Garcin et al., 2026), which pairs an explicit 3D voxel state with autoregressive video diffusion. However, PERSIST confines its voxel state to a bounded local window, entangles spatial synthesis and dynamics within one autoregressive backbone, and retains autoregressive RGB rendering—causing long-horizon persistence to erode, autonomous dynamics to stall, and visual drift to accumulate. VoxWM removes these couplings through an unbounded external Global Voxel Map \mathcal{M} and three specialized modules (VoxGen, VoxEvolve, and Vox2Pix).

### S6 · 2.3 Learned physical dynamics and explicit state management

[原文定位](https://arxiv.org/html/2612.37697v1#S2.SS3)

Learned physics simulators such as Graph Network-based Simulators (Sanchez-Gonzalez et al., 2020) and MeshGraphNets (Pfaff et al., 2021) demonstrate that predicting local residual transitions directly over explicit spatial states yields far more stable rollouts than learning dynamics through entangled visual observations, though they address continuous particle or mesh systems rather than sparse physical events inside large static 3D worlds. In parallel, programmatic world models (Tang et al., 2024; Dainese et al., 2024; Chen et al., 2026) show that explicit external data structures handle exact bookkeeping and deterministic interaction far more reliably than neural hidden states. VoxWM unites both principles in an interactive 3D world model: external voxel storage guarantees unbounded persistence and exact interaction, enabling specialized neural operators to focus solely on spatial generation, localized physical evolution, and stateless rendering.

### S7 · 3 Method: VoxWM

[原文定位](https://arxiv.org/html/2612.37697v1#S3)

As illustrated in Figure 2, VoxWM organizes 3D world simulation around a single unbounded discrete Global Voxel Map \mathcal{M} acting as the sole interface across modules and across time. Around \mathcal{M} , four decoupled responsibilities form a closed self-evolving loop: between steps, an external programmatic layer deterministically applies locomotion and edits to \mathcal{M} ; when exploration enters unvisited space, VoxGen synthesizes new 3D regions conditioned on persisted surroundings without altering visited terrain; at every step, VoxEvolve autonomously advances active local dynamics—including off-screen space—while keeping static geometry intact; and Vox2Pix renders single-frame observations from local 3D geometry and camera pose with zero RGB history.

Figure 2: Decoupled system architecture of VoxWM. An unbounded, explicit Global Voxel Map \mathcal{M} acts as the sole cross-module and cross-frame state interface, separating deterministic external storage and user interaction from three independent neural operators—VoxGen, VoxEvolve, and Vox2Pix—with no direct cross-module latent coupling.

### S8 · 3.1 Explicit persistent world state and shared voxel representation

[原文定位](https://arxiv.org/html/2612.37697v1#S3.SS1)

The persistent world state is an unbounded sparse dictionary \mathcal{M} mapping integer chunk coordinates to non-overlapping 16\times 16\times 16 voxel chunks over a K=1{,}670 vocabulary encoding material identity and local physical state (e.g., fluid level, orientation, or combustion state). Simulation runs at 24\,\text{Hz} , confining active neural computation around the observer to the local 3\times 3\times 3 neighborhood (27 chunks, 48^{3} voxels); unvisited chunks remain empty until explored, while departing chunks persist indefinitely in \mathcal{M} without decay. Each step executes four stages strictly via discrete reads and writes on \mathcal{M} : (i) external interaction applies locomotion, viewpoint control, rigid collision, block placement or destruction, and fluid or fire interventions; (ii) VoxGen synthesizes missing active chunks; (iii) VoxEvolve updates all 27 active chunks in parallel; and (iv) Vox2Pix renders the RGB view from the local 48^{3} crop and camera pose.

For compact continuous processing, a shared frozen 3D Voxel VAE (Kingma and Welling, 2014) acts strictly as an internal per-module codec, compressing 32D-embedded 16^{3} chunks by 64\times into 16\times 4^{3} latent grids and decoding back to K -way voxel logits. Because dynamic voxels are sparse, we train the codec with a reconstruction-prioritized masked loss:

\mathcal{L}_{\text{VAE}}=\lambda_{\text{st}}\,\mathcal{L}_{\text{static}}+\lambda_{\text{du}}\,\mathcal{L}_{\text{dyn-unchanged}}+\lambda_{\text{dc}}\,\mathcal{L}_{\text{dyn-changed}}+\beta\,\mathcal{L}_{\text{KL}},

(1)

using subset cross-entropy weights (0.50,0.25,0.25) and \beta=10^{-6} to prioritize exact discrete recovery. Once frozen, no latent crosses module boundaries or persists across steps (Appendix A).

### S9 · 3.2 VoxEvolve: autonomous physical evolution

[原文定位](https://arxiv.org/html/2612.37697v1#S3.SS2)

VoxEvolve is a chunk-wise spatiotemporal Transformer operating in the shared Voxel VAE latent space. At each step t , it updates all 27 active chunks synchronously in parallel from the pre-step snapshot \mathcal{M}_{t} , enabling fluid flow, combustion, and solidification to evolve off-screen while preserving static structure. Rather than regenerating absolute states—which wastes capacity on static terrain and compounds reconstruction drift—VoxEvolve predicts residual latent increments from each chunk’s current latent z_{t} , sliding temporal history \mathcal{H}_{t} , and six face-adjacent neighbor latents \mathcal{N}_{6} :

\Delta\hat{z}_{t}=f_{\phi}(z_{t},\,\mathcal{H}_{t},\,\mathcal{N}_{6}),\qquad\hat{z}_{t+1}=z_{t}+g\,\Delta\hat{z}_{t},

(2)

where g\in(0,1) is a predicted chunk-level change probability.

Over each chunk’s 64 latent cells, f_{\phi} factorizes temporal and spatial reasoning. A temporal encoder applies masked self-attention across up to W=48 past per-cell latent differences—uniformly supporting zero-to- W history while absorbing external edits at t+1 —paired with compact elapsed-step clocks for multi-step pacing. A spatial Transformer fuses current latents, motion summaries, 3D cell coordinates, and clocks via intra-chunk self-attention and cross-attention to the six direction-tagged face neighbors, propagating fronts across 16^{3} seams. To protect static terrain from VAE decoding noise, a category-agnostic dual gate with thresholds (\tau_{c},\tau_{v})=(0.5,0.8) filters writebacks:

\text{Decode chunk}\iff g>\tau_{c},\qquad\text{Commit voxel }u\iff\max_{k}p_{u,k}>\tau_{v}\;\land\;\hat{y}_{u}\neq x_{u},

(3)

where p_{u} and \hat{y}_{u} denote decoded token probabilities and the argmax prediction at voxel u , skipping static decoding altogether and committing only high-confidence changes.

Because most chunks stay static at 24\,\text{Hz} , we train VoxEvolve with a balanced composite objective:

\mathcal{L}_{\text{Evolve}}=\mathcal{L}_{\text{state}}+\lambda_{\text{chg}}\,\mathcal{L}_{\text{change}}+\lambda_{\text{st}}\,\mathcal{L}_{\text{static}}+\lambda_{\text{gate}}\,\mathcal{L}_{\text{gate}},

(4)

combining dual-space next-step supervision ( \mathcal{L}_{\text{state}} ), focused supervision on transitioning subsets ( \mathcal{L}_{\text{change}} ), static deviation and zero-delta regularization ( \mathcal{L}_{\text{static}} ), and class-balanced gate cross-entropy ( \mathcal{L}_{\text{gate}} ). Random history-prefix dropout during training lets the same Transformer generalize from zero-history starts to sustained rollouts (Appendix A).

### S10 · 3.3 VoxGen: neighbor-conditioned spatial generation

[原文定位](https://arxiv.org/html/2612.37697v1#S3.SS3)

VoxGen is a neighbor-conditioned latent Flow Matching Diffusion Transformer (Peebles and Xie, 2023; Lipman et al., 2023) that synthesizes unexplored 16^{3} chunks without altering persisted terrain. Conditioned on whatever persisted chunks exist among the 26 surrounding neighbors, VoxGen predicts a velocity field over the target chunk’s 64 standardized latent cells. Each Transformer block combines timestep-conditioned adaptive layer normalization, intra-chunk 3D self-attention, and masked cross-attention to observed neighbor cells tagged by local coordinates and relative 3D offsets; a learned null token is active only when no neighbors exist, unifying empty-world creation and frontier expansion. We train VoxGen under conditional Flow Matching (Lipman et al., 2023; Liu et al., 2023) across empty, boundary, and partial neighbor masks:

\mathcal{L}_{\text{Gen}}=\mathbb{E}_{\tau,\,z_{0},\,z_{1}}\!\left[\left\|v_{\theta}(z_{\tau},\tau,\mathcal{C})-(z_{1}-z_{0})\right\|_{2}^{2}\right],\qquad z_{\tau}=(1-\tau)\,z_{0}+\tau\,z_{1},

(5)

where z_{0} is standard Gaussian noise, z_{1} is the standardized target latent, \tau\in[0,1] , and \mathcal{C} denotes the observed neighbor context. At inference, each chunk latent is integrated from Gaussian noise via 20 guidance-free Euler steps, denormalized, and decoded through the frozen Voxel VAE. Multi-chunk synthesis proceeds center-to-corner, writing strictly to unoccupied chunks in \mathcal{M} (Appendix A).

### S11 · 3.4 Vox2Pix: single-frame voxel-conditioned rendering

[原文定位](https://arxiv.org/html/2612.37697v1#S3.SS4)

Vox2Pix is a strictly single-frame, voxel-conditioned neural renderer mapping the local 48^{3} voxel crop and camera pose directly to an RGB frame with zero RGB history ( T=1 ). Because observation is stateless and read-only, temporal coherence inherits structurally from \mathcal{M} , visual errors never corrupt dynamics, and closed-asset deployments can alternatively attach a deterministic engine renderer via the same interface. Internally, local voxel embeddings are rasterized via multi-layer depth peeling (Laine et al., 2020) to capture opaque and translucent surfaces (e.g., water) into one screen-aligned conditioning map; a single-frame latent Flow Matching Diffusion Transformer (Peebles and Xie, 2023; Lipman et al., 2023) then refines a noisy image latent over 20 time-shifted Euler steps before a frozen image VAE decodes the 640\times 360 frame. Initialized from a pretrained voxel-conditioned pixel diffusion transformer (Garcin et al., 2026), Vox2Pix is trained with single-frame Flow Matching by adapting its upper layers, voxel embeddings, and adapter (Appendix A).

### S12 · 4 Experiments

[原文定位](https://arxiv.org/html/2612.37697v1#S4)

We evaluate VoxWM end-to-end on long-horizon loop-closure and online editing with off-screen physical evolution (Section 4.1), followed by component benchmarks isolating evolution, spatial generation, and rendering (Section 4.2). All evaluations run in Craftium (Malagón et al., 2025) over held-out seeds using two-sided paired permutation tests (10,000 draws), 95% paired bootstrap CIs, and Holm–Bonferroni correction (Holm, 1979).

### S13 · 4.1 End-to-end persistent world simulation

[原文定位](https://arxiv.org/html/2612.37697v1#S4.SS1)

We test full closed-loop simulation across two held-out protocols running all modules jointly (Appendix B). Track A evaluates long-horizon static loop-closure over 48 30 s trajectories (720 frames at 24 Hz): the observer scans 360^{\circ} , travels \geq 32 blocks away (beyond any 48^{3} window), and returns for a matching scan against coupled 3D-state (PERSIST-S/XL (Garcin et al., 2026)) and video-memory (WorldMem (Xiao et al., 2025), Matrix-Game 2.0 (He et al., 2025), Open-Oasis (Campbell et al., 2024)) baselines. Track B tests online editing and off-screen evolution against PERSIST-S/XL over 48 25 s Y-shaped episodes (32 single-, 16 multi-physics), applying identical edits and dynamic injections to separate chunks before departing beyond 48^{3} and revisiting both.

Table 1: End-to-end evaluation on Track A (48 held-out 30 s loop-closure trajectories) and Track B (48 held-out 25 s editing and off-screen evolution episodes). Rev. LPIPS (S/G/D) reports static Self-, Static-GT-, and Dynamic-GT-revisit LPIPS; full CIs and per-recipe splits appear in Appendix C. ∗Cross-domain zero-shot video baselines. †Aggregate F1/Acc are non-significant ( p_{\text{Holm}}\geq 0.37 ); all other Track B ( p_{\text{Holm}}\leq 0.025 ) and Track A self-revisit ( p_{\text{Holm}}=0.0005 ) endpoints are significant.

(a) Track A: Long-horizon static loop-closure ( N=48 , 30 s)

Model

Self LPIPS \downarrow

Self PSNR / SSIM \uparrow

GT LPIPS / PSNR

Collapse \downarrow

Edge Ratio

FVD \downarrow

Open-Oasis∗

0.8595

7.75 / 0.275

0.8915 / 7.16

6.01%

0.727

2228.1

Matrix-Game 2.0

0.6984

8.83 / 0.374

0.8107 / 6.82

5.18%

1.453

1410.4

WorldMem∗

0.4542

11.56 / 0.642

0.6253 / 10.54

0.00%

0.626

1897.9

PERSIST-XL

0.6764

10.39 / 0.526

0.7213 / 10.27

0.92%

1.195

920.9

PERSIST-S

0.5870

12.92 / 0.618

0.6285 / 13.02

0.21%

1.273

783.3

VoxWM (Ours)

0.1093

29.18 / 0.921

0.3412 / 17.49

0.00%

1.062

577.9

(b) Track B: Online dual-chunk editing and off-screen physical evolution ( N=48 , 25 s)

Model

Place / Dig \uparrow

Edit IoU / Bg \uparrow

Rev. LPIPS (S/G/D) \downarrow

Dyn IoU / Act.

F1 / Acc \uparrow^{\dagger}

FVD \downarrow

PERSIST-S

0.003 / 0.323

0.014 / 0.738

0.656 / 0.652 / 0.650

0.115 / 4.03

0.137 / 0.196

897.5

PERSIST-XL

0.035 / 0.075

0.019 / 0.645

0.695 / 0.696 / 0.698

0.090 / 6.25

0.130 / 0.151

886.8

VoxWM (Ours)

1.000 / 1.000

0.999 / 0.942

0.044 / 0.330 / 0.353

0.395 / 1.09

0.151 / 0.237

465.7

Track A confirms that offloading spatial memory to an unbounded explicit map eliminates forgetting and collapse (Table 1a; Figure 3a): VoxWM beats all five baselines across every perceptual (LPIPS (Zhang et al., 2018), PSNR, SSIM), ground-truth, and stability metric ( p_{\text{Holm}}=0.0005 on self-revisit), cutting self-revisit LPIPS by 76%–81%, halving ground-truth revisit LPIPS, lowering FVD (Unterthiner et al., 2019) by 26% over PERSIST-S with 0.00% collapse, and using one-ninth the single-process VRAM of PERSIST-S/XL (3.80 vs. 33.4–38.1 GB; Appendix E). Conversely, coupled 3D baselines hallucinate returning scenes beyond their local window, video models collapse frequently, and WorldMem avoids blackouts through late-horizon over-smoothing.

On Track B (Table 1b; Figure 3b), VoxWM retains 100% of placed and excavated edits (0.999 edit IoU vs. <0.02 ) with 94.2% background preservation, cuts static self-revisit LPIPS by over 93%, halves FVD, and raises Dynamic IoU by 3.4 \times –4.4 \times with a calibrated activity ratio (1.09 vs. 4.03–6.25; all p_{\text{Holm}}\leq 0.025 ). Aggregate F1 and node accuracy miss significance solely due to slow, stochastic fire (Section 4.2.1): VoxWM evolves reliably off-screen in 94.4% of the 36 fluid and solidification episodes while PERSIST stalls near zero, whereas on fire scenes PERSIST erodes static trees into air upon revisit, coincidentally matching burned-tree sites and inflating its node accuracy.

Figure 3: Qualitative end-to-end comparisons. (a) Track A long-horizon loop-closure comparing initial and return views after a 30 s excursion. (b) Track B dual-chunk editing and off-screen evolution: VoxWM preserves the built landmark (Static Revisit, S) and autonomously evolves water and lava (D) with drift-free views, whereas PERSIST-S/XL suffer severe hallucination and erase both edits.

### S14 · 4.2 Component-level evaluations

[原文定位](https://arxiv.org/html/2612.37697v1#S4.SS2)

We isolate each neural module to connect decoupled design choices to the end-to-end gains above and establish the representational boundaries of the shared Voxel VAE.

### S15 · 4.2.1 Autonomous physical evolution (VoxEvolve)

[原文定位](https://arxiv.org/html/2612.37697v1#S4.SS2.SSS1)

We evaluate autonomous evolution on 400 held-out core chains (balanced across water, lava, fire, and solidification) and 100 long-horizon chains against PERSIST-S/XL (Garcin et al., 2026) under cold-start (zero history) and warm-start (48-step history) regimes up to 190 steps, alongside Typed Native-Conditioned Evolution Consistency (Typed NCEC), which re-injects predicted states into the simulator for 48 steps to measure physical plausibility independent of exact timing (Appendix B).

Table 2: Autonomous physical evolution (VoxEvolve) at h=48 over 400 chains, Typed NCEC over 200 anchors, and Frozen VAE round-trip references (full multi-horizon h\in\{24,48,96,190\} and per-category tables in Appendix C). ∗Ungated decoding adds \sim 3.4% static flicker.

Regime / Method

Cum. F1 \uparrow

Node Acc \uparrow

Dyn IoU \uparrow

Static Pres \uparrow

Typed NCEC \uparrow

Cold start ( t_{0}=0 )

PERSIST-S

0.0161

0.0275

0.5323

0.9773

0.1187

PERSIST-XL

0.0238

0.0331

0.5153

0.9647

0.1250

VoxEvolve (Ours)

0.2291

0.4825

0.8558

0.9988

0.4886

Warm start (48-step history)

PERSIST-S

0.0270

0.0283

0.5387

0.9805

0.1335

PERSIST-XL

0.0313

0.0320

0.5137

0.9674

0.1766

VoxEvolve (Ours)

0.1806

0.5335

0.8230

0.9983

0.4874

Frozen Voxel VAE (Cold / Warm)

0.008 / 0.013∗

0.936 / 0.907

0.709 / 0.719

0.967 / 0.967

—

Decoupling dynamics yields 31/32 Holm-significant wins over PERSIST-S/XL ( p_{\text{Holm}}\leq 0.0032 ; sole exception: 24-step cold-start node accuracy where few chains have changed) and 10/10 Typed NCEC wins (Table 2; Figure 4). At 48 steps, VoxEvolve boosts cumulative F1 by 6 \times –14 \times , node accuracy over tenfold, and Typed NCEC threefold to fourfold while sustaining 99.7%–99.9% static preservation through 190 steps. Diagnostics clarify both mechanism and limits: frozen Voxel VAE round-trip achieves 96.6% accuracy yet adds \sim 3.4% ungated per-frame flicker—making dual gating essential—and reveals a tighter codec bottleneck on sparse fire (DynIoU \sim 0.46 vs. 0.68–0.93 on fluids/solidification), while counterfactual static-error injection confirms residuals remain a bounded additive offset ( \sim 75% of total divergence) without runaway cascades (Appendix C).

Figure 4: Qualitative 3D autonomous physical evolution (VoxEvolve) over 96 steps (4 s at 24 Hz) across water flow, lava spread, and water–lava solidification (zoom inset). From identical initial states ( t_{0} ), VoxEvolve propagates coherent fluid fronts and contact solidification while keeping surrounding terrain intact, whereas PERSIST-XL stalls or erodes static structure.

### S16 · 4.2.2 Spatial world expansion (VoxGen)

[原文定位](https://arxiv.org/html/2612.37697v1#S4.SS2.SSS2)

We evaluate 3D world completion and synthesis on 3,000 held-out 48^{3} worlds against Dream-Cubed (Merino et al., 2026) and PERSIST-S/XL (Garcin et al., 2026) across frontier expansion (Face-9), partial completion (Random-5, Random-15), and unconditional synthesis (Full-27), reporting 3D-FID (Heusel et al., 2017), 3D-MAUVE (Pillutla et al., 2021), and Seam-Gap with a Frozen VAE reference (Table 3; 3D-KID (Bińkowski et al., 2018) and RBF-MMD2 in Appendix C).

Table 3: Spatial world completion and synthesis (VoxGen) across 3,000 held-out 48^{3} worlds. Seam reports occupancy Seam-Gap; bold marks the best generative model and Frozen VAE gives the codec reference (full CIs, node Seam-Gap, 3D-KID, and RBF-MMD2 in Appendix C).

Face-9 ( 1{,}200 )

Rand-5 ( 400 )

Rand-15 ( 400 )

Full-27 ( 1{,}000 )

Method

FID \downarrow / MAUVE \uparrow

Seam \downarrow

FID \downarrow / MAUVE \uparrow

Seam \downarrow

FID \downarrow / MAUVE \uparrow

Seam \downarrow

FID \downarrow / MAUVE \uparrow

Seam \downarrow

PERSIST-S

100.99 / 0.106

0.886

121.84 / 0.168

0.704

115.58 / 0.017

1.087

28.59 / 0.060

0.675

PERSIST-XL

90.63 / 0.158

1.191

116.53 / 0.227

0.945

110.56 / 0.022

1.581

27.84 / 0.065

0.247

Dream-Cubed

59.84 / 0.123

0.346

91.57 / 0.176

0.299

68.83 / 0.031

0.778

38.84 / 0.020

0.336

VoxGen (Ours)

10.90 / 0.801

0.566

5.82 / 0.988

0.494

8.65 / 0.902

0.598

20.31 / 0.117

0.777

Frozen VAE (Ref.)

2.43 / 0.980

0.483

4.13 / 0.994

0.405

3.10 / 0.979

0.449

1.94 / 0.973

0.475

Native neighbor-conditioned completion wins all 12 pairwise comparisons on 3D-FID, 3D-KID, and RBF-MMD2 ( p_{\text{Holm}}=0.009 ), cutting Face-9 3D-FID by 5 \times –9 \times (Figure 5). PERSIST struggles with explicit 3D inpainting, while Dream-Cubed suffers from cross-domain shift, fair omission of biome labels, and independent masking that collapses occupancy away from boundaries (61.8% \to 40.4%, 150 floating fragments vs. 5 for VoxGen; Appendix C). Cross-chunk Seam-Gap verifies that neighbor conditioning cuts discontinuities well below PERSIST toward the frozen VAE floor, whereas baselines occasionally score lower raw Seam-Gap on Full-27 via non-chunked inference or air-heavy outputs rather than higher realism.

Figure 5: Qualitative 3D spatial completion (VoxGen) on Face-9 frontier expansion (3D view and vertical cross-section across the red chunk seam) and Random-15 partial completion. VoxGen synthesizes continuous, well-anchored terrain across chunk boundaries, whereas Dream-Cubed leaves disconnected floating fragments (red dashed circles) and PERSIST-XL collapses.

### S17 · 4.2.3 Stateless single-frame rendering (Vox2Pix)

[原文定位](https://arxiv.org/html/2612.37697v1#S4.SS2.SSS3)

We compare stateless rendering against PERSIST’s autoregressive pixel renderer (Garcin et al., 2026) on identical ground-truth voxels and poses across 500 static scenes (2,500 surface, cave, and underwater views) and 80 continuous 96-frame clips (4 s at 24 Hz) covering static hold, rotation, and translation (Table 4; Appendices C and D).

Table 4: Stateless rendering (Vox2Pix) vs. PERSIST’s autoregressive pixel renderer on identical ground-truth voxels and poses (full CIs and stratified breakdowns in Appendix C). {}^{*}p_{\text{Holm}}\leq 0.0006 . †Overall 3D-Reproj ( N=62 ): 0.0463 vs. 0.0414 ( p_{\text{Holm}}=0.125 ; GT floor 0.0088). ‡Static Self-Drift at t_{95} (GT floor 0.0123).

(a) Static multi-view (500 scenes \times 5 views)

Model

LPIPS \downarrow

PSNR / SSIM \uparrow

Surface / UW LPIPS \downarrow

Cave LPIPS \downarrow

FID \downarrow

PERSIST

0.4238

17.48 / 0.669

0.372 / 0.422

0.528

148.53

Vox2Pix (Ours)

0.4127∗

18.45 / 0.610

0.354 / 0.344

0.553

56.37

(b) Continuous 96-frame video (80 scenes \times 4 s at 24 Hz)

Model

LPIPS / \Delta LPIPS \downarrow

PSNR / SSIM \uparrow

3D-Reproj ( \Delta 1/\Delta 4/\Delta 12 ) \downarrow^{\dagger}

Static Drift \downarrow^{\ddagger}

FVD \downarrow

PERSIST

0.477 / + 0.074

16.68 / 0.610

0.026 / 0.041 / 0.057

0.228

504.4

Vox2Pix (Ours)

0.391 / + 0.013∗

18.60 / 0.573

0.038 / 0.047 / 0.054

0.000

458.9

Removing recurrence eliminates drift while improving overall quality: Vox2Pix cuts static FID by 62.0% and improves LPIPS ( p_{\text{Holm}}=0.0006 ) and PSNR (strongest on surface/underwater); on 96-frame clips, it lowers LPIPS by 18.0%, cuts \Delta LPIPS by 81.9% ( p_{\text{Holm}}=4\times 10^{-5} ), improves FVD, and enforces exact zero static self-drift, whereas PERSIST drifts steadily and hallucinates HUD overlays. Overall 3D reprojection consistency ( N=62 ) shows no significant gap ( p_{\text{Holm}}=0.125 ) due to a lag crossover—PERSIST smooths adjacent frames ( \Delta=1,4 ) while Vox2Pix overtakes at \Delta=12 as autoregressive drift accumulates—and lacking frame-to-frame context leaves Vox2Pix weaker in confined caves and translation FVD (Section 5).

### S18 · Why neural rendering alongside explicit 3D state.

[原文定位](https://arxiv.org/html/2612.37697v1#S5.SS0.SSS0.Px1)

Because observation is a read-only interface over \mathcal{M} , closed-asset applications can directly swap Vox2Pix for a deterministic graphics engine without altering memory, generation, or dynamics. Fundamentally, however, VoxWM targets a general world-model architecture rather than a game-engine shell: scaling toward open-vocabulary categories, real-world 3D scans, or continuous volumetric features breaks predefined texture atlases, making compact structural persistence and learned appearance synthesis inherently complementary.

### S19 · Rendering trade-offs and hybrid synthesis.

[原文定位](https://arxiv.org/html/2612.37697v1#S5.SS0.SSS0.Px2)

Autoregressive video renderers smooth adjacent frames at the cost of unbounded temporal drift, whereas stateless single-frame decoding eliminates long-horizon drift at the cost of short-range jitter (most visible in caves and translation) and multi-step latency. Grounding a bounded short-horizon visual context in projected 3D features with few-step flow distillation offers a direct path toward drift-free, smooth, real-time rendering.

### S20 · Locality and stochastic-physics boundaries.

[原文定位](https://arxiv.org/html/2612.37697v1#S5.SS0.SSS0.Px3)

Two boundaries remain in dynamics. First, VoxEvolve advances only the active 27-chunk ( 48^{3} ) neighborhood around the observer (including off-screen space); departing chunks freeze losslessly in \mathcal{M} and resume upon re-entry rather than evolving asynchronously at arbitrary distances. Second, slow, sparse, stochastic processes such as fire remain harder than fluids: diverse transitional states and nondeterministic ignition leave individual transitions underrepresented in training data, causing deterministic dynamics with conservative gating to under-trigger. Scaling data diversity with probabilistic dynamics, higher-capacity rare-state representations, and event-driven scheduling provides a clear path forward.

### S21 · Scaling beyond controlled voxel sandboxes.

[原文定位](https://arxiv.org/html/2612.37697v1#S5.SS0.SSS0.Px4)

Our voxel sandbox provides exact 3D ground truth for rigorous evaluation of persistence, editing, and evolution rather than capturing full physical reality. Extending decoupled external state and self-evolution to photorealistic, continuous, multi-agent, and rigid-body domains via hierarchical or open-vocabulary 3D representations remains future work.

### S22 · 6 Conclusion

[原文定位](https://arxiv.org/html/2612.37697v1#S6)

We introduced VoxWM, a decoupled world-model paradigm centered on an unbounded, explicit Global Voxel Map serving as the sole state interface across modules and across time. Separating exact external storage and deterministic interaction from specialized neural operators for spatial expansion (VoxGen), autonomous off-screen physical evolution (VoxEvolve), and stateless single-frame rendering (Vox2Pix) avoids the forgetting, edit erasure, and autoregressive drift of coupled rollouts. End-to-end and component benchmarks demonstrate decisive gains in loop-closure consistency, edit retention, autonomous evolution, spatial completion, and zero-drift rendering at a fraction of coupled-baseline memory, offering a promising path toward persistent, self-evolving world models.

### S23 · References

[原文定位](https://arxiv.org/html/2612.37697v1#bib)

Alonso et al. (2024)

E. Alonso, A. Jelley, V. Micheli, A. Kanervisto, A. Storkey, T. Pearce, and F. Fleuret

Diffusion for world modeling: visual details matter in atari.

In Advances in Neural Information Processing Systems (NeurIPS),

Cited by: §2.1.

Bińkowski et al. (2018)

M. Bińkowski, D. J. Sutherland, M. Arbel, and A. Gretton

Demystifying MMD GANs.

In International Conference on Learning Representations (ICLR),

Cited by: §B.3,

§4.2.2.

Bruce et al. (2024)

J. Bruce, M. Dennis, A. Edwards, J. Parker-Holder, Y. Shi, E. Hughes, M. Lai, A. Mavalankar, R. Steigerwald, C. Apps, Y. Aytar, S. Bechtle, F. Behbahani, S. Chan, N. Heess, L. Gonzalez, S. Osindero, S. Ozair, S. Reed, J. Zhang, K. Zolna, J. Clune, N. de Freitas, S. Singh, and T. Rocktäschel

Genie: generative interactive environments.

In Proceedings of the International Conference on Machine Learning (ICML),

Cited by: §2.1.

Campbell et al. (2024)

S. Campbell, J. H. Quevedo, Q. McIntyre, X. Chen, Decart, and Etched

Oasis: a universe in a transformer.

Note: Technical Report, Decart & Etched

Cited by: §1,

§2.1,

§4.1.

Chen et al. (2024)

B. Chen, D. Martí Monsó, Y. Du, M. Simchowitz, R. Tedrake, and V. Sitzmann

Diffusion forcing: next-token prediction meets full-sequence diffusion.

In Advances in Neural Information Processing Systems (NeurIPS),

Cited by: §2.1.

Chen et al. (2026)

Y. Chen, G. Lin, and C. Zhang

Code world model: coding agent as world brain.

arXiv preprint arXiv:2608.25927.

Cited by: §1,

§2.3.

Dainese et al. (2024)

N. Dainese, M. Merler, M. Alakuijala, and P. Marttinen

Generating code world models with large language models guided by Monte Carlo tree search.

In Advances in Neural Information Processing Systems (NeurIPS),

Note: arXiv:2405.15383

Cited by: §2.3.

Garcin et al. (2026)

S. Garcin, T. Walker, S. McDonagh, T. Pearce, H. Bilen, T. He, K. Wang, and J. Bian

Beyond pixel histories: world models with persistent 3d state.

In Proceedings of the International Conference on Machine Learning (ICML),

Note: arXiv:2603.03482

Cited by: §1,

§2.2,

§3.4,

§4.1,

§4.2.1,

§4.2.2,

§4.2.3.

Google DeepMind (2025)

Google DeepMind

Genie 3: a new frontier for world models.

Note: Google DeepMind Technical Blog

Cited by: §2.1.

Guo et al. (2025)

J. Guo, Y. Ye, T. He, H. Wu, Y. Jiang, T. Pearce, and J. Bian

MineWorld: a real-time and open-source interactive world model on minecraft.

arXiv preprint arXiv:2504.08388.

Cited by: §2.1.

Ha and Schmidhuber (2018)

D. Ha and J. Schmidhuber

Recurrent world models facilitate policy evolution.

In Advances in Neural Information Processing Systems (NeurIPS),

Note: See also arXiv:1803.10122 (World Models)

Cited by: §2.1.

Hafner et al. (2025)

D. Hafner, J. Pasukonis, J. Ba, and T. Lillicrap

Mastering diverse control tasks through world models.

Nature.

Cited by: §2.1.

He et al. (2025)

X. He, C. Peng, Z. Liu, B. Wang, Y. Zhang, Q. Cui, F. Kang, B. Jiang, M. An, Y. Ren, B. Xu, H. Guo, K. Gong, S. Wu, W. Li, X. Song, Y. Liu, Y. Li, and Y. Zhou

Matrix-game 2.0: an open-source, real-time, and streaming interactive world model.

arXiv preprint arXiv:2508.13009.

Cited by: §1,

§2.1,

§4.1.

Heusel et al. (2017)

M. Heusel, H. Ramsauer, T. Unterthiner, B. Nessler, and S. Hochreiter

GANs trained by a two time-scale update rule converge to a local Nash equilibrium.

In Advances in Neural Information Processing Systems (NeurIPS),

Cited by: §B.3,

§4.2.2.

Holm (1979)

S. Holm

A simple sequentially rejective multiple test procedure.

Scandinavian Journal of Statistics 6 (2), pp. 65–70.

Cited by: §B.5,

§4.

Kingma and Welling (2014)

D. P. Kingma and M. Welling

Auto-encoding variational bayes.

In International Conference on Learning Representations (ICLR),

Cited by: §3.1.

Laine et al. (2020)

S. Laine, J. Hellsten, T. Karras, Y. Seol, J. Lehtinen, and T. Aila

Modular primitives for high-performance differentiable rendering.

ACM Transactions on Graphics (SIGGRAPH Asia) 39 (6).

Cited by: §3.4.

Lipman et al. (2023)

Y. Lipman, R. T. Q. Chen, H. Ben-Hamu, M. Nickel, and M. Le

Flow matching for generative modeling.

In International Conference on Learning Representations (ICLR),

Cited by: §3.3,

§3.4.

Liu et al. (2023)

X. Liu, C. Gong, and Q. Liu

Flow straight and fast: learning to generate and transfer data with rectified flow.

In International Conference on Learning Representations (ICLR),

Cited by: §3.3.

Malagón et al. (2025)

M. Malagón, J. Ceberio, and J. A. Lozano

Craftium: bridging flexibility and efficiency for rich 3d single- and multi-agent environments.

In Proceedings of the International Conference on Machine Learning (ICML),

Note: arXiv:2407.03969

Cited by: §4.

Merino et al. (2026)

T. Merino, S. Earle, R. Iwai, J. Togelius, and E. Cetin

Dream-cubed: controllable generative modeling in minecraft by training on billions of cubes.

In Advances in Neural Information Processing Systems (NeurIPS),

Note: Spotlight; arXiv:2604.22847

Cited by: §2.2,

§4.2.2.

Parker-Holder et al. (2024)

J. Parker-Holder, P. Ball, J. Bruce, V. Dasagi, K. Holsheimer, C. Kaplanis, A. Moufarek, G. Scully, J. Shar, J. Shi, S. Spencer, J. Yung, M. Dennis, S. Kenjeyev, S. Long, V. Mnih, H. Chan, S. Fruchter, and T. Rocktäschel

Genie 2: a large-scale foundation world model.

Note: Google DeepMind Technical Report

Cited by: §2.1.

Peebles and Xie (2023)

W. Peebles and S. Xie

Scalable diffusion models with transformers.

In Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV),

Cited by: §3.3,

§3.4.

Pfaff et al. (2021)

T. Pfaff, M. Fortunato, A. Sanchez-Gonzalez, and P. W. Battaglia

Learning mesh-based simulation with graph networks.

In International Conference on Learning Representations (ICLR),

Cited by: §2.3.

Pillutla et al. (2021)

K. Pillutla, S. Swayamdipta, R. Zellers, J. Thickstun, S. Welleck, Y. Choi, and Z. Harchaoui

MAUVE: measuring the gap between neural text and human text.

In Advances in Neural Information Processing Systems (NeurIPS),

Cited by: §B.3,

§4.2.2.

Ren et al. (2024)

X. Ren, J. Huang, X. Zeng, K. Museth, S. Fidler, and F. Williams

XCube: large-scale 3d generative modeling using sparse voxel hierarchies.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §2.2.

Ren et al. (2025)

X. Ren, T. Shen, J. Huang, H. Ling, Y. Lu, M. Nimier-David, T. Müller, A. Keller, S. Fidler, and J. Gao

GEN3C: 3d-informed world-consistent video generation with precise camera control.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §2.2.

Sanchez-Gonzalez et al. (2020)

A. Sanchez-Gonzalez, J. Godwin, T. Pfaff, R. Ying, J. Leskovec, and P. W. Battaglia

Learning to simulate complex physics with graph networks.

In Proceedings of the International Conference on Machine Learning (ICML),

Cited by: §2.3.

Tang et al. (2024)

H. Tang, D. Key, and K. Ellis

WorldCoder, a model-based LLM agent: building world models by writing code and interacting with the environment.

In Advances in Neural Information Processing Systems (NeurIPS),

Note: arXiv:2402.12275

Cited by: §1,

§2.3.

Unterthiner et al. (2019)

T. Unterthiner, S. van Steenkiste, K. Kurach, R. Marinier, M. Michalski, and S. Gelly

Towards accurate generative models of video: a new metric.

arXiv preprint arXiv:1812.01717.

Cited by: §4.1.

Valevski et al. (2025)

D. Valevski, Y. Leviathan, M. Arar, and S. Fruchter

Diffusion models are real-time game engines.

In International Conference on Learning Representations (ICLR),

Note: arXiv:2408.14837

Cited by: §2.1.

Wu et al. (2024)

Z. Wu, Y. Li, H. Yan, T. Shang, W. Sun, S. Wang, R. Cui, W. Liu, H. Sato, H. Li, and P. Ji

BlockFusion: expandable 3d scene generation using latent tri-plane extrapolation.

ACM Transactions on Graphics (SIGGRAPH).

Cited by: §2.2.

Xiao et al. (2025)

Z. Xiao, Y. Lan, Y. Zhou, W. Ouyang, S. Yang, Y. Zeng, and X. Pan

WorldMem: long-term consistent world simulation with memory.

In Advances in Neural Information Processing Systems (NeurIPS),

Note: arXiv:2504.12369

Cited by: §1,

§2.1,

§4.1.

Yu et al. (2025)

H. Yu, H. Duan, C. Herrmann, W. T. Freeman, and J. Wu

WonderWorld: interactive 3d scene generation from a single image.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §2.2.

Zhang et al. (2018)

R. Zhang, P. Isola, A. A. Efros, E. Shechtman, and O. Wang

The unreasonable effectiveness of deep features as a perceptual metric.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: §4.1.

### S24 · A.1 Module architectures and training configurations

[原文定位](https://arxiv.org/html/2612.37697v1#A1.SS1)

Table 5 summarizes the parameter counts, tensor layouts, neural backbones, and training and inference configurations of all four learned modules in VoxWM. All modules interface exclusively through the discrete K=1{,}670 chunk vocabulary stored in the Global Voxel Map \mathcal{M} ; no continuous latent state persists across simulation steps or passes directly between modules.

Table 5: Neural architecture, training, and inference summary across all four VoxWM modules.

Module

Params

Input / Latent Layout

Core Backbone

Training & Inference Setup

Voxel VAE (frozen)

23.58M (12.65M enc / 10.93M dec)

16^{3} ( K=1{,}670 ) \leftrightarrow \mathbb{R}^{16\times 4\times 4\times 4}

32D emb + 3D ResNet (96/192/192, 2 GN(32)–SiLU ResBlocks/scale, stride-2 down / nearest up)

Eq. (1) masked loss ( \beta=10^{-6} ); 480k chunk-frames/epoch; AdamW 10^{-4} , clip 1.0, bf16; deterministic \mu and \arg\max at inference.

VoxGen

30.08M

Standardized z\in\mathbb{R}^{64\times 16} ; \leq 26 relative nbrs

8-layer adaLN-Zero Flow DiT ( D=384 , 8H, FFN 1536, factorized 3D + offset pos. emb., null token)

Normalization stats over 2.16M chunks ( \epsilon=10^{-6} ); masks: 20% empty, 60% face, 20% partial; 20-step Euler ( t:0\to 1 , no CFG); write-once commit.

VoxEvolve

22.60M (18.93M spatial / 3.24M temp.)

Raw z\in\mathbb{R}^{64\times 16} ; W=48 \Delta z ; 6 face nbrs; clocks \leq 238

4-layer per-cell Temporal Transf. ( d=256 , 8H) + Clock MLP ( 96\to 384 ) + 8 SpatialLayers ( D=384 , 8H, 6-dir cross-attn)

15,948 train / 1,934 val / 2,052 test 240-step chains; static FT ( 2\times 10^{-4} ) + 15% full / 15% prefix hist.-dropout FT ( 10^{-5} / head 5\times 10^{-5} ); dual gate (0.5,0.8) .

Vox2Pix ( T=1 )

460.04M (157.82M tuned) + frozen ViT-VAE

Foot-anchored 48^{3} + 10D cam \to 640\times 360 RGB

1{,}670\times 32 emb + 32\to 32 adapter (air anchored) + 192-layer depth peel ( 36\times 64 ) + 12-blk PixelDiT ( D=1024 , 16H, 2D RoPE)

Init from pretrained PERSIST PixelDiT/ViT-VAE; freeze bottom 8 blocks; 80,055 single-frame pairs, 5k steps, eff. bs 64, AdamW lr 3\times 10^{-5} / 10^{-3} ; 20 time-shifted Euler steps ( t(u)=3u/(1+2u) ), zero RGB history.

To support smooth operation from zero-history initialization through sustained multi-second dynamics without changing model architecture, VoxEvolve uses the exact same 22.60M spatiotemporal Transformer backbone trained in two complementary stages: a full-history checkpoint trained across 15,948 240-step dynamic and static chains with static-preservation fine-tuning, and a history-dropout-adapted checkpoint fine-tuned from it with random full (15%) and prefix (15%) history masking. At inference, active chunks with partial temporal history ( L_{\mathbf{c}}<48 ) use the history-dropout-adapted weights while chunks with full 48-step history use the full-history weights, executed in at most two parallel batched passes under identical dual-gate thresholds (\tau_{c},\tau_{v})=(0.5,0.8) .

### S25 · A.2 Single-step 24 Hz execution and coordinate conventions

[原文定位](https://arxiv.org/html/2612.37697v1#A1.SS2)

All volumetric tensors follow East–North–Up (ENU) axis ordering. A chunk at integer coordinate (c_{e},c_{n},c_{u})\in\mathbb{Z}^{3} covers world voxels starting at (16c_{e}-8,\,16c_{n}-8,\,16c_{u}+z_{0}-8) . Camera yaw \psi increases counterclockwise from North toward West, pitch \phi is positive upward, and the observer’s discrete anchor is \text{foot}=\lfloor p^{\text{player}}+0.5\rfloor . For Vox2Pix, the 10D camera conditioning vector encodes the normalized raster eye e=(p^{\text{cam}}-\text{foot}+[0.5,0.5,0.5])/48 , orthonormal camera basis rows \text{right}=[\cos\psi,\sin\psi,0] , \text{forward}=[-\sin\psi\cos\phi,\cos\psi\cos\phi,\sin\phi] , \text{down}=\text{forward}\times\text{right} , rotation R=[\text{right};\text{down};\text{forward}] , translation -Re , and horizontal field of view \text{fov}_{x}=2\arctan(\frac{16}{9}\tan 36^{\circ})\approx 1.824\,\text{rad} .

Each 24 Hz simulation step updates (\mathcal{M}_{t},p_{t}) through four sequential stages:

1.

External interaction: apply any user command—locomotion with solid-voxel collision, camera motion, block placement or excavation, or physical source injection—deterministically to (\mathcal{M}_{t},p_{t}) .

2.

Spatial coverage (VoxGen): if \mathcal{M}_{t} is empty, synthesize the initial 3^{3} neighborhood around (0,0,0) ; otherwise, synthesize any missing chunks intersecting the active 48^{3} region around \text{foot}_{t} in center–face–edge–corner order and commit discrete tokens strictly to unoccupied coordinates.

3.

Autonomous evolution (VoxEvolve): snapshot the 27 active chunks \mathcal{N}(\mathbf{c}_{t}) and their six face neighbors from \mathcal{M}_{t} , update per-chunk sliding latent-difference buffers ( W=48 ) and clamped elapsed-change clocks ( \leq 238 steps) directly from committed discrete states, predict latent increments and chunk gates g_{\mathbf{c}} in parallel, decode only chunks satisfying g_{\mathbf{c}}>0.5 , and overwrite voxels satisfying confidence >0.8 and token change.

4.

Single-frame observation (Vox2Pix): read the local 48^{3} voxel crop around \text{foot}_{t} and the 10D camera pose read-only, synthesizing a 640\times 360 RGB frame with zero RGB history (or optionally routing the same read-only crop to a deterministic graphics backend in closed-asset settings).

### S26 · B.1 End-to-end closed-loop protocols (Track A and Track B)

[原文定位](https://arxiv.org/html/2612.37697v1#A2.SS1)

Track A evaluates long-horizon static loop-closure across 48 held-out 30 s convex-quadrilateral trajectories (720 frames at 24 Hz). Starting from an initial 360^{\circ} scan, the observer travels outward so that \max(|x|,|y|)\geq 34 blocks ( d_{\max}\in[38,44] , clearing any local 48^{3} active window), completes reversed turns totaling 1{,}800^{\circ} , and returns within \leq 0.4 blocks for a matching 360^{\circ} scan. Video baselines run at their native frame rates (WorldMem: 10 Hz, 300 frames; Open-Oasis: 20 Hz, 600 frames; Matrix-Game 2.0: 25 Hz, 750 frames). Action-only models (Open-Oasis, Matrix-Game 2.0) receive optimal circular yaw alignment on the return scan (with the same shift applied to ground-truth revisit), whereas pose-conditioned models use zero shift. VoxWM is paired with ground truth rendered under Vox2Pix lighting and external baselines with ground truth rendered under PERSIST lighting on identical seeds, voxels, and cameras. All collapsed trajectories are retained in scoring: a frame is flagged as collapsed if its RGB standard deviation is \leq 2 or at least 95% of pixels have all three channels <10 (out of 255), and edge-energy ratio divides the mean squared 3\times 3 Sobel gradient energy of the final 5 s by the initial frame. Open-Oasis and WorldMem operate zero-shot across domains.

Track B evaluates online structural editing and off-screen physical evolution across 48 held-out 25 s episodes (600 frames at 24 Hz), partitioned into 32 single-physics episodes (8 each of water, lava, fire, and solidification) and 16 multi-physics composite episodes (4 each across four multi-physics combinations). Along each Y-shaped layout ( 45^{\circ} – 90^{\circ} arm angle), a procedural placement-and-excavation edit is written once to the static chunk at frame 20, and a differential dynamic edit (applying only the exact 48-step pre-evolved voxel delta while preserving each model’s own untouched state) is applied to the dynamic chunk around frames 61–65. The observer turns away for off-screen evolution, departs 28–36 blocks outside any 48^{3} active window, and returns to inspect both chunks (static revisit window frames 531–551, dynamic revisit RGB window frames 584–599, terminal 3D voxel evaluation at frame 599). Pooled FVD is computed over 37 disjoint 16-frame clips spanning frames 0–591. Dynamic activity ratio compares each model’s newly formed dynamic voxels relative to the post-injection anchor against the ground-truth count.

### S27 · B.2 Autonomous physical evolution metrics (VoxEvolve)

[原文定位](https://arxiv.org/html/2612.37697v1#A2.SS2)

All 3D voxel comparisons map predictions into a shared 428-category canonical block-identity space (ignoring fine-grained attributes such as fluid depth or fire age) across horizons h\in\{24,48,96,190\} from t_{0}\in\{0,48\} . Defining cumulative change sets \Delta^{\text{GT}}=\{v:V_{t_{0}+h}^{\text{GT}}(v)\neq V_{t_{0}}^{\text{GT}}(v)\} and \hat{\Delta}=\{v:\hat{V}_{t_{0}+h}(v)\neq V_{t_{0}}^{\text{GT}}(v)\} : Cum. Change F1 is the F1 overlap between \hat{\Delta} and \Delta^{\text{GT}} ( 1.0 if both are empty); Changed-Node Acc is exact class accuracy over \Delta^{\text{GT}} (omitted when \Delta^{\text{GT}}=\emptyset ); Dynamic IoU is 3D IoU over the category’s active dynamic material classes at t_{0}+h (water, lava, fire, or solidification stone/cobblestone/obsidian products); and Static Pres is exact match over the full-window static mask \mathcal{S}=\{v:V_{\tau}^{\text{GT}}(v)=V_{t_{0}}^{\text{GT}}(v)\;\forall\tau\in[t_{0},t_{0}+h]\} .

For Typed NCEC ( \text{Typed NCEC-F1}@r=1 ), at anchors t\in\{t_{0}+48,t_{0}+96\} across the 100 long-horizon chains (200 chain–anchors per regime), predicted states \hat{V}_{t} (with each model’s native voxel tokens) are enclosed in a 1-voxel boundary shell and advanced 48 steps in the fixed-24 Hz simulator to produce S_{48}(\hat{V}_{t}) . Within the causally isolated center 16^{3} chunk, predicted changes A and simulator changes B match whenever target block identities agree within L_{\infty} radius r=1 voxel ( 1.0 if both empty). All formal NCEC runs use a single native rollout ( K=1 ) per anchor; paired permutation tests over the 200 chain–anchors reflect anchor-level pairing across the 100 chains. For the Static-Cascade Counterfactual across the 300 deterministic fluid and solidification chain–anchors, we retain ground-truth fluid voxels and flow states, overwrite remaining non-fluid coordinates with VoxEvolve’s predicted tokens, advance 48 native steps, and compare against S_{48}(V_{t}^{\text{GT}}) and S_{48}(\hat{V}_{t}) .

### S28 · B.3 Spatial world expansion metrics (VoxGen)

[原文定位](https://arxiv.org/html/2612.37697v1#A2.SS3)

All outputs map into the same 428-category block-identity space. A frozen neutral 3D-CNN feature extractor maps 48^{3} windows to chunk-aligned features [B,256,3,3,3] and pools strictly over generated chunks M to compute 3D-FID (Heusel et al., 2017), unbiased cubic-kernel 3D-KID (Bińkowski et al., 2018), multi-scale RBF-MMD2 (bandwidths [0.5,1.0,2.0]\times reference median distance), and 3D-MAUVE (Pillutla et al., 2021) in float64. Validation checks confirm strong multi-task classification accuracy (77.9% biome, 98.3% stratum, 99.3% corruption, 97.1% seam splice) and full-rank 256D representations, while noting non-strict monotonicity on partial synthetic perturbation sweeps; distributional metrics are therefore interpreted jointly with cross-chunk continuity and geometric diagnostics. Cross-chunk continuity evaluates active chunk interfaces \mathcal{B}(M) (excluding air–air pairs) relative to adjacent interior parallel slices \mathcal{I}(M) for occupancy ( \tau=\text{occ} ) and block identity ( \tau=\text{node} ):

\mathrm{Seam\text{-}Gap}_{\tau}=\frac{\frac{1}{N}\sum_{i=1}^{N}\left|\Delta_{i}^{\tau}(\mathcal{B}(M_{i}))-\Delta_{i}^{\tau}(\mathcal{I}(M_{i}))\right|}{\bar{\Delta}_{\text{inner,GT}}^{\tau}},\qquad\tau\in\{\text{occ},\text{node}\}.

(6)

Dream-Cubed is evaluated with overlapping tiled windows without ground-truth biome labels; PERSIST baselines synthesize first-frame visual conditioning from visible voxels and constrain known-region latents over 20 steps.

### S29 · B.4 Single-frame rendering metrics (Vox2Pix)

[原文定位](https://arxiv.org/html/2612.37697v1#A2.SS4)

Part 1 evaluates 500 held-out scenes (300 surface, 150 cave, 50 underwater) across 5 views each (2,500 views); Part 2 evaluates 80 continuous 96-frame clips (4 s at 24 Hz; 20 each of static hold, smooth yaw, yaw+pitch, and subvoxel translation; 48 surface, 24 cave, 8 underwater). Both renderers receive identical ground-truth 48^{3} voxels and camera poses with zero RGB inputs, and full 640\times 360 frames are scored verbatim (retaining PERSIST’s self-generated HUD overlays). \Delta LPIPS equals mean LPIPS over the last 24 frames minus the first 24 frames, and Static Self-Drift tracks LPIPS relative to frame 0 across the 20 static-hold clips. For 3D-Reproj-Cons, rays traced against exact solid non-liquid geometry at depth [0.5,20.0] blocks project 3D surface hits across lags \Delta\in\{1,4,12\} ; mutually visible pixels with hit discrepancy <0.15 blocks are scored by RGB L_{1} error in [0,1] (62/80 clips have complete three-lag solid co-visibility, with pre-evaluation calibration verifying \text{GT}<\text{1\,px shift}<\text{color jitter} at all lags).

### S30 · B.5 Statistical testing

[原文定位](https://arxiv.org/html/2612.37697v1#A2.SS5)

Unless noted otherwise, independent statistical units are held-out worlds or episodes. We report 95% paired bootstrap confidence intervals (10,000 resamples) and two-sided paired permutation tests with Holm–Bonferroni correction (Holm, 1979) within primary metric families (using 10,000 draws in end-to-end, VoxEvolve, and VoxGen benchmarks, and 100,000 draws or exact enumeration for N\leq 20 in Vox2Pix).

### S31 · Appendix C Complete quantitative tables and diagnostic breakdowns

[原文定位](https://arxiv.org/html/2612.37697v1#A3)

This appendix provides complete statistical tables, 95% paired bootstrap confidence intervals, Holm–Bonferroni-corrected significance tests, and stratified breakdowns supporting every experiment in Section 4.

### S32 · C.1 End-to-end Track A: full confidence intervals and paired tests

[原文定位](https://arxiv.org/html/2612.37697v1#A3.SS1)

Table 6 reports all 48-episode Track A metrics with 95% paired bootstrap confidence intervals and Holm–Bonferroni-corrected paired permutation tests comparing VoxWM against each baseline. Across all five baselines, VoxWM achieves statistically significant reductions in self-revisit LPIPS (all p_{\text{Holm}}=0.0005 ), with non-overlapping confidence intervals on self-revisit PSNR, SSIM, ground-truth revisit LPIPS, and ground-truth PSNR.

Table 6: Complete Track A static loop-closure results across 48 held-out 30 s trajectories (mean and 95% paired bootstrap CI). Paired Holm–Bonferroni permutation tests compare VoxWM minus each baseline on self-revisit LPIPS ( B=10{,}000 ). ∗Cross-domain zero-shot video baselines.

Model

Self LPIPS \downarrow

Self PSNR \uparrow

Self SSIM \uparrow

GT LPIPS \downarrow

GT PSNR \uparrow

FVD \downarrow

Collapse \downarrow

Edge Ratio

p_{\text{Holm}}

Open-Oasis∗

0.8595 [0.844, 0.875]

7.75 [7.10, 8.42]

0.275 [0.240, 0.311]

0.8915 [0.877, 0.906]

7.16 [6.66, 7.66]

2228.1

6.01% [1.4, 11.9]

0.727 [0.51, 0.99]

0.0005

Matrix-Game 2.0

0.6984 [0.681, 0.716]

8.83 [8.44, 9.22]

0.374 [0.348, 0.397]

0.8107 [0.793, 0.827]

6.82 [6.36, 7.28]

1410.4

5.18% [0.9, 10.4]

1.453 [1.14, 1.82]

0.0005

WorldMem∗

0.4542 [0.423, 0.488]

11.56 [10.66, 12.53]

0.642 [0.605, 0.675]

0.6253 [0.596, 0.656]

10.54 [10.10, 11.00]

1897.9

0.00% [0.0, 0.0]

0.626 [0.42, 0.87]

0.0005

PERSIST-XL

0.6764 [0.643, 0.710]

10.39 [9.46, 11.29]

0.526 [0.481, 0.567]

0.7213 [0.685, 0.757]

10.27 [9.34, 11.17]

920.9

0.92% [0.0, 2.4]

1.195 [1.04, 1.35]

0.0005

PERSIST-S

0.5870 [0.557, 0.618]

12.92 [12.18, 13.67]

0.618 [0.584, 0.646]

0.6285 [0.598, 0.661]

13.02 [12.29, 13.76]

783.3

0.21% [0.0, 0.5]

1.273 [1.09, 1.47]

0.0005

VoxWM (Ours)

0.1093 [0.088, 0.133]

29.18 [26.67, 32.11]

0.921 [0.905, 0.936]

0.3412 [0.323, 0.360]

17.49 [16.97, 17.98]

577.9

0.00% [0.0, 0.0]

1.062 [0.95, 1.20]

—

### S33 · C.2 End-to-end Track B: single- vs. multi-physics and per-recipe breakdowns

[原文定位](https://arxiv.org/html/2612.37697v1#A3.SS2)

Table 7 stratifies the 48 Track B episodes into the 32 single-physics and 16 multi-physics composite subsets alongside the full aggregate with 95% confidence intervals and Holm–Bonferroni p -values. Table 8 unpacks all eight individual recipes (water, lava, fire, solidification, and four multi-physics combinations). Across the 36 fluid- and solidification-dominated episodes, VoxWM evolves actively off-screen in 34/36 cases (94.4%), achieving substantially higher Dynamic IoU and changed-node accuracy than PERSIST-S and PERSIST-XL. Conversely, 11 of the 13 inactive VoxWM episodes occur on fire-dominated recipes (7/8 single-physics fire and 4/4 fire-plus-exhausted-lava composites), where conservative dual gating preserves static foliage at 99.7%–100.0%. On those exact fire recipes, PERSIST-S and PERSIST-XL predict zero fire (Dynamic IoU = 0.000) yet erode large sections of static forest into air upon revisit (static preservation 55.4%–71.5%), coincidentally matching burned-tree coordinates and spuriously inflating their changed-node accuracy.

Table 7: Complete Track B results stratified by All ( N=48 ), Single-physics ( N=32 ), and Composite multi-physics ( N=16 ) subsets (mean and 95% paired bootstrap CI). p_{\text{Holm}} reports VoxWM against PERSIST-S / PERSIST-XL.

Split

Metric

VoxWM (Ours)

PERSIST-S

PERSIST-XL

p_{\text{Holm}} (vs. S / XL)

All ( N=48 )

Static Place / Dig Ret. \uparrow

1.000 / 1.000 [1.00, 1.00]

0.003 / 0.323

0.035 / 0.075

0.0002 / 0.0002

Static Edit IoU \uparrow

0.9990 [0.998, 1.000]

0.0142 [0.010, 0.019]

0.0187 [0.015, 0.022]

0.0002 / 0.0002

Static Background Pres. \uparrow

0.9422 [0.929, 0.956]

0.7375 [0.709, 0.768]

0.6448 [0.583, 0.703]

0.0002 / 0.0002

Dynamic IoU \uparrow

0.3954 [0.310, 0.482]

0.1152 [0.056, 0.182]

0.0901 [0.043, 0.145]

0.0002 / 0.0002

Dynamic Activity Ratio ( \to 1 )

1.087 [0.725, 1.513]

4.031 [1.489, 7.205]

6.247 [2.420, 11.06]

0.0251 / 0.0196

Cum. Change F1 \uparrow

0.1510 [0.117, 0.187]

0.1367 [0.102, 0.175]

0.1298 [0.105, 0.156]

0.6523 / 0.6523

Changed-Node Acc \uparrow

0.2369 [0.171, 0.306]

0.1961 [0.110, 0.293]

0.1514 [0.082, 0.230]

0.5793 / 0.3678

Static Self LPIPS \downarrow / PSNR \uparrow

0.0444 / 56.28

0.6563 / 12.04

0.6950 / 10.85

0.0002 / 0.0002

Static GT LPIPS \downarrow / PSNR \uparrow

0.3301 / 17.40

0.6522 / 12.35

0.6957 / 11.24

0.0002 / 0.0002

Dynamic GT LPIPS \downarrow / PSNR \uparrow

0.3531 / 16.70

0.6502 / 12.55

0.6979 / 11.07

0.0002 / 0.0002

Pooled FVD (F0–591) \downarrow

465.71

897.51

886.76

—

Single ( N=32 )

Static Edit IoU \uparrow / Bg Pres. \uparrow

0.9989 / 0.9425

0.0147 / 0.7318

0.0187 / 0.6566

0.0002 / 0.0002

Dynamic IoU \uparrow / Act. Ratio

0.3987 / 1.290

0.1015 / 5.638

0.0840 / 8.243

0.0002 / 0.0002

Cum. F1 \uparrow / Node Acc \uparrow

0.1387 / 0.2540

0.1195 / 0.2051

0.1169 / 0.1515

0.7863 / 0.4924

Static Self / Dyn. GT LPIPS \downarrow

0.0543 / 0.3540

0.6546 / 0.6451

0.6985 / 0.7084

0.0002 / 0.0002

Pooled FVD (F0–591) \downarrow

469.48

905.94

914.13

—

Composite ( N=16 )

Static Edit IoU \uparrow / Bg Pres. \uparrow

0.9993 / 0.9416

0.0130 / 0.7489

0.0187 / 0.6214

0.0002 / 0.0002

Dynamic IoU \uparrow / Act. Ratio

0.3889 / 0.681

0.1426 / 0.817

0.1023 / 2.255

0.0002 / 0.0002

Cum. F1 \uparrow / Node Acc \uparrow

0.1757 / 0.2028

0.1713 / 0.1782

0.1557 / 0.1510

1.0000 / 1.0000

Static Self / Dyn. GT LPIPS \downarrow

0.0244 / 0.3514

0.6597 / 0.6602

0.6878 / 0.6767

0.0002 / 0.0002

Pooled FVD (F0–591) \downarrow

598.94

1073.70

1027.50

—

Table 8: Track B per-recipe breakdown across all 48 episodes: D1 (water), D2 (lava), D3 (fire), D4 (solidification), and C1–C4 (multi-physics composites, where C2 pairs fire with an exhausted lava source). Active denotes episodes with nonzero off-screen evolution.

Recipe ( N )

Model

Active

Edit IoU \uparrow

Dyn IoU \uparrow

Cum. F1 \uparrow

Node Acc \uparrow

Static Pres \uparrow

D1: Water (8)

VoxWM / S / XL

7 / 8 / 8

0.997 / 0.022 / 0.019

0.483 / 0.007 / 0.000

0.261 / 0.190 / 0.105

0.446 / 0.011 / 0.013

0.909 / 0.720 / 0.658

D2: Lava (8)

VoxWM / S / XL

7 / 8 / 8

1.000 / 0.012 / 0.020

0.421 / 0.000 / 0.000

0.137 / 0.031 / 0.056

0.460 / 0.000 / 0.000

0.942 / 0.755 / 0.700

D3: Fire (8)

VoxWM / S / XL

1 / 8 / 8

0.999 / 0.018 / 0.018

0.014 / 0.000 / 0.000

0.010 / 0.151 / 0.123

0.001 / 0.808 / 0.590

0.997 / 0.711 / 0.554

D4: Solid. (8)

VoxWM / S / XL

8 / 8 / 8

1.000 / 0.007 / 0.019

0.676 / 0.399 / 0.336

0.147 / 0.107 / 0.183

0.109 / 0.001 / 0.004

0.921 / 0.741 / 0.714

C1: Comp. 1 (4)

VoxWM / S / XL

4 / 4 / 4

0.997 / 0.024 / 0.023

0.257 / 0.008 / 0.001

0.229 / 0.153 / 0.167

0.242 / 0.209 / 0.127

0.919 / 0.655 / 0.526

C2: Comp. 2 (4)

VoxWM / S / XL

0 / 4 / 4

1.000 / 0.009 / 0.019

0.124 / 0.000 / 0.000

0.000 / 0.196 / 0.175

0.000 / 0.445 / 0.412

1.000 / 0.715 / 0.623

C3: Comp. 3 (4)

VoxWM / S / XL

4 / 4 / 4

1.000 / 0.014 / 0.016

0.562 / 0.269 / 0.179

0.226 / 0.110 / 0.122

0.292 / 0.055 / 0.062

0.934 / 0.850 / 0.599

C4: Comp. 4 (4)

VoxWM / S / XL

4 / 4 / 4

1.000 / 0.006 / 0.017

0.612 / 0.293 / 0.229

0.248 / 0.226 / 0.159

0.278 / 0.003 / 0.003

0.914 / 0.776 / 0.739

### S34 · C.3 Autonomous physical evolution (VoxEvolve): multi-horizon, per-category, and diagnostic tables

[原文定位](https://arxiv.org/html/2612.37697v1#A3.SS3)

Table 9 reports the complete multi-horizon rollout trajectories across h\in\{24,48,96,190\} for both cold-start and warm-start regimes with 95% confidence intervals (confirming 31/32 Holm-significant wins at p_{\text{Holm}}=0.0032 against both baselines). Table 10 details per-category performance across water, lava, fire, and solidification at h=48 and h=96 alongside the Frozen Voxel VAE round-trip reconstruction reference, showing 95.5%–97.7% exact single-frame token accuracy alongside \sim 3.4% ungated static flicker and the tighter codec bottleneck on sparse fire (Dynamic IoU 0.454–0.464 vs. 0.675–0.932 on fluids and solidification). Table 11 summarizes the full Typed NCEC precision, recall, F1, and native single-replay references across all categories (10/10 significant wins), together with the 300-rollout Static-Cascade Counterfactual confirming that VoxEvolve’s residual static errors behave as a bounded additive offset (accounting for 74.2%–77.0% of total divergence without triggering runaway fluid cascades); Figure 6 visualizes the warm-start rollout trajectories and per-category Typed NCEC profiles.

Table 9: VoxEvolve full multi-horizon results across h\in\{24,48,96,190\} ( N=400 core chains for h\leq 96 ; N=100 long-horizon subset for h=190 ). Means and 95% paired bootstrap CIs. All 31/32 endpoints satisfy p_{\text{Holm}}=0.0032 vs. both baselines except Cold h=24 Changed-Node Acc ( p_{\text{Holm}}=0.173/0.391 , n=100 changed chains).

Regime

Method

h

N

Cum. Change F1 \uparrow

Changed-Node Acc \uparrow

Dynamic IoU \uparrow

Static Pres \uparrow

Cold ( t_{0}=0 )

VoxEvolve

24

400

0.4957 [0.446, 0.546]

0.0799 [0.043, 0.123]

0.9576 [0.946, 0.968]

0.9995 [0.9994, 0.9996]

VoxEvolve

48

400

0.2291 [0.197, 0.262]

0.4825 [0.443, 0.522]

0.8558 [0.834, 0.877]

0.9988 [0.9987, 0.9990]

VoxEvolve

96

400

0.1819 [0.157, 0.208]

0.4397 [0.403, 0.476]

0.7398 [0.712, 0.767]

0.9980 [0.9978, 0.9983]

VoxEvolve

190

100

0.1297 [0.101, 0.161]

0.3527 [0.289, 0.418]

0.5719 [0.503, 0.644]

0.9974 [0.9968, 0.9980]

PERSIST-S

24 / 48

400

0.0079 / 0.0161

0.1287 / 0.0275

0.6187 / 0.5323

0.9833 / 0.9773

PERSIST-S

96 / 190

400 / 100

0.0243 / 0.0400

0.0150 / 0.0111

0.4708 / 0.4163

0.9672 / 0.9724

PERSIST-XL

24 / 48

400

0.0066 / 0.0238

0.1083 / 0.0331

0.6024 / 0.5153

0.9764 / 0.9647

PERSIST-XL

96 / 190

400 / 100

0.0300 / 0.0350

0.0251 / 0.0238

0.4432 / 0.3523

0.9430 / 0.9270

Warm ( t_{0}=48 )

VoxEvolve

24

400

0.2009 [0.171, 0.232]

0.5493 [0.507, 0.591]

0.8946 [0.878, 0.910]

0.9988 [0.9987, 0.9989]

VoxEvolve

48

400

0.1806 [0.156, 0.207]

0.5335 [0.495, 0.572]

0.8230 [0.801, 0.844]

0.9983 [0.9980, 0.9985]

VoxEvolve

96

400

0.1419 [0.126, 0.158]

0.4768 [0.443, 0.511]

0.7010 [0.671, 0.730]

0.9975 [0.9972, 0.9977]

VoxEvolve

190

100

0.1385 [0.112, 0.168]

0.4201 [0.359, 0.480]

0.5665 [0.497, 0.638]

0.9967 [0.9960, 0.9974]

PERSIST-S

24 / 48

400

0.0217 / 0.0270

0.0380 / 0.0283

0.5894 / 0.5387

0.9862 / 0.9805

PERSIST-S

96 / 190

400 / 100

0.0384 / 0.0410

0.0199 / 0.0148

0.4818 / 0.4280

0.9704 / 0.9756

PERSIST-XL

24 / 48

400

0.0273 / 0.0313

0.0342 / 0.0320

0.5766 / 0.5137

0.9796 / 0.9674

PERSIST-XL

96 / 190

400 / 100

0.0379 / 0.0350

0.0260 / 0.0300

0.4377 / 0.3639

0.9450 / 0.9325

Table 10: VoxEvolve per-category performance at h=48 and h=96 ( N=100 chains per category) alongside Frozen Voxel VAE round-trip reconstruction reference rows ( h=48 ; exact single-frame token accuracy 0.955–0.977).

Regime / h

Category

Method

Cum. F1 \uparrow

Node Acc \uparrow

Dyn IoU \uparrow

Static Pres \uparrow

Cold, h=48

D1: Water

VoxEvolve / S / XL

0.220 / 0.018 / 0.030

0.616 / 0.020 / 0.030

0.861 / 0.707 / 0.691

0.999 / 0.993 / 0.983

D2: Lava

VoxEvolve / S / XL

0.091 / 0.015 / 0.018

0.531 / 0.021 / 0.025

0.696 / 0.362 / 0.352

0.999 / 0.969 / 0.958

D3: Fire

VoxEvolve / S / XL

0.532 / 0.021 / 0.029

0.114 / 0.051 / 0.028

0.870 / 0.093 / 0.080

1.000 / 0.995 / 0.980

D4: Solid.

VoxEvolve / S / XL

0.073 / 0.011 / 0.020

0.474 / 0.032 / 0.048

0.997 / 0.963 / 0.935

0.998 / 0.952 / 0.938

Warm, h=48

D1: Water

VoxEvolve / S / XL

0.257 / 0.018 / 0.023

0.724 / 0.013 / 0.017

0.822 / 0.677 / 0.653

0.999 / 0.996 / 0.983

D2: Lava

VoxEvolve / S / XL

0.107 / 0.009 / 0.012

0.685 / 0.013 / 0.017

0.811 / 0.416 / 0.380

0.998 / 0.969 / 0.955

D3: Fire

VoxEvolve / S / XL

0.256 / 0.049 / 0.052

0.136 / 0.037 / 0.043

0.662 / 0.081 / 0.069

1.000 / 0.998 / 0.988

D4: Solid.

VoxEvolve / S / XL

0.102 / 0.032 / 0.038

0.501 / 0.052 / 0.053

0.995 / 0.972 / 0.944

0.997 / 0.959 / 0.943

Cold / Warm

D1: Water

Frozen VAE Recon

0.013 / 0.025

0.967 / 0.979

0.763 / 0.792

0.977 / 0.977

( h=48 ref.)

D2: Lava

Frozen VAE Recon

0.009 / 0.009

0.959 / 0.959

0.675 / 0.696

0.962 / 0.962

D3: Fire

Frozen VAE Recon

0.002 / 0.004

0.872 / 0.837

0.464 / 0.454

0.973 / 0.973

D4: Solid.

Frozen VAE Recon

0.008 / 0.014

0.910 / 0.838

0.932 / 0.931

0.956 / 0.956

Warm, h=96

D1–D4

VoxEvolve

0.275 / 0.120 / 0.039 / 0.133

0.637 / 0.646 / 0.109 / 0.518

0.727 / 0.704 / 0.374 / 0.993

0.998 / 0.997 / 0.999 / 0.995

Table 11: Typed NCEC ( \Delta t=48 , r=1 , n=50 chain–anchors per category; n=200 overall) and 300-rollout Static-Cascade Counterfactual attribution on deterministic D1/D2/D4. Native GT replay is a single-replay reference ( K=1 ).

(a) Typed NCEC across D1–D4 and overall (all 10/10 paired comparisons significant)

Regime

Category

GT Replay Ref.

PERSIST-S

PERSIST-XL

VoxEvolve F1 [95% CI]

Prec / Rec

p_{\text{Holm}} (vs. S / XL)

Cold

D1 / D2

0.998 / 0.997

0.187 / 0.034

0.163 / 0.039

0.442 [0.37, 0.51] / 0.382 [0.31, 0.45]

0.40, 0.74 / 0.39, 0.61

0.001 / 0.001

Cold

D3 / D4

0.276 / 0.881

0.140 / 0.114

0.221 / 0.077

0.680 [0.54, 0.80] / 0.451 [0.41, 0.50]

0.96, 0.69 / 0.36, 0.71

0.001 / 0.001

Cold

All

0.788

0.119

0.125

0.489 [0.444, 0.534]

0.526 / 0.686

0.001 / 0.001

Warm

D1 / D2

0.999 / 0.991

0.214 / 0.066

0.205 / 0.112

0.490 [0.43, 0.55] / 0.490 [0.43, 0.55]

0.42, 0.69 / 0.40, 0.74

0.001 / 0.001

Warm

D3 / D4

0.372 / 0.830

0.120 / 0.134

0.285 / 0.104

0.521 [0.38, 0.66] / 0.448 [0.41, 0.49]

0.74, 0.70 / 0.39, 0.65

0.001 / 0.010

Warm

All

0.798

0.134

0.177

0.487 [0.446, 0.530]

0.489 / 0.693

0.001 / 0.001

(b) Static-Cascade Counterfactual ( n=50 rollouts per row; 300 total)

Regime

Category

Anchor Err (vox)

Final Diff (vox)

Diff Frac.

Spatial F1

Typed F1

Model vs. GT (vox)

Cold

D1 / D2 / D4

89.0 / 142.6 / 257.9

91.0 / 144.0 / 264.3

0.0008 / 0.0013 / 0.0024

0.889 / 0.956 / 0.885

0.974 / 0.986 / 0.911

115.4 / 192.6 / 328.4

Warm

D1 / D2 / D4

154.0 / 193.9 / 328.3

157.6 / 204.7 / 332.4

0.0014 / 0.0019 / 0.0030

0.773 / 0.899 / 0.815

0.883 / 0.978 / 0.850

211.8 / 270.2 / 408.0

Figure 6: Diagnostic multi-horizon and per-category plots for VoxEvolve. Warm-start rollout trajectories ( h=24\to 190 ) for (a) changed-node accuracy and (b) static preservation against PERSIST-S/XL, alongside (c) per-category Typed NCEC across water, lava, fire, and solidification with native single-replay references.

### S35 · C.4 Spatial world expansion (VoxGen): full distributional, auxiliary, and depth-decay tables

[原文定位](https://arxiv.org/html/2612.37697v1#A3.SS4)

Table 12 reports all four distributional metrics—including 3D-KID and RBF-MMD2 omitted from the main table—together with cross-chunk Seam-Gap across all four tasks plus horizontal (800 worlds) and vertical (400 worlds) frontier-expansion splits, confirming 12/12 Holm-significant wins ( p_{\text{Holm}}=0.009 ) on 3D-FID, 3D-KID, and RBF-MMD2. Table 13 reports auxiliary partial-completion occupancy IoU, class accuracy, known-region retention, and non-air density across the 2,000 partial-completion worlds and 1,000 unconditional worlds, alongside the 800-window horizontal depth-decay and floating-fragment counts supporting Section 4.2.2 and visualized in Figure 7.

Table 12: Complete VoxGen distributional and cross-chunk continuity results across all four tasks plus Face-9 horizontal ( N=800 ) and vertical ( N=400 ) splits. Real Test GT uses an independent held-out reference split ( 1{,}390 worlds). All 12/12 pairwise comparisons on 3D-FID, 3D-KID, and RBF-MMD2 satisfy p_{\text{Holm}}=0.009 .

Task ( N )

Method

3D-FID \downarrow

3D-KID \downarrow

RBF-MMD2 \downarrow

3D-MAUVE \uparrow

Seam-Gap (Occ) \downarrow

Seam-Gap (Node) \downarrow

Face-9 (1,200)

Real GT / VAE Recon

2.63 / 2.43

-0.001 / 0.003

-0.0003 / 0.0007

0.984 / 0.980

0.313 / 0.483

0.181 / 0.331

PERSIST-S / XL

100.99 / 90.63

1.247 / 1.065

0.0755 / 0.0609

0.106 / 0.158

0.886 / 1.191

0.596 / 0.661

Dream-Cubed

59.84

0.487

0.0475

0.123

0.346

0.372

VoxGen (Ours)

10.90 [10.8, 14.3]

0.039 [0.032, 0.049]

0.0065 [0.006, 0.008]

0.801 [0.70, 0.81]

0.566 [0.50, 0.64]

0.439 [0.41, 0.47]

Face-9 Horiz. (800)

VoxGen / Dream / XL

9.05 / 56.03 / 84.35

0.038 / 0.500 / 1.053

0.0086 / 0.0636 / 0.0757

0.798 / 0.115 / 0.157

0.568 / 0.328 / 1.135

0.443 / 0.358 / 0.647

Face-9 Vert. (400)

VoxGen / Dream / XL

22.00 / 84.21 / 122.91

0.043 / 0.594 / 1.370

0.0032 / 0.0328 / 0.0502

0.940 / 0.227 / 0.202

0.565 / 0.364 / 1.246

0.433 / 0.393 / 0.683

Random-5 (400)

Real GT / VAE Recon

7.94 / 4.13

-0.004 / -0.001

-0.0009 / -0.0006

0.986 / 0.994

0.369 / 0.405

0.199 / 0.306

PERSIST-S / XL

121.84 / 116.53

1.955 / 1.843

0.1059 / 0.0880

0.168 / 0.227

0.704 / 0.945

0.698 / 0.741

Dream-Cubed

91.57

1.124

0.0856

0.176

0.299

0.580

VoxGen (Ours)

5.82 [5.9, 10.5]

0.003 [0.000, 0.012]

-0.0002 [0.000, 0.001]

0.988 [0.95, 1.00]

0.494 [0.43, 0.56]

0.378 [0.35, 0.41]

Random-15 (400)

Real GT / VAE Recon

3.69 / 3.10

-0.003 / 0.003

-0.0011 / 0.0004

0.983 / 0.979

0.275 / 0.449

0.147 / 0.291

PERSIST-S / XL

115.58 / 110.56

1.657 / 1.547

0.2681 / 0.2512

0.017 / 0.022

1.087 / 1.581

0.749 / 0.863

Dream-Cubed

68.83

0.691

0.1715

0.031

0.778

0.654

VoxGen (Ours)

8.65 [9.1, 11.9]

0.031 [0.024, 0.041]

0.0083 [0.007, 0.011]

0.902 [0.80, 0.92]

0.598 [0.52, 0.68]

0.422 [0.40, 0.45]

Full-27 (1,000)

Real GT / VAE Recon

1.07 / 1.94

-0.001 / 0.005

-0.0004 / 0.0015

0.982 / 0.973

0.281 / 0.475

0.143 / 0.301

PERSIST-S / XL

28.59 / 27.84

0.166 / 0.158

0.0614 / 0.0607

0.060 / 0.065

0.675 / 0.247

0.270 / 0.134

Dream-Cubed

38.84

0.256

0.0882

0.020

0.336

0.113

VoxGen (Ours)

20.31 [20.2, 23.0]

0.105 [0.098, 0.117]

0.0365 [0.034, 0.041]

0.117 [0.08, 0.12]

0.777 [0.68, 0.90]

0.493 [0.46, 0.53]

Table 13: VoxGen auxiliary voxel statistics across 2,000 partial-completion worlds and 1,000 Full-27 worlds, plus horizontal depth-decay occupancy (depth slices d=0,7,15 ) and disconnected ground-terrain fragments ( \geq 16 voxels) across 800 horizontal Face-9 worlds.

(a) Partial completion ( N=2{,}000 ) and unconditional density ( N=1{,}000 )

Method

Partial Non-Air

Occ IoU \uparrow

Class Acc \uparrow

Known Ret. \uparrow

Full-27 Non-Air

Empty Full-27

Ground Truth

62.40%

1.0000

100.00%

100.00%

62.33%

0

PERSIST-S

61.86%

0.7687

61.45%

99.38%

46.68%

0

PERSIST-XL

53.48%

0.7117

59.17%

99.42%

37.90%

0

Dream-Cubed

52.22%

0.7377

66.48%

100.00%

32.70%

0

VoxGen (Ours)

62.24%

0.9088

75.76%

100.00%

52.96%

3

(b) Horizontal frontier depth-decay across 800 Face-9 worlds

Method

Occ ( d=0 )

Occ ( d=7 )

Occ ( d=15 )

Face Frag. ( \geq 16 )

Corner Frag. ( \geq 16 )

Isolated Voxels

Ground Truth

62.16%

62.15%

61.99%

0

0

16 / 10

Dream-Cubed

61.82%

46.52%

40.37%

225

150

25,797 / 10,289

VoxGen (Ours)

61.42%

61.58%

62.11%

6

5

48 / 45

Figure 7: Horizontal frontier-expansion stability (VoxGen) across 800 held-out 48^{3} worlds comparing VoxGen against Dream-Cubed and ground truth. (a) Non-air terrain occupancy by depth away from the known boundary. (b) Disconnected floating-terrain fragments ( \geq 16 voxels) across face and corner chunks.

### S36 · C.5 Single-frame rendering (Vox2Pix): stratified static, video, and reprojection tables

[原文定位](https://arxiv.org/html/2612.37697v1#A3.SS5)

Table 14 stratifies the 500 static multi-view scenes into surface (300), cave (150), and underwater (50) environments with 95% confidence intervals and Holm-corrected LPIPS tests. Table 15 stratifies the 80 continuous 96-frame clips across all four camera-motion types and three environment types, reporting LPIPS, \Delta LPIPS, FVD, PSNR, SSIM, per-lag 3D reprojection consistency ( \Delta\in\{1,4,12\} ), and the pre-evaluation geometric calibration verifying strict ordering ( \text{GT}<\text{1\,px shift}<\text{color jitter} ) across all three lags.

Table 14: Vox2Pix Part 1 static multi-view evaluation stratified by environment (500 scenes \times 5 views = 2,500 views; mean and 95% paired bootstrap CI). Underwater FID is omitted due to small sample size (250 views).

Environment ( N )

Model

LPIPS \downarrow

PSNR (dB) \uparrow

SSIM \uparrow

FID \downarrow

LPIPS p_{\text{Holm}}

Overall (500)

PERSIST

0.4238 [0.416, 0.432]

17.48 [17.25, 17.72]

0.6691 [0.658, 0.680]

148.53

0.00056

Vox2Pix

0.4127 [0.402, 0.423]

18.45 [18.21, 18.69]

0.6103 [0.596, 0.625]

56.37

Surface (300)

PERSIST

0.3719 [0.365, 0.379]

18.04 [17.79, 18.30]

0.7298 [0.720, 0.739]

137.06

0.00023

Vox2Pix

0.3538 [0.344, 0.364]

19.56 [19.29, 19.82]

0.6781 [0.663, 0.693]

71.69

Cave (150)

PERSIST

0.5284 [0.518, 0.540]

15.55 [15.16, 15.95]

0.5242 [0.509, 0.539]

248.39

0.00023

Vox2Pix

0.5534 [0.546, 0.561]

16.00 [15.67, 16.33]

0.4428 [0.428, 0.457]

88.68

Underwater (50)

PERSIST

0.4218 [0.411, 0.433]

19.94 [19.44, 20.40]

0.7389 [0.717, 0.760]

—

0.00023

Vox2Pix

0.3441 [0.327, 0.362]

19.13 [18.76, 19.52]

0.7061 [0.684, 0.727]

—

Table 15: Vox2Pix Part 2 continuous 96-frame video evaluation stratified by camera motion and environment ( N=80 clips; N_{\text{3D}}=62 valid three-lag reprojection clips), plus pre-evaluation geometric calibration across lags \Delta\in\{1,4,12\} .

(a) Stratified 96-frame video metrics (Vox2Pix / PERSIST)

Stratum ( N/N_{\text{3D}} )

LPIPS \downarrow

\Delta LPIPS \downarrow

FVD \downarrow

PSNR \uparrow

SSIM \uparrow

3D-Reproj ( \Delta 1/\Delta 4/\Delta 12 ) \downarrow

LPIPS / \Delta p_{\text{Holm}}

Overall (80/62)

0.391 / 0.477

+ 0.013 / + 0.074

458.9 / 504.4

18.60 / 16.68

0.573 / 0.610

0.038, 0.047, 0.054 / 0.026, 0.041, 0.057

4e-5 / 4e-5

Static hold (20/16)

0.428 / 0.464

0.000 / + 0.046

685.5 / 964.8

17.95 / 16.91

0.538 / 0.591

0.000, 0.000, 0.000 / 0.006, 0.009, 0.016

0.761 / 0.0003

Smooth yaw (20/14)

0.337 / 0.487

0.000 / + 0.074

672.5 / 805.5

19.41 / 16.16

0.619 / 0.636

0.055, 0.066, 0.077 / 0.040, 0.062, 0.089

0.0001 / 0.0018

Yaw+pitch (20/16)

0.404 / 0.498

+ 0.075 / + 0.107

741.8 / 738.3

18.84 / 16.66

0.575 / 0.608

0.059, 0.073, 0.082 / 0.037, 0.058, 0.080

0.0022 / 0.852

Translation (20/16)

0.395 / 0.458

- 0.022 / + 0.068

1051.2 / 805.9

18.20 / 17.01

0.559 / 0.607

0.038, 0.052, 0.060 / 0.025, 0.037, 0.048

0.043 / 0.0003

Surface (48/38)

0.299 / 0.403

+ 0.028 / + 0.078

557.3 / 649.1

20.02 / 17.09

0.657 / 0.667

0.037, 0.045, 0.051 / 0.030, 0.046, 0.064

0.0002 / 0.0003

Cave (24/24)

0.597 / 0.617

- 0.011 / + 0.058

721.1 / 746.6

15.62 / 15.90

0.390 / 0.504

0.039, 0.050, 0.059 / 0.021, 0.032, 0.047

1.000 / 0.0002

Underwater (8/0)

0.324 / 0.505

- 0.002 / + 0.094

956.8 / 994.3

19.03 / 16.60

0.618 / 0.589

—

0.078 / 0.078

(b) Pre-evaluation 3D-Reproj-Cons geometric calibration (Overall RGB L_{1} , N=63/62/62 ; strict ordering PASS at all lags)

Lag \Delta

GT Floor

1 px Right Shift

Color Jitter ( \pm 0.25 )

Static Self-Drift Trajectory ( t_{24} / t_{48} / t_{72} / t_{95} )

\Delta=1 / 4 / 12

0.0085 / 0.0087 / 0.0091

0.0146 / 0.0149 / 0.0156

0.1575 / 0.1476 / 0.1639

Vox2Pix: 0.000 / 0.000 / 0.000 / 0.000 | PERSIST: 0.083 / 0.125 / 0.177 / 0.228 | GT: 0.012 / 0.014 / 0.013 / 0.012

### S37 · D.1 Continuous interactive rollouts from empty-world genesis

[原文定位](https://arxiv.org/html/2612.37697v1#A4.SS1)

Beyond the primary 30 s 3D voxel showcase in Figure 1, we evaluate five additional continuous, unedited interactive rollouts initialized from an empty map (3,564 frames / 148.5 s total at 24 Hz, running all four VoxWM modules jointly at 2.81 GiB peak GPU memory; Table 16). Figure 8 pairs the complete Figure 1 rollout with its corresponding single-frame neural RGB observations (Vox2Pix) and native ground-truth reference renders, while Figure 9 provides a close-up 3D view of Site B showing water ( 75\to 234 ) and lava ( 37\to 60 ) autonomously crossing the 3-block dry gap into 103 frames of sustained contact with zero subsequent edits (alongside 55/55 archway retention, 65/67 edits overall, and 95 continuous frames of lossless off-window freezing across the 42.68-block excursion). Figure 10 further presents two 4-step global voxel and neural RGB storyboards from empty-world genesis: in the long-horizon expansion rollout, the observer traverses 99 blocks while VoxGen expands the map continuously to 132 persisted chunks ( + 105 newly generated) with near-exact loop closure ( <10^{-14} blocks); in the multi-site interaction rollout, the observer builds two separate landmarks 40 blocks apart, injects water at the first site, and returns to find 100% of both structures preserved (60/60 and 63/63 voxels) alongside an expanded water pool ( + 89 voxels).

Table 16: Summary of continuous unedited interactive rollouts initialized from empty-world genesis (24 Hz closed loop running VoxGen, VoxEvolve, and Vox2Pix jointly).

Episode

Scope

Chunks (Total / + New)

Max Dist.

Evolved Vox.

Static Ret.

Water / Lava \Delta

Key Observation

Fig. 1

Genesis + dual-site + loop

132 / + 105

42.7

2,676

100% (55/55 arch)

+ 163 / + 26

Water & lava cross 3-block gap; 95f freeze

Ep. 1

Landmark + waterfall

124 / + 97

33.1

2,833

100% (60/60)

+ 72 / 0

Exact 3D retention; minor RGB pillar omission

Ep. 2

Lava + solidification

96 / + 69

33.0

1,965

73.6%

+ 124 / - 30

6 solidifications (4 retained); 14-vox loss

Ep. 3

Trench + lava cascade

96 / + 69

33.1

1,984

100% (71/71)

+ 1 / + 39

Full trench retention; isolated suspended lava

Ep. 4

Long-horizon expansion

132 / + 105

22.9

1,734

—

—

99-block walk; closure <10^{-14} blocks

Ep. 5

Multi-site interaction

96 / + 69

26.4

1,418

100% (60/60, 63/63)

+ 89 / 0

Dual landmarks 40 blocks apart fully intact

Figure 8: Complete 30 s empty-world genesis showcase corresponding to Figure 1, pairing the local and global 3D voxel views (top two rows) with single-frame neural RGB observations rendered by Vox2Pix and native engine reference views (bottom two rows).

Figure 9: Close-up 3D voxel fluid progression at Site B from Figure 1, contrasting the initial separated water (75) and lava (37) injection across a 3-block dry gap (F150) against the autonomously evolved confluence (234 water, 60 lava; F719) after 570 edit-free frames.

Figure 10: Extended unedited interactive rollouts from empty-world genesis pairing global 3D voxel maps with single-frame neural RGB observations. (a) 99-block long-horizon expansion growing to 132 chunks with near-exact loop closure (Episode 4). (b) Multi-site dual-landmark persistence 40 blocks apart alongside autonomous water expansion (Episode 5).

### S38 · D.2 Continuous 96-frame rendering error and temporal drift behavior

[原文定位](https://arxiv.org/html/2612.37697v1#A4.SS2)

Figure 11 visualizes the 96-frame temporal error and static self-drift trajectories across the 80 continuous rendering clips (Section 4.2.3) together with representative RGB comparison strips. Under fixed-camera static holds, Vox2Pix maintains exact zero pixel-to-pixel self-drift across all 20 clips, whereas PERSIST drifts monotonically to LPIPS 0.228 at t_{95} while gradually altering distant foliage and introducing sporadic blotches and HUD overlays. During 360^{\circ} smooth yaw sweeps, PERSIST replaces returning ground textures with smoothed color patches upon loop closure, whereas Vox2Pix reproduces consistent ground and horizon structure anchored in the persisted 3D voxel state. Conversely, under yaw+pitch and subvoxel translation trajectories, frame-to-frame texture independence without short-range visual context introduces mild high-frequency flicker, explaining the higher translation FVD and \Delta=1,4 reprojection error documented in Table 4.

Figure 11: Continuous 96-frame rendering diagnostics comparing Vox2Pix against PERSIST’s autoregressive pixel renderer across 80 clips. (a) Per-frame LPIPS and fixed-camera static self-drift trajectories over 4 s at 24 Hz. (b) Representative visual strips on static hold and 360^{\circ} smooth yaw illustrating drift elimination versus autoregressive blurring and HUD artifacts.

### S39 · D.3 Representative failure modes and edge cases

[原文定位](https://arxiv.org/html/2612.37697v1#A4.SS3)

Figure 12 illustrates representative failure modes surfaced across our rollouts and benchmarks, highlighting four concrete boundaries:

1.

Single-frame rendering omission despite intact 3D state: in the landmark-and-waterfall rollout (Episode 1 in Table 16), Vox2Pix omitted a narrow vertical pillar at the terminal viewpoint despite the underlying Global Voxel Map preserving 60/60 (100%) of the built voxels—illustrating both a single-frame rendering limitation and the architectural benefit that visual glitches cannot corrupt persistent 3D state.

2.

Partial static erosion and suspended lava during intense fluid transitions: in two demanding lava-and-solidification rollouts (Episodes 2 and 3 in Table 16), active lava evolution eroded 14 voxels of an adjacent landmark in one episode and produced isolated suspended lava voxels in the other, pointing to room for tighter boundary regularization under complex multi-fluid interactions.

3.

Under-triggered stochastic fire propagation: across Track B (Table 8), slow, nondeterministic fire spreading under-triggered in 11 of 12 fire-dominated episodes when conservative static-preservation gating protected surrounding foliage.

4.

Confined-cave rendering variance: in low-visibility underground caves (Tables 14 and 15), reduced lighting cues increase single-frame appearance ambiguity, causing higher LPIPS and cross-view reprojection error relative to autoregressive pixel smoothing.

Figure 12: Representative failure modes and edge cases across interactive rollouts: single-frame rendering omission of a narrow pillar despite 100% 3D voxel retention (Episode 1), partial landmark erosion during lava solidification (Episode 2), and isolated suspended lava voxels during cascade evolution (Episode 3).

### S40 · E.1 Measured inference efficiency and compute footprint

[原文定位](https://arxiv.org/html/2612.37697v1#A5.SS1)

Table 17 summarizes measured GPU memory footprints and wall-clock runtimes across our formal NVIDIA A100-80GB (bf16) evaluations. Decoupling persistent state storage from neural computation substantially lowers per-process GPU memory across every benchmark. In full end-to-end closed-loop operation (Track A and Track B, running VoxGen, VoxEvolve, and Vox2Pix jointly), a single VoxWM process uses only 3.80–3.89 GB of peak allocated GPU memory (roughly one-ninth of PERSIST-S at 33.37 GB and one-tenth of PERSIST-XL at 38.11 GB), allowing multiple independent episodes to execute concurrently on one GPU. At the component level, pure 3D physical evolution in VoxEvolve runs at 0.041–0.042 s per step (near real-time 24 Hz) in 2.19 GB of GPU memory—over an order of magnitude faster and leaner than coupled PERSIST-S/XL rollouts—while stateless single-frame rendering in Vox2Pix runs at 4.30 GiB peak allocated memory (vs. 22.25 GiB for PERSIST’s KV-cached autoregressive renderer) and over twice the multi-frame throughput. The main runtime bottleneck in full closed-loop simulation is currently 20-step Flow Matching sampling in Vox2Pix ( \sim 0.60 s/frame amortized under 4-process packing), directly motivating few-step distillation in Section 5.

Table 17: Measured inference memory footprint and wall-clock runtime across formal NVIDIA A100-80GB (bf16) evaluations. Track A video baselines run at native frame rates (25/20/10 Hz), so amortized per-frame latency is omitted.

Benchmark

Model (Batch)

Peak Alloc. VRAM

Amortized Latency

Realized Evaluation Time

Track A ( 48\times 720 f)

VoxWM (Ours)

3.80 GB

\sim 0.60 s/f

5.77 h (wall)

PERSIST-S / XL

33.37 / 38.11 GB

0.90 / 1.81 s/f

8.62 / 17.35 h

Matrix-Game 2.0 / Oasis / WorldMem

16.49 / 5.76 / 5.18 GB

—

0.93 / 4.36 / 6.81 h

Track B ( 48\times 600 f)

VoxWM (Ours, BS=1)

3.62 GiB

\sim 0.60 s/f (4-proc)

1,443 s/ep single-proc

PERSIST-S / XL (BS=4)

31.08 / 35.49 GiB

1.05 / 1.78 s/f

631 / 1,069 s/ep amort.

VoxEvolve (95.6k f)

VoxEvolve (BS=1)

2.19 GB

0.041–0.042 s/f

\sim 1.1 h ( 1\times A100)

PERSIST-S / XL (BS=8)

73.26 / 77.64 GB

0.71–0.78 / 1.51–1.61 s/f

\sim 19.8 / 41.5 h

Vox2Pix (10.2k f)

Vox2Pix (BS=8, 2\times A100)

4.30 GiB

0.23 s/f

0.33 h ( 2\times A100)

PERSIST (BS=4, 2\times A100)

22.25 GiB

0.52 s/f

0.73 h ( 2\times A100)

For offline training, the frozen Voxel VAE and VoxGen are trained once on curated voxel chunks and held fixed across all downstream tasks; VoxEvolve trains its full-history checkpoint in \sim 21.7 hours on 16-GPU DDP followed by lightweight single-process history-dropout fine-tuning (500–1,000 updates), and Vox2Pix fine-tunes its upper four transformer blocks, voxel embedder, and feature adapter for 5,000 steps (effective batch size 64) on a single 80 GB GPU.

### S41 · E.2 Broader impact

[原文定位](https://arxiv.org/html/2612.37697v1#A5.SS2)

VoxWM explores decoupled explicit 3D state representations for controllable, physically grounded virtual world simulation in open-source block-world environments. By externalizing persistent world state into an inspectable discrete 3D map rather than an opaque video hidden state, this paradigm improves interpretability, deterministic controllability, and scientific reproducibility for embodied AI and interactive simulation research. We foresee no direct high-risk dual-use applications from synthetic block-world simulation; as decoupled world-model architectures eventually scale toward photorealistic domains, clear media provenance and separation between simulated and real visual content will remain important safeguards.
