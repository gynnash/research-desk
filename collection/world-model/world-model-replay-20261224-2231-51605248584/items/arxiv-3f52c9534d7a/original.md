---
schema_version: 1
kind: original_snapshot
title: An autoregressive latent world model for forecasting three-dimensional CO2
  storage states between monitoring surveys
source_id: paper-50f14c82-c78c-4fa6-bf9c-f4ccbfed2280
source: arXiv
authors:
- Liang, Chaohua
- Matsushima, Jun
published_at: '2026-12-20'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.33459v1
captured_at: '2026-12-24T15:16:23.955102+00:00'
content_sha256: a04da6ef3f4f931627db3ce606df1c316e0951102d90af78bddc61629ed19eae
coverage: full_text
research_coverage: full_text
---

# An autoregressive latent world model for forecasting three-dimensional CO2 storage states between monitoring surveys

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.33459v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.33459v1)；响应 SHA-256：`0c2c2b6717c971a612a4a9528315f6f233a4e0433581ec23907f550d67bf6f90`；抓取时间：2026-12-24T15:15:43.779774+00:00。
- [text/html](https://arxiv.org/html/2612.33459v1)；响应 SHA-256：`01a70ed12971e359186edaa5fd5520acaa01f8eb6a3576c53d2dbfe1bfeb51db`；抓取时间：2026-12-24T15:15:47.122892+00:00。

## 抽取正文

### S1 · Front matter

[原文定位](https://arxiv.org/html/2612.33459v1)

\g_stm_key_box

### S2 · An autoregressive latent world model for forecasting three-dimensional CO 2 storage states between monitoring surveys

[原文定位](https://arxiv.org/html/2612.33459v1)

Chaohua Liang

4532334173@edu.k.u-tokyo.ac.jp

organization=Graduate School of Frontier Sciences, The University of Tokyo,

addressline=5-1-5 Kashiwanoha,

city=Kashiwa,

state=Chiba,

postcode=277-8563,

country=Japan

Jun Matsushima

jun-matsushima@edu.k.u-tokyo.ac.jp

### S3 · Abstract

[原文定位](https://arxiv.org/html/2612.33459v1#abstract1)

An autoregressive world model for predicting the multiyear evolution of subsurface CO2 storage systems is developed and evaluated. The proposed framework learns the spatiotemporal dynamics of multiphase flow from physically consistent reservoir simulations, enabling autonomous prediction of evolving subsurface states between two observations without repeatedly solving the governing flow equations. The model is trained on 35 numerical realizations of a geologically layered, Sleipner-inspired CO2 storage system and predicts the evolution of gas saturation, pressure and gas-phase CO2 density on the native 1.99-million-cell simulation grid. Its predictive capability is evaluated against independent numerical simulations, with particular emphasis on long-horizon rollout accuracy and computational efficiency. Over forecast horizons of up to four years, the model maintains low errors in integrated physical quantities. On six held-out realizations, the mean absolute total CO2 inventory error is 0.38%, and the mean cell-wise inventory error is 1.90%, compared with 12.04% for persistence plus the training-ensemble tendency. Once trained, the model produces a four-year forecast of the full reservoir state in less than one second on a single GPU, whereas a numerical simulation of the injection period takes hours on a parallel computing node. These results demonstrate the feasibility of learning computationally efficient representations of subsurface flow dynamics from limited simulation data and suggest a promising approach for rapid scenario evaluation and model-based monitoring of geological CO2 storage systems.

### S4 · keywords

[原文定位](https://arxiv.org/html/2612.33459v1)

CO2 storage ,Plume forecasting ,World model ,Latent dynamics ,Deep learning surrogate ,Sleipner

††credit: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Visualization, Writing – original draft, Writing – review & editing††credit: Conceptualization, Methodology, Supervision††corresponding: Corresponding author

### S5 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.33459v1#S1)

Carbon capture and storage (CCS) is widely recognized as one of the few options for cutting large CO2 emissions. It relies on the safe, long-term retention of injected CO2 in deep saline formations (Bui et al., 2018; Ringrose et al., 2021). A continuing monitoring of where the injected CO2 resides, how the plume is distributed among reservoir units and how pressure evolves is therefore of great importance. At Sleipner, the longest-running offshore storage project, about one million tonnes of CO2 per year have been injected into the Utsira Sand since 1996. The plume has been monitored mainly by repeated time-lapse seismic surveys (Arts et al., 2004; Chadwick et al., 2004; Furre et al., 2017), which image a layered plume trapped beneath thin intra-formational shales (Chadwick and Noy, 2010; Boait et al., 2012; Cavanagh and Haszeldine, 2014). These surveys are costly and are acquired years apart, and each gives a static snapshot of the plume (Lumley, 2010).

However, the reservoir continues to evolve between surveys, and understanding its intermediate states is essential for assessing storage risks, informing operational decisions, and forecasting future CO2 migration. Conventionally, between surveys, the expected evolution of the storage state is obtained from reservoir flow simulation. A full-physics simulator such as OPM Flow (Rasmussen et al., 2021) resolves multiphase flow on the geological grid. Simulations calibrated to Sleipner monitoring data show that the plume distribution depends strongly on uncertain permeability, shale continuity and anisotropy (Singh et al., 2010; Cavanagh and Haszeldine, 2014; Nilsen et al., 2017). Exploring that uncertainty, assimilating new data and updating forecasts after every survey therefore require many simulations. For a grid of a few million cells, each simulation takes hours on a parallel computer. Learned surrogates that predict simulator behaviour at a fraction of this cost are thus attractive for monitoring workflows.

### S6 · 1.1 Prior work and motivation for this study

[原文定位](https://arxiv.org/html/2612.33459v1#S1.SS1)

Deep-learning surrogates for subsurface flow and CO2 storage have developed quickly. Early surrogates included convolutional encoder–decoder networks for multiphase flow (Mo et al., 2019), conditional generative networks for plume migration in heterogeneous formations (Zhong et al., 2019) and convolutional predictors trained on radial plume simulations (Wen et al., 2021). Neural operators (Li et al., 2021) extended these ideas to multiphase CO2 flow (Wen et al., 2022), to high-resolution three-dimensional storage models through nested operators (Wen et al., 2023) and to large three-dimensional grids through model parallelism (Grady et al., 2023). Surrogates have also been embedded in history-matching and data-assimilation workflows, first for dynamic subsurface flow (Tang et al., 2020; Tang et al., 2021b) and then for commercial-scale storage (Tang et al., 2021a). Further work has coupled flow with geomechanics (Tang et al., 2022), covered injection and post-injection periods (Yan et al., 2022), and combined surrogates of well and four-dimensional seismic responses in hierarchical history matching (Wang and Durlofsky, 2025).

Most of these surrogates map static geological parameters and injection controls to the full space–time solution from the start of injection. This formulation suits the exploration of geological uncertainty, but it has two costs when the forecast must be updated after each survey. First, a survey cannot enter the surrogate as an input. Monitoring data are used only through history matching: the geological parameters are adjusted until the predicted history matches the data, and the forecast is then regenerated from the start of injection (Tang et al., 2020; Tang et al., 2021a; Wang and Durlofsky, 2025). Ensemble and sampling methods evaluate the surrogate for many parameter sets at every update. Each evaluation reproduces the whole injection history, although only the interval to the next survey is needed, and the updated forecast agrees with the survey only as closely as the parameterized geology allows. Second, when time is treated as an additional dimension of the operator, the network represents every cell at every report time, so its memory grows with both the grid size and the number of report times. At high resolution in three dimensions, such operators have been split into a hierarchy of nested operators on locally refined grids (Wen et al., 2023) or distributed across up to 512 GPUs (Grady et al., 2023).

A forecast between surveys requires less than a full trajectory. At a decision time, the most direct information is the current estimate of the reservoir state, updated at each survey, and the required forecast advances that state only to the next survey. A model that takes this state as its initial condition starts from the survey itself rather than from parameters adjusted to match it. It also computes only the interval to the next survey, one state at a time. This is the setting of a world model, a learned model of a system’s dynamics that advances a compact internal state in time and can be rolled out for prediction and planning (Ha and Schmidhuber, 2018; Hafner et al., 2025). Latent-dynamics models of this kind were introduced for control from high-dimensional observations (Watter et al., 2015). In reservoir engineering, an embed-to-control model has advanced pressure and saturation fields and well responses under time-varying well controls, but for a single two-dimensional geological model (Jin et al., 2020). To our knowledge, it has not been shown whether a latent world model can advance a three-dimensional CO2 storage state across uncertain geology on the native simulation grid.

Three features of CCS make forecasting from a survey state difficult. First, the plume is thin and layered: at Sleipner, CO2 accumulates in sheets a few metres thick beneath shale baffles (Chadwick and Noy, 2010; Boait et al., 2012). A model that coarsens the vertical grid would merge the layers that determine where the CO2 is stored. Second, in an open saline formation such as the Utsira Sand, pressure and CO2 density change little relative to their depth-dependent values, and a state representation must resolve these small changes. Third, the quantity of interest for storage accounting is the spatial distribution of the CO2 mass, which is a product of saturation, density and pore volume. Small saturation errors at plume margins can therefore produce large errors in where the mass is placed, even when the total mass is predicted correctly. The total inventory alone is thus an insufficient test of a forecast.

For a latent world model of a storage reservoir, two questions follow. The first is whether the forecast stays accurate, by storage-relevant measures, over several years of autoregressive steps. Error can enter through information lost when the state is compressed, through transition errors that accumulate over autoregressive steps (Sanchez-Gonzalez et al., 2020; Kochkov et al., 2021; Lippe et al., 2023), or through poor generalization to unseen geology. Generalization is a particular concern because each simulation is expensive, so a training ensemble holds only tens of realizations with one trajectory each. The second question is how much a learned forecast adds to the survey state itself. Because the forecast starts from a known state, simple references that carry this state forward, unchanged or shifted by the mean change of the training ensemble, are strong and nearly free. A learned model is useful only where it improves on such references.

### S7 · 1.2 Study objectives and contributions

[原文定位](https://arxiv.org/html/2612.33459v1#S1.SS2)

This study develops and evaluates a latent world model for forecasting three-dimensional CO2 storage states between monitoring surveys, and uses it to address these two questions. The training and evaluation data come from an ensemble of open-boundary OPM Flow simulations derived from the Sleipner 2019 Benchmark Model (Equinor, 2020). The model starts from a complete simulated state at an assumed survey date, encodes it once and advances the latent state autoregressively without intermediate simulator states. It decodes gas saturation, pressure and gas-phase CO2 density on all 1.99 million cells and 263 layers of the learning window. Isolating the propagation step in this way makes the comparison explicit: every method receives the same initial state and is scored against the same simulated future states. It is noteworthy that calculating the initial state from seismic or other monitoring data is a separate inference problem that is not addressed here.

The main contributions are:

1.

A computationally efficient, survey-anchored world model for forecasting three-dimensional CO2 storage states on the native simulation grid between seismic surveys. The model is designed for inference on a single consumer-grade GPU while preserving all stratigraphic layers. Its geology-conditioned state codec represents pressure and density as anomalies, a time-conditioned latent transition with a multiscale U-Net architecture advances the latent state, and an anchor-based refinement head reuses information from the survey state that is not recovered by the codec.

2.

An evaluation based on storage-relevant measures: the spatial, column, layer and total free-phase inventory errors, the allocation of CO2 among sand units, and saturation, pressure and density errors. The comparison with persistence, persistence plus tendency and a compact latent model shows where the proposed architecture improves on these references. After its configuration was fixed on development realizations, the model was evaluated on held-out realizations.

Section 2 describes the simulation ensemble, the forecasting task and the model. Section 3 presents the forecast results. Section 4 discusses their implications for monitoring and their limitations, and Section 5 concludes.

### S8 · Geological model and flow simulation

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS1.SSS0.Px1)

The reservoir description is based on the Sleipner 2019 Benchmark Model (Equinor, 2020). The world model operates on a learning window of 64\times 118\times 263 cells with 50 m lateral spacing (Table 1). Its 263 vertical layers form 18 geological zones: the caprock, nine Utsira sand units, a thick shale beneath the uppermost sand and seven thin intra-formational shales (Chadwick et al., 2004; Cavanagh and Haszeldine, 2014) (Fig. 1c). Flow is simulated with OPM Flow (Rasmussen et al., 2021) and its CO2STORE module for CO2–brine systems, starting from a brine-filled hydrostatic state. Supercritical CO2 is injected into the deepest sand unit at a constant rate of about 1 Mt yr-1 from 1996 to 2010, an idealized schedule shared by all realizations rather than the historical operational record. Each simulation provides 17 report states (Table 1; settings in Appendix A).

### S9 · Open lateral boundary

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS1.SSS0.Px2)

With closed lateral boundaries, the domain pressure would rise steadily during injection, and brine compression rather than CO2 migration would dominate the pressure and density responses. To represent an open saline formation, the window is embedded in eight padding rings of doubling cell width, with a water-only Carter–Tracy aquifer (Carter and Tracy, 1960) on the outer lateral faces (Fig. 1a, Table 1). Pressure then remains near hydrostatic, and CO2 can migrate laterally out of the window. At day 5204, the window retains 11.3–12.4 Mt of free-phase CO2 in the development realizations, out of 14.2 Mt injected; the remainder has dissolved in brine or migrated into the padding domain (Fig. 1d).

### S10 · Geological uncertainty and data splits

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS1.SSS0.Px3)

Four global parameters are varied across realizations with a Latin-hypercube design (McKay et al., 1979): sand horizontal permeability, the sand vertical-to-horizontal permeability ratio, shale and caprock vertical permeability, and sand porosity (Table 1). A smoothed Gaussian random field within each sand unit adds local variations of permeability and porosity. These perturbations define a synthetic forecasting benchmark rather than a history-matched posterior distribution. Forty-eight realizations were generated in three Latin-hypercube blocks and screened for component-mass balance, boundary-cell saturation, property preservation and local sub-connate water saturation (Appendix A.1). One violated the connate-water threshold and was discarded; the remaining 47 were split into 35 training, six development and six held-out test realizations (Fig. 1e). The world-model configuration was finalized on the development set before its first evaluation on the held-out test set. The test realizations were evaluated in three research rounds: first with an 8,000-update compact latent model, then with the final world model, and subsequently in a fixed-model comparison that included the 24,000-update compact checkpoint reported here (Section 2.5). For consistency across splits, the present report uses the latter compact checkpoint on both development and test sets. This reporting revision was made after those test results were available; it does not constitute a new selection made before test evaluation.

Figure 1: Simulation ensemble and forecasting task. (a) Plan view of the simulation domain, to scale: the learning window (blue) is surrounded by eight padding rings whose widths double from 50 to 6400 m, and a water-only Carter–Tracy aquifer acts on the outer lateral faces. (b) Mean free-phase CO2 column inventory of the 35 training realizations at day 5204. Dotted and dashed lines enclose a mean column inventory of 50 kg m-2 at the two forecast anchors. (c) Stratigraphic zones along the east–west section through the injection completions (stars). (d) Free-phase CO2 inside the learning window for the training and development realizations, cumulative injection and the two forecast intervals. Triangles mark the forecast anchors for one development realization. (e) Latin-hypercube design over two of the four perturbed quantities, coloured by data split.

Table 1: Configuration of the simulation ensemble and the forecasting task. Simulator settings are given in Table A.1 and the network configuration in Table B.1.

Item

Specification

Simulation grid

80\times 134\times 263 cells; eight padding rings per lateral side (50–6400 m); Carter–Tracy aquifer on outer lateral faces; closed top and bottom

Learning window

64\times 118\times 263=1{,}986{,}176 cells, 50 m lateral spacing, 3.2\times 5.9 km, depth 720–1093 m, 18 geological zones

Report states

17: days 0, 30 and 395, annually thereafter to day 5143, and day 5204

Geological perturbations

Latin hypercube: log-uniform multipliers on sand horizontal permeability (0.7–1.4), sand k_{v}/k_{h} (0.5–2.0) and shale and caprock vertical permeability (0.5–2.0); uniform sand porosity offset ( -0.015 to +0.015 ); Gaussian random field per sand unit (Table A.1)

Dynamic state

Gas saturation S_{g} (–), pressure p (bar), gas-phase CO2 density \rho_{g} (kg m-3)

Static inputs

Porosity; \log k_{x} , \log k_{y} , \log k_{z} ; depth; reference pore volume; cell volume; zone index (18 zones); pre-injection p_{0} , \rho_{g,0}

Controls

Injection rate Q_{n} , step length \Delta t_{n} , time since injection start t_{n}

Realizations

35 training (20 of them used for the codec, persistence plus tendency and the compact latent model), 6 development, 6 held-out test; one rejected by quality control

Forecast intervals

I: day 2586 \rightarrow 4047 (4 steps, 1461 days); II: day 4047 \rightarrow 5204 (4 steps, 1157 days; final step 61 days)

Evaluation

6 realizations \times 2 intervals \times 4 target reports = 48 forecast states per evaluation split

### S11 · 2.2 Forecasting task and inventory accounting

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS2)

Let \mathbf{x}_{t}=(S_{g,t},p_{t},\rho_{g,t}) denote the native state at report t and G the static geological description. A forecast starts from the complete simulated state at an anchor report t_{s} , which represents the reservoir state estimated at a monitoring survey. It predicts the subsequent report states up to the next survey anchor from G , the pre-injection state \mathbf{x}_{0} and the prescribed well controls only. Two mature-plume intervals are evaluated, anchored about 7 and 11 years after injection start: Interval I (days 2586–4047) and Interval II (days 4047–5204), each covered in four autoregressive steps (Fig. 1d).

Because storage assessment concerns where the injected CO2 resides, forecasts are scored through the free-phase CO2 mass in each native cell c ,

m_{c,t}=V^{\mathrm{p}}_{c}\exp\!\left[c_{r}\,(p_{c,t}-p_{\mathrm{ref}})\right]S_{g,c,t}\,\rho_{g,c,t},

(1)

where V^{\mathrm{p}}_{c} is the reference pore volume, c_{r}=1.6\times 10^{-6} bar-1 is the rock compressibility and p_{\mathrm{ref}}=10 bar. As the world model operates only on the learning window, all inventories refer to free-phase CO2 inside it, M_{t}=\sum_{c}m_{c,t} ; dissolved CO2 is not tracked as a predicted state variable.

### S12 · 2.3 Survey-anchored latent world model

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS3)

The world model (Fig. 2a) advances a compressed latent field rather than the 1.99-million-cell native state, so that it can run on a single consumer-grade GPU. A geology-conditioned state codec compresses the state laterally but keeps all 263 layers, because the plume is stored in thin layers. A time-conditioned latent transition advances the latent field under the prescribed controls. An anchor-based refinement head restores fine-scale structure of the anchor that the codec does not reconstruct. The anchor is encoded once, each latent step is decoded to the native grid and refined, and no simulator state enters after the anchor.

### S13 · 2.3.1 Geology-conditioned state codec

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS3.SSS1)

The encoder E and decoder D share a geological context computed from the standardized static fields and a learned embedding of the zone index (Table 1). A 4\times 4 lateral stride yields a 16-channel latent field on 263\times 30\times 16 cells ( K\times J\times I ). Pressure and density are encoded as anomalies relative to each realization’s pre-injection state,

\widetilde{\mathbf{x}}_{t}=\big(S_{g,t},\;p_{t}-p_{0},\;\rho_{g,t}-\rho_{g,0}\big),

(2)

and p_{0} and \rho_{g,0} are added back after decoding. This isolates the small injection-induced changes from the depth-dependent hydrostatic background. The decoder’s output activations keep saturation in [0,1] and pressure and density positive by construction, but discrete mass conservation is not enforced. The codec is fitted on a 20-realization subset of the training set (Appendix B).

### S14 · 2.3.2 Time-conditioned latent transition

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS3.SSS2)

From the encoded anchor \mathbf{z}_{s}=E(\mathbf{x}_{t_{s}};G,\mathbf{x}_{0}) , the transition advances the latent state over each report step \Delta t_{n}=t_{n+1}-t_{n} in residual form, with latent standardization absorbed into E and D :

\displaystyle\mathbf{z}_{n+1}

\displaystyle=\mathbf{z}_{n}+\frac{\Delta t_{n}}{365\ \mathrm{d}}\,U_{\theta}\!\left(\mathbf{z}_{n},\,G_{L},\,B\,\bar{Q}_{n},\,\mathbf{e}_{n}\right),

(3)

\displaystyle\widetilde{\mathbf{x}}_{n+1}

\displaystyle=D(\mathbf{z}_{n+1};G,\mathbf{x}_{0}).

(4)

Scaling the update by the step length makes the map the identity as \Delta t_{n}\to 0 and accommodates unequal steps, such as the 61-day final step of Interval II. Here G_{L} is a projection of the codec’s geological context, the mask B marks the latent cell containing the injection completions, \bar{Q}_{n} is the normalized injection rate and \mathbf{e}_{n} is a learned embedding of the controls (\bar{Q}_{n},\Delta t_{n},t_{n}) . The elapsed time t_{n} lets the transition represent the gradual change in plume behaviour over the injection lifetime.

The network U_{\theta} ( \approx 2.4 M parameters) is a three-dimensional U-Net (Ronneberger et al., 2015) with four resolution levels (Fig. 2b). At the coarsest level each cell spans roughly 800 m laterally and eight grid layers vertically, which couples the injection interval with the upper sand units within a single step. In every residual block, \mathbf{e}_{n} modulates the normalized features by feature-wise linear modulation (FiLM; Perez et al., 2018), and spatial dropout ( p=0.1 ; Srivastava et al., 2014; Tompson et al., 2015) regularizes a network trained on only 35 trajectories (Fig. 2c). The rollout is strictly Markovian in \mathbf{z}_{n} .

Figure 2: Latent world model. (a) The anchor state is encoded once, conditioned on the static geology and the pre-injection state. The latent field is advanced autoregressively by the transition, decoded to the native grid and corrected by the refinement head, which also receives the anchor state, its codec residual and the elapsed time. Later simulated states enter only the training loss and the evaluation. (b) Resolution levels of the latent U-Net. (c) Residual block with FiLM conditioning and spatial dropout.

### S15 · 2.3.3 Anchor-based refinement head

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS3.SSS3)

Latent compression attenuates fine-scale features, such as metre-scale high-saturation sheets beneath shale baffles and sharp plume boundaries, which the decoder alone cannot recover. Because much of this structure is already present in the survey anchor \mathbf{x}_{t_{s}} and evolves slowly over a few years, a lightweight native-resolution refinement head R_{\phi} ( \approx 0.1 M parameters) re-injects the uncompressed anchor detail. Let c(\cdot) denote the mapping to the codec’s standardized anomaly space, and let \mathbf{r}_{s}=c(\mathbf{x}_{t_{s}})-c\big(D(E(\mathbf{x}_{t_{s}}))\big) be the anchor residual, the part of the anchor state that the codec does not reconstruct. The decoded forecast \widetilde{\mathbf{x}}_{t} is refined by a gated residual update,

c(\widehat{\mathbf{x}}_{t})=c(\widetilde{\mathbf{x}}_{t})+\sigma(\mathbf{g})\odot\mathbf{r}_{s}+\mathbf{d},

(5)

where the three-channel gate \mathbf{g} and the local correction \mathbf{d} are predicted by R_{\phi} from c(\widetilde{\mathbf{x}}_{t}) , c(\mathbf{x}_{t_{s}}) , \mathbf{r}_{s} , the static geology and the lead time t-t_{s} . The gate decides, cell by cell, how much anchor detail is carried forward. After inverse standardization, saturation is clipped to [0,1] and pressure and density are constrained to remain positive.

### S16 · 2.4 Training

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS4)

The components are trained in sequence (codec, transition, refinement head), each with the preceding ones frozen. The transition is trained on autoregressive windows of H\in\{1,\dots,4\} steps from all 35 training realizations, each starting at a survey anchor or an intermediate report and ending at the end of its interval (Appendix B). Only the starting state is encoded, and the rollout proceeds without teacher forcing (Bengio et al., 2015, cf.), so that the transition is trained on its own predictions, as in a forecast. The objective combines latent alignment with native-grid accuracy:

\mathcal{L}=0.1\big(\mathcal{L}_{z}+\mathcal{L}_{z,\mathrm{plume}}\big)+\frac{1}{H}\sum_{h=1}^{H}\mathcal{L}_{x,h},

(6)

where \mathcal{L}_{z} and \mathcal{L}_{z,\mathrm{plume}} are latent mean squared errors over the full domain and within the target plume mask, and \mathcal{L}_{x,h} is the native-grid loss at step h . Like the codec loss, \mathcal{L}_{x,h} adds low-saturation, column-footprint and total-inventory terms to standardized channel errors, so that plume margins and inventories are targeted directly (Appendix C). The refinement head is trained last, against \mathcal{L}_{x,h} alone. Network configurations, optimizer settings and computing resources are listed in Appendix B. Training uses non-deterministic cuDNN kernels, so repeated runs are not bitwise identical; the results reported here use one trained world-model instance.

### S17 · 2.5 Reference baselines and evaluation metrics

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS5)

The world model is compared with three reference forecasts initialized from the same anchor state \mathbf{x}_{t_{s}} . Persistence holds the anchor state constant. Persistence plus tendency (PT) adds the ensemble-mean state change over the forecast interval, taken over the 20-realization training subset,

\widehat{\mathbf{x}}^{\mathrm{PT}}_{t}=\mathbf{x}_{t_{s}}+\overline{\mathbf{x}}^{\mathrm{train}}_{t}-\overline{\mathbf{x}}^{\mathrm{train}}_{t_{s}},

(7)

with saturation clipped to [0,1] . Because all realizations share the same injection rate and open-aquifer boundary support, PT is a strong reference for pressure and density. The compact latent model is a lightweight learned baseline ( \approx 26{,}000 transition parameters) trained with the same autoregressive window schedule and objective on the 20-realization training subset (Appendix B). Its transition checkpoint at 24,000 updates (1,200 member-epochs) is used for every development and test metric reported here.

Forecast accuracy is measured primarily by the three-dimensional spatial inventory error,

\epsilon_{\mathrm{3D}}(t)=\frac{\sum_{c}\lvert\widehat{m}_{c,t}-m_{c,t}\rvert}{\sum_{c}m_{c,t}},

(8)

which penalizes misplaced CO2 mass both where it is absent and where it is in excess. Summing the mass errors over columns or layers before taking absolute values gives the column and layer inventory errors, which assess vertically integrated map views and laterally integrated depth profiles:

\displaystyle\epsilon_{\mathrm{col}}(t)

\displaystyle=\frac{1}{M_{t}}\sum_{j,i}\Big\lvert\sum_{k}(\widehat{m}_{kji,t}-m_{kji,t})\Big\rvert,

(9)

\displaystyle\epsilon_{\mathrm{layer}}(t)

\displaystyle=\frac{1}{M_{t}}\sum_{k}\Big\lvert\sum_{j,i}(\widehat{m}_{kji,t}-m_{kji,t})\Big\rvert.

(10)

Domain-wide root-mean-square errors (RMSE) of S_{g} , p and \rho_{g} and the relative total-inventory error \lvert\widehat{M}_{t}-M_{t}\rvert/M_{t} complete the evaluation. Summary metrics are unweighted means over the 48 forecast states of each evaluation split. A forecast state is counted as invalid if it contains non-finite values, saturation outside [0,1] or non-positive pressure or density.

### S18 · Figure and table preparation

[原文定位](https://arxiv.org/html/2612.33459v1#S2.SS5.SSS0.Px1)

Claude (Opus 5.5 and Fable 5.2; Anthropic) and ChatGPT (GPT-6 Astra; OpenAI) were used to assist in writing the code for generating figures and tables.

### S19 · 3.1 Forecast accuracy between survey anchors

[原文定位](https://arxiv.org/html/2612.33459v1#S3.SS1)

The world model forecast the spatial inventory several times more accurately than every reference (Table 2). Its mean spatial inventory error on the development set is 2.00%, against 17.23% for persistence, 10.92% for persistence plus tendency and 8.95% for the compact latent model, which are reductions of 88%, 82% and 78%. The column and layer errors are 1.38% and 0.64%, and the mean absolute total-inventory error is 0.53%. Most of the remaining error is therefore local misplacement of CO2 within columns and layers, not a bias in the total. The forecasts underestimate the window inventory slightly (mean signed error -0.47%). None of the 48 development forecasts contains an invalid value, and the same holds for the 160 forecast states of the original training realizations.

Table 2: Forecast accuracy on the development and held-out test sets (each six realizations \times two intervals \times four target reports). Inventory errors are in percent; the total-inventory error is the mean absolute relative error of M_{t} . The compact latent model was trained on 20 realizations.

Method

Spatial

Column

Layer

Total

S_{g} RMSE

p RMSE

\rho_{g} RMSE

inventory

inventory

inventory

inventory

( 10^{-3} )

(bar)

(kg m-3)

Development set (6 realizations, 48 states)

Persistence

17.23

17.23

17.23

17.23

35.99

0.0315

0.260

Persistence + tendency

10.92

3.78

2.38

1.69

18.67

0.0038

0.028

Compact latent model

8.95

4.19

2.20

1.70

14.09

0.1635

0.264

World model

2.00

1.38

0.64

0.53

6.01

0.0129

0.071

Held-out test set (6 realizations, 48 states)

Persistence

17.10

17.10

17.10

17.10

34.70

0.0313

0.262

Persistence + tendency

12.04

3.80

2.47

1.37

20.16

0.0053

0.041

Compact latent model

9.61

4.35

2.72

2.07

14.27

0.1602

0.263

World model

1.90

1.18

0.58

0.38

5.30

0.0129

0.071

The advantage of the learned forecast depends on the quantity (Fig. 3a). For the spatial inventory and for saturation, the world model is more accurate than all three references on both the development and the test realizations, and in every individual realization. For pressure and density, it is more accurate than persistence and the compact latent model but not than persistence plus tendency, which reaches 0.0038 bar and 0.028 kg m-3 against 0.0129 bar and 0.071 kg m-3 for the world model. Under the open boundary, pressure stays near hydrostatic, so its changes between reports are a few hundredths of a bar and nearly identical across realizations. The mean training tendency captures this common signal almost exactly. The learned forecast therefore adds most where the plume geometry is specific to a realization.

The error of the world model grows slowly with lead time (Fig. 3b,c). Persistence error grows almost linearly with elapsed time and reaches about 30% four years after the first anchor. Persistence plus tendency removes the mean ensemble drift but levels off at 12–13% in interval I, because it cannot move CO2 to where a particular geology sends it. The error of the world model grows from 1.42% at the first report to 2.50% at the fourth (averaged over both intervals), with means of 2.33% for the longer interval I and 1.68% for interval II. Across development realizations, the mean error ranges from 1.83% to 2.18% (Fig. 3d), and the largest single-state error is 3.32%.

Figure 3: Forecast accuracy relative to the references. (a) Error of the world model divided by that of each reference, for the spatial inventory error and the saturation, pressure and density RMSE, on the development (filled) and held-out test (open) realizations; values below one favour the world model. Markers are ratios of means over 48 forecast states, and horizontal bars span the ratios for the six individual realizations. Each learned model uses the same checkpoint on the development and test sets. (b, c) Development spatial inventory error against time since the anchor for the two intervals, averaged over six realizations. (d) Mean error over the eight forecast states of each development (filled) and held-out test (open) realization.

### S20 · 3.2 Spatial structure and vertical allocation

[原文定位](https://arxiv.org/html/2612.33459v1#S3.SS2)

The forecasts reproduce the spatial structure of the plume, not only its integrated inventory. Figure 4 shows one development realization at day 4047, four steps after the anchor at day 2586. The example was specified before the world model was trained, not chosen for its error. Its spatial inventory error of 3.13% is among the larger state errors because it is the last report of the longer interval. The forecast reproduces the column inventory of the simulated plume, including the northern lobe and the isolated accumulations at its margins (Fig. 4a,b). Persistence plus tendency places too much CO2 in the northern part of the plume and too little in the southern part (Fig. 4d). The forecast residual has the same pattern at about half the amplitude (Fig. 4c), whereas the persistence residual reflects four years of plume growth (Fig. 4e). In the vertical section, the forecast keeps the thin high-saturation layers beneath the shales and the low-saturation zone between them (Fig. 4f,g). The remaining saturation differences are concentrated at layer edges and plume margins, where saturation changes over a single cell (Fig. 4h). Figure 5 shows the same state in three dimensions.

Figure 4: Native-grid forecast for one development realization at day 4047, initialized from the simulated state at day 2586 (four steps). (a, b) Simulated and forecast free-phase CO2 column inventory. (c–e) Column-inventory residuals of the forecast, persistence plus tendency (PT) and persistence, on a common scale set by the PT residual; persistence values beyond the scale are clipped. (f–h) Simulated and forecast gas saturation and their difference along the east–west section through the injection completions (dashed line in a–e), shown over the depth range occupied by CO2.

Figure 5: Three-dimensional view of the example in Fig. 4: (a) simulated and (b) forecast gas saturation at day 4047, shown as native cells with S_{g}>0.05 and with the quarter facing the viewer removed. Colours follow a square-root scale so that the broad low-saturation zone and the thin high-saturation layers are both visible.

The allocation of CO2 among the sand units, a central quantity for storage assessment at Sleipner-type sites, is reproduced as well. In this synthetic ensemble most of the free-phase CO2 resides in the lowest sand units, and units L6–L9 hold none. The forecast reproduces the inventory of every unit that contains CO2, including those that hold only a small fraction of the total (Fig. 6a). Averaged over all 48 forecast states, its zone-level error is smaller than that of persistence plus tendency in every such unit (Fig. 6b). Most of the remaining error lies in the two deepest units, which hold most of the CO2. The change in window inventory between anchor and target includes the realization-dependent loss of CO2 across the window boundary. The world model forecasts this change with a mean relative error of 3.1%, against 10.2% for persistence plus tendency (Fig. 6c). Persistence plus tendency underestimated this change in every state, and the world model in most states.

Figure 6: Vertical allocation and inventory change. (a) Free-phase CO2 per Utsira sand unit (L1 deepest) in the example state of Fig. 4 (logarithmic scale). (b) Absolute zone-inventory error, as a percentage of the window inventory, averaged over the 48 development forecast states (logarithmic scale). Units L6–L9 hold no free-phase CO2 in any development state and are omitted. (c) Forecast against simulated change in window inventory between the anchor and each target report; the dashed line is the identity. PT, persistence plus tendency.

### S21 · 3.3 Held-out test realizations

[原文定位](https://arxiv.org/html/2612.33459v1#S3.SS3)

The world model kept its accuracy on the six realizations held out from training. Three came from each of the first two Latin-hypercube blocks (Section 2.1). On their 48 forecast states the world model has a mean spatial inventory error of 1.90%, against 12.04% for persistence plus tendency, 17.10% for persistence and 9.61% for the compact latent model (Table 2). These are reductions of 84%, 89% and 80%. The test error is slightly lower than the development error of 2.00%. The realization means range from 1.71% to 2.25%. In the hardest test realization, persistence plus tendency degrades to about 16%, but the world model does not (Fig. 3d).

The other measures behave as on the development set (Fig. 3a). The column, layer and total-inventory errors are 1.18%, 0.58% and 0.38% (mean signed error +0.02%). The error grows from 1.43% at the first forecast report to 2.32% at the fourth. For pressure and density, persistence plus tendency again remains more accurate (0.0053 bar and 0.041 kg m-3, against 0.0129 bar and 0.071 kg m-3). None of the test forecasts contains an invalid value.

### S22 · 3.4 Computational cost

[原文定位](https://arxiv.org/html/2612.33459v1#S3.SS4)

On one RTX 2080 Ti GPU, a complete interval forecast takes 0.7 s with a peak memory of 1.3 GB. This covers encoding the anchor, four latent transitions, four native-grid decodings and four refinement steps, and excludes data loading from disk. For comparison, one full OPM Flow simulation of the padded model over 14.25 years took 2.1–6.6 h (mean 3.9 h) on 16 MPI processes of an Intel Xeon Platinum 8168 node. A between-survey simulation restarted from the anchor would cover only part of that period, so the two timings indicate the scale of the difference rather than a like-for-like speed-up. Training the world model took about 7.9 h for the transition and 6.7 h for the head, in addition to the codec and the 47 accepted simulations.

### S23 · 4 Discussion

[原文定位](https://arxiv.org/html/2612.33459v1#S4)

Within a synthetic Sleipner-based ensemble, this study shows that a learned model can carry a complete three-dimensional storage state across the interval between two surveys on the native grid. From exact survey states, the spatial inventory error of the world model (2.00% on the development and 1.90% on the held-out realizations) was several times smaller than that of references built from the survey state alone, at a cost of less than one second per forecast. The advantage lay in the realization-specific plume geometry; for pressure and density, which evolve almost identically in all realizations, persistence plus tendency remained more accurate. These findings hold for a single structural model, a constant injection rate and exactly known initial states.

### S24 · 4.1 Advance beyond existing deep-learning surrogates

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS1)

Most deep-learning surrogates for CO2 storage predict the whole trajectory from geological parameters and well controls (Wen et al., 2021; Wen et al., 2022; Wen et al., 2023; Tang et al., 2021b; Yan et al., 2022), and they use monitoring data only by history-matching those parameters (Tang et al., 2020; Tang et al., 2021a; Wang and Durlofsky, 2025). Here the forecast is instead conditioned on the monitored state, with the geology as an additional input. Given that state, even a reference that adds only the mean ensemble tendency lowers the persistence error from 17.23% to 10.92%, and the learned forecast reduced it by a further 82% (development) and 84% (held-out). Parameter-based surrogates were not evaluated on this ensemble, so no ranking against them is implied.

Conditioning on the state also changes how memory scales. At high three-dimensional resolution, space–time operators have required nested, locally refined grids (Wen et al., 2023) or model parallelism across many GPUs (Grady et al., 2023). The world model advances one state at a time in a latent field compressed only laterally, so its memory scales with a single state. On all 263 layers of the 1.99-million-cell window, it needed 1.3 GB at inference and at most 8.8 GB in training on one consumer-grade GPU, without coarsening the thin layers in which CO2 accumulates (Chadwick and Noy, 2010; Boait et al., 2012). This is not a like-for-like comparison, since the cited operators predict whole trajectories of different models.

Learned latent dynamics have previously been applied to two-dimensional reservoir fields of a single geological model (Jin et al., 2020); here they are extended to three-dimensional storage states across uncertain geology. The refinement head addresses a loss specific to compressed models. Lippe et al. (2023) found that neural PDE solvers tend to neglect low-amplitude spatial frequencies and restored them by iterative refinement. In a compressed latent model, the analogous loss is fine-scale structure such as thin high-saturation sheets beneath shale baffles. Rather than regenerating this structure, the head takes it from the survey state through a learned gate (Eq. (5)). Without an ablation, the contributions of codec, transition and head to the accuracy are not separated, and the compact latent model, which differs from the world model in both capacity and training data, does not isolate any single component.

### S25 · Error growth

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS2.SSS0.Px1)

The forecast error grew from 1.42% to 2.50% over four reports, whereas the persistence error grew almost linearly to about 30% (Fig. 3b,c). Because the four inventory measures of persistence are equal (Table 2), its error is one-signed and equals the fraction of the target inventory added after the anchor, 17.23% on average. Each step therefore predicts a change that is small relative to the state, which is what the residual transition represents (Eq. (3)). Error accumulation limits long rollouts of learned simulators (Sanchez-Gonzalez et al., 2020; Kochkov et al., 2021; Lippe et al., 2023), but a between-survey forecast needs at most four long steps, and the transition was trained on its own rollouts. These three factors may all contribute to the slow growth; the experiments neither separate them nor test longer survey intervals.

### S26 · Where the error resides

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS2.SSS0.Px2)

The column error (1.38%) ignores vertical misplacement within a column, and the layer error (0.64%) ignores lateral misplacement within a layer. The lower layer error therefore indicates that CO2 is placed in the correct layers more reliably than in the correct columns. A likely reason is that vertical allocation is controlled by the shale baffles, whose geometry is common to all realizations and given as static input, whereas lateral spreading beneath them depends on realization-specific permeability; the finer partition into 64\times 118 columns than into 263 layers may also contribute. The saturation residuals are largest at sharp fronts (Fig. 4h), where a one-cell shift moves mass between neighbouring cells. The spatial measure counts such shifts, whereas the integrated measures largely cancel them.

### S27 · Generalization

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS2.SSS0.Px3)

Held-out and development errors were close (1.90% and 2.00%), with similar spreads between realizations (1.71–2.25% and 1.83–2.18%), although each training realization provides a single trajectory. Two features of the formulation are likely to help. The anchor already encodes the realization-specific plume, so the transition learns how a given plume evolves under a given geology, a more local task than predicting a trajectory from global parameters; and each trajectory yields training windows from several starting reports. The world model did not degrade in the held-out realization where persistence plus tendency rose to about 16% (Fig. 3d), which suggests that it follows departures from the ensemble mean, within the prior ranges (Section 4.4).

### S28 · Plume versus pressure

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS2.SSS0.Px4)

The opposite rankings for the plume and for pressure reflect the physics of the open formation. Free-phase CO2 migrates buoyantly beneath the baffles along paths set by permeability, anisotropy and shale continuity (Singh et al., 2010; Cavanagh and Haszeldine, 2014; Nilsen et al., 2017), which differ between realizations. A forecast that adds the same mean change to every realization therefore plateaus at 12–13% error in Interval I. Pressure, in contrast, stays near hydrostatic under the lateral aquifer support, and its change of a few hundredths of a bar between reports is set mainly by the common injection rate and boundary. The ensemble-mean tendency thus captures most of it (0.0038 bar RMSE against 0.0129 bar), and gas density, which varies with pressure along the prescribed temperature profile, behaves alike. A likely but untested contributor on the model side is the loss, which scales each channel by its global state scale, so that pressure errors of this size weigh little against saturation errors (Appendix C). In closed or compartmentalized reservoirs, or under variable injection, pressure would differ more between realizations, and a pressure-weighted loss could then let a learned forecast add value for pressure.

### S29 · Why the total inventory is insufficient

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS2.SSS0.Px5)

All realizations receive the same injected mass and differ in window inventory only through dissolution and outflow across the window boundary. Even persistence plus tendency therefore has a mean absolute total-inventory error below 2%, while its mean spatial error exceeds 10% (Table 2). The spatial inventory error bounds the total-inventory error from above (Eq. (8)), because cell errors of opposite sign cancel only in the total. Persistence, with a one-signed error, scores equally on all measures, whereas a forecast that misplaces part of the plume does not. The realization-dependent part of the total is still informative: the world model forecast the change in window inventory, including the boundary outflow, with a mean error of 3.1% against 10.2% for persistence plus tendency.

### S30 · 4.3 World models in the CCS monitoring workflow

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS3)

A latent world model complements rather than replaces reservoir simulation. The simulator supplies the physics, generates the training data and remains the reference outside the training distribution; what changes is the cost structure. Simulating the ensemble and training (about 7.9 h and 6.7 h on one GPU) are one-off costs for a site model, after which each interval forecast costs 0.7 s. A simulation restarted at a survey would be shorter than the full runs timed in Section 3.4, but it needs the complete simulator state and model description, and its cost grows with the number of forecasts. The world model thus suits tasks that need many forecasts from similar states, while new settings or operating conditions still require the simulator.

Parameter-based surrogates address a different step of the workflow. In history matching, they estimate the geological parameters that reconcile simulation with seismic and well data (Tang et al., 2020; Tang et al., 2021a; Wang and Durlofsky, 2025), whereas the world model propagates a state estimate under a given geology. A history-matched description could supply the static input G without any change to the formulation, but such geology outside the training ranges was not tested.

Time-lapse seismic surveys image the plume years apart (Arts et al., 2004; Lumley, 2010; Furre et al., 2017), and intermediate states are commonly inferred from flow simulations calibrated to them (Chadwick and Noy, 2010; Singh et al., 2010). A survey-anchored forecast would supply the expected state at the next survey date, and persistent differences from the new survey that exceed the established forecast error could flag non-conforming behaviour. This requires a rock-physics model to translate forecast saturation and pressure into seismic observables, and a forecast error characterized for seismically derived anchors.

Speed matters most for ensemble methods. Surrogates have accelerated the assimilation of monitoring data into geological parameters for storage (Tang et al., 2020; Tang et al., 2021a); a world model could instead serve as the forecast step of sequential state estimation. At 0.7 s and 1.3 GB per interval forecast, ensembles of hundreds of members could be propagated in minutes on a single consumer-grade GPU, and the spread of errors between realizations gives a first, exact-anchor estimate of the model error that such a scheme would have to represent. None of these uses was demonstrated here.

### S31 · 4.4 Limitations and pathway to monitoring applications

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS4)

Each limitation below bounds a specific claim and points to the test that would resolve it.

### S32 · Synthetic data

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS4.SSS0.Px1)

The ensemble shares one structural model, and its perturbations are prescribed rather than conditioned on data. Its plume stays in the lowest sand units and spreads more laterally than at Sleipner, where CO2 reached the uppermost layer within a few years (Chadwick and Noy, 2010; Furre et al., 2017). The reported accuracy therefore describes how well the model learns this simulator’s dynamics, not the field. Reproducing the observed layered plume by capillary-flow modelling requires fractured shale barriers (Cavanagh and Haszeldine, 2014). Ensembles with such barriers would test the model where vertical migration through the baffles dominates, a stronger test of the vertical coupling in the transition.

### S33 · Idealized anchors

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS4.SSS0.Px2)

Forecasts start from exact simulated states, whereas a real survey state is estimated from seismic and well data and is uncertain, especially for saturation below seismic detection and for pressure. Because every method starts from the same anchor, the comparison remains a valid test of propagation, but the absolute errors are likely to be optimistic. The refinement head passes the anchor residual into the forecast (Eq. (5)) and may transmit anchor errors more directly than the latent transition. Forecasts from anchors inverted from synthetic seismic data with realistic noise would show how the forecast error scales with the anchor error, and training on such anchors could teach the gate to discount unreliable detail.

### S34 · Fixed injection schedule

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS4.SSS0.Px3)

All realizations inject at one constant rate, and only the mature-plume period from about seven years after injection start is covered. The rate is a model input but never varied in training. Because elapsed time and cumulative injection are then proportional, the model cannot separate their effects, and its response to rate changes, shut-in, post-injection evolution and earlier anchors, when the plume first breaks through the baffles, is untested. Ensembles spanning these conditions are a prerequisite for using the model to compare operating scenarios.

### S35 · Physical consistency

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS4.SSS0.Px4)

Bounded saturation and positive pressure and density hold by construction, and no invalid state occurred, but mass conservation and the flow equations are not enforced. The small inventory errors and the boundary outflow are therefore learned, not guaranteed. Dissolved CO2, which contributes to long-term storage security (Ringrose et al., 2021), and temperature are not predicted. An inventory-conserving projection with an explicit boundary flux and a dissolved-CO2 variable would make the storage budget explicit.

### S36 · Generalization

[原文定位](https://arxiv.org/html/2612.33459v1#S4.SS4.SSS0.Px5)

The configuration was chosen on six development realizations. The reported performance is based on one trained world-model instance and does not quantify run-to-run variability. The held-out set samples the same ranges and structure as the training set; its three research uses and the compact-checkpoint reporting revision are described in Section 2.1. Repeated training would bound the variability, and realizations outside the prior ranges, or a closed-boundary variant with more variable pressure, would test extrapolation and the pressure forecast.

These tests differ in consequence. Every monitoring application starts from an estimated state, so the response to uncertain anchors decides whether a survey-anchored forecast is useful at all, and it should come first. Tests across operations and geology would then define where the model applies without retraining, and a comparison with Sleipner observations through a rock-physics model would finally test it against the field.

### S37 · 5 Conclusions

[原文定位](https://arxiv.org/html/2612.33459v1#S5)

This study developed and evaluated a survey-anchored latent world model that forecasts the three-dimensional state of a CO2 storage reservoir between monitoring surveys. Trained on open-boundary OPM Flow simulations derived from the Sleipner 2019 Benchmark Model, the model starts from the complete state at an assumed survey date and predicts gas saturation, pressure and gas-phase CO2 density on all 1.99 million cells and 263 layers of the learning window, without intermediate simulator states. It is important to distinguish the propagation step demonstrated here from the estimation of the survey state: the model advances a given reservoir state to the next survey, whereas inferring that state from seismic and well data is a separate inverse problem. The strength of this formulation is that each forecast starts from the survey state itself, rather than from geological parameters adjusted to match it, and computes only the interval to the next survey. All quantitative findings refer to a synthetic ensemble with one structural model, constant injection and exact initial states.

The world model forecasts where the injected CO2 resides several times more accurately than references that carry the survey state forward. Over two mature-plume intervals of up to four years, its mean spatial inventory error on six development realizations is 2.00%, against 10.92% for persistence plus tendency, 17.23% for persistence and 8.95% for a compact latent model. On six held-out realizations, its error is 1.90% (persistence plus tendency 12.04%). For the spatial inventory and for saturation, the model is more accurate than all three references in every development and held-out realization, and its error grows only from 1.42% at the first forecast report to 2.50% at the fourth. The gain is specific to the realization-dependent plume geometry: for the nearly uniform pressure and density response of the open formation, persistence plus tendency remains more accurate.

The forecasts also preserve the storage-relevant structure of the plume. They retain the vertical allocation of CO2 (layer inventory error 0.64%), including the thin high-saturation layers beneath the intra-formational shales, and forecast the inventory of every sand unit that contains CO2 more accurately than persistence plus tendency. The change in window inventory between the anchor and each target report, which includes the realization-dependent loss of CO2 across the window boundary, is forecast with a mean error of 3.1% (persistence plus tendency 10.2%). The mean absolute total-inventory error is 0.53% on the development set and 0.38% on the held-out test set. No forecast state contains an invalid value. Because the mean total-inventory error is several times smaller than the mean spatial inventory error, a forecast scored by total inventory alone would appear more accurate than it is at the scale where CO2 is placed. Storage forecasts should therefore be judged with spatial measures, such as the spatial, column, layer and sand-unit inventory errors used here.

The survey-anchored design also makes native-grid forecasting computationally light. With the state compressed laterally, all layers kept and fine-scale detail restored from the anchor, a complete interval forecast takes 0.7 s and 1.3 GB of memory on a single consumer-grade GPU, whereas one full simulation of the padded model took 2.1–6.6 h on 16 MPI processes. The timings are not a like-for-like speed-up, because a simulation restarted at the survey would cover only part of that period, but they indicate the scale of the difference. Training required about 7.9 h for the transition and 6.7 h for the refinement head, in addition to the codec and the simulations. Representation, dynamics and refinement are separate components that can be tested and improved independently, although a new codec defines a new latent space and requires the transition and head to be retrained.

Taken together, these results show that, within the prior geological ranges of a synthetic Sleipner-based ensemble, a latent world model trained on 35 simulated realizations can advance a three-dimensional CO2 storage state from one survey to the next on the native grid in less than a second, accurately by storage-relevant measures. Its value lies in the realization-specific plume geometry, which references that carry the survey state forward cannot represent. The approach complements, rather than replaces, the parameter-based surrogates used in history matching: those surrogates update the geological description from monitoring data, whereas the world model propagates the reservoir state estimated at a survey.

The limitations are discussed in Section 4.4; the most consequential are the exact initial states and the single structural model and injection schedule. The recommended path forward is (i) forecasting from anchors estimated from synthetic seismic data with realistic uncertainty, to quantify how forecast error grows with anchor error; (ii) training and testing on ensembles with varied injection schedules, structural models and boundary conditions; and (iii) replacing part of what the model now learns from data with physical constraints, such as a projection that conserves the window’s inventory budget with an explicit boundary flux.

Within a storage-monitoring cycle, a survey-anchored world model could provide the forecast between seismic surveys. After each survey, it could advance the updated state estimate to the next survey date in less than a second, giving an expected plume geometry, sand-unit inventory and pressure field against which the next survey is compared. Persistent deviations from this expectation could then serve as evidence in conformance assessment. Its low cost would also allow an ensemble of state estimates to be propagated between surveys, for example in data assimilation.

### S38 · Declaration of competing interest

[原文定位](https://arxiv.org/html/2612.33459v1#Sx1)

The authors declare that they have no known competing financial interests or personal relationships that could have influenced the work reported in this paper.

### S39 · Data and code availability

[原文定位](https://arxiv.org/html/2612.33459v1#Sx2)

The geological model was derived from the Sleipner 2019 Benchmark Model (Equinor, 2020), which is publicly available from CO2DataShare (https://doi.org/10.11582/2020.00004) under the Sleipner CO2 Reference Dataset License. All reservoir states used for training, development and testing were simulated with OPM Flow 2026.04 (Rasmussen et al., 2021), an open-source simulator available at https://opm-project.org. Section 2.1 and Appendix A describe how the realizations were constructed, simulated and screened.

The source code, trained model checkpoints, simulation metadata and the numerical records underlying all figures and tables will be released on Zenodo (DOI: 10.5281/zenodo.24133746) upon publication of the article. The simulation metadata include the design parameters and random seed of every realization. The authors’ contributions will be released under the MIT License, and material derived from the benchmark model remains subject to the Sleipner CO2 Reference Dataset License.

The simulated states themselves (47 realizations, about 22 GB) are not deposited in a public repository. The figures and tables can be reproduced from the archived records, whereas retraining the models or re-evaluating them on the native grid requires the ensemble to be simulated again following the description above.

### S40 · Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

[原文定位](https://arxiv.org/html/2612.33459v1#Sx3)

During the preparation of this work, the authors used Claude (Opus 5.5 and Fable 5.2; Anthropic) and ChatGPT (GPT-6 Astra; OpenAI) to improve the language and readability of the manuscript and to assist in writing code for generating figures and tables. After using these tools, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article.

### S41 · Funding

[原文定位](https://arxiv.org/html/2612.33459v1#Sx4)

This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

### S42 · Appendix A Simulation settings and acceptance criteria

[原文定位](https://arxiv.org/html/2612.33459v1#A1)

Table A.1 lists the simulator settings shared by all realizations. Grid dimensions, report times and the ranges of the global perturbations are given in Table 1. The reservoir-engineering units used here have the following SI equivalents: 1~\mathrm{bar}=10^{5}~\mathrm{Pa} and 1~\mathrm{mD}\approx 9.869233\times 10^{-16}~\mathrm{m}^{2} ; 1~\mathrm{Mt}=10^{9}~\mathrm{kg} .

Table A.1: Simulation settings shared by all realizations.

Item

Setting

Simulator

OPM Flow 2026.04, CO2STORE module for CO2–brine systems

Initial state

Brine-filled and hydrostatic; 88.0 bar at a datum depth of 863 m

Temperature

Prescribed profile, 32.7 ∘C at 800 m and 41.0 ∘C at 1000 m

Salinity

0.7 mol kg-1

Injection

Supercritical CO2 through two completions in the deepest sand unit, one-based (I,J,K) cells (31,43,214) and (32,43,214) ; constant 2.735\times 10^{6} kg day-1 (about 1 Mt yr-1) from 1 September 1996 to 1 December 2010

Padding rings

Eight per lateral side, cell widths doubling from 50 to 6400 m (12.75 km per side); stratigraphic layers extended with edge-replicated petrophysical properties

Lateral aquifer

Water-only Carter–Tracy aquifer on the outer lateral faces: permeability 2000 mD, porosity 0.36, total compressibility 4.6\times 10^{-5} bar-1, thickness 200 m, equivalent radius 16.94 km

Random field

Smoothed Gaussian random field f in each sand unit (filter widths of three cells vertically and four laterally), standardized per unit and clipped at \pm 2.5 ; permeability multiplied by \exp(0.25f) , 0.004f added to porosity

### S43 · A.1 Acceptance criteria

[原文定位](https://arxiv.org/html/2612.33459v1#A1.SS1)

All simulations were screened before inclusion in the dataset. The criteria were fixed for all realizations before any learning experiment. Some of them had been revised after the first simulations, as described below.

### S44 · Component accounting

[原文定位](https://arxiv.org/html/2612.33459v1#A1.SS1.SSS0.Px1)

The final ratio of simulated gas-component inventory to injected mass must be at least 0.9995. The absolute gas-component deficit may not grow by more than 10^{-4} of the injected mass between 2003 and the final report. Relative water-balance closure must be within 10^{-3} , and summary and field inventories must agree to within 10^{-3} . The original criterion bounded the change of the inventory ratio itself. It was replaced because it could not distinguish a shrinking numerical start-up deficit from a continuing loss.

### S45 · Boundary behaviour

[原文定位](https://arxiv.org/html/2612.33459v1#A1.SS1.SSS0.Px2)

In the outermost padding ring, gas saturation must not exceed 10^{-3} and water saturation must stay at or above 0.99 at every report, with no renewed gas-loss signature after gas first appears there. The original criterion required outer-face gas saturation below 10^{-6} . It was relaxed to admit trace gas in cells that remain almost entirely brine-filled.

### S46 · Local saturation

[原文定位](https://arxiv.org/html/2612.33459v1#A1.SS1.SSS0.Px3)

At most five interior cells per report may fall below the connate water saturation, with a total deficit below connate of at most 10 m3 at reservoir conditions. No aquifer-connected cell may fall below connate saturation.

Under these criteria, 47 of the 48 simulations were accepted. The rejected realization had a sub-connate deficit of 16.7 m3, and it was excluded without replacement. Across the accepted realizations, the final inventory ratio lies between 0.99952 and 1.00005. The maximum gas saturation in the outer ring is 2.7\times 10^{-5} , and the minimum water saturation there is 0.99997. At most three interior cells per report fall below connate saturation, with a maximum deficit of 2.4 m3. The maximum bottom-hole pressure is 106–108 bar. The fraction of the CO2 found outside the learning window at the final report ranges from 0.10 to 0.23. This lateral migration is one reason why the window inventory differs from the injected mass.

### S47 · Appendix B Network architecture and training settings

[原文定位](https://arxiv.org/html/2612.33459v1#A2)

Table B.1 gives the configuration and training settings of the world model and the compact latent model; Fig. 2b,c shows the transition network. The encoder and decoder of the codec are built from residual blocks (He et al., 2016) with group normalization (Wu and He, 2018) and SiLU activations. The transition is optimized with Adam (Kingma and Ba, 2015). Its control embedding \mathbf{e}_{n} is produced by a two-layer perceptron from the dimensionless controls (\bar{Q}_{n},\ \Delta t_{n}/342\ \mathrm{d},\ t_{n}/5204\ \mathrm{d}) . Here \bar{Q}_{n} is the injection rate divided by its root-mean-square training value ( 2.735\times 10^{6} kg day-1), the step length is scaled by its root-mean-square training value and the elapsed time by the simulation duration.

Table B.1: Network configuration and training settings.

Component

Configuration

State codec (1,794,406 parameters)

Geological context

Seven standardized static fields and a learned two-channel embedding of the zone index; strided (1,4,4) convolution and pointwise convolution to 64 channels

Encoder E

Downsampling of the anomaly state (Eq. 2) with the same lateral stride, addition of the geological context, four residual blocks (each two 3\times 3\times 3 convolutions), pointwise projection to 16 channels; J padded from 118 to 120

Latent field

16\times 263\times 30\times 16 (channels \times K\times J\times I )

Decoder D

Mirrors E and reconstructs the 4\times 4 lateral sub-cells of each latent column; output activations \tanh(\max(0,a)) for S_{g} and scaled softplus for p and \rho_{g}

Training

Codec and normalization statistics fitted on 20 training realizations (all 17 reports) before the other 15 were simulated, and not refitted afterwards; 30,000 updates in total following a single-realization warm-up phase; loss of Appendix C; frozen afterwards

Latent transition U_{\theta} (2,414,128 parameters)

Architecture

Widths 32/48/64/96; two stride-two convolutions from (263,30,16) to (132,15,8) and (66,8,4) , then a vertical-only stride-two convolution to a (33,8,4) bottleneck; one residual block per scale (two at the bottleneck); trilinear upsampling with skip concatenation

Conditioning

G_{L} : 16-channel pointwise projection of the geological context; injection mask B scaled by \bar{Q}_{n} ; \mathbf{e}_{n} applied by FiLM, h\mapsto(1+\gamma)h+\beta , to the normalized features of every block

Regularization

Spatial dropout ( p=0.1 ) before the second convolution of each block

Windows

One per training realization and epoch; with probability 0.5 starting at a survey anchor (day 2586 or 4047), otherwise at an intermediate report; running to the end of that interval

Training

35 training realizations; 1200 epochs (42,000 window updates, batch size one); (\beta_{1},\beta_{2})=(0.9,0.999) ; gradient-norm clipping at 1.0; cosine learning rate 10^{-4}\rightarrow 10^{-5} ; 7.9 h, peak memory 5.7 GB

Refinement head R_{\phi} (104,982 parameters)

Architecture

Native resolution; 3\times 3\times 3 input layer of width 24, three residual blocks, zero-initialized pointwise output layer

Inputs

c(\widetilde{\mathbf{x}}_{t}) , c(\mathbf{x}_{t_{s}}) , \mathbf{r}_{s} , standardized static geology, normalized lead time (t-t_{s})/4\ \mathrm{yr}

Training

Codec and transition frozen; 12,000 window updates; cosine learning rate 10^{-3}\rightarrow 10^{-4} ; native-grid loss only; 6.7 h, peak memory 8.8 GB

Compact latent model

Configuration

Codec width 16, eight latent channels; \approx 26{,}000 transition parameters; same autoregressive window schedule and objective, 20-realization training subset; 24,000 transition updates (1,200 epochs), same checkpoint on both evaluation splits

Hardware

One NVIDIA GeForce RTX 2080 Ti GPU, float32 precision

### S48 · Appendix C Loss definitions

[原文定位](https://arxiv.org/html/2612.33459v1#A3)

Let N be the number of native cells and s_{q} the global training scale of channel q\in\{S_{g},p,\rho_{g}\} . For one predicted state, the native loss in Eq. (6) is

\displaystyle\mathcal{L}_{x}={}

\displaystyle\sum_{q}\frac{1}{N}\sum_{c}\left(\frac{\widehat{x}_{q,c}-x_{q,c}}{s_{q}}\right)^{2}

\displaystyle{}+\mathcal{L}_{\mathrm{low}}+\mathcal{L}_{\mathrm{foot}}+\mathcal{L}_{\mathrm{mass}},

(C.1)

\displaystyle\mathcal{L}_{\mathrm{low}}={}

\displaystyle\frac{1}{N}\sum_{c}\Big[\operatorname{asinh}\!\big(\widehat{S}_{g,c}/0.01\big)

\displaystyle\qquad{}-\operatorname{asinh}\!\big(S_{g,c}/0.01\big)\Big]^{2},

(C.2)

\displaystyle\mathcal{L}_{\mathrm{mass}}={}

\displaystyle\left[\frac{\widehat{M}-M}{\max(M,\,0.01M_{*})}\right]^{2},

(C.3)

where M_{*} is the mean window inventory of the training realizations at the final report. For each horizontal column, let f_{ji}=\max_{k}S_{g,kji} and \psi(f)=f/(f+0.01) . Then

\mathcal{L}_{\mathrm{foot}}=\frac{1}{N_{IJ}}\sum_{j,i}\big[\psi(\widehat{f}_{ji})-\psi(f_{ji})\big]^{2},

(C.4)

with N_{IJ} the number of columns. The four native terms have unit weight. The channel scales s_{q} are the global state scales even though pressure and density are encoded as anomalies, so the native loss is dominated by saturation. The refinement head is trained with the same native loss and has no latent terms. During codec training the mass term uses the fixed denominator M_{*} , and the low-saturation and footprint terms are introduced in stages of the curriculum.

The latent terms are mean squared errors of the standardized latent field. \mathcal{L}_{z} averages over all channels, latent cells and predicted reports. \mathcal{L}_{z,\mathrm{plume}} averages over the latent cells covered by the target plume, obtained by max-pooling the target mask S_{g}>0.01 to the latent grid; the count of selected cells is clamped below at one. The plume mask is used only in the loss.

### S49 · Acknowledgements

[原文定位](https://arxiv.org/html/2612.33459v1#Ax1)

The authors acknowledge the Sleipner Group, including Equinor and its partners, for making the Sleipner 2019 Benchmark Model available through CO2DataShare under the Sleipner CO2 Reference Dataset License (Equinor, 2020). The geological model used to construct the simulation ensemble in this study was derived from this benchmark model.

### S50 · References

[原文定位](https://arxiv.org/html/2612.33459v1#bib)

Arts et al. (2004)

Arts, R., Eiken, O.,

Chadwick, A., Zweigel, P.,

van der Meer, L., Zinszner, B.,

2004.

Monitoring of CO2 injected at Sleipner using

time-lapse seismic data.

Energy 29,

1383–1392.

doi:10.1016/j.energy.2004.03.072.

Bengio et al. (2015)

Bengio, S., Vinyals, O.,

Jaitly, N., Shazeer, N.,

2015.

Scheduled Sampling for Sequence Prediction with

Recurrent Neural Networks, in: Advances in Neural

Information Processing Systems 28, Curran Associates,

Inc.. pp. 1171–1179.

URL: https://proceedings.neurips.cc/paper/2015/hash/e995f98d56967d946471af29d7bf99f1-Abstract.html.

Boait et al. (2012)

Boait, F.C., White, N.J.,

Bickle, M.J., Chadwick, R.A.,

Neufeld, J.A., Huppert, H.E.,

2012.

Spatial and temporal evolution of injected CO2 at

the Sleipner Field, North Sea.

Journal of Geophysical Research: Solid Earth

117.

doi:10.1029/2011jb008603.

Bui et al. (2018)

Bui, M., Adjiman, C.S.,

Bardow, A., Anthony, E.J.,

Boston, A., Brown, S.,

Fennell, P.S., Fuss, S.,

Galindo, A., Hackett, L.A.,

Hallett, J.P., Herzog, H.J.,

Jackson, G., Kemper, J.,

Krevor, S., Maitland, G.C.,

Matuszewski, M., Metcalfe, I.S.,

Petit, C., Puxty, G.,

Reimer, J., Reiner, D.M.,

Rubin, E.S., Scott, S.A.,

Shah, N., Smit, B.,

Trusler, J.P.M., Webley, P.,

Wilcox, J., Mac Dowell, N.,

2018.

Carbon capture and storage (CCS): the way forward.

Energy & Environmental Science

11, 1062–1176.

doi:10.1039/c7ee02342a.

Carter and Tracy (1960)

Carter, R., Tracy, G.,

1960.

An Improved Method for Calculating Water Influx.

Transactions of the AIME 219,

415–417.

doi:10.2118/1626-g.

Cavanagh and Haszeldine (2014)

Cavanagh, A.J., Haszeldine, R.S.,

2014.

The Sleipner storage site: Capillary flow modeling

of a layered CO2 plume requires fractured shale barriers within the Utsira

Formation.

International Journal of Greenhouse Gas Control

21, 101–112.

doi:10.1016/j.ijggc.2013.11.017.

Chadwick et al. (2004)

Chadwick, R., Zweigel, P.,

Gregersen, U., Kirby, G.,

Holloway, S., Johannessen, P.,

2004.

Geological reservoir characterization of a CO2

storage site: The Utsira Sand, Sleipner, northern North Sea.

Energy 29,

1371–1381.

doi:10.1016/j.energy.2004.03.071.

Chadwick and Noy (2010)

Chadwick, R.A., Noy, D.J.,

2010.

History-matching flow simulations and time-lapse

seismic data from the Sleipner CO2 plume.

Geological Society, London, Petroleum Geology

Conference Series 7, 1171–1182.

doi:10.1144/0071171.

Equinor (2020)

Equinor, 2020.

Sleipner 2019 Benchmark Model.

URL: https://doi.org/10.11582/2020.00004,

doi:10.11582/2020.00004.

Furre et al. (2017)

Furre, A.K., Eiken, O.,

Alnes, H., Vevatne, J.N.,

Kiær, A.F., 2017.

20 Years of Monitoring CO2-injection at

Sleipner.

Energy Procedia 114,

3916–3926.

doi:10.1016/j.egypro.2017.03.1523.

Grady et al. (2023)

Grady, T.J., Khan, R.,

Louboutin, M., Yin, Z.,

Witte, P.A., Chandra, R.,

Hewett, R.J., Herrmann, F.J.,

2023.

Model-parallel Fourier neural operators as learned

surrogates for large-scale parametric PDEs.

Computers & Geosciences 178,

105402.

doi:10.1016/j.cageo.2023.105402.

Ha and Schmidhuber (2018)

Ha, D., Schmidhuber, J.,

2018.

World Models.

arXiv preprint arXiv:1803.10122.

doi:10.48550/arXiv.1803.10122.

Hafner et al. (2025)

Hafner, D., Pasukonis, J.,

Ba, J., Lillicrap, T.,

2025.

Mastering diverse control tasks through world

models.

Nature 640,

647–653.

doi:10.1038/s41586-025-08744-2.

He et al. (2016)

He, K., Zhang, X., Ren,

S., Sun, J., 2016.

Deep Residual Learning for Image Recognition, in:

2016 IEEE Conference on Computer Vision and Pattern

Recognition (CVPR), pp. 770–778.

doi:10.1109/cvpr.2016.90.

Jin et al. (2020)

Jin, Z.L., Liu, Y.,

Durlofsky, L.J., 2020.

Deep-learning-based surrogate model for reservoir

simulation with time-varying well controls.

Journal of Petroleum Science and Engineering

192, 107273.

doi:10.1016/j.petrol.2020.107273.

Kingma and Ba (2015)

Kingma, D.P., Ba, J., 2015.

Adam: A method for stochastic optimization, in:

International Conference on Learning Representations.

URL: https://arxiv.org/abs/1412.6980.

Kochkov et al. (2021)

Kochkov, D., Smith, J.A.,

Alieva, A., Wang, Q.,

Brenner, M.P., Hoyer, S.,

2021.

Machine learning–accelerated computational fluid

dynamics.

Proceedings of the National Academy of Sciences

118, e2101784118.

doi:10.1073/pnas.2101784118.

Li et al. (2021)

Li, Z., Kovachki, N.,

Azizzadenesheli, K., Liu, B.,

Bhattacharya, K., Stuart, A.,

Anandkumar, A., 2021.

Fourier Neural Operator for Parametric Partial

Differential Equations, in: International Conference on

Learning Representations.

URL: https://openreview.net/forum?id=c8P9NQVtmnO.

Lippe et al. (2023)

Lippe, P., Veeling, B.,

Perdikaris, P., Turner, R.,

Brandstetter, J., 2023.

PDE-Refiner: Achieving Accurate Long Rollouts with

Neural PDE Solvers, in: Advances in Neural Information

Processing Systems 36, pp. 67398–67433.

doi:10.52202/075280-2946.

Lumley (2010)

Lumley, D., 2010.

4D seismic monitoring of CO2 sequestration.

The Leading Edge 29,

150–155.

doi:10.1190/1.3304817.

McKay et al. (1979)

McKay, M.D., Beckman, R.J.,

Conover, W.J., 1979.

Comparison of Three Methods for Selecting Values of

Input Variables in the Analysis of Output from a Computer Code.

Technometrics 21,

239–245.

doi:10.1080/00401706.1979.10489755.

Mo et al. (2019)

Mo, S., Zhu, Y., Zabaras,

N., Shi, X., Wu, J.,

2019.

Deep Convolutional Encoder-Decoder Networks for

Uncertainty Quantification of Dynamic Multiphase Flow in Heterogeneous

Media.

Water Resources Research 55,

703–728.

doi:10.1029/2018wr023528.

Nilsen et al. (2017)

Nilsen, H.M., Krogstad, S.,

Andersen, O., Allen, R.,

Lie, K.A., 2017.

Using Sensitivities and Vertical-equilibrium Models

for Parameter Estimation of CO2 Injection Models with Application to

Sleipner Data.

Energy Procedia 114,

3476–3495.

doi:10.1016/j.egypro.2017.03.1478.

Perez et al. (2018)

Perez, E., Strub, F.,

de Vries, H., Dumoulin, V.,

Courville, A., 2018.

FiLM: Visual reasoning with a general conditioning

layer.

Proceedings of the AAAI Conference on Artificial

Intelligence 32, 3942–3951.

doi:10.1609/aaai.v32i1.11671.

Rasmussen et al. (2021)

Rasmussen, A.F., Sandve, T.H.,

Bao, K., Lauser, A.,

Hove, J., Skaflestad, B.,

Klöfkorn, R., Blatt, M.,

Rustad, A.B., Sævareid, O.,

Lie, K.A., Thune, A.,

2021.

The Open Porous Media Flow reservoir simulator.

Computers & Mathematics with Applications

81, 159–185.

doi:10.1016/j.camwa.2020.05.014.

Ringrose et al. (2021)

Ringrose, P.S., Furre, A.K.,

Gilfillan, S.M., Krevor, S.,

Landrø, M., Leslie, R.,

Meckel, T., Nazarian, B.,

Zahid, A., 2021.

Storage of Carbon Dioxide in Saline Aquifers:

Physicochemical Processes, Key Constraints, and Scale-Up Potential.

Annual Review of Chemical and Biomolecular

Engineering 12, 471–494.

doi:10.1146/annurev-chembioeng-093020-091447.

Ronneberger et al. (2015)

Ronneberger, O., Fischer, P.,

Brox, T., 2015.

U-Net: Convolutional networks for biomedical image

segmentation, in: Medical Image Computing and

Computer-Assisted Intervention – MICCAI 2015,

Springer. pp. 234–241.

doi:10.1007/978-3-319-24574-4_28.

Sanchez-Gonzalez et al. (2020)

Sanchez-Gonzalez, A., Godwin, J.,

Pfaff, T., Ying, R.,

Leskovec, J., Battaglia, P.W.,

2020.

Learning to Simulate Complex Physics with Graph

Networks, in: Proceedings of the 37th International

Conference on Machine Learning, Proceedings of Machine Learning Research

119, PMLR. pp. 8459–8468.

URL: https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html.

Singh et al. (2010)

Singh, V., Cavanagh, A.,

Hansen, H., Nazarian, B.,

Iding, M., Ringrose, P.,

2010.

Reservoir Modeling of CO2 Plume Behavior

Calibrated Against Monitoring Data From Sleipner, Norway, in:

SPE Annual Technical Conference and Exhibition.

doi:10.2118/134891-ms.

Srivastava et al. (2014)

Srivastava, N., Hinton, G.,

Krizhevsky, A., Sutskever, I.,

Salakhutdinov, R., 2014.

Dropout: A Simple Way to Prevent Neural Networks

from Overfitting.

Journal of Machine Learning Research

15, 1929–1958.

URL: https://jmlr.org/papers/v15/srivastava14a.html.

Tang et al. (2021a)

Tang, H., Fu, P., Sherman,

C.S., Zhang, J., Ju, X.,

Hamon, F., Azzolina, N.A.,

Burton-Kelly, M., Morris, J.P.,

2021a.

A deep learning-accelerated data assimilation and

forecasting workflow for commercial-scale geologic carbon storage.

International Journal of Greenhouse Gas Control

112, 103488.

doi:10.1016/j.ijggc.2021.103488.

Tang et al. (2022)

Tang, M., Ju, X.,

Durlofsky, L.J., 2022.

Deep-learning-based coupled flow-geomechanics

surrogate model for CO2 sequestration.

International Journal of Greenhouse Gas Control

118, 103692.

doi:10.1016/j.ijggc.2022.103692.

Tang et al. (2020)

Tang, M., Liu, Y.,

Durlofsky, L.J., 2020.

A deep-learning-based surrogate model for data

assimilation in dynamic subsurface flow problems.

Journal of Computational Physics

413, 109456.

doi:10.1016/j.jcp.2020.109456.

Tang et al. (2021b)

Tang, M., Liu, Y.,

Durlofsky, L.J., 2021b.

Deep-learning-based surrogate flow modeling and

geological parameterization for data assimilation in 3D subsurface flow.

Computer Methods in Applied Mechanics and

Engineering 376, 113636.

doi:10.1016/j.cma.2020.113636.

Tompson et al. (2015)

Tompson, J., Goroshin, R.,

Jain, A., LeCun, Y.,

Bregler, C., 2015.

Efficient object localization using Convolutional

Networks, in: 2015 IEEE Conference on Computer Vision

and Pattern Recognition (CVPR), pp. 648–656.

doi:10.1109/cvpr.2015.7298664.

Wang and Durlofsky (2025)

Wang, N., Durlofsky, L.J.,

2025.

Deep learning framework for history matching CO2

storage with 4D seismic and monitoring well data.

Geoenergy Science and Engineering

248, 213736.

doi:10.1016/j.geoen.2025.213736.

Watter et al. (2015)

Watter, M., Springenberg, J.T.,

Boedecker, J., Riedmiller, M.,

2015.

Embed to Control: A Locally Linear Latent Dynamics

Model for Control from Raw Images, in: Advances in

Neural Information Processing Systems 28, Curran

Associates, Inc.. pp. 2746–2754.

URL: https://proceedings.neurips.cc/paper/2015/hash/a1afc58c6ca9540d057299ec3016d726-Abstract.html.

Wen et al. (2022)

Wen, G., Li, Z.,

Azizzadenesheli, K., Anandkumar, A.,

Benson, S.M., 2022.

U-FNO—An enhanced Fourier neural operator-based

deep-learning model for multiphase flow.

Advances in Water Resources 163,

104180.

doi:10.1016/j.advwatres.2022.104180.

Wen et al. (2023)

Wen, G., Li, Z., Long,

Q., Azizzadenesheli, K., Anandkumar, A.,

Benson, S.M., 2023.

Real-time high-resolution CO2 geological storage

prediction using nested Fourier neural operators.

Energy & Environmental Science

16, 1732–1741.

doi:10.1039/D2EE04204E.

Wen et al. (2021)

Wen, G., Tang, M., Benson,

S.M., 2021.

Towards a predictor for CO2 plume migration

using deep neural networks.

International Journal of Greenhouse Gas Control

105, 103223.

doi:10.1016/j.ijggc.2020.103223.

Wu and He (2018)

Wu, Y., He, K., 2018.

Group Normalization.

pp. 3–19.

doi:10.1007/978-3-030-01261-8_1.

Yan et al. (2022)

Yan, B., Chen, B.,

Robert Harp, D., Jia, W.,

Pawar, R.J., 2022.

A robust deep learning workflow to predict

multiphase flow behavior during geological CO2 sequestration injection and

Post-Injection periods.

Journal of Hydrology 607,

127542.

doi:10.1016/j.jhydrol.2022.127542.

Zhong et al. (2019)

Zhong, Z., Sun, A.Y.,

Jeong, H., 2019.

Predicting CO2 Plume Migration in Heterogeneous

Formations Using Conditional Deep Convolutional Generative Adversarial

Network.

Water Resources Research 55,

5830–5851.

doi:10.1029/2018wr024592.
