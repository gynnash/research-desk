---
schema_version: 1
kind: original_snapshot
title: 'WorldRuler: Interactive World Modeling under Configurable Rules'
source_id: paper-3f95b6a1-50f1-4f8a-9045-f8ba0b0976ed
source: arXiv
authors:
- Zhai, Mingliang
- Li, Chuanhao
- Tan, Jiaming
- Li, Zhen
- Wu, Yuwei
- Jia, Yunde
- Meng, Zian
- Yin, Yuanyang
- Zhang, Kaipeng
published_at: '2026-11-18'
source_version: v2
topics:
- world-model
source_url: https://arxiv.org/abs/2611.24869v2
captured_at: '2026-11-23T08:59:23.451399+00:00'
content_sha256: 5f2f31472252af63ae056ee00b4e4694837943a1c223a3b482040a090c1cadc5
coverage: full_text
research_coverage: full_text
---

# WorldRuler: Interactive World Modeling under Configurable Rules

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.24869v2)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.24869v2)；响应 SHA-256：`c97b2270ba6c5adff93211342b3f1de83c2a47c2431dd53ffa6cb213f59838c2`；抓取时间：2026-11-23T08:58:59.981708+00:00。
- [text/html](https://arxiv.org/html/2611.24869v2)；响应 SHA-256：`a8bcd196926e101011f8e695f25b103205d9e86aef6416fb8ce31dae3d114ed3`；抓取时间：2026-11-23T08:59:02.911613+00:00。

## 抽取正文

### S1 · Front matter

[原文定位](https://arxiv.org/html/2611.24869v2)

\github

https://alaya-lab.github.io/WorldRuler

\Codehttps://github.com/AlayaLab/WorldRuler

\Datahttps://huggingface.co/datasets/AlayaLab/RuleVerse

\contactchuanhao.li@shanda.com

### S2 · WorldRuler: Interactive World Modeling under Configurable Rules

[原文定位](https://arxiv.org/html/2611.24869v2)

Mingliang Zhai*

Affiliation: Alaya Lab

Affiliation: Beijing Institute of Technology

Chuanhao Li \dagger

Affiliation: Alaya Lab

Jiaming Tan

Affiliation: Alaya Lab

Affiliation: Beijing Institute of Technology

Zhen Li

Affiliation: Alaya Lab

Affiliation: The University of Tokyo

Yuwei Wu

Affiliation: Beijing Institute of Technology

Yunde Jia

Affiliation: Shenzhen MSU-BIT University

Zian Meng

Affiliation: Shanghai Innovation Institute

Yuanyang Yin

Affiliation: Shanghai Innovation Institute

Kaipeng Zhang

Affiliation: Alaya Lab

Affiliation: Shanghai Innovation Institute

### S3 · Abstract

[原文定位](https://arxiv.org/html/2611.24869v2#abstract1)

Rules govern how player actions change interactive worlds.

Different rules create distinct gameplay experiences within similar scenes and action spaces.

For customizable gameplay, generative world models must follow user-defined rules beyond real-world behaviors.

However, realizing user-defined rules presents two challenges: Rule-State Persistence and Rule-to-Visual Realization.

The former requires preserving rule definitions, dependencies, and world states across saving and loading, so that restored worlds follow the established rules.

The latter requires accurately realizing rule-induced changes on designated objects and attributes, particularly when affected objects are unseen.

In this paper, we propose WorldRuler, which organizes rule definitions, dependencies, and object states in an executable 3D rule graph and connects rule execution, video generation, and perceptual feedback in a closed loop.

The graph supports joint saving and restoration of rules and world states, while dynamic object binding grounds rule-specified entities in visual instances and uses stored states to constrain generation from their first appearance.

We further introduce object attribute state replacement and counterfactual reconstruction training, enabling accurate attribute control and compatible appearance and motion changes while limiting interference with unrelated content.

We develop an automated data collection and annotation pipeline using GTA-V and Habitat to construct RuleVerse, a dataset of rule-driven interactions with detailed state and event annotations, including cases where rules take effect before affected objects become visible.

Extensive experiments demonstrate the effectiveness of WorldRuler in preserving rule-state consistency across saving and loading and accurately realizing rule outcomes on designated objects and attributes.

††date: November 19, 2026††footnotetext: * Work done during internship at Alaya Lab, \dagger Corresponding author

Figure 1:

WorldRuler enables persistent, rule-governed generative worlds.

The saved rules and world state allow the player to collect the key and open the door after loading, demonstrating Rule-State Persistence and Rule-to-Visual Realization.

### S4 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.24869v2#S1)

Rules govern the consequences of player actions, creating different gameplay goals and strategies even within similar scenes and action spaces Hunicke et al. (2004).

For example, Cat Mario subverts conventional game rules, where seemingly safe platforms collapse and power-ups can kill players, while It Takes Two introduces unique interaction rules, such as using nails to create paths across otherwise impassable gaps.

These examples motivate generative game worlds He et al. (2025); Chen et al. (2026a) that consistently follow user-defined rules beyond conventional real-world behaviors.

Achieving this goal requires connecting user-defined interaction logic with world-state maintenance and visual generation.

Code World Model Chen et al. (2026b) and Programmable World Model Huang et al. (2026) maintain executable world states and translate them into video generation conditions.

Supporting persistent interaction requires both Rule-State Persistence across saving and loading and Rule-to-Visual Realization on designated visual instances.

Rule-State Persistence requires jointly preserving rule definitions, dependencies, and world states across saving and loading.

As shown in Figure 1, consider a rule chain in which a sword attack defeats a monster, the monster drops a key, and the key unlocks a door.

If the player saves before collecting the key, restoration must preserve the defeated monster, dropped key, closed door, and remaining rules.

A restorable world must therefore retain the states and rule dependencies that govern future interactions, including information absent from the current view.

Rule-to-Visual Realization requires grounding rule-specified objects and attributes in visual instances to realize changes at the correct time.

This is particularly important when the affected object is initially unseen Duan et al. (2026); Gu et al. (2026).

For example, if a switch opens a gate outside the current view, the gate should already be open when the player first sees it.

The stored state must constrain this first appearance and remain effective in subsequent interactions.

Graph representations provide structured conditions for object relations and interactions in video generation Shah et al. (2026); Park et al. (2026).

Custom rules further require persistent object binding and attribute control that supports compatible appearance and motion changes without disrupting unrelated content Li et al. (2025); Chu et al. (2025).

In this paper, we propose WorldRuler, which connects rule execution, video generation, and perceptual feedback through an executable 3D rule graph.

The graph organizes rule definitions, dependencies, object identities, and attribute states together with spatial information. Rules and world states are saved and restored jointly, allowing subsequent actions to be evaluated against the restored conditions.

Dynamic object binding associates rule-specified entities with visual instances and uses stored states to constrain generation from their first appearance.

Perceptual feedback verifies generated outcomes and updates object correspondences and local geometry for subsequent binding and generation, while keeping rule-prescribed states separate from visual evidence.

To enforce these rule-prescribed states, we introduce an object attribute state replacement mechanism that reads object attribute states during denoising and replaces them according to the prescribed targets, correcting deviations in the controlled attributes.

We complement this mechanism with counterfactual reconstruction training to produce coherent visual outcomes.

Counterfactual reconstruction learns the visual realization of each state, while paired supervision encourages compatible changes and preservation of unrelated content.

Training constrains these visual adjustments to remain compatible with the prescribed states, supporting the required appearance and motion changes while limiting interference with other objects and attributes.

To support counterfactual reconstruction training and rule consistency evaluation, we develop an automated data collection and annotation pipeline using GTA-V and Habitat Puig et al. (2024), resulting in RuleVerse, a dataset of rule-driven interactions with detailed annotations of object states, trigger conditions, rule consequences, and event timing.

RuleVerse covers diverse triggers and state changes, multi-step rule dependencies, and rules that take effect before the affected objects become visible.

RuleVerse supports the evaluation of rule-state consistency across saving and loading, the accurate realization of prescribed outcomes on designated objects and attributes, and preservation of unrelated content.

Experiments on the public WorldState-Bench Ki et al. (2026) and our RuleVerse demonstrate the effectiveness of WorldRuler.

In summary, our contributions are threefold:

•

We propose WorldRuler, an executable 3D rule graph framework with dynamic object binding and perceptual feedback for rule persistence and visual realization.

•

We introduce object attribute state replacement with counterfactual reconstruction training to realize prescribed changes while preserving unrelated content.

•

We construct RuleVerse through automated data collection and annotation in GTA-V and Habitat, supporting counterfactual training and rule consistency evaluation.

### S5 · 2.1 Video World Models

[原文定位](https://arxiv.org/html/2611.24869v2#S2.SS1)

Video world models predict observations from visual history and actions for exploration Kim et al. (2020); Yang et al. (2024).

Early methods learn environment dynamics and action-conditioned generation Bruce et al. (2024); Alonso et al. (2024); Valevski et al. (2025).

Recent work advances real-time control and long-horizon consistency.

Yume1.5 Mao et al. (2026) combines context compression and attention distillation for real-time generation with text-controlled events.

Long interactions, however, introduce inconsistencies when revisiting scenes.

WorldPlay Sun et al. (2025) improves geometric consistency through reconstituted context memory.

Matrix-Game 3.0 Wang et al. (2026) combines camera-aware memory retrieval and self-correction training.

AlayaWorld Team et al. (2026) uses a streaming 3D point cache for spatiotemporal consistency.

AlayaVista Tan et al. (2026) uses panoramic latent states and viewport rendering for perspective generation.

Alaya-EVOKE Yin et al. (2026) combines external spatial memory with long-horizon supervision.

Despite these advances, persistent adherence to user-defined rules remains insufficiently addressed.

WorldRuler maintains rule states to constrain subsequent video generation.

### S6 · 2.2 Controllable Video Generation

[原文定位](https://arxiv.org/html/2611.24869v2#S2.SS2)

Controllable video generation aims to realize specified changes while preserving unrelated content.

Early methods use camera poses and motion trajectories for generation control Wang et al. (2024); He et al. (2024); Yin et al. (2023).

H3-World Chen et al. (2026a) translates language instructions into aligned character and camera controls.

More complex object and structural changes require explicit representations.

WorldCraft Gu et al. (2026) uses 3D representations and world-coordinate constraints for object manipulation.

CustomX Wang et al. (2025) customizes characters, actions, and scenes using 3D assets.

SolarRenderer Fang et al. (2026) adapts pretrained video generators to structured scene representations.

GraphVid Shah et al. (2026) uses interaction graphs for multi-entity control.

Park et al. Park et al. (2026) introduce graph-aligned denoising supervision through paired video-graph modifications.

However, these methods do not explicitly maintain rule-dependent states across interactions.

WorldRuler binds executable rule states to persistent visual instances and uses attribute replacement to realize prescribed changes on designated objects while preserving unrelated visual content.

### S7 · 2.3 State and Rules in World Models

[原文定位](https://arxiv.org/html/2611.24869v2#S2.SS3)

Persistent states maintain interaction consequences beyond current observations.

Early world models learn latent dynamics Ha and Schmidhuber (2018); Hafner et al. (2025), and structured representations capture object identities and spatial relationships Wu et al. (2023).

However, unobserved states cannot always be recovered from visual history.

LiveWorld Duan et al. (2026) models dynamic objects outside the current view.

Executable logic enables explicit control over state transitions.

Code World Model Chen et al. (2026b) uses a coding agent to maintain world states and compile them into proxy videos.

Programmable World Model Huang et al. (2026) maintains global states through executable programs and converts them into spatial generation conditions.

State World Models Ki et al. (2026) execute interaction rules and updates states using generated observations.

Building on explicit state maintenance and rule execution, WorldRuler jointly restores rule definitions, dependencies, and execution states, ensuring their consequences are realized on designated visual instances.

### S8 · 3.1 Problem Formulation and Overview

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS1)

Given an initial visual observation I_{0} , user-defined rules \mathcal{R} , and a sequence of player actions, WorldRuler generates interactive videos that follow these rules.

An executable 3D rule graph \mathcal{G}_{t} maintains rule definitions and dependencies, an execution state X_{t} records object attributes and rule progress, and bindings \mathcal{B}_{t} associate rule entities with 3D objects and visual instances.

Together, these representations determine subsequent interactions and persist when objects leave the view or a session is saved.

As shown in Fig. 2, generation proceeds in consecutive windows.

For window n , the executor evaluates actions U_{n} against the current state and produces a sequence of object states \mathcal{S}_{n} .

These states and their spatial bindings form generation conditions C_{n}

\displaystyle\widehat{V}_{n}

\displaystyle\sim p_{\theta,\phi}\!\left(V_{n}\mid I_{0},H_{n},U_{n},C_{n}\right),

(1)

\displaystyle C_{n}

\displaystyle=\operatorname{Condition}\!\left(\mathcal{G}_{n},\mathcal{B}_{n},\mathcal{S}_{n}\right),

where H_{n} denotes previously generated visual context, \theta denotes the video generator parameters, and \phi denotes trainable attribute replacement parameters.

The state sequence follows from actions and rule execution within the current window, without future outcomes from reference videos.

Object binding identifies where rule targets apply, attribute replacement corrects those regions during denoising, and perception updates correspondences and event evidence for subsequent windows.

The graph and its joint checkpoint support Rule-State Persistence, while binding and replacement support Rule-to-Visual Realization.

Figure 2:

Overview of WorldRuler.

Rule execution updates persistent object states, dynamic binding associates rule entities with 3D instances and their current image regions, and local attribute replacement corrects denoising estimates for the next sampling update.

Rules, states, execution progress, and bindings are saved and restored jointly.

Independent perceptual feedback informs subsequent windows.

Scene and point cloud images come from the demo visualization, while the remaining flows and gate-state comparison illustrate the mechanism.

### S9 · 3.2 Executable 3D Rule Graph and Persistence

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS2)

The rule graph organizes object identities, spatial information, and interaction logic in a shared representation.

Object nodes carry persistent identities, semantic descriptions, 3D support, and attribute states.

Rule nodes specify triggers, state preconditions, and effect assignments.

Typed edges distinguish action subjects, action targets, precondition objects, and effect targets, allowing a consequence to occur away from its trigger.

Shared attributes and event conditions express dependencies between rules.

For example, collecting a key changes the possession state required by an unlocking rule.

Initial objects and spatial information are established from the initial observation and available scene geometry.

References to objects that cannot yet be localized remain in the graph for later binding.

Let S_{t} collect object attributes and let q_{t} contain event history, rule activation records, transition progress, and pending effects.

The execution state is X_{t}=(S_{t},q_{t}) and evolves according to

X_{t+1}=\operatorname{Execute}_{\mathcal{R}}\!\left(X_{t},u_{t},e_{t}\right),

(2)

where u_{t} is the current action and e_{t} is accepted event evidence.

The executor evaluates action, state, spatial, and event-order conditions before assigning effects to their designated objects.

Rules requiring action completion consume confirmed completion events, so an action request alone does not satisfy them.

Unknown attributes remain explicitly unknown and cannot satisfy a precondition through negation.

For changes with a duration, the state records current values, targets, and transition progress.

Generation receives the effective value at each time, while dependent predicates respect transition completion.

This prevents a partially opening door from prematurely satisfying an open-door condition.

Effects on invisible objects persist in the state. When an effect target is unresolved, the system retains its description, rule provenance, and event time until the target can be bound.

A checkpoint jointly serializes the graph, execution state, and bindings

\displaystyle\mathcal{C}_{t}

\displaystyle=\operatorname{Save}\!\left(\mathcal{G}_{t},X_{t},\mathcal{B}_{t}\right),

(3)

\displaystyle\operatorname{Load}(\mathcal{C}_{t})

\displaystyle=\left(\mathcal{G}_{t},X_{t},\mathcal{B}_{t}\right).

The checkpoint path in Fig. 2 restores rule definitions, object identities, and execution progress so that subsequent actions continue from the saved conditions.

For example, a checkpoint taken after defeating a monster but before collecting its key retains the defeated monster, the key on the ground, the closed door, and the remaining collection and unlocking rules.

Continuing generation additionally requires visual boundary context corresponding to the restored state.

Images may vary with sampling, while identical subsequent actions and event evidence should produce consistent rule decisions.

### S10 · 3.3 Dynamic Object Binding and Perceptual Feedback

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS3)

Dynamic object binding first identifies which scene instance a rule addresses and then determines where that instance can be controlled in the current view.

Semantic, appearance, and spatial consistency associate candidate instances with rule entities, and \mathcal{B}_{t} stores these correspondences.

Objects of the same category retain distinct identities, while viewpoint changes, occlusion, and reappearance preserve established bindings.

For localized objects, camera projection and instance segmentation Ravi et al. (2024) provide spatiotemporal masks M_{i} , restricted by visibility and occlusion.

Rules can update an object’s persistent state while it is invisible.

Given an established 3D binding, the stored state is assigned to the projected region before generating the window in which the object first appears.

A gate opened outside the view is therefore conditioned as open from its first appearance, without repeating the opening action.

Effects on entirely unlocalized entities remain pending until reliable correspondences become available.

First-appearance control thus depends on spatial grounding established before generation.

The executed scene geometry guides layout, camera motion, and object motion, while effective states and changes form global and object-level visual descriptions.

Each local condition specifies an identity, spatiotemporal support, and structured attribute targets.

Surface changes use object surface support, while motion and deformation cover the current geometry and rule-executed trajectory, excluding foreground occluders and unrelated instances.

Unknown attributes are omitted from local control, and completed changes persist as resulting-state conditions.

Perception independently estimates identity, visibility, visual attributes, and action completion from generated frames, without receiving desired rule outcomes as answer cues.

Evidence passing identity, confidence, and temporal validity checks updates bindings, local geometry, and ordinary observable state, and supplies events for subsequent rules that require visual confirmation.

Rule-prescribed states and observed outcomes are recorded separately.

If a gate appears closed despite an open-state requirement, the prescribed state is retained, and the observed discrepancy guides correction in subsequent generation windows.

Feedback affects only windows generated after its acceptance, without rewriting delivered video or treating unconfirmed outcomes as successful.

### S11 · 3.4 Object Attribute State Replacement

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS4)

Object binding determines the support of an edit, and attribute state replacement adjusts its visual representation to the rule target.

Figure 3(a) expands the Replace module in the overview into local attribute reading, target correction, and insertion into the sampling update.

### S12 · Reading Local Attributes.

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS4.SSS0.Px1)

Let z_{\sigma} denote the video latent at noise level \sigma>0 and let v_{\theta} be the predicted velocity. Under the generator’s parameterization, the clean estimate is

\widehat{z}_{0}=z_{\sigma}+\sigma v_{\theta}(z_{\sigma},\sigma,C_{n}).

(4)

We omit window and latent-frame indices below. Pooling over the object mask yields local features a_{i}=\operatorname{Pool}_{M_{i}}(\widehat{z}_{0}) .

Dynamic regions map to a fixed canonical grid within the object bounds, using only cells with valid spatial support.

A frozen affine reader estimates current attributes from visual features as \widehat{s}_{i}=A_{i}a_{i}+b_{i} .

It is fitted independently on annotated real training videos and receives no rule targets.

Rule execution supplies the currently effective target s_{i}^{\star} , yielding the discrepancy \delta_{i}=s_{i}^{\star}-\widehat{s}_{i} .

### S13 · Attribute Correction and Compatible Adjustment.

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS4.SSS0.Px2)

We separate direct attribute correction from compatible visual adjustments, as satisfying the attribute readout alone does not guarantee coherent appearance and motion changes.

Here, A_{i} contains only rows for currently known and controllable attributes.

When these attributes are independently identifiable and A_{i} has full row rank, define

B_{i}=A_{i}^{\top}(A_{i}A_{i}^{\top})^{-1},\qquad Q_{i}=I-B_{i}A_{i}.

(5)

The right inverse B_{i} maps attribute discrepancies into feature space, while Q_{i} projects additional adjustments into the reader’s null space.

Adding both corrections to the original features defines the local replacement operator T_{\phi}

a_{i}^{\prime}=T_{\phi}(a_{i},s_{i}^{\star})=a_{i}+B_{i}\delta_{i}+\gamma(\delta_{i})\,Q_{i}f_{\phi}\!\left(a_{i},h_{i},\widehat{s}_{i},s_{i}^{\star},\sigma\right),

(6)

where h_{i} denotes local context, f_{\phi} is a trainable writer, and \gamma(\delta)=\min(\lVert\delta\rVert_{\infty},c) for a fixed cap c .

The term B_{i}\delta_{i} corrects attribute coordinates, while the branch constrained by Q_{i} learns compatible appearance and motion changes without altering the prescribed readout.

Since A_{i}B_{i}=I and A_{i}Q_{i}=0 , full replacement satisfies

A_{i}a_{i}^{\prime}+b_{i}=s_{i}^{\star}.

(7)

Both corrections vanish when the discrepancy is zero, preserving features that already satisfy the target.

Multiple active attributes are solved jointly to avoid conflicting sequential writes.

Equation (7) constrains learned attribute coordinates, while decoded visual semantics and content preservation are evaluated independently on generated videos.

### S14 · Writing Back to Denoising.

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS4.SSS0.Px3)

Local corrections are inserted into the current clean estimate and used to update the sampling velocity. For disjoint object supports,

\displaystyle\widehat{z}_{0}^{\prime}

\displaystyle=\widehat{z}_{0}+\sum_{i}\operatorname{Scatter}_{M_{i}}(a_{i}^{\prime}-a_{i}),

(8)

\displaystyle v_{\theta}^{\prime}

\displaystyle=v_{\theta}+\frac{\widehat{z}_{0}^{\prime}-\widehat{z}_{0}}{\sigma}.

The sampler uses v_{\theta}^{\prime} to advance to the next denoising step, incorporating rule corrections into the generation trajectory.

Scattering is constructed as a right inverse of pooling over valid canonical cells, and compatible constraints on overlapping supports are solved jointly in their shared latent region.

Writes exclude fixed history boundaries, invisible regions, and unauthorized attributes.

Latents outside the support receive no direct correction.

Figure 3:

Local attribute replacement and paired training.

(a) A frozen reader estimates current attributes, and rule targets determine their discrepancies.

Attribute corrections and compatible adjustments modify local features before insertion into the sampling update.

(b) Counterfactual reconstruction supervises two target states and their difference from shared generated features.

Bidirectional swapping starts from real paired features and supervises replacement with the other state.

All branches share the replacement operator T_{\phi} . Dashed links indicate supervision.

### S15 · 3.5 Counterfactual Reconstruction and Attribute Swapping

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS5)

As shown in Fig. 3(b), we train the same replacement operator using video pairs (V^{(0)},V^{(1)}) aligned by scene, action context, and rule events.

The branches share scene, camera, and action context while differing in rule-specified attribute states.

Each uses its own true states and visual outcomes, including changes caused by ordinary actions when the designated rule is disabled. Encoding yields local targets a^{(0)},a^{(1)} with attributes s^{(0)},s^{(1)} .

Unknown, invisible, and padded samples are excluded from the losses.

We first fit a regularized affine reader on real local features and check attribute identifiability.

We then freeze the reader, video generator, and visual encoder, optimizing only the writer parameters \phi .

Real paired videos provide training supervision, while inference conditions come from the initial observation, generated history, and rule execution.

### S16 · Counterfactual Reconstruction.

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS5.SSS0.Px1)

We extract a local estimate \bar{a}_{\sigma} from a denoising trajectory and supply it to two shared replacement branches with targets s^{(0)} and s^{(1)} .

Write \widetilde{a}^{(k)}=T_{\phi}(\bar{a}_{\sigma},s^{(k)}) , omitting the shared context and noise level.

Reconstruction and difference losses are

\displaystyle\mathcal{L}_{\mathrm{rec}}

\displaystyle=\mathbb{E}\!\left[\frac{1}{2}\sum_{k\in\{0,1\}}\lVert\widetilde{a}^{(k)}-a^{(k)}\rVert_{2}^{2}\right],

(9)

\displaystyle\mathcal{L}_{\mathrm{diff}}

\displaystyle=\mathbb{E}\!\left[\left\lVert(\widetilde{a}^{(1)}-\widetilde{a}^{(0)})-(a^{(1)}-a^{(0)})\right\rVert_{2}^{2}\right].

Shared inputs require the output difference to arise from the state condition.

Reconstruction learns each state’s visual realization, while difference supervision targets the visual change associated with the attribute change.

### S17 · Bidirectional Attribute Swapping.

[原文定位](https://arxiv.org/html/2611.24869v2#S3.SS5.SSS0.Px2)

Swapping starts from one real local representation, writes the other branch’s attributes, and reconstructs the corresponding target

\mathcal{L}_{\mathrm{swap}}=\mathbb{E}\!\left[\frac{1}{2}\sum_{k\in\{0,1\}}\left\lVert T_{\phi}(a^{(k)},s^{(1-k)})-a^{(1-k)}\right\rVert_{2}^{2}\right].

(10)

Swapping uses clean inputs at zero noise level and changes only the supervised attribute targets.

Alignment of unrelated content across the pair lets this objective supervise both attribute changes and local content preservation.

The total objective is

\mathcal{L}=\mathcal{L}_{\mathrm{rec}}+\lambda_{\mathrm{diff}}\mathcal{L}_{\mathrm{diff}}+\lambda_{\mathrm{swap}}\mathcal{L}_{\mathrm{swap}}.

(11)

All losses are normalized over valid object and temporal support.

Counterfactual reconstruction learns to realize prescribed states, difference supervision constrains rule-induced visual changes, and attribute swapping encourages compatible adjustments while preserving unrelated content. Local insertion further limits the direct spatial extent of these changes.

### S18 · 4 RuleVerse

[原文定位](https://arxiv.org/html/2611.24869v2#S4)

RuleVerse contains paired rule-driven interaction videos collected in Habitat Puig et al. (2024) and GTA-V, covering indoor object interactions and open game environments.

Each pair shares scene configurations and action intent but differs in whether a designated rule mechanism is enabled, producing distinct state evolutions.

The rule-disabled branch retains ordinary actions and other native reactions, so triggering conditions may still hold.

Solo samples examine a designated rule, while Full samples cover multi-rule scripts, including explicit dependencies between earlier outcomes and later conditions in Habitat.

### S19 · 4.1 Data Collection and Annotation

[原文定位](https://arxiv.org/html/2611.24869v2#S4.SS1)

Simulation-based pipelines enable automated collection of visual data with detailed ground-truth annotations Greff et al. (2022).

Figure 4 illustrates our data collection process.

We first inspect native objects, parts, spatial relations, and initial states, together with interaction capabilities, reachable paths, and interaction and observation positions.

Trigger and effect combinations are selected according to scene capabilities, prioritizing underrepresented categories during collection. For custom rules, a language model produces a rulebook containing natural-language descriptions, executable conditions, and state assignments, together with an interaction script.

Code checks object bindings, syntax, initial conditions, and execution feasibility.

Habitat collection additionally screens rule quality before recording.

A compiler translates scripts into navigation, interaction, and camera controls bound to concrete entities.

Both branches execute from their corresponding initial configurations. Habitat reuses the same action and camera control plan.

GTA-V includes both custom rules and interventions on native mechanisms.

Disabling custom rules preserves native game reactions, while native interventions suppress only the documented mechanism.

GTA-V pairs share scene configurations and temporally aligned state and event annotations, while allowing minor variations in character motions due to engine dynamics.

Recording stores videos, object identities, action events, and state trajectories, together with trigger conditions, effect timing, and task outcomes.

For Habitat, an independent interpreter recomputes conditions and effects from state and event logs, followed by checks of paired controls, video integrity, and annotation correspondence, and deduplication using decoded videos.

GTA-V retains native execution and observation records, with checks of pair structure and video file identity.

Habitat annotations align to video frames, while GTA-V preserves the temporal mapping and synchronization uncertainty between screen recordings and engine logs.

Visibility and event timing distinguish when a rule takes effect from when its target enters the view.

Public inputs contain initial images, rules, and requested actions, while reference videos and subsequent state annotations remain on the answer side.

Figure 4: RuleVerse data collection. Scene capabilities constrain rule and script authoring, and compiled actions are executed with the designated rules enabled and disabled.

Simulator states and events provide annotations of rule outcomes.

Videos and annotations are checked before splitting by scene or location group.

### S20 · 4.2 Dataset Statistics

[原文定位](https://arxiv.org/html/2611.24869v2#S4.SS2)

The dataset contains 3,200 pairs and 6,400 videos, with 2,900 pairs for training and 300 for testing.

Habitat is split by base scene, while GTA-V groups samples by source scene and spatial proximity before splitting.

We characterize the dataset through rule combinations, object binding, activation timing, and dependence on action history.

As shown in Figure 5(a), the heatmaps summarize the joint distribution of each pair’s primary trigger and effect categories.

The five trigger families cover actions, spatial conditions, relations, states, and sequences.

The displayed effects include changes in attributes, geometry, and object presence, together with topology changes in Habitat and behavior changes in GTA-V.

Each heatmap is normalized over the sample pairs within its displayed effect categories.

Habitat exhibits a more even distribution across these combinations, while GTA-V places greater emphasis on action-triggered effects.

As shown in Figure 5(b), executed rules are categorized into single-object binding, cross-object binding, and environment effects.

Cross-object rules reference multiple non-actor object or part identities across their conditions and effects, accounting for 60.2% of Habitat rules and 40.2% of GTA-V rules.

Single-object rules involve one such identity, while environment effects modify scene-level properties or routes.

These categories cover interactions involving individual objects, interactions involving multiple objects, and changes to the surrounding environment.

As shown in Figure 5(c), the first activation occurs in the second half of the video for 75.4% of Habitat rules and 61.1% of GTA-V rules.

In addition, 18.9% and 19.3% of rules, respectively, require action history through ordered actions or cumulative event counts.

These distributions include cases in which rule conditions must remain available until later interactions and cases whose activation depends on preceding actions.

Figure 5:

Statistics of RuleVerse.

(a) Distributions of sample pairs over primary trigger and effect categories, normalized within each displayed heatmap.

(b) Rule proportions for single-object binding, cross-object binding, and environment effects.

(c) First activation in the first or second half of the video (top), and dependence on action history through ordered actions or cumulative event counts (bottom).

### S21 · 4.3 Metrics

[原文定位](https://arxiv.org/html/2611.24869v2#S4.SS3)

We evaluate rule realization using Rule Success Rate (RSR) and Full Completion Rate (FCR).

RSR comprises five components evaluated over annotated rule events in rule-enabled videos, while rule-disabled videos provide counterfactual references for evaluating rule-specific changes.

Identity measures whether the relevant trigger objects and effect targets match their reference identities.

Trigger assesses whether the specified trigger condition is visibly satisfied.

Effect evaluates whether the prescribed change is realized on the target.

Timing checks whether the effect begins after the trigger and becomes established within the specified time window.

Hold measures whether the resulting state persists over the required observation interval.

FCR evaluates complete multi-stage tasks through three components.

Stages measures the proportion of tasks in which all required rule events are successfully realized, rather than the average success rate of individual stages.

Order assesses whether all required stages occur in the prescribed chronological order, and Goal checks whether the final task goal is visibly achieved at the end of the video. The average FCR is the arithmetic mean of these three independently evaluated components.

Visual judgments are obtained using a frozen vision-language evaluator with fixed-choice questions and initial identity references.

Generated videos are sampled at 3 fps, including the first and last frames.

The same judging protocol is applied to all compared methods. Uncertain or invalid judgments remain in the corresponding denominators and receive no success credit.

All scores are reported as percentages.

### S22 · 5 Experiments

[原文定位](https://arxiv.org/html/2611.24869v2#S5)

Our experiments evaluate WorldRuler along two dimensions: Rule-State Persistence and Rule-to-Visual Realization.

We first compare rule realization and task-level performance on RuleVerse, followed by an external evaluation on WorldState-Bench.

We then examine dynamic object binding, attribute state replacement, and the swapping objective through component ablations, and evaluate perceptual and visual consistency after saving and loading.

Qualitative examples illustrate how the runtime produces different outcomes under enabled and disabled rule mechanisms.

### S23 · 5.1 Implementation

[原文定位](https://arxiv.org/html/2611.24869v2#S5.SS1)

We use the MiniMax-H3 Ref2VA Turbo for video generation at a resolution of 1344\times 768 and 24 fps.

Each generation window contains 124 frames.

We use the native H3 Qwen encoder for generation conditioning, along with Qwen3.8-Max Qwen Team (2026), SAM2 Ravi et al. (2024), and DA3 Lin et al. (2026) for visual observations, instance segmentation, and geometry estimation.

Attribute state replacement is applied to local clean estimates at each denoising step, with corrections written back before the next sampling update.

Following Sec. 3.5, we first fit the affine attribute reader, then freeze the reader, video generator, and visual encoder while optimizing only the attribute writer.

Training uses paired reconstruction, paired difference, and bidirectional attribute swapping losses, excluding unknown attributes, invisible regions, and padded frames.

### S24 · RuleVerse.

[原文定位](https://arxiv.org/html/2611.24869v2#S5.SS2.SSS0.Px1)

As shown in Table 1, WorldRuler outperforms the compared baselines across both the Habitat and GTA-V subsets.

On the Habitat subset, it achieves average RSR and FCR scores of 64.99% and 48.04%, exceeding SWM by 20.93 and 30.06 percentage points, respectively.

Compared with SWM, effect accuracy increases from 20.74% to 58.47%, timing accuracy from 15.67% to 37.36%, and hold accuracy from 17.05% to 50.83%.

WorldRuler also improves all three task-level components, reaching 52.61% for stages, 44.38% for order, and 47.12% for goal.

These results support the effectiveness of combining explicit rule execution with state-conditioned generation for realizing rule effects and dependent interactions.

On the GTA-V subset, WorldRuler achieves an average RSR of 67.42%, compared with 44.19% for SWM and 43.43% for MiniMax-H3.

It obtains 60.00% for stages, 60.00% for order, and 80.00% for goal, yielding the highest average FCR of 66.66%.

The improvements across RuleVerse indicate that the framework benefits indoor object interactions as well as open game environments.

Table 1:

Comparison on the Habitat and GTA-V subsets of RuleVerse.

We report component-wise and average Rule Success Rate (RSR) and Full Completion Rate (FCR).

All values are percentages.

Method

Rule Success Rate \uparrow

Full Completion Rate \uparrow

Identity

Trigger

Effect

Timing

Hold

avg.

Stages

Order

Goal

avg.

Habitat

MiniMax-H3 MiniMax (2026)

78.85

53.37

17.79

9.13

9.62

33.75

11.21

13.64

5.26

10.03

CWM Chen et al. (2026b)

93.85

49.23

3.85

0.77

0.77

29.69

13.52

12.48

16.81

14.27

SWM Ki et al. (2026)

98.16

68.66

20.74

15.67

17.05

44.06

15.55

17.58

20.82

17.98

WorldRuler

98.61

79.72

58.47

37.36

50.83

64.99

52.61

44.38

47.12

48.04

GTA-V

MiniMax-H3 MiniMax (2026)

54.76

60.48

34.76

34.29

32.86

43.43

20.00

0.00

20.00

13.33

CWM Chen et al. (2026b)

53.33

46.67

22.86

11.43

22.86

31.43

0.00

0.00

20.00

6.67

SWM Ki et al. (2026)

69.52

64.76

31.43

24.76

30.48

44.19

0.00

0.00

0.00

0.00

WorldRuler

92.73

80.02

51.26

44.49

68.62

67.42

60.00

60.00

80.00

66.66

### S25 · WorldState-Bench.

[原文定位](https://arxiv.org/html/2611.24869v2#S5.SS2.SSS0.Px2)

We evaluate the complete WorldRuler framework on the 50 official WorldState-Bench Ki et al. (2026) pairs using the benchmark’s original judging protocol.

This configuration uses a single 124-frame window, resolves the submitted action and rules before generation, and permits up to two feedback corrections before publishing the clip.

The evaluation includes the trained attribute state replacement module alongside rule execution, dynamic object binding, and perceptual feedback.

As shown in Table 2, WorldRuler matches SWM on EndFollow, TwinContrast, and Strict, while achieving higher scores on PairFollow, CntAbsent, and PairStrict.

These three scores reach 94%, 99%, and 92%, compared with 92%, 98%, and 90% for SWM.

WorldRuler improves PairFollow and PairStrict by two percentage points each over SWM.

These results indicate competitive performance on an external rule-following benchmark, with modest gains over SWM under the reported configurations.

Table 2: Evaluation of WorldRuler and baseline methods on WorldState-Bench using the benchmark’s original judging protocol.

Method

EndFollow \uparrow

PairFollow \uparrow

TwinContrast \uparrow

Strict \uparrow

CntAbsent \uparrow

PairStrict \uparrow

Wan2.2 A14B Wan et al. (2025)

65

32

38

54

63

26

HunyuanVideo 1.5 Wu et al. (2025)

57

20

26

29

30

4

MiniMax-H3 MiniMax (2026)

66

32

32

29

30

4

LingBot-World 2.0 Gao et al. (2026)

48

16

38

44

76

14

AlayaWorld Team et al. (2026)

37

12

28

33

85

6

SWM Ki et al. (2026)

96

92

96

95

98

90

WorldRuler

96

94

96

95

99

92

### S26 · 5.3 Ablation Study

[原文定位](https://arxiv.org/html/2611.24869v2#S5.SS3)

We conduct ablation studies on the Habitat subset of RuleVerse to examine the contributions of dynamic object binding, attribute state replacement, and the swapping objective, as well as the information required for save/load persistence.

### S27 · Component Ablation.

[原文定位](https://arxiv.org/html/2611.24869v2#S5.SS3.SSS0.Px1)

We examine dynamic object binding, attribute state replacement, and the swapping objective on the Habitat subset of RuleVerse.

Alongside RSR and FCR, we evaluate First-appearance and Preservation.

First-appearance measures whether targets affected by rules while off-screen exhibit the correct identities and prescribed attributes upon entering the view and during the immediately following observation interval.

Preservation measures whether unrelated objects and attributes remain intact, excluding changes permitted by ordinary actions or the rules.

As shown in Table 3, the full method achieves the highest scores across all four metrics.

Replacing dynamic object binding with fixed binding reduces average RSR from 64.99% to 48.09% and First-appearance from 29.69% to 20.58%, supporting the importance of updating object correspondences when applying persistent rule states to visual instances.

Removing attribute state replacement reduces average RSR and FCR by 18.56 and 9.54 percentage points, respectively, while also lowering First-appearance and Preservation.

These results support local attribute replacement as a contributor to rule realization and content preservation.

Removing the swapping objective reduces average RSR to 51.24%, First-appearance to 6.45%, and Preservation to 20.63%.

Its first-appearance score is also lower than that obtained without attribute replacement, suggesting that the effectiveness of the learned replacement module depends on its training objective.

The full method improves both first-appearance correctness and preservation.

Table 3:

Component ablations on the Habitat subset of RuleVerse. All configurations use the complete test set, with rule realization evaluated on rule-enabled branches and rule-disabled branches retained for counterfactual comparison.

Variant

RSR \uparrow

FCR \uparrow

First-appearance \uparrow

Preservation \uparrow

Fixed object binding

48.09

44.81

20.58

19.49

Without attribute state replacement

46.43

38.50

12.90

17.16

Without \mathcal{L}_{\mathrm{swap}}

51.24

45.75

6.45

20.63

Full Method

64.99

48.04

29.69

28.71

### S28 · Save and Load.

[原文定位](https://arxiv.org/html/2611.24869v2#S5.SS3.SSS0.Px2)

We compare three restoration settings, namely Last image and rule text, Rules and attributes without execution progress, and Joint rules, execution state, and bindings.

All settings use identical checkpoints and continuation actions to examine how the retained information affects interaction after restoration.

Consistency evaluates whether post-load perceptual observations, visible object states, and generated scene content remain consistent with the saved interaction state and prescribed rule outcomes.

It is assessed from the resumed generation.

Post-load RSR evaluates the visual realization of pending and subsequent rule events, while Post-load FCR evaluates stages, order, and goal performance for the continuation tasks using the metric definitions in Section 4.3.

As shown in Table 4, jointly preserving rules and execution state achieves the highest Consistency of 98.17%, compared with 94.25% when restoring from the last image and rule text and 95.13% when execution progress is omitted.

Relative to the latter setting, the joint checkpoint also improves Post-load RSR from 51.26% to 54.36% and Post-load FCR from 45.53% to 47.89%.

These results support preserving execution progress alongside rules and attributes to maintain perceptual and visual consistency and improve subsequent rule-governed interaction.

Table 4:

Save and load evaluation.

Consistency uses all predetermined checkpoints, while post-load metrics use predetermined continuation events and tasks.

Restoration

Consistency \uparrow

Post-load RSR \uparrow

Post-load FCR \uparrow

Last image and rule text

94.25

49.23

40.11

Rules and attributes, no progress

95.13

51.26

45.53

Joint rules, execution state, and bindings

98.17

54.36

47.89

### S29 · 5.4 Qualitative Results

[原文定位](https://arxiv.org/html/2611.24869v2#S5.SS4)

Qualitative comparisons use consecutive segments around rule effects, aligned by action stage, video time, and object identity.

Figure 6 presents two cases involving shooting a fuel tank to produce fire and smoke and entering a vehicle to trigger smoke.

Rule-enabled and rule-disabled branches are shown at matching video times, with red boxes highlighting the affected regions.

These comparisons illustrate how the runtime generates different visual outcomes under enabled and disabled rule mechanisms.

Figure 6: Qualitative results on the GTA-V subset of RuleVerse from the WorldRuler runtime with MiniMax-H3 Ref2VA. The two cases show fire and smoke after shooting a fuel tank, and smoke after entering a vehicle. Enabled and disabled branches are displayed at matching video times, with red boxes marking visible effect regions.

### S30 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.24869v2#S6)

We presented WorldRuler, a framework for interactive video world models governed by user-defined rules. An executable 3D rule graph jointly maintains rule definitions, dependencies, and execution states to support saving and restoration.

Dynamic object binding and perceptual feedback connect persistent states to visual instances across generation windows, while attribute state replacement with counterfactual reconstruction and swapping provides local control over rule-prescribed changes.

We also introduced RuleVerse, a dataset of paired rule-enabled and rule-disabled interactions with detailed state and event annotations.

Experiments show improved rule realization and task-level performance across Habitat and GTA-V, together with high perceptual and visual consistency after restoration.

### S31 · References

[原文定位](https://arxiv.org/html/2611.24869v2#bib)

[1]

E. Alonso, A. Jelley, V. Micheli, A. Kanervisto, A. Storkey, T. Pearce, and F. Fleuret (2024)

Diffusion for World Modeling: Visual Details Matter in Atari.

In Advances in Neural Information Processing Systems,

Vol. 37.

External Links: Link

Cited by: §2.1.

[2]

J. Bruce, M. Dennis, A. Edwards, J. Parker-Holder, Y. Shi, E. Hughes, M. Lai, A. Mavalankar, R. Steigerwald, C. Apps, Y. Aytar, S. Bechtle, F. Behbahani, S. Chan, N. Heess, L. Gonzalez, S. Osindero, S. Ozair, S. Reed, J. Zhang, K. Zolna, J. Clune, N. de Freitas, S. Singh, and T. Rocktäschel (2024)

Genie: Generative Interactive Environments.

In Proceedings of the 41st International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 235, pp. 4603–4623.

External Links: Link

Cited by: §2.1.

[3]

D. Chen, Z. Wang, Z. Lin, X. Yang, and Y. Jin (2026)

H3-World: Turning Language Understanding into World Control.

External Links: 2609.01560,

Link

Cited by: §1,

§2.2.

[4]

Y. Chen, G. Lin, and C. Zhang (2026)

Code World Model: Coding Agent as World Brain.

External Links: 2608.25927,

Link

Cited by: §1,

§2.3,

Table 1,

Table 1.

[5]

R. Chu, Y. He, Z. Chen, S. Zhang, X. Xu, B. Xia, D. Wang, H. Yi, X. Liu, H. Zhao, Y. Liu, Y. Zhang, and Y. Yang (2025)

Wan-Move: Motion-controllable Video Generation via Latent Trajectory Guidance.

External Links: 2512.08765,

Link

Cited by: §1.

[6]

Z. Duan, J. Xia, Z. Zhang, W. Zhang, G. Zhou, C. Gou, Y. He, F. Chen, X. Zhang, and L. Liu (2026)

LiveWorld: Simulating Out-of-Sight Dynamics in Generative Video World Models.

External Links: 2603.07145,

Link

Cited by: §1,

§2.3.

[7]

G. Fang, S. Qian, D. Lu, J. Huang, L. Jiang, X. Wang, Y. Song, L. Jiang, and M. Z. Shou (2026)

SolarRenderer: Few-Step Generative Reference Rendering.

External Links: 2610.28630,

Link

Cited by: §2.2.

[8]

Z. Gao, Q. Wang, J. Zhu, J. Chen, Z. Liu, Q. Bai, J. Wang, Y. Yuan, H. Wang, Y. Lu, et al. (2026)

Infinite worlds with versatile interactions.

arXiv preprint arXiv:2607.07534.

Cited by: Table 2.

[9]

K. Greff, F. Belletti, L. Beyer, C. Doersch, Y. Du, D. Duckworth, D. J. Fleet, D. Gnanapragasam, F. Golemo, C. Herrmann, T. Kipf, A. Kundu, D. Lagun, I. Laradji, H. Liu, H. Meyer, Y. Miao, D. Nowrouzezahrai, C. Oztireli, E. Pot, N. Radwan, D. Rebain, S. Sabour, M. S. M. Sajjadi, M. Sela, V. Sitzmann, A. Stone, D. Sun, S. Vora, Z. Wang, T. Wu, K. M. Yi, F. Zhong, and A. Tagliasacchi (2022)

Kubric: a scalable dataset generator.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 3749–3761.

Cited by: §4.1.

[10]

B. Gu, T. Wu, Y. Yuan, J. Liu, X. Lu, D. Du, J. Zhang, J. Lai, S. Yang, X. Zhao, A. Zhao, and S. Guo (2026)

WorldCraft: From Camera Navigation to Object Manipulation in Interactive Video World Models.

External Links: 2605.25077,

Link

Cited by: §1,

§2.2.

[11]

D. Ha and J. Schmidhuber (2018)

World Models.

External Links: 1803.10122,

Link

Cited by: §2.3.

[12]

D. Hafner, J. Pasukonis, J. Ba, and T. Lillicrap (2025)

Mastering Diverse Control Tasks through World Models.

Nature.

External Links: Document,

Link

Cited by: §2.3.

[13]

H. He, Y. Xu, Y. Guo, G. Wetzstein, B. Dai, H. Li, and C. Yang (2024)

CameraCtrl: Enabling Camera Control for Text-to-Video Generation.

External Links: 2404.02101,

Link

Cited by: §2.2.

[14]

X. He, C. Peng, Z. Liu, B. Wang, Y. Zhang, Q. Cui, F. Kang, B. Jiang, M. An, Y. Ren, B. Xu, H. Guo, K. Gong, S. Wu, W. Li, X. Song, Y. Liu, Y. Li, and Y. Zhou (2025)

Matrix-Game 2.0: An Open-Source, Real-Time, and Streaming Interactive World Model.

External Links: 2508.13009,

Link

Cited by: §1.

[15]

Z. Huang, G. Lin, J. Lin, Y. Huang, R. Yu, M. Niu, S. Yang, Y. Liu, Y. Chuang, K. Zhang, and Z. Wang (2026)

Programmable World Model.

External Links: 2609.10540,

Link

Cited by: §1,

§2.3.

[16]

R. Hunicke, M. LeBlanc, and R. Zubek (2004)

MDA: a formal approach to game design and game research.

In Proceedings of the AAAI Workshop on Challenges in Game AI,

pp. 1–5.

Cited by: §1.

[17]

C. Y. Ki, Y. Zhang, W. Zheng, X. Wang, Z. Zhu, L. Chen, J. Zhou, and J. Lu (2026)

State world models: execute the rules, generate the pixels.

External Links: 2610.26811,

Link

Cited by: §1,

§2.3,

§5.2,

Table 1,

Table 1,

Table 2.

[18]

S. W. Kim, Y. Zhou, J. Philion, A. Torralba, and S. Fidler (2020)

Learning to simulate dynamic environments with gamegan.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 1231–1240.

Cited by: §2.1.

[19]

Q. Li, Z. Xing, R. Wang, H. Zhang, Q. Dai, and Z. Wu (2025)

MagicMotion: Controllable Video Generation with Dense-to-Sparse Trajectory Guidance.

External Links: 2503.16421,

Link

Cited by: §1.

[20]

H. Lin, S. Chen, J. H. Liew, D. Y. Chen, Z. Li, Y. Zhao, S. Peng, H. Guo, X. Zhou, G. Shi, J. Feng, and B. Kang (2026)

Depth anything 3: recovering the visual space from any views.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §5.1.

[21]

X. Mao, Z. Li, C. Li, X. Xu, K. Ying, and K. Zhang (2026)

Yume1.5: a text-controlled interactive world generation model.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 7752–7761.

Cited by: §2.1.

[22]

MiniMax (2026)

MiniMax H3: an open model breaking the boundaries between tasks and modalities.

Note: MiniMax Research BlogPublished July 31, 2026

External Links: Link

Cited by: Table 1,

Table 1,

Table 2.

[23]

J. Park, J. Song, S. Park, and E. Yang (2026)

Bringing real-world relations into video generation with graph-structured knowledge.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 3756–3771.

Cited by: §1,

§2.2.

[24]

X. Puig, E. Undersander, A. Szot, M. Dallaire Cote, T. Yang, R. Partsey, R. Desai, A. Clegg, M. Hlavac, S. Y. Min, et al. (2024)

Habitat 3.0: a co-habitat for humans, avatars, and robots.

In International Conference on Learning Representations,

Vol. 2024, pp. 15306–15336.

Cited by: §1,

§4.

[25]

Qwen Team (2026)

Qwen3.8-Max: a new bar for coding and cowork.

External Links: Link

Cited by: §5.1.

[26]

N. Ravi, V. Gabeur, Y. Hu, R. Hu, C. Ryali, T. Ma, H. Khedr, R. Rädle, C. Rolland, L. Gustafson, E. Mintun, J. Pan, K. V. Alwala, N. Carion, C. Wu, R. Girshick, P. Dollár, and C. Feichtenhofer (2024)

SAM 2: segment anything in images and videos.

arXiv preprint arXiv:2408.00714.

Cited by: §3.3,

§5.1.

[27]

V. Shah, O. Susladkar, T. Prakash, K. A. Nguyen, T. Yu, A. Juvekar, M. Wahed, and I. Lourentzou (2026)

GraphVid: interactive graph-controllable video generation.

In European Conference on Computer Vision,

pp. 245–263.

Cited by: §1,

§2.2.

[28]

W. Sun, H. Zhang, H. Wang, J. Wu, Z. Wang, Z. Wang, Y. Wang, J. Zhang, T. Wang, and C. Guo (2025)

WorldPlay: towards long-term geometric consistency for real-time interactive world modeling.

External Links: 2512.14614,

Link

Cited by: §2.1.

[29]

J. Tan, M. Zhai, Z. Li, Y. Wu, C. Li, and K. Zhang (2026)

AlayaVista: streaming world modeling from panoramic states to perspective video.

External Links: 2609.14462,

Link

Cited by: §2.1.

[30]

A. Team, K. Zhang, C. Li, Y. Zhan, Y. Ge, Y. Yin, J. Tan, K. He, L. Fan, R. Liu, M. Zhai, et al. (2026)

AlayaWorld v1.1: long-horizon and playable video world generation.

arXiv preprint arXiv:2608.13492.

Cited by: §2.1,

Table 2.

[31]

D. Valevski, Y. Leviathan, M. Arar, and S. Fruchter (2025)

Diffusion Models Are Real-Time Game Engines.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.1.

[32]

T. Wan, A. Wang, B. Ai, B. Wen, C. Mao, C. Xie, D. Chen, F. Yu, H. Zhao, J. Yang, J. Zeng, J. Wang, J. Zhang, J. Zhou, J. Wang, J. Chen, K. Zhu, K. Zhao, K. Yan, L. Huang, M. Feng, N. Zhang, P. Li, P. Wu, R. Chu, R. Feng, S. Zhang, S. Sun, T. Fang, T. Wang, T. Gui, T. Weng, T. Shen, W. Lin, W. Wang, W. Wang, W. Zhou, W. Wang, W. Shen, W. Yu, X. Shi, X. Huang, X. Xu, Y. Kou, Y. Lv, Y. Li, Y. Liu, Y. Wang, Y. Zhang, Y. Huang, Y. Li, Y. Wu, Y. Liu, Y. Pan, Y. Zheng, Y. Hong, Y. Shi, Y. Feng, Z. Jiang, Z. Han, Z. Wu, and Z. Liu (2025)

Wan: open and advanced large-scale video generative models.

arXiv preprint arXiv:2503.20314.

Cited by: Table 2.

[33]

Y. Wang, F. Wei, H. Zhang, B. Dai, and Y. Lu (2025)

CustomX: unified character, action, and scene customization in video world models.

External Links: 2512.17796,

Link

Cited by: §2.2.

[34]

Z. Wang, Z. Yuan, X. Wang, T. Chen, M. Xia, P. Luo, and Y. Shan (2024)

MotionCtrl: A Unified and Flexible Motion Controller for Video Generation.

In ACM SIGGRAPH 2024 Conference Papers,

External Links: Link

Cited by: §2.2.

[35]

Z. Wang, Z. Liu, J. Li, K. Huang, B. Xu, F. Kang, M. An, P. Wang, B. Jiang, Y. Wei, Y. Xietian, J. Pei, L. Hu, B. Jiang, H. Xue, Z. Wang, H. Sun, W. Li, W. Ouyang, X. He, Y. Liu, Y. Li, and Y. Zhou (2026)

Matrix-Game 3.0: Real-Time and Streaming Interactive World Model with Long-Horizon Memory.

External Links: 2604.08995,

Link

Cited by: §2.1.

[36]

B. Wu, C. Zou, C. Li, D. Huang, F. Yang, H. Tan, J. Peng, J. Wu, J. Xiong, J. Jiang, et al. (2025)

Hunyuanvideo 1.5 technical report.

arXiv preprint arXiv:2511.18870.

Cited by: Table 2.

[37]

Z. Wu, N. Dvornik, K. Greff, T. Kipf, and A. Garg (2023)

SlotFormer: Unsupervised Visual Dynamics Simulation with Object-Centric Models.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.3.

[38]

S. Yang, Y. Du, S. Ghasemipour, J. Tompson, L. Kaelbling, D. Schuurmans, and P. Abbeel (2024)

Learning interactive real-world simulators.

In International Conference on Learning Representations (ICLR),

Cited by: §2.1.

[39]

S. Yin, C. Wu, J. Liang, J. Shi, H. Li, G. Ming, and N. Duan (2023)

DragNUWA: Fine-grained Control in Video Generation by Integrating Text, Image, and Trajectory.

External Links: 2308.08089,

Link

Cited by: §2.2.

[40]

Y. Yin, G. Wang, Y. Zhan, C. Li, K. Zhang, and F. Zhao (2026)

Alaya-evoke: from linear-scaling supervision to endless world.

External Links: 2608.13546,

Link

Cited by: §2.1.
