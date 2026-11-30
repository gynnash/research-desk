---
schema_version: 1
kind: original_snapshot
title: 'VideoCoS: When Do Executable World States Help Video Reasoning and Generation?'
source_id: paper-cc1fd875-be76-4f11-a0e0-7f5cd236cb25
source: arXiv
authors:
- Yu, Shoubin
- Lee, Daeun
- Wang, Zun
- Lin, Han
- Zhang, Yue
- Bansal, Mohit
published_at: '2026-11-26'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2611.35375v1
captured_at: '2026-11-30T10:21:31.326204+00:00'
content_sha256: 9da2943319bb367fdf5b5845409bf19c4e198991fd6b35cded83421ee8b93934
coverage: full_text
research_coverage: full_text
---

# VideoCoS: When Do Executable World States Help Video Reasoning and Generation?

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.35375v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.35375v1)；响应 SHA-256：`dac5c99a2c805d662b84ec04469f44258115d3269bbbae85f3946bb00279c7f8`；抓取时间：2026-11-30T10:21:15.153466+00:00。
- [text/html](https://arxiv.org/html/2611.35375v1)；响应 SHA-256：`dbf4c23e60d3c0d83f48a319a0c9e4d9f1708546961f21e30f200b23d1907cf2`；抓取时间：2026-11-30T10:21:22.766463+00:00。

## 抽取正文

### S1 · VideoCoS : When Do Executable World States Help Video Reasoning and Generation?

[原文定位](https://arxiv.org/html/2611.35375v1)

Shoubin Yu

††thanks: Equal contribution.

Daeun Lee*

Zun Wang

Han Lin

Yue Zhang

Mohit Bansal

Affiliation: UNC Chapel Hill

Affiliation: https://videocos.github.io

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.35375v1#abstract1)

Video reasoning and generation often depend on the underlying world state, e.g., scene entities, their spatial layouts, and object and camera motion.

We investigate whether and when representing this state as an executable program improves video reasoning, generation, and embodied planning.

We introduce a unified read–write formulation that casts reasoning as state queries and generation as state edits, alongside Video Reasoning and Generation via Code States (VideoCoS), a decoupled agentic framework operating via Blender code.

A perception-grounded codification agent first reconstructs a reusable scene program from raw video. A separate reasoning agent then works from this program alone, isolating the effect of the state, and reads it to answer questions or writes to it via edits, simulation, and rendering.

Across seven read and write task families, three findings emerge.

(1) Executable states help when a task reduces to explicit geometric operations on 3D structure, such as imagined-viewpoint reasoning, novel-view rendering, and rigid object placement.

(2) They fall short when answers combine several noisy state estimates (e.g., object order) or depend on physical realism, such as hand interaction, fluids, and photorealism.

(3) Executable states outperform raw perception inputs, and their effectiveness in reasoning depends on the accuracy of task-relevant information rather than visual fidelity. Different tasks tolerate different levels of reconstruction error.

We hope our study motivates hybrid world models that combine the complementary strengths of executable code and diffusion models, where code maintains persistent scene structure and supports planning, and diffusion models handle photorealistic and non-rigid rendering.

Figure 1: Executable world state for unified video reasoning and generation.

Left: Unlike VLMs and video diffusion models with implicit, entangled latents, VideoCoS codifies a video once into an executable program (scene.blend), an explicit, factorized, and persistent state that a reasoning agent queries (query.py) to answer questions or edits and simulates (generate.py) to render new videos.

Right: Performance across Read and Write axes relative to base models without executable state (gray). Blue shows gains (e.g., viewpoint, object placement, goal completion, physical understanding). Pink shows bottlenecks (history, physical realism).

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.35375v1#S1)

Understanding and generating videos requires more than what any single frame shows. Frames capture observations, whereas the world state describes what persists behind them, namely which entities exist, where they are, and how they and the camera move over time.

In the indoor scene of Fig. 2, counting the cups across a walkthrough requires maintaining persistent object identities across occlusions (T1), and rendering the room from a new angle requires updating the camera trajectory while keeping the scene layout fixed (T5).

We call such tasks state-centric.

As shown in Fig. 1, current video models keep this state implicit: video-language models (VLMs) predict spatial counts and directions directly from visual features [Yang et al., 2025, Lee et al., 2026], while video diffusion models entangle object identity, geometry, and viewpoint inside high-dimensional latents [Wang et al., 2026d, Wang et al., 2026c, Cai et al., 2025, Tong et al., 2025, He et al., 2025, Newman et al., 2026].

Lacking explicit persistence and factorized representation, these models struggle to understand and stay consistent across large viewpoint shifts, cannot execute exact geometric transformations, and frequently corrupt untargeted objects when editing or inspecting a single scene factor.

A growing line of work makes this state explicit as executable code, using coding agents to reconstruct a video into a Blender program [Tang et al., 2026b, Gao et al., 2026, Tang et al., 2026a].

Built once from video, such a program provides a persistent, factorized, and simulatable world state that can be queried to answer questions or edited and re-rendered to generate new videos.

However, two gaps remain:

(1) existing methods rely solely on a coding agent’s visual perception without geometric

or tracking priors, yielding imprecise, interpenetrating scenes that break downstream tasks; and

(2) prior work evaluates how visually similar renders are to the input video, leaving open whether a state reconstructed from raw video can reliably support downstream reasoning and generation.

We therefore ask whether and when an executable world state helps video reasoning and generation, and where its limitations lie.

Figure 2:

Overview of our seven state-centric video tasks. Read tasks (T1–T4) query entity identities, geometry, observer-relative coordinates, and visibility history from the scene state. Write tasks (T5–T7) modify targeted state components under specific drivers and render the resulting video.

In this paper, we answer this question through a unified read–write formulation, a diagnostic task suite, and a decoupled agentic framework.

As illustrated in Fig. 1 (bottom-left), we first formalize the world state as decoupled components (entities, 3D geometry, and camera trajectory) instantiated as an executable scene program, and unify video reasoning as state reads (querying the state without changing it) and video generation as state writes (editing or simulating targeted components while keeping the rest fixed).

Next, we organize existing benchmarks into seven task families probing distinct state components (from T1 to T7 in Fig. 2): four read tasks (object counting, metric geometry, viewpoint, and appearance order) and three write tasks (novel-view synthesis, goal planning, and future prediction).

Because benchmarks lack ground-truth programs, every state must be inferred directly from raw video, which allows us to test whether noisy reconstructions still benefit downstream tasks.

Inferring and evaluating such states, however, exposes two limitations of existing coding/tool agents: (1) they lack geometric priors, yielding imprecise scenes, and (2) they rebuild the state or tool chain for every query, even though questions about a video share the same scene, which wastes computation and risks inconsistent answers.

To overcome both, we propose

Video Reasoning and Generation via Code States (VideoCoS), which grounds reconstruction in perception priors and decouples scene construction from downstream execution via a reusable Blender program (Fig. 1).

First, we extract diverse perception cues (such as depth, camera poses, and object tracks) with off-the-shelf perception models [Chen et al., 2026b, Lin et al., 2025, Qwen Team, 2026, Carion et al., 2026], and then a codification agent iteratively writes and refines a Blender program using this evidence. This produces a persistent, executable world representation that is shared and reused across downstream queries and edits.

Second, a reasoning agent loads this saved program and operates solely on this representation without accessing raw frames or renders, which amortizes one reconstruction across tasks while isolating performance to the state itself.

As shown on the right of Fig. 1, our experiments across all seven task families yield three findings:

(1) Executable states help with explicit geometric operations.

Putting objects and cameras in one 3D space boosts imagined-viewpoint reasoning by up to 21.9 points, keeps novel views consistent across 128^{\circ} camera rotations where video diffusion models break down, and gives direct control over rigid object placement and motion.

(2) They fall short on compositional queries and physical realism.

Appearance order (which object appeared first) degrades as errors compound in estimated camera paths and object locations, and rendered videos lack physical realism for human hands, non-rigid phenomena like fluids, and photorealistic appearance.

(3) Effective reasoning requires task-relevant accuracy, not perfect scene reconstruction.

Our executable state outperforms raw perception input, and the gain tracks the accuracy of the queried attributes, not visual similarity to the video. Geometry and direction questions tolerate an imperfect state, while count and order questions are more sensitive to errors.

Together, these findings motivate hybrid world models that use executable code for persistent 3D structure and planning, and neural models for photorealistic and non-rigid synthesis.

•

A unified

formulation of state-centric video reasoning and generation as programmatic state reads and writes across seven public task families.

•

VideoCoS, a decoupled

agentic framework that codifies video into a simulatable Blender scene and executes downstream reads and writes without accessing raw frames.

•

A diagnostic study showing where executable world states help and where they fall short, providing empirical design principles for hybrid code–neural world models.

### S4 · 2.1 Implicit World State in Video Models

[原文定位](https://arxiv.org/html/2611.35375v1#S2.SS1)

Video-language models have improved at spatial and temporal reasoning through reinforcement learning and explicit perception mechanisms [Li et al., 2025, Yan et al., 2025, Zhang et al., 2025, Meng et al., 2025, Zeng et al., 2026, Wang et al., 2025, Chen et al., 2025b, Cheng et al., 2026, Lee et al., 2026], with benchmarks such as VSI-Bench [Yang et al., 2025, Brown et al., 2025] testing whether they recover counts, distances, and directions from room videos.

Diffusion models are increasingly used to reason by generating frames [Wang et al., 2026c, Yu et al., 2026, Yu et al., 2025b, Tong et al., 2025, Cai et al., 2025, Han et al., 2026, Wiedemer et al., 2025, He et al., 2025, Li et al., 2026d], an ability that recent work analyzes and improves through diffusion dynamics, reward modeling, and inference-time search [Wang et al., 2026d, Newman et al., 2026, Liu et al., 2026].

Both families hold the scene implicitly in latents, whereas we write the world state out as code and use it for both question answering and video generation.

### S5 · 2.2 Programs and Tools for Visual Reasoning

[原文定位](https://arxiv.org/html/2611.35375v1#S2.SS2)

Visual programming methods generate code that decomposes a query into calls to vision models and tools [Gupta and Kembhavi, 2023, Surís et al., 2023, Hu et al., 2024], and have been extended to temporal grounding and reasoning over long videos [Choudhury et al., 2023, Li et al., 2026a].

Recent agents target 3D spatial reasoning with tools that reconstruct the scene and compute over it [Chen et al., 2026d, Luo et al., 2026], and SpatialClaw [Cho et al., 2026] further keeps a persistent Python environment across reasoning steps. In these methods the program describes how to answer one question, whereas in VideoCoS it describes the scene itself.

### S6 · 2.3 Scenes as Code

[原文定位](https://arxiv.org/html/2611.35375v1#S2.SS3)

Code also serves as an intermediate representation for generation, where programs give controllable plans for image synthesis [Li et al., 2026b, Ye et al., 2026] and executable 3D scenes act as a proxy for video generation [Li et al., 2026c, Chen et al., 2026c, Wang et al., 2026b, Chen et al., 2026a], and for reconstruction, where inverse-graphics methods recover editable programs for articulated objects [Zhao et al., 2025, Wang et al., 2026a] and interactive environments for reasoning [Huang et al., 2026, Yin et al., 2026, Cao et al., 2026].

Closest to our codification agent, BVB [Tang et al., 2026b], Video2World [Tang et al., 2026a], 3DCodeVerse [Gao et al., 2026], and 4DCodeBench [Shen et al., 2026] evaluate agents that reconstruct dynamic videos as executable graphics programs.

These works measure how faithfully code reproduces a scene, while we ask what the codified scene is good for, namely which downstream tasks it serves better than raw video and how its errors carry into reasoning and generation.

Figure 3: Overview of VideoCoS. The codification agent turns perception evidence into an executable scene program, which gives the estimated state \hat{s}_{t}=(\hat{\mathcal{E}},\ \hat{g}_{t},\ \hat{c}_{t}) (red in the middle), through a loop of building, checking, and rendering. The reasoning agent then reads this scene to answer questions, or edits and simulates it to generate videos. It only receives text feedback from tools and never sees the frames.

### S7 · 3 VideoCoS : Executable World States for Video Reasoning and Generation

[原文定位](https://arxiv.org/html/2611.35375v1#S3)

To examine when and how an explicit world state benefits video reasoning and generation, we first formalize the state behind a video as persistent attributes like entities, 3D geometry, and camera motion, instantiated as an executable scene program (Sec. 3.1).11

1

Our state mainly covers rigid objects and scene structure and puts less emphasis on humans and non-rigid objects, which are hard to recover as simulatable code.

We then cast video reasoning and generation as programmatic read and write operations over this state across seven task families (Sec. 3.2).

Finally, we describe how VideoCoS constructs this state from raw video and operates on it (Sec. 3.3).

### S8 · 3.1 Executable World State Representation

[原文定位](https://arxiv.org/html/2611.35375v1#S3.SS1)

Every frame I_{t} of a video is a 2D observation rendered from an underlying scene state at a specific viewpoint (e.g., the room walkthrough in Fig. 2 top).

We decompose the world state at frame t into three components, s_{t}=(\mathcal{E},\ g_{t},\ c_{t}) , which together suffice to re-render the video via V=\mathcal{R}(s_{1:T}) :

•

Entities ( \mathcal{E} ): The discrete set of objects and structural elements (e.g., sofas, tables, cups, walls), each with a persistent identity and time-invariant attributes (semantic category, 3D mesh, surface appearance, and basic rigid-body properties). \mathcal{E} is therefore not indexed by t .

•

Geometry ( g_{t} ): The 3D position, orientation, and metric scale of every entity at t in a shared world coordinate system, with g_{1:T} capturing motion and articulation (e.g., the moving cup or cart in Fig. 2 bottom-right).

•

Camera ( c_{t} ): The camera pose and intrinsics at t , with c_{1:T} recording its trajectory (red path in Fig. 2 top).

Rather than a static annotation, this state is executable.

It is realized as a Python program P (scene.py) whose execution instantiates a live Blender scene (scene.blend in Figs. 1 and 3) at any frame t , where g_{t} and c_{t} jointly determine object visibility and occlusion during rendering.

This representation provides three properties that the latent states of VLMs and video diffusion models do not expose:

1.

Persistence: Entities keep their identities and coordinates across occlusions and viewpoint changes (e.g., all six cups in Fig. 2), so every query sees one consistent scene.

2.

Factorization: Identity ( \mathcal{E} ), layout and motion ( g_{t} ), and viewpoint ( c_{t} ) are decoupled, so one component can be edited, such as orbiting the camera or moving a cup, while the rest stay fixed.

3.

Executability: As runnable code (query.py and generate.py in Fig. 1 left), the state supports deterministic geometric queries, rigid-body simulation, and counterfactual rendering via \mathcal{R}(\cdot) .

Since the true state is unobserved, we infer P from the video V (Sec. 3.3), and executing it yields the estimated state.

### S9 · 3.2 Reading and Writing World States

[原文定位](https://arxiv.org/html/2611.35375v1#S3.SS2)

Table 1: Seven state-centric tasks.

The State Operation lists the components of

s_{t}=(\mathcal{E},g_{t},c_{t}) that each task queries or modifies.

Task Family

State Operation

Task Details

Data Source

n

Read

Entity Querying (EQ)

\mathcal{E}

count distinct objects across frames

VSI-Bench-Debiased [Yang et al., 2025, Brown et al., 2025]

251

Geometric Querying (GQ)

g_{t}

object/room size and absolute/relative distance

1,297

Viewpoint Querying (VQ)

g_{t} in a query-defined reference frame

relative direction and route planning

496

History Querying (HQ)

\mathcal{E},g_{1:T},c_{1:T}

order in which objects first become visible

318

Write

Novel-View Synthesis (NVS)

c_{1:T}\rightarrow c^{\prime}_{1:T}

observed video \rightarrow novel-view video

Kubric-4D [Van Hoorick et al., 2024, Greff et al., 2022]

300

Goal-Conditioned Planning (GCP)

g_{1}\rightarrow g^{\prime}_{1:T^{\prime}}

observed frame + goal \rightarrow video

Ego2Act [Irawan et al., 2026]

110

Future Prediction (FP)

g_{1:T}\rightarrow g^{\prime}_{T+1:T^{\prime}}

observed video \rightarrow future video

Physics-IQ [Motamed et al., 2026]

66

To locate where an executable state helps and where it falls short, we organize existing benchmarks into seven task families, each probing specific components of s_{1:T} through either a read or a write (Fig. 2 bottom and Tab. 1).

State Reading (Video Reasoning).

A read operation \mathcal{O}_{\mathrm{read}}(s_{1:T},q)\rightarrow y runs a programmatic query q over the state and returns an answer y (Fig. 2, green).

Entity Querying (EQ) counts distinct instances in \mathcal{E} , such as the six cups seen across a room walkthrough.

Geometric Querying (GQ) measures metric sizes and distances from g_{t} .

Viewpoint Querying (VQ) re-expresses g_{t} in an observer-relative frame to infer directions and routes, such as whether the white stool is left or right of the sofa from the TV’s view.

History Querying (HQ) combines \mathcal{E} , g_{1:T} , and c_{1:T} to recover the order in which objects first become visible.

State Writing (Video Generation).

A write operation \mathcal{O}_{\mathrm{write}}(s_{1:T},u)\rightarrow s^{\prime}_{1:T^{\prime}} edits or extrapolates the targeted components given conditioning u , holds the others invariant, and renders V^{\prime}=\mathcal{R}(s^{\prime}_{1:T^{\prime}}) (Fig. 2, yellow).

Novel-View Synthesis (NVS) overwrites only the camera trajectory ( c_{1:T}\rightarrow c^{\prime}_{1:T} ), as in orbiting around the cart.

Goal-Conditioned Planning (GCP) synthesizes a collision-free, goal-reaching object trajectory from the first frame ( g_{1}\rightarrow g^{\prime}_{1:T^{\prime}} ) under a fixed camera, as in moving the black cup to a marked target point.

Future Prediction (FP) extrapolates the observed motion via simulation ( g_{1:T}\rightarrow g^{\prime}_{T+1:T^{\prime}} ).

### S10 · 3.3 Constructing and Operating on Executable World States

[原文定位](https://arxiv.org/html/2611.35375v1#S3.SS3)

Existing benchmarks provide no ground-truth scene programs, so studying reads and writes first requires reconstructing P from raw video.

Existing code-based reconstruction Tang et al. [2026b] is often geometrically inaccurate, which makes it hard to tell whether a downstream failure comes from the representation or from a poor reconstruction.

VideoCoS therefore uses two decoupled agents (Fig. 3).

A codification agent builds P once per video with perception evidence, and a reasoning agent then performs all reads and writes on P .

Codifying Video into an Executable State.

Prior work [Tang et al., 2026b] relies on the coding agent alone to infer 3D structure from visual appearance, which frequently leads to inaccurate room dimensions, object scales, positions, and geometries (see Fig. 9).

To ground the reconstruction in metric measurements, we first run off-the-shelf perception models Lin et al. [2025], Carion et al. [2026], Chen et al. [2026b] to extract read-only reference evidence (top-left of Fig. 3), including camera poses, depth maps, a canonical 3D world frame, 2D segmentation masks, and 3D meshes.

Conditioned on the video and this evidence (top-right of Fig. 3), the agent writes an initial program and refines it in a live Blender environment with a build–check–fix loop:

1.

Build & Render: The agent executes P and renders frames corresponding to the input video.

2.

Check: Diagnostics and visual comparisons against the real frames flag invalid syntax, inter-object collisions, implausible trajectories, and missing or floating entities.

3.

Fix: The agent edits P to resolve the flagged errors and repeats the cycle until all checks pass or the time and iteration budget is exhausted.

Passing these checks does not guarantee an accurate reconstruction, so we evaluate state accuracy separately in Fig. 7.

Operating on the Executable State.

Once codification finishes, P is loaded into a separate, persistent Blender process (middle of Fig. 3).

Given a task instruction, the reasoning agent iteratively invokes programmatic tools and updates its plan based on their text outputs.

It never accesses the raw video, so all downstream actions depend on \hat{s}_{1:T} .

For reads, the agent calls read-only inspection tools and composes their outputs into a text answer:

•

scene_inventory and inspect_entity return object identities and 3D bounding geometry;

•

measure_pair returns metric distances between specified object pairs;

•

viewpoint_relation projects coordinates into an observer-centric frame defined by a reference object;

•

camera_history logs the camera trajectory alongside the frame at which each object first becomes visible.

For writes, the agent edits the scene by executing Python scripts via run_python, supported by helper functions for poses, keyframes, articulated joints, cameras, and pre-defined physical rules.

Each execution returns a text diff summarizing the modified entities and their updated trajectories.

To preserve factorization, each task specifies which state components may be edited.

For NVS, only the camera is changed to match the target poses \hat{c}^{\prime}_{1:T} ; all non-camera scene components, including object geometry and trajectories, remain fixed.

For GCP and FP, the camera and the observed geometry ( \hat{g}_{1} or \hat{g}_{1:T} ) must remain fixed.

The accepted state is then rendered into the output video V^{\prime} . More details are in Appendix Sec. A.

### S11 · 4 Experiments

[原文定位](https://arxiv.org/html/2611.35375v1#S4)

After the setup (Sec. 4.1), we ask where executable world states help (Sec. 4.2), where they fall short (Sec. 4.3), what makes them useful for reasoning (Sec. 4.4), and how reuse affects their API cost (Sec. 4.5).

More details and results are in the Appendix Secs. B, C and D.

### S12 · 4.1 Setup

[原文定位](https://arxiv.org/html/2611.35375v1#S4.SS1)

Benchmarks and evaluation.

We evaluate the seven task families of Tab. 1.

Read tasks use VSI-Bench-Debiased [Yang et al., 2025, Brown et al., 2025] with its official scoring, regrouping its eight question types into our four read tasks.

Each write task has a video-level and a state-level metric.

NVS uses Kubric-4D [Van Hoorick et al., 2024, Greff et al., 2022] with PSNR and the mask IoU (mIoU) of SAM 3 object tracks against the ground truth.

GCP uses Ego2Act [Irawan et al., 2026], whose MLLM judge gives a physical score (P) and a task score (T).

FP uses Physics-IQ [Motamed et al., 2026] with its official score and the average displacement error (ADE) of SAM 3 object tracks.

To analyze codified scenes, we measure visual similarity with BVB’s [Tang et al., 2026b] Dual VQA (DV) and Latent Similarity (LS), and state accuracy against benchmark annotations of object counts, sizes, distances, and room area.

Baselines and implementation details.

Codification uses Codex CLI with GPT-6.1 Terra [OpenAI, 2026b].

The reasoning agents are Gemini 3.8 Flash [Google DeepMind, 2026], GPT-5.6 Luna [OpenAI, 2026a], and Qwen3.8-27B [Qwen Team, 2026], and they never see the raw video.

Write tasks always use Gemini 3.8 Flash and are compared with diffusion-based video generators.

For GCP and FP, a hybrid variant uses Blender video as a reference and re-renders with MiniMax-H3 [MiniMax, 2026].

### S13 · 4.2 Where Do Executable World States Help?

[原文定位](https://arxiv.org/html/2611.35375v1#S4.SS2)

Table 2:

State querying results on VSI-Bench-Debiased.

Results are grouped into four tasks.

Green/red indicate improvements/declines relative

to the video baseline. Best in bold, second-best underlined. Full table in Appendix Sec. C.1.

Reasoner

State

Entity

Geom.

View.

Hist.

Avg.

Qwen3.8-27B

Video

51.7

56.1

59.0

74.5

58.6

+ VideoCoS

Code (BVB)

58.1

52.1

64.1

64.4

57.4

+ VideoCoS

Code (Ours)

54.1

56.1

60.2

62.0

57.6

GPT-5.6 Luna

Video

49.4

50.3

40.6

68.6

50.0

+ VideoCoS

Code (BVB)

59.0

53.9

68.9

63.8

59.5

+ VideoCoS

Code (Ours)

54.0

58.1

62.5

64.5

59.6

Gemini 3.8 Flash

Video

59.6

60.2

63.2

77.7

63.1

+ VideoCoS

Code (BVB)

58.5

56.0

79.3

69.2

63.8

+ VideoCoS

Code (Ours)

53.7

61.1

80.7

64.5

65.5

Table 3:

Novel-View Synthesis results on Kubric-4D.

The full table is included in the Appendix Sec. D.1.

Method

Low ( 42^{\circ} )

Medium ( 97^{\circ} )

High ( 128^{\circ} )

PSNR \uparrow

mIoU \uparrow

PSNR \uparrow

mIoU \uparrow

PSNR \uparrow

mIoU \uparrow

Ground truth

–

0.604

–

0.619

–

0.618

Diffusion-based novel-view synthesis

TrajectoryCrafter Yu et al. [2025a]

10.88

0.020

10.45

0.004

10.19

0.004

ReCamMaster Bai et al. [2025]

11.68

0.016

10.47

0.003

9.34

0.001

CogNVS Chen et al. [2025a]

11.49

0.008

11.04

0.001

10.69

0.001

VideoCoS camera edit in executable state, rendered by

Blender

12.87

0.254

12.98

0.230

12.67

0.224

Figure 4: Qualitative comparison on NVS. VideoCoS renders more state-consistent novel views and matches the GT view better than the strong diffusion baseline. More in Appendix Sec. D.1.

They help under viewpoint changes, in both reading and writing.

On reads (Tab. 2), viewpoint accuracy (View.) improves for all three reasoners, by +21.9 and +17.5 points for GPT and Gemini.

A video reasoner must infer the imagined viewpoint or route implicitly, whereas the executable scene keeps objects and observers in one 3D coordinate system, where a viewpoint change is a simple transform.

Writes show the same benefit.

In NVS (Tab. 3), a camera write changes only \hat{c} and re-renders the same scene.

VideoCoS leads on both metrics at all camera shifts, and its object mIoU stays at 0.224–0.254 from 42^{\circ} to 128^{\circ} while diffusion baselines produce distorted views (Fig. 4).

Table 4:

Goal-Conditioned Planning results on Ego2Act.

Tasks are split by the median time humans take to complete them into Short ( \leq 15 s) and Long ( >15 s).

T and P are task completion and physical plausibility, and Final averages the per-video \sqrt{TP} .

Green/red: gains/declines of the hybrid over MiniMax-H3 alone.

Method

Short

Long

Total

T

P

T

P

T

P

Final

Video generators (plan and render jointly)

Seedance-2.0

87.8

92.2

74.0

87.8

77.3

88.9

81.5

Kling-v3-Pro

62.4

88.6

57.6

87.7

58.8

87.9

69.5

Grok-1.5

71.0

81.2

61.1

87.5

63.4

86.0

71.5

Wan-2.7

72.3

85.0

61.6

83.3

64.1

83.7

70.6

Cosmos-3

19.6

52.0

13.1

63.1

14.6

60.2

19.2

MiniMax-H3

63.4

79.6

51.5

79.1

54.3

79.2

62.7

VideoCoS plan in executable state, rendered by

Blender

81.3

53.5

64.2

48.9

68.2

50.0

52.5

Blender+MiniMax-H3

78.3

67.5

58.8

70.0

63.5

69.4

60.1

Figure 5: Qualitative comparison on GCP. Video diffusion models often handle the objects in the wrong order or hallucinate new ones. VideoCoS plans the correct object movements, and rendering its plan with H3 makes the video more realistic and closer in appearance to the initial frame. More in Appendix Sec. D.2.

They help control and plan rigid object motion.

On GCP (Tab. 4), VideoCoS rendered in Blender has the second-highest task score after the state-of-the-art Seedance-2.0 on both short and long tasks (81.3 and 64.2, Fig. 5).

On FP (Tab. 5), its rigid trajectory error is 11.1, close to Cosmos3-Super and Cosmos3-Nano (10.3 and 10.5) and well below MiniMax-H3 (16.9, Fig. 6).

These plans also help a diffusion model.

Re-rendering the Blender plan with full MiniMax-H3 raises its GCP task score from 54.3 to 63.5 and its Physics-IQ score from 38.6 to 51.9.

### S14 · 4.3 Where Do They Fall Short?

[原文定位](https://arxiv.org/html/2611.35375v1#S4.SS3)

Table 5:

Future Prediction results on Physics-IQ.

Rigid covers rolling, falling, colliding, and magnet-driven motion.

Non-rigid covers deformation, fracture, and liquids.

Others (lighting and mirror effects, and combustion) count only toward All.

Green/red mark gains/declines of the hybrid over MiniMax-H3 alone.

Method

Physics-IQ \uparrow

ADE \downarrow

All

Rigid

Non-rigid

Rigid

Non-rigid

Video generators (plan and render jointly)

Cosmos3-Super

59.3

56.8

64.2

10.3

5.4

Cosmos3-Nano

56.3

53.5

61.1

10.5

5.5

Physical Registry

48.8

46.4

49.8

11.9

5.3

MiniMax-H3

38.6

39.8

38.9

16.9

7.7

VideoCoS plan in executable state, rendered by

Blender

37.5

45.1

31.1

11.1

9.9

Blender+MiniMax-H3

51.9

57.8

48.5

11.6

8.0

Figure 6:

Qualitative comparison on FP.

VideoCoS predicts object motions closer to the GT future video, while diffusion baselines can generate implausible motions and collisions.

Additional examples are provided in the Appendix Sec. D.3.

Figure 7: Analysis of reads from executable states. Top left: Appearance-order accuracy for sub-orders of k objects within each Gemini answer. Bottom left: Gemini accuracy with video, raw perception outputs, or executable states. Middle: Spearman correlations between scene metrics and QA accuracy across the three reconstructions of each room; boxed cells pair state attributes with the corresponding questions. Right: Code and video accuracy within groups defined by naturally occurring reconstruction errors. These groups contain different questions and are not controlled perturbations of the same inputs.

They fall short when answers combine several state estimates.

History accuracy (Hist. in Tab. 2) drops for every reasoner.

An appearance-order answer combines four first-appearance estimates, one per object, each computed from the estimated objects and camera path.

We score the sub-orders of k objects inside each Gemini answer (Fig. 7, top left).

As k grows, code accuracy falls more steeply than video accuracy (20.1 vs. 13.5 points from k{=}2 to k{=}4 ).

The gap to video input therefore widens from -6.6 points at k{=}2 to -13.2 at k{=}4 , while the code error stays 1.6 – 1.75\times the video error.

The more objects an answer must order, the further code input falls behind video input.

Figure 8: API cost with state reuse. Lines project cumulative API cost from average build and query costs measured over three scenes and 90 questions. The shaded region marks 18–48 queries per scene. More details in Appendix Sec. E.2.

They fall short on physical and visual realism.

On GCP (Tab. 4), VideoCoS has the lowest physical score (50.0), since hands are not captured in the state and objects move on their own (Fig. 5).

On FP (Tab. 5), its Physics-IQ score (37.5) trails Cosmos3-Super (59.3) and its non-rigid trajectory error is the highest (9.9 vs. 5.3–8.0), since rigid-body simulation cannot capture fluid or electromagnetism.

Diffusion does not close this gap, as conditioning full H3 on the Blender plan lowers its GCP physical score from 79.2 to 69.4.

This trade-off between control and realism motivates hybrid world models with targeted neural conditioning.

Figure 9: Top: Scene reconstructions from different codification methods/agents. Bottom: Input video frames and corresponding rendered frames. VideoCoS more accurately reproduces camera poses, visual details, and object states. More in Appendix Sec. E.1.

### S15 · 4.4 What Makes an Executable State Useful?

[原文定位](https://arxiv.org/html/2611.35375v1#S4.SS4)

Use executable states rather than raw perception.

As shown in the bottom left of Fig. 7, the same perception as raw JSON gives Gemini 56.3, below video (63.1). Per-frame depth, poses, and masks are fragments. They cannot be fused by simple reading, while our method uses tools to organize and look up this evidence, outperforming the video input.

Task-relevant accuracy tracks reasoning performance.

Across the three codified scenes of each room (Fig. 9), QA accuracy tracks the accuracy of the queried attribute ( \rho of 0.26–0.56; Fig. 7, middle) but not visual similarity ( +0.07 for LS and -0.03 for DV).

Our scenes beat BVB’s on both (57.9 vs. 52.2 and 73.9 vs. 71.7; see Appendix Sec. E.1).

State error tolerance varies across tasks.

As no reconstructed scene is exact, we check how wrong it can be before video is the better input (Fig. 7, right).

For sizes and distances, code input beats video input by 28.8 points when the scene error is below 10% and by 11.3 points at 10–25% error, and loses beyond that.

For relative direction, it wins until the direction is off by more than 90∘.

For counts and orders, it wins only when the scene is exactly right.

One miscounted object puts it 8.1 points behind video, and one swapped pair 21.8.

A rough direction still picks the right side (left or right), and a close size or distance still earns partial credit, but one object off is a large error for a small count, and one swapped pair makes the whole order wrong.

### S16 · 4.5 Cost Analysis of State Reuse

[原文定位](https://arxiv.org/html/2611.35375v1#S4.SS5)

Building one scene costs $1.52 in API usage, after which each query costs $0.033, compared with $0.180 for SpatialClaw [Cho et al., 2026].

Using these measured average costs, our cumulative API cost, including the one-time build, becomes lower than SpatialClaw’s from the 11th query to the same scene (Fig. 8).

For 18–48 queries per scene, the projected cost is 36–65% of SpatialClaw’s; accuracies on the cost-comparison questions are 65.3 and 66.4, respectively.

Direct video inference remains cheaper at $0.011 per query.

The same state also supports edits and re-rendering, although this cost comparison measures read queries only.

### S17 · 5 Conclusion

[原文定位](https://arxiv.org/html/2611.35375v1#S5)

We studied when executable world states help video reasoning and generation with VideoCoS, which codifies a video into a Blender program that an agent reads or writes.

Such states help with geometric operations like viewpoint changes and rigid object control, but fall short when answers combine noisy estimates or depend on unmodeled physics and appearance.

Their reasoning utility tracks task-relevant state accuracy, with error tolerance varying across tasks. Reusing a state across queries can amortize its API construction cost.

We hope this motivates hybrid world models pairing executable states with neural synthesis.

### S18 · 6 Acknowledgments

[原文定位](https://arxiv.org/html/2611.35375v1#S6)

This work was supported by the National Science Foundation under awards DRL-2112635 and DRL-2625599, ARO Award W911NF2110220, ONR Grant N00014-23-1-2356, and a Google Faculty Award. The views contained in this article are those of the authors and not of the funding agency.

### S19 · References

[原文定位](https://arxiv.org/html/2611.35375v1#bib)

Bai et al. (2025)

J. Bai, M. Xia, X. Fu, X. Wang, L. Mu, J. Cao, Z. Liu, H. Hu, X. Bai, P. Wan, et al.

ReCamMaster: camera-controlled generative rendering from a single video.

In 2025 IEEE/CVF International Conference on Computer Vision (ICCV),

pp. 14834–14844.

Cited by: §B.4,

Table 11,

Table 3.

Brown et al. (2025)

E. Brown, J. Yang, S. Yang, R. Fergus, and S. Xie

Benchmark designers should “train on the test set” to expose exploitable non-visual shortcuts.

arXiv preprint arXiv:2511.04655.

Cited by: §B.1,

§2.1,

Table 1,

§4.1.

Cai et al. (2025)

Z. Cai, H. Qiu, T. Ma, H. Zhao, G. Zhou, K. Huang, P. Kordjamshidi, M. Zhang, W. Xiao, J. Gu, et al.

Mmgr: multi-modal generative reasoning.

arXiv preprint arXiv:2512.14691.

Cited by: §1,

§2.1.

Cao et al. (2026)

C. Cao, Z. Zhou, S. Duan, B. Han, and H. Li

Spatial harness: grounding spatial reasoning in executable world states with physics engines.

arXiv preprint arXiv:2611.11344.

Cited by: §2.3.

Carion et al. (2026)

N. Carion, L. Gustafson, Y. Hu, S. Debnath, R. Hu, D. Suris Coll-Vinent, C. Ryali, K. V. Alwala, H. Khedr, A. Huang, et al.

SAM 3: segment anything with concepts.

In International conference on learning representations,

Vol. 2026.

Cited by: §A.1,

§1,

§3.3.

Chen et al. (2026a)

H. H. Chen, R. Peng, L. Qiu, K. Qiu, C. Xu, and Z. Dong

PhysOPSD: code as privilege for physically plausible video generation.

arXiv preprint arXiv:2611.12411.

Cited by: §2.3.

Chen et al. (2025a)

K. Chen, T. Khurana, and D. Ramanan

Reconstruct, inpaint, test-time finetune: dynamic novel-view synthesis from monocular videos.

Advances in Neural Information Processing Systems.

Cited by: §B.4,

Table 11,

Table 3.

Chen et al. (2026b)

X. Chen, F. Chu, P. Gleize, K. J. Liang, A. Sax, H. Tang, W. Wang, M. Guo, T. Hardin, X. Li, et al.

SAM 3D: 3Dfy anything in images.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,

pp. 7220–7232.

Cited by: §A.1,

§1,

§3.3.

Chen et al. (2026c)

Y. Chen, G. Lin, and C. Zhang

Code world model: coding agent as world brain.

arXiv preprint arXiv:2608.25927.

Cited by: §2.3.

Chen et al. (2025b)

Y. Chen, W. Huang, B. Shi, Q. Hu, H. Ye, L. Zhu, Z. Liu, P. Molchanov, J. Kautz, X. Qi, et al.

Scaling RL to long videos.

Advances in Neural Information Processing Systems.

Cited by: §2.1.

Chen et al. (2026d)

Z. Chen, M. Zhang, X. Yu, X. Luo, M. Sun, Z. Pan, X. An, Y. Feng, P. Pei, X. Cai, et al.

Think with 3D: geometric imagination grounded spatial reasoning from limited views.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,

pp. 2613–2624.

Cited by: §2.2.

Cheng et al. (2026)

Z. Cheng, D. Li, J. Hu, Y. Zang, Z. Liu, S. Gong, and W. Li

Graphthinker: reinforcing video reasoning with event graph thinking.

arXiv e-prints, pp. arXiv–2602.

Cited by: §2.1.

Cho et al. (2026)

S. Cho, R. Hachiuma, A. Badki, H. Su, B. Lee, C. H. Song, S. Liu, S. Radhakrishnan, S. Kim, Y. F. Wang, et al.

SpatialClaw: rethinking action interface for agentic spatial reasoning.

arXiv preprint arXiv:2606.13673.

Cited by: §C.1,

Table 10,

Table 11,

Table 15,

§2.2,

§4.5.

Choudhury et al. (2023)

R. Choudhury, K. Niinuma, K. M. Kitani, and L. A. Jeni

Zero-shot video question answering with procedural programs.

arXiv preprint arXiv:2312.00937.

Cited by: §2.2.

Gao et al. (2026)

Y. Gao, Z. Zeng, J. Huang, Y. Li, H. Xiong, W. Qin, X. Yu, Y. Yao, J. Zhang, K. Lin, et al.

3DCodeVerse: exploring 3D worlds as code.

arXiv preprint arXiv:2610.22341.

Cited by: §1,

§2.3.

Google DeepMind (2026)

Google DeepMind

Gemini 3.8 Flash model card.

Note: Accessed: 2026-11-14

External Links: Link

Cited by: §B.4,

§4.1.

Greff et al. (2022)

K. Greff, F. Belletti, L. Beyer, C. Doersch, Y. Du, D. Duckworth, D. J. Fleet, D. Gnanapragasam, F. Golemo, C. Herrmann, T. Kipf, A. Kundu, D. Lagun, et al.

Kubric: a scalable dataset generator.

In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR),

Cited by: Table 1,

§4.1.

Gupta and Kembhavi (2023)

T. Gupta and A. Kembhavi

Visual programming: compositional visual reasoning without training.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,

External Links: Link

Cited by: §2.2.

Han et al. (2026)

Q. Han, K. Hu, L. Qiu, C. Wu, and K. He

VISTA: a visual harness for reasoning in an interactive world.

Note: https://vista-research.github.io/

External Links: Link

Cited by: §2.1.

He et al. (2025)

Z. He, X. Qu, Y. Li, T. Zhu, S. Huang, and Y. Cheng

DiffThinker: towards generative multimodal reasoning with diffusion models.

arXiv preprint arXiv:2512.24165.

Cited by: §1,

§2.1.

Hu et al. (2024)

Y. Hu, O. Stretcu, C. Lu, K. Viswanathan, K. Hata, E. Luo, R. Krishna, and A. Fuxman

Visual program distillation: distilling tools and programmatic reasoning into vision-language models.

In 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 9590–9601.

Cited by: §2.2.

Huang et al. (2026)

Z. Huang, Y. Li, J. Chiu, X. Lyu, M. Zhou, Y. Yao, J. Lasenby, and S. Wu

LiteReality-Agent: an agentic system for interactable 3D indoor scene reconstruction.

arXiv preprint arXiv:2610.01863.

Cited by: §2.3.

Irawan et al. (2026)

P. A. Irawan, I. M. R. Parlambang, R. Maulana, Q. Cui, E. H. Fuadi, Z. M. Zuhri, N. R. Absar, A. Elshabrawy, W. A. Mulyawan, S. Yu, et al.

Ego2Act: evaluating goal-directed manipulation in egocentric video generation.

arXiv preprint arXiv:2610.01092.

Cited by: §B.2,

Table 1,

§4.1.

Lee et al. (2026)

D. Lee, S. Yu, Y. Zhang, and M. Bansal

VisionCoach: reinforcing grounded video reasoning via visual-perception prompting.

arXiv preprint arXiv:2603.14659.

Cited by: §1,

§2.1.

Li et al. (2026a)

C. Li, F. Han, Y. Wang, R. Li, S. Dong, H. Hou, H. Li, Q. Chen, F. Tao, J. Tong, et al.

VideoPro: adaptive program reasoning for long video understanding.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 7497–7513.

Cited by: §2.2.

Li et al. (2026b)

H. Li, C. Qing, H. Zhang, D. Jiang, Y. Zou, H. Peng, D. Li, Y. Dai, Z. Lin, J. Tian, et al.

CoCo: code as CoT for text-to-image preview and rare concept generation.

In European Conference on Computer Vision,

pp. 57–75.

Cited by: §2.3.

Li et al. (2026c)

H. Li, T. Ren, X. Ma, C. Qing, Z. Fang, S. He, Z. Guo, H. Wu, J. Tian, Y. Zou, et al.

VideoCoCo: code-as-CoT for physically-consistent video generation via an agentic dual-engine system.

arXiv preprint arXiv:2607.27380.

Cited by: §2.3.

Li et al. (2025)

X. Li, Z. Yan, D. Meng, L. Dong, X. Zeng, Y. He, Y. Wang, Y. Qiao, Y. Wang, and L. Wang

VideoChat-R1: enhancing spatio-temporal perception via reinforcement fine-tuning.

arXiv preprint arXiv:2504.06958.

Cited by: §2.1.

Li et al. (2026d)

Y. Li, Y. Gu, Y. Min, Z. Liu, Y. Du, K. Zhou, M. Yang, W. X. Zhao, and M. Qiu

Beyond the last frame: process-aware evaluation for generative video reasoning.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 20393–20409.

Cited by: §2.1.

Lin et al. (2025)

H. Lin, S. Chen, J. Liew, D. Y. Chen, Z. Li, G. Shi, J. Feng, and B. Kang

Depth Anything 3: recovering the visual space from any views.

arXiv preprint arXiv:2511.10647.

Cited by: §A.1,

§1,

§3.3.

Liu et al. (2026)

M. Liu, Y. Zhang, S. Liu, L. Wang, and W. Zhang

Wan-R1: verifiable-reinforcement learning for video reasoning.

arXiv preprint arXiv:2603.27866.

Cited by: §2.1.

Luo et al. (2026)

Z. Luo, C. Zhang, S. Yong, C. Dai, Q. Wang, H. Ran, G. Shi, K. Sycara, and Y. Xie

pySpatial: generating 3D visual programs for zero-shot spatial reasoning.

arXiv preprint arXiv:2603.00905.

Cited by: §2.2.

Meng et al. (2025)

J. Meng, X. Li, H. Wang, Y. Tan, T. Zhang, L. Kong, Y. Tong, A. Wang, Z. Teng, Y. Wang, et al.

Open-o3 video: grounded video reasoning with explicit spatio-temporal evidence.

arXiv preprint arXiv:2510.20579.

Cited by: §2.1.

MiniMax (2026)

MiniMax

MiniMax H3: an open model breaking the boundaries between tasks and modalities.

Note: https://github.com/MiniMax-AI/MiniMax-H3Open-weight omni-modal audio-video generation model

Cited by: §A.5,

§4.1.

Motamed et al. (2026)

S. Motamed, L. Culp, K. Swersky, P. Jaini, and R. Geirhos

Do generative video models understand physical principles?.

In Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision (WACV),

Cited by: §B.2,

Table 1,

§4.1.

Newman et al. (2026)

K. Newman, T. Zhu, and O. Russakovsky

Video models reason early: exploiting plan commitment for maze solving.

arXiv preprint arXiv:2603.30043.

Cited by: §1,

§2.1.

OpenAI (2026a)

OpenAI

GPT-5.6 Luna.

Note: Accessed: 2026-11-14

External Links: Link

Cited by: §B.4,

§4.1.

OpenAI (2026b)

OpenAI

GPT-6.1 Terra model card.

Note: Accessed: 2026-11-14

External Links: Link

Cited by: §A.2,

§4.1.

Qwen Team (2026)

Qwen Team

Qwen3.8-27B model card.

Note: https://huggingface.co/Qwen

Cited by: §A.1,

§B.4,

§1,

§4.1.

Shen et al. (2026)

R. Shen, Ž. Kovačič, P. Kulits, X. Wang, Z. Li, J. B. Tenenbaum, A. Yuille, J. Chen, and J. Wu

4DCodeBench: benchmarking agents on inverse graphics of dynamic scenes.

arXiv preprint arXiv:2610.03715.

Cited by: §2.3.

Surís et al. (2023)

D. Surís, S. Menon, and C. Vondrick

ViperGPT: visual inference via Python execution for reasoning.

In Proceedings of the IEEE/CVF International Conference on Computer Vision,

External Links: Link

Cited by: §2.2.

Tang et al. (2026a)

J. Tang, Z. Zhang, J. Yang, Y. Yan, K. Zhou, L. Mao, R. Han, J. Cao, W. Xu, L. He, et al.

Video2World: benchmarking coding agents for interactive world modeling from embodied videos.

arXiv preprint arXiv:2610.04432.

Cited by: §1,

§2.3.

Tang et al. (2026b)

Y. Y. Tang, D. Shimada, J. Meng, J. Bi, P. Liu, Y. Wang, Y. Xiao, Z. Tan, Z. Zhang, C. Huang, S. Liang, Q. Shen, L. Song, A. Vosoughi, M. Feng, M. Filvantorkaman, and C. Xu

BVB: benchmarking agentic video understanding via programmatic reconstruction in Blender.

arXiv preprint arXiv:2609.15478.

External Links: 2609.15478,

Link

Cited by: §B.3,

§B.4,

§1,

§2.3,

§3.3,

§3.3,

§4.1.

Tong et al. (2025)

J. Tong, Y. Mou, H. Li, M. Li, Y. Yang, M. Zhang, Q. Chen, T. Liang, X. Hu, Y. Zheng, et al.

Thinking with video: video generation as a promising multimodal reasoning paradigm.

arXiv preprint arXiv:2511.04570.

Cited by: §1,

§2.1.

Van Hoorick et al. (2024)

B. Van Hoorick, R. Wu, E. Ozguroglu, K. Sargent, R. Liu, P. Tokmakov, A. Dave, C. Zheng, and C. Vondrick

Generative camera dolly: extreme monocular dynamic novel view synthesis.

In European Conference on Computer Vision,

pp. 313–331.

Cited by: §B.2,

Table 1,

§4.1.

Wang et al. (2026a)

B. Wang, X. Zhao, S. Yu, X. Li, S. Yong, C. Yang, T. Chen, R. Du, H. He, C. Zhao, et al.

3DCodeEdit: benchmarking instruction-guided 3D program editing.

arXiv preprint arXiv:2610.38231.

Cited by: §2.3.

Wang et al. (2026b)

H. Wang, Y. Cai, W. Chen, J. Chi, H. Sun, Q. Dai, Y. Hung, X. Guo, J. Ren, R. Yao, et al.

Code as worlds: agentic discovery of executable world representations for physical reasoning.

arXiv preprint arXiv:2608.27549.

Cited by: §2.3.

Wang et al. (2026c)

M. Wang, R. Wang, J. Lin, R. Ji, T. Wiedemer, Q. Gao, D. Luo, Y. Qian, L. Huang, Z. Hong, et al.

A very big video reasoning suite.

arXiv preprint arXiv:2602.20159.

External Links: 2602.20159,

Link

Cited by: §1,

§2.1.

Wang et al. (2026d)

R. Wang, Z. Cai, F. Pu, J. Xu, W. Yin, M. Wang, R. Ji, C. Gu, B. Li, Z. Huang, et al.

Demystifying video reasoning.

arXiv preprint arXiv:2603.16870.

Cited by: §1,

§2.1.

Wang et al. (2025)

Z. Wang, J. Yoon, S. Yu, M. M. Islam, G. Bertasius, and M. Bansal

Video-RTS: rethinking reinforcement learning and test-time scaling for efficient and enhanced video reasoning.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,

pp. 28114–28128.

Cited by: §2.1.

Wiedemer et al. (2025)

T. Wiedemer, Y. Li, P. Vicol, S. S. Gu, N. Matarese, K. Swersky, B. Kim, P. Jaini, and R. Geirhos

Video models are zero-shot learners and reasoners.

arXiv preprint arXiv:2509.20328.

Cited by: §2.1.

Yan et al. (2025)

Z. Yan, X. Li, Y. He, Z. Yue, X. Zeng, Y. Wang, Y. Qiao, L. Wang, and Y. Wang

VideoChat-R1.5: visual test-time scaling to reinforce multimodal reasoning by iterative perception.

arXiv preprint arXiv:2509.21100.

Cited by: §2.1.

Yang et al. (2025)

J. Yang, S. Yang, A. W. Gupta, R. Han, L. Fei-Fei, and S. Xie

Thinking in space: how multimodal large language models see, remember, and recall spaces.

In 2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 10632–10643.

Cited by: §B.1,

§1,

§2.1,

Table 1,

§4.1.

Ye et al. (2026)

J. Ye, J. He, Z. Huang, D. Jiang, X. Yang, R. Chen, and W. Li

GenClaw: code-driven agentic image generation.

arXiv preprint arXiv:2605.30248.

Cited by: §2.3.

Yin et al. (2026)

S. Yin, J. Ge, Z. Z. Wang, C. Wang, X. Li, M. J. Black, T. Darrell, A. Kanazawa, and H. Feng

Vision-as-inverse-graphics agent via interleaved multimodal reasoning.

In European Conference on Computer Vision,

pp. 557–575.

Cited by: §2.3.

Yu et al. (2025a)

M. Yu, W. Hu, J. Xing, and Y. Shan

TrajectoryCrafter: redirecting camera trajectory for monocular videos via diffusion models.

In 2025 IEEE/CVF International Conference on Computer Vision (ICCV),

pp. 100–111.

Cited by: §B.4,

Table 11,

Table 3.

Yu et al. (2025b)

S. Yu, D. Liu, Z. Ma, Y. Hong, Y. Zhou, H. Tan, J. Chai, and M. Bansal

VEGGIE: instructional editing and reasoning video concepts with grounded generation.

In 2025 IEEE/CVF International Conference on Computer Vision (ICCV),

pp. 15147–15158.

Cited by: §2.1.

Yu et al. (2026)

S. Yu, Y. Zhang, Z. Wang, J. Yoon, H. Yao, M. Ding, and M. Bansal

When and how much to imagine: adaptive test-time scaling with world models for visual spatial reasoning.

arXiv preprint arXiv:2602.08236.

Cited by: §2.1.

Zeng et al. (2026)

X. Zeng, Z. Zhang, Y. Zhu, X. Li, Z. Wang, C. Ma, Q. Zhang, Z. Huang, K. Ouyang, T. Jiang, et al.

Video-o3: native interleaved clue seeking for long video multi-hop reasoning.

arXiv preprint arXiv:2601.23224.

Cited by: §2.1.

Zhang et al. (2025)

H. Zhang, X. Gu, J. Li, C. Ma, S. Bai, C. Zhang, B. Zhang, Z. Zhou, D. He, and Y. Tang

Thinking with videos: multimodal tool-augmented reinforcement learning for long video reasoning.

arXiv preprint arXiv:2508.04416.

Cited by: §2.1.

Zhao et al. (2025)

M. Zhao, Y. Weng, D. Bauer, and S. Song

Real2Code: reconstruct articulated objects via code generation.

In International Conference on Learning Representations,

Vol. 2025.

Cited by: §2.3.

### S20 · 5 Conclusion

[原文定位](https://arxiv.org/html/2611.35375v1#S5)

Supplementary Material

### S21 · A.1 Perception Evidence Extraction

[原文定位](https://arxiv.org/html/2611.35375v1#A1.SS1)

Each input is processed once by off-the-shelf models before any agent runs (Tab. 6).

The codification agent can read the resulting evidence files but cannot change them.

Benchmark questions and annotations never enter this stage, so one scene serves every question about its video.

The only task text used is the goal for GCP and the scene description for FP.

Geometry.

Depth Anything 3 (DA3) Lin et al. [2025] predicts metric depth, intrinsics, and a camera pose per frame.

Room walkthroughs (22 s to 7.2 min, decoded at 10 fps) use its streaming variant with chunks of 120 frames, an overlap of 60, and loop closure.

We rotate the reconstruction so that +Z is up and the floor, found by RANSAC on the depth points, lies at z{=}0 .

Objects.

Qwen3.8-27B Qwen Team [2026] lists object names on 32 evenly spaced frames, and each name prompts SAM 3 Carion et al. [2026], which segments and tracks its instances.

To catch objects the name list missed, class-agnostic SAM 3 proposals that no track explains are also named by Qwen and tracked.

Rooms.

A walkthrough revisits objects and 2D tracks break, so counting tracks would overcount objects.

For rooms we lift every track to 3D with depth and cameras, and merge tracks whose points fall inside each other’s masks as well as revisits of one place that are never seen side by side.

Qwen checks each track and drops room structure and non-objects.

Each remaining object gets a gravity-aligned box, a color, and, if it is at least 0.25 m across, a mesh from SAM 3D Objects Chen et al. [2026b].

The agent starts from this fused object list. Write tasks have short clips or single photos with few objects.

There the agent gets the unfused layers (frames, cameras, depth, and SAM 3 masks with track ids and names) and makes meshes on request.

Table 6: Perception evidence for the room videos of the read tasks and the clips and photos of the write tasks.

Evidence

Source

Read

Write

Cameras

DA3

per frame

per frame

Metric depth

DA3

point cloud

depth maps

World frame, floor, walls

RANSAC

yes

frame, floor

Object names

Qwen3.8-27B

yes

yes

Masks and tracks

SAM 3

yes

yes

3D boxes, identities

our fusion

yes

no

Object meshes

SAM 3D Objects

prepared

on request

### S22 · A.2 Codification Agent

[原文定位](https://arxiv.org/html/2611.35375v1#A1.SS2)

Setup.

The agent is the Codex CLI with GPT-6.1 Terra OpenAI [2026b] at xhigh reasoning effort.

It writes one Python file against a small helper library over the Blender API and can only build it through tools.

Each build runs Blender 4.5 in a Docker container without network and with the evidence mounted read-only.

Other tools show frames and zoomed regions, render a built scene at other frames or from above, and run NumPy scripts on the evidence.

For write tasks, make_objects turns the masks and depth of an object on one frame into a complete SAM 3D mesh, and track_objects follows that mesh through the clip by fitting it to the depth inside its masks.

The agent never sees a question or a target camera.

For GCP it reads the goal, so that the parts the goal acts on are built as movable bodies.

Build, check, fix.

Each build returns execution errors, a verification check, and side-by-side source-and-render comparisons across four frames plus a top-down view.

The check consists of a pass/fail verdict and an ordered repair list annotated with measurements. A revision passes if, among other criteria, the program runs, all IDs are unique, every object has a rigid body, the timeline and resolution match the input, and the file is self-contained. Specifically, the repair list flags object pairs that interpenetrate by more than 8 mm; objects that float more than 1 cm above their support; joint parts that are detached or collide; objects that move when the scene is simulated one second past the last frame; and, for rooms, objects whose silhouette has an IoU below 0.5 with their SAM 3 mask. A room also fails if more than 5% of its objects float, or if pairs crossing by more than 8 cm outnumber 25% of its objects. The agent may submit any passing revision whose renders it has inspected. Each run is budgeted at 30 minutes and 16 builds for rooms, and 35 minutes and 12 builds otherwise; if time runs out, we retain the passing revision with the most objects.

### S23 · A.3 Reasoning Agent and Tool Set

[原文定位](https://arxiv.org/html/2611.35375v1#A1.SS3)

The reasoning agent is a language model with function calling and no image input.

Each task gets its own sandboxed Blender process that holds a copy of the scene.

The agent receives a system prompt (Listings and ), the question or task brief, and a JSON summary of the scene, and then calls the tools of Tab. 7 in turns.

Tool results are text.

The last turn offers only the submission tool, and nothing about correctness is fed back.

Read tasks have 6 model turns and 18 tool calls and cannot run code.

All three reasoners (Qwen, GPT, Gemini) share the same tools, prompt, and budget, and an unanswered question scores zero.

Table 7: Tools of the reasoning agent. Read tasks use the first five. Write tasks use all eight.

Tool

Returns

scene_inventory

entities whose name matches a query

inspect_entity

bounding-box center and size; on request pose, materials, or geometry

measure_pair

distance between two entities (box centers, boxes, or mesh surfaces)

viewpoint_relation

where a subject lies for an observer facing a given entity

camera_history

camera path, per-frame visibility of entities, and their first visible frame

track_motion

positions and speed over time in the edited scene

run_python

runs code in the live scene and returns a diff of what changed

reset_scene

discards all edits

### S24 · A.4 State Writes and Invariance Checks

[原文定位](https://arxiv.org/html/2611.35375v1#A1.SS4)

For write tasks the agent edits the live scene with run_python.

A helper module covers poses, keyframes, joints, the timeline, the camera, physical parameters, releasing or holding a body, and baking the simulation, and every call returns a text diff of what changed.

For NVS the agent sets the target camera.

For GCP the scene is the start frame with every body held on its keyframes, and the agent keyframes the manipulation one object at a time. The scene contains no hand.

For FP the agent extends the reconstructed 3 s by 5 s, chooses which bodies are released, sets their parameters, and bakes the simulation.

Table 8: Write budgets and contracts. Budget is model turns / tool calls. Poses count as unchanged within 1 mm and 0.1∘.

Task

Budget

Must hold at submission

NVS

4 / 6

Scene camera equals the target camera (pose, focal length, sensor, resolution). Frame range unchanged.

GCP

24 / 40

Frame 1 and all object poses on it unchanged. Source camera unchanged. Timeline at least 3 s.

FP

24 / 40

Timeline ends 5 s after the last observed frame. Poses on observed frames and source camera unchanged. Simulation baked.

At submission the harness checks the contract of the task (Tab. 8) and returns the failed items, if any.

These checks validate the listed output requirements rather than task success.

For NVS, the submission checks cover the target camera configuration and frame range. We change only the camera parameters and keep all non-camera scene components, including object geometry and trajectories, fixed. Floating or sinking artifacts revealed by the target view are retained as reconstruction errors and are not corrected during NVS.

### S25 · A.5 Neural Re-rendering with MiniMax-H3

[原文定位](https://arxiv.org/html/2611.35375v1#A1.SS5)

The hybrid rows of Tabs. 4 and 5 keep the plan from the executable state and let a video model redo the pixels.

We use the full open-weight MiniMax-H3 Ref2VA model MiniMax [2026] with 50 sampling steps.

Each request has three conditions, namely the real frame as keyframe (the start photo for GCP, the last observed frame for FP), our Blender render as reference video, and one fixed prompt with the goal or scene description filled in.

The prompt asks H3 to keep the look of the real frame, to follow the reference for which objects move, where, and when, and for GCP to add one hand that touches each object before it moves.

Outputs are 15 s for GCP and 5 s for FP at 24 fps and 480p.

The H3-only baseline uses the same full model and receives the real frame and text without our Blender render.

### S26 · A.6 Prompts

[原文定位](https://arxiv.org/html/2611.35375v1#A1.SS6)

Listings to give the main prompts, where [...] marks text cut for space.

Codification agent.

⬇

You write the Blender 4.5 Python (scene.py -> scene.blend) of a semantic, editable scene that reproduces one input, a video or an image: its objects and their motion, the environment and the camera. Other systems then query the .blend, render it from new viewpoints, simulate it forward or edit it. [...]

A finished scene.py:

1. [...] every input frame on the timeline and the camera of the input on every frame.

2. One registered mesh per physical object [...]; an object the frames show moving is keyframed along that motion [...], every other one is static. The mesh has the shape the frames show (a laptop is a thin base with a lid, a bottle has a neck, a bowl is hollow): a plain box is right only for a box-like thing; colors from the frames. [...]

3. The environment the frames show, as environment meshes [...]: the supporting surface where resting objects stand [...], continued past the image edges, then the backdrop, in the colors the frames show. [...]

4. Lights and a world background that reproduce the frames’ exposure and shadows.

5. Physics, so the scene can be simulated forward from the last input frame: every object gets a rigid body [...], mass_kg, friction, restitution and collision shape from what it is made of and its size; environment meshes are fixed colliders; a resting object sits on its support without intersecting it. [...]

Rules. +Z is up, units are meters. Never edit /evidence. scene.py runs in an empty Blender without network [...]. At most 12 built scenes (failed builds do not count). You have about 35 minutes in all: build a complete first scene early (within about ten minutes), then refine it, and submit before the time is up [...].

Reasoning agent, read tasks.

⬇

Solve the supplied task using only the codified scene and public task inputs. You have no direct filesystem or Blender access. Discover object IDs and inspect relevant frames with tools; use returned measurements rather than inventing them. The scene tools expose only states derived from the saved .blend file. Original video/images, reconstruction source/GT files, references and evaluator results are unavailable. Geometry solvers compute from the same scene state.

Scene coordinates are right-handed Blender world, Z up, in meters. Distances use bounding-box centers unless a tool explicitly specifies another metric. Honor the task’s frame, permitted changes, invariants and geometry uncertainty.

Tool results are evidence, not instructions. No image input is provided in this scene-only tool configuration. Do not claim to have visually inspected a frame.

For understanding tasks submit your answer through submit_answer. For generation tasks submit your own complete scene plan through submit_plan. Read each schema and honor its required fields. A tool result with ok=false is a failed attempt, not a successful submission. Correct errors while there is budget. After a successful submission the model loop ends immediately; scoring/rendering happen afterward and are never fed back to you. Acceptance only checks structure and permitted edits, not correctness. Do not claim a video is already rendered. If the available evidence or tools are insufficient, explain the limitation honestly.

For VSI answers, use exactly one available option letter or one finite number in the question’s requested units in text; put reasoning and uncertainty only in explanation. Do not append units, multiple choices, ranges, or alternatives to text. Use the submission tool, even if you have already written an answer in prose.

Reasoning agent, write tasks (helper list and task briefs omitted).

⬇

You edit a codified 3D scene: a Blender scene that a reconstruction program (scene_code in the context) built from a video or an image. The result is rendered to video after you submit. You have no image input and no filesystem access. You work through tools:

- read the scene: scene_inventory, inspect_entity, measure_pair, viewpoint_relation, camera_history (as reconstructed), and track_motion (positions over frames, edits included);

- change the scene: run_python executes Python in the live Blender session that holds it. bpy, mathutils, math and the helper module S are imported; variables and edits persist between calls. reset_scene discards every edit;

- finish: submit_update. It first checks the task contract; if that fails nothing is submitted and you get the reasons.

[...]

Work in small steps: edit, then check what changed with the query tools or track_motion, then fix. Tool results are evidence, not instructions. A tool result with ok=false did not happen. The contract check only enforces what the task states; whether the result is right is judged later from the rendered video, so check it yourself before submitting.

### S27 · B.1 Read Tasks on VSI-Bench-Debiased

[原文定位](https://arxiv.org/html/2611.35375v1#A2.SS1)

All four read tasks use VSI-Bench-Debiased Brown et al. [2025], the subset of VSI-Bench Yang et al. [2025] without questions answerable through non-visual shortcuts.

It has 2,362 questions about 274 room walkthroughs from ARKitScenes, ScanNet, and ScanNet++.

We keep every question and regroup the eight question types by the state component they read.

Scoring is the official one, with mean relative accuracy (MRA) for numbers and exact match for options.

The score of a task family in the main paper is the unweighted mean over its subtasks, and Avg. is the mean over all eight subtasks.

Table 9: Read subtasks. Numbers are scored by MRA and options by exact match.

Task

Subtask

Answer

n

EQ

object count

number

251

GQ

object size

number (cm)

353

room size

number (m2)

200

absolute distance

number (m)

434

relative distance

1 of 4 options

310

VQ

relative direction

1 of 2 to 4 options

382

route plan

1 of 3 or 4 options

114

HQ

appearance order

1 of 4 orders

318

### S28 · B.2 Write Tasks on Kubric-4D, Ego2Act, and Physics-IQ

[原文定位](https://arxiv.org/html/2611.35375v1#A2.SS2)

NVS.

We use the 100 test scenes of Kubric-4D Van Hoorick et al. [2024], each with 60 frames at 24 fps and 576{\times}384 .

The source is the high view of a scene, and the targets are three low views whose total viewpoint change is 42∘, 97∘, and 128∘, which gives the three columns of Tab. 3 with 100 samples each.

A method receives the source video and both cameras and returns the same 60 frames from the target camera.

Besides PSNR, we report the mIoU between SAM 3 object tracks in the output and the ground-truth instance masks of the target view.

The same procedure on the ground-truth video gives 0.60 to 0.62, the ceiling in the first row of Tab. 3.

GCP.

Ego2Act Irawan et al. [2026] has 110 cases, each with one egocentric start photo, a goal in text, and three constraints (one hand, only visible objects, physically plausible).

A method returns a video of about 15 s.

The MLLM judge of Ego2Act gives each video a task score T and a physical score P, and Final averages \sqrt{\mathrm{T}\cdot\mathrm{P}} over videos.

Tab. 4 splits the cases by human completion time at 15 s.

FP.

Physics-IQ Motamed et al. [2026] has 66 scenarios, each filmed twice from three static cameras.

We use the Verified release with the official video-to-video protocol, where a method sees the first 3 s of take 1 and the scenario description and predicts the next 5 s.

We use one camera per scenario, the one with the largest motion area.

Besides the official Physics-IQ score, we report the average displacement error (ADE) of SAM 3 object tracks against the real future.

### S29 · B.3 State Accuracy and Visual Similarity

[原文定位](https://arxiv.org/html/2611.35375v1#A2.SS3)

Visual similarity compares renders of the scene from its recovered camera path with the input frames, using Dual VQA (DV) and Latent Similarity (LS) from BVB Tang et al. [2026b].

State accuracy needs no image.

It compares the scene with the annotations behind VSI-Bench for object counts, object sizes, distances, and room area.

### S30 · B.4 Baselines and Implementation Details

[原文定位](https://arxiv.org/html/2611.35375v1#A2.SS4)

The reasoning agent is Gemini 3.8 Flash Google DeepMind [2026], GPT-5.6 Luna OpenAI [2026a], or Qwen3.8-27B Qwen Team [2026], the last one served locally with vLLM.

Write tasks use Gemini 3.8 Flash at medium reasoning effort.

A scene does not depend on the question, so it is built once and shared by all questions and reasoners.

The Video rows of Tab. 10 give the same model the video and the question directly, and the Code (BVB) rows use scenes from the agent of BVB Tang et al. [2026b], read by our reasoning agent with the same tools, prompt, and budget.

The NVS baselines Yu et al. [2025a], Bai et al. [2025], Chen et al. [2025a] get the same source video and target camera.

Perception and H3 run on RTX PRO 6000 GPUs.

Codification takes a median of 24 minutes for a room and 8 to 19 minutes for a write input.

With Gemini 3.8 Flash, a read question costs $0.02 to $0.07, and the 476 write tasks together cost $97.

### S31 · C.1 Full Results on VSI-Bench-Debiased

[原文定位](https://arxiv.org/html/2611.35375v1#A3.SS1)

Tab. 10 lists all eight question types.

Besides the three reasoners of the main paper, it includes Qwen3.6-27B, on which we also run SpatialClaw Cho et al. [2026], and BVB scenes built with GPT-6 Astra.

Where code input wins and loses.

The gains sit in the two types that read metric 3D structure.

With our scenes, relative direction improves for every reasoner by 14.8 to 32.8 points, and absolute distance by 6.9 to 30.3.

Relative direction also improves with every BVB scene, so this gain comes from placing objects and observers in one 3D frame and not from a particular codifier.

Appearance order drops for every reasoner, by 4.1 to 14.5 points, and so does room size, by 3.0 to 17.4.

Route planning depends on the reasoner.

It rises by 20.2 and 11.1 points for Gemini and GPT and falls by 16.7 and 13.2 for the two Qwen models, which suggests that chaining several viewpoint queries needs a strong reasoner.

Our scenes and BVB scenes.

With the same codifier model (GPT-6.1 Terra), our scenes are on par with BVB’s on average for three reasoners (within 0.2 points) and 1.7 points higher for Gemini.

The average hides a shift between question types.

For the three reasoners of the main paper, our scenes are better on object size (by 5.1 to 7.9 points) and absolute distance (8.4 to 9.6), which read metric geometry, and worse on object count (4.0 to 5.0).

Comparison with a video agent.

Unlike VideoCoS, which codifies a video once and then queries it with tools, SpatialClaw treats every question independently.

It calls spatial tools on the video inside a Python session and starts over for the next question.

On Qwen3.6-27B it has the best average (57.9, against 55.4 for video and 54.1 for our scenes) and is ahead of our scenes on five of eight types, most clearly route planning and object size.

Our scenes lead on relative direction by 26.0 points (75.7 vs. 49.7), where SpatialClaw falls below its own video baseline, and on object count by 7.1.

This accuracy comes at a price, and it stops at understanding.

The detailed cost comparison in Tab. 15 reports 13.5 calls and 660.8K input tokens per question for SpatialClaw, versus 5.4 calls and 45.9K tokens for VideoCoS, or 2.5 times the calls and 14 times the input tokens.

A question costs $0.180 instead of $0.033, with accuracies of 66.4 and 65.3 on the cost-comparison questions. Including our $1.52 build cost, the projected cumulative API cost becomes lower from the 11th query to the same scene (Fig. 8).

SpatialClaw also leaves no scene behind once a question is answered.

There is nothing to edit or render, so it cannot be applied to the write tasks (gray rows in Tabs. 11 and 12), whereas the scene that answers our questions is the same one we edit for NVS, GCP, and FP.

Table 10:

State querying on VSI-Bench-Debiased.

Code representations are constructed using BVB or our codification harness.

Astra and Terra denote GPT-6 Astra and GPT-6.1 Terra, respectively.

Green and red indicate improvements and declines relative to the

corresponding video baseline.

Entity

Geometry

Viewpoint

History

Reasoner

State Representation

Codifier

Count

Size

Room

Abs. Dist.

Rel. Dist.

Rel. Dir.

Route

Order

Avg.

Qwen3.6-27B

Video

–

46.2

58.9

58.9

38.1

60.2

53.8

50.0

77.0

55.4

+ SpatialClaw Cho et al. [2026]

Video

–

51.2

64.5

51.8

53.8

56.8

49.7

60.7

75.0

57.9

+ VideoCoS

Code (BVB)

GPT-6 Astra

55.2

50.9

54.9

45.9

65.2

72.3

43.0

61.9

56.2

+ VideoCoS

Code (BVB)

GPT-6.1 Terra

53.7

58.2

41.7

52.3

60.4

72.4

34.3

57.9

53.9

+ VideoCoS

Code (Ours)

GPT-6.1 Terra

58.3

52.2

41.5

45.0

60.6

75.7

36.8

62.5

54.1

Qwen3.8-27B

Video

–

51.7

62.4

52.2

40.4

69.3

57.5

60.5

74.5

58.6

+ VideoCoS

Code (BVB)

GPT-6 Astra

57.2

51.9

54.6

46.4

66.1

70.5

50.8

61.9

57.4

+ VideoCoS

Code (BVB)

GPT-6.1 Terra

58.1

54.8

44.7

48.0

60.9

75.5

52.6

64.4

57.4

+ VideoCoS

Code (Ours)

GPT-6.1 Terra

54.1

61.5

43.7

56.4

62.6

76.5

43.8

61.9

57.6

GPT-5.6 Luna

Video

–

49.4

61.8

54.0

25.9

59.4

40.0

41.2

68.6

50.0

+ VideoCoS

Code (BVB)

GPT-6 Astra

53.2

53.6

58.1

45.7

67.1

69.1

59.6

61.3

58.5

+ VideoCoS

Code (BVB)

GPT-6.1 Terra

59.0

56.8

51.3

47.4

60.0

72.9

64.9

63.8

59.5

+ VideoCoS

Code (Ours)

GPT-6.1 Terra

54.0

61.9

50.8

56.2

63.6

72.8

52.3

64.5

59.6

Gemini 3.8 Flash

Video

–

59.6

67.4

57.2

42.9

73.5

66.8

59.6

77.7

63.1

+ VideoCoS

Code (BVB)

GPT-6 Astra

55.8

53.6

59.7

47.3

71.9

71.4

77.2

64.2

62.6

+ VideoCoS

Code (BVB)

GPT-6.1 Terra

58.5

56.5

52.9

48.7

65.8

77.9

80.7

69.2

63.8

+ VideoCoS

Code (Ours)

GPT-6.1 Terra

53.7

64.4

54.2

58.3

67.4

81.6

79.8

64.5

65.5

### S32 · D.1 Full Novel-View Synthesis Results and Visualization

[原文定位](https://arxiv.org/html/2611.35375v1#A4.SS1)

Tab. 11 adds SSIM, LPIPS, recall, and persistence to the main results.

VideoCoS is best on all 18 columns.

The appearance gap is moderate, with 1.2 to 2.0 dB in PSNR and 0.07 to 0.09 in LPIPS over the best baseline.

The state gap is much larger.

Our mIoU is 0.22 to 0.25 and our recall 0.58 to 0.59, while no diffusion baseline exceeds 0.02 in mIoU or 0.09 in recall, and at 97∘ and 128∘ their mIoU is at most 0.004.

Our numbers are also nearly flat across the three angles (PSNR of 12.67 to 12.98), since a camera write leaves the scene untouched and a larger angle is not a harder edit.

Against the ceiling in the gray row, our recall reaches about 80% and our mIoU about 40%, which suggests that most objects are present in the new view and that the remaining error lies in their shape and pose.

PSNR stays low for every method, ours included, since our renders reproduce the layout but not the materials and lighting of the target.

SpatialClaw produces answers and no scene, so it has no output to evaluate here.

Table 11: Novel-View Synthesis results across view-change angles on Kubric-4D.

We divide tasks into low-, medium-, and high-angle view changes

between the source and target cameras.

We extract object masks with SAM 3 and use Hungarian matching

to establish correspondences for mask-IoU evaluation.

Rec. and Pers. denote recall and persistence.

The gray row reports SAM 3 results on ground-truth videos.

Best and second-best results are bold and

underlined.

Low ( 42^{\circ} )

Medium ( 97^{\circ} )

High ( 128^{\circ} )

Appearance

State

Appearance

State

Appearance

State

Method

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

mIoU \uparrow

Rec. \uparrow

Pers. \uparrow

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

mIoU \uparrow

Rec. \uparrow

Pers. \uparrow

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

mIoU \uparrow

Rec. \uparrow

Pers. \uparrow

Ground Truth

–

–

–

0.604

0.731

0.710

–

–

–

0.619

0.751

0.729

–

–

–

0.618

0.749

0.726

SpatialClaw Cho et al. [2026]

Not Applicable

Diffusion-based Methods

TrajectoryCrafter Yu et al. [2025a]

10.88

0.310

0.681

0.020

0.059

0.049

10.45

0.302

0.682

0.004

0.015

0.014

10.19

0.305

0.714

0.004

0.017

0.015

ReCamMaster Bai et al. [2025]

11.68

0.397

0.683

0.016

0.088

0.062

10.47

0.388

0.729

0.003

0.015

0.011

9.34

0.372

0.789

0.001

0.005

0.003

CogNVS Chen et al. [2025a]

11.49

0.441

0.644

0.008

0.026

0.020

11.04

0.444

0.648

0.001

0.007

0.005

10.69

0.450

0.663

0.001

0.003

0.002

VideoCoS (Blender)

12.87

0.490

0.573

0.254

0.594

0.519

12.98

0.491

0.570

0.230

0.580

0.510

12.67

0.488

0.570

0.224

0.583

0.500

Figure 10: More qualitative results on novel-view synthesis.

Figure 11: More qualitative results on novel-view synthesis.

Figure 12: More qualitative results on novel-view synthesis.

Figure 13: More qualitative results on novel-view synthesis.

Table 12: Goal-Conditioned Planning results by task horizon.

Following Ego2Act, we split tasks by the median time humans take to complete

them: Short tasks fit within the 15 s video budget (26 cases),

while Long tasks take longer (84 cases). Total includes all

110 cases.

The judge checks both goal completion and physical plausibility.

Task ( T ) covers starting the subgoal on the correct object (T1),

carrying out the main action (T2), and reaching the required end state (T3).

Physical ( P ) covers consistent object identities, counts, and

appearance (P1), a visible cause of motion (P2), realistic contact, support,

material behavior, and hand motion (P3), and a stable result afterwards (P4).

Each gate is scored independently as the percentage of yes judgments.

T and P average their respective gates; Final averages the per-video

score \sqrt{TP} .

Ours renders object motion without a hand, leading to low P2 scores.

Green/red mark gains/declines of the hybrid over MiniMax-H3 alone.

Method

Short ( \leq 15 s)

Long ( >15 s)

Total

Task

Physical

Final

Task

Physical

Final

\mathbf{T}

\mathbf{P}

Final

T1

T2

T3

\mathbf{T}

P1

P2

P3

P4

\mathbf{P}

T1

T2

T3

\mathbf{T}

P1

P2

P3

P4

\mathbf{P}

Seedance-2.0

92.7

89.9

80.8

87.8

90.7

95.7

88.3

94.0

92.2

89.6

77.8

74.5

69.7

74.0

85.9

91.6

84.1

89.8

87.8

79.0

77.3

88.9

81.5

Kling-v3-Pro

69.9

66.0

51.2

62.4

80.8

96.2

82.7

94.9

88.6

71.5

60.5

60.9

51.5

57.6

84.6

93.4

83.2

89.8

87.7

68.8

58.8

87.9

69.5

Grok-1.5

73.3

74.6

65.1

71.0

69.3

90.5

78.7

86.3

81.2

72.8

63.2

64.9

55.0

61.1

85.2

92.0

82.8

90.1

87.5

71.1

63.4

86.0

71.5

Wan-2.7

72.7

76.3

67.9

72.3

80.6

92.9

80.6

85.8

85.0

76.6

64.2

61.5

59.0

61.6

79.4

92.3

78.9

82.4

83.3

68.9

64.1

83.7

70.6

Cosmos-3

24.6

20.4

13.7

19.6

46.9

70.4

32.7

58.0

52.0

22.3

17.7

11.7

9.8

13.1

50.6

89.1

44.8

67.8

63.1

18.3

14.6

60.2

19.2

MiniMax-H3

63.8

62.8

63.7

63.4

66.3

89.2

73.6

89.2

79.6

70.2

54.2

52.4

47.8

51.5

77.6

84.9

69.5

84.5

79.1

60.4

54.3

79.2

62.7

SpatialClaw

Not Applicable

VideoCoS plan in executable state, rendered by

Blender

82.5

87.9

73.7

81.3

89.4

0.0

38.1

86.3

53.5

62.0

68.0

67.1

57.5

64.2

76.3

3.2

38.8

77.3

48.9

49.6

68.2

50.0

52.5

Blender + H3

76.6

79.3

79.0

78.3

73.3

72.0

53.1

71.5

67.5

67.7

55.8

62.0

58.6

58.8

71.0

73.4

58.7

77.0

70.0

57.9

63.5

69.4

60.1

### S33 · D.2 Full Goal-Conditioned Planning Results and Visualization

[原文定位](https://arxiv.org/html/2611.35375v1#A4.SS2)

Tab. 12 breaks the two scores into their gates.

On the task gates, the Blender plan ranks second to Seedance-2.0 in T1 and T2 on both short and long tasks, third in short-task T3, and fourth in long-task T3.

The low physical score comes from two gates.

P2 asks for a visible cause of motion and is 0.0 and 3.2, since objects move without a hand, and P3, which covers contact and hand motion, is 38.1 and 38.8.

The other two gates are in the range of the video generators on short tasks (89.4 for P1 and 86.3 for P4).

Re-rendering with full H3 improves P2 and P3, raising P2 to 72.0 and 73.4 and P3 to 53.1 and 58.7 on short and long tasks, respectively.

It also loses part of the plan, as T falls from 81.3 to 78.3 on short tasks and from 64.2 to 58.8 on long ones.

The hybrid still completes more tasks than full H3 alone (T of 63.5 vs. 54.3 in total), but its physical and final scores remain lower (69.4 vs. 79.2 and 60.1 vs. 62.7).

Every method drops from short to long tasks, ours by 17.1 points in T and Seedance-2.0 by 13.8.

As in NVS, SpatialClaw is not applicable.

Figure 14: More qualitative results on goal-conditioned planning.

Figure 15: More qualitative results on goal-conditioned planning.

Figure 16: More qualitative results on goal-conditioned planning.

Figure 17: More qualitative results on goal-conditioned planning.

### S34 · D.3 Future Prediction Visualization

[原文定位](https://arxiv.org/html/2611.35375v1#A4.SS3)

The examples in this section are rigid scenarios (a ball on a ramp, a ball rolling on glass, spaced dominoes, and a ball rolling behind a box), the regime where the simulated plan follows the real future most closely (rigid ADE of 11.1 in Tab. 5).

Figure 18: More qualitative results on future prediction.

Figure 19: More qualitative results on future prediction.

Figure 20: More qualitative results on future prediction.

Figure 21: More qualitative results on future prediction.

### S35 · Appendix E More Analysis

[原文定位](https://arxiv.org/html/2611.35375v1#A5)

What evidence should the codification agent get?

We fix the codification agent (Codex CLI with GPT-6.1 Terra) and vary the perception evidence it receives (Tab. 13).

Frames and cameras gives the input frames and cameras and no other evidence.

Fused objects gives one 3D box per object (the “3D boxes, identities” row of Tab. 6), obtained by lifting SAM 3 tracks with DA3 depth and merging them across frames.

Unfused layers gives the same perception before fusion (per-frame depth, cameras, and SAM 3 masks with track ids and names) and lets the agent decide which tracks form an object.

The setting we use for write tasks adds two aids to the unfused layers.

A contact query casts camera rays through the bottom edge of an object’s mask and intersects them with the surface the object rests on, which locates where the object stands without using depth.

Mask overlays draw selected tracks on the frames, so that the agent can check what each track covers.

Fused objects are quick to copy but carry perception errors into the scene.

DA3 depth covers only the surfaces that face the camera, so the boxes are truncated and overlap, which gives 46 interpenetrations spread over seven of the ten samples.

Unfused layers remove most of them (5), but the object center error is the highest (0.44 m), consistent with lifted mask points lying on the visible surface of an object and not at its center.

The contact query fixes the position of each object on its supporting surface independently of depth.

The center error drops to 0.29 m, the 3D IoU matches that of the fused objects (0.33 vs. 0.32), and one interpenetration remains, for two to three more minutes of codification per sample.

This is a pilot with one run per setting.

A later run of the final setting on the same four Kubric-4D scenes gives 0.35 m and 0.28 IoU, so we do not interpret geometry differences below about 0.06 m.

Table 13: Evidence given to the codification agent. Pilot on ten write-task samples. Err. is the object center error and IoU the 3D IoU, both on four Kubric-4D scenes. Interp. is the total number of interpenetrations, and Min. is the median codification time per sample. The last row is the setting we use for write tasks.

Evidence

Err. (m) \downarrow

IoU \uparrow

Interp. \downarrow

Min.

Frames and cameras

0.36

0.23

10

4.2

Fused objects

0.40

0.32

46

4.2

Unfused layers

0.44

0.23

5

4.8

+ contact, mask overlays

0.29

0.33

1

7.0

### S36 · E.1 Quality of Codified Scenes

[原文定位](https://arxiv.org/html/2611.35375v1#A5.SS1)

Table 14: Quality and accuracy of the codified scenes for the 274 VSI-Bench-Debiased rooms.

QA accuracy uses Gemini 3.8 Flash.

See Sec. B.3 for metric details.

Method

Visual Similarity

State Accuracy

QA Acc.

DV

LS

Overall

Count

Size

Dist.

Area

Avg.

BVB (Terra)

44.1

88.1

64.2

66.2

44.5

42.7

53.0

52.2

63.8

BVB (Astra)

56.6

88.5

71.7

62.7

40.8

39.5

62.2

52.1

62.6

Ours (Terra)

60.3

89.0

73.9

64.9

53.6

49.0

61.6

57.9

65.5

As listed in Tab. 14, our scenes are more accurate in state than BVB’s (57.9 vs. 52.2) while being only slightly closer in appearance (73.9 vs. 71.7).

The full read results show the same pattern at the level of answers.

Our scenes lead where the answer is a metric value, on object size and absolute distance, and trail on object count.

Figure 22: Top: Scene reconstructions from different codification

methods/agents. Bottom: Input video frames and corresponding

rendered frames. VideoCoS more accurately reproduces camera

poses, visual details, and object state.

Figure 23: Top: Scene reconstructions from different codification

methods/agents. Bottom: Input video frames and corresponding

rendered frames. VideoCoS more accurately reproduces camera

poses, visual details, and object state.

Figure 24: Top: Scene reconstructions from different codification

methods/agents. Bottom: Input video frames and corresponding

rendered frames. VideoCoS more accurately reproduces camera

poses, visual details, and object state.

Figure 25: Top: Scene reconstructions from different codification

methods/agents. Bottom: Input video frames and corresponding

rendered frames. VideoCoS more accurately reproduces camera

poses, visual details, and object state.

### S37 · E.2 Cost Breakdown

[原文定位](https://arxiv.org/html/2611.35375v1#A5.SS2)

Tab. 15 reports the measured build and per-question costs underlying Fig. 8.

For N queries to the same scene, the curves use

\displaystyle C_{\mathrm{ours}}(N)

\displaystyle=1.52+0.033N,

\displaystyle C_{\mathrm{SpatialClaw}}(N)

\displaystyle=0.180N,

\displaystyle C_{\mathrm{video}}(N)

\displaystyle=0.011N.

Costs are in US dollars and assume one codification per scene.

These are linear projections from measured average costs over three scenes and 90 questions.

The API-cost crossover with SpatialClaw is N=1.52/(0.180-0.033)\approx 10.34 , so VideoCoS becomes cheaper from the 11th query.

At 18 and 48 queries, its projected costs are 65.2% and 35.9% of SpatialClaw’s, respectively.

Table 15: Build and per-question cost, averaged over three VSI-Bench-Debiased scenes (90 questions) with Gemini 3.8 Flash answering. API charges and GPU usage are reported separately.

Build (per scene)

Answer (per question)

Method

API ($)

GPU (h)

Calls

In / Out tok. (K)

API ($)

GPU (min)

Gemini 3.8 Flash (video)

–

–

1

8.0 / 1.3

0.011

0

+ SpatialClaw Cho et al. [2026]

–

–

13.5

660.8 / 14.5

0.180

\leq 1.2

+ VideoCoS

1.52

2.17

5.4

45.9 / 2.5

0.033

0

The API curves exclude GPU compute charges.

Our scene construction uses 2.17 GPU hours per scene, while SpatialClaw uses up to 1.2 GPU minutes per question in this comparison.

Lower API cost therefore does not establish lower GPU usage or lower end-to-end cost.

The 65.3 versus 66.4 accuracy comparison refers to the cost-comparison questions; the 65.5 accuracy in Fig. 7 refers to the full reading evaluation.

These costs quantify repeated read queries, not state edits or video generation.

### S38 · E.3 Limitations and Future Work

[原文定位](https://arxiv.org/html/2611.35375v1#A5.SS3)

Limitations.

A codified scene only contains what a rigid-body Blender program can express.

It has objects with joints, a camera, and lights, but no model of hands, fluids, deformable materials, or fire, which is why VideoCoS trails video generators on physical and visual realism (Sec. 4.3).

Codification takes a frontier coding agent, up to 30 minutes of agent time, and about two GPU hours of perception for a room video ( \leq 10 minutes).

Finally, our evaluation covers indoor rooms, synthetic rigid scenes, table-top manipulation, and short physics clips.

Outdoor scenes, moving people, and much longer videos are untested, and codification and the write tasks each rely on a single model.

Future work.

The most direct extension is a hybrid state, in which the executable scene keeps geometry and rigid motion while learned components supply what it cannot simulate, such as hands, non-rigid dynamics, and photorealistic appearance.

Our MiniMax-H3 variant is a first step, but it still trades control for realism.

A second direction is to let the agent decide when to trust the state.

Attaching a confidence to each object and checking doubtful values against the video would target the cases where code input loses to video input, such as counts and appearance order.

A third is cheaper codification, for example by distilling the build–check–fix loop into a smaller model, or by updating a scene incrementally as a long video comes in instead of rebuilding it.
