---
schema_version: 1
kind: original_snapshot
title: The Geometry of Action-Induced Change in World Models
source_id: paper-cb656943-66c4-46e4-8d10-b70052004863
source: arXiv
authors:
- Yao, Yupu
- Cheng, Lu
published_at: '2026-12-23'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.39633v1
captured_at: '2026-12-24T15:16:19.618899+00:00'
content_sha256: bb5c6e987ef41079fd57eb71a3d7f8c91fd6255879b1ae83801ec93743b3e01d
coverage: full_text
research_coverage: full_text
---

# The Geometry of Action-Induced Change in World Models

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.39633v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.39633v1)；响应 SHA-256：`8d99bccb558b7564fb7fe871ae1c36ca8c601145b9a11c212ad388ec52cd15c0`；抓取时间：2026-12-24T15:15:35.573109+00:00。
- [text/html](https://arxiv.org/html/2612.39633v1)；响应 SHA-256：`4f64638ca8bc3d4ac2ceb1d2a3b4e6ff8f1b55884e0f6caa7958df6e37e491c0`；抓取时间：2026-12-24T15:15:38.640510+00:00。

## 抽取正文

### S1 · Front matter

[原文定位](https://arxiv.org/html/2612.39633v1)

[yjy5437@psu.edu]

[lqc5822@psu.edu]

### S2 · The Geometry of Action-Induced Change in World Models

[原文定位](https://arxiv.org/html/2612.39633v1)

Yupu Yao

Affiliation: Pennsylvania State University

Lu Cheng

Affiliation: Pennsylvania State University

### S3 · Abstract

[原文定位](https://arxiv.org/html/2612.39633v1#abstract1)

World models (WMs) for visual planning must retain rich state information to distinguish physical configurations while predicting the effects of thousands of candidate actions efficiently. We show that these two requirements need not share the same dimensionality. Counterfactual simulator probes across four visual control benchmarks reveal that immediate action-induced latent responses are locally low-dimensional even when states are high-dimensional, and that the dominant response subspaces rotate across physical configurations. Motivated by this geometry, we introduce the Locally Linear WM (L2WM), which preserves the full latent state through a residual connection while factoring each transition into a history-conditioned low-rank update subspace and an action-dependent coordinate mixer. This separation lets candidate actions be encoded in parallel without discarding recurrent state updates. Across four benchmarks, L2WM reaches 93.3% average planning success across three seeds, improving on LeWM by 10.0 percentage points while cutting mean planning latency by a factor of 9.66 . Holding the learned update subspace fixed along a rollout lowers planning success by 5.9 percentage points and degrades multi-step action ranking. The local geometry of action-induced change thus offers a practical principle for designing fast, accurate WMs.

Figure 1: High-dimensional states can have low-dimensional, state-dependent responses to action.

Each pose receives the same 128 held-out action blocks. Colors identify poses and diamonds track the same block across poses. Lines mark the major axes of 1.5\sigma ellipses in a shared PCA plane that captures 34.9% of fitting variance. In the full latent space, capturing 95% of variance requires 73 directions for states but only 4.5 on average for responses to action at a fixed state.

### S4 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.39633v1#S1)

A world model (WM) must represent both an environment’s current configuration and how that configuration changes under action, yet capturing the state can require far more dimensions than describing immediate control responses. Consider a robot reaching for a cup with its elbow bent up or down. Although its hand can occupy the same position in both poses, the effect of a joint rotation depends on the full arm configuration (Lynch and Park, 2017). Discarding pose yields wrong motion predictions, yet once the pose is known, immediate responses to joint rotations span far fewer directions than all possible arm configurations.

This asymmetry directly affects visual planning, where a WM rolls out thousands of imagined trajectories before selecting an action (Hafner et al., 2019). Joint-embedding predictive architectures (JEPAs) avoid pixel reconstruction by predicting in latent space (LeCun, 2022; Assran et al., 2025; Zhou et al., 2024), leaving the dynamics predictor as the main latency bottleneck. Existing latent predictors navigate this bottleneck along three directions. Recurrent models such as PLDM, DINO-WM, and LeWM update the full state at every step with dense sequential networks (Sobal et al., 2025; Zhou et al., 2024; Maes et al., 2026b), incurring high rollout cost. Direct endpoint predictors such as Fast-LeWM skip intermediate state updates by mapping action prefixes straight to future states (Gao and Xu, 2026), giving up step-by-step state feedback when action effects shift along a trajectory. Structured alternatives impose affine or operator transitions (Lu et al., 2026; Zhang et al., 2026), separate static context from dynamics (Huang et al., 2026; Yin et al., 2026), or compress states into a fixed global basis (Amsallem et al., 2012), yet do not explicitly characterize how a high-dimensional state can remain intact while immediate action-induced updates occupy a low-dimensional, state-dependent subspace.

We ask whether visual WMs can retain a high-dimensional state while restricting local action-induced updates to a low-dimensional, state-dependent subspace. Because a single logged transition exposes only one action’s outcome rather than variation across alternatives (Qiu et al., 2026), we reset identical simulator states and probe many action sequences from each. Across four visual control benchmarks, local action responses have much lower effective rank than either all states or responses pooled across states. As Figure 1 illustrates, identical controls displace the latent state along different directions from different configurations, so a shared low-rank basis suited to one configuration discards distinctions between candidate futures at another.

Guided by this geometry, we introduce the Locally Linear World Model (L2WM) and its Multi-Head Low-Rank Operator (MuLO). MuLO preserves the full latent state through a residual connection, predicts a low-rank update subspace from recent history, and delegates action mixing to a separate nonlinear action encoder. Because sampling-based planners know all candidate action sequences before simulation (Pinneri et al., 2020) but not the intermediate states they will visit, MuLO precomputes the action-dependent factors in parallel and restricts sequential rollout computation to the state-conditioned updates. Our work makes three contributions.

•

We characterize local action-response subspaces across four tasks, prove bounds showing directional misalignment explains over 94% of shared-basis cost, and show that path missed energy predicts when subspace adaptation improves action selection.

•

We propose MuLO to decouple state-dependent update directions from parallel action mixing and prove that rank-one adaptive updates can yield full-rank endpoint covariance in two steps.

•

We show that L2WM reaches 93.3% mean planning success at 59.3 ms per solve and 80.8% in ten-step open-loop planning across three seeds, and isolate via fixed-weight interventions how subspace adaptation improves planning and action ranking while coordinate error dominates remaining centered error.

### S5 · 2.1 Measuring Action-Induced Subspaces

[原文定位](https://arxiv.org/html/2612.39633v1#S2.SS1)

Planning requires distinguishing alternative action outcomes rather than merely tracking motion common to all actions (Qiu et al., 2026). In TwoRoom, PushT, Reacher, and Cube (Maes et al., 2026a; Maes et al., 2026b), we restore each simulator to 96 reset states per task and apply 256 diverse five-control action blocks per state, using 128/128 splits for held-out basis evaluation as detailed in Appendix A. Let E be a frozen LeWM encoder of dimension d , \boldsymbol{z}_{i} the initial observation embedding, and F(s_{i},\boldsymbol{a}) the successor observation after action block \boldsymbol{a} . The latent response and its covariance are

\boldsymbol{x}_{i}(\boldsymbol{a})=E(F(s_{i},\boldsymbol{a}))-\boldsymbol{z}_{i},\qquad C_{i}=\operatorname{Cov}_{\boldsymbol{a}}[\boldsymbol{x}_{i}(\boldsymbol{a})].

(1)

Centering over actions removes mean displacement and isolates action-dependent variation. For a rank budget r<d , independent actions \boldsymbol{a} and \boldsymbol{a}^{\prime} from state i with \boldsymbol{\Delta}_{i}=\boldsymbol{x}_{i}(\boldsymbol{a})-\boldsymbol{x}_{i}(\boldsymbol{a}^{\prime}) , and a rank- r orthogonal projector P_{i} , the fraction of squared pairwise response distance discarded is

\varepsilon(P)=\frac{\mathbb{E}_{i,\boldsymbol{a},\boldsymbol{a}^{\prime}}\lVert(I-P_{i})\boldsymbol{\Delta}_{i}\rVert^{2}}{\mathbb{E}_{i,\boldsymbol{a},\boldsymbol{a}^{\prime}}\lVert\boldsymbol{\Delta}_{i}\rVert^{2}}.

(2)

Because \mathbb{E}[\boldsymbol{\Delta}_{i}\boldsymbol{\Delta}_{i}^{\top}\mid i]=2C_{i} , this missed energy equals the discarded fraction of response variance. When P_{i}\boldsymbol{\Delta}_{i}=0 , the projected outcomes of \boldsymbol{a} and \boldsymbol{a}^{\prime} become indistinguishable, so missed energy quantifies lost action discrimination, although retaining variance alone does not guarantee accurate action ranking.

### S6 · 2.2 The Cost of a Shared Subspace

[原文定位](https://arxiv.org/html/2612.39633v1#S2.SS2)

A local basis adapts to each covariance C_{i} , whereas a shared basis must fit the pooled covariance \bar{C}=\mathbb{E}_{i}C_{i} . By Fan’s theorem (Fan, 1949) and the principal component analysis (PCA) variance criterion (Jolliffe and Cadima, 2016), the optimal rank- r projector for C captures the sum K_{r}(C) of its r largest eigenvalues, leaving tail variance \mathcal{T}_{r}(C)=\operatorname{tr}C-K_{r}(C) . The excess variance lost by sharing one basis is

G_{r}=\mathcal{T}_{r}(\bar{C})-\mathbb{E}_{i}\mathcal{T}_{r}(C_{i})\geq 0,

(3)

which vanishes precisely when a common rank- r projector is optimal almost everywhere.

### S7 · Proposition 1 .

[原文定位](https://arxiv.org/html/2612.39633v1#Thmproposition1)

Let \tau_{i}=\lambda_{r+1}(C_{i}) be the first discarded eigenvalue, ordered nonincreasingly, and let S_{i}=(C_{i}-\tau_{i}I)_{+} be the positive spectral part above this cutoff. Then

\mathcal{T}_{r}(\mathbb{E}_{i}S_{i})\leq G_{r}\leq\mathcal{T}_{r}(\mathbb{E}_{i}S_{i})+r\,\mathbb{E}_{i}\tau_{i}.

(4)

The lower bound isolates directional misalignment among locally dominant directions, as proved in Appendix E.1. Under any shared orthogonal projector P , a leading unit eigenvector \boldsymbol{u} of C_{i} with eigenvalue \lambda>\tau_{i} contributes (\lambda-\tau_{i})\sin^{2}\theta to the directional loss \mathbb{E}_{i}\operatorname{tr}((I-P)S_{i}) , where \theta is its angle to that subspace in Figure 2(a). Minimizing over rank- r projectors yields \mathcal{T}_{r}(\mathbb{E}_{i}S_{i}) . Pure rescaling C_{i}=\alpha_{i}C with \alpha_{i}\geq 0 incurs zero sharing cost, and whenever every C_{i} has rank at most r , the lower bound is exact.

### S8 · 2.3 Empirical Geometry and Design Implications

[原文定位](https://arxiv.org/html/2612.39633v1#S2.SS3)

Measure

TwoRoom

PushT

Reacher

Cube

State rank

87

87

73

99

Pooled response rank

83

71

66

93

Mean local response rank

18.4

5.2

4.5

13.6

Cost of sharing (%)

47.1

29.9

30.8

49.0

Lower bound (%)

44.3

29.9

30.8

47.5

Bound / cost (%)

94.2

99.8

>99.9

96.8

Table 1: Pooling responses across states raises effective rank.

r_{95} counts the directions capturing 95% of variance, with local values averaged over states. Sharing cost and its directional lower bound are normalized by total response variance.

Action responses are locally low-rank, yet their subspaces rotate strongly across configurations. In the d=192 LeWM latent space summarized in Table 1, capturing 95% of local action-response variance requires far fewer directions than capturing either global state variance or responses pooled across states. At rank r=32 , Figure 2(b) shows that directional misalignment explains over 94% of the sharing cost, while even an oracle shared basis with held-out access needs 89 to 139 directions to match r local directions on unseen actions in Appendix A. Across Tables 7 and 9 in Appendix A, this local advantage persists under uniform random controls and across RGB patches, DINOv2 (Oquab et al., 2024), and Fast-LeWM (Gao and Xu, 2026), whereas it vanishes for an untrained vision transformer (ViT). Local low-rank structure is thus a property of learned visual representations rather than LeWM alone.

Visual state cues the local subspace, whereas action mixing inside it is nonlinear. In Figure 2(c), transferring a basis from a visually nearest rather than a random state reduces missed energy on every task, dropping from 59.6% to 7.7% on Reacher, whereas even per-state affine maps from action vectors leave 29.1–77.0% of training response energy unexplained. These findings motivate inferring a low-rank update subspace from recent latent history while learning nonlinear action mixing within it.

Figure 2: A shared basis discards locally important directions.

(a) Squared perpendicular residual of a unit direction, \sin^{2}\theta_{i} . (b) Fraction of the sharing cost accounted for by the lower bound at rank r . (c) Basis transfer from nearest or random states, where whiskers indicate 95% intervals over states and actions.

### S9 · 2.4 Trajectory-Dependent Subspace Geometry

[原文定位](https://arxiv.org/html/2612.39633v1#S2.SS4)

A large global sharing cost in Proposition 1 does not automatically require adapting update directions during a rollout, because short trajectories can stay inside one region where the initial basis remains accurate. To isolate this distinction, we construct a controlled system with two rank-two response planes sharing the x -axis at angle \alpha in Figure 3(a), governed by \boldsymbol{z}_{t+1}=\boldsymbol{z}_{t}+U_{\alpha}(\boldsymbol{z}_{t})\boldsymbol{a}_{t} with orthonormal columns U_{\alpha}(\boldsymbol{z}_{t})^{\top}U_{\alpha}(\boldsymbol{z}_{t})=I_{2} . Varying \alpha rotates the planes at fixed local rank and step length, yielding normalized global sharing cost \frac{1}{2}\sin^{2}(\alpha/2) for equally weighted regions and isotropic actions, as derived in Appendix F.2.

Identical global sharing costs can produce opposite action-selection outcomes. At \alpha=55^{\circ} , a shared plane discards 10.7% of response energy. When starts allow five-step trajectories to cross between regions, holding the initial plane fixed selects the best sequence in only 41.6% of cases, whereas moving starts beyond the five-step reachable distance restores top-1 agreement to 100% at the same global sharing cost. Continuous search with the cross-entropy method (CEM) (de Boer et al., 2005; Hafner et al., 2019) shows the same gap in Figure 3(b), where adapting the plane preserves high success as \alpha grows.

To measure motion outside the initial response subspace with projector P_{0} along increments \Delta\boldsymbol{z}_{t}=\boldsymbol{z}_{t+1}-\boldsymbol{z}_{t} , we extend missed energy to a rollout as

\varepsilon_{\mathrm{path}}=\frac{\mathbb{E}\sum_{t}\lVert(I-P_{0})\Delta\boldsymbol{z}_{t}\rVert^{2}}{\mathbb{E}\sum_{t}\lVert\Delta\boldsymbol{z}_{t}\rVert^{2}}.

(5)

Across held-out rotation angles and initial distances in Figure 3(c), predicting the top-1 agreement gain from \varepsilon_{\mathrm{path}} on independent probe trajectories cuts mean absolute error from 20.1 to 5.6 percentage points (pp) relative to global sharing cost. Subspace adaptation therefore helps to the extent that candidate rollouts leave the initial subspace.

Figure 3: The benefit of adaptation depends on the geometry encountered along a trajectory.

(a) Two rank-two response planes share the x -axis, and their perpendicular cross-section shows the angle between them. (b) Five-step CEM success as the angle increases, with 95% intervals over 200 starts. (c) Predicted and observed gains in top-1 agreement from adapting the initial response plane across 20 held-out combinations of rotation angle and initial distance, where the diagonal indicates exact prediction.

### S10 · 3.1 Multi-Head Low-Rank Operator

[原文定位](https://arxiv.org/html/2612.39633v1#S3.SS1)

Let \boldsymbol{z}_{t}\in\mathbb{R}^{d} be the current latent state, \boldsymbol{h}_{t}=(\boldsymbol{z}_{t},\boldsymbol{z}_{t-1},\ldots,\boldsymbol{z}_{t-L+1})\in\mathbb{R}^{Ld} its recent history of length L , and \boldsymbol{a}_{t} an action block. Motivated by Section 2, L2WM predicts the successor state with MuLO via

\hat{\boldsymbol{z}}_{t+1}=\boldsymbol{z}_{t}+U_{\psi}(\boldsymbol{h}_{t})\,D_{\theta}(\boldsymbol{a}_{t})\,V_{\phi}(\boldsymbol{h}_{t})\,\boldsymbol{z}_{t}.

(6)

As Figure 4 shows, state-conditioned networks map \boldsymbol{h}_{t} to read and write factors V_{\phi}(\boldsymbol{h}_{t})\in\mathbb{R}^{r\times d} and U_{\psi}(\boldsymbol{h}_{t})\in\mathbb{R}^{d\times r} , while the action encoder outputs a mixer D_{\theta}(\boldsymbol{a}_{t})\in\mathbb{R}^{r\times r} combining the r read features before writing the residual back into \mathbb{R}^{d} . Restricting the full residual update is stronger than constraining centered action responses alone because it also confines the mean displacement to the same rank- r subspace. Empirically, Table 8 in Appendix A shows that although mean displacement accounts for a substantial share of total update energy, rank- r subspaces fitted strictly to centered responses already capture over 98% of held-out mean-displacement energy, and learned L2WM subspaces recover over 91% across all four tasks.

Figure 4: History selects update directions and actions mix their coordinates.

The predicted state enters the next history, so the update subspace evolves over time. Each of the H heads reads and writes r/H features from d/H channels, and a dense action-dependent mixer couples all heads. WEMReg (Fang et al., 2026) discourages representation collapse.

At a fixed history \boldsymbol{h}_{t} , all candidate actions share one low-rank update subspace,

\hat{\boldsymbol{z}}_{t+1}(\boldsymbol{a})-\hat{\boldsymbol{z}}_{t+1}(\boldsymbol{a}^{\prime})\ \in\ \operatorname{range}\bigl(U_{\psi}(\boldsymbol{h}_{t})\bigr).

(7)

Fixing the factors yields a linear map with a low-rank residual (Watter et al., 2015; Banijamali et al., 2018).

This factorization maps directly onto sampling-based planning and efficient execution. Because D_{\theta}(\boldsymbol{a}_{t}) depends only on action, MuLO precomputes all candidate mixing matrices in one batched pass per CEM iteration and reserves sequential rollouts for the history-conditioned factors, with Section 5.3 testing whether joint state-action coordinate prediction improves planning. To keep factor generation lightweight, MuLO partitions the d channels and r directions into H equal groups, where H divides both d and r , so U_{\psi}(\boldsymbol{h}_{t}) and V_{\phi}(\boldsymbol{h}_{t}) are block diagonal while D_{\theta}(\boldsymbol{a}_{t}) couples all heads densely, reducing residual multiply-accumulate operations from d^{2} to 2dr/H+r^{2} .

### S11 · 3.2 Multi-Step Expressivity Beyond the Local Rank

[原文定位](https://arxiv.org/html/2612.39633v1#S3.SS2)

From a fixed initial state, a static rank- r update subspace confines every trajectory to an affine subspace of dimension at most r , whereas state-dependent update directions reorient across steps and lift this ceiling.

### S12 · Proposition 2 .

[原文定位](https://arxiv.org/html/2612.39633v1#Thmproposition2)

From a single start, two applications of a smooth state-dependent residual operator of rank at most one can yield endpoint covariance I_{d}/d , even for scalar actions with the second action fixed.

Proposition 2 separates local update rank from the affine dimension of multi-step endpoints. Constructively, a scalar first action shifts the state along one coordinate axis, and a state-dependent rank-one update at step two maps that scalar position onto orthogonal sinusoids spanning \mathbb{R}^{d} , as proved in Appendix E.2 and illustrated in Figure 11.

### S13 · 3.3 End-to-End Training

[原文定位](https://arxiv.org/html/2612.39633v1#S3.SS3)

A visual encoder E_{\omega} maps each observation \boldsymbol{o}_{t} to \boldsymbol{z}_{t}=E_{\omega}(\boldsymbol{o}_{t}) , and MuLO rolls out autoregressively for up to K steps. Encoder and predictor are trained jointly against encoded targets with WEMReg (Fang et al., 2026), which prevents representation collapse by aligning random one-dimensional projections of batch embeddings \boldsymbol{Z} with a standard Gaussian via sliced Wasserstein distances (Kolouri et al., 2018; Peyré and Cuturi, 2018),

\mathcal{L}_{\mathrm{L^{2}WM}}=\lVert\hat{\boldsymbol{z}}_{t+1}-\boldsymbol{z}_{t+1}\rVert^{2}+\lambda\,\operatorname{WEMReg}(\boldsymbol{Z}).

(8)

### S14 · 4 Planning Performance and Computational Efficiency

[原文定位](https://arxiv.org/html/2612.39633v1#S4)

We compare L2WM against latent WMs spanning recurrent predictors, direct endpoint predictors, and structured operators, namely PLDM (Sobal et al., 2025), LeWM with SIGReg and with WEMReg (Maes et al., 2026b; Fang et al., 2026), Fast-LeWM (Gao and Xu, 2026), and SALT (Zhang et al., 2026), averaging across three training seeds over 200 paired episodes per task on TwoRoom, PushT, Reacher, and Cube (Maes et al., 2026a). Our main L2WM pairs a ViT-Tiny visual encoder and projection head (Dosovitskiy et al., 2021; Touvron et al., 2021) with MuLO configured at d=192 , r=32 , H=4 heads, history length L=3 , training horizon K=5 steps, and WEMReg weight \lambda=3 , cutting residual multiply-accumulate operations by 9\times over a dense d\times d operator, with architectural details in Appendix B. Following prior work (Zhou et al., 2024; Maes et al., 2026b), CEM minimizes squared terminal latent distance to the goal under identical initializations and paired Gaussian proposals, evaluating 300 five-block sequences across 30 iterations before executing 25 controls and replanning once for 50 controls total. Solve latency times the search from cached embeddings, excluding image encoding and simulator stepping, as detailed in Appendix D.

### S15 · 4.1 Local Low-Rank Dynamics in Planning

[原文定位](https://arxiv.org/html/2612.39633v1#S4.SS1)

Model

TwoRoom

PushT

Reacher

Cube

Mean

Speedup

PLDM

94.5\pm 0.5 / 540.5

81.0\pm 1.3 / 541.1

88.7\pm 3.0 / 541.7

56.8\pm 1.5 / 555.6

80.3\pm 0.8 / 544.7

9.19 \times

LeWMSIGReg

83.2\pm 0.6 / 570.5

93.8\pm 1.2 / 570.9

93.0\pm 2.3 / 574.0

63.3\pm 0.3 / 574.0

83.3\pm 0.7 / 572.4

9.66 \times

LeWMWEMReg

95.4\pm 1.5 / –

94.3\pm 1.6 / –

91.0\pm 0.5 / –

62.6\pm 0.8 / –

85.8\pm 0.6 / –

–

Fast-LeWM

87.3\pm 0.3 / 143.8

94.2\pm 1.0 / 143.3

92.8\pm 3.4 / 143.9

67.2\pm 0.6 / 144.9

85.4\pm 1.0 / 144.0

2.43 \times

SALT

96.3\pm 0.3 / 67.3

84.0\pm 1.3 / 65.5

93.2\pm 5.8 / 64.9

\mathbf{89.8\pm 0.8} / 66.6

90.8\pm 1.9 / 66.1

1.12 \times

L2WM

\mathbf{97.7\pm 0.8} / 58.1

\mathbf{96.0\pm 1.0} / 58.7

\mathbf{95.3\pm 0.8} / 60.0

84.3\pm 1.0 / 60.3

\mathbf{93.3\pm 0.1} / 59.3

–

Table 2: Planning performance and efficiency across three training seeds.

Each cell reports mean success rate \pm standard deviation in percent alongside solve latency in milliseconds, where speedup is each baseline’s mean latency divided by that of L2WM. LeWMWEMReg shares the LeWM architecture and latency.

Figure 5: Recurrent prediction need not entail expensive sequential action processing.

Dots denote states and squares denote prediction steps. Fast-LeWM predicts \hat{\boldsymbol{z}}_{5} directly from \boldsymbol{z}_{0} and the final action prefix in dark orange, whereas LeWM and L2WM update the state at each step. Bars show mean dynamics time across the four tasks from Table 14.

Under this shared protocol, Table 2 shows that L2WM reaches 93.3% mean success at 59.3 ms per solve with minimal cross-seed variance, outperforming every baseline on average in both accuracy and speed. Replacing SIGReg with WEMReg in LeWM lifts its mean success from 83.3% to 85.8%, yet L2WM still surpasses LeWMWEMReg by 7.5 pp and Fast-LeWM by 7.9 pp while running 9.66\times faster than LeWM and 2.43\times faster than Fast-LeWM. The accuracy gain therefore arises from the low-rank recurrent dynamics rather than the regularizer alone. Figure 5 and Table 14 trace the speedup to separating action encoding from state updates, as L2WM precomputes candidate action mixers in 9.2 ms in parallel and spends 43.0 ms on five recurrent low-rank steps, compared with 559.8 ms of sequential transformer rollouts in LeWM.

The largest gains over LeWM and Fast-LeWM appear when action effects shift after intermediate state changes. On Cube (Park et al., 2025), where gripper motion acts differently before and after grasping, L2WM outperforms both LeWM variants by over 21 pp and Fast-LeWM by 17.1 pp, with Table 13 in Appendix D confirming that these gains concentrate on episodes starting outside the goal region. SALT leads overall on Cube while L2WM leads all baselines on TwoRoom, PushT (Chi et al., 2023), and Reacher (Tassa et al., 2018). Because both LeWM variants are also recurrent yet trail on every task, recurrence alone does not explain these gains, motivating the subspace interventions in Section 5.1.

Figure 6: Recurrent low-rank rollouts extrapolate smoothly beyond the training horizon.

Mean raw per-coordinate latent MSE across 1,024 disjoint 50-step logged trajectories spanning ten prediction steps at frameskip 5 in each model’s frozen encoder space without replanning or CEM. Fast-LeWM predicts directly from \boldsymbol{z}_{0} and the full action prefix and degrades sharply past step 30, whereas LeWM and L2WM roll out autoregressively. Slopes \gamma come from linear fits over raw steps 5–50, as detailed in Appendix B.

Open loop (%) \uparrow

TwoRoom

PushT

Reacher

Cube

Mean

PLDM

82.1\pm 1.5

73.5\pm 1.3

54.2\pm 2.4

52.7\pm 1.3

65.6\pm 0.8

LeWMSIGReg

69.2\pm 2.8

66.3\pm 1.0

55.0\pm 2.3

57.2\pm 1.0

61.9\pm 1.0

LeWMWEMReg

90.5\pm 1.8

88.7\pm 2.0

57.0\pm 3.1

60.7\pm 1.9

74.2\pm 1.3

Fast-LeWM

81.2\pm 0.3

54.5\pm 4.0

37.3\pm 2.5

59.0\pm 1.3

58.0\pm 1.8

SALT

98.3\pm 0.5

73.8\pm 2.8

57.0\pm 3.3

\mathbf{80.8\pm 1.3}

77.5\pm 0.6

L2WM

\mathbf{98.5\pm 0.8}

\mathbf{90.3\pm 2.4}

\mathbf{59.7\pm 2.0}

74.5\pm 1.0

\mathbf{80.8\pm 0.6}

Table 3: L2WM leads in ten-step open-loop planning across three training seeds.

Mean success rate \pm standard deviation in percent over the same open-loop solve without replanning.

Higher speed also pairs with stronger extrapolation beyond the five-step training horizon. On 1,024 disjoint 50-step logged trajectories per task, Figure 6 shows Fast-LeWM’s direct prefix predictor diverging sharply past step 30, whereas autoregressive rollouts grow linearly and L2WM achieves the lowest error slope on every task. Because raw MSE reflects encoder scale, Table 10 in Appendix B confirms that L2WM also maintains lower scale-normalized ten-step error than LeWM across all tasks. In ten-step open-loop planning without replanning, Table 3 shows L2WM reaching 80.8% mean success across three seeds, surpassing every baseline on average and widening its margin to 22.8 pp over Fast-LeWM and 6.6 pp over LeWMWEMReg. Oracle fitting on Cube further quantifies grouping capacity, with four heads at r=32 keeping missed energy at 5.9% versus 16.5% for eight heads and 0.1% ungrouped.

### S16 · 4.2 State Dimension and Update Rank

[原文定位](https://arxiv.org/html/2612.39633v1#S4.SS2)

Low-rank local updates ask whether a WM needs a high-dimensional state at all, since coordinates that barely change in one step can still govern later contact. To separate state capacity from update rank, we freeze each trained encoder, refit predictors in nested PCA subspaces of dimension d , and vary r independently under the same planning protocol, including a widened d=32 predictor matched in multiply-accumulate operations to d=192 at r=32 , as detailed in Appendix F.1.

Figure 7 confirms distinct roles for d and r . On PushT at d=192 , raising r from 8 to 32 lifts success substantially with smaller returns at r=64 in Figure 7(a). At matched computation and r=32 , Figure 7(b) shows d=192 improving PushT by 8.2 pp and Cube by 5.2 pp over d=32 , whereas TwoRoom and Reacher show no reliable difference with 95% intervals spanning zero. High-dimensional states alongside low-rank updates thus matter most when rich configuration governs contact.

Figure 7: State dimension and update rank play different roles.

(a) PushT planning success after refitting the predictor in nested PCA subspaces of a frozen encoder, averaging three training seeds on the same 200 cases, with blank cells denoting r>d . (b) Success difference between d=192 and d=32 at r=32 with predictor computation matched within 0.2%, where whiskers indicate paired 95% bootstrap intervals over episodes.

### S17 · 5.1 Role of Subspace Adaptation

[原文定位](https://arxiv.org/html/2612.39633v1#S5.SS1)

System-level benchmarks leave open whether adapting the update subspace aids planning independently of representation learning and sharpens action ranking among nearby outcomes (Zhang and Li, 2026). We isolate both effects by intervening on the update directions of a trained L2WM at fixed weights, encoder, and CEM search draws.

Endpoint variation expands rapidly beyond one step, as Table 11 in Appendix B shows that endpoint rank nearly doubles or more across all tasks in both L2WM and LeWM. Separate branches also require distinct bases by step five, with a TwoRoom branch’s own history missing 0.6% of fifth-step energy versus 15.6% for the initial basis and 20.5% for a sibling branch, mirroring Section 2.4 as rollouts diverge.

At fixed weights, we lock rollout updates to the initial projector P_{0} onto \operatorname{range}(U_{\psi}(\boldsymbol{h}_{0})) and also test a length-matched control rescaling each projected update in \mathbb{R}^{d} as \boldsymbol{v}_{\mathrm{fixed}}=\lVert\boldsymbol{v}\rVert\,P_{0}\boldsymbol{v}/\lVert P_{0}\boldsymbol{v}\rVert with denominator clamped at 10^{-12} , as detailed in Appendix D. The first step is unchanged, and later states diverge once directions are modified.

CEM success (%) \uparrow

TwoRoom

PushT

Reacher

Cube

Mean

Global, dense ( r )

97.5

81.0

79.0

71.5

82.3

Global, grouped ( r )

82.0

56.0

72.5

62.0

68.1

Start-fixed, projected

96.0

91.0

95.5

77.0

89.9

Start-fixed, length-matched

93.0

90.0

92.5

74.5

87.5

L2WM (adaptive)

97.0

97.0

96.0

83.5

93.4

Paired gain (pp)

4.0

7.0

3.5

9.0

5.9

95% interval

[1.5,7.0]

[3.5,11.0]

[-1.0,8.4]

[5.1,13.1]

[4.0,7.8]

Table 4: Planning improves when the update directions can adapt along a rollout.

Paired gains compare L2WM with the norm-preserving start-fixed control. The other three controls use direct projection.

Adapting the update directions raises mean planning success in Table 4 by 5.9 pp over the length-matched start-fixed control, improving every task with 54 paired episodes favoring adaptation versus 7 for fixed directions. Figure 9 in Appendix D shows paired rollouts where the start-fixed planner reaches the TwoRoom doorway or Cube block yet fails the turn or lift. With identical representations, weights, and step lengths, this gap isolates directional adaptation.

This benefit depends on the learned geometry. On TwoRoom, dense global projection slightly edges out L2WM in Table 4 because Table 9 in Appendix A shows L2WM’s sharing cost drops nearly to zero, aligning translations globally. On PushT, Reacher, and Cube, adaptive updates beat dense global projection by 12 to 17 pp, with Reacher gaining 17 pp despite a 1.8 pp missed-energy gap, showing variance retention alone does not capture action selection.

Metric (%)

Update

TwoRoom

PushT

Reacher

Cube

Mean

Near-goal pairs \uparrow

Fixed

74.6

67.4

78.2

60.1

70.1

Adaptive

81.0

69.6

79.3

61.8

72.9

Top-5 overlap \uparrow

Fixed

61.9

43.3

61.9

31.0

49.5

Adaptive

72.1

47.9

63.1

35.4

54.6

Relative regret \downarrow

Fixed

6.1

12.1

2.4

32.3

13.2

Adaptive

2.3

8.3

2.0

24.8

9.3

Table 5: Adapting the update directions improves five-step action ranking.

Ranking 224 sequences against 32 held-out goals at 96 states per task under identical weights with and without length-matched start-fixed projection.

To connect subspace adaptation to action ranking, note that for endpoints \boldsymbol{y},\boldsymbol{y}^{\prime} and goal \boldsymbol{g} , \lVert\boldsymbol{y}-\boldsymbol{g}\rVert^{2}-\lVert\boldsymbol{y}^{\prime}-\boldsymbol{g}\rVert^{2}=(\boldsymbol{y}-\boldsymbol{y}^{\prime})^{\top}(\boldsymbol{y}+\boldsymbol{y}^{\prime}-2\boldsymbol{g}) , so even a low-variance direction can flip near-goal rankings. Against encoded simulator outcomes on identical candidates and goals, where one-step predictions match, adaptation raises mean five-step top-5 overlap by 5.1 pp and lowers relative regret across all four tasks in Table 5, including among the 22 closest candidates.

Across initial states, \varepsilon_{\mathrm{path}} from Eq. (5) correlates with five-step top-5 gains on TwoRoom, PushT, and Cube, with Spearman \rho from 0.59 to 0.77, but not on Reacher at \rho=-0.15 . Equalizing candidate error lengths at fixed error directions reverses the mean top-5 advantage to -2.0 pp in Appendix F.3, showing adaptation improves ranking through both error magnitude and structure.

### S18 · 5.2 Decomposition of Remaining Prediction Error

[原文定位](https://arxiv.org/html/2612.39633v1#S5.SS2)

The low-rank structure separates subspace selection from coordinate prediction. Collecting centered ground-truth and predicted responses at state i in L2WM coordinates into Y_{i} and \hat{Y}_{i} , and letting P_{i} project orthogonally onto \operatorname{range}(U_{\psi}(\boldsymbol{h}_{t})) , Eq. (7) gives P_{i}\hat{Y}_{i}=\hat{Y}_{i} and orthogonality yields

\lVert Y_{i}-\hat{Y}_{i}\rVert_{F}^{2}=\lVert Y_{i}-P_{i}Y_{i}\rVert_{F}^{2}+\lVert P_{i}Y_{i}-\hat{Y}_{i}\rVert_{F}^{2}.

(9)

This basis-invariant split separates omitted response directions from within-subspace coordinate error. Table 6 confirms strong state dependence, as swapping subspaces across states sharply raises missed energy. Under true history, 71.0% to 92.2% of centered error lies inside the learned subspace, making coordinate error dominant, while Cube leaves room for better subspace selection.

### S19 · 5.3 Effect of Joint State-Action Coordinate Prediction

[原文定位](https://arxiv.org/html/2612.39633v1#S5.SS3)

Measure

TwoRoom

PushT

Reacher

Cube

Missed by best grouped basis

0.1

0.9

0.1

5.9

Missed by learned basis

0.7

6.8

0.3

21.1

Missed after swapping bases

33.5

67.3

60.1

66.7

Error inside the learned space

7.5

26.1

3.1

51.6

Total error

8.3

32.9

3.3

72.6

Share of error inside

91.3

79.3

92.2

71.0

Table 6: Most centered response error lies inside the learned update space.

Errors are percentages of response energy. The oracle grouped basis uses r/H directions per head. Swapping averages over 95 other states. The last row reports the fraction of total error due to within-subspace error.

Because coordinate error dominates Eq. (9), decoupling D_{\theta}(\boldsymbol{a}_{t}) from history could hurt planning. Freezing E_{\omega} and U_{\psi} , we compare refitted D_{\theta}(\boldsymbol{a}_{t})V_{\phi}(\boldsymbol{h}_{t})\boldsymbol{z}_{t} against a parameter-matched joint multilayer perceptron (MLP) g_{\eta}(\boldsymbol{h}_{t},\boldsymbol{a}_{t}) predicting all r coordinates together. In Table 12 in Appendix C, the joint MLP cuts one-step centered error substantially on both TwoRoom and PushT, yet fails to improve five-step PushT error and yields negligible planning changes of +1.0 pp on TwoRoom and -1.8 pp on PushT with 95% intervals spanning zero. Echoing findings that one-step fidelity poorly predicts planning (Cheung and He, 2026), joint conditioning offers no planning gain over parallel action precomputation.

### S20 · 6 Related Work

[原文定位](https://arxiv.org/html/2612.39633v1#S6)

Latent planners evaluate trajectories without pixel decoding (Hafner et al., 2019). Joint-embedding WMs (Assran et al., 2023; Assran et al., 2025) predict latent features on frozen (Zhou et al., 2024) or end-to-end encoders (Maes et al., 2026b), trading recurrent updates in LeWM against endpoint prediction in Fast-LeWM (Gao and Xu, 2026). Recent work studies action-relevant distinctions and why one-step fidelity diverges from planning (Qiu et al., 2026; Zeng et al., 2026; Cheung and He, 2026; Zhang and Li, 2026), which we complement by linking local geometry to fast recurrent dynamics.

Locally linear latent dynamics have long supported visual control (Watter et al., 2015; Banijamali et al., 2018; Zhang et al., 2019), alongside bilinear action modulation (Oh et al., 2015; Pariente et al., 2026) and operator-structured WMs such as LEON and SALT (Lu et al., 2026; Zhang et al., 2026). MuLO extends this lineage with a history-conditioned low-rank update subspace shared across candidate actions and a precomputed cross-head mixer tailored to parallel CEM.

Local PCA and reduced-order modeling approximate nonlinear dynamics via local subspaces (Kambhatla and Leen, 1997; Amsallem et al., 2012). Related WMs separate dynamics from static context in LRC-JEPA and DDP-WM (Huang et al., 2026; Yin et al., 2026), anchor residuals in AMODE (Nguyen et al., 2026), or use low-rank carriers (Liu and Chen, 2026). L2WM instead preserves the full recurrent state via a residual connection and restricts only the update.

### S21 · 7 Discussion and Limitations

[原文定位](https://arxiv.org/html/2612.39633v1#S7)

Our findings decouple state retention from choosing update directions and predicting coordinates inside them, while showing that missed energy tracks discarded response variance rather than goal-directed ranking. Global sharing cost overstates adaptation needs when trajectories stay inside one region, whereas joint training can nearly align transitions globally on TwoRoom yet yield large planning gaps from small missed-energy differences on Reacher. Together with error-length matching, this leaves open how to allocate update rank toward action-discriminative directions.

Our geometric study covers four simulated visual control benchmarks and measures response variance rather than intrinsic reachable manifold dimension. Although MuLO accommodates both mean displacement and action-dependent variation within its adaptive update subspace, a fixed rank budget may limit capacity in environments with more complex local dynamics, leaving how required update rank scales with environment complexity open.

### S22 · 8 Conclusion

[原文定位](https://arxiv.org/html/2612.39633v1#S8)

An effective WM need not tie state dimensionality to the dimensionality of its immediate dynamics. Counterfactual probes across four benchmarks show that action-induced latent responses occupy low-dimensional, state-dependent subspaces whose adaptation along a rollout governs planning accuracy. Factoring transitions into a history-conditioned low-rank update subspace and a parallel action mixer lets a recurrent WM retain rich state information, extrapolate beyond the training horizon, and accelerate sampling-based search.

### S23 · References

[原文定位](https://arxiv.org/html/2612.39633v1#bib)

Amsallem et al. (2012)

David Amsallem, Matthew J. Zahr, and Charbel Farhat.

Nonlinear Model Order Reduction Based on Local Reduced-Order Bases.

International Journal for Numerical Methods in Engineering, 92(10):891–916, 2012.

10.1002/nme.4371.

Assran et al. (2023)

Mahmoud Assran, Quentin Duval, Ishan Misra, Piotr Bojanowski, Pascal Vincent, Michael Rabbat, Yann LeCun, and Nicolas Ballas.

Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture.

In CVPR, 2023.

URL https://arxiv.org/abs/2301.08243.

Assran et al. (2025)

Mido Assran, Adrien Bardes, David Fan, Quentin Garrido, Russell Howes, Mojtaba Komeili, et al.

V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning.

arXiv:2506.09985, 2025.

Banijamali et al. (2018)

Ershad Banijamali, Rui Shu, Mohammad Ghavamzadeh, Hung Bui, and Ali Ghodsi.

Robust Locally-Linear Controllable Embedding.

In AISTATS, 2018.

URL https://arxiv.org/abs/1710.05373.

Cheung and He (2026)

Joshua Cheung and Zhang He.

One-Step Prediction Fidelity Is a Poor Proxy for Planning Performance in JEPA World Models.

arXiv:2610.19375, 2026.

Chi et al. (2023)

Cheng Chi, Zhenjia Xu, Siyuan Feng, Eric Cousineau, Yilun Du, Benjamin Burchfiel, Russ Tedrake, and Shuran Song.

Diffusion Policy: Visuomotor Policy Learning via Action Diffusion.

arXiv:2303.04137, 2023.

de Boer et al. (2005)

Pieter-Tjerk de Boer, Dirk P. Kroese, Shie Mannor, and Reuven Y. Rubinstein.

A Tutorial on the Cross-Entropy Method.

Annals of Operations Research, 134:19–67, 2005.

10.1007/s10479-005-5724-z.

Dosovitskiy et al. (2021)

Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, et al.

An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale.

In ICLR, 2021.

URL https://arxiv.org/abs/2010.11929.

Fan (1949)

Ky Fan.

On a Theorem of Weyl Concerning Eigenvalues of Linear Transformations I.

Proceedings of the National Academy of Sciences, 35(11):652–655, 1949.

10.1073/pnas.35.11.652.

Fang et al. (2026)

Ke Fang, Yupu Yao, and Lu Cheng.

ATLAS: Aligned Transport of Latent Structure for Reliable World Model Planning.

arXiv:2609.36333, 2026.

Gao and Xu (2026)

Yuntian Gao and Xiangyu Xu.

Fast LeWorldModel.

arXiv:2606.26217, 2026.

Hafner et al. (2019)

Danijar Hafner, Timothy Lillicrap, Ian Fischer, Ruben Villegas, David Ha, Honglak Lee, and James Davidson.

Learning Latent Dynamics for Planning from Pixels.

In ICML, 2019.

URL https://arxiv.org/abs/1811.04551.

Huang et al. (2026)

Luzhe Huang, Lei Chu, Jingyi Liang, and Yuhuan Zhao.

LRC-JEPA: Disentangling Dynamics and Residual Context for Efficient World Models.

arXiv:2609.34375, 2026.

Jolliffe and Cadima (2016)

Ian T. Jolliffe and Jorge Cadima.

Principal component analysis: a review and recent developments.

Philosophical Transactions of the Royal Society A, 374(2065):20150202, 2016.

10.1098/rsta.2015.0202.

Kambhatla and Leen (1997)

Nandakishore Kambhatla and Todd K. Leen.

Dimension Reduction by Local Principal Component Analysis.

Neural Computation, 9(7):1493–1516, 1997.

10.1162/neco.1997.9.7.1493.

Kolouri et al. (2018)

Soheil Kolouri, Phillip E. Pope, Charles E. Martin, and Gustavo K. Rohde.

Sliced-Wasserstein Autoencoder: An Embarrassingly Simple Generative Model.

arXiv:1804.01947, 2018.

LeCun (2022)

Yann LeCun.

A Path Towards Autonomous Machine Intelligence.

OpenReview, 2022.

Version 0.9.2.

Liu and Chen (2026)

Yang Liu and Yuming Chen.

Low-Rank Dynamics-Effective Latent Carriers for Counterfactual Rollout in Learned World Models.

arXiv:2608.15156, 2026.

Lu et al. (2026)

Xiaoxiao Lu, Jiahao Shi, Yunlong Dong, and Ye Yuan.

LEON: Operator-Structured Latent Evolution for World Modeling.

arXiv:2608.27259, 2026.

Lynch and Park (2017)

Kevin M. Lynch and Frank C. Park.

Modern Robotics: Mechanics, Planning, and Control.

Cambridge University Press, 2017.

URL https://modernrobotics.northwestern.edu/chapters/chapter5/.

Maes et al. (2026a)

Lucas Maes, Quentin Le Lidec, Luiz Facury, Nassim Massaudi, Ayush Chaurasia, Francesco Capuano, et al.

stable-worldmodel: A Platform for Reproducible World Modeling Research and Evaluation.

arXiv:2605.21800, 2026a.

Maes et al. (2026b)

Lucas Maes, Quentin Le Lidec, Damien Scieur, Yann LeCun, and Randall Balestriero.

LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels.

arXiv:2603.19312, 2026b.

Nguyen et al. (2026)

Le-Tuan Nguyen, Minh-Duong Nguyen, and Dung D. Le.

AMODE: Action-Grounded Motion Decomposition for Efficient Visual World Models.

arXiv:2612.15008, 2026.

Oh et al. (2015)

Junhyuk Oh, Xiaoxiao Guo, Honglak Lee, Richard Lewis, and Satinder Singh.

Action-Conditional Video Prediction using Deep Networks in Atari Games.

In NeurIPS, 2015.

URL https://arxiv.org/abs/1507.08750.

Oquab et al. (2024)

Maxime Oquab, Timothée Darcet, Théo Moutakanni, Huy Vo, Marc Szafraniec, Vasil Khalidov, et al.

DINOv2: Learning Robust Visual Features without Supervision.

Transactions on Machine Learning Research, 2024.

URL https://arxiv.org/abs/2304.07193.

Pariente et al. (2026)

Antonio Pariente, Ignacio Boero, Nikolai Matni, and Alejandro Ribeiro.

Bilinear World Models: Learning Representations with Structured Dynamics for Efficient Control.

arXiv:2609.36305, 2026.

Park et al. (2025)

Seohong Park, Kevin Frans, Benjamin Eysenbach, and Sergey Levine.

OGBench: Benchmarking Offline Goal-Conditioned RL.

In ICLR, 2025.

URL https://arxiv.org/abs/2410.20092.

Peyré and Cuturi (2018)

Gabriel Peyré and Marco Cuturi.

Computational Optimal Transport.

arXiv:1803.00567, 2018.

Pinneri et al. (2020)

Cristina Pinneri, Shambhuraj Sawant, Sebastian Blaes, Jan Achterhold, Joerg Stueckler, Michal Rolinek, and Georg Martius.

Sample-efficient Cross-Entropy Method for Real-time Planning.

arXiv:2008.06389, 2020.

Qiu et al. (2026)

Jiabin Qiu, Zixuan Chen, Hongye Cao, Jieqi Shi, Jing Huo, and Yang Gao.

AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control.

arXiv:2609.30264, 2026.

Sobal et al. (2025)

Uladzislau Sobal, Wancong Zhang, Kyunghyun Cho, Randall Balestriero, Tim G. J. Rudner, and Yann LeCun.

Learning from reward-free offline data: A case for planning with latent dynamics models.

In Advances in Neural Information Processing Systems, volume 38, 2025.

Tassa et al. (2018)

Yuval Tassa, Yotam Doron, Alistair Muldal, Tom Erez, Yazhe Li, Diego de Las Casas, et al.

DeepMind Control Suite.

arXiv:1801.00690, 2018.

Touvron et al. (2021)

Hugo Touvron, Matthieu Cord, Matthijs Douze, Francisco Massa, Alexandre Sablayrolles, and Hervé Jégou.

Training data-efficient image transformers & distillation through attention.

In ICML, pages 10347–10357, 2021.

URL https://proceedings.mlr.press/v139/touvron21a.html.

Watter et al. (2015)

Manuel Watter, Jost Tobias Springenberg, Joschka Boedecker, and Martin Riedmiller.

Embed to Control: A Locally Linear Latent Dynamics Model for Control from Raw Images.

In NeurIPS, 2015.

URL https://arxiv.org/abs/1506.07365.

Yin et al. (2026)

Shicheng Yin, Kaixuan Yin, Weixing Chen, Yang Liu, Guanbin Li, and Liang Lin.

DDP-WM: Disentangled Dynamics Prediction for Efficient World Models.

arXiv:2602.01780, 2026.

Zeng et al. (2026)

Xi Zeng, Haojie Ren, Ziying Song, Yuanbo Nie, and Ross Drummond.

PhyLatent: Learning Dynamics-Relevant Representations for JEPA World Models.

arXiv:2608.05720, 2026.

Zhang et al. (2026)

Boyuan Zhang, Yingjun Du, Xiantong Zhen, and Ling Shao.

Beyond One-Step Accuracy: State-Affine Latent Transition for Reliable Visual Planning.

arXiv:2609.33595, 2026.

Zhang et al. (2019)

Marvin Zhang, Sharad Vikram, Laura Smith, Pieter Abbeel, Matthew Johnson, and Sergey Levine.

SOLAR: Deep Structured Representations for Model-Based Reinforcement Learning.

In ICML, pages 7444–7453, 2019.

URL https://proceedings.mlr.press/v97/zhang19m.html.

Zhang and Li (2026)

Zhengshu Zhang and Zhiyuan Li.

Do Latent World Models Really Select the Right Actions?

arXiv:2609.05461, 2026.

Zhou et al. (2024)

Gaoyue Zhou, Hengkai Pan, Yann LeCun, and Lerrel Pinto.

DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning.

arXiv:2411.04983, 2024.

### S24 · A.1 Counterfactual Simulator Probes and Dimension Estimates

[原文定位](https://arxiv.org/html/2612.39633v1#A1.SS1)

We measure local latent geometry in TwoRoom, PushT, Reacher, and single-object Cube (Maes et al., 2026b; Maes et al., 2026a; Chi et al., 2023; Tassa et al., 2018; Park et al., 2025). For each task, we shuffle episodes with at least 32 frames, sample one reset state from each of the first 96 episodes, and restore simulator positions and velocities before executing 256 valid five-control action blocks drawn from other episodes. Figure 8 visualizes the first reset state, successor pixel variance, and held-out subspace measurements.

Figure 8: Local and shared response geometry across four simulators.

Pixel variance across 256 successors is scaled separately by task using a power of 0.69 for visibility. Curves report held-out missed energy and the minimum shared rank needed to match a local basis, granting the shared basis access to test outcomes. Markers indicate the configured local rank r .

A single observed transition cannot establish low-rank action responses because for any nonzero state \boldsymbol{z} and displacement \boldsymbol{x} , the rank-one map \boldsymbol{x}\boldsymbol{z}^{\top}/\lVert\boldsymbol{z}\rVert^{2} sends \boldsymbol{z} to \boldsymbol{x} exactly. We therefore compute global state covariance from 2,048 centered embeddings drawn from disjoint episodes, and estimate local covariance at reset state i from the matrix Y_{i}\in\mathbb{R}^{d\times m} of centered displacements across m probed actions as C_{i}=\frac{1}{m}Y_{i}Y_{i}^{\top} . With K_{r}(C) denoting the sum of the r largest eigenvalues of C , we define

r_{95}(C)=\min\{r:K_{r}(C)\geq 0.95\operatorname{tr}C\},

averaging local dimensions across the 96 reset states per task. The pooled response covariance averages the state-centered covariances rather than centering successor states globally. For Figure 1, we fit a shared two-dimensional PCA plane on 128 pose-centered responses from each of the first three Reacher poses and plot the remaining 128 held-out responses per pose.

### S25 · A.2 Held-Out Subspaces, Mean Displacement, and Representations

[原文定位](https://arxiv.org/html/2612.39633v1#A1.SS2)

To avoid overfitting to probed actions, we fit each local rank- r projector P_{i} on the first 128 actions and evaluate it on the covariance C_{i}^{\prime} of the remaining 128 actions. Granting the shared basis oracle access to held-out responses, we compute the minimum shared rank matching local variance retention,

w^{\star}=\min\left\{w:\ \mathcal{T}_{w}(\mathbb{E}_{i}C_{i}^{\prime})\leq\mathbb{E}_{i}\operatorname{tr}\big((I-P_{i})C_{i}^{\prime}\big)\right\}.

At r=32 , local bases outperform the rank-matched shared basis at all 384 reset states and miss at most 3.8% of response energy in every task. Table 7 confirms the same result under reversed splits and when evaluating bases fitted on all 256 logged blocks against 256 uniform random blocks in [-1,1] . On the 128/128 splits, comparing a p -dimensional local subspace against per-state affine regression from the p -dimensional control vector separates response rank from linear action predictability. For basis transfer in Figure 2(c), we compare a projector from the visually nearest initial embedding against the average over 48 opposite-parity donors using 4,000 bootstrap resamples over states and held-out actions, where the lower 95% bound on the local advantage exceeds 27 pp across tasks.

Test

Measure

TwoRoom

PushT

Reacher

Cube

Uniform actions

Local error

0.8

2.0

<0.1

3.7

Shared error

49.3

35.8

31.3

51.6

Logged actions

Action dimension p

10

10

10

25

Projection error

25.9

3.7

0.2

5.7

Affine prediction error

87.0

52.2

31.6

83.2

Shared width

Original split

89

92

139

96

Reversed split

88

94

104

99

Table 7: Local subspaces generalize to uniformly sampled actions.

Missed energy is reported as a percentage of response variance. Uniform-action tests use r directions, and logged-action comparisons use p directions where p is the dimension of an action block. Shared widths match r local directions.

Because MuLO confines the full residual update to a rank- r subspace, Table 8 evaluates how well centered local subspaces and learned L2WM update subspaces capture mean displacement across the 96 reset states per task. Rank-32 local PCA subspaces fitted strictly to centered responses capture 98.37% to 99.99% of held-out mean-displacement energy in LeWM and 99.80% to 99.98% in L2WM. In learned L2WM update subspaces, mean displacement accounts for 15.18% to 24.13% of total update energy, yet the learned subspaces capture 91.38% to 99.81% of it and miss at most 1.80% of total energy on the mean, so full projection loss remains at or below centered projection loss, consistent with Table 6.

Metric (%)

TwoRoom

PushT

Reacher

Cube

Local PCA subspaces

Mean capture (LeWM)

98.37

99.76

99.99

99.69

Mean capture (L2WM)

99.98

99.80

99.98

99.86

Learned update subspaces (L2WM)

Mean share of total energy

24.13

19.74

15.18

20.86

Mean capture

99.81

95.05

99.61

91.38

Missed mean energy

0.04

0.98

0.06

1.80

Centered projection loss

0.72

6.83

0.26

21.07

Full projection loss

0.59

6.46

0.28

18.47

Table 8: Mean displacement lies largely within local response subspaces.

The upper block evaluates rank-32 subspaces fitted to centered responses using 128 actions and tested on 128 held-out actions. The lower block evaluates the learned update subspaces of L2WM using all 256 actions. Results are aggregated over 96 simulator states per task.

Table 9 repeats the held-out counterfactual comparison across seven representations on identical images and actions. The RGB baseline applies a fixed Gaussian projection to 192 dimensions over 4\times 4 patch means, Random ViT uses an untrained L2WM backbone, and DINOv2 ViT-S/14 (Oquab et al., 2024) and LeWM CLS use 384- and 192-dimensional class tokens.

Representation

TwoRoom

PushT

Reacher

Cube

RGB

25.6

33.8

42.7

18.7

Random ViT

0.1

1.5

0.9

-0.4

DINOv2

3.3

9.3

11.8

9.3

LeWM CLS

5.3

8.5

4.9

9.7

LeWM

46.1

30.9

30.1

46.9

Fast-LeWM

23.4

28.1

12.5

18.9

L2WM

0.1

11.9

1.8

25.1

Table 9: The learned representation shapes the benefit of local subspaces.

Entries report shared minus local missed energy (pp) on held-out actions at rank r .

### S26 · B.1 Architecture and Optimization

[原文定位](https://arxiv.org/html/2612.39633v1#A2.SS1)

Under the main configuration from Section 4, we set d=192 , r=32 , H=4 , L=3 , K=5 , each head reads r/H=8 features from d/H=48 channels and writes back into the same group, reducing residual multiply-accumulate operations from d^{2}=36{,}864 to 2dr/H+r^{2}=4{,}096 . The visual encoder is a 12-layer ViT-Tiny on ImageNet-normalized 224\times 224 images followed by a projection.

The history vector \boldsymbol{h}_{t}\in\mathbb{R}^{Ld} concatenates L=3 states, padded at rollout boundaries by repeating \boldsymbol{z}_{0} . Both U_{\psi} and V_{\phi} use an Ld\to d\to dr/H MLP with a fused first projection. The action encoder D_{\theta} maps the flattened five-control block through a SiLU hidden layer into an r\times r matrix scaled by 4/(r\sqrt{d}) , with zero-initialized output weights and biases so training starts at the identity map. We train encoder and predictor jointly for ten epochs with WEMReg weight \lambda=3 on 90% of episode starts with at least one five-control block, AdamW with linear warmup to peak learning rate 5\times 10^{-5} , cosine decay, weight decay 10^{-3} , gradient-norm clipping at 1.0.

### S27 · B.2 WEMReg

[原文定位](https://arxiv.org/html/2612.39633v1#A2.SS2)

In each batch, WEMReg samples 1,024 uniform unit directions on the sphere and reuses them across rollout frames. For one frame and direction, let \boldsymbol{x} be the sorted projections of the B batch embeddings and let b_{j}=B\int_{(j-1)/B}^{j/B}\Phi^{-1}(u)\,du ( j=1,\ldots,B ) be the interval mean quantiles of the standard Gaussian CDF \Phi . The closed-form squared Wasserstein-2 distance is (Peyré and Cuturi, 2018; Fang et al., 2026)

W_{2}^{2}=\operatorname{MSE}(\boldsymbol{x},\boldsymbol{b})+1-\lVert\boldsymbol{b}\rVert^{2}/B,

averaged across directions and all rollout frames including the initial embedding.

### S28 · B.3 Oracle Grouped Bases and Learned Subspaces

[原文定位](https://arxiv.org/html/2612.39633v1#A2.SS3)

For Table 6, we compute orthonormal bases for \operatorname{range}(U_{\psi}(\boldsymbol{h}_{t})) via thin QR factorization across the 96 reset states per task. For a block-diagonal rank- r projector P_{i}=\operatorname{diag}(P_{i,1},\ldots,P_{i,H}) with per-head rank r/H and covariance diagonal blocks C_{i}^{(hh)} , we have \operatorname{tr}(P_{i}C_{i})=\sum_{h=1}^{H}\operatorname{tr}(P_{i,h}C_{i}^{(hh)}) , so the oracle grouped basis takes the leading r/H eigenvectors of each diagonal block. All squared energies in Table 6 are aggregated across states and 256 centered actions before forming ratios, and the coordinate error share equals the coordinate-error term in Eq. (9) divided by total centered response error.

### S29 · B.4 Open-Loop Prediction and Multi-Step Rollout Extrapolation

[原文定位](https://arxiv.org/html/2612.39633v1#A2.SS4)

We evaluate open-loop logged-trajectory prediction on N=1{,}024 trajectories drawn from disjoint episodes per environment using identical observations and logged real actions across models over 50 raw environment steps, with only the initial observation provided and no CEM search. LeWM and L2WM roll out autoregressively via \hat{\boldsymbol{z}}_{t+1}=F(\hat{\boldsymbol{h}}_{t},\boldsymbol{a}_{t}) , whereas Fast-LeWM predicts each future state directly from the initial embedding and full action prefix via \hat{\boldsymbol{z}}_{k}=F(\boldsymbol{z}_{0},\boldsymbol{a}_{0:k-1}) , isolating prefix-length extrapolation beyond the five-step training horizon. For Figure 6, each model encodes the true future observations with its own frozen encoder E and we compute raw per-coordinate latent MSE

\mathcal{E}(k)=\frac{1}{Nd}\sum_{i=1}^{N}\lVert\hat{\boldsymbol{z}}_{k}^{(i)}-E(\boldsymbol{o}_{k}^{(i)})\rVert^{2},\qquad N=1{,}024,\ d=192.

We fit \mathcal{E}(t)\approx\gamma t+b by least squares across the ten prediction times t\in\{5,10,\ldots,50\} to obtain the mean error growth rate \gamma per raw step, giving 0.00118 , 0.00438 , 0.00567 , and 0.00093 for LeWM, 0.01452 , 0.04206 , 0.02964 , and 0.01968 for Fast-LeWM, and 0.00034 , 0.00180 , 0.00192 , and 0.00043 for L2WM on Cube, TwoRoom, PushT, and Reacher. Because raw MSE depends on each encoder’s latent scale, Table 10 also reports static-normalized error \epsilon_{T}=\operatorname{MSE}(\hat{\boldsymbol{z}}_{T},\boldsymbol{z}_{T})/\operatorname{MSE}(\boldsymbol{z}_{0},\boldsymbol{z}_{T}) averaged over trajectories and coordinates, where Reacher’s relative error falls between steps five and ten as the static denominator grows.

TwoRoom

PushT

Reacher

Cube

Model and metric

1

5

10

1

5

10

1

5

10

1

5

10

LeWM, relative

4.7

7.7

13.1

4.2

4.8

13.3

14.5

8.4

7.6

1.6

3.0

4.4

L2WM, relative

3.8

3.0

4.9

4.0

1.8

5.1

11.2

4.5

3.7

1.9

0.7

1.3

L2WM, MSE

0.022

0.056

0.103

0.006

0.024

0.094

0.027

0.045

0.051

0.005

0.009

0.020

Table 10: Logged-trajectory prediction at five and ten steps.

Columns report horizons in model steps. Relative error is 100\epsilon_{T} , and MSE averages across the 192 latent coordinates.

To track multi-step endpoint rank across branches from one start, we extend each five-control probe by 20 subsequent controls from its source episode, compute r_{95} over the 256 endpoints every five controls, and compare uncentered fifth-step missed energy across own, initial, and the other 255 sibling histories, summarized in Table 11.

Model

Measure

TwoRoom

PushT

Reacher

Cube

LeWM

Rank at step 1

18.4

5.2

4.5

13.6

Rank at step 5

43.6

15.9

16.5

27.9

L2WM

Rank at step 1

4.4

4.2

3.1

8.6

Rank at step 5

10.4

11.3

7.6

16.1

Table 11: Endpoint covariance acquires more directions over time.

Effective ranks are averaged over the 96 reset states per task at step one and step five.

### S30 · Appendix C Coefficient Prediction in the Same Learned Space

[原文定位](https://arxiv.org/html/2612.39633v1#A3)

For Section 5.3, we freeze E_{\omega} and U_{\psi} and compare the factorized product D_{\theta}(\boldsymbol{a}_{t})V_{\phi}(\boldsymbol{h}_{t})\boldsymbol{z}_{t} against a joint MLP g_{\eta}(\boldsymbol{h}_{t},\boldsymbol{a}_{t}) fusing history. Both initialize to zero residual and have 1.20M trainable parameters. On disjoint splits of 4,096 training, 512 validation, and 1,024 test episodes, both train for 3,200 AdamW steps, tuning peak learning rate over \{3\times 10^{-4},10^{-3}\} on seed 17 and reusing it on seeds 43 and 79 with lowest-validation-error checkpoints, as Table 12 reports. Paired CEM evaluation averages each episode’s outcome across the three seeds before bootstrapping. Across 10.8 million TwoRoom factorized candidate rollouts, 23 produce nonfinite costs and receive infinite cost, while all selected plans are finite.

TwoRoom

PushT

Model

1-step error \downarrow

5-step error \downarrow

Success \uparrow

1-step error \downarrow

5-step error \downarrow

Success \uparrow

Product

10.6

4.1

96.8

39.3

2.8

93.8

Joint MLP

5.5

3.5

97.8

25.6

3.0

92.0

Training seed

17

43

79

17

43

79

Product

97.0

97.0

96.5

94.5

91.5

95.5

Joint MLP

98.5

98.0

97.0

92.5

93.0

90.5

Gain (pp)

1.0 [-0.2,\,2.5]

-1.8 [-4.5,\,0.7]

Table 12: Joint conditioning improves one-step response prediction, but not consistently planning.

Top rows report mean one-step centered response error from Eq. (9), five-step relative error, and planning success (%) over three fits. Bottom rows report success by training seed and paired 95% intervals for the gain over the factorized product.

### S31 · D.1 Evaluation Protocol and Success Criteria

[原文定位](https://arxiv.org/html/2612.39633v1#A4.SS1)

Each of the 200 paired planning episodes per task sets the goal 25 controls ahead of the initial state and retains the training marker in PushT. In Reacher, we correct a small systematic rendering offset against stored dataset frames by estimating a rounded median per-pixel RGB offset over 32 stored-and-rendered pairs and applying it wherever at least 24 pairs agree, clipping to valid RGB bounds. Controls are standardized with dataset statistics. Each CEM iteration evaluates 300 unclipped sequences, retaining the current mean as one candidate, using paired Gaussian draws across PLDM (Sobal et al., 2025), both LeWM variants (Maes et al., 2026b; Fang et al., 2026), Fast-LeWM (Gao and Xu, 2026), SALT (Zhang et al., 2026), and L2WM, refits each coordinate independently to the top 30 elites, and executes the unstandardized final mean. Tables 2 and 3 average across three training seeds, while the fixed-weight interventions and single-seed diagnostics in Tables 13 and 14 evaluate the primary seed. An episode succeeds if the physical state satisfies its threshold at any step during controls 1–50, namely goal distance below 16 pixels in TwoRoom, combined Euclidean position error below 40 with wrapped angle error below \pi/9 in PushT, absolute joint error below 0.075 rad in both Reacher joints, and 3D block distance at most 0.04 m in Cube.

### S32 · D.2 Fixed-Space Intervention Controls

[原文定位](https://arxiv.org/html/2612.39633v1#A4.SS2)

The global projection controls in Table 4 use leading eigenspaces of the uncentered second moment over 40,960 ground-truth increments from 4,096 disjoint episodes, retaining the top r eigenvectors or top r/H per diagonal block. Unlike the centered covariances in Section 2, these uncentered second moments retain the mean displacement to match the full residuals modified during intervention. The start-fixed control holds the initial update subspace projector P_{0} constant along each rollout. Its length-matched variant in Section 5.1 rescales each projected update in the full d -dimensional latent space rather than per head as

\boldsymbol{v}_{\mathrm{fixed}}=\frac{\lVert\boldsymbol{v}\rVert}{\max\{\lVert P_{0}\boldsymbol{v}\rVert,\,\delta\}}P_{0}\boldsymbol{v},\qquad\delta=10^{-12},

so an exactly zero projection yields a zero update while \lVert P_{0}\boldsymbol{v}\rVert\geq 10^{-12} preserves the original update norm. Figure 9 illustrates paired rollouts under adaptive and length-matched start-fixed directions on TwoRoom and Cube.

Figure 9: Paired examples of planning with fixed and adaptive update directions.

Both planners use paired search draws. TwoRoom paths end at first hit or timeout. Among Cube cases where only adaptation succeeds, the example shows the earliest hit staying within 4 cm through step 50. Frames show steps 0 and 25. Across tasks, 54 cases favor adaptation and 7 favor fixed directions.

### S33 · D.3 Statistical Comparisons, Replanning, and Runtime

[原文定位](https://arxiv.org/html/2612.39633v1#A4.SS3)

Paired confidence intervals use 10,000 stratified bootstrap resamples of episodes within each task, weighting tasks equally. Across 7.2 million open-loop candidate evaluations, 134 nonfinite scores are assigned infinite cost, and all 800 selected plans have finite scores. At a matched budget of 90,000 model transitions, Table 13 and Figure 10 compare one ten-step open-loop solve against two five-step replanned solves, where replanning improves mean success by 12.0 pp with a paired 95% confidence interval from 9.6 to 14.4 pp, with 72 of the 96 net additional successes on Reacher.

Protocol

Model

TwoRoom

PushT

Reacher

Cube

First 25 controls

LeWM

77.0

88.5

59.5

62.5

Fast-LeWM

85.0

92.5

64.0

64.5

L2WM

95.5

95.0

61.5

83.5

50 controls, open loop

L2WM

99.0

93.0

60.0

73.5

50 controls, replan

L2WM

97.0

97.0

96.0

83.5

Outside goal at start

Cases

187

196

197

126

LeWM

82.4

92.3

90.4

42.1

Fast-LeWM

86.6

94.9

95.4

46.8

L2WM

96.8

96.9

95.9

73.8

Table 13: Replanning improves robustness at an equal transition budget.

Success rates (%) after one plan and after 50 controls with or without replanning. Two shorter solves gain 36 pp on Reacher and lose 2 pp on TwoRoom.

Figure 10: Illustrative Reacher failures at equal transition budgets.

Maximum absolute joint error versus control step, with dots marking first hits. Among 73 replan-only successes, 45 first succeed after replanning at step 25. The examples show the first such case and the sole reverse case. Both strategies succeed on 119 starts and fail on seven.

Wall-clock latencies are timed on one NVIDIA A100 GPU after three warm-up solves, measuring synchronized search from cached embeddings through plan generation. Table 14 separates action encoding and prediction via CUDA events in a replay alongside total latency including image encoding.

TwoRoom

PushT

Reacher

Cube

Model

Action

Predict

Other

Action

Predict

Other

Action

Predict

Other

Action

Predict

Other

LeWM

9.4

556.5

4.7

9.8

560.6

0.5

9.5

561.4

3.1

9.8

560.8

3.5

Fast-LeWM

49.2

86.9

7.7

48.8

86.2

8.3

49.1

85.8

9.0

49.0

86.4

9.5

L2WM

8.9

42.5

6.7

9.2

43.0

6.4

9.3

43.2

7.5

9.3

43.5

7.6

Model

Image

Solve

Total

Image

Solve

Total

Image

Solve

Total

Image

Solve

Total

LeWM

9.6

570.5

580.1

9.9

570.9

580.7

10.0

574.0

584.0

10.3

574.0

584.3

Fast-LeWM

9.7

143.8

153.5

9.8

143.3

153.1

10.4

143.9

154.3

11.6

144.9

156.5

L2WM

9.7

58.1

67.8

9.8

58.7

68.4

10.4

60.0

70.3

11.1

60.3

71.4

Solves

TwoRoom

PushT

Reacher

Cube

LeWM

249

252

219

279

Fast-LeWM

230

226

215

269

L2WM

207

239

210

227

Table 14: Runtime decomposition.

All times are in ms. Action and Predict use CUDA events in a separate replay. Other includes search and timing differences. Total includes image encoding. Final rows report the number of timed solves.

### S34 · E.1 Proof of Proposition 1

[原文定位](https://arxiv.org/html/2612.39633v1#A5.SS1)

The sharing cost in Eq. (3) equals the minimum over rank- r orthogonal projectors P of \mathbb{E}_{i}[K_{r}(C_{i})-\operatorname{tr}(PC_{i})] , vanishing if and only if a common projector is optimal almost surely.

### S35 · Proof.

[原文定位](https://arxiv.org/html/2612.39633v1#A5.SS1.2)

Set R_{i}=(\tau_{i}I-C_{i})_{+} . Then C_{i}=\tau_{i}I+S_{i}-R_{i} and K_{r}(C_{i})=r\tau_{i}+\operatorname{tr}S_{i} . For any rank- r orthogonal projector P with P^{\perp}=I-P ,

K_{r}(C_{i})-\operatorname{tr}(PC_{i})=\operatorname{tr}(P^{\perp}S_{i})+\operatorname{tr}(PR_{i}).

Averaging over states and minimizing over P , the directional loss \mathbb{E}_{i}\operatorname{tr}(P^{\perp}S_{i}) achieves minimum \mathcal{T}_{r}(\mathbb{E}_{i}S_{i}) while \mathbb{E}_{i}\operatorname{tr}(PR_{i})\in[0,r\,\mathbb{E}_{i}\tau_{i}] for every P , establishing both bounds.

∎

### S36 · Proof.

[原文定位](https://arxiv.org/html/2612.39633v1#A5.SS2.2)

Start at \boldsymbol{z}_{0}=\boldsymbol{e}_{1} and set x=\boldsymbol{e}_{1}^{\top}\boldsymbol{z} , where \boldsymbol{e}_{1} is the first standard basis vector in \mathbb{R}^{d} . Define f_{j}(a)=\sqrt{2/d}\sin(2\pi ja) for 1\leq j\leq d and collect these components in \boldsymbol{f}(a) . At both steps, for x>0 , apply

\boldsymbol{z}^{\prime}=\boldsymbol{z}+\boldsymbol{u}(\boldsymbol{z})\,a\,\boldsymbol{e}_{1}^{\top}\boldsymbol{z},\qquad\boldsymbol{u}(\boldsymbol{z})=\frac{(2-x)\boldsymbol{e}_{1}+\boldsymbol{f}(x-1)}{x}.

The residual operator a\boldsymbol{u}(\boldsymbol{z})\boldsymbol{e}_{1}^{\top} has rank at most one. Drawing a\sim\mathrm{Uniform}[0,1] at step one gives \boldsymbol{z}_{1}=(1+a)\boldsymbol{e}_{1} , and applying fixed action 1 at step two gives \boldsymbol{z}_{2}=2\boldsymbol{e}_{1}+\boldsymbol{f}(a) . Orthogonality and zero mean of the sine functions on [0,1] yield \operatorname{Cov}(\boldsymbol{z}_{2})=I_{d}/d .

∎

Figure 11: Endpoint covariance in Proposition 2.

For d=2 , dots mark equally spaced first actions. Projecting the endpoints onto one fixed axis gives rank-one covariance (a). With a moving direction, no line contains the endpoint curve (b), and its covariance has rank two.

As Figure 11 illustrates, the endpoints in Proposition 2 trace a one-dimensional curve despite having full-rank covariance, separating local update rank from the affine span of multi-step outcomes.

### S37 · F.1 State Dimension and Update Rank

[原文定位](https://arxiv.org/html/2612.39633v1#A6.SS1)

From each trained L2WM encoder and projection head, we estimate training principal components on the 192-dimensional embeddings, keep the leading d directions, and apply a fixed orthogonal rotation plus scalar normalization. The d=192 condition uses the same rotation without truncation, and both prediction and goal evaluation operate solely on the retained coordinates. We sweep d\in\{32,64,128,192\} and r\in\{8,16,32,64\} ( r\leq d ) with H=4 , L=3 , and action hidden width 768 on disjoint splits of 4,096 training, 512 validation, and 1,024 test episodes. Fresh predictors minimize normalized five-step squared error via AdamW for 1,024 steps, selecting lowest-validation-error checkpoints independently of Table 2.

In the standard sweep, state-conditioned branches have width 192. At r=32 , widening the d=32 branch to 1,152 matches trainable parameters and multiply-accumulate operations per transition. We evaluate all feasible (d,r) pairs on PushT and the compute-matched pair across all four tasks over three seeds on the 200 paired episodes, averaging outcomes across seeds before 5,000 bootstrap episode resamples, as listed in Table 15. Widening the compressed PushT predictor raises success from 73.7% to 79.0%, leaving an 8.2 pp full-state gain across all seeds, while restricting Cube to starts outside the goal region raises the gain from 5.2 to 8.2 pp. On PushT, marginal gains taper at higher capacities, adding 0.7 pp with a 95% interval from -1.8 to 3.2 pp from d=128 to 192 at r=32 and 2.2 pp with a 95% interval from -0.5 to 5.0 pp from r=32 to 64 at d=192 .

CEM success (%) \uparrow

TwoRoom

PushT

Reacher

Cube

d=32,\ r=32 (matched, width 1,152)

96.5

79.0

87.0

80.7

d=192,\ r=32 (width 192)

95.8

87.2

85.2

85.8

Paired gain (pp)

-0.7

8.2

-1.8

5.2

95% interval

[-1.7,0.2]

[4.2,12.2]

[-5.5,2.0]

[2.3,8.2]

Table 15: The benefit of retaining the full state depends on the task.

Both predictors use rank-32 updates and matched computation (within 0.2% MACs). Gains are computed before rounding.

### S38 · F.2 Controlled Subspace Rotation

[原文定位](https://arxiv.org/html/2612.39633v1#A6.SS2)

For state \boldsymbol{z}_{t}=(x_{t},y_{t},w_{t})^{\top}\in\mathbb{R}^{3} and action \boldsymbol{a}_{t}=(u_{t},v_{t})^{\top}\in[-1,1]^{2} , the transition \boldsymbol{z}_{t+1}=\boldsymbol{z}_{t}+U_{\alpha}(\boldsymbol{z}_{t})\boldsymbol{a}_{t} uses

U_{\alpha}(\boldsymbol{z}_{t})=\begin{bmatrix}1&0\\

0&\cos(\alpha/2)\\

0&s(x_{t})\sin(\alpha/2)\end{bmatrix},\qquad s(x)=\begin{cases}1,&x\geq 0,\\

-1,&x<0,\end{cases}

with orthonormal columns so \lVert\Delta\boldsymbol{z}_{t}\rVert^{2}=u_{t}^{2}+v_{t}^{2} and principal angle \alpha\in[0,\pi/2] . For equal region weights and zero-mean isotropic actions of covariance \sigma^{2}I_{2} , the pooled covariance is \bar{C}=\sigma^{2}\operatorname{diag}(1,\cos^{2}(\alpha/2),\sin^{2}(\alpha/2)) . Since each local covariance has rank two, Eq. (3) gives G_{2}/\operatorname{tr}(\bar{C})=\frac{1}{2}\sin^{2}(\alpha/2) with exact lower bound in Proposition 1. With P_{0}=U_{\alpha}(\boldsymbol{z}_{0})U_{\alpha}(\boldsymbol{z}_{0})^{\top} , updates crossing the boundary satisfy \lVert(I-P_{0})\Delta\boldsymbol{z}_{t}\rVert^{2}=v_{t}^{2}\sin^{2}\alpha\,\mathbf{1}\{s(x_{t})\neq s(x_{0})\} , giving

\varepsilon_{\mathrm{path}}=\sin^{2}\alpha\,\frac{\mathbb{E}\sum_{t}v_{t}^{2}\mathbf{1}\{s(x_{t})\neq s(x_{0})\}}{\mathbb{E}\sum_{t}(u_{t}^{2}+v_{t}^{2})}.

Local transition maps are fitted by least squares on 256 actions per region augmented by permutations and sign flips, recovering exact dynamics for the adaptive predictor, while the start-fixed predictor retains the initial map and the global predictor projects onto the top two eigenvectors of \bar{C} (breaking the \alpha=90^{\circ} tie by continuity). Across \alpha\in\{0^{\circ},15^{\circ},30^{\circ},45^{\circ},55^{\circ},60^{\circ},75^{\circ},90^{\circ}\} and 2,048 starts, we evaluate top-1 agreement over 256 five-step uniform candidates against an independent goal sequence, drawing x_{0}\sim\mathrm{Uniform}[-0.5,0.5] for crossing and retaining its sign with |x_{0}|=6 for the no-crossing control, plus continuous CEM on the first 200 crossing starts (300 candidates, 30 iterations, 30 elites, horizon five, actions clipped to [-1,1]^{2} , threshold 0.1). To predict top-1 agreement gaps across |x_{0}|\in\{0.1,0.3,0.55,0.8,1.1,1.5,2.1,2.8,3.4,4.2\} , we fit \widehat{\Delta}(q)=\operatorname{clip}(\beta q,0,1) on 20 alternating angle-distance pairs and test on the 20 unseen combinations. Table 16 summarizes both evaluations.

Predictor

Cross

No cross

CEM

Global plane

45.3

94.6

44.5

Fixed at start

41.6

100.0

40.0

Adaptive

100.0

100.0

94.5

Geometric predictor

MAE \downarrow

RMSE \downarrow

Global sharing cost

20.1

24.7

Path missed energy

5.6

8.7

Sqrt global sharing cost

19.4

22.2

Sqrt path missed energy

3.7

4.9

Table 16: Controlled subspace rotation outcomes and gap prediction.

The left panel reports top-1 agreement (%) with and without boundary crossing plus continuous CEM success (%) at \alpha=55^{\circ} . The right panel reports held-out gap prediction error (pp) under one-parameter calibration across 20 unseen angle and distance pairs.

### S39 · F.3 Action Ranking, Trajectory Geometry, and Error-Length Matching

[原文定位](https://arxiv.org/html/2612.39633v1#A6.SS3)

Using the 96 reset states and 256 action sequences per task from Appendix A, we reserve the final 32 outcomes as goals and the remaining 224 as candidates, comparing adaptive and length-matched start-fixed predictors under the same frozen encoder. For encoded endpoint \boldsymbol{y}_{j} , predicted endpoint \hat{\boldsymbol{y}}_{j} , and goal \boldsymbol{g} , define c_{j}=\lVert\boldsymbol{y}_{j}-\boldsymbol{g}\rVert^{2} and \hat{c}_{j}=\lVert\hat{\boldsymbol{y}}_{j}-\boldsymbol{g}\rVert^{2} . Pairwise accuracy measures sign agreement on candidate cost differences, \operatorname{Overlap@}k=|\mathcal{A}_{k}\cap\widehat{\mathcal{A}}_{k}|/k uses fractional cutoff tie membership, and relative regret is \mathcal{R}=\mathbb{E}[c_{\hat{j}}-c_{\star}]/\mathbb{E}[\bar{c}-c_{\star}] where \hat{j} minimizes \hat{c}_{j} , c_{\star}=\min_{j}c_{j} , and \bar{c} is mean candidate cost.

To correlate trajectory geometry with ranking gains across the 96 reset states, we estimate

\varepsilon_{\mathrm{path}}(i)=\frac{\sum_{j,t}\lVert(I-P_{i,0})\Delta\boldsymbol{z}_{i,j,t}\rVert^{2}}{\sum_{j,t}\lVert\Delta\boldsymbol{z}_{i,j,t}\rVert^{2}}

on the first 112 simulator trajectories (full increments, P_{i,0} projecting onto the initial update subspace) and measure five-step top-5 overlap gains against the 32 goals on the disjoint next 112 sequences, shown in Figure 12.

Figure 12: The benefit of adaptation varies across initial states.

Each point represents one of 96 simulator reset states, comparing five-step motion outside the initial update subspace on independent sequences against the five-step top-5 overlap gain. Spearman correlations include 95% bootstrap intervals over reset states, and horizontal scales differ across tasks.

To examine error magnitude versus direction, define prediction error \boldsymbol{e}_{j}^{m}=\hat{\boldsymbol{y}}_{j}^{m}-\boldsymbol{y}_{j} for m\in\{\mathrm{adaptive},\mathrm{fixed}\} , giving goal-cost error \hat{c}_{j}^{m}-c_{j}=2(\boldsymbol{y}_{j}-\boldsymbol{g})^{\top}\boldsymbol{e}_{j}^{m}+\lVert\boldsymbol{e}_{j}^{m}\rVert^{2} . Shortening the larger error to \ell_{j}=\min_{m}\lVert\boldsymbol{e}_{j}^{m}\rVert while keeping directions yields \tilde{\boldsymbol{y}}_{j}^{m}=\boldsymbol{y}_{j}+\ell_{j}\boldsymbol{e}_{j}^{m}/\lVert\boldsymbol{e}_{j}^{m}\rVert (setting both to \boldsymbol{y}_{j} if either is exact). Recomputing rankings with \lVert\tilde{\boldsymbol{y}}_{j}^{m}-\boldsymbol{g}\rVert^{2} reverses the 5.1 pp top-5 advantage, whose 95% bootstrap interval spans 4.7 to 5.6 pp, to -2.0 pp with a 95% interval from -2.2 to -1.8 pp across all tasks in Table 17, and shifts near-goal pairwise accuracy from +2.9 to -0.9 pp. All 95% intervals in this subsection use 5,000 paired bootstrap resamples of reset states within each task, weighting tasks equally.

Metric (%)

Update

TwoRoom

PushT

Reacher

Cube

Mean

One-step pairs

Both

94.5

92.4

92.4

78.7

–

Five-step pairs

Fixed

83.6

82.9

93.1

70.7

–

Adaptive

89.8

84.6

94.6

72.1

–

Five-step top-1

Fixed

37.6

21.3

31.4

16.5

–

Adaptive

51.3

26.9

34.4

20.4

–

Physical success

Fixed

91.3

59.1

42.1

54.6

–

Adaptive

97.5

62.0

43.6

65.4

–

Matched-error top-5

Fixed

75.0

49.5

66.5

37.3

57.1

Adaptive

72.5

48.3

63.6

35.8

55.1

Original top-5 gain (pp)

10.2

4.6

1.2

4.4

5.1

Matched top-5 gain (pp)

-2.5

-1.2

-2.9

-1.5

-2.0

Table 17: Extended action-ranking horizons and error-length matching.

Top rows report pairwise accuracy, top-1 agreement against true latent cost, and five-step physical success on starts outside the goal region with at least one successful candidate. Bottom rows report five-step top-5 overlap after equalizing prediction error lengths for each candidate alongside gains before and after matching, with original top-5 overlap values reported in Table 5.
