---
schema_version: 1
kind: original_snapshot
title: 'WM^MLLM: Turning MLLMs into World Models'
source_id: paper-3a125aef-1091-4f34-b96b-4cb19e2d449e
source: arXiv
authors:
- Li, Baiang
- Xie, Enze
- Yu, Jincheng
- Wang, Jin
- Liu, Haozhe
- Li, Yitong
- Tian, Juanxi
- Heide, Felix
published_at: '2026-11-18'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2611.24193v1
captured_at: '2026-11-23T08:59:24.225783+00:00'
content_sha256: 0baab10452d3650e429de37ef256249672196950b5a8582a483889a2f176a9f8
coverage: full_text
research_coverage: full_text
---

# WM^MLLM: Turning MLLMs into World Models

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.24193v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.24193v1)；响应 SHA-256：`3560360686daf63e99ac1a08e0e68bcf48889317c4465178552c575ff521a7a6`；抓取时间：2026-11-23T08:59:05.825548+00:00。
- [text/html](https://arxiv.org/html/2611.24193v1)；响应 SHA-256：`a825fc1da9e353702953789f9c5e58296da58799b1de78030b5d4872f3b10d8e`；抓取时间：2026-11-23T08:59:08.940250+00:00。

## 抽取正文

### S1 · Front matter

[原文定位](https://arxiv.org/html/2611.24193v1)

\contribution

[†]\affiliationfamilyProject Lead

\checkdata[Project page]https://ztmotalee.github.io/wmmllm/

### S2 · WM {}^{\text{MLLM}} : Turning MLLMs into World Models

[原文定位](https://arxiv.org/html/2611.24193v1)

Baiang Li

Enze Xie

Jincheng Yu

Jin Wang

Haozhe Liu

Yitong Li

Juanxi Tian

Felix Heide

### S3 · Abstract

[原文定位](https://arxiv.org/html/2611.24193v1#abstract1)

Video world models keep the world in the context of a generator, so a revisit is synthesized again and earlier edits can drift or disappear. We present WM {}^{\text{MLLM}} , the first interactive world model built on multimodal large language models (MLLMs), for persistent, editable world generation from a single image. WM {}^{\text{MLLM}} keeps the world state outside every generator, as a panorama with a revision history, and lets the MLLMs write it: they turn each request into operations on this state, select where a local edit is written, and check every candidate before it becomes the next state. Image generators only propose views, and video only presents them. Users can walk to new places and return, edit objects through text or a box, place subjects, and change lighting, weather or season. By construction, a revisit at the same revision reproduces the earlier view exactly, a local edit leaves every panorama pixel outside its region unchanged, and each request starts from the result of the previous one. Against six world model baselines on MBench-A, WM {}^{\text{MLLM}} has the highest mean on all four environment-recovery metrics (Epipolar 91.5 versus 0.1 to 74.0) and completes the most camera round trips (85.3% versus at most 50.9%). It has the best value in all 15 CompBench columns against 15 baselines. On 112 local edits judged blind, selecting the region to write after generation raises completion from 34.8% to 83.0%. On 258 WBench and MBench-A items, all 46 revisits recover their earlier views, and all 97 local edits that pass the check leave panorama pixels outside their region unchanged.

\cfttoctitlefont

Contents

### S4 · \sectionfont 1 \sectionfont Introduction

[原文定位](https://arxiv.org/html/2611.24193v1#S1)

Figure 1: Overview of WM {}^{\text{MLLM}} results. WM {}^{\text{MLLM}} opens objects, relights scenes, walks to new places and moves subjects; each panel shows one turn: video frames, the panorama state and the rendered view. After one camera round trip, five baselines end on different scenes and WM {}^{\text{MLLM}} on the starting view (mean pixel difference between the first and last frame, 0–255: 88.4 to 101.3 against 1.1).

A user opens a container, relights the room and turns away. Turning back should show the open container under the new light (figure 1). A world model keeps a persistent state of its environment that actions update [worldfoundry], so an interactive world model needs three properties: a revisit shows the content saved there (return), a local edit changes nothing outside its region (locality), and every request builds on the result of the previous one (persistence).

Figure 2: WM {}^{\text{MLLM}} Overview. Pretrained models read the explicit state, and only commits that pass the checks write it. (a) One MBench-A turn with two local subject actions and a 45^{\circ} pan; the wedges show the editing camera (red) and the camera after the pan (blue). In steps 1–7, the MLLM marks the old and new footprints on the GPT-Image proposal, which are rasterized into U_{t} and dilated into M_{t} ; the proposal is registered on the stable background S_{t} and blended with weight \beta_{t} ; and the check finds no panorama change outside A_{t} . We recompute steps 4–6 from the records of this turn. (b) The commit writes the state \mathcal{W}_{t+1} (scene graph, revision history, and the base, composite and patches of this turn), and each route changes a different part of it; diamonds mark the parts that give return, locality and persistence. Rotation, revisit, global change and walking come from turns 3–6 of the session in figure 3.

Figure 3: One session in one world. The state carries every change: the light of turn 3 is still there after the walk to the bell and back, and turn 8 opens the drum under it. Turn 6 reproduces the view of turn 3 pixel for pixel, and turn 8 changes only the 2.1% of the panorama pixels in the red box. Yellow outlines mark each camera; blue routes call no image generator. Turns 2 and 5 are not shown: turn 2 fails and keeps the state, and turn 5 tilts the camera.

Where the world lives decides whether these properties hold. Video world models generate observations from camera moves, actions and event prompts, and streaming variants extend them to long, interactive rollouts [genie3_research2025, matrixgame3, hyworldplay, longlive]. Their world lives in the context of the generator, so a revisit synthesizes the view again and earlier edits can drift or disappear; after one camera round trip, five baselines, all video world models, end on a different scene (figure 1, bottom row). 3D world models build an explicit scene, such as a mesh or a set of Gaussian surfels, that a renderer displays from new viewpoints and that supports regional edits [hunyuanworld, wonderworld, marble_official2025]. Among the systems with an explicit world state in section 2.3, none documents all four of an MLLM planner, object edits, exact return and checks of an edit before it enters the state. World models for control, such as vision-language-action models [openvla, pi0] and joint-embedding predictive architectures [vjepa2], output actions or embeddings and no editable images.

Multimodal large language models (MLLMs) and image generators such as Nano Banana and GPT-Image [nanobanana, gptimage, gptimage25] understand a scene, follow detailed instructions and accept both text and image inputs. We investigate whether these models can be turned into an interactive world model that users keep editing and exploring.

WM {}^{\text{MLLM}} turns MLLMs into such a world model by keeping the world state outside every generator and letting the MLLMs write it (figure 2). For each scene revision, the state stores a panorama and patches at native resolution; it also stores scene relations and facts observed in images. The MLLM GPT-6.1-sol [gpt61sol] maps each request and optional box to operations on this state, selects where a local edit is written, and checks every candidate before it becomes the next state. Rotations and revisits render the state and call no image generator; GPT-Image proposes candidate views, and the video generator Sol-H3 [solh3] presents transitions without writing the state. Return, locality and persistence therefore follow from how each turn writes the state (), whereas a video world model has to reproduce them from its context. In one session of eight requests, a room keeps its new light after the user walks away and back, and a later edit builds on it (figure 3).

A local edit is written inside a region, its support, and WM {}^{\text{MLLM}} selects this support after generation. An image generator can move a subject or change its silhouette beyond a region predicted in advance, so such a region can cut off part of the change (). An MLLM therefore compares the source and the proposal and selects the old and new footprints and necessary effects.

WM {}^{\text{MLLM}} achieves state-of-the-art scene consistency and camera return and the best CompBench editing scores. Against six world model baselines under the same MBench evaluator, it has the highest mean on all four environment-recovery metrics, with Epipolar 91.5 versus 0.1 to 74.0. It completes 85.3% of camera round trips versus 0.4% to 50.9% (). On CompBench, it has the best value in all 15 metric columns against 15 baselines ().

### S5 · Contributions.

[原文定位](https://arxiv.org/html/2611.24193v1#S1.SS0.SSS0.Px1)

•

The first interactive world model built on MLLMs. WM {}^{\text{MLLM}} composes navigation, object editing, environmental change and subject placement in one world built from a single image. Its state lives outside every generator, and view reuse, compositing inside the support and lookup by revision give return, locality and persistence by construction (, Propositions 1–3): all 46 revisits and all 97 local edits that pass the check satisfy them exactly, and over 21 sequential requests in one world the state keeps every earlier change ().

•

Local edits in the panorama state. An MLLM compares the source with the proposal to select the old and new footprints of an object and their effects. On 112 local edits, completion rises from 34.8% with support predicted before generation to 83.0% with support selected after it ().

•

State-of-the-art consistency and editing. WM {}^{\text{MLLM}} leads six baselines on MBench-A and 15 baselines on CompBench ().

### S6 · 2.1 World Representation and Memory

[原文定位](https://arxiv.org/html/2611.24193v1#S2.SS1)

Video world models maintain interaction by conditioning new frames on actions and visual context. Genie 3 supports navigation and promptable events [genie3_research2025], and LongLive updates its context cache when the prompt changes [longlive]. Camera-aware context improves spatial continuity through memory retrieval in Matrix-Game 3.0 [matrixgame3], RGB-D generation in HunyuanWorld-Voyager [voyager], and reframing of historical observations in HY-WorldPlay [hyworldplay]. WorldDirector adds planning of object and camera trajectories by a language model and preserves the appearance of dynamic objects that leave and return [worlddirector]. Genie 4 uses Gemini models to plan and verify steps on the frames it generates [genie4_official2026].

Memory extends the visual context available to these generators. WorldMem retrieves frames by pose and time [worldmem], Context-as-Memory by field-of-view overlap [contextasmemory], and VMem through a surfel index [vmem]. Alaya-EVOKE maintains a geometry bank indexed by camera [alayaevoke], while ActWorld stores event and object tokens with visual anchors in a memory of constant capacity [actworld]. Other approaches use spatial or planar memories or compress visual context [spmem, ppmem, worldtrace, worldt3]. Persistent Computational State saves and restores the generator’s runtime state [pcs]. These memories condition a new synthesis on return.

Explicit 3D worlds support rendering and editing through scene representations. HunyuanWorld 1.0 reconstructs a mesh from a panoramic proxy [hunyuanworld], and WonderWorld connects scenes through Gaussian surfels [wonderworld]. Marble edits and expands persistent navigable worlds by region, including weather, time of day and season [marble_official2025]. HOLODECK 2.0 and PERSIST update assets or latent 3D state [holodeck2, persist]. State updates from language also appear in WorldWeave, whose video synthesis reads an explicit 3D world [worldweave], and StateFlow, which translates intent into transitions of persistent 3D state [stateflow]. WorldAgents adds new views from a generator to a reconstruction after checks by a vision-language model (VLM) in image and reconstruction space [worldagents]. WM {}^{\text{MLLM}} uses a panorama and patches at native resolution as its editable visual state. Each physical change advances the revision, and a revisit selects a view of the current revision.

### S7 · 2.2 MLLM Planning and Feedback

[原文定位](https://arxiv.org/html/2611.24193v1#S2.SS2)

Visual agents connect language planning, image generation and feedback. Yang et al.’s WorldGPT expands a request, edits a target image and animates the initial and final frames [worldgpt_yang2024]. GenArtist plans through tool trees [genartist], and EditAgent routes steps to general and task-specific editors and then judges parallel candidates [editagent2026]. Agent Banana retains the editing paths that pass its checks, rolls back image history and edits layers in isolation [agentbanana]. IMAGAgent corrects multi-turn edits through feedback from several VLM experts [imagagent2026]. Ge et al.’s WorldGPT learns multimodal state transitions [worldgpt_ge2024], and World Agent tests whether language models update an explicit world state from events in an ongoing narrative [worldagent2026].

Agentic video systems connect this feedback to worlds that change over time. LingBot-World v2 uses a vision-language director for semantic rules, events and environmental changes, with SAM tracking objects for interaction [lingbotworldv2]. Regions that leave its context window tend to be regenerated on return. AgiWorld updates a world state from video chunks stored with geometry in spatial memory [agiworld2026]. ATAS adds clips to scene and event memories after review and state checks [atas2026]. WM {}^{\text{MLLM}} gives MLLMs control over edits and navigation in a panorama state, and its transition videos read the endpoints of each turn.

### S8 · 2.3 Image Editing and Consistency

[原文定位](https://arxiv.org/html/2611.24193v1#S2.SS3)

Image editors such as Nano Banana and GPT-Image follow complex instructions [nanobanana, gptimage, gptimage25]. Spherical editors extend this capability to panoramas. SE360 and World-Shaper edit spherical imagery [se360, worldshaper], FocusDiff edits regions of indoor panoramas [focusdiff], and Mover360 moves, inserts and removes objects [mover360]. ZONE extracts the region that an edit changes as a layer and blends it into the source image [zone]. WM {}^{\text{MLLM}} selects the support from the source and the proposal to cover the old and new footprints of an object and their effects. It installs this region in a world that later operations navigate, revisit and edit again.

CompBench measures local, multi-object and implicit-reasoning edits [compbench]. Scene-memory benchmarks measure recovery after the camera leaves and returns [mbench, mind], while WRBench tests whether events evolve outside the view [wrbench]. WorldFoundry provides infrastructure for inference and evaluation across video, 3D, 4D and interactive world systems [worldfoundry]. We evaluate both image editing and scene recovery. Section 2.3 compares world representations, MLLM planning, object edits, exact return and edit checks.

Table 1: Capability comparison. WM {}^{\text{MLLM}} combines an MLLM planner, object edits, exact return and edit checks in one persistent world state. Rows cover video world models with memory or agentic control, an agent that edits and animates a target image, and systems with an explicit world state; solid, half and empty circles mark capabilities that the sources document, document in part or do not document ().
