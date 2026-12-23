---
schema_version: 1
kind: original_snapshot
title: 'Experience Prompting: In-context Adaptation to Object Physics in Video Models'
source_id: paper-fb8a8e0f-c074-43b3-bc15-345518a9d616
source: arXiv
authors:
- Tang, Zitian
- Xia, Jerry
- Zhou, Yinghua
- Luo, Evan
- Ma, Maria Yan
- Mukherjee, Adwith
- Zeng, Zilai
- Gillman, Nate
- Sun, Chen
published_at: '2026-12-21'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.34022v1
captured_at: '2026-12-23T13:46:57.324916+00:00'
content_sha256: 0dc0d50865f45e60f50f4411d6c2998af5911affb0a7261dbd8b01eb7c241d74
coverage: full_text
research_coverage: full_text
---

# Experience Prompting: In-context Adaptation to Object Physics in Video Models

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.34022v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.34022v1)；响应 SHA-256：`0c82ba77bca2c03284256a5b7af541ecada95e55305d60bdd3246a62de3d6beb`；抓取时间：2026-12-23T13:46:19.950566+00:00。
- [text/html](https://arxiv.org/html/2612.34022v1)；响应 SHA-256：`2942fb8dcf2556a5bf2abae65771e347205b0111586f1aa20a5eb2a916aeead3`；抓取时间：2026-12-23T13:46:27.508642+00:00。

## 抽取正文

### S1 · Experience Prompting: In-context Adaptation to Object Physics in Video Models

[原文定位](https://arxiv.org/html/2612.34022v1)

Zitian Tang

Jerry Xia

Yinghua Zhou

Evan Luo

Maria Yan Ma

Affiliation: Adwith Mukherjee

Zilai Zeng

Nate Gillman

Chen Sun

Affiliation: Brown University

Affiliation: https://brown-palm.github.io/experience-prompting

Affiliation: zitian_tang, jerry_xia1, yinghua_zhou, chensun@brown.edu

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.34022v1#abstract1)

Video generative models hold great promise as visual world models for embodied agents. However, their predictions rely largely on appearance priors from pre-training (e.g., how brittle an object looks in a static image), rather than on the agent’s visual experience with the objects at hand and the physical properties it reveals. We introduce in-context adaptation to object physics, a new task in which a video model must base its predictions on observed physical behavior. Given one or more reference videos showing how objects respond to physical interactions, the model generates videos of the same objects in new scenarios consistent with the demonstrated physical properties. This prior experience may come from the same scene (e.g., collected by a robot), or may need to be generalized across environments, actions, and embodiments. To tackle this task, we propose Experience Prompting, which prompts a pre-trained video generative model with these reference videos through ControlNet branches that extract behavioral evidence from them. We construct a diverse simulation dataset spanning varying degrees of restitution, plastic deformation, and fracture, with reference-query pairs involving different interactions. Trained only on this synthetic data, our model generalizes to real-world scenarios and human-object interactions, transfers physical properties across interactions, and composes evidence from multiple references. After task-specific fine-tuning, it predicts the consequences of actions in physics-aware tasks on simulated and real robots. We will release our data, models, and code.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.34022v1#S1)

Figure 1:

Same appearance, different outcomes. Existing image-to-video models guess how an object will behave from how it looks in the first frame. Experience Prompting addresses in-context adaptation to object physics, adjusting the model’s belief about one or more objects (e.g., the softness of a clay ball) from prior visual experience. After seeing a ball hold or flatten under a hammer, it predicts that the ball rolls off the ramp or slumps on it.

Video generative models have advanced rapidly and can now render realistic scenes and plausible dynamics from a single image and a text prompt [44, 49, 52, 38]. This makes them attractive as “world models” for embodied agents, which can ask the model what would follow from an action they are considering and weigh the consequences before acting [64, 5, 11, 10].

Picture a robot loading a moving van, down to the last two boxes and the last free corner, where they will only fit one on top of the other. The boxes look the same to the human eye and to a vision-language model, but one is packed tight with books (rigid) and the other holds a lampshade and a good deal of air (deformable). Stacked one way, both arrive whole; stacked the other way, the lower box folds. A world model is useful here only if it can look past appearance and predict the future from the objects’ physics.

Existing video models largely lack a way to adapt to object physics. A model that sees only the current frame and a text prompt has to rely on pre-training priors about how objects of a given appearance usually behave. Autoregressive models that keep a history of past frames [5, 64] can in principle draw on how an object behaved earlier, but they expect that evidence to arrive in situ, as one continuous stream of events leading up to the moment being predicted. Experience recorded at another time, in another place, or by another agent has no natural place in such a stream, even when it shows the very object in question. In Figure 1, the clay ball on the ramp looks the same in both cases, and only the prior experience tells whether it will roll or slump.

People settle such questions by watching, and a few seconds of “visual experience” carry evidence about an object’s physical properties [60].

We want video models to use this experience too, kept as raw video with no material labels or physical parameters. We formulate this as a new task, in-context adaptation to object physics. Given one or more reference videos that each show how an object responds to a physical interaction, and a query image and text prompt describing a new scene with these objects, the model must generate a video in which the objects behave consistently with what the references reveal. This treats video as a memory of object physics, which can hold a single sparse clip or grow as an agent keeps interacting with its environment. The alternative is to infer the properties explicitly and keep them as text or simulator parameters, which we compare against in Section 4.3.

Our approach, Experience Prompting, passes the reference videos to a frozen pre-trained video generator as a prompt. ControlNet [67] branches read physical behavior directly from the videos, so no physical parameters are needed at test time, and with several references a supervised cross-attention lets each object in the new scene look up its own reference. We train on simple simulated interactions (e.g., drops, presses, and collisions)

in which the same object appears with different physical properties, and a reference and its target can show it under a different interaction, so copying the reference motion, as in motion customization [70, 59] and trajectory control [57, 69], does not solve the task. Prior work shows that controls learned on such synthetic data carry over to real scenes [13, 14]. Here the control is itself a video, so the evidence must cross from simulation to reality as well.

In experiments, Experience Prompting achieves high accuracy even if the query action is different from the reference action, which indicates that the model learns intrinsic object properties from the reference. Pipelines in which a vision-language model first describes the desired outcome in text for a video generator are less accurate on every split. Trained only on rendered clips in which the sole manipulator is a robot gripper, it reads evidence from other sources, including interactions by human hands, feet, and tools, and it combines references of two objects into one joint outcome. After fine-tuning on a few hundred robot trajectories, it predicts the outcome of candidate plans for simulated and real robots that probe the objects in front of them, where the same model trained on robot data alone is far less accurate.

Our contributions are threefold:

•

We introduce in-context adaptation to object physics, a new task and benchmark in which a video model must carry physical behavior shown in raw reference videos over to new scenes and interactions.

•

We propose Experience Prompting, which prompts a pre-trained video generator with reference videos through ControlNet branches and supervised cross-attention, with no physical parameters or object masks at test time.

•

We show that Experience Prompting, trained only on synthetic videos, transfers object properties across actions and embodiments in real-world scenarios, composes evidence about several objects, and serves as a physics-aware world model on simulated and real robots.

Figure 2:

In-context adaptation to object physics.

Given one or more reference videos (initial and final frames marked with red borders) demonstrating the physical properties of the focused objects, the model generates a video showing how the objects should behave in the query scene. Experience Prompting uses the demonstrated physical properties to generate a response suited to a new action, and generates videos with different physical behaviors given different evidence in the reference videos.

### S4 · 2 Related Works

[原文定位](https://arxiv.org/html/2612.34022v1#S2)

Physics-aware video generation. Video generators have been found to generalize by matching new cases to similar training examples [23].

One line of remedies infers physical properties from appearance and lets a simulator guide generation: PhysGen [31], WonderPlay [30], RealWonder [32], and PhysAgent [27] use vision-language models to estimate material properties or physical parameters from a single image.

Another line takes explicit physical inputs without a simulator, such as material parameters [53], property maps [37], per-object mass and friction [29], or force vectors [13, 14].

PHANTOM [46] instead improves physical realism by jointly predicting video content and latent physical dynamics.

In all of these, an object’s physics comes from its appearance or from the user, whereas we take it from videos of how the object has behaved.

Inferring object physics from observation.

The idea that observed behavior reveals physical properties hidden from appearance is long-standing in visual physical inference [60].

ComPhy [8] asks questions about a target video whose answers depend on the mass and charge that reference videos of the same objects reveal, and CoPhy [2] and Physion++ [51] test predictions that depend on such latent properties.

In robotics, these properties are usually identified explicitly, by fitting a simulatable model to videos of interaction [19, 28] or by estimating a property variable for a learned dynamics model [66].

We bring this setting to video generation, where the evidence is read from raw video without reconstruction or explicit parameters.

Reference-based video generation.

Reference videos can transfer motion [70, 59, 41, 15, 36, 56, 43, 71] and visual effects [25, 21, 4, 68] to a new subject or initial frame.

Broader frameworks unify reference-conditioned generation and editing [20, 22] or combine multimodal understanding with video generation [58, 40, 63, 61, 9].

These models primarily target content creation.

Videos have also served as memory, to keep a simulated world consistent over long horizons [62] or to supply a frozen generator with general physical knowledge [47], whereas our memory holds evidence about the specific objects in the scene.

Closest to Experience Prompting, the recent VIPER [7] conditions generation on a reference video that demonstrates a physical process, and reproduces that process on a different object in the target image.

We instead treat one or more reference videos of the query objects themselves as prior experience that reveals their latent physical properties, and carry these properties across scenes, actions, and agents, including interactions between several such objects.

Consequently, the same properties can lead to outcomes that look nothing like the reference, e.g., a wet clay pot that narrows under a squeeze flattens under a dropped book (Figure 2).

Video world models for robotic planning.

Fine-tuned on robot videos, video generation models can produce visual plans or demonstrations to guide robotic manipulation [11, 10, 3, 33, 35].

Video-action models build robot policies on pre-trained video models, jointly predicting future video and actions [45, 26, 65] or conditioning actions on predictive visual representations [18, 39, 16].

A related line of work uses action-conditioned video models to simulate robot-environment interactions for policy training and evaluation [64, 72, 42, 48].

Planners that need object physics often read it from appearance with vision-language models [12].

Our work investigates adapting predictions to the physical behavior of specific objects.

### S5 · 3.1 Task definition

[原文定位](https://arxiv.org/html/2612.34022v1#S3.SS1)

In-context adaptation to object physics asks a video model to predict how objects behave in a new scenario, given videos of how the same objects behaved before.

Formally, the input is a query image I , a text prompt p , and reference videos \mathcal{R}=\{V_{i}^{\mathrm{ref}}\}_{i=1}^{N} , each showing one object in I under a physical interaction.

The model generates a video V that starts from I and follows the interaction described by p , with the objects’ physical responses consistent with the evidence in \mathcal{R} .

A reference may differ from the query in scene, in interaction, and in the agent that performs it.

We focus on N\leq 2 and target intuitive, qualitative behavior, such as whether an object rebounds, deforms, or shatters on impact.

We do not aim to calibrate physical parameters or to simulate scenarios exactly. Our framework design applies to any N and we expect the physical fidelity of the predictions to improve with stronger base video models.

### S6 · 3.2 Framework

[原文定位](https://arxiv.org/html/2612.34022v1#S3.SS2)

Following prior work on video-conditioned video generation [14, 6], Experience Prompting keeps a pre-trained text-image-to-video model frozen, here Wan2.2-5B [52], and trains a ControlNet [67] that encodes the reference videos.

Reading physical behavior from a reference.

The ControlNet is cloned from the VAE encoder and the first 10 DiT blocks of the video generator.

Each reference is processed by its own branch, and all branches share weights.

A branch has to capture how the object responds to the interaction.

In pilot experiments, Wan2.2 VAE latents alone did not separate physical properties well, so we also encode each reference with V-JEPA 2 [1].

Separate convolutional layers project the VAE and V-JEPA features to the same dimension, and their element-wise sum is passed to the DiT blocks of the branch.

We hypothesize that the V-JEPA features capture dynamics, while the VAE features let the model match objects in the references with objects in the query.

Figure 3:

Examples of training data.

We synthesize reference and target pairs for in-context adaptation to object physics, involving diverse interactions in the single- and multi-reference settings.

Conditioning the generator.

After each DiT block, the feature tokens of all branches are concatenated along the sequence dimension to form control tokens.

A standard ControlNet adds control tokens to the main branch element-wise, which ties each control token to one spatial location.

A reference, however, can show a different scene and layout from the query, and there can be several references.

We instead compute cross-attention with the main-branch tokens as queries and the control tokens as keys and values, so that tokens belonging to different objects can attend to different references.

The attention output is multiplied by a learnable gate initialized at zero and added back to the main branch.

Figure 4: Application of Experience Prompting in robotic planning. Given an initial observation and prior experience of the robot probing each bar, Experience Prompting predicts the future under each candidate plan, written as a text prompt. A lightweight convolutional neural network labels each predicted future as a success or a failure, and an inverse dynamics model converts the successful one into actions for the robot. Here the pink bar is soft and the yellow bar is firm, so only Prompt B builds the bridge.

Matching references to objects.

With several references, the model must associate each reference with the corresponding object in the query image.

Cross-attention permits this association, and we teach it with the object masks that our data pipeline provides (Section 3.3).

In the cross-attention module after each DiT block, let A^{h}_{q,k} denote the attention weight from main-branch token q to control token k in head h .

For each object i , its mask in the target video selects a set \mathcal{Q}_{i} of main-branch tokens, and \mathcal{K}_{i} denotes the control tokens of its reference V_{i}^{\mathrm{ref}} .

Summing the attention weights over the tokens of each reference gives, for each head, a distribution over references,

P^{h}_{q,i}=\sum_{k\in\mathcal{K}_{i}}A^{h}_{q,k},

(1)

since the attention weights are normalized over the control tokens of all references.

The attention loss asks every object token to attend to its own reference:

\displaystyle\mathcal{L}_{\mathrm{attn}}

\displaystyle=\frac{1}{H}\cdot\frac{1}{M}\cdot\sum_{h=1}^{H}\sum_{i=1}^{N}\sum_{q\in\mathcal{Q}_{i}}\operatorname{CrossEntropy}\!\left(P^{h}_{q,:},i\right),

(2)

where H is the number of attention heads and M=\sum_{i=1}^{N}|\mathcal{Q}_{i}| is the number of supervised tokens.

We average \mathcal{L}_{\mathrm{attn}} over the DiT blocks and add it to the flow-matching loss with weight \lambda_{\mathrm{attn}} .

The loss is applied only to the first latent frame.

Supervising later frames lowered performance in preliminary experiments, because object positions after the first frame are not fixed by the inputs.

Object masks are used only during training and are not needed at inference.

### S7 · 3.3 Training data

[原文定位](https://arxiv.org/html/2612.34022v1#S3.SS3)

We train on synthetic data in which only the references reveal how an object will behave.

Each object is simulated under three physical properties at varying levels: rigid with varied levels of restitution, deformable with varied levels of plasticity, and brittle with different numbers of pieces and debris.

Its appearance therefore carries no information about which property applies.

As shown in Figure 3, a reference and its target show the same object with the same property but may depict different interactions, so copying the reference motion does not solve the task.

The interactions are varied to promote generalization.

We collect 590 object meshes and 700 3D scenes from BlenderKit11

1

https://www.blenderkit.com/ and Poly Haven22

2

https://polyhaven.com/, simulate physics with PyBullet33

3

https://pybullet.org/ and a Taichi-based [17] FEM solver, and render the videos in Blender44

4

https://www.blender.org/.

Single-reference data.

Each sample has one reference and one target video.

We design five single-object interactions: (a) the object impacts a surface, (b) a robot arm releases the object onto a surface, (c) a robot arm presses down on the object, (d) a robot arm squeezes the object, and (e) another rigid object falls onto the object.

The last type appears only in target videos.

This gives 4,300 reference-target pairs.

Multi-reference data.

Each sample has two single-object reference videos, which use the interactions above, and a target video showing both objects.

Target videos cover three two-object interactions: (a) one object rolls or slides into the other, (b) one object falls from the air onto the other, and (c) a robot arm picks up one object and drops it onto the other.

We generate 4,800 reference videos and 2,400 target videos.

### S8 · 3.4 Implementation details

[原文定位](https://arxiv.org/html/2612.34022v1#S3.SS4)

We train only the DiT blocks of the ControlNet and keep the main branch, the VAE, and the V-JEPA encoders frozen.

Training uses the standard flow-matching objective with \lambda_{\mathrm{attn}}=0.01 , the AdamW optimizer with a learning rate of 10^{-5} and weight decay of 0.01, and a batch size of 4 for 140k steps.

It takes 47 hours on 4 NVIDIA B200 GPUs.

All videos have 81 frames at 480\times 832 resolution and 16 FPS.

For augmentation, we flip videos horizontally, swap the reference and target in the single-reference setting, and permute the references in the multi-reference setting.

Model

Single Reference

Multi-

Reference

Same

Action

Similar

Actions

Different

Actions

DisMo

70.0

60.0

43.3

10.0

VAP

33.3

26.7

33.3

10.0

VFXMaster

73.3

83.3

70.0

45.0

OmniWeaving

53.3

36.7

43.3

10.0

Qwen-Wan-S

76.7

73.3

56.7

40.0

Qwen-Wan-L

80.0

73.3

66.7

45.0

GPT-6 Astra

86.7

96.7

86.7

85.0

Experience Prompting

96.7

96.7

96.7

82.5

(a) Video accuracy (%).

EP vs.

Single Reference

Multi-

Reference

Same

Action

Similar

Actions

Different

Actions

Win

Tie

Loss

Win

Tie

Loss

Win

Tie

Loss

Win

Tie

Loss

DisMo

70.0

6.7

23.3

83.3

3.3

13.3

86.7

10.0

3.3

82.5

15.0

2.5

VAP

86.7

3.3

10.0

96.7

3.3

0.0

90.0

6.7

3.3

82.5

15.0

2.5

VFXMaster

66.7

10.0

23.3

70.0

3.3

26.7

73.3

6.7

20.0

82.5

10.0

7.5

OmniWeaving

80.0

10.0

10.0

83.3

6.7

10.0

86.7

0.0

13.3

80.0

15.0

5.0

Qwen-Wan-S

63.3

13.3

23.3

66.7

6.7

26.7

76.7

20.0

3.3

75.0

17.5

7.5

Qwen-Wan-L

30.0

10.0

60.0

46.7

13.3

40.0

53.3

13.3

33.3

55.0

22.5

22.5

GPT-6 Astra

40.0

20.0

40.0

50.0

10.0

40.0

63.3

13.3

23.3

40.0

17.5

42.5

(b) Video realism of Experience Prompting against each baseline (Win / Tie / Loss, %).

Table 1: Benchmark results of Experience Prompting and baselines. Experience Prompting achieves 96.7% accuracy on the single-reference splits and 82.5% on the multi-reference split, outperforming most baselines in both video accuracy and realism. DisMo, a motion customization model, becomes less accurate as the query and reference actions become less similar.

### S9 · 3.5 Application to robotic planning

[原文定位](https://arxiv.org/html/2612.34022v1#S3.SS5)

Experience Prompting can serve as a world model for robot tasks in which success depends on object physics.

Figure 4 illustrates an example task of building a bridge.

In this task, a robot must choose a bar to place across two supports to build a bridge.

A firm bar forms a stable bridge, while a soft bar bends and falls.

As prior visual experience, we use videos of the robot lifting each object, collected through teleoperation before planning.

At planning time, Experience Prompting takes the initial observation as the query image, the probing videos as references, and a text prompt specifying one or multiple steps of high-level candidate actions.

It generates a video plan for each candidate, and a lightweight CNN classifies the predicted outcome as a success or failure.

If both candidates receive the same label, we regenerate the videos with new seeds.

An inverse dynamics model [34] then converts the selected video plan into robot actions.

To adapt to the robot’s embodiment and actions, we fine-tune Experience Prompting in the multi-reference setting using a few hundred robot trajectories (Section 4.5).

### S10 · 4 Experiments

[原文定位](https://arxiv.org/html/2612.34022v1#S4)

We evaluate Experience Prompting on the in-context adaptation task, and then on physics-aware robotic tasks.

### S11 · 4.1 Benchmark

[原文定位](https://arxiv.org/html/2612.34022v1#S4.SS1)

We create a benchmark to evaluate models on in-context adaptation to object physics.

The benchmark covers rigid, deformable, and brittle responses using plausible combinations of objects and physical properties.

It includes human- and tool-mediated interactions beyond the visual and interaction distributions of our synthetic training data, e.g., squeezing objects with hands, stomping on objects, and striking objects with a hammer.

We organize the benchmark into four splits. The first three use one reference video per test case and differ in how closely the reference and query actions match.

The fourth uses two references per test case.

Split 1 - Same action. The reference and query depict the same kind of interaction, e.g., a hammer strikes the object from above in both the reference and query.

Split 2 - Similar actions. The reference and query depict different actions that apply a similar kind of force to the object, e.g., a hammer strikes the object from above in the reference, while a foot steps on it in the query.

Split 3 - Different actions. The reference and query differ in both the action and the way the object is loaded, e.g., an object drops onto the ground in the reference, while tongs squeeze it from the sides in the query.

Split 4 - Multi-reference. Separate references show the physical behavior of different objects that appear together in the query.

It includes two types of interactions: one object drops onto another, and one object rolls/slides into another.

Evaluation.

We conduct a human study to measure video accuracy and video realism.

Video accuracy is the percentage of generated videos that show the reference physical properties under the query action, as judged by participants.

Video realism measures how realistic the motion in a generated video looks for the physical property revealed in reference, as a pairwise preference.

Participants compare each Experience Prompting output side by side with the corresponding baseline output.

If only one video meets the video accuracy criterion, it wins.

If neither does, we record a tie.

If both do, participants judge which video shows more realistic motion.

Each evaluation question is answered by five participants, whose answers are aggregated by majority vote.

We report win, tie, and loss rates of Experience Prompting.

### S12 · 4.2 Baselines

[原文定位](https://arxiv.org/html/2612.34022v1#S4.SS2)

A range of models developed for other video generation tasks can synthesize videos conditioned on text, image, and videos.

To test whether they generalize to in-context adaptation to object physics, we evaluate the motion customization model DisMo [43], the visual effect transfer models VAP [4] and VFXMaster [25], and the unified video generation model OmniWeaving [40].

We also construct an MLLM-guided video generation baseline.

Here, an MLLM reads the references and query to generate a prompt for a video generator, which then synthesizes a video conditioned on this prompt and the query image.

We use two model configurations: Qwen3.5-4B + Wan2.2-5B (Qwen-Wan-S) and Qwen3.5-9B + Wan2.2-14B (Qwen-Wan-L).

We additionally evaluate GPT-6 Astra, which is strong at scene reconstruction.

In our task, it interprets visual evidence from references, reconstructs the query scene, and simulates the interaction.

This allows us to compare direct video generation against explicit physics simulation.

(a) Single-reference comparison.

(b) Multi-reference comparison.

Figure 5: Qualitative comparisons between Experience Prompting and baselines. In (a), the desired outcome is that the wooden crate remains intact on impact with the falling metal box. In (b), the clay ball is expected to roll down the ramp, deform a little, and dent the cardboard box. Experience Prompting reflects the properties accurately, while Qwen-Wan-S/L generate implausible motions.

### S13 · 4.3 Evaluation results

[原文定位](https://arxiv.org/html/2612.34022v1#S4.SS3)

In Table 1(a), Experience Prompting reaches 96.7% on all three single-reference splits.

It leads on same action and different actions and is comparable to GPT-6 Astra on similar actions and multi-reference.

DisMo, a motion customization model, drops from 70.0% on same action to 43.3% on different actions, indicating that simply transferring reference motion is less applicable as the query action changes.

All the baselines except GPT-6 Astra struggle more in the multi-reference split, reaching at most 45.0% accuracy.

As shown in Table 1(b), Experience Prompting wins against most of the baselines in video realism.

It beats Qwen-Wan-S, which has the same video generator backbone, in 68.9% single-reference cases and 75.0% multi-reference cases.

This shows that our in-context adaptation to object physics training improves video realism.

Experience Prompting wins the least against Qwen-Wan-L, whose larger video model backbone contributes to the realism.

Qualitative comparison.

Figure 5 shows two examples in the benchmark.

In the single-reference example, Experience Prompting shows the wooden crate retaining its shape and remaining intact on impact. DisMo makes the crane move away like the truck in the reference and applies the falling motion to both boxes.

VAP and VFXMaster produce unintended deformation and object misalignment during the collision.

OmniWeaving, which is trained in video editing tasks, does not follow our instruction while retaining the truck scene in the video.

Both Qwen-Wan variants produce correct prompts in the first stage.

But Qwen-Wan-S generates unintended object motion.

Qwen-Wan-L and GPT-6 Astra generate the intended outcome, while GPT-6 Astra introduces visible artifacts in the background.

In the multi-reference example, Experience Prompting applies the demonstrated deformation to the corresponding objects.

The clay ball rolls down the ramp, dents the box, and deforms slightly on impact.

DisMo and VFXMaster copy the falling motion and deformation from the references onto the ball and ramp.

Both Qwen-Wan variants produce plausible prompts in the first stage, with errors arising during video generation, generating implausible motion.

GPT-6 Astra again produces synthetic rendering.

Overall, models trained on diverse multimodal video generation tasks struggle to transfer demonstrated physical properties to new interactions.

MLLM-guided baselines also cannot translate correct descriptions of physical behavior into videos that faithfully depict it.

These highlight the distinct challenge of object physics adaptation.

Method

Simulated Robot Bridge

Simulated Robot Stack

Real Robot Bridge

Video Plan Acc.

Success Rate

Video Plan Acc.

Success Rate

Video Plan Acc.

Success Rate

Experience Prompting

93.8

93.8

96.9

62.5

90.6

100.0

EP Robot-only

43.8

50.0

81.3

50.0

50.0

50.0

Wan-Robot

46.9

46.9

50.0

37.5

50.0

50.0

Wan-Robot Few-shot FT

25.0

6.3

31.3

0.0

9.4

0.0

Table 2: Results on robot tasks. Fine-tuned Experience Prompting produces physically accurate videos and supports execution on simulated and real robots. Initialization from Experience Prompting substantially improves video accuracy over robot-only training. While Wan-Robot does not take the reference videos, fine-tuning it on the references cannot transfer the object physics to the designed tasks.

### S14 · 4.4 Qualitative results

[原文定位](https://arxiv.org/html/2612.34022v1#S4.SS4)

Figure 2 shows the qualitative results of Experience Prompting.

For the same query image, the generated videos show different physical behaviors given different physical evidence in the references.

Trained on synthetic data, our model generalizes to real-world scenarios covering diverse human-object, robot-object and multi-object interactions.

Experience Prompting can transfer physical properties across both similar and different actions.

In the example where hands squeeze and narrow a clay pot in the reference, Experience Prompting generates videos to show that a deformable pot compresses vertically under a dropping book.

More importantly, Experience Prompting uses the demonstrated physical properties to generate a response suited to a new action.

In the cheese-cutting example, the hand in the reference and the knife in the generated video both move downward.

The hand compresses a broad area of the cheese, while the knife causes localized deformation where the blade contacts the cheese.

In the robot-object interaction cases, we use two sources of physical evidence to predict how objects respond to new robot actions.

In the first example, the reference shows the same robot’s prior interaction with the object.

In the second example, the reference comes from a human demonstration, illustrating cross-embodiment generalization.

Finally, Experience Prompting combines physical evidence from multiple references to predict how objects interact, applying each reference to its corresponding object.

In the same collision between a green dinosaur and a red toy car, one reference pair leads to the dinosaur breaking apart while the car remains intact.

With the other pair, the car crumples while the dinosaur retains its shape.

### S15 · 4.5 Physics-aware robotic planning

[原文定位](https://arxiv.org/html/2612.34022v1#S4.SS5)

Figure 6:

Qualitative results on the real robot.

After fine-tuning, Experience Prompting generates a bent orange bar, consistent with the prior experience. In contrast, the same architecture trained only on robot data cannot generalize to unseen colors. While Wan-Robot does not take the experience as input, few-shot fine-tuning causes it to imitate the pickup action but fail to release the bar.

We next show that Experience Prompting can serve as a world model for physics-aware robotic tasks.

We design two physics-related manipulation tasks.

•

Bridge. The scene has one firm bar, one soft bar, and two supports. The task is to place one of two bars across the supports. The firm bar forms a bridge, whereas the soft bar bends and falls.

•

Stacking. The scene has one firm block and one soft. The task is to steadily stack them. Placing the soft block on the firm one produces a stable tower, whereas placing the firm block on the soft one compresses the bottom block and causes the top block to slide off.

We use PyBullet to simulate the two tasks with a Franka Panda arm, and implement the bridge task on a real Franka Panda using long colored bean bags as bridge bars.

We randomize the object positions, hold out a few colors as testing object, and collected 300 trajectories on each simulated task and 240 trajectories on the real robot.

We construct 16 test cases for each task, with every one containing one or two objects in held-out colors.

The inverse dynamics model and light-weight CNN are trained on the collected trajectories.

On each task, Experience Prompting is fine-tuned in the multi-reference setting for 20k steps.

We then deploy it on the planning pipeline introduced in Section 3.5.

We measure video plan accuracy, the fraction of generated videos that show the physically correct outcome, judged by human annotators, and the success rate of the robot execution.

Baselines. We evaluate the following baselines: (a) EP Robot-only: a model with the same architecture as Experience Prompting but is directly trained on the robot data without being pre-trained on our synthetic data of in-context adaptation to object physics; (b) Wan-Robot: we fine-tune Wan2.2-5B on the collected robot data, which only takes the initial observation as input without access to the prior experience; (c) Wan-Robot Few-shot FT: in each test case, we further fine-tune Wan-Robot on the two reference videos to adapt it to the specific object physics.

For all models, fine-tuning Wan is needed to adapt to the robotic environments.

Results.

Table 2 shows the video plan accuracy and task success rate of Experience Prompting and the baselines.

Experience Prompting achieves over 90% video accuracy on all tasks and outperforms the baselines significantly in success rate.

As our planning pipeline redoes video generation when there is a tie in the video plans, Experience Prompting completes all the bridge test cases on the real robot even though there are minor mistakes in video plans.

In contrast, EP Robot-only does not generalize to unseen object colors and achieves low video plan accuracy, highlighting the general object physics adaptation capability of Experience Prompting learned through our synthetic data.

Wan-Robot, which does not read the prior experience, predicts the bar as firm in 93.8% of the test cases.

After fine-tuning on the reference videos, Wan-Robot Few-shot FT learns the physical properties of the objects, but also memorizes the action in the reference and fails to generate a plan for the desired task.

Figure 6 demonstrates these failure cases qualitatively.

### S16 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.34022v1#S5)

We introduce in-context adaptation to object physics, a task in which video models use prior visual experience to predict how objects respond to new interactions.

Our model, Experience Prompting, uses raw reference videos to prompt a pre-trained video generator. Trained on synthetic data, it transfers demonstrated physical properties across actions and embodiments in real-world scenarios and combines evidence about multiple objects.

After task-specific fine-tuning, Experience Prompting can predict the physical outcomes of candidate actions for simulated and real robots,

illustrating how prior visual experience helps video models adapt their predictions to the physical properties of objects.

### S17 · LLM Usage Statement

[原文定位](https://arxiv.org/html/2612.34022v1#Sx1)

In this work, we used Claude and Codex to assist literature survey, code development, and paper writing. The authors reviewed and tested AI-generated code for correctness and independently verified and studied the suggested references. We take responsibility for the final content of this work, including text, claims or artifacts produced with the aid of generative AI.

### S18 · Acknowledgement

[原文定位](https://arxiv.org/html/2612.34022v1#Sx2)

This material is supported by NSF IIS-2433429 and IIS-2543166, Brown University’s Research Seed Award, and the NVIDIA Academic Grant Program. Our research was conducted using computational resources at the Center for Computation and Visualization at Brown University. We thank Charles Herrmann, Ravens Charles, and Forrester Cole for their discussions, help and feedback, and Professors Stefanie Tellex and George Konidaris for supporting our real robot evaluations.

### S19 · References

[原文定位](https://arxiv.org/html/2612.34022v1#bib)

[1]

M. Assran, A. Bardes, D. Fan, Q. Garrido, R. Howes, M. Komeili, M. Muckley, A. Rizvi, C. Roberts, K. Sinha, A. Zholus, S. Arnaud, A. Gejji, A. Martin, F. Robert Hogan, D. Dugas, P. Bojanowski, V. Khalidov, P. Labatut, F. Massa, M. Szafraniec, K. Krishnakumar, Y. Li, X. Ma, S. Chandar, F. Meier, Y. LeCun, M. Rabbat, and N. Ballas (2025)

V-JEPA 2: self-supervised video models enable understanding, prediction and planning.

arXiv preprint arXiv:2506.09985.

Cited by: §A.1,

§3.2.

[2]

F. Baradel, N. Neverova, J. Mille, G. Mori, and C. Wolf (2020)

CoPhy: counterfactual learning of physical dynamics.

In ICLR,

Cited by: §2.

[3]

H. Bharadhwaj, D. Dwibedi, A. Gupta, S. Tulsiani, C. Doersch, T. Xiao, D. Shah, F. Xia, D. Sadigh, and S. Kirmani (2025)

Gen2Act: human video generation in novel scenarios enables generalizable robot manipulation.

In CoRL,

Cited by: §2.

[4]

Y. Bian, X. Chen, Z. Li, T. Zhi, S. Sang, L. Luo, and Q. Xu (2026)

Video-As-Prompt: unified semantic control for video generation.

In ICLR,

Cited by: §2,

§4.2.

[5]

J. Bruce, M. D. Dennis, A. Edwards, J. Parker-Holder, Y. Shi, E. Hughes, M. Lai, A. Mavalankar, R. Steigerwald, C. Apps, Y. Aytar, S. M. E. Bechtle, F. Behbahani, S. C. Y. Chan, N. Heess, L. Gonzalez, S. Osindero, S. Ozair, S. Reed, J. Zhang, K. Zolna, J. Clune, N. D. Freitas, S. Singh, and T. Rocktäschel (2024)

Genie: generative interactive environments.

In ICML,

Cited by: §1,

§1.

[6]

R. Burgert, C. Herrmann, F. Cole, M. S. Ryoo, N. Wadhwa, A. Voynov, and N. Ruiz (2026)

MotionV2V: editing motion in a video.

In CVPR,

Cited by: §3.2.

[7]

T. Chen, H. Chen, H. Chen, B. Li, Q. Ye, and P. Jiang (2026)

VIPER: visual in-context physics reasoning for physically plausible video generation.

arXiv preprint arXiv:2607.23472.

Cited by: §2.

[8]

Z. Chen, K. Yi, Y. Li, M. Ding, A. Torralba, J. B. Tenenbaum, and C. Gan (2022)

ComPhy: compositional physical reasoning of objects and events from videos.

In ICLR,

Cited by: §2.

[9]

X. Cong, T. Wang, H. Jeong, Z. Zhang, Y. Zhou, Y. Li, S. Liu, Z. Lin, S. Sridhar, and S. Y. Kim (2026)

OmniXRef: a unified framework for multimodal multi-reference video editing.

arXiv preprint arXiv:2610.22744.

Cited by: §2.

[10]

Y. Du, M. Yang, P. Florence, F. Xia, A. Wahid, B. Ichter, P. Sermanet, T. Yu, P. Abbeel, J. B. Tenenbaum, L. Kaelbling, A. Zeng, and J. Tompson (2024)

Video language planning.

In ICLR,

Cited by: §1,

§2.

[11]

Y. Du, S. Yang, B. Dai, H. Dai, O. Nachum, J. Tenenbaum, D. Schuurmans, and P. Abbeel (2023)

Learning universal policies via text-guided video generation.

In NeurIPS,

Cited by: §1,

§2.

[12]

J. Gao, B. Sarkar, F. Xia, T. Xiao, J. Wu, B. Ichter, A. Majumdar, and D. Sadigh (2024)

Physically grounded vision-language models for robotic manipulation.

In ICRA,

Cited by: §2.

[13]

N. Gillman, C. Herrmann, M. Freeman, D. Aggarwal, E. Luo, D. Sun, and C. Sun (2025)

Force prompting: video generation models can learn and generalize physics-based control signals.

In NeurIPS,

Cited by: §1,

§2.

[14]

N. Gillman, Y. Zhou, Z. Tang, E. Luo, A. Chakravarthy, D. Aggarwal, M. Freeman, C. Herrmann, and C. Sun (2026)

Goal force: teaching video models to accomplish physics-conditioned goals.

In CVPR,

Cited by: §1,

§2,

§3.2.

[15]

A. B. Gokmen, Y. Ekin, B. B. Bilecen, and A. Dundar (2025)

RoPECraft: training-free motion transfer with trajectory-guided rope optimization on diffusion transformers.

In NeurIPS,

Cited by: §2.

[16]

Y. Guo, H. Yan, Z. Zhong, Z. Zhang, Q. Yang, Q. Lu, X. Chen, Y. Wang, S. Deng, C. Yang, P. Yuan, C. Liu, T. Ban, X. Zhu, Y. Liu, K. Feng, H. Li, and J. Chen (2026)

Video prediction policy 2: predict better, act better.

arXiv preprint arXiv:2610.10270.

Cited by: §2.

[17]

Y. Hu, T. Li, L. Anderson, J. Ragan-Kelley, and F. Durand (2019)

Taichi: a language for high-performance computation on spatially sparse data structures.

ACM Transactions on Graphics.

Cited by: §3.3.

[18]

Y. Hu, Y. Guo, P. Wang, X. Chen, Y. Wang, J. Zhang, K. Sreenath, C. Lu, and J. Chen (2025)

Video prediction policy: a generalist robot policy with predictive visual representations.

In ICML,

Cited by: §2.

[19]

H. Jiang, H. Hsu, K. Zhang, H. Yu, S. Wang, and Y. Li (2025)

PhysTwin: physics-informed reconstruction and simulation of deformable objects from videos.

In ICCV,

Cited by: §2.

[20]

Z. Jiang, Z. Han, C. Mao, J. Zhang, Y. Pan, and Y. Liu (2025)

VACE: all-in-one video creation and editing.

In ICCV,

Cited by: §2.

[21]

M. Jones, R. Abdal, O. Patashnik, R. Salakhutdinov, S. Tulyakov, J. Zhu, and K. J. Wang (2026)

Tuning-free visual effect transfer across videos.

In ECCV,

Cited by: §2.

[22]

X. Ju, T. Wang, Y. Zhou, H. Zhang, Q. Liu, N. Zhao, Z. Zhang, Y. Li, Y. Cai, S. Liu, D. Pakhomov, Z. Lin, S. Y. Kim, and Q. Xu (2026)

EditVerse: unifying image and video editing and generation with in-context learning.

In ICLR,

Cited by: §2.

[23]

B. Kang, Y. Yue, R. Lu, Z. Lin, Y. Zhao, K. Wang, G. Huang, and J. Feng (2025)

How far is video generation from world model: a physical law perspective.

In ICML,

Cited by: §2.

[24]

B. F. Labs (2025)

FLUX.2: frontier visual intelligence.

Note: https://bfl.ai/blog/flux-2

Cited by: §B.1.

[25]

B. Li, Y. Zhang, Q. Wang, L. Ma, X. Shi, X. Wang, P. Wan, Z. Yin, Y. Zhuge, H. Lu, and X. Jia (2025)

VFXMaster: unlocking dynamic visual effect generation via in-context learning.

arXiv preprint arXiv:2510.25772.

Cited by: §2,

§4.2.

[26]

L. Li, Q. Zhang, Y. Luo, S. Yang, R. Wang, F. Han, M. Yu, Z. Gao, N. Xue, X. Zhu, Y. Shen, and Y. Xu (2026)

Causal world modeling for robot control.

In RSS,

Cited by: §2.

[27]

Q. Li, J. Hao, Y. Li, R. Yi, P. L. Rosin, and Y. Lai (2026)

Reflective agentic physics control for physically plausible video generation.

arXiv preprint arXiv:2607.16355.

Cited by: §2.

[28]

W. Li, H. Zhao, Z. Yu, Y. Du, Q. Zou, R. Hu, and K. Xu (2025)

PIN-WM: learning physics-informed world models for non-prehensile manipulation.

In RSS,

Cited by: §2.

[29]

Y. Li, H. Wen, B. Song, J. Zhu, A. Hao, C. Chen, J. Chen, J. Wu, X. Chu, and M. Wang (2026)

Learning explicit physical parameter control and benchmarking for video generation.

arXiv preprint arXiv:2607.18924.

Cited by: §2.

[30]

Z. Li, H. Yu, W. Liu, Y. Yang, C. Herrmann, G. Wetzstein, and J. Wu (2025)

WonderPlay: dynamic 3d scene generation from a single image and actions.

In ICCV,

Cited by: §2.

[31]

S. Liu, Z. Ren, S. Gupta, and S. Wang (2024)

PhysGen: rigid-body physics-grounded image-to-video generation.

In ECCV,

Cited by: §2.

[32]

W. Liu, Z. Chen, Z. Li, Y. Wang, H. Yu, and J. Wu (2026)

RealWonder: real-time physical action-conditioned video generation.

arXiv preprint arXiv:2603.05449.

Cited by: §2.

[33]

C. Luo, Z. Zeng, Y. Du, and C. Sun (2025)

Solving new tasks by adapting internet video knowledge.

In ICLR,

Cited by: §2.

[34]

C. Luo, Z. Zeng, M. Jia, Y. Du, and C. Sun (2026)

Self-improving loops for visual robotic planning.

In ICLR,

Cited by: §3.5.

[35]

C. Luo, Z. Zeng, M. Jia, Y. Du, and C. Sun (2026)

Self-improving loops for visual robotic planning.

In ICLR,

Cited by: §2.

[36]

Y. Ma, Z. Wang, T. Ren, M. Zheng, H. Liu, J. Guo, K. Feng, Y. Xue, Z. Zhao, K. Schindler, Q. Chen, and L. Zhang (2026)

FastVMT: eliminating redundancy in video motion transfer.

In ICLR,

Cited by: §2.

[37]

S. Narayanan, Z. Jiang, S. G. Narasimhan, and M. Chandraker (2026)

PhyCo: learning controllable physical priors for generative motion.

In CVPR,

Cited by: §2.

[38]

NVIDIA (2026)

Cosmos 3: omnimodal world models for physical AI.

arXiv preprint arXiv:2606.02800.

Cited by: §1.

[39]

J. Pai, L. Achenbach, V. Montesinos, B. Forrai, O. Mees, and E. Nava (2025)

Mimic-video: video-action models for generalizable robot control beyond vlas.

arXiv preprint arXiv:2512.15692.

Cited by: §2.

[40]

K. Pan, Q. Tian, J. Zhang, W. Kong, J. Xiong, Y. Long, S. Zhang, H. Qiu, T. Wang, Z. Lv, et al. (2026)

OmniWeaving: towards unified video generation with free-form composition and reasoning.

arXiv preprint arXiv:2603.24458.

Cited by: §2,

§4.2.

[41]

A. Pondaven, A. Siarohin, S. Tulyakov, P. Torr, and F. Pizzati (2025)

Video motion transfer with diffusion transformers.

In CVPR,

Cited by: §2.

[42]

J. Quevedo, A. K. Sharma, Y. Sun, V. Suryavanshi, P. Liang, and S. Yang (2026)

WorldGym: world model as an environment for policy evaluation.

In ICLR,

Cited by: §2.

[43]

T. Ressler-Antal, F. Fundel, M. B. Alaya, S. A. Baumann, F. Krause, M. Gui, and B. Ommer (2025)

DisMo: disentangled motion representations for open-world motion transfer.

In NeurIPS,

Cited by: §2,

§4.2.

[44]

T. Seedance (2026)

Seedance 2.0: advancing video generation for world complexity.

arXiv preprint arXiv:2604.14148.

Cited by: §1.

[45]

Y. Shen, F. Wei, Z. Du, Y. Liang, Y. Lu, J. Yang, N. Zheng, and B. Guo (2025)

VideoVLA: video generators can be generalizable robot manipulators.

In NeurIPS,

Cited by: §2.

[46]

Y. Shen, J. Xiong, T. Yu, and I. Lourentzou (2026)

Phantom: physics-infused video generation via joint modeling of visual and latent physical dynamics.

In CVPR,

Cited by: §2.

[47]

S. Song, Z. Xu, Z. Zhang, K. Zhou, J. Guo, L. Qin, and B. Huang (2025)

Learning plug-and-play memory for guiding video diffusion models.

arXiv preprint arXiv:2511.19229.

Cited by: §2.

[48]

G. R. Team (2025)

Evaluating gemini robotics policies in a veo world simulator.

arXiv preprint arXiv:2512.10675.

Cited by: §2.

[49]

T. H. F. M. Team (2025)

HunyuanVideo 1.5 technical report.

arXiv preprint arXiv:2511.18870.

Cited by: §1.

[50]

Z. Teed and J. Deng (2020)

RAFT: recurrent all-pairs field transforms for optical flow.

In ECCV,

Cited by: §A.1.

[51]

H. Tung, M. Ding, Z. Chen, D. Bear, C. Gan, J. B. Tenenbaum, D. L. K. Yamins, J. E. Fan, and K. A. Smith (2023)

Physion++: evaluating physical scene understanding that requires online inference of different physical properties.

In NeurIPS,

Cited by: §2.

[52]

T. Wan (2025)

Wan: open and advanced large-scale video generative models.

arXiv preprint arXiv:2503.20314.

Cited by: §1,

§3.2.

[53]

C. Wang, C. Chen, Y. Huang, Z. Dou, Y. Liu, J. Gu, and L. Liu (2025)

PhysCtrl: generative physics for controllable and physics-grounded video generation.

In NeurIPS,

Cited by: §2.

[54]

L. Wang, B. Huang, Z. Zhao, Z. Tong, Y. He, Y. Wang, Y. Wang, and Y. Qiao (2023)

VideoMAE V2: scaling video masked autoencoders with dual masking.

In CVPR,

Cited by: §A.1.

[55]

Y. Wang, K. Li, X. Li, J. Yu, Y. He, C. Wang, G. Chen, B. Pei, R. Zheng, J. Xu, Z. Wang, et al. (2024)

InternVideo2: scaling video foundation models for multimodal video understanding.

In ECCV,

Cited by: §A.1.

[56]

Z. Wang, Y. Xu, J. Xiao, and L. Chen (2026)

FlowMotion: training-free flow guidance for video motion transfer.

In CVPR,

Cited by: §2.

[57]

Z. Wang, Z. Yuan, X. Wang, Y. Li, T. Chen, M. Xia, P. Luo, and Y. Shan (2024)

MotionCtrl: a unified and flexible motion controller for video generation.

In SIGGRAPH,

Cited by: §1.

[58]

C. Wei, Q. Liu, Z. Ye, Q. Wang, X. Wang, P. Wan, K. Gai, and W. Chen (2026)

UniVideo: unified understanding, generation, and editing for videos.

In ICLR,

Cited by: §2.

[59]

Y. Wei, S. Zhang, Z. Qing, H. Yuan, Z. Liu, Y. Liu, Y. Zhang, J. Zhou, and H. Shan (2024)

DreamVideo: composing your dream videos with customized subject and motion.

In CVPR,

Cited by: §1,

§2.

[60]

J. Wu, I. Yildirim, J. J. Lim, W. T. Freeman, and J. B. Tenenbaum (2015)

Galileo: perceiving physical object properties by integrating a physics engine with deep learning.

In NeurIPS,

Cited by: §1,

§2.

[61]

J. Wu, H. Lian, J. Yang, D. Hao, Y. Tian, Y. Tong, J. Zhu, B. Chen, Q. Qi, A. Zhang, W. He, M. Liu, J. Liu, P. Huang, and H. Jiang (2026)

LoomVideo: unifying multimodal inputs into video generation and editing.

arXiv preprint arXiv:2606.06042.

Cited by: §2.

[62]

Z. Xiao, Y. Lan, Y. Zhou, W. Ouyang, S. Yang, Y. Zeng, and X. Pan (2025)

WorldMem: long-term consistent world simulation with memory.

arXiv preprint arXiv:2504.12369.

Cited by: §2.

[63]

H. Yang, Z. Tan, J. Gong, L. Qin, H. Chen, X. Yang, Y. Sun, Y. Lin, M. Yang, and H. Li (2026)

Omni-Video 2: scaling mllm-conditioned diffusion for unified video generation and editing.

arXiv preprint arXiv:2602.08820.

Cited by: §2.

[64]

S. Yang, Y. Du, S. Ghasemipour, J. Tompson, L. Kaelbling, D. Schuurmans, and P. Abbeel (2024)

Learning interactive real-world simulators.

In ICLR,

Cited by: §1,

§1,

§2.

[65]

S. Ye, Y. Ge, K. Zheng, S. Gao, S. Yu, G. Kurian, S. Indupuru, Y. L. Tan, C. Zhu, J. Xiang, A. Malik, K. Lee, W. Liang, N. Ranawaka, J. Gu, Y. Xu, G. Wang, F. Hu, A. Narayan, J. Bjorck, J. Wang, G. Kim, D. Niu, R. Zheng, Y. Xie, J. Wu, Q. Wang, R. Julian, D. Xu, Y. Du, Y. Chebotar, S. Reed, J. Kautz, Y. Zhu, L. ”. Fan, and J. Jang (2026)

World action models are zero-shot policies.

arXiv preprint arXiv:2602.15922.

Cited by: §2.

[66]

K. Zhang, B. Li, K. Hauser, and Y. Li (2024)

AdaptiGraph: material-adaptive graph-based neural dynamics for robotic manipulation.

In RSS,

Cited by: §2.

[67]

L. Zhang, A. Rao, and M. Agrawala (2023)

Adding conditional control to text-to-image diffusion models.

In ICCV,

Cited by: §1,

§3.2.

[68]

P. Zhang, Y. Wu, M. Li, X. Bai, S. Zhao, F. Ye, C. Mou, X. Li, Z. Chen, Q. He, and M. Gao (2026)

OmniTransfer: all-in-one framework for spatio-temporal video transfer.

arXiv preprint arXiv:2601.14250.

Cited by: §2.

[69]

Z. Zhang, J. Liao, M. Li, Z. Dai, B. Qiu, S. Zhu, L. Qin, and W. Wang (2025)

Tora: trajectory-oriented diffusion transformer for video generation.

In CVPR,

Cited by: §1.

[70]

R. Zhao, Y. Gu, J. Z. Wu, D. J. Zhang, J. Liu, W. Wu, J. Keppo, and M. Z. Shou (2024)

MotionDirector: motion customization of text-to-video diffusion models.

In ECCV,

Cited by: §1,

§2.

[71]

C. Zhu, Y. Wu, S. Wang, G. Wu, and L. Wang (2025)

MotionRAG: motion retrieval-augmented image-to-video generation.

In NeurIPS,

Cited by: §2.

[72]

F. Zhu, H. Wu, S. Guo, Y. Liu, C. Cheang, and T. Kong (2025)

IRASim: a fine-grained world model for robot manipulation.

In ICCV,

Cited by: §2.

### S20 · LLM Usage Statement

[原文定位](https://arxiv.org/html/2612.34022v1#Sx1)

Supplementary Material

### S21 · A.1 Ablation on Video Encoder

[原文定位](https://arxiv.org/html/2612.34022v1#A1.SS1)

Figure A1:

Physical-property probing from various video encoders. We train a two-layer MLP upon each frozen video encoder on our synthetic training dataset and report physical-property classification accuracy (%) on held-out synthetic test videos and realistic videos from our benchmark. For RAFT we use the estimated optical flow as the representation. V-JEPA 2 achieves the highest accuracy on both test sets, while Wan2.2 VAE performs the worst.

Variant

Encoder

ControlNet Fusion

Attn. Supervision

Video Accuracy (%)

Single-reference

Multi-reference

VAE only

VAE

Cross-attn.

First latent frame

65.6

25.0

V-JEPA only

V-JEPA

Cross-attn.

First latent frame

87.8

77.5

Additive ControlNet fusion

VAE + V-JEPA

Additive

—

76.7

52.5

Without attention supervision

VAE + V-JEPA

Cross-attn.

None

83.3

42.5

All-frame supervision

VAE + V-JEPA

Cross-attn.

All latent frames

91.1

67.5

Experience Prompting

VAE + V-JEPA

Cross-attn.

First latent frame

96.7

82.5

Table A1: Ablations on model design. We report video accuracy (%) on our benchmark, pooling the three single-reference splits. Combining VAE and V-JEPA features with cross-attention fusion and attention supervision on the first latent frame gives the best results in both settings. The additive-fusion variant also omits attention supervision because it has no cross-attention map.

Model

Single Reference

Multi-

Reference

Same

Action

Similar

Actions

Different

Actions

Qwen-Wan-S

76.7

73.3

56.7

40.0

Qwen-Wan-S Fine-tuned

93.3

93.3

96.7

85.0

Experience Prompting

96.7

96.7

96.7

82.5

(a) Video accuracy (%).

EP vs.

Single Reference

Multi-

Reference

Same

Action

Similar

Actions

Different

Actions

Win

Tie

Loss

Win

Tie

Loss

Win

Tie

Loss

Win

Tie

Loss

Qwen-Wan-S

63.3

13.3

23.3

66.7

6.7

26.7

76.7

20.0

3.3

75.0

17.5

7.5

Qwen-Wan-S Fine-tuned

43.3

43.3

13.3

56.7

20.0

23.3

50.0

26.7

23.3

40.0

47.5

12.5

(b) Video realism of Experience Prompting against each baseline (Win / Tie / Loss, %).

Table A2: Benchmark comparison with the fine-tuned Qwen-Wan-S baseline. Although fine-tuning improves the baseline’s capability in inferring an object’s expected physical property when described in language (i.e. video accuracy), Experience Prompting wins over it across all benchmark splits on video realism.

In our framework, the ControlNet reads the reference videos and implicitly extracts their physical features.

A standard ControlNet implementation copies the video generator’s VAE encoder and DiT blocks. We find it hard for the ControlNet to learn object physics from the representations of Wan2.2 VAE encoder (Table A1).

Therefore, we look for other video representations to complement the VAE.

We first compare how well different video representations capture physical properties through probing experiments.

We evaluate features from frozen Wan2.2 VAE, VideoMAEv2-giant [54], InternVideo2-Stage2-1B [55], and V-JEPA2 ViT-G [1], as well as optical flow estimated by RAFT-Large [50].

For all encoders except RAFT, we average the embeddings over spatial positions within each latent frame.

For RAFT, each frame is represented by seven summary statistics of its optical flow.

For all representations, we uniformly sample eight latent frames.

For each representation, we train a two-layer MLP on all reference videos from our synthetic training dataset to classify the object physical behavior into three discretized categories (i.e. rigid, deformable, and brittle).

We evaluate the models on 600 synthetic test videos held out from training, and test their generalization to realistic videos on the reference videos from our benchmark.

Figure A1 reports the probing results.

V-JEPA 2 achieves the highest accuracy on both sets, reaching 95.4% and 80.0%, respectively, compared with 76.7% and 43.0% for the Wan2.2 VAE.

These results motivate using V-JEPA features to help the ControlNet read physical behavior from references.

We then plug the V-JEPA encoder in our ControlNet framework and train our model.

We test replacing the VAE encoder with V-JEPA, and also combining their features by passing each through a convolutional layer and adding the outputs.

As shown in Table A1, using V-JEPA alone substantially improves over using VAE features alone.

Combining the two further improves video accuracy from 87.8% to 96.7% for single-reference cases and from 77.5% to 82.5% for multi-reference cases.

We hypothesize that V-JEPA’s predictive pre-training better captures physical dynamics, while VAE features, aligned with the video generator’s latent space, help cross-attention match corresponding objects in the query and references.

### S22 · A.2 ControlNet fusion and attention supervision

[原文定位](https://arxiv.org/html/2612.34022v1#A1.SS2)

In our framework, we use cross-attention between the ControlNet and the main DiT branch and apply an attention supervision loss to train the model to match objects in the query and references.

The attention supervision loss is only calculated on the first latent video frame of the main branch DiT.

We compare this design with additive ControlNet feature fusion, cross-attention without attention supervision, and cross-attention supervised on all latent frames.

The additive-fusion variant also removes attention supervision because it does not have a cross-attention map.

Table A1 shows that all these variants underperform the full model.

In particular, using additive feature fusion or removing attention supervision reduces multi-reference accuracy from 82.5% to 52.5% and 42.5%, respectively, highlighting the importance of learning the correspondence between query objects and references.

Supervising all latent frames also performs worse than supervising only the first.

A possible explanation is that the query image only fixes the initial object positions, while later positions depend on the generated interaction, introducing training-test distribution shift.

These results support supervising reference-to-object correspondence at the known initial layout rather than at later frames whose object positions must be generated.

### S23 · A.3 Fine-tuning the Qwen-Wan-S baseline

[原文定位](https://arxiv.org/html/2612.34022v1#A1.SS3)

Figure A2: Qualitative comparison with fine-tuned Qwen-Wan-S. The fine-tuned baseline exaggerates the physical response, flattening the muffin excessively and breaking the cheese into many scattered fragments, while Experience Prompting generates more plausible deformation and fracture.

To understand if in-context adaptation to object physics may be solved directly by fine-tuning on our synthetic training data, we further present a fine-tuned Qwen-Wan-S baseline, which has the same Wan2.2-5B base model as Experience Prompting but uses texts as the “bottleneck” between the reference videos and the query. As Qwen-Wan-S has an understanding stage of inferring the physical properties from reference videos and a video generation stage given the query image, a base text prompt, and the inferred properties, we LoRA fine-tune Qwen3.5-4B and Wan2.2-5B separately on the same synthetic data that Experience Prompting is trained on, and compose them for inference.

Table A2 shows the results. We observe that fine-tuning on synthetic data leads to improved performance over the zero-shot baseline. The improvement is especially significant for the video accuracy metric, which verifies if an object from a generated video matches the expected physical property described in natural language, without evaluating the realism of the generated object behavior or how it matches the object behavior from the reference video at a finer level. Intuitively, enforcing an intermediate text-based bottleneck for the object properties could be beneficial for this metric. However, Table A2 (b) confirms that Experience Prompting wins over the fine-tuned baseline across all splits on video realism, which measures the motion and visual quality of object physical behavior as revealed in reference.

Figure A2 illustrates a major pattern behind the fine-tuned Qwen-Wan-S baseline’s losses.

The baseline often exaggerates the physical response, producing excessive flattening or fragmentation, while Experience Prompting generates more plausible responses.

Though the baseline’s outputs may match the expected property described in language and therefore pass the video accuracy criterion, they introduce artifacts especially for objects with

deformation or fracture.

This suggests that the text bottleneck may discard fine-grained information about the physical property shown in the references, highlighting the importance of our model design for video world modeling.

### S24 · Appendix B Benchmark Details

[原文定位](https://arxiv.org/html/2612.34022v1#A2)

Figure A3: Examples of our benchmark. In each example, we show a key frame of the reference video(s) and the query image.

### S25 · B.1 Benchmark construction

[原文定位](https://arxiv.org/html/2612.34022v1#A2.SS1)

Based on the number of reference videos in a test case, our benchmark has two major splits, single reference and multi-reference.

The single-reference split is further divided into the same-, similar-, and different-action splits according to the actions shown in the reference and query, with 30 test cases per split.

The multi-reference split has 40 cases.

We showcase some examples of our benchmark in Figure A3.

To build our benchmark, we first construct the single-reference split by proposing action-object-property combinations, synthesizing reference and query scenes, and finally generating reference videos.

The multi-reference split reuses the objects and their reference videos from the single-reference split, composing them into new multi-object query images.

We describe the construction process step by step in the following.

Actions.

We first define the same, similar, and different actions in our single-reference benchmark.

We create three action groups spanning diverse actions.

•

Drop, e.g., dropped from a hand, falling through the air onto the floor.

•

Press/strike, e.g., pressed by a hand, stomped on, hit with a hammer.

•

Squeeze, e.g., squeezed in one hand, squeezed between two hands, squeezed with kitchen tongs.

Our same-action split has reference and query showing the same action in different scenes.

The similar-actions split has reference and query showing two different actions from the same group.

The different-actions split uses two actions from two different groups.

Objects and properties.

We began with a catalogue of everyday objects, each paired with two properties from rigid, deformable, and brittle that are plausible for different real-world variants of the object.

An object is therefore never paired with a property that it cannot have. Candidates are drafted with the help of an LLM and reviewed by the authors.

For each action, we also listed which properties a real object can show under it (e.g., nothing stays rigid under a hydraulic press), and kept an object-action combination only if it supports at least two of the object’s properties. Objects are then assigned to the three single-reference splits.

We ensure the object properties in each split are balanced.

Scene generation.

The scenes of query images and reference videos are rendered with FLUX.2 [klein] 9B [24].

Given one object-action composition, we use GPT-5.4 to write reference and query scene descriptions that fit all of the object’s candidate properties.

We check and reject descriptions that leak the object property, such as

words like “frozen” and “hollow”.

Given the scene descriptions, FLUX.2 first generates an image as the reference video’s first frame, then edits it into the query scene so that the object appearance remains consistent.

We generate multiple candidates per image and manually select one that clearly shows the object and tools involved by the actions.

Reference video generation.

Reference videos are generated with Wan2.2-I2V-A14B from the generated reference scenes.

The prompt describes the action followed by the property-specific outcome (e.g., for a stomped soda can: “…the thin aluminium walls buckle and

crumple inward into sharp creases, and the empty can stays crushed”). The negative prompt names

the other properties’ outcomes, plus failure modes such as object breaking in mid-air.

We sample multiple seeds and iteratively refine the prompt until the generated videos are of satisfactory quality.

The multi-reference split.

We select pairs of objects from the single-reference splits that could naturally appear together and admit multiple physically plausible combinations of their properties.

We exclude combinations that would require implausible interaction outcomes, such as a soda can shattering a sculpture on impact.

We then use image editing to create query images for two types of interactions.

In 20 test cases, one object is positioned above the other, and the query action is for it to fall onto the object below.

In another 20 test cases, both objects are placed on the same surface, such as a table or the ground, and the query action is for one to roll or slide into the other.

We reuse each object’s reference videos from the single-reference splits.

Query prompts.

In our benchmark, each query image comes with one sentence that describes the query interaction but neither its outcome nor the object’s property. We create one template for each action and plug in the objects.

### S26 · B.2 Human study details

[原文定位](https://arxiv.org/html/2612.34022v1#A2.SS2)

To score our model and the baselines on the benchmark, we conduct a human study to measure video accuracy and video realism.

We create surveys on Qualtrics55

5

https://www.qualtrics.com/ and recruit raters through Prolific66

6

https://www.prolific.com/. For all studies, we recruited raters from Prolific’s Qualified AI Tasker cohort. Prolific screens participants for this cohort using assessments of comparative reasoning, fact-checking, and structured writing. 77

7

Prolific, Participants skilled at AI tasks, https://researcher-help.prolific.com/en/articles/445229-participants-skilled-at-ai-tasks.

In the video accuracy survey, raters judged whether a generated video shows the physical behavior described.

In the video realism survey, raters compare two generated videos for the same case, one from Experience Prompting and one from a baseline model.

Before starting a survey, raters are given worked examples and then have to answer two comprehension questions correctly.

These were cases with straightforward answers that are not part of the cases under evaluation.

We repeat these questions during the evaluation to check for consistency. We also include two additional attention checks per survey, where the raters have to select the video that is not random visual noise.

For each assessment item, we retain five responses from raters who pass all checks.

Video accuracy.

Raters watch one video per question and answer Yes or No to indicate whether the object responds as described.

Each question names the object, the action, and the expected physical behavior.

For example, one single-reference question asks, “does the video show a pair of kitchen tongs squeezing the meringue so that the meringue breaks into pieces?”

A multi-reference question asks, “when the clay ball rolls into the cardboard box, does the clay ball deform without breaking while the cardboard box keeps its shape without breaking?”

For multi-reference questions, raters answer Yes only if both objects behave as described.

We instruct raters to focus on changes in shape and to ignore differences in lighting, color, and texture.

Video realism.

When both Experience Prompting and a baseline pass the video accuracy evaluation for a test case, we conduct side-by-side video realism comparison.

Raters watch the reference and generated videos, and judge which reproduces the reference behavior more realistically, without knowing the underlying model.

We ask raters to consider the timing of the interaction, how the objects change shape, and how naturally they move.

Raters select one of the two videos or choose Tie if neither is better overall.

Rater agreement.

We measure the rater agreement in each survey.

For video accuracy, pairwise inter-rater agreement is 80.3%, with Fleiss’ \kappa=0.595 .

For video realism, pairwise inter-rater agreement is 62.6%, with ordinal Krippendorff’s \alpha=0.447 .

The lower agreement on video realism is partly because of the additional Tie option.

When two videos look similar, some raters choose a tie while others express a slight preference for one video.

We also observe higher agreement against lower-performing baselines, including DisMo, VAP, VFXMaster, and OmniWeaving (67.4%–81.7%), than against Qwen-Wan-S/L and GPT-6 Astra (51.8%–61.2%).

This suggests that judgments are more consistent when quality differences are clearer.

### S27 · Appendix C Implementation Details of Baselines

[原文定位](https://arxiv.org/html/2612.34022v1#A3)

Method

Base Video Model

DisMo

CogVideoX-5B-I2V

VAP

Wan2.1-I2V-14B

VFXMaster

CogVideoX-Fun-5B

OmniWeaving

HunyuanVideo-1.5 (8B)

Qwen-Wan-S

Wan2.2-TI2V-5B

Qwen-Wan-L

Wan2.2-I2V-A14B

GPT-6 Astra

— (Blender agent)

Experience Prompting

Wan2.2-TI2V-5B

Table A3: Base video model used by each method. Experience Prompting uses one of the smallest base video models among the compared methods.

In our experiments, we compare Experience Prompting with DisMo, VAP, VFXMaster, OmniWeaving, Qwen-Wan-S/L, and GPT-6 Astra.

Table A3 lists the base video model of each method.

While our model achieves the best performance on our benchmark, it uses one of the smallest base video models among the compared methods.

In our evaluation, every baseline method receives the same query prompt as Experience Prompting, which describes the interaction but not its outcome or the object’s physical property (e.g., “A foot stomps down on the soda can lying on its side.”).

VAP and OmniWeaving also accept a text prompt about the reference video.

They receive an outcome-neutral reference video caption that describes only the interaction but not the object’s physical property.

In the following, we introduce how we deploy each baseline in our task of in-context adaptation to object physics.

### S28 · C.1 DisMo

[原文定位](https://arxiv.org/html/2612.34022v1#A3.SS1)

DisMo transfers motion from a reference video to a

query image.

It learns abstract motion embeddings that are disentangled from appearance, and an image-to-video model conditioned on the motion embeddings renders the motion for new content.

We use its released model, which adapts CogVideoX-5B-I2V with conditional

LoRA adapters that inject the motion embeddings.

The LTX-Video-based model described in the paper has not been released.

To apply DisMo to our task, we use the motion extractor to derive motion embeddings from the reference video.

The image-to-video model generates a video based on the query image, prompt, and motion embeddings.

In the multi-reference setting, we apply the motion extractor to each reference separately and average the motion embeddings.

### S29 · C.2 VAP

[原文定位](https://arxiv.org/html/2612.34022v1#A3.SS2)

Video-As-Prompt (VAP) uses a reference video to transfer visual effects, motion, style, or camera behavior to a video generated starting from a query image.

We use its released version built on the Wan2.1-I2V-14B backbone.

VAP adds a parallel reference-expert branch initialized from the DiT blocks that processes one or more VAE-encoded reference videos and their captions to condition generation.

To apply VAP to our task, we provide the reference expert with a reference video and a caption describing the action it shows. The main generation branch receives the query image as the first-frame condition and a prompt describing the intended interaction in the query. Neither text specifies the objects’ physical properties or the outcome of the interaction.

In the multi-reference setting, we modify VAP’s implementation to accept two reference videos by VAE-encoding them separately and concatenating their latent sequences before passing them to the reference expert.

Each reference video’s tokens attend to their corresponding caption through cross-attention, while joint visual attention allows the query tokens to attend to both reference videos.

### S30 · C.3 VFXMaster

[原文定位](https://arxiv.org/html/2612.34022v1#A3.SS3)

VFXMaster transfers visual effects from a reference video to a video generated from a query image.

We adapt its released in-context-conditioning model built on CogVideoX-Fun-V1.1-5b-InP.

VFXMaster first uses Qwen2.5-VL-72B-Instruct to describe the reference video, then uses this description together with the reference video and query image to write a target prompt combining the query scene with the demonstrated effect.

It encodes these prompts into text tokens and VAE-encodes the reference video into latent tokens.

Then, its transformer processes the reference and target tokens together and denoises the target latents.

In our task, we retain VFXMaster’s two-stage captioning procedure.

In the single-reference setting, Qwen2.5-VL first receives the reference video and writes a description of the interaction.

It then receives the query image, the same reference video, and this description to write the target video prompt.

We additionally supply the intended query interaction and identify the query object whose behavior the reference demonstrates.

In the multi-reference setting, we run the first stage separately for each of the two reference videos.

The second stage receives both videos and their descriptions together with the query image and query prompt.

It produces one target prompt describing the interaction between the two objects.

We modify the model instructions to focus more on objects’ physical behavior.

The first stage describes the object response while omitting the reference background, lighting, and camera.

The second stage applies those responses to the query interaction while preserving the query scene.

The instructions are as follows.

During generation, we supply the query image, prompt, and each reference video with its generated description.

The single-reference case follows VFXMaster’s original inference procedure.

For the multi-reference setting, we VAE-encode each video separately and concatenate both reference latent sequences with the target sequence.

We modify the attention mask so that target video tokens can attend to both reference videos and the target caption, while each reference’s video and caption tokens attend only within their own pair.

These changes introduce no additional parameters, and we use the released weights without fine-tuning.

### S31 · C.4 OmniWeaving

[原文定位](https://arxiv.org/html/2612.34022v1#A3.SS4)

OmniWeaving supports video generation and editing conditioned on text, images, and videos.

We use its released model that combines a Qwen2.5-VL-7B multimodal encoder with a HunyuanVideo-1.5 video diffusion transformer.

Qwen2.5-VL jointly processes the query image, reference videos, and task instruction, producing contextual features that represent the requested action and visual evidence.

These features are projected into conditioning tokens that participate in joint attention with the target video tokens inside the diffusion transformer.

We evaluated the released text-image-video-to-video mode but found that it performed poorly on our task.

We therefore use image-to-video mode with reference videos supplied to Qwen2.5-VL and the query image supplied as the first-frame condition.

To apply OmniWeaving to our task, we supply Qwen2.5-VL with the query image, reference videos, and an instruction specifying the query interaction.

In the multi-reference setting, to support both references during classifier-free guidance, which combines predictions made with and without the task instruction, we disable token truncation to retain both videos and pad the text after the video tokens so the two conditioning sequences have matching lengths.

The following instructions are used for single-reference and multi-reference generation:

### S32 · C.5 Qwen-Wan-S/L

[原文定位](https://arxiv.org/html/2612.34022v1#A3.SS5)

These two-stage baselines pair Qwen3.5-4B with Wan2.2-TI2V-5B and Qwen3.5-9B with Wan2.2-I2V-A14B, respectively.

Qwen jointly reads the reference videos, query image, prompt, then predicts each object’s physical behavior and writes a video generation prompt.

We provide all three candidate physical properties and their definitions, with the true label withheld.

The generated prompt is passed unchanged to Wan, which generates the video from the query image.

We report stage-wise property accuracy in Table A4.

Both variants share the following system prompt and single- or multi-reference instructions.

In this baseline, both the MLLM prompt writing stage and the video generation stage may make mistakes in object properties.

Table A4 shows property accuracy at each stage of Qwen-Wan-S/L.

Figure 5(b) is an example where Qwen recognizes the object properties correctly but Wan generates wrong object behavior and implausible motion.

The video generation prompt of Qwen-Wan-L in that example is

“A clay ball rolls down the steep ramp, picks up speed, rolls off the end of the ramp onto the floor and runs straight into the cardboard box standing at the bottom. The clay ball deforms upon impact with the floor, flattening slightly and staying deformed. The cardboard box deforms under pressure, flattening and staying deformed.”

Model

Single-reference

Multi-reference

MLLM

Acc.

Video

Acc.†

MLLM

Acc.

Video

Acc.†

Qwen-Wan-S

84.4

75.0

75.0

50.0

Qwen-Wan-L

90.0

80.2

67.5

51.9

Table A4: Stage-wise property accuracy (%) of Qwen-Wan-S/L. MLLM Acc. measures first-stage physical-property classification accuracy. †Video Acc. measures the percentage of generated videos with correct physical properties only among cases where the first-stage MLLM predictions are correct. For multi-reference cases, both metrics require the physical properties of both objects to be correct.

### S33 · C.6 GPT-6 Astra

[原文定位](https://arxiv.org/html/2612.34022v1#A3.SS6)

We evaluate GPT-6 Astra as a coding agent with access to Blender, asking it to reconstruct and animate the query interaction given the reference videos.

Each case runs in a fresh session with an isolated workspace containing the query image, prompt, and reference videos.

The agent infers the objects’ physical responses from the reference videos and writes a Python script to generate the target video in Blender, with the ability to inspect and revise its output.

We provide a single initial instruction and let the agent work until it considers the task complete.

We use gpt-6-astra with reasoning effort set to low.

Web search, connected applications, and additional agents are disabled. Each render job uses 4 CPUs and 32 GB of memory.

Single-reference sessions took a mean of 462.8 seconds (minimum 194.2, maximum 989.9), while multi-reference sessions took a mean of 433.3 seconds (minimum 255.0, maximum 903.9). These durations include tool execution, rendering, and revisions.

The following instructions are used for the task:

### S34 · Appendix D Robot Experiment Details

[原文定位](https://arxiv.org/html/2612.34022v1#A4)

Figure A4: Demonstrations of our robot tasks. Examples here are from our collected training data. In the bridge task, the robot must build the bridge using the firm bar, while a soft bar leads to a collapsed bridge.

In the stack task, the robot must stack the soft block over the firm one.

### S35 · D.1 Robot task visualization

[原文定位](https://arxiv.org/html/2612.34022v1#A4.SS1)

We designed two object-physics-aware robot tasks, bridge and stack.

While both tasks can be simulated through PyBullet, we also implement the bridge task on a real Franka Panda arm.

We show the collected data on these tasks in Figure A4 to demonstrate these tasks.

In the bridge task, the robot must build the bridge using the firm bar, while a soft bar leads to a collapsed bridge.

In the stack task, the robot must stack the soft block over the firm one.

If the soft block is placed underneath, it collapses under the weight of the firm block.

When collecting training data and testing the models, we enrich the object diversity by varying the object colors.

We hold out a few colors for test so that the model must generalize from the training objects to testing objects.

The training and held-out colors are listed in Table A5.

Setting

Training colors

Held-out colors

Simulated robot

azure, blue, coral, cyan, green, lime, orange, orchid, rose, teal, violet, yellow

brown, charcoal, magenta

Real robot

blue, green, purple, red, white, yellow

orange, pink

Table A5: Training and held-out object colors for robot experiments. For the simulated robot, bridge and stack use the

same set of colors. In each of our test cases, at least one object is in a held-out color.

When deploying the models, we find that both Experience Prompting and the baselines achieve lower success rate than the video plan accuracy on the simulated robot stack.

We find that grasping the soft block in our simulator requires precise gripper positioning. Although the block has a side length of 7 cm, an offset of just 5 mm from its center can cause severe deformation and prevent the robot from lifting it above the firm block. We show an example in Figure A5.

Our model generates a plausible plan, but imprecision in the extracted actions causes the task to fail.

Finally, we show more qualitative results of Experience Prompting on the real-robot bridge task in Figure A7.

When both candidate video plans show a successful bridge or both show a collapsed bridge, our planning framework in Section 3.5 regenerates the plans with a different seed.

All the observed prediction errors of Experience Prompting involve a firm bar behaving as if it were soft, while predictions for soft bars are always correct.

Resampling can correct the predictions for firm bars, allowing the framework to break the tie correctly after trying multiple seeds.

This explains why our model achieves a 100% execution success rate despite a video plan accuracy of only 90.6% in Table 2.

Figure A5:

Failure case of simulated robot stack. Even though the model generates a visually reasonable plan, a 5 mm gripper position offset can cause the robot to fail to lift the 7 cm soft block.

### S36 · D.2 Implementation of inverse dynamics models

[原文定位](https://arxiv.org/html/2612.34022v1#A4.SS2)

We implement a flow-based, multi-step inverse dynamics model (IDM) to translate generated visual plans into executable actions. The implementation details are below.

Architecture and training. We instantiate the IDM with an 8-layer diffusion transformer (DiT). At each timestamp i , the IDM predicts a chunk of H end-effector position a_{i:i+H} given the two most recent frames I_{i},I_{i+1} , and a goal frame I_{i+H} . Each action consists of a 3D end-effector position and a binary gripper command. Each DiT block uses 256-dimensional hidden states and 8 attention heads, operating on H action tokens. The current frames I_{i},I_{i+1} and the goal frame I_{i+H} are separately encoded by two ResNet-18 networks into 256-dimensional features. The visual features are then concatenated with the flow time embedding to condition the velocity prediction through AdaLN-Zero. In training, we optimize the IDM with AdamW at a learning rate of 1e-4. We use H=8 across simulated and real-robot experiments.

Data Pre-processing. In both simulated and real-robot experiments, we train the IDM on the collected trajectories (300 per simulated task and 240 for the real-robot task). Therefore, the IDM has never seen the held-out colors in the test cases. Each training episode includes an 81-frame video at 832\times 480 resolution. Each video frame is first cropped to remove a region outside the workspace, and then resized to 140\times 96 . Each action dimension is min-max normalized to [-1,1] using statistics from the training data.

Inference.

We divide an 81-frame generated video plan into 10 clips, each spanning 8 time steps, with adjacent clips sharing a boundary frame.

For each clip, we provide the first two frames, I_{i} and I_{i+1} , and the last frame, I_{i+H} , to the IDM to predict H=8 end-effector positions and gripper states.

We concatenate the predicted action sequences and execute them on the robot using inverse kinematics.

### S37 · D.3 Implementation of CNN classifiers

[原文定位](https://arxiv.org/html/2612.34022v1#A4.SS3)

Our robotic planning pipeline described in Section 3.5 requires a light-weight CNN module to determine whether the generated video completes the given task.

Specifically, in the simulated and real robot bridge task, the CNN predicts whether the bar sags into the gap between the supports.

In the simulated stack task, the CNN predicts whether the stacked block tower collapses.

Data Pre-processing.

We train binary CNN classifier for each task separately, using the same expert trajectories we used to fine-tune Experience Prompting.

Each classifier sees a fixed crop of the last video frame covering the task-relevant region.

This is the region between the two supports for the bridge task, and the union of final object positions over the training set for the stack task.

Architecture and training.

The CNN classifiers have four blocks of convolutional layers initialized from scratch.

We train them with binary cross-entropy using AdamW with a learning rate of 1e-3 and weight decay 1e-4.

They are trained for 60 epochs with a batch size of 32.

We used color jitter augmentation to encourage the model to generalize to unseen colors.

Inference.

At test time, we use 0.5 as the threshold to decide whether a video plan succeeds.

To verify the models’ generalization to generated videos, we compare the classifiers against human annotations of generated plans.

They agree 98.0% of the time on simulated robot bridge, 92.4% on simulated robot stack, and 96.6% on real robot bridge.

### S38 · D.4 Implementation of robot baselines

[原文定位](https://arxiv.org/html/2612.34022v1#A4.SS4)

In Section 4.5, we evaluate three baselines on the robot tasks, including EP Robot-only, Wan-Robot, and Wan-Robot Few-shot FT.

EP Robot-only uses the same architecture as Experience Prompting without initialization from it.

Same as the fine-tuned Experience Prompting, it is trained for 20k steps on the collected robot data with all other hyperparameters the same as described in Section 3.4.

Wan-Robot is a Wan2.2-5B model fine-tuned on collected robot data without access to the reference videos.

We apply LoRA fine-tuning with a rank of 32.

It is trained for 20k steps with a batch size of four, AdamW optimizer, learning rate of 5e-5, and weight decay of 0.01.

Wan-Robot Few-shot FT further fine-tunes Wan-Robot on the two reference videos, resulting in a new checkpoint for each test case.

It is LoRA-fine-tuned for 1k steps with a batch size of 1, with the other hyperparameters same as Wan-Robot.

### S39 · Appendix E Additional Qualitative results

[原文定位](https://arxiv.org/html/2612.34022v1#A5)

Figure A8 presents additional qualitative results of Experience Prompting across diverse objects and interactions.

Videos can be viewed on our project webpage.

### S40 · Appendix F Limitations and Future Work

[原文定位](https://arxiv.org/html/2612.34022v1#A6)

Figure A6:

Synthetic-data bias in generated object interiors. The watermelon breaks and exposes red flesh, but the generated interior contains no seeds. This artifact is consistent with the uniformly colored object interiors in our synthetic training data.

Bias from synthetic data.

Our synthetic training data introduces bias that object interiors have uniform colors and lack detailed internal structures.

Experience Prompting inherits this bias.

As shown in Figure A6, the generated watermelon breaks on impact and reveals red flesh, but omits the seeds.

This illustrates that generating the intended physical response does not guarantee realistic details on newly exposed surfaces.

Adding realistic interior textures and structures to the synthetic objects could help reduce this bias.

Broader physical properties and reasoning.

An important direction is to extend Experience Prompting to a wider range of physical properties.

Some cross-scenario transfers may also require complex reasoning about hidden object structure.

For example, observing an object that looks heavy float on water may suggest that it is hollow.

If the object is later smashed, the model would need to generate a fracture outcome consistent with this possible hollow structure.

This may pose a greater challenge to our framework.

Figure A7: Qualitative results of Experience Prompting on the real robot bridge task. In Case 2, Experience Prompting generates a collapsed bridge in both video plans with seed 1, resulting in a tie. Our pipeline then regenerates the videos with seed 2, where the video plan of the orange bar is corrected.

Figure A8: Additional qualitative results of Experience Prompting.
