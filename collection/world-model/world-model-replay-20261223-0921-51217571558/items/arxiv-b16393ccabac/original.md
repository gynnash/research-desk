---
schema_version: 1
kind: original_snapshot
title: 'Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation'
source_id: paper-0eb68627-fbf0-4f44-a922-b959475f910b
source: arXiv
authors:
- HyWorld Team
published_at: '2026-12-21'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.34622v1
captured_at: '2026-12-23T02:08:29.632214+00:00'
content_sha256: bca1a4e47b3fb0434608de7950c29232b073090629fe02056e0610eb83c18f38
coverage: full_text
research_coverage: full_text
---

# Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.34622v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.34622v1)；响应 SHA-256：`6e5ff9143176e1e696437731c296674a8fa49fc24a85312dd43a2b31ec153c2f`；抓取时间：2026-12-23T02:07:47.138661+00:00。
- [text/html](https://arxiv.org/html/2612.34622v1)；响应 SHA-256：`1aa15be5eb12c27e1095c0b23dd63f86254efe01d9cc111d14bf479139e94767`；抓取时间：2026-12-23T02:07:51.606892+00:00。

## 抽取正文

### S1 · Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation

[原文定位](https://arxiv.org/html/2612.34622v1)

Hy-World Team

Tencent*

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.34622v1#abstract1)

We introduce Hy-World 3, a multimodal world model that systematically advances Hy-World 2 toward high-resolution, large-scale, and editable 3D world generation. Generating such worlds requires connecting visual synthesis, faithful spatial representations, and goal-directed manipulation. Hy-World 3 brings these capabilities together through three complementary modules: generator, reconstructor, and composer. The generator produces panoramas and high-resolution novel views to support the creation and exploration of expansive 3D scenes. The reconstructor produces geometrically accurate and visually faithful 3D representations, providing a spatial foundation for interaction and downstream simulation. The composer uses coding agents to edit and decompose reconstructed scenes and integrate mesh assets, preparing generated environments for downstream simulation and applications. This report presents the core capabilities of Hy-World 3 and showcases applications spanning 3D world generation, interactive exploration, and agent-assisted 3D editing. By connecting visual generation, reconstruction, and agent-driven composition, Hy-World 3 takes a step toward unified world models that enable people and agents to create, explore, and reshape 3D worlds.

00footnotetext: * Hy-World team contributors are listed at the end of the report.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.34622v1#S1)

“The world is but a canvas to our imaginations.

Finer in Detail. Further in Exploration. Freer in Editing.”

Generative world models are extending visual synthesis from images and videos to environments that people and agents can explore, interact with, and reshape. Progress in this area spans several complementary directions. 3D-based world generation combines generative priors with explicit spatial representations to create persistent, renderable environments from text or sparse visual inputs [7, 8, 38, 63, 27, 58, 42, 43, 59, 36, 3, 26, 14, 35, 44, 60, 37, 40, 51, 17, 61]. Commercial systems such as Marble [56] and Echo [39] bring these capabilities to multimodal world creation and editing, while Atlas [55] integrates camera-controlled generation, spatial reconstruction, and simulation within a shared spatial context.

Recent programmatic variants use large language model (LLM)-powered coding agents [32, 2] to construct and modify explicit 3D scenes.

In parallel, interactive video-based world generation synthesizes streams of visual observations conditioned on user actions or camera motion, allowing users to explore and interact with environments as they are generated. Representative model families include Genie [4, 33, 10], Matrix-Game [13, 34], WorldPlay [41, 65], LingBot-World [45, 9], and HappyOyster [12]. Other work advances interactive control, long-term scene consistency, and efficient long-horizon generation [6, 48, 11, 25, 31, 21, 68, 15, 1, 22, 57, 16, 64, 54].

Hybrid approaches [5, 19, 18, 66] connect programmable world construction with generative video rendering: coding agents or engines maintain the world state and its rules, while video models synthesize visual observations from coarse scene representations. These developments increasingly connect visual synthesis, explicit spatial structure, and programmable control. Our previous work, Hy-World 2 [44], focused on the 3D-based paradigm, unifying multimodal generation and reconstruction to create persistent, navigable 3D scenes.

Building on this foundation, we introduce Hy-World 3, a multimodal world model for high-resolution, large-scale, and editable 3D world generation.

Given a text prompt, one or more reference images, or a panorama, Hy-World 3 generates a navigable 3D scene with a 3D Gaussian Splatting (3DGS) representation [24].

Compared with Hy-World 2, it offers finer visual detail, larger explorable environments, and more accurate geometry, producing 3D scenes suited to production workflows.

Alongside these improvements, we systematically explore the editable potential of generated worlds through scene completion, local editing, scene stitching, and joint modeling with coding agents. This extends the role of a generated scene from a navigable result to a reusable asset that users can iteratively complete, compose, and adapt to downstream tasks.

We organize Hy-World 3 around three complementary modules: generator, reconstructor, and composer.

The generator produces panoramas and synthesizes novel perspective and panoramic views, providing visual observations for scene generation, expansion, and editing.

The reconstructor recovers accurate scene geometry through feed-forward reconstruction, building on advances in learned visual geometry [49, 28, 30, 50, 52, 23, 53, 29], and then applies a novel 3DGS optimization scheme tailored to generated observations to produce clean, explorable scenes.

The composer uses coding agents to translate user intent into executable operations on generated 3DGS scenes, chiefly decomposing a scene into a clean background and independently manipulable objects and replacing these objects with mesh assets.

By combining Gaussian splats with mesh assets, the composer supports joint scene modeling for downstream simulation and application pipelines.

Together, these modules connect visual imagination, geometric grounding, and programmable world authoring.

In pairwise human evaluations of panorama generation, raters prefer Hy-World 3 over Marble 1.1-Plus [56] and Hy-World 2.1 [20], an upgraded release of Hy-World 2. For explorable 3D worlds, Hy-World 3 achieves the highest mean rating across all five evaluation dimensions among the four methods, which also include Lyra 2.0 [37]. The largest gains over Hy-World 2.1 are in visual and texture quality and 3D geometric quality.

We further showcase diverse applications spanning interactive exploration, scene completion and composition, and agent-assisted editing of Gaussian splats and meshes.

These applications demonstrate how the capabilities of Hy-World 3 work together in practical workflows, highlighting its potential to support game development, environment creation for embodied AI, and VR experiences.

### S4 · 2 Hy-World 3 Overview

[原文定位](https://arxiv.org/html/2612.34622v1#S2)

Figure 1: Overview of Hy-World 3.

Given a text prompt, reference image(s), or a panorama, the generator provides visual observations through panorama generation and novel view synthesis. The reconstructor converts these observations into a navigable 3DGS scene, and the composer edits and combines Gaussian splats and mesh assets under user instructions.

Hy-World 3 accepts a text prompt, one or more reference images, or a panorama as input and produces a navigable 3DGS scene that supports further authoring with mesh assets, as shown in Figure 1.

The framework connects visual observation generation, geometric reconstruction, and agent-assisted scene composition through three complementary modules: generator, reconstructor, and composer.

### S5 · Panorama Generation.

[原文定位](https://arxiv.org/html/2612.34622v1#S2.SS1.SSS0.Px1)

Building upon our previous panorama generation works [43, 44, 69], we further scale up training with high-quality panoramic data. Our panorama generation model supports conditioning on a text prompt or single/multiple reference image(s), and generates panoramas at 8K resolution. These panoramas provide detailed visual observations for world initialization and subsequent novel view synthesis.

### S6 · Perspective & Panoramic Novel View Synthesis.

[原文定位](https://arxiv.org/html/2612.34622v1#S2.SS1.SSS0.Px2)

We extend the WorldStereo series [67, 44] into a unified system for both perspective and panoramic novel view synthesis. The model supports diverse 3D conditions, including Gaussian splats, depth maps, and camera parameters. This flexibility enables efficient scene expansion as well as local completion and editing.

Figure 2: Temporal RoPE vs. camera-indexed RoPE.

On a trajectory that loops back to an observed region (left), temporal RoPE places c_{0} and c_{3} three slots apart merely because they are generated at different times. Camera-indexed RoPE encodes each frame by its 6-D camera pose, so views close in physical space stay close in positional encoding. The video model is smoothly transferred from the former to the latter by annealing \alpha from 0 to 1.

The core of our novel view synthesis model lies in transferring a pre-trained video diffusion model to this task.

A video model orders its frames with temporal RoPE, which encodes when a frame appears in the sequence, whereas novel view synthesis is concerned with where each view is observed.

We therefore replace the temporal index of each frame with a camera-indexed position derived from its 6-D camera pose, i.e., the camera position (x,y,z) and the viewing direction, as illustrated in Figure 2.

To retain the pre-trained video priors, the transfer follows a smooth annealing schedule:

p_{i}=(1-\alpha)\,t_{i}+\alpha\,c_{i},

(1)

where t_{i} is the original temporal position of the i -th frame, c_{i} is its camera-indexed position, and \alpha is gradually annealed from 0 to 1 during training.

This simple change brings three advantages.

(1) Native spatial memory: frames that are physically close are also close in positional encoding, so a revisited region naturally attends to its earlier observations, no matter how far apart they are in generation order.

(2) Long-horizon extrapolation: camera-indexed positions depend on the camera pose and do not grow with the number of frames generated. This supports the long rollouts used to distill the model into a real-time autoregressive generator. In internal tests, we generated continuous sequences of more than 1,200 frames.

(3) Large viewpoint changes and unordered generation: since positions follow camera geometry rather than frame order, the model naturally adapts to large camera rotations and to views generated in arbitrary order.

Beyond scene construction, Hy-World 3 also supports real-time video generation within the final 3DGS scene. Using this scene as a persistent spatial reference, the model generates video autoregressively while maintaining 3D consistency and spatial memory throughout exploration (Section 4.4).

### S7 · Feed-Forward Reconstruction.

[原文定位](https://arxiv.org/html/2612.34622v1#S2.SS2.SSS0.Px1)

We extend our previous work [30, 44, 62, 53, 29] to support flexible reconstruction from both perspective and panoramic observations. The model retains the ability to jointly predict camera poses, depth maps, point clouds, and Gaussian splats in a single forward pass. It also accommodates partially conditioned reconstruction, using available geometric priors such as known camera poses and partial depth maps. This flexibility allows the same model to readily support generative scene reconstruction and local editing, converting newly generated or edited observations into 3D geometry while incorporating available scene constraints.

### S8 · 3DGS Optimization.

[原文定位](https://arxiv.org/html/2612.34622v1#S2.SS2.SSS0.Px2)

Generative observations carry slight inconsistencies across views, so the raw reconstructed Gaussian splats are not directly explorable. We therefore apply a 3DGS optimization scheme tailored to generative reconstruction, which reconciles these inconsistencies to produce stable structure and clean texture.

Figure 3: Direct optimization vs. reference-guided refinement.

Fitting 3DGS directly to generated views as ground truth with random updates introduces conflicting gradients, causing ghosting and blur (top). Instead, we initialize with feed-forward GS and use generated views only as references for a restoration model, stitching the restored views at each location into a panorama the scene fully absorbs before moving to the next location, yielding sharper, more consistent reconstruction (bottom).

The core of our 3DGS optimization lies in decoupling raw generated views from direct pixel-level supervision.

Standard 3DGS fitting treats input views as pixel-accurate ground truth, whereas generated views are inherently imperfect observations with subtle geometric and appearance discrepancies across viewpoints.

Rather than directly fitting these conflicting views from scratch, we first initialize a structured, surface-aligned scene via feed-forward GS prediction, and then use the generated views solely as appearance references for an internal GS restoration model, as illustrated in Figure 3.

The scene is then refined location by location.

At each location k , we render the current 3DGS scene \mathcal{G} from N non-overlapping perspective viewpoints \{\pi_{k,j}\}_{j=1}^{N} , restore each rendering conditioned on a nearby generated reference I_{k,j}^{\mathrm{ref}} , and stitch the restored views into a single panorama:

\hat{P}_{k}=\operatorname{Stitch}\!\left(\left\{\mathcal{F}\!\left(\operatorname{Render}(\mathcal{G},\pi_{k,j}),\,I_{k,j}^{\mathrm{ref}}\right)\right\}_{j=1}^{N}\right),

(2)

where \mathcal{F} denotes the reference-conditioned GS restoration model.

Since the views do not overlap, each direction is restored exactly once, and \hat{P}_{k} forms a conflict-free target that serves as the exclusive supervision at location k .

We optimize \mathcal{G} against \hat{P}_{k} for multiple iterations until the scene fully absorbs the visual information at location k , and only then move to location k+1 , whose renderings, and hence restorations, already build upon the refined scene.

This design brings three advantages.

(1) Conflict-free detail preservation: because raw generated views never enter pixel-level 3DGS losses directly, cross-view discrepancies do not average out fine textures or induce duplicated surfaces, while the reference conditioning preserves the intended visual style and local detail.

(2) Strong geometric initialization: starting from feed-forward GS prediction provides clean, surface-aligned primitives from the outset, reducing initial rendering degradation and stabilizing subsequent refinement.

(3) Progressive cross-view coherence: since each panorama is restored from renderings of the shared 3DGS scene and fully consolidated before moving on, newly refined regions naturally inform subsequent viewpoints, maintaining persistent consistency across exploration and revisits.

For local updates, the modified region is optimized against the existing scene rather than in isolation. Additional geometric constraints anchor the updated splats to their surroundings, preserving 3D consistency and visual coherence across the boundary.

In addition to the optimized 3DGS scene, the reconstructor exports a mesh of the scene geometry as part of its final output, which serves as global collision geometry for downstream interaction.

Figure 4: Composer workflow.

The pipeline reconstructs a clean 3DGS background, uses a geometric proxy to constrain the placement of textured object meshes, and exports the appearance-calibrated result as an editable Blender scene.

### S9 · 2.3 Composer

[原文定位](https://arxiv.org/html/2612.34622v1#S2.SS3)

The composer converts reconstructed scenes into simulation-ready assets. While Hy-World 3 produces a high-fidelity 3DGS scene together with a global collision mesh, the scene still lacks the fine-grained, interactive mesh assets that downstream simulation requires. We therefore develop a scene-editing harness that exposes the scene to mainstream coding agents [2, 32] through a scriptable interface.

### S10 · Agent-Assisted Scene Composition.

[原文定位](https://arxiv.org/html/2612.34622v1#S2.SS3.SSS0.Px1)

Within this harness, the agent works in a closed loop: it writes and executes scene-specific scripts, renders the results from the reference cameras, and revises the scripts until the renders agree with the reference observations. As illustrated in Figure 4, this loop drives three successive stages.

•

Background reconstruction. The agent first aligns the reference panoramas and camera poses in a common coordinate frame and recovers the metric scale from estimated depth and reference geometry. It then prompts a unified multimodal model, which couples visual understanding with native image generation, to decompose each panorama into a clean background panorama, with occluded regions plausibly completed, and a reference sheet of the isolated foreground objects. The background panoramas are passed through the Hy-World 3 reconstruction pipeline to obtain a clean background 3DGS together with its background mesh, which can assist object placement and shadow rendering. Based on this mesh, the agent constructs a geometric proxy, a layout of parameterized primitives each defined in its own local frame, and verifies that its multi-view renders remain consistent with those of the mesh and with the rendered depth.

•

Asset replacement and placement. Hy3D [46] converts each isolated object into a textured mesh. The agent transforms each mesh into the background coordinate frame, accounting for any pose already baked into its vertices, and renders RGB and instance-ID images from the reference cameras. Matching visible silhouettes and reliable landmarks against the reference panoramas, it refines the translation, orientation, and scale of the mesh within a bounded neighborhood of its initial placement. The proxy keeps this refinement physically plausible: every object must be supported by or attached to the background, and no object may interpenetrate the proxy or other assets. Renders from auxiliary views further expose floating or intersecting objects. Meshes that need simplification are repaired before decimation, with their UV parameterization preserved.

•

Appearance calibration and export. The agent estimates a light source from the input images and simulates the shadows on the meshes under this light. At render time, these shadows are projected onto the corresponding 3DGS regions to shade them, so that the inserted assets and the background are lit consistently. The composed scene is exported as an editable Blender scene that retains the background 3DGS, the proxy geometry, and the individual assets together with their identifiers, final transforms, and support relationships.

The resulting scene allows each asset to be edited independently, which underlies the scene decomposition and asset replacement application in Section 4.2.

### S11 · Evaluation Setup.

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS0.SSS0.Px1)

We compare Hy-World 3 with three representative world generation systems: the commercial system Marble 1.1-Plus [56], the recent research system Lyra 2.0 [37], and our previous scene generation system Hy-World 2.1 [20].

Since Lyra 2.0 generates 3D scenes without producing an intermediate panorama, it is included only in the evaluation of explorable 3D worlds (Sec. 3.2), whereas the panorama evaluation (Sec. 3.1) compares Hy-World 3 with Marble 1.1-Plus and Hy-World 2.1.

All methods receive the same inputs and are evaluated under a unified protocol.

Figure 5: Composition of our evaluation benchmark. The inner ring shows visual style and the outer ring shows scene type.

### S12 · Benchmark.

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS0.SSS0.Px2)

Our benchmark consists of 200 scenes spanning diverse visual styles and scene types, as summarized in Figure 5. Photorealistic scenes form the largest share (43.5%), followed by sci-fi and fantasy CG (21.0%), painterly and illustrative (14.0%), 3D stylized CG (10.0%), anime (9.0%), and watercolor (2.5%). Across scene types, outdoor scenes account for 58.0%, with the remaining 42.0% indoor. This composition lets Hy-World 3 be assessed on both large-scale environments and complex, static medium-scale spaces, rather than on a single scene regime. The benchmark was constructed by an independent third party to ensure a fair comparison across all methods.

### S13 · 3.1 Evaluation of Panorama Generation

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS1)

Figure 6: Human evaluation of panorama generation. (a) Per-dimension GSB distribution under scene-level majority voting, where Ours better / Tie / Ours worse compare the ordinal grade of Hy-World 3 with that of each baseline. (b) Per-dimension mean scores on the 1–5 scale, where \Delta denotes the difference over the baseline. As grades are assigned per pairwise comparison, the scores of Hy-World 3 are computed separately against each baseline. The overall preference, decided by a holistic vote per scene, is 83.0% against Marble 1.1-Plus and 94.0% against Hy-World 2.1.

### S14 · Evaluation Metrics.

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS1.SSS0.Px1)

Panorama quality is evaluated solely by human study, conducted by an independent third-party evaluation institution, since automatic metrics do not adequately capture the seamlessness and spatial plausibility of a 360^{\circ} panorama. Following a pairwise protocol, raters compare two panoramas generated from the same input across the benchmark scenes, scoring each result on four dimensions:

•

Input adherence: input fidelity, style coherence, and shading continuity;

•

Geometric consistency: seamlessness, horizon straightness, and spatial plausibility;

•

Detail and image quality: texture sharpness, edge fidelity, and absence of artifacts;

•

Overall aesthetics: realism, composition, and absence of an AI-generated look.

Each dimension is rated on a five-level ordinal scale—poor, fair, average, good, and excellent—which we map to 1 – 5 for aggregation. Raters also cast an overall preference, and both the per-dimension verdict and the overall preference of a scene are decided by majority vote. We report the scene-level win rate, the per-dimension win/tie/loss split, and the per-dimension mean scores.

### S15 · Results & Analysis.

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS1.SSS0.Px2)

Figure 6 shows that Hy-World 3 is preferred over both competitors by a wide margin, with the perceptual dimensions carrying most of that preference. On image quality and overall aesthetics, our panoramas win in a clear majority of scenes and reach or approach the good level, while both competitors remain clearly below it.

Input adherence behaves similarly, with its lead larger against Hy-World 2.1 than against Marble 1.1-Plus, where ties are in fact the most frequent outcome—both models already follow the given condition well, so the difference lies mainly in whether the newly synthesized regions are coherent to the user inputs.

Geometric consistency is the dimension where our margin is narrowest and where Hy-World 3 receives its lowest scores, though our panoramas still win more scenes than they lose.

Figure 7 illustrates these visual differences in both outdoor and indoor scenes. Hy-World 3 more faithfully preserves the visual style of the input image across the generated panorama, from photorealistic imagery to ink-wash painting and other stylized illustrations. In the village example, Hy-World 3 extends the central row of houses into distinct side views with trees, fences, and a wooden cart. In the bedroom, the perspective views show fine details in the bedding and shelving while maintaining the warm lighting of the panorama.

Figure 7: Qualitative comparison of panorama generation. For each scene, we show the panoramas generated by Marble 1.1-Plus [56], Hy-World 2.1 [20], and Hy-World 3, along with three perspective views from each panorama.

### S16 · 3.2 Evaluation of Explorable 3D Worlds

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS2)

Figure 8: Human evaluation of explorable 3D worlds. Each panel ranks methods by mean rating on a five-point scale. The vertical axes span 1–4, with a dashed line at the scale midpoint of 3. The overall mean weights the five dimensions equally.

### S17 · Evaluation Metrics.

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS2.SSS0.Px1)

As in the panorama evaluation, the study is conducted by an independent third-party evaluation institution, and all raters have professional backgrounds in game art. They explore the worlds generated from the same reference image and score each method on five dimensions:

•

Input adherence: preservation of scene content, object attributes, visual style, and the spatial relationships, proportions, and layout in the reference image;

•

3D geometric quality: structural plausibility and continuity under viewpoint changes, assessed separately for nearby objects and distant backgrounds, including deformation, floating geometry, holes, and visible seams;

•

3D visual and texture quality: texture clarity and completeness, color and material fidelity, coherent lighting and shadows, and absence of rendering artifacts;

•

Spatial explorability: the extent and depth of the navigable space, freedom of movement and viewing direction, and the ability to explore beyond the input viewpoint;

•

Scene aesthetics: composition, spatial organization, content richness, and visual appeal.

Each dimension is rated on a five-point ordinal scale from very dissatisfied (1) to very satisfied (5). We report the mean per dimension and an overall mean that weights the five dimensions equally.

### S18 · Results & Analysis.

[原文定位](https://arxiv.org/html/2612.34622v1#S3.SS2.SSS0.Px2)

Figure 8 compares Hy-World 3 with Lyra 2.0 [37], Marble 1.1-Plus [56], and Hy-World 2.1 [20]. Hy-World 3 achieves the highest mean rating across all five evaluation dimensions. Its largest gains over Hy-World 2.1 are in visual and texture quality (+0.51) and 3D geometric quality (+0.37). Compared with Marble 1.1-Plus, the largest gain is in input adherence (+0.59). Hy-World 3 is also the only evaluated method to achieve an overall mean score above 3.0 on the five-point rating scale, scoring 3.07 compared with 2.71 for Hy-World 2.1, 2.67 for Marble 1.1-Plus, and 1.50 for Lyra 2.0. Geometric quality remains the lowest-rated dimension for Hy-World 3 (2.66).

Across the indoor and outdoor examples in Figure 9, Hy-World 3 consistently improves on Hy-World 2.1, producing sharper textures and more accurate scene geometry while expanding the area that can be explored. Compared with Marble 1.1-Plus, Hy-World 3 also tends to produce more complete scene geometry and finer texture detail.

Figure 10 shows that Hy-World 3 supports exploration across indoor and outdoor scenes of varying complexity, from compact rooms with simple layouts to larger environments with multiple connected areas. The routes span a range of spatial scales and reveal parts of each scene beyond the input view.

Figure 9: Qualitative comparison of generated 3D worlds. Each scene group shows five approximately matched viewpoints, with Marble 1.1-Plus [56], Hy-World 2.1 [20], and Hy-World 3 (ours) from top to bottom. Images are cropped to a common 16:9 aspect ratio.

Figure 10: Exploration of 3D worlds generated by Hy-World 3. For each scene, we show the input image (left), eight views along the camera route in reading order (center), and the route on a top-down rendering of the generated 3DGS scene (right). Numbered stops correspond to the rendered views.

### S19 · 4.1 3DGS World Extension and Editing

[原文定位](https://arxiv.org/html/2612.34622v1#S4.SS1)

Hy-World 3 supports local extension and editing of 3DGS scenes. Given a user-selected region, the system incrementally reconstructs the affected area to complete missing structures, add objects, or remove unwanted content, as illustrated in Figure 11. These operations preserve the surrounding environment, enabling users to expand and refine a world without rebuilding the entire scene.

Figure 11: Results of world extension and editing. The rows show extension, addition, and removal. For each example, the left two columns show two views before modification, and the right two columns show the corresponding views afterward.

### S20 · 4.2 Scene Decomposition and Asset Replacement

[原文定位](https://arxiv.org/html/2612.34622v1#S4.SS2)

Using the composer described in Section 2.3, Hy-World 3 disentangles foreground objects from a 3DGS scene and replaces them with editable meshes generated by Hy3D [46], while retaining the background Gaussians. Users can then select any mesh and interactively translate, rotate, rescale, or replace it, as illustrated in Figure 12. Shadows simulated under the estimated scene lighting are projected onto the surrounding 3DGS, keeping the edited assets visually grounded in the scene.

Figure 12: Results of scene decomposition and asset replacement. Each scene shows the reference panorama (left) and three paired views before and after editing. All foreground objects are replaced with meshes, while the background remains in 3DGS. Users select individual meshes for translation, rotation, scaling, or replacement.

### S21 · 4.3 Scene Generation and Composition from 3D Blockouts

[原文定位](https://arxiv.org/html/2612.34622v1#S4.SS3)

To give users control over the structure of a generated world, Hy-World 3 uses a coding agent to plan a 3D blockout that specifies the overall layout, object placement and relative scale, and how different spaces connect. As shown in Figure 13, the layout guides panorama generation alongside the agent’s descriptions of scene content, object attributes, and visual style. Depth maps rendered from the blockout then condition novel view synthesis and 3DGS reconstruction, helping the rendered views and reconstructed scene follow the planned geometry.

Hy-World 3 also supports composing multiple scenes into a single navigable world. Users can arrange and connect rooms in different configurations or join indoor and outdoor spaces within the same environment.

Figure 13: Scene generation and composition from 3D blockouts. Overall layout and connected spaces, panorama generation, 3DGS reconstruction, and matched 3DGS renderings are shown for indoor and indoor–outdoor scenes.

### S22 · 4.4 Real-Time Interactive Exploration

[原文定位](https://arxiv.org/html/2612.34622v1#S4.SS4)

Although the reconstructed 3DGS world supports exploration over a large area, parts of complex scenes can remain unobserved, and fine detail can degrade at extreme viewing angles. Generative exploration uses the 3DGS scene as a persistent spatial reference to synthesize plausible content in unobserved regions and restore detail where direct rendering degrades.

We distill the novel view synthesis model in Section 2.1 into a real-time autoregressive generator that synthesizes views along a user-controlled trajectory. The 3DGS reference anchors each frame to the scene, while camera-indexed positions help the model attend to earlier observations of the same location. Figure 14 shows two rollouts through a classroom and a town square. In both examples, the view matches the initial observation when the camera returns to its starting point.

Figure 14: Real-time interactive exploration in 3DGS scenes generated by Hy-World 3. Each scene shows 16 frames sampled from a single long autoregressive rollout, with their frame indices marked on the timeline below. Frames outlined in orange revisit the starting location and remain consistent with the initial observation.

### S23 · 4.5 Game Development

[原文定位](https://arxiv.org/html/2612.34622v1#S4.SS5)

Hy-World 3 provides explorable 3DGS environments for low-cost game prototyping with Hy4 [47] and Hy3D [46]. Hy3D generates mesh characters and props, while Hy4 implements character control, combat, and interaction logic and integrates the assets into playable demos. Supplying environments and objects directly reduces the coding agent’s workload in constructing game content and the associated iteration overhead, allowing Hy4 to focus on developing game mechanics. Figure 15 shows five gameplay examples: third-person exploration and interaction, a boss battle, first-person shooting, third-person magic combat, and a strategy role-playing game (SRPG). We will release the game development code and 3DGS scene integration to the community.

### S24 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.34622v1#S5)

We presented Hy-World 3, a multimodal world model for high-resolution, large-scale, and editable 3D world generation. Its generator, reconstructor, and composer connect panorama generation and novel view synthesis, reference-guided 3DGS reconstruction, and agent-assisted composition with mesh assets within a persistent 3DGS representation. In third-party human evaluations, Hy-World 3 is preferred over Marble 1.1-Plus and Hy-World 2.1 in panorama generation, and its explorable 3D worlds receive the highest mean ratings across all five dimensions. Building on these capabilities, it supports world extension and editing, scene decomposition and asset replacement, blockout-guided scene composition, real-time interactive exploration, and game development. Geometric quality, the lowest-rated dimension for Hy-World 3, is the main direction for future improvement, together with broader use in embodied AI environments and VR experiences.

Figure 15: Game development with Hy4, Hy3D, and Hy-World 3. Two representative gameplay frames are shown for each example: (a) third-person exploration and interaction, (b) a boss battle, (c) first-person shooting, (d) third-person magic combat, and (e) a strategy role-playing game (SRPG), showing grid-based movement planning (left) and target selection with combat prediction (right). Hy-World 3 supplies the 3DGS environments, Hy3D generates mesh characters and props, and Hy4 implements gameplay logic and integrates the assets.

### S25 · Contribution *

[原文定位](https://arxiv.org/html/2612.34622v1#Sx1)

††footnotetext: * in Alphabetical Order by First Name.

Project Lead

Chunchao Guo, Tengfei Wang, Chenjie Cao

Core Contributors (Alphabetical Order)

Chenjie Cao, Junta Wu, Tengfei Wang, Xuhui Zuo, Yisu Zhang, Yuning Gong, Zhenwei Wang

Contributors (Alphabetical Order)

Engineering & Infra:

Coopers Li, Fan Yang, Jianchen Zhu, Jinhao Zhang, Key Zhang, Pengfei Wang, Penghao Zhao, Wangchen Qin, Xiang Yuan, Yifu Sun, Yuanbo Peng, Yuxue Yang, Yuyang Yin

Data & Evaluation:

Hang Cao, Jiaxin Lin, Lifu Wang, Peng He, Rui Chen, Rui Shao, Yi Sun, Yifei Tang, Yihang Lian, Yonghao Tan

Sponsor

Yonglong Tian

### S26 · References

[原文定位](https://arxiv.org/html/2612.34622v1#bib)

[1]

AlayaWorld Team, K. Zhang, C. Li, Y. Zhan, Y. Ge, Y. Yin, J. Tan, K. He, L. Fan, R. Liu, X. Xu, X. Chu, Z. Li, Z. Lin, Z. Wang, Z. Meng, and Z. Gao (2026)

AlayaWorld: long-horizon and playable video world generation.

arXiv preprint arXiv:2607.06291.

External Links: 2607.06291,

Link

Cited by: §1.

[2]

Anthropic (2026)

Introducing Claude Opus 5.5.

Note: https://www.anthropic.com/claude-opus-5-5Official model announcement, September 22, 2026. Accessed: 2026-10-20

External Links: Link

Cited by: §1,

§2.3.

[3]

S. Bahmani, T. Shen, J. Ren, J. Huang, Y. Jiang, H. Turki, A. Tagliasacchi, D. B. Lindell, Z. Gojcic, S. Fidler, H. Ling, J. Gao, and X. Ren (2026)

Lyra: generative 3D scene reconstruction via video diffusion model self-distillation.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §1.

[4]

J. Bruce, M. D. Dennis, A. Edwards, J. Parker-Holder, Y. Shi, E. Hughes, M. Lai, A. Mavalankar, R. Steigerwald, C. Apps, et al. (2024)

Genie: generative interactive environments.

In Forty-first International Conference on Machine Learning,

Cited by: §1.

[5]

Y. Chen, G. Lin, and C. Zhang (2026)

Code World Model: coding agent as world brain.

Note: arXiv preprint arXiv:2608.25927

External Links: 2608.25927,

Document,

Link

Cited by: §1.

[6]

Decart and Etched (2024)

Oasis: a universe in a transformer.

Note: https://oasis-model.github.io/Official model announcement, October 31, 2024

External Links: Link

Cited by: §1.

[7]

R. Fridman, A. Abecasis, Y. Kasten, and T. Dekel (2023)

SceneScape: text-driven consistent scene generation.

In Advances in Neural Information Processing Systems,

Vol. 36, pp. 39897–39914.

External Links: Link

Cited by: §1.

[8]

R. Gao, A. Holynski, P. Henzler, A. Brussee, R. M. Brualla, P. P. Srinivasan, J. T. Barron, and B. Poole (2024)

CAT3D: create anything in 3D with multi-view diffusion models.

In The Thirty-eighth Annual Conference on Neural Information Processing Systems,

External Links: Link

Cited by: §1.

[9]

Z. Gao, Q. Wang, J. Zhu, J. Chen, Z. Liu, Q. Bai, J. Wang, Y. Yuan, H. Wang, Y. Lu, K. L. Cheng, H. Zhang, J. Gao, T. Feng, Y. Liu, Y. Yao, Y. Xu, X. Zhu, Y. Shen, and H. Ouyang (2026)

Infinite worlds with versatile interactions.

arXiv preprint arXiv:2607.07534.

External Links: 2607.07534,

Link

Cited by: §1.

[10]

Google DeepMind (2025)

Genie 3: a new frontier for world models.

Note: https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/Blog post, August 5, 2025

Cited by: §1.

[11]

J. Guo, Y. Ye, T. He, H. Wu, Y. Jiang, T. Pearce, and J. Bian (2025)

Mineworld: a real-time and open-source interactive world model on minecraft.

arXiv preprint arXiv:2504.08388.

Cited by: §1.

[12]

Happy Oyster (2026)

Happy Oyster: real-time world model for interactive creation.

Note: https://www.happyoyster.com/Official model website. Accessed: 2026-10-20

External Links: Link

Cited by: §1.

[13]

X. He, C. Peng, Z. Liu, B. Wang, Y. Zhang, Q. Cui, F. Kang, B. Jiang, M. An, Y. Ren, et al. (2025)

Matrix-game 2.0: an open-source, real-time, and streaming interactive world model.

arXiv preprint arXiv:2508.13009.

Cited by: §1.

[14]

L. Höllein and M. Nießner (2026)

World reconstruction from inconsistent views.

In European Conference on Computer Vision (ECCV),

pp. 316–335.

External Links: Link

Cited by: §1.

[15]

A. Hu, V. Volhejn, A. Ramanana Rahary, C. Mulder, A. Makkar, A. Liao, A. Royer, M. Orsini, A. Jelley, E. Alonso, F. Laurent, F. Norén, J. Swingos, J. Hünermann, K. Rollins, L. Hosseini, M. Le Cauchois, M. Peter, P. de Witte, T. Brown, V. Micheli, M. Böhle, G. de Marmiesse, V. Sharmanska, L. Specia, M. Black, and P. Pérez (2026)

MIRA: multiplayer interactive world models with representation autoencoders.

arXiv:2607.05352.

External Links: 2607.05352,

Link

Cited by: §1.

[16]

J. Huang, G. Fang, S. Qian, X. Kong, Z. Zhao, W. Huang, Y. Du, Z. Zhang, J. Cui, Y. Gu, Y. Chen, X. Hu, T. He, S. Shi, Z. Tian, X. Wang, M. Z. Shou, and L. Jiang (2026)

SolarWM: open data and scalable training for long-horizon video world models.

arXiv preprint arXiv:2609.02886.

External Links: 2609.02886,

Link

Cited by: §1.

[17]

T. Huang, W. Zheng, T. Wang, Y. Liu, Z. Wang, J. Wu, J. Jiang, H. Li, R. W. H. Lau, W. Zuo, and C. Guo (2025)

Voyager: long-range and world-consistent video diffusion for explorable 3D scene generation.

ACM Transactions on Graphics 44 (6), pp. 245:1–245:15.

External Links: Document,

Link

Cited by: §1.

[18]

Z. Huang, T. Xu, C. Peng, C. Zhang, Z. Zheng, Y. Song, Z. Gu, Z. Yu, P. Wang, and Y. Cao (2026)

EdenLive: real-time generative rendering from any visual reference.

External Links: Link

Cited by: §1.

[19]

Z. Huang, G. Lin, J. Lin, Y. Huang, R. Yu, M. Niu, S. Yang, Y. Liu, Y. Chuang, K. Zhang, and Z. Wang (2026)

Programmable world model.

arXiv preprint arXiv:2609.10540.

External Links: 2609.10540,

Link

Cited by: §1.

[20]

Hy-World Team (2026)

Hy-World 2.1: scene-to-3D generation.

Note: https://3d.hunyuan.tencent.com/sceneTo3DOfficial service. Accessed: 2026-10-21

External Links: Link

Cited by: §1,

Figure 7,

Figure 7,

Figure 9,

Figure 9,

§3,

§3.2.

[21]

InSpatio Team, D. Shen, G. Zhang, H. Liu, H. Ji, H. Bao, H. Zhai, J. Liu, J. Guo, N. Wang, S. Pan, W. Pan, W. Xie, X. Liu, X. Xiang, X. Zhang, X. Chen, Y. Wang, Y. Chen, Z. Fan, Z. Le, Z. Ye, and Z. Zhao (2026)

INSPATIO-WORLD: a real-time 4D world simulator via spatiotemporal autoregressive modeling.

arXiv preprint arXiv:2604.07209.

External Links: 2604.07209,

Link

Cited by: §1.

[22]

F. Jiang, Z. Sun, M. Wang, Z. Zhu, C. Wang, Y. Zhang, W. Liu, Y. Wang, X. Zheng, R. Sun, J. Ni, H. Pan, Z. Sun, F. Yu, Z. Ge, M. Du, N. Fan, M. Sun, Y. Liu, Yongchang, Y. Zhu, J. Wang, N. Ying, Y. Xuan, D. Yang, Z. Liu, Z. Gao, T. Xu, J. Sui, W. Yang, J. Lai, S. Liu, Y. Liu, Z. Zhou, Y. Peng, D. Cao, K. Sheng, Y. Cai, F. Lu, M. Xu, and N. Guo (2026)

ABot-World-0: infinite interactive world rollout on a single desktop GPU.

arXiv preprint arXiv:2607.19191.

External Links: 2607.19191,

Link

Cited by: §1.

[23]

Y. Jiang, T. Wang, Z. Wang, C. Cao, J. Wu, W. Luo, W. Hu, J. Gao, and C. Guo (2026)

OmniX: any-view and any-time 4D reconstruction via feed-forward trajectory fields.

In Proceedings of the European Conference on Computer Vision (ECCV),

pp. 313–331.

External Links: Document

Cited by: §1.

[24]

B. Kerbl, G. Kopanas, T. Leimkühler, and G. Drettakis (2023)

3D Gaussian Splatting for real-time radiance field rendering.

ACM Transactions on Graphics 42 (4).

Cited by: §1.

[25]

J. Li, J. Tang, Z. Xu, L. Wu, Y. Zhou, S. Shao, T. Yu, Z. Cao, and Q. Lu (2025)

Hunyuan-gamecraft: high-dynamic interactive game video generation with hybrid history condition.

arXiv preprint arXiv:2506.17201.

Cited by: §1.

[26]

X. Li, T. Wang, Z. Gu, S. Zhang, C. Guo, and L. Cao (2026)

FlashWorld: high-quality 3D scene generation within seconds.

In The Fourteenth International Conference on Learning Representations,

Cited by: §1.

[27]

H. Liang, J. Cao, V. Goel, G. Qian, S. Korolev, D. Terzopoulos, K. N. Plataniotis, S. Tulyakov, and J. Ren (2025)

Wonderland: navigating 3D scenes from a single image.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 798–810.

External Links: Link

Cited by: §1.

[28]

H. Lin, S. Chen, J. Liew, D. Y. Chen, Z. Li, G. Shi, J. Feng, and B. Kang (2025)

Depth anything 3: recovering the visual space from any views.

arXiv preprint arXiv:2511.10647.

Cited by: §1.

[29]

Y. Liu, Z. Wang, Y. Guo, P. Wang, C. Cao, J. Wu, P. Zhao, J. Zhang, J. Peng, T. Wang, C. Guo, and Z. Zhang (2026)

Delta3R: delta memory for streaming 3D reconstruction.

Note: arXiv preprint arXiv:2612.31363

External Links: 2612.31363,

Link

Cited by: §1,

§2.2.

[30]

Y. Liu, Z. Min, Z. Wang, J. Wu, T. Wang, Y. Yuan, Y. Luo, and C. Guo (2025)

WorldMirror: universal 3D world reconstruction with any-prior prompting.

arXiv preprint arXiv:2510.10726.

Cited by: §1,

§2.2.

[31]

X. Mao, Z. Li, C. Li, X. Xu, K. Ying, and K. Zhang (2026)

Yume1.5: a text-controlled interactive world generation model.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 7752–7761.

External Links: Link

Cited by: §1.

[32]

OpenAI (2026)

GPT-6 Astra model.

Note: https://developers.openai.com/api/docs/models/gpt-6-astraOfficial model documentation. Accessed: 2026-10-20

External Links: Link

Cited by: §1,

§2.3.

[33]

J. Parker-Holder, P. Ball, J. Bruce, V. Dasagi, K. Holsheimer, C. Kaplanis, A. Moufarek, G. Scully, J. Shar, J. Shi, et al. (2024)

Genie 2: a large-scale foundation world model.

Note: https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/Official model announcement, December 4, 2024

External Links: Link

Cited by: §1.

[34]

R. Qian, Z. Wang, J. Zhang, K. Zou, W. Yu, J. Li, Z. Liu, Y. Li, F. Kang, K. Huang, M. An, H. Zhang, B. Jiang, J. Wang, H. Sun, Y. Liu, and Y. Li (2026)

Matrix-Game 3.5: enhancing real-time streaming interactive world models with patch memory.

arXiv preprint arXiv:2608.29910.

External Links: 2608.29910,

Link

Cited by: §1.

[35]

M. Schneider and A. Dai (2026)

WorldMesh: generating navigable multi-room 3D scenes via mesh-conditioned image diffusion.

In European Conference on Computer Vision (ECCV),

pp. 115–132.

External Links: Link

Cited by: §1.

[36]

M. Schneider, L. Höllein, and M. Nießner (2025)

WorldExplorer: towards generating fully navigable 3D scenes.

In Proceedings of the SIGGRAPH Asia 2025 Conference Papers,

pp. 1–11.

External Links: Document,

Link

Cited by: §1.

[37]

T. Shen, S. Bahmani, K. He, S. G. Srinivasan, T. Cao, J. Ren, R. Li, Z. Wang, N. Sharp, Z. Gojcic, S. Fidler, J. Huang, H. Ling, J. Gao, and X. Ren (2026)

Lyra 2.0: explorable generative 3D worlds.

ACM Transactions on Graphics.

Note: Accepted to SIGGRAPH Asia 2026

External Links: 2604.13036,

Link

Cited by: §1,

§1,

§3,

§3.2.

[38]

J. Shriram, A. Trevithick, L. Liu, and R. Ramamoorthi (2025)

RealmDreamer: text-driven 3D scene generation with inpainting and depth diffusion.

In International Conference on 3D Vision (3DV),

External Links: Link

Cited by: §1.

[39]

SpAItial Team (2026)

Echo-2: physically-grounded 3D world generation.

Note: https://spaitial.ai/blog/echo-2-releaseAnnouncement, April 28, 2026. Accessed: 2026-10-20

External Links: Link

Cited by: §1.

[40]

M. Sun, L. Tang, Y. Liu, X. Yan, Z. Li, Y. Zhang, F. Yu, Z. Ge, Y. Liu, J. Zhang, et al. (2026)

ABot-3dworld 0: a universal world model to explore any 3d space.

arXiv preprint arXiv:2607.11673.

Cited by: §1.

[41]

W. Sun, H. Zhang, H. Wang, J. Wu, Z. Wang, Z. Wang, Y. Wang, J. Zhang, T. Wang, and C. Guo (2026)

WorldPlay: towards long-term geometric consistency for real-time interactive world modeling.

In Proceedings of the 43rd International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 306, pp. 117501–117523.

External Links: Link

Cited by: §1.

[42]

S. Szymanowicz, J. Y. Zhang, P. Srinivasan, R. Gao, A. Brussee, A. Holynski, R. Martin-Brualla, J. T. Barron, and P. Henzler (2025)

Bolt3D: generating 3D scenes in seconds.

In Proceedings of the IEEE/CVF International Conference on Computer Vision,

pp. 24846–24857.

Cited by: §1.

[43]

Team Hy-World (2025)

HunyuanWorld 1.0: generating immersive, explorable, and interactive 3D worlds from words or pixels.

arXiv preprint arXiv:2507.21809.

External Links: Link

Cited by: §1,

§2.1.

[44]

Team Hy-World (2026)

HY-World 2.0: a multi-modal world model for reconstructing, generating, and simulating 3D worlds.

arXiv preprint arXiv:2604.14268.

External Links: Document,

2604.14268,

Link

Cited by: §1,

§2.1,

§2.1,

§2.2.

[45]

R. Team, Z. Gao, Q. Wang, Y. Zeng, J. Zhu, K. L. Cheng, Y. Li, H. Wang, Y. Xu, S. Ma, et al. (2026)

Advancing open-source world models.

arXiv preprint arXiv:2601.20540.

Cited by: §1.

[46]

Tencent Hunyuan3D Team (2026)

Tencent Hunyuan3D.

Note: https://3d.hunyuan.tencent.com/Official 3D content creation platform. Accessed: 2026-10-21

External Links: Link

Cited by: 2nd item,

§4.2,

§4.5.

[47]

Tencent (2026)

Hy4.

Note: https://hy.tencent.ai/research/hy4Official project page. Accessed: 2026-11-09

External Links: Link

Cited by: §4.5.

[48]

D. Valevski, Y. Leviathan, M. Arar, and S. Fruchter (2025)

Diffusion models are real-time game engines.

In 13th International Conference on Learning Representations,

External Links: Link

Cited by: §1.

[49]

J. Wang, M. Chen, N. Karaev, A. Vedaldi, C. Rupprecht, and D. Novotny (2025)

VGGT: visual geometry grounded transformer.

In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition,

Cited by: §1.

[50]

J. Wang, M. Chen, S. Zhang, N. Karaev, J. Schönberger, P. Labatut, P. Bojanowski, D. Novotny, A. Vedaldi, and C. Rupprecht (2026)

VGGT-omega.

In Conference on Computer Vision and Pattern Recognition 2026,

Cited by: §1.

[51]

P. Wang, L. Chen, Z. Ma, Y. Guo, G. Zhang, and L. Zhang (2026)

One2Scene: geometric consistent explorable 3D scene generation from a single image.

arXiv preprint arXiv:2602.19766.

External Links: Link

Cited by: §1.

[52]

P. Wang, S. Wang, L. Chen, Z. Ma, G. Zhang, and L. Zhang (2026)

DepthMaster: unified monocular depth estimation for perspective and panoramic images.

arXiv preprint arXiv:2606.12368.

External Links: Link

Cited by: §1.

[53]

P. Wang, Z. Wang, Y. Guo, Y. Liu, H. Yu, J. Wu, P. Zhao, J. Zhang, T. Wang, L. Zhang, and C. Guo (2026)

WorldMirror 3: scalable feed-forward 3D reconstruction with geometry-aware sparse attention.

Note: arXiv preprint arXiv:2612.30758

External Links: 2612.30758,

Link

Cited by: §1,

§2.2.

[54]

Z. Wang, T. Wang, H. Zhang, X. Zuo, J. Wu, H. Wang, W. Sun, Z. Wang, C. Cao, H. Zhao, C. Guo, and Z. Zhao (2026)

WorldCompass: reinforcement learning for long-horizon world models.

In Proceedings of the 43rd International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 306, pp. 131140–131155.

External Links: Link

Cited by: §1.

[55]

World Labs (2026)

Atlas: a world model for spatial intelligence.

Note: https://www.worldlabs.ai/blog/atlasAnnouncement, September 1, 2026. Accessed: 2026-10-20

External Links: Link

Cited by: §1.

[56]

World Labs (2026)

Marble 1.1: world API model documentation.

Note: https://docs.worldlabs.ai/api/modelsModel identifier: marble-1.1. Accessed: 2026-10-20

External Links: Link

Cited by: §1,

§1,

Figure 7,

Figure 7,

Figure 9,

Figure 9,

§3,

§3.2.

[57]

J. Xu, H. Jiang, Z. Shu, K. Sunkavalli, V. M. Patel, and Y. Mei (2026)

Wonder: video world model done better.

arXiv preprint arXiv:2607.26037.

External Links: 2607.26037,

Link

Cited by: §1.

[58]

S. Yang, J. Tan, M. Zhang, T. Wu, G. Wetzstein, Z. Liu, and D. Lin (2025)

LayerPano3D: layered 3D panorama for hyper-immersive scene generation.

In Proceedings of the SIGGRAPH 2025 Conference Papers,

pp. 1–10.

External Links: Document,

Link

Cited by: §1.

[59]

Z. Yang, W. Ge, Y. Li, J. Chen, H. Li, M. An, F. Kang, H. Xue, B. Xu, Y. Yin, et al. (2025)

Matrix-3D: omnidirectional explorable 3D world generation.

arXiv preprint arXiv:2508.08086.

Cited by: §1.

[60]

Y. Yin, C. Cao, X. Zuo, Y. Gong, P. Wang, J. Wu, Z. Wang, Y. Zhao, T. Wang, Y. Wei, et al. (2026)

WorldExpand: building coherent 3d worlds via sparse joint panoramic expansion.

arXiv preprint arXiv:2611.34810.

Cited by: §1.

[61]

Y. Yin, H. Guo, F. Liu, M. Wang, H. Liang, E. Li, Y. Wang, X. Jin, Y. Zhao, and Y. Wei (2026)

PanoWorld-x: generating explorable panoramic worlds via sphere-aware video diffusion.

In Proceedings of the 43rd International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 306, pp. 148948–148965.

External Links: Link

Cited by: §1.

[62]

H. Yu, Z. Wang, Y. Hu, Y. Gong, J. Wu, X. Zhou, H. Bao, T. Wang, C. Guo, and S. Peng (2026)

SplatAnything: Gaussian Spacing Normalization for Feed-forward 3DGS across Arbitrary Scenes.

arXiv preprint arXiv:2611.08264.

External Links: Link

Cited by: §2.2.

[63]

H. Yu, H. Duan, C. Herrmann, W. T. Freeman, and J. Wu (2025)

WonderWorld: interactive 3D scene generation from a single image.

In Proceedings of the Computer Vision and Pattern Recognition Conference,

pp. 5916–5926.

Cited by: §1.

[64]

W. Yu, K. Liu, W. Hu, S. Yuan, C. Feng, H. Zhou, Y. Huang, Y. Wang, W. Zhao, Y. Luo, and Y. Shan (2026)

WorldCrafter: consistent video world model with implicit 3D-aware memory.

arXiv preprint arXiv:2609.24984.

External Links: 2609.24984,

Link

Cited by: §1.

[65]

H. Zhang, W. Sun, T. Wang, J. Wu, J. Zhang, Y. Wang, Y. Qiao, and C. Guo (2026)

WorldPlay2: extending real-time interactive world models in control and horizon.

arXiv preprint arXiv:2609.35560.

External Links: 2609.35560,

Link

Cited by: §1.

[66]

J. Zhang, R. Qian, K. Kong, B. Jiang, P. Wang, S. Chen, T. Li, G. Chen, J. Wu, C. Chen, Y. Li, K. Huang, H. Zhang, W. Yu, G. Chen, Y. Cheng, and Y. Zhou (2026)

Matrix-Game 4.0: engine-grounded neural rendering for real-time interactive worlds.

Note: Technical report

External Links: Link

Cited by: §1.

[67]

Y. Zhang, C. Cao, T. Wang, X. Zuo, J. Wu, J. Zhu, and C. Guo (2026)

WorldStereo: bridging camera-guided video generation and scene reconstruction via 3D geometric memories.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 40327–40339.

Cited by: §2.1.

[68]

H. Zhu, H. Liu, Y. Zhao, T. Ye, J. Chen, J. Yu, T. He, S. Han, and E. Xie (2026)

SANA-WM: efficient minute-scale world modeling with hybrid linear diffusion transformer.

arXiv preprint arXiv:2605.15178.

External Links: 2605.15178,

Link

Cited by: §1.

[69]

X. Zuo, C. Cao, T. Wang, J. Wu, Y. Zhang, and C. Guo (2026)

Squaring-the-sphere: distortion-free and seamless panorama generation via CubeAtlas.

arXiv preprint arXiv:2610.31565.

External Links: 2610.31565,

Link

Cited by: §2.1.
