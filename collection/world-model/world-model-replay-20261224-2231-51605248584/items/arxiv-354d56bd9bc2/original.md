---
schema_version: 1
kind: original_snapshot
title: 'Atlas: Persistent Spatial Memory for Map-Grounded World Generation'
source_id: paper-209fe986-6901-4e9e-ba3f-ed241f591f36
source: arXiv
authors:
- Pondaven, Alexander
- Seidenschwarz, Jenny
- Srinivasan, Sirish
- Torr, Philip
- Hawke, Jeffrey
- Pizzati, Fabio
- Allardice, Jesse
published_at: '2026-12-21'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.35528v1
captured_at: '2026-12-24T15:16:15.246539+00:00'
content_sha256: b2aec982da99254dee22c88fcd69cf3b0a0b387eaa213347374a9984f2098ede
coverage: full_text
research_coverage: full_text
---

# Atlas: Persistent Spatial Memory for Map-Grounded World Generation

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.35528v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.35528v1)；响应 SHA-256：`3597da166f9f20fdc1528ec91ee2fbe011d6c8bc60fefb749868b1552cfd2b75`；抓取时间：2026-12-24T15:15:26.047784+00:00。
- [text/html](https://arxiv.org/html/2612.35528v1)；响应 SHA-256：`1d505f67295b13ab6c7fc006f33372b3ffe7b5c55923176513252a706167f60e`；抓取时间：2026-12-24T15:15:30.180424+00:00。

## 抽取正文

### S1 · Atlas : Persistent Spatial Memory for Map-Grounded World Generation

[原文定位](https://arxiv.org/html/2612.35528v1)

Alexander Pondaven

Jenny Seidenschwarz

Sirish Srinivasan

Philip Torr

Jeffrey Hawke

Fabio Pizzati

Affiliation: Odyssey University of Oxford MBZUAIhttps://odysseyml.github.io/atlas/

Jesse Allardice

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.35528v1#abstract1)

Recent developments in video world modeling allow for interactive exploration of generated environments. However, those models struggle to maintain a consistent memory of the world: when returning to a previously explored area, they generate a different world from the one observed before. Retrieving past frames only partially solves this issue as its cost grows with generation length rather than world size, and stored frames become stale as the world changes. We propose Atlas to learn an implicit, map-grounded world memory. Atlas jointly generates the first-person view and an abstract top-down map of the world, conditioned on an expandable memory that spans the explored world. Because the model generates its own map, memory cells can be tied to map locations, so the memory is read and updated recurrently by location rather than by time.

On Minecraft villages, Atlas outperforms baselines based on frame retrieval, 3D world states and latent registers, restoring the identity of the mob seen before in 77% of returns within the map, against at most 21% for the baselines.

We further show that Atlas extends to dynamic scenes, updating its

memory as the world changes. Anchored to the map, the same memory can also be

shared between multiple characters.

$*$$*$footnotetext: Work done during an internship at Odyssey.

Corr: pondaven@robots.ox.ac.uk

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.35528v1#S1)

Open-ended world models [2, 43, 39, 19, 37] enable interactive exploration of environments. Given the current state of the world and an action, they predict the next state, having learned the world’s dynamics and the implications of actions. However, most models struggle to maintain a consistent memory of the world [5]. When returning to a previously explored area, the model generates a world inconsistent with the one observed earlier.

A common solution is to retrieve relevant past frames and condition novel

frame generation on them [35]. However, frame retrieval scales poorly as the memory required grows with generation length, and the same location may be stored redundantly across many frames. Moreover, stored frames are momentary observations of the world. Hence, in dynamic scenes they become obsolete as soon as entities move, and the model must integrate outdated observations with the current state of the world. Approaches using a KV cache [36] or adaptations of it for long context memory [4] also suffer from the same issue, as cached keys and values are not updated when entities move or the world evolves. The underlying problem is that all of these memories are organized by time, storing what was seen at each step, whereas consistency on revisits is a property of space.

The top-down view offers a natural answer: a given location in the world

corresponds to a fixed location in a top-down map, regardless of when or from

which viewpoint it was observed. A world model that generates this map jointly with the first-person view implicitly localizes itself in the world at every step, without requiring ground-truth poses at inference. Memory cells can then be tied to map locations, such that the size of the memory grows with the explored world rather than with video length, and new observations overwrite outdated ones in place.

Based on this insight, we propose Atlas, which jointly generates the first-person view and an abstract top-down map of the world, conditioned on a spatially grounded world memory as we visualize in Fig. . The newly observed content is then written to the memory through a learned gated update and the world memory expands as new regions are explored, enabling open-world exploration. While prior work maintains explicit 3D world states or 3D-aligned

latent memories [12, 33, 40], conditions on user-designed maps updated outside the model [28], or tracks latent per-subject states without a spatial map [30], Atlas localizes

itself in, and writes to, a map that it generates.

We show that Atlas maintains consistent content when revisiting previously explored areas, outperforming baselines based on frame retrieval, 3D world states and latent registers: it restores the entity seen at the start on every turn probe and on 77% of walk probes inside the map window, compared with at

most 76% and 21% for the baselines (see Sec. 4).

Additionally, we show that Atlas extends to dynamic scenes and even recovers information about dynamic objects during re-encounters, e.g., the color of a sheep. Because its memory is anchored in the top-down view, Atlas can share the world memory with other characters during exploration.

In summary, we introduce:

1.

A world model generating its own spatial state. Atlas

jointly generates first-person view and abstract top-down map, localizing

itself without ground-truth poses.

2.

Memory tied to generated map. Memory cells are tied to

map locations, so memory grows with the explored world rather than video length

and is updated in place.

3.

Consistent open-ended worlds. Atlas restores content on

revisits, outperforming frame-retrieval, 3D-state and latent-register baselines,

and extends to dynamic scenes as well as memory shared between characters.

### S4 · 2 Related work

[原文定位](https://arxiv.org/html/2612.35528v1#S2)

Interactive video world models [2, 43, 39, 19, 37]

generate explorable environments conditioned on actions, but keeping the

generated world consistent over long horizons remains

open [5]. We review approaches that address

this through generated world state, visual history and recurrent memory, and

spatially addressed memory.

### S5 · Generated world state.

[原文定位](https://arxiv.org/html/2612.35528v1#S2.SS0.SSS0.Px1)

Separating world state from rendering provides a common scaffold for consistent views.

MultiGen [28] conditions views on shared level and player state, while ActionParty [30] generates subject positions alongside video and StatePlay [22] couples state and visual branches.

This structure can itself be predicted: Model as a Game [6] expands a map accessed through local crops, PERSIST [12] predicts voxel state and camera motion before rendering, and PlayGen2 [41] evolves occupancy and entities before decoding views.

Geometry also provides a persistent scaffold in PPMem [15], which accumulates predicted planes.

Preserving appearance requires additional information: Mallea [23] associates executable objects with stored textures, while Khora [44] combines a supplied mesh with shared appearance memory and an entity table.

Atlas jointly generates a schematic map and first-person view, using the map to spatially organize learned appearance memory.

This preserves layout and visual details across revisits.

### S6 · Visual history and recurrent memory.

[原文定位](https://arxiv.org/html/2612.35528v1#S2.SS0.SSS0.Px2)

Past observations can support revisits directly: WorldMem [35] retrieves frames by pose and time.

Keeping recent context offers a bounded RGB KV cache, as illustrated by LongLive [36] with rolling KV and persistent sinks, while MilliVid [4] compresses generation through hierarchical latents.

Recurrent approaches instead update a learned summary across time.

Recurrent Memory Transformer [3] carries learned memory tokens between segments.

For video, Long-Context State-Space Video World Models [27] use block-wise state-space scans and local attention, while RAD [7] adds recurrent blocks to diffusion transformers.

One-Minute Video Generation with TTT [9] summarizes context in fast weights, and LaCT [42] uses large-chunk fast-weight updates for autoregressive video diffusion.

The recurrent state can also carry structured information: WorldWeaver [24] maintains world registers with auxiliary state supervision.

Learning to Retrieve [16] adds camera-conditioned recurrent retrieval with a supervised re-visibility trigger.

Atlas retains appearance in world-coordinate cells and reads local map-aligned regions.

### S7 · Spatially addressed learned memory.

[原文定位](https://arxiv.org/html/2612.35528v1#S2.SS0.SSS0.Px3)

An explicit spatial store makes retention depend on where information belongs.

Neural Map [25] learns location-indexed writes, and GameGAN [18] brings learned action-dependent addressing to visual simulation.

For video generation, Latent Spatial Memory [33] places appearance latents in 3D, while MosaicMem [40] retains geometrically aligned latent patches.

GIM-World [34] offers an implicit alternative by compressing camera-indexed history into geometrically supervised tokens.

Atlas grounds learned appearance memory in jointly generated maps, providing a shared spatial reference for storing and retrieving visual details across revisits.

Related work extends persistent memory to moving entities through transport and stale-memory handling [21, 17, 13], maintains out-of-view state through auxiliary visual streams [10, 31, 20, 8], and connects multiple players through shared state and scene evidence [38].

These directions complement our focus on appearance memory grounded in jointly generated maps.

### S8 · 3 Method

[原文定位](https://arxiv.org/html/2612.35528v1#S3)

Atlas generates an explorable world while preserving the layout and appearance of previously visited locations. At each step, a Diffusion Transformer (DiT) jointly generates a first-person RGB view and a schematic top-down map, conditioned on the character’s action (Fig. 2). The map is an image that places the layout and entities at their world locations. This lets it be generated jointly with the view, but it carries no appearance. We therefore pair it with a map-grounded memory that stores the visual information needed to render previously generated regions consistently. Both the generated map and the memory are kept in caches indexed by world coordinates.

Figure 2: Overview of Atlas. Given recent views, maps and action a_{t} , Atlas jointly generates the next view and map, conditioned on retrieved appearance memory and cached layout. Eligible revisited map cells are inpainted at each denoising step. The generated pair supplies the clean writer with appearance information to update memory, while the map updates cached layout. Reads and writes use the same crop centered at r_{t} (blue boxes), and the generated character marker determines r_{t+1} , which centers the next step’s crop.

### S9 · World map co-generation.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS1.SSS0.Px1)

Our main intuition is that preserving layout across revisits requires associating generated content with world locations.

At generation timestep t , we are given the latest joint frame, consisting of a first-person view X_{t} and local top-down map M_{t} , with corresponding VAE latents x_{t},m_{t} .

The local map covers a window around the character and shows a schematic layout, with the character as a marker whose viewing cone indicates its heading and the area visible in the first-person view.

An external map cache \mathcal{M}_{t} accumulates the synthesized map regions in world coordinates, aggregating previously generated areas for later revisits.

We define a binary validity map \mathcal{S}_{t} to distinguish cached layouts (1) from unavailable layouts (0), with all entries initialized as zeros (see Fig. 2, left).

We also maintain an appearance memory \mathcal{Z}_{t} indexed by world cells, with corresponding local appearance memory z_{t+1} to store visual information that the map cannot represent (see Sec. 3.2).

Our goal is to generate a new first-person view and map (X_{t+1},M_{t+1}) given an input action a_{t} and z_{t+1} .

Actions only describe the character’s motion, i.e., idling, moving forward, turning left or right, and combinations thereof, and each action is represented by a distinct fixed random embedding, projected by a learned MLP.

### S10 · Map-conditioned generation.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS1.SSS0.Px2)

To improve world consistency, we condition the

generation of (X_{t+1},M_{t+1}) on the map cache, retrieving the previously

generated layout in world coordinates. The map has a fixed orientation and is

divided into cells, each corresponding to one latent token, i.e., one

patch of the decoded map. We denote the center of the map window in world

coordinates by r_{t} and the set of cell offsets from this center by

\mathcal{C} . A local cell p^{l}\in\mathcal{C} corresponds to the

world cell p^{w}=r_{t}+p^{l} , since local and world coordinates use the

same cell units and axis directions. The window remains fixed at r_{t} during

the generation of frame t+1 , allowing the character marker to move within it. After generation, we

read the new marker position and use it to choose the next window center

r_{t+1} .

Given a local cell p^{l} , we retrieve the cached layout \bar{M}_{t+1} and the

local validity mask s_{t+1} by copying the values from the corresponding world

cell p^{w} of the caches:

\bar{M}_{t+1}(p^{l})=\mathcal{M}_{t}(p^{w}),\qquad s_{t+1}(p^{l})=\mathcal{S}_{t}(p^{w}).

(1)

When a cached cell re-enters the local map ( s_{t+1}(p^{l})=1 ), we replace it during that frame’s denoising with its cached latent corrupted to the current noise level, following inpainting [1]. Cells around the character marker and cone are excluded, allowing its position and orientation to change.

The generator G_{\theta} comprises iterative latent denoising from Gaussian noise and VAE decoding, and is conditioned on the latents of the two previous joint frames \mathcal{H}_{t}=(x_{t-1},m_{t-1},x_{t},m_{t}) , the action a_{t} , the cached layout, and the appearance memory z_{t+1} (Sec. 3.2):

(X_{t+1},M_{t+1})=G_{\theta}\bigl(\mathcal{H}_{t},a_{t},\bar{M}_{t+1},s_{t+1},z_{t+1}\bigr).

(2)

View, map and memory tokens share one masked self-attention, as in MMDiT [11], while a_{t} is injected through cross-attention.

View tokens attend only to the view, map and memory tokens of their own frame while map tokens additionally attend to the map tokens of every frame in the context window.

Temporal context thus reaches the view through the map and memory.

Moving the map window changes where stationary objects appear in the local map. For example, if the window moves one cell right, a house appears one cell further to the left. Before the attention operation, we also shift the coordinates of map tokens from the previous window one cell left, so that the old and new tokens for the house use the same coordinates. This alignment is applied separately, to each map and for all timesteps. Further details are in Appendix B.

### S11 · Map cache update.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS1.SSS0.Px3)

During generation, the local map is centered at r_{t} , so as the character moves, some generated map cells fall out of the next local map. We retain their layout in the map cache, which is indexed by world coordinates, so we need to track how the center moves. Rather than using the input actions, which ignore the world state (e.g., moving forward while facing a wall), we detect the character motion in the map. During training, we instead use the recorded positions as window centers and read and write memory on the recorded frames.

Training maps are cropped around the previous recorded position, allowing the character marker to move off-center.

A deterministic detector \rho locates the generated character marker in

M_{t+1} and returns its offset from the window center in cell units, which

gives the next window center:

r_{t+1}=r_{t}+\rho(M_{t+1}).

(3)

The current map and memory reads and writes still use r_{t} , and r_{t+1} only defines the window for the next step.

We save the cells of the current window to the cache at p^{w}=r_{t}+p^{l} and set their entries in \mathcal{S}_{t+1} to one, so each cell keeps its last layout generated before leaving the window.

Cells covered by the drawn viewing cone do not update the cache, so the cache stores only the layout.

At the next step, cells are retrieved around the new center r_{t+1} with Eq. (1).

Details are in Appendix B.

### S12 · 3.2 Map-grounded memory

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS2)

Although the map cache retains the layout of the generated world, it ignores significant aspects such as colors, textures, and 3D appearance. To compensate for this, an appearance memory cache \mathcal{Z}_{t} stores a code per world cell, aligned with \mathcal{M}_{t} , containing information required for rendering previously rendered elements. All codes are initialized with a fixed neutral-gray VAE code u .

### S13 · Writing appearance in memory.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS2.SSS0.Px1)

Saving appearance-related information requires associating elements visible in the first-person view with map locations.

For this, we use the correspondences learned during joint generation: map-token features attend to view tokens while retaining their spatial addresses. Hence, they contain visual information in first-person view, grounded in map cell positions.

In practice, after generating the joint frame (X_{t+1},M_{t+1}) , we process the denoised latents x_{t+1},m_{t+1} in a separate DiT pass, with no added noise, a null action, and empty memory filled with u , similarly to [29]. Let h_{t+1}^{m}(p^{l}) denote the layer-normalized map-token feature at local cell p^{l}\in\mathcal{C} , extracted from a chosen layer \ell .

A learned projection W_{v} produces a candidate appearance code v_{t+1} relative to u :

v_{t+1}(p^{l})=u+W_{v}h_{t+1}^{m}(p^{l}).

(4)

Additionally, a gate \alpha_{t+1}(p^{l})\in[0,1] controls how much to write in memory, learning to preserve stored appearance where the current view provides insufficient evidence.

We compute scores \gamma_{t+1}(p^{l})=w_{g}^{\top}h_{t+1}^{m}(p^{l}) with a learned vector w_{g} , subtract their mean \bar{\gamma}_{t+1} over the local cells, and add a fixed negative bias \beta to favor conservative writes:

\alpha_{t+1}(p^{l})=\operatorname{sigmoid}\bigl(\gamma_{t+1}(p^{l})-\bar{\gamma}_{t+1}+\beta\bigr).

(5)

We use the thresholded gate \bar{\alpha}_{t+1}=\alpha_{t+1}\mathbf{1}[\alpha_{t+1}\geq 0.5] to prevent weak writes from eroding memory, where \mathbf{1} is the indicator function.

Using the same window center r_{t} as generation, we update the corresponding world cell p^{w}=r_{t}+p^{l} as

\displaystyle\mathcal{Z}_{t+1}(p^{w})={}

\displaystyle\bigl(1-\bar{\alpha}_{t+1}(p^{l})\bigr)\mathcal{Z}_{t}(p^{w})

(6)

\displaystyle+\bar{\alpha}_{t+1}(p^{l})v_{t+1}(p^{l}).

The update applies to both new cells initialized with u and previously visited cells.

Closed gates and cells outside the window preserve their codes.

### S14 · Reading from memory.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS2.SSS0.Px2)

To recover appearance on revisits, we retrieve codes z_{t+1} from \mathcal{Z}_{t} at the same world addresses as the map cache before generating (X_{t+1},M_{t+1}) :

z_{t+1}(p^{l})=\mathcal{Z}_{t}(p^{w}).

(7)

A cell that entered the map window but never the view thus has a cached layout while its memory code is still u .

Joint generation already learns which view content corresponds to each map location.

Memory tokens therefore borrow the keys of the map tokens at the same cells, including their spatial rotary positional embedding (RoPE) alignment, to reuse these correspondences while supplying stored appearance through their own values.

For one attention layer, let K_{m} denote the map-token keys and K_{z},V_{z} the memory-token keys and values.

Let h_{t+1}^{z} denote the memory-token hidden features initialized from z_{t+1} , and W_{z} the learned value projection:

K_{z}(p^{l})=K_{m}(p^{l}),\qquad V_{z}(p^{l})=W_{z}h_{t+1}^{z}(p^{l}).

(8)

Memory keys enter the same masked self-attention as view and map keys, rather than a separate memory cross-attention layer. Memory tokens attend only to themselves but are still updated across layers, and their final outputs are discarded.

Each denoising evaluation starts from the same retrieved z_{t+1} .

The persistent memory \mathcal{Z}_{t} is updated only by the separate write operation on the completed joint frame.

### S15 · 3.3 Training

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS3)

Figure 3: Training Atlas.

Clean frames are processed independently in one batched DiT pass to produce map features, candidate values and write

gates. Gated writes accumulate into \mathcal{Z}_{t} , from which we retrieve z_{t+1} to condition target t+1 .

The generation loss backpropagates through memory into the value head and writer, with gates detached.

Visibility supervision trains the gate head using detached features.

Both passes share DiT weights.

### S16 · Objective.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS3.SSS0.Px1)

We train joint frames with flow matching, first with bidirectional attention, then causal prediction from recent context and actions, and finally appearance-memory conditioning.

Every frame of a training clip is a target. At the start of a clip, missing context frames are replaced by pure noise.

All stages use the same flow matching objective, with appearance memory omitted in the first two, hence training with z_{t+1}=\varnothing .

In practice, we corrupt each target joint latent frame, with brackets denoting spatial concatenation:

[x_{t+1,\tau},m_{t+1,\tau}]=(1-\tau)[x_{t+1},m_{t+1}]+\tau\epsilon_{t+1}.

(9)

Here \epsilon_{t+1}\sim\mathcal{N}(0,I) is drawn independently for view and map, and \tau\in[0,1] is their shared noise level.

The DiT predicts the joint flow \widehat{f}_{t+1} from the noisy joint latents and \tau , conditioned as in Eq. (2) during memory training, and minimizes

\mathcal{L}_{\mathrm{gen}}=\left\|\widehat{f}_{t+1}-\bigl(\epsilon_{t+1}-[x_{t+1},m_{t+1}]\bigr)\right\|^{2}.

(10)

### S17 · Memory conditioning.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS3.SSS0.Px2)

Ground-truth memory is unavailable during training.

However, since writing uses only the current joint frame, we compute candidate values v_{t} and gates \bar{\alpha}_{t} for every frame of a long recorded clip in one batched clean pass, with no attention between frames (Fig. 3).

Starting from u , we accumulate the writes in time order with Eq. (6), and for each target t+1 retrieve z_{t+1} from \mathcal{Z}_{t} with Eq. (7) before applying that frame’s own write, so that every frame of the clip can be trained as a target.

A separate denoising pass predicts each target from its retrieved memory, recent context, actions and cached layout.

The retrieved memory thus holds only earlier observations, including ones older than the two context frames, and the generation loss backpropagates through the accumulated writes into the candidate values and writer features, learning what to store without ground-truth memory codes.

We detach the gates during accumulation, so this loss does not directly train w_{g} .

### S18 · Visibility supervision.

[原文定位](https://arxiv.org/html/2612.35528v1#S3.SS3.SSS0.Px3)

We additionally supervise the write gate so that it updates memory at map cells observed in the current view X_{t+1} only and preserves memory elsewhere.

Dataset visibility annotations provide binary labels y_{t+1}(p^{l}) , with 1 indicating a cell to write and 0 a cell to preserve.

The corresponding viewing region is also depicted as a green cone in the map to ease visual binding.

We supervise the gate before thresholding with binary cross-entropy, \mathcal{L}_{\mathrm{gate}}=\operatorname{BCE}\bigl(\alpha_{t+1}(p^{l}),y_{t+1}(p^{l})\bigr) , with label details in Appendix C. We detach the writer features h_{t+1}^{m}(p^{l}) for this loss, so it trains only w_{g} , and no visibility labels are needed at inference.

Memory training minimizes \mathcal{L}=\mathcal{L}_{\mathrm{gen}}+\lambda_{g}\mathcal{L}_{\mathrm{gate}} , where \lambda_{g} weights the gate loss.

We additionally mask recent RGB context to encourage memory use and train with model-generated context (in half of the examples) for robustness.

### S19 · 4 Experiments

[原文定位](https://arxiv.org/html/2612.35528v1#S4)

Turn

Walk

short

long

in map

beyond map

Method

Kept \uparrow

LPIPS \downarrow

Kept \uparrow

LPIPS \downarrow

Kept \uparrow

LPIPS \downarrow

Kept \uparrow

LPIPS \downarrow

FVD \downarrow

RGB KV cache (8 frames)

.30

.421

.01

.597

.00

.648

.00

.671

437

WorldMem [35]

.46

.426

.43

.476

.10

.584

.02

.655

315

PERSIST [12]‡

.76

.112

.73

.117

.21

.388

.05

.517

402

WorldWeaver [24]

.10

.551

.04

.603

.00

.574

.00

.615

316

Atlas (memory off)

.07

.243

.08

.264

.10

.392

.04

.592

290

Atlas (ours)

1.00

.161

1.00

.178

.77

.255

.42

.359

160

Table 1: Scripted return probes (Sec. 4.1). Kept \uparrow and LPIPS \downarrow compare each model’s return view with its own start view.

Atlas (memory off): final stage retrained with memory withheld.

‡PERSIST starts from the recorded frame and the true 3D voxel state, which includes mob identities that our monochrome map does not provide.

Best in bold, second underlined.

Path

Initial frame

Ours

RGB KV cache

WorldMem

PERSIST

WorldWeaver

Ours (no mem.)

Turn, short

Turn, long

Walk, in map

Walk, beyond map†

Figure 4: Returning to the start view.

Each row is a scripted probe, and every method starts from the same initial frame, follows the same actions and is shown back at exactly the starting pose.

Paths are top-down: green = start pose and view, red = furthest point (walks) or view turned to (turns), orange = the mob in the start view; dashed squares = our 32{\times}32 -block map window at the start (gray) and at the furthest point (red).

Insets show each method’s state at the return step: our generated top-down map; the oldest frame in the KV cache’s context and the oldest frame WorldMem retrieves (time labels); PERSIST’s 3D voxel world.

†The mob leaves the map window during the walk.

We evaluate whether Atlas restores what was seen when the character returns to a previously seen view, and demonstrate dynamic scenes and memory shared between characters.

### S20 · Minecraft dataset.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS1.SSS0.Px1)

We build a dataset of flat-plane villages with structures and static mobs, e.g., sheep, cows and villagers in the Minecraft engine (MineRL) [14], holding out entire worlds for evaluation. For each step, we record the first-person view X_{t} and an egocentric top-down map M_{t} , both at 256{\times}256 and 20 fps.

The map is rendered from the engine’s world state and covers a 32{\times}32 -block area around the character (8 px per block).

Structures appear as gray blocks, and the character and mobs as discs with view cones that indicate heading. The map is deliberately monochrome. It tells the model where things are, but a mob’s kind and appearance are only visible in the first-person view, so they must be stored in memory to be restored on return. Actions are idle, forward, and turn left/right ( 30^{\circ} per step), and combinations of these. To make memory necessary during training, the agent policy encourages revisits: besides touring the village, it repeatedly looks for a mob or a house, walks away, and returns to the same spot and heading.

### S21 · Training.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS1.SSS0.Px2)

We initialize from Wan2.1-T2V-1.3B [32] and condition on the two preceding latent view–map pairs. Training clips have 81 frames, encoded into 21 latent frames, and memory is trained over this full clip length.

We first train for 15k bidirectional and 3k causal steps, then 36k steps with memory on Minecraft village data, using AdamW with learning rate 10^{-4} .

### S22 · Metrics.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS1.SSS0.Px3)

We evaluate memory with scripted return probes on held-out worlds. Each probe starts from a recorded view and map, moves the character away so that the mob in the start view leaves the view, and brings it back to the exact start pose. We use four probe types:

Turn (short) and Turn (long): the character turns away in place and turns back, with the start view out of sight for 0.6–3 s or 3–15 s.

Walk (in map): the character walks away and back while the start location stays inside the 32{\times}32 -block map window.

Walk (beyond map): the character walks far enough that the start location leaves the map window and must be restored from memory once it re-enters, which never happens in training.

Every model receives the same start and actions and rolls out autonomously, without ground-truth poses. Since the context of Atlas holds only two frames and the map does not encode a mob’s kind, the kind can only be restored from memory, and longer probes exceed the horizon seen in training.

We score each model against itself. Kept checks whether the mob in the start view reappears with the same kind on return, and LPIPS compares the return view with the start view, which also penalizes small drift from the start pose.

In controls where the mob never leaves the view, every method keeps it after one 30^{\circ} turn and Atlas keeps it over rollouts as long as each probe (Kept 1.00), so losses on return come from leaving the view, not from rollout length.

### S23 · Baselines.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS1.SSS0.Px4)

We compare our map-grounded memory against four alternative ways of organizing memory: recent frames, retrieved past frames, an explicit 3D state, and recurrent latent registers. All baselines are trained on the same Minecraft village data, and at test time receive only the start and the action sequence, without ground-truth poses or maps, unless noted otherwise.

RGB KV cache: our backbone without the map, attending to the last 8 latent frames, so it can only recall what is still in context.

WorldMem [35]: we port its official memory block into our backbone and train it on the same data stages as our model. It retrieves past frames by camera pose, which at test time is estimated by integrating the actions.

On our probes, this estimate returns exactly to the start pose, so retrieval is not limited by pose error.

PERSIST [12] predicts a 3D voxel world state and renders frames from it. We fine-tune the official implementation and published weights on our data. In Tab. 1 it is given the true initial 3D voxel state, which includes mob identities that our map does not provide.

WorldWeaver [24]: we reimplement its recurrent World State Registers on our backbone, with its auxiliary state supervision, i.e., agent state and features of an overhead camera view used during training only.

PERSIST and WorldWeaver also use privileged state during training (a voxel world and an overhead view), so the comparison isolates how memory is organized rather than access to state.

Further details on the data, training, metrics and baselines are in Appendices C and D.

Turn

Walk

Variant

Kept \uparrow

LPIPS \downarrow

Kept \uparrow

LPIPS \downarrow

Atlas (full)

.83

.242

.48

.369

w/o memory

.04

.344

.06

.454

w/o context noise mask

.03

.351

.06

.455

w/o hard write cutoff

.72

.278

.42

.387

w/o memory write gate

.06

.329

.02

.361

w/o map w/ memory

.04

.601

.00

.639

Table 2: Ablations on the return probes (walks in map, short and long turns pooled).

Each row removes one component, and all variants are trained from the same initialization with the same budget, the first 7k steps of memory training. Best in bold, second underlined.

### S24 · Quantitative comparison.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS2.SSS0.Px1)

Table 1 reports revisit consistency. Atlas keeps the mob on

every turn (Kept 1.00), at both short and long gaps, and on in-map walks reaches Kept .77, where the strongest baseline reaches .21, although every such walk returns later than the 21-latent clips used in training.

It also achieves the lowest LPIPS on walks, and the second lowest on turns after PERSIST, which starts from the ground-truth 3D voxel state.

Each baseline forgets in a different way. The RGB KV cache loses the mob as soon as the start view leaves its context (Kept .30 after short and .01 after long turns, .00 after walks).

After turns, WorldMem’s retrieval does select the start frame (Fig. 4, insets), yet it reproduces the mob in fewer than half of the cases. After walks, it retrieves recent frames instead of the start frame. PERSIST loses

the few voxels that encode a mob over a walk. WorldWeaver’s registers

decode to the same average village in every world, as its auxiliary target, an

overhead view of the whole village, is mostly unobserved from a first-person

view.

Removing memory from Atlas isolates its contribution: with the same

backbone, rollout length and actions, Kept drops to at most .10, while

the generated map still restores the layout. Even when walks leave the map

window, so that the mob comes back into view before its location re-enters the

map, Atlas reaches Kept .42, while the baselines reach at most

.05. Lastly, Atlas achieves the best FVD (160 vs. 315–437 for the

baselines), and memory itself improves visual quality over

the memory-off variant (290).

### S25 · Qualitative comparison.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS2.SSS0.Px2)

Fig. 4 shows each method back at the start view. Atlas restores the same mob and buildings after turning away and after walking out of view, and its generated map shows the mob in place. The baselines return to a different mob or scene, and the insets show why: the KV cache’s context no longer holds the start view, and PERSIST’s voxel world has lost the mob. WorldMem retrieves the start frame after turning but often does not reproduce the mob, and after walking it retrieves recent frames instead of the start frame.

Atlas instead stores what it sees at the corresponding map location and reads it back when that location returns to view.

The left panel of Fig. shows the same behavior along a long exploration path.

### S26 · Dynamics.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS3.SSS0.Px1)

Our memory extends to dynamic scenes with one small addition: before each write, a learned local transport step uses consecutive generated maps to move memory codes along with moving entities, and the write gate keeps them until the entity is seen again.

We train this variant on clips with moving sheep (Fig. , details in Appendix D).

On held-out clips, a sheep that leaves the view and returns keeps its generated color in 91% of returns, against 31% with memory withheld.

### S27 · Multicharacter.

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS3.SSS0.Px2)

Multiple characters can share one memory. Each generates its own view and map, and since all read and write the same memory, what one has seen is available to the others.

In Fig. , a character arriving at a spot that another character observed earlier sees the same scene.

Memory is never shared between characters during training: each training clip has its own memory, and sharing is applied only at inference.

### S28 · 4.4 Ablations

[原文定位](https://arxiv.org/html/2612.35528v1#S4.SS4)

Table 2 ablates the main components of Atlas.

Removing memory entirely drops Kept to .04 on turns, which shows that the returns cannot be solved from the context frames alone.

Removing the context noise mask is equally harmful (.03). With clean context frames, the model can reconstruct its targets from the context and never learns to read memory.

Without the write gate, every cell in the window is overwritten at every frame, including cells the character cannot see. The map still restores the layout, so LPIPS stays similar, but stored mob identities are lost (Kept .06 on turns and .02 on walks).

Without the hard write cutoff, soft gates leak small writes into unseen cells, which slowly erode stored content. Short turns are unaffected (.86 vs. .85), but long turns drop from .81 to .62.

Finally, keeping memory but removing the map (trained to a constant black frame) also fails (Kept .04 and .00) and gives the worst LPIPS, since without the map the generated scene is not kept even over short turns.

Without map-cache inpainting, the full model keeps turns and in-map walks but halves Kept beyond the map (.21 vs. .42).

### S29 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.35528v1#S5)

We argue that a world model’s memory should be organized by space rather than time, and that a top-down map the model generates itself provides the natural

reference frame for doing so. Atlas jointly generates the first-person view and this map, and ties an expandable memory to the map’s locations, so that what was seen is stored where it is. Without ground-truth poses at inference, it keeps content consistent on revisits where frame retrieval, 3D world states and latent registers forget, and the same memory extends to dynamic scenes and to multiple characters sharing one world.

Learning from reconstructed rather than engine-rendered maps is a natural next step, and further limitations are discussed in Appendix A.

With Atlas, world models can stop remembering videos and start

remembering worlds.

### S30 · Acknowledgements

[原文定位](https://arxiv.org/html/2612.35528v1#Sx1)

Alexander Pondaven is generously supported by the EPSRC Centre for Doctoral Training in Autonomous Intelligent Machines and Systems [EP/S024050/1]. This work was done during an internship at Odyssey.

### S31 · References

[原文定位](https://arxiv.org/html/2612.35528v1#bib)

[1]

O. Avrahami, O. Fried, and D. Lischinski (2023)

Blended latent diffusion.

ACM Trans. Graph. 42 (4).

External Links: ISSN 0730-0301,

Link,

Document

Cited by: §3.1.

[2]

J. Bruce et al. (2024)

Genie: generative interactive environments.

In ICML,

Cited by: §1,

§2.

[3]

A. Bulatov, Y. Kuratov, and M. Burtsev (2022)

Recurrent memory transformer.

In NeurIPS,

Cited by: §2.

[4]

I. P. Chandratreya et al. (2026)

MilliVid: hierarchical latents for long-range consistency in video generation.

arXiv preprint arXiv:2606.09056.

Cited by: Appendix D,

§1,

§2.

[5]

H. H. Chen et al. (2026)

The Past Frames the Future: memory for autoregressive video generation.

arXiv preprint arXiv:2609.28466.

Cited by: §1,

§2.

[6]

J. Chen, Y. Zhao, Y. Huang, L. Cui, L. Dong, T. Lv, Q. Chen, and F. Wei (2025)

Model as a Game: on numerical and spatial consistency for generative games.

In ICCV Workshops,

Cited by: §2.

[7]

T. Chen, Z. Ding, A. Li, C. Zhang, Z. Xiao, Y. Wang, and C. Jin (2026)

Recurrent Autoregressive Diffusion: global memory meets local attention.

In ECCV,

Cited by: §2.

[8]

H. Choi, D. Chung, H. Kim, S. Jin, J. Choi, J. Seo, and S. Kim (2026)

World Observer: Joint Actor-Observer Generation for Persistent World Modeling.

arXiv preprint arXiv:2610.02162.

Cited by: §2.

[9]

K. Dalal et al. (2025)

One-minute video generation with test-time training.

In CVPR,

Cited by: §2.

[10]

Z. Duan et al. (2026)

LiveWorld: simulating out-of-sight dynamics in generative video world models.

arXiv preprint arXiv:2603.07145.

Cited by: §2.

[11]

P. Esser et al. (2024)

Scaling rectified flow transformers for high-resolution image synthesis.

In ICML,

Cited by: §3.1.

[12]

S. Garcin, T. Walker, S. McDonagh, T. Pearce, H. Bilen, T. He, K. Wang, and J. Bian (2026)

Beyond Pixel Histories: world models with persistent 3D state.

In ICML,

Cited by: §1,

§2,

§4.1,

Table 1.

[13]

B. Gu et al. (2026)

WorldCraft: From Camera Navigation to Object Manipulation in Interactive Video World Models.

arXiv preprint arXiv:2605.25077.

Cited by: §2.

[14]

W. H. Guss, B. Houghton, N. Topin, P. Wang, C. Codel, M. Veloso, and R. Salakhutdinov (2019)

MineRL: a large-scale dataset of minecraft demonstrations.

arXiv preprint arXiv:1907.13440.

Cited by: §4.1.

[15]

Y. He, B. Tan, Z. Gao, Y. Shen, Y. Liu, N. Xue, and Y. Xu (2026)

Persistent Planar Memory for Video World Models.

In NeurIPS,

Cited by: §2.

[16]

J. Hu et al. (2026)

Learning to Retrieve: Internalizing Memory Retrieval for Video World Models.

arXiv preprint arXiv:2610.11444.

Cited by: §2.

[17]

J. Jeong, K. Choi, S. Chung, Y. Yun, and Y. Uh (2026)

UniState: Unifying Memory and Intervention for Controllable World Simulation.

arXiv preprint arXiv:2610.25414.

Cited by: §2.

[18]

S. W. Kim, Y. Zhou, J. Philion, A. Torralba, and S. Fidler (2020)

Learning to simulate dynamic environments with GameGAN.

In CVPR,

Cited by: §2.

[19]

J. Li, J. Tang, Z. Xu, L. Wu, Y. Zhou, S. Shao, T. Yu, Z. Cao, and Q. Lu (2025)

Hunyuan-GameCraft: high-dynamic interactive game video generation with hybrid history condition.

arXiv preprint arXiv:2506.17201.

Cited by: §1,

§2.

[20]

R. Li et al. (2026)

OverSeer: multi-agent world models beyond what agents see.

arXiv preprint arXiv:2610.28554.

Cited by: §2.

[21]

H. J. Lillemark, B. Huang, F. Zhan, Y. Du, and T. A. Keller (2026)

Flow Equivariant World Models: structured memory for dynamic environments.

In ICML,

Cited by: §2.

[22]

Z. Lin, Z. Wang, C. Tan, B. Wen, and Y. Jin (2026)

StatePlay: state-aware game world models for mechanics-consistent generation.

arXiv preprint arXiv:2607.26754.

Cited by: §2.

[23]

X. Liu, R. Li, and S. Ma (2026)

Mallea: Building, Steering, and Memorizing Worlds with Coding Agent.

arXiv preprint arXiv:2610.21283.

Cited by: §2.

[24]

S. Mo, Y. Li, Z. Leng, K. K. Singh, and B. Zhou (2026)

Streaming multi-agent autoregressive diffusion model with world state registers.

arXiv preprint arXiv:2607.21594.

Cited by: §2,

§4.1,

Table 1.

[25]

E. Parisotto and R. Salakhutdinov (2018)

Neural Map: structured memory for deep reinforcement learning.

In ICLR,

Cited by: §2.

[26]

J. Pasukonis, T. Lillicrap, and D. Hafner (2023)

Evaluating long-term memory in 3D mazes.

In ICLR,

Cited by: Appendix F.

[27]

R. Po, Y. Nitzan, R. Zhang, B. Chen, T. Dao, E. Shechtman, G. Wetzstein, and X. Huang (2025)

Long-context state-space video world models.

In ICCV,

Cited by: §2.

[28]

R. Po, D. J. Zhang, A. Hertz, G. Wetzstein, N. Wadhwa, and N. Ruiz (2026)

MultiGen: level-design for editable multiplayer worlds in diffusion game engines.

arXiv preprint arXiv:2603.06679.

Cited by: §1,

§2.

[29]

A. Pondaven et al. (2025)

Video motion transfer with diffusion transformers.

In CVPR,

Cited by: §3.2.

[30]

A. Pondaven, Z. Wu, I. Gilitschenski, P. Torr, S. Tulyakov, F. Pizzati, and A. Siarohin (2026)

ActionParty: multi-subject action binding in generative video games.

In ECCV,

Cited by: §1,

§2.

[31]

N. Savov, S. M. Ailuro, D. P. Paudel, Y. Du, X. Wang, and L. V. Gool (2026)

Momentum: persistent dynamics for video world models.

arXiv preprint arXiv:2610.23423.

Cited by: §2.

[32]

Team Wan et al. (2025)

Wan: open and advanced large-scale video generative models.

arXiv preprint arXiv:2503.20314.

Cited by: §4.1.

[33]

W. Wang et al. (2026)

Latent spatial memory for video world models.

arXiv preprint arXiv:2606.09828.

Cited by: §1,

§2.

[34]

Z. Wei et al. (2026)

Geometry-Aware Implicit Memory for Video World Models.

arXiv preprint arXiv:2606.02436.

Cited by: §2.

[35]

Z. Xiao, Y. Lan, Y. Zhou, W. Ouyang, S. Yang, Y. Zeng, and X. Pan (2025)

WorldMem: long-term consistent world simulation with memory.

In NeurIPS,

Cited by: §1,

§2,

§4.1,

Table 1.

[36]

S. Yang et al. (2026)

LongLive: real-time interactive long video generation.

In ICLR,

Cited by: §1,

§2.

[37]

D. Ye et al. (2025)

Yan: foundational interactive video generation.

arXiv preprint arXiv:2508.08601.

Cited by: §1,

§2.

[38]

Z. Ye et al. (2026)

WorldCast: distributed multiplayer world models.

arXiv preprint arXiv:2610.12412.

Cited by: §2.

[39]

J. Yu, Y. Qin, X. Wang, P. Wan, D. Zhang, and X. Liu (2025)

GameFactory: Creating New Games with Generative Interactive Videos.

In ICCV,

Cited by: §1,

§2.

[40]

W. Yu et al. (2026)

MosaicMem: Hybrid Spatial Memory for Controllable Video World Models.

arXiv preprint arXiv:2603.17117.

Cited by: §1,

§2.

[41]

J. Zhang, Y. Zhou, J. Li, D. Ye, Q. Dou, and Y. Cheng (2026)

PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State.

arXiv preprint arXiv:2611.07867.

Cited by: §2.

[42]

T. Zhang et al. (2026)

Test-time training done right.

In ICLR,

Cited by: §2.

[43]

Y. Zhang, C. Peng, B. Wang, P. Wang, Q. Zhu, F. Kang, B. Jiang, Z. Gao, E. Li, Y. Liu, and Y. Zhou (2025)

Matrix-Game: Interactive World Foundation Model.

arXiv preprint arXiv:2506.18701.

Cited by: §1,

§2.

[44]

R. Zhao et al. (2026)

Population-scalable multi-agent world modeling across scene geometries.

arXiv preprint arXiv:2608.08600.

Cited by: §2.

### S32 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.35528v1#S5)

Atlas: Persistent Spatial Memory for Map-Grounded World Generation

Supplementary Material

Video results are on the project page, https://odysseyml.github.io/atlas/.

They cover open-world long walks with the global map built from the generated maps, explorations and minute-long tours, return probes with all methods side by side, out-and-back routes, moving entities, shared worlds with several characters, failure cases, ablations, natural terrain and the Memory Maze environment. Memory ablated runs the same trained Atlas model with the same actions, without reading its memory and without retraining.

### S33 · Appendix A Limitations

[原文定位](https://arxiv.org/html/2612.35528v1#A1)

Atlas is trained with maps and visibility labels rendered from the game engine, which real videos do not provide. At inference it needs neither, but applying it to real scenes would require maps from reconstruction.

Atlas remembers what is anchored in the map.

Content without a distinct map feature, such as paths, is not retained reliably, and the map’s extent bounds what can be remembered, so distant background such as mountains is lost.

Larger maps or dedicated background memory could address this.

Appearance is written to memory through view–map correspondences that emerge implicitly

during joint diffusion.

This can confuse similar identities, e.g., horses and mules, and may not suffice for more complex visuals.

Distant entities cover few pixels, so a misrendered far-away entity can overwrite its memory with the wrong content.

Finally, dynamics are only updated where maps are generated, i.e., around characters, and preserving the identity of moving entities becomes harder in complex scenes with fewer direct revisits.

### S34 · Appendix B Architecture details

[原文定位](https://arxiv.org/html/2612.35528v1#A2)

Figure 5: Attention mask of the shared self-attention for the two context frames and the target, with view ( x ), map ( m ) and memory ( z ) tokens.

Rows are queries and columns are keys.

Within a colored block every query attends to every key, except that each memory token attends only to itself.

### S35 · Attention mask.

[原文定位](https://arxiv.org/html/2612.35528v1#A2.SS0.SSS0.Px1)

Fig. 5 shows the full mask.

Attention within the three-frame window is not causally masked. Instead, the noising enforces causality: slots after the target are always pure noise, so the target never sees a later frame. For example, the first frame of a clip is generated with the two following slots as noise.

Memory tokens attend only to themselves, and their keys are those of the map tokens at the same cells, Eq. (8), so view and map queries find stored appearance by map location.

The RoPE coordinate shift of Sec. 3.1 is applied to the map and memory tokens of the context frames but not to the target frame, so the target’s view–map geometry stays the one learned in training.

### S36 · Map cache and position detector.

[原文定位](https://arxiv.org/html/2612.35528v1#A2.SS0.SSS0.Px2)

The cache stores the model’s own clean map latents, except cells within 4 pixels of the character marker or its viewing cone, so it holds only the layout.

\rho locates the character marker (a black disc with a green viewing sector) in the decoded generated map by template correlation, and the next window is centered on it. It finds the marker in the start and return frames of all 576 probes.

Figure 6: Latent world memory of the Fig. 1 rollout at latent frames 0, 6, 27, 44, 79 and 83, shown with its first three principal components as colors over the faded map.

Yellow marks cells written at that frame, weighted by the write gate, the blue square is the window read, and the red line is the character’s path.

The memory fills in as the character explores and is read back on revisits (videos on the project page).

### S37 · Dynamic transport.

[原文定位](https://arxiv.org/html/2612.35528v1#A2.SS0.SSS0.Px3)

For moving entities (Sec. 4.3), a transport step moves stored codes with the entities before each write of Eq. (6).

Intuitively, each world cell attends to its neighbors in consecutive maps to find where its entity came from, and pulls that entity’s stored code along.

Only the moving-sheep variant uses this step (Sec. D).

Let p,q be world cells, so the map patches at q are m_{t+1}(q-r_{t}) and m_{t}(q-r_{t-1}) , zero outside the window.

With \mathcal{N}(p) the cells within radius three of p , including p ,

\displaystyle Q(p)

\displaystyle=f_{Q}\bigl(m_{t+1}(p-r_{t})\bigr),

(11)

\displaystyle K(q)

\displaystyle=f_{K}\bigl(m_{t+1}(q-r_{t}),\,m_{t}(q-r_{t-1}),\,\mathcal{Z}_{t}(q)\bigr),

\displaystyle a(p,q)

\displaystyle=\underset{q\in\mathcal{N}(p)}{\operatorname{softmax}}\Bigl(\tfrac{Q(p)^{\top}K(q)}{\sqrt{d}}+b_{q-p}\Bigr),

where f_{Q} and f_{K} are learned projections of layer-normalized patches to dimension d ( f_{K} sums one per input) and b_{q-p} is a learned offset bias.

A learned amount

\kappa(p)=f_{\kappa}\Bigl(m_{t+1}(p-r_{t}),\,\mathcal{Z}_{t}(p),\,\textstyle\sum_{q}a(p,q)\mathcal{Z}_{t}(q)\Bigr)

(12)

sets how much is moved into p , where f_{\kappa} is an affine head clipped to [0,1] .

Let w(p,q)=\kappa(p)\,a(p,q)\,\mathbf{1}[q\neq p] , and let e(p)=\min\bigl(1,\sum_{r}w(r,p)\bigr) be the fraction of cell p that has moved away. What stays behind is

\mathcal{Z}^{\prime}_{t}(p)=\bigl(1-e(p)\bigr)\,\mathcal{Z}_{t}(p)+e(p)\,u,

(13)

so a cell that is fully vacated becomes the learned empty code u , and a cell that nothing left keeps its code. Arriving contents are added on top:

\tilde{\mathcal{Z}}_{t}(p)=\sum_{q}w(p,q)\,\mathcal{Z}_{t}(q)+\Bigl(1-\sum_{q}w(p,q)\Bigr)\,\mathcal{Z}^{\prime}_{t}(p),

(14)

and the write then updates \tilde{\mathcal{Z}}_{t} in place of \mathcal{Z}_{t} .

In training, the recorded sheep motion gives, for each cell p a sheep moves into, the world cell q^{*} it left.

A loss pulls \kappa(p) toward 1 on those cells and toward 0 elsewhere, and maximizes \log a(p,q^{*}) .

At inference no positions are given, and a and \kappa are predicted from the maps alone.

### S38 · Memory size and cost.

[原文定位](https://arxiv.org/html/2612.35528v1#A2.SS0.SSS0.Px4)

The world memory has no fixed extent, since the model only sees positions relative to its window. We keep a 48{\times}48 grid of 2{\times}2{\times}16 latent values on the GPU (0.3 MB in bf16) around the character and move cells that leave it to a store, from which they are loaded again on return. The map cache is of similar size. Fig. 6 shows the memory filling in over the Fig. 1 rollout.

Memory adds 5% inference time per latent frame and no measurable GPU memory, and in training, with gradients through the writes, 17% time and 3% memory per step.

Sampling uses no classifier-free guidance.

With fewer steps, Kept on 64 return probes is .797 at 20 and 4 steps, .766 at 2 and .641 at 1, and with optimizations that leave the output unchanged a latent frame takes 0.28 s at 2 steps on one RTX PRO 6000, close to real time (0.2 s at 20 fps).

Cost per frame does not grow with rollout length: a 10-minute rollout (3000 latent frames, 4 sampling steps) runs at a constant 0.57 s per frame on one GPU, and places revisited after 9 minutes look unchanged (video on the project page).

### S39 · Appendix C Training details

[原文定位](https://arxiv.org/html/2612.35528v1#A3)

Parameter

Value

Tokens

16{\times}16 per view and per map

Map token

2{\times}2 blocks

Memory grid

48{\times}48 cells, margin of 4

Writer layer \ell

output of block 25

Gate bias \beta

\log(0.02/0.98)

Write cutoff

0.5

Gate loss weight \lambda_{g}

0.05

Context noise mask

50% of windows, \sigma\in[0.98,0.995]

Generated context

50% of steps, 4-step sampler

Sampler

Euler (flow matching), 20 steps, timestep shift 5

Table 3: Hyperparameters of the final model.

Tab. 3 lists the hyperparameters of the final model.

Each training stage of Sec. 4.1 is warm-started from the previous one, with 2 clips per GPU on 32 to 64 GPUs.

The memory stages start on a large village set (about 1M clips) and finish on smaller sets with more revisits, and the cached-layout input is added for the last 4k of the 36k memory steps.

Ablations (Tab. 2) use the first 7k memory steps with the component removed in every stage, compared with the full model trained on the same schedule.

### S40 · Encouraging memory use.

[原文定位](https://arxiv.org/html/2612.35528v1#A3.SS0.SSS0.Px1)

In half of the training windows the context views are replaced by noise and the target is drawn at a very high noise level, so the target’s appearance must come from memory.

In half of the training steps, the context frames are generated by the model itself with a 4-step sampler, which makes it robust to its own outputs.

The cached-layout input is trained on the recorded maps with random dropping, shifting and blurring of cached cells, and the map loss on re-entering cells is weighted by 4.

Inpainting is applied only at inference.

### S41 · Visibility supervision.

[原文定位](https://arxiv.org/html/2612.35528v1#A3.SS0.SSS0.Px2)

The write gates are supervised with visibility labels from the engine: clearly visible entities and visible background cells are written, while occluded, off-screen and out-of-cone content is held.

Inference uses predicted gates without labels.

### S42 · Data.

[原文定位](https://arxiv.org/html/2612.35528v1#A3.SS0.SSS0.Px3)

Each world has a single character at fixed midday and 7 distinct mob kinds.

The final set has 87 worlds, 71 for training and 16 held out for evaluation (Fig. 7).

Figure 7: Start views and maps from six held-out worlds (first frame of the recordings, VAE-decoded).

Titles name the mobs in view.

The character is the disc with the green viewing sector at the map center, other discs are mobs and gray shapes are structures.

### S43 · Return probes.

[原文定位](https://arxiv.org/html/2612.35528v1#A4.SS0.SSS0.Px1)

Each probe starts from one of 32 recorded start frames in the 16 held-out worlds.

Walks go 4, 8 or 12 blocks away (in map) or 16, 24 or 36 blocks (beyond map), 576 probes in total.

Kept uses a mob detector and kind classifier trained on training worlds only (recall .96, precision .99, kind accuracy 97.7% on held-out worlds).

Scoring a start against the return of a different probe gives Kept .06, the chance level.

### S44 · FVD.

[原文定位](https://arxiv.org/html/2612.35528v1#A4.SS0.SSS0.Px2)

FVD uses I3D features of 16-frame windows from the 89 autonomous 32 s rollouts, with the VAE-decoded recordings as reference, so the VAE error is shared by both sides.

### S45 · Baselines.

[原文定位](https://arxiv.org/html/2612.35528v1#A4.SS0.SSS0.Px3)

We aimed for the closest comparison our setting allows.

Every baseline is trained on our Minecraft data, including the final set with out-and-back routes, receives the same start frame and actions at test time, and is scored with the same probes and detector.

Where an official implementation exists we use it and adapt only what our setting requires.

WorldMem retrieves past frames by camera pose.

It is trained with the recorded poses, and since no method receives ground-truth poses at test time, it uses poses integrated from the actions.

PERSIST uses the official implementation and published weights, fine-tuned on our data, and represents mobs as voxel entities.

It needs a 3D world state to start from, so we give it the true initial voxel state, and its camera follows the actions exactly.

WorldWeaver uses 256 registers with its agent-state and overhead-view supervision.

We omit its text-caption supervision, since captions of our single-character village clips would be nearly identical and carry little state.

### S46 · Bounded context.

[原文定位](https://arxiv.org/html/2612.35528v1#A4.SS0.SSS0.Px4)

The RGB KV cache in Tab. 1 measures models that remember through a bounded window of recent frames: it keeps the mob only while the start view is still in context.

MilliVid [4] lengthens such a window by keeping older frames at coarser resolution (447 frames, the oldest at 4 tokens per frame), but anything older is still dropped.

It also needs 255 recorded context frames and denoises 192 future frames at once, so it cannot run our single-frame, interactive probes.

We therefore test its released checkpoint on its own data: after its 256 context frames, the character walks out, turns around, walks back and turns again to the start pose (Fig. 8).

Within the window it returns to the start view (LPIPS .44 to the start view at 6 s, against .51 for a view from another clip), but past it the return view is no closer to the start view than that unrelated view (.57 and .53 at 24 and 42 s, against .54 and .52; 3 clips each).

Like the KV cache, it fails once the start view leaves its window, only later.

Trip vs. memory window

Start (last recorded frame)

Walking out

Walking back

Back at the start pose

Figure 8: Bounded context forgets. MilliVid’s released checkpoint on its own data walks out and back after its 256 recorded context frames.

Left: trip duration against its 447-frame (22 s) window, which ends at the return.

After a 5.8 s trip the start view is still in the window and the return matches it. After 23.8 and 41.8 s trips the start view has left the window, and the character returns to a different place.

### S47 · Moving sheep.

[原文定位](https://arxiv.org/html/2612.35528v1#A4.SS0.SSS0.Px5)

This variant is trained on 3,599 clips in which five sheep with random wool colors walk around a walking and turning character, and evaluated on 159 clips from held-out worlds.

Each sheep sighting is assigned a wool color by a nearest-neighbor vote against the recordings, and a return is kept when the color matches the sheep’s previous sighting.

The scorer reaches 95% on the recordings themselves.

Lap 1, 0:09

Map

Lap 4, 4:00

Map

Lap 8, 9:07

Map

One 10-min rollout

\cdots

\cdots

Desert, start

Map at start

Desert, return

Taiga, start

Map at start

Taiga, return

Natural terrain

A’s view: sees B

A’s map

B’s view: sees A

B’s map

Closer: A sees B

Closer: B sees A

Shared world

Start

Map (no colors)

Button out of view

Return

Map at return

Return, memory ablated

Memory Maze

Figure 9: More applications, frames from the videos on the project page (Atlas in bold).

One 10-minute rollout: the same point of a ring at laps 1, 4 and 8, view and generated map; the same house returns on every lap.

Natural terrain: return probes in two biomes: the start view, the generated map at the start, and the view back at the start pose.

Shared world: two characters share one world memory and face each other; each view shows the other character (circled) where the maps place it.

Memory Maze: the red button leaves the view and returns red. The map holds no colors, and with memory ablated the button returns in another color.

### S48 · Appendix E Additional results

[原文定位](https://arxiv.org/html/2612.35528v1#A5)

in map

beyond map

long walks

Method

4

8

12

16

24

36

64

96

128

RGB KV cache

.00

.00

.00

.00

.00

.00

–

–

–

WorldMem

.19

.12

.00

.00

.00

.06

–

–

–

PERSIST

.21

.21

.21

.14

.00

.00

–

–

–

WorldWeaver

.00

.00

.00

.00

.00

.00

–

–

–

Atlas (memory off)

.06

.19

.06

.06

.00

.06

.06

.06

.00

Atlas (ours)

.88

.75

.69

.56

.44

.25

.38

.31

.31

Table 4: Robustness to walk distance. Kept on walk probes grouped by how far the character walks before returning, 16 probes per distance. Longer walks keep the start out of view for longer, and past 16 blocks they also move it out of the map window, so it must be restored from memory alone. Every baseline is at or below chance (.06) by 24 blocks, so they are not run further.

### S49 · Robustness to walk distance.

[原文定位](https://arxiv.org/html/2612.35528v1#A5.SS0.SSS0.Px1)

We stress the memory by increasing how far the character walks before returning, using the walk probes of Tab. 1 grouped by distance (Tab. 4).

Atlas degrades gradually from .88 at 4 blocks to .25 at 36, while every baseline stays at or below .21.

Past 36 blocks it levels off: Kept stays between .25 and .38 up to 128 blocks, far beyond the horizon seen in training, and at every distance the return view is closer to the start view than with memory ablated (LPIPS .27–.35 against .39–.45).

### S50 · Return-pose drift.

[原文定位](https://arxiv.org/html/2612.35528v1#A5.SS0.SSS0.Px2)

On the return probes, losses are not caused by drift: inside the map, Atlas returns within 0.25 blocks (median) of the start pose, and lost mobs drift no more than kept ones.

### S51 · Natural terrain.

[原文定位](https://arxiv.org/html/2612.35528v1#A6.SS0.SSS0.Px1)

We also apply the recipe to villages on natural terrain in six biomes, including desert, savanna and taiga, using an earlier checkpoint of that run.

Here the view is limited to what lies in the local map window: the game’s fog ends the view at the window’s edge (16 blocks), so every visible part of the scene is also on the map. This is an alternative to the flat ground around our main villages, where nothing lies beyond the window.

On 169 return probes in 21 held-out worlds, memory brings the return view closer to the start view than with memory ablated in 80% of probes (LPIPS .345 vs. .443), 95% for 90∘ turns and 67% for short walks, with a gain in every biome.

Without memory, the view often collapses into a blurred close-up, which accounts for part of this gap.

Fig. 9 (second row) shows return probes in two biomes.

### S52 · Characters see each other.

[原文定位](https://arxiv.org/html/2612.35528v1#A6.SS0.SSS0.Px2)

Atlas can also be trained with a shared memory: a checkpoint trained on village data with three characters sharing one memory also draws the other characters in each generated map and view.

In 44 three-character rollouts, a partner inside a character’s map window is drawn within 2 blocks of its own position in 89% of frames (median distance 0.62 blocks).

In a blinded check of 40 frames where the partner stands 2–6 blocks ahead, a figure is visible in the view in 50% of frames, and in none of 40 frames without a partner ahead.

Fig. 9 (third row) shows two characters facing each other.

### S53 · Memory Maze.

[原文定位](https://arxiv.org/html/2612.35528v1#A6.SS0.SSS0.Px3)

Memory Maze [26] is a 3D maze with colored buttons that an agent has to remember.

We train the same recipe on recorded walks through 9{\times}9 mazes. The map shows the walls, the buttons and the character, but no colors, so a button’s color can only be restored from memory.

Each test walk starts from one recorded frame in a held-out maze, looks at a button, walks away so it leaves the view, and comes back.

Over 6 walks with 8 seeds each, the button returns with the color it had before it left in 48 of 48 rollouts, against 19 of 48 with memory ablated.

Fig. 9 (bottom row) shows one walk.

### S54 · Ten-minute rollout.

[原文定位](https://arxiv.org/html/2612.35528v1#A6.SS0.SSS0.Px4)

A single rollout runs for 10 minutes (12,000 frames at 20 fps) while the character laps a ring in a village, using a longer-trained checkpoint and 4 sampling steps.

On every lap the same house returns with its layout intact (Fig. 9, top row).
