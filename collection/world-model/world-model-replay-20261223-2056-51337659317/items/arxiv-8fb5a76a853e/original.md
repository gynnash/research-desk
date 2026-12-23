---
schema_version: 1
kind: original_snapshot
title: 'Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied
  Intelligence'
source_id: paper-765484d2-17b4-4242-b65b-507900027ac4
source: arXiv
authors:
- Ren, Haoxiang
- Sheng, Yifei
- Wang, Haonan
- Xu, Runjie
- Tang, Nan
- Zhang, Botao
- Ye, Junyin
- Yang, Xiang
- Shou, Suyao
- Lv, Ning
- Chen, Yirui
- Lu, Bowen
- Tang, Kaiqiang
- Luo, Fan-Ming
- Lin, Haoxin
- Yu, Yang
published_at: '2026-12-21'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.34257v1
captured_at: '2026-12-23T13:47:01.138998+00:00'
content_sha256: 7ac85098cba26951e3edbe559fff27a6c8691566053f56cedcbc8c8b15f6be71
coverage: full_text
research_coverage: full_text
---

# Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied Intelligence

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.34257v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.34257v1)；响应 SHA-256：`30122fe8ce1e432704e3ff44f593ccbfafa93d8acdd6e17031a4170283c056de`；抓取时间：2026-12-23T13:46:32.665158+00:00。
- [text/html](https://arxiv.org/html/2612.34257v1)；响应 SHA-256：`d347410df00fc36e8c2de5811dad18c6f7a0f7ba21fb52bb24c5833225116ea2`；抓取时间：2026-12-23T13:46:37.783949+00:00。

## 抽取正文

### S1 · Front matter

[原文定位](https://arxiv.org/html/2612.34257v1)

\epigraphnoindent

Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied Intelligence

TECHNICAL REPORT

Haoxiang Ren * 1

Yifei Sheng * 1

Haonan Wang * 1

Runjie Xu * 1

Nan Tang 1

Botao Zhang 1

Junyin Ye 1

Xiang Yang 1

Suyao Shou 1

Ning Lv 1

Yirui Chen 1

Bowen Lu 1

Kaiqiang Tang 1

Fan-Ming Luo 1

Haoxin Lin † 1

Yang Yu 2

††footnotetext: *Equal contribution †Corresponding author (haoxin.lin@cirquar.ai).

1Cirquar Technologies 2School of Artificial Intelligence, Nanjing University.

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.34257v1#abstract1)

Developing general-purpose robots calls for scalable learning systems that can translate diverse experience and additional computation into continual improvements in capability. Offline world model-based reinforcement learning (MBRL) offers a promising path toward this goal by allowing vision-language-action (VLA) models to learn from imagined interactions grounded in past robot experience. However, scaling this approach requires efficiently coordinating rollout generation and policy optimization while accommodating diverse world models and learning algorithms. To this end, we introduce Rehearsal, a flexible and high-performance framework for large-scale offline MBRL that combines customizable learning workflows with efficient distributed execution. To support effective policy learning within Rehearsal, we develop Saros, a unified action-conditioned world model trained on 5,000 hours of heterogeneous robot experience, and RIMPO, a rubric-guided policy optimization algorithm. RIMPO explores alternative actions in Saros through short rollouts branched from critical decision points and uses task-specific rubrics to assess task progress and execution quality. Through large-scale experiments, we demonstrate near-linear scaling of rollout throughput with computational resources and growing benefits of model-based post-training with increasing amounts of offline robot experience. In our performance experiment at scale, RIMPO leverages 2,000 hours of robot experience to improve average task success from 62.3% to 87.4% across 200 real-world manipulation tasks and 3 embodiments.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.34257v1#S1)

Building general-purpose robots requires learning systems that can translate diverse experience and additional computation into broader and more reliable capabilities. Recent advances in large-scale imitation learning have enabled vision-language-action (VLA) models and world action models (WAMs) to acquire diverse skills from heterogeneous demonstrations (Black et al., 2024; Ye et al., 2026). However, imitation learning remains focused on reproducing expert behavior rather than optimizing task performance. The behavior being imitated is itself often sub-optimal, placing a practical ceiling on the performance achievable through imitation alone (Intelligence et al., 2025a). In addition, even small errors in reproducing expert behavior can compound over successive decisions and ultimately lead to task failure (Xu et al., 2020; Rajaraman et al., 2020). Going beyond imitation requires policies to learn from the consequences of their own actions and continually refine their behavior, a form of learning formalized by reinforcement learning (RL) (Sutton and Barto, 2018; Intelligence et al., 2025a).

However, scaling online RL on physical robots requires large amounts of real-world interaction, large robot fleets, and considerable human effort for supervision, environment resets, and failure recovery (Chen et al., 2025a; Li et al., 2026). These hardware and operational demands can make large-scale training across diverse tasks and embodiments impractical. In contrast, offline world model-based reinforcement learning (MBRL) allows policies to revisit past experience and learn from the predicted consequences of alternative actions (Janner et al., 2019; Yu et al., 2020). Beyond expert demonstrations, suboptimal and failed executions also provide data for learning world dynamics and starting points for imagined rollouts. By generating imagined experience in parallel, MBRL allows policy learning to scale with computation without a proportional increase in physical robots or human labor (Zhang et al., 2026b; Zhu et al., 2026). Moreover, world models and reward models can draw on knowledge acquired from large-scale video and vision-language datasets, extending the sources of knowledge available for policy learning beyond robot interaction data alone.

Figure 1:

Scaling offline world model-based RL with Rehearsal.

Rehearsal combines customizable learning workflows with efficient distributed execution. We use it to train VLA policies in Saros, a unified action-conditioned world model developed through continued pretraining on 5,000 hours of heterogeneous robot experience. Within Saros, RIMPO explores alternative actions at critical decision points and uses task-specific rubrics to assess task progress and execution quality over short imagined rollouts. To study how policy performance scales with offline data, we use the in-house portion of the Saros pretraining corpus, comprising 2,000 hours of robot experience spanning 200 real-world tasks across 3 embodiments.

Realizing this potential in scaling offline MBRL requires a framework that supports both efficient execution and flexible learning workflows. Unlike imitation learning on a fixed dataset, MBRL continually generates experience as the policy evolves, requiring a framework that efficiently coordinates and executes the rollout generation and policy optimization stages at scale. The value of this experience also depends on world models that can learn from increasingly large and heterogeneous robot datasets and faithfully predict action outcomes across diverse tasks, environments, and embodiments. However, accurate predictions alone do not ensure effective policy improvement. Learning from imagined experience requires comprehensive reward signals that provide informative feedback on robot behavior, together with policy optimization methods that make effective use of this feedback.

In this work, we introduce Rehearsal, a framework for developing and scaling offline MBRL methods for VLA models. Its lightweight, modular core organizes rollout generation and policy optimization into a common distributed workflow. Within this workflow, rollout procedures and optimization algorithms can be customized to control how imagined experience is generated and used for policy learning. To execute these workflows efficiently, Rehearsal supports colocated or decoupled inference and training according to the workload and available resources. In either configuration, both the world model and reward model are served natively through SGLang to benefit from its inference optimizations (Zheng et al., 2024).

To support effective policy learning from heterogeneous robot experience, we introduce Saros, a unified action-conditioned world model trained on 5,000 hours of robot interaction data. Building on a pretrained video model (Wang et al., 2025), we develop a training recipe that accounts for embodiment-specific dynamics while accommodating varying camera configurations, spatial resolutions, and prediction horizons. For downstream VLA policy optimization, Saros serves as a learned environment that jointly predicts future multi-view observations and robot states conditioned on visual history and action sequences, enabling closed-loop imagined interactions.

To translate these imagined interactions into policy improvement, we introduce RIMPO, a policy optimization algorithm that uses task-specific rubrics to provide comprehensive feedback on robot behavior (Gunjal et al., 2026). Each rubric defines explicit criteria for assessing task progress and execution quality. A judge model scores each generated execution against the applicable criteria and aggregates the scores into a reward, allowing partial executions to be assessed without task completion. RIMPO therefore uses short rollouts branched from recorded states (Janner et al., 2019) to explore alternative actions and optimizes the policy directly from the resulting rubric scores, avoiding value bootstrapping and keeping prediction horizons limited (Zhang et al., 2026b; Zhu et al., 2026). To use the rollout budget more efficiently, RIMPO selects decision-centric keyframes as rollout starting points, directing computation toward states where action choices can substantially affect task outcomes (Sheng et al., 2026).

We conduct extensive experiments in simulation and on real robots to evaluate the effectiveness and scalability of our approach. Rehearsal enables efficient generation of imagined experience at scale, achieving 94.2% rollout throughput scaling efficiency from 4 to 256 GPUs and a 2.30\times end-to-end training speedup over RLinf (Yu et al., 2026a). Beyond computational efficiency, we examine how effectively such experience supports policy learning. Among the evaluated world models, Saros achieves the highest prediction fidelity and yields the largest downstream policy improvement on RoboCasa. Building on Saros, RIMPO achieves the highest task success rates among the evaluated methods on both RoboCasa and RoboDojo. To further investigate how offline MBRL scales with robot experience, we conduct a large-scale study using 2,000 hours of in-house data spanning 200 real-world manipulation tasks across 3 embodiments. Our scaling experiments show that policies post-trained with RIMPO continue to make steady gains from additional robot experience even as the returns to imitation learning diminish. The resulting performance gap grows with data scale, reaching 25.1 percentage points in average task success with the full dataset.

### S4 · 2.1 Overview

[原文定位](https://arxiv.org/html/2612.34257v1#S2.SS1)

Figure 2: Overview of Rehearsal. A flexible, scalable, and high-performance framework for world model-based RL, with interchangeable components and customizable workflows.

Rehearsal organizes policy learning into two stages: rollout generation and policy optimization (Figure 2). Rollout generation couples policy inference with world model prediction in a closed loop initialized from recorded observations and task instructions. The world model predicts future observations conditioned on the observation history and the policy’s action sequences, allowing imagined trajectories to unfold through successive policy decisions. These trajectories are scored by the reward model and used to optimize the policy, which then interacts with the world model to generate the next round of imagined experience.

Scaling MBRL calls for a shared infrastructure that supports both method development and large-scale policy training. Such infrastructure must accommodate advances in world modeling, reward assignment, and policy optimization, while allowing the interactions among these components to be tailored to different learning methods. The complete workflow must also execute efficiently across different resource configurations, making effective use of additional computation for policy learning. These requirements motivate Rehearsal’s design philosophy of flexibility and performance.

### S5 · 2.2 Modular Architecture and Customizable Workflows

[原文定位](https://arxiv.org/html/2612.34257v1#S2.SS2)

Rehearsal encapsulates the policy, world model, reward model, and learning algorithm as separate modules with well-defined interfaces. An embodiment module captures the robot’s observation, state, and action conventions, together with the organization of its recorded data. A common trajectory representation standardizes the data exchanged among these modules during rollout generation, reward assignment, and policy optimization. Components are assembled through configuration, allowing the same rollout and training infrastructure to support different robot datasets, models, and learning algorithms.

Different learning methods place different requirements on how imagined experience is generated and used for policy learning. Following slime (Zhu et al., 2025c), Rehearsal exposes the training and rollout procedures as explicit control logic, allowing researchers to determine how the modules are coordinated. The training procedure specifies how stages are organized and allows them to be reordered, extended, or replaced. Within rollout generation, a customizable procedure governs the interaction among the policy, world model, and reward model, including when rewards are assigned, how far trajectories unfold, and when they terminate. The selection of initial observations from recorded data is likewise customizable and can adapt during training, supporting curricula and data selection strategies. Rehearsal separates these workflow decisions from distributed execution, allowing the same learning procedure to scale from a single node to multi-node clusters through configuration.

### S6 · 2.3 Built for Performance

[原文定位](https://arxiv.org/html/2612.34257v1#S2.SS3)

Generating and evaluating imagined rollouts requires repeated inference with large generative world models and reward models, making inference efficiency a key factor in the computational cost of policy learning.

Following slime, Rehearsal natively serves the world model and reward model through SGLang, allowing both components to benefit directly from its inference optimizations.

Efficient inference engines alone do not guarantee high utilization. Within each trajectory, policy inference and world model prediction are sequentially dependent, while reward assignment requires the corresponding generated observations. Processing trajectories one at a time therefore leaves model services waiting for inputs while other stages execute. Rehearsal advances multiple trajectories concurrently and dynamically batches their pending requests to each model. By drawing requests from trajectories at different stages, this design exposes independent work for parallel execution and reduces the idle time caused by dependencies within individual trajectories.

Data movement presents a further challenge to distributed execution. Whereas rollouts in RL for language models consist of compact token sequences, rollouts in world model-based RL carry large volumes of generated video frames. Rehearsal keeps these frames on the node where they are generated, allowing subsequent policy inference and reward assignment to access them locally. Only the inputs required for policy optimization are transferred directly to the training workers that consume them, while updated policy weights are synchronized for subsequent rollouts. This design limits the movement of intermediate visual data and reduces coordination overhead as rollout generation scales across nodes.

Rehearsal translates additional GPUs into nearly proportional increases in the generation of imagined experience, retaining 94.2\% rollout throughput scaling efficiency when scaling from 4 to 256 GPUs (Figure 3(a)). The comparison with RLinf shows that the largest runtime reductions occur in rollout generation and reward assignment, the two stages that dominate execution time. Improvements in these stages contribute to a 2.30\times end-to-end speedup (Figure 3(b)).

Figure 3: Scalability and performance of Rehearsal. (a) Throughput scaling with the number of GPUs. (b) Per-phase time comparison between Rehearsal and RLinf.

### S7 · 3 Saros: A Unified Action-conditioned World Model

[原文定位](https://arxiv.org/html/2612.34257v1#S3)

Figure 4: Overview of Saros. Saros jointly predicts future multi-view observations and robot states using a shared diffusion transformer. The model incorporates embodiment-aware action features through cross-attention to the full action sequence and time-local modulation.

We introduce Saros (Figure 4), a unified action-conditioned world model that accommodates heterogeneous robot embodiments and camera configurations within a single architecture. Conditioned on the visual history and the robot’s actions, Saros jointly predicts future multi-view observations and robot states, and is designed to serve as a world model for rollout generation in Rehearsal. Saros builds on the pretrained Wan2.2-TI2V-5B video diffusion model (Wang et al., 2025), retaining its spatial and temporal priors while extending it with embodiment-aware action conditioning and flexible multi-view processing. To learn from robot data with diverse camera setups and temporal structures, we further train the model with variable spatial resolutions, conditioning lengths, and prediction horizons.

### S8 · Action Conditioning.

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS1.SSS0.Px1)

We adopt a shared action representation based on relative end-effector motion and gripper commands (Aditi et al., 2026), together with velocity commands for base and torso control. For each arm, translation and rotation are defined at the chunk level, with every target pose in an action chunk expressed relative to the end-effector pose at the start of the chunk, while the gripper component specifies its target state. These chunk-level offsets encode commanded motion rather than displacements reconstructed from observed states, so the world model can learn the discrepancy between commands and their realized effects, which arises from embodiment-specific execution dynamics and interactions with the environment. Within this shared representation, we project normalized actions into the DiT hidden space through an embodiment-aware mapping and augment the resulting features with a learned embodiment embedding. The text conditioning further describes the action and state conventions of the corresponding robot. In addition, preceding visual observations and their associated commands provide evidence of how the robot has recently executed its commands. The shared action representation thus allows motion semantics to transfer across robots, while the embodiment-specific conditioning and the recent interaction history capture how each robot realizes a given command.

Saros injects the projected action features through two complementary pathways that associate commands with the visual changes they cause. The global pathway reuses the pretrained cross-attention layers, allowing each video and state token to attend to the full command sequence of the clip. The local pathway complements this content-based access by modulating the diffusion conditioning of each latent time step with the commands executed within its frames, making the temporal correspondence between commands and visual dynamics explicit. Zero-initialized gates make both pathways contribute nothing at initialization, allowing the model to gradually adapt its pretrained spatial and temporal representations to action-conditioned robotic dynamics.

### S9 · Multi-View and State Prediction.

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS1.SSS0.Px2)

To serve modern VLAs, which take multi-view observations and robot states as input (Intelligence et al., 2025b), Saros predicts synchronized observations from multiple cameras together with the corresponding robot states at each future time step. Instead of tiling the camera images into a fixed composite layout (Guo et al., 2025), Saros encodes each camera stream separately with the shared Wan2.2 VAE (Wang et al., 2025) and assigns it the same 3D rotary positional encoding (RoPE) it would receive as a standalone video. Each view retains the tokenization and positional structure of a standalone video, allowing cameras to be added or removed without redesigning a composite image layout. The latent sequences of all views are then concatenated and processed jointly, allowing self-attention to exchange information across cameras. Robot states join this sequence as additional tokens aligned with the video timeline, allowing information to be exchanged between state and visual tokens during prediction.

The shared positional encoding does not explicitly identify the camera associated with each video token. We therefore pair each view with its own prompt, which combines the task instruction with a description of the camera, such as its mounting position and viewpoint, and restrict text cross-attention so that the tokens of each view attend only to their own prompt. The action sequence, in contrast, is shared by all synchronized views, which observe one and the same robot motion. Conditioning each view on its own camera description and on the common commands allows the model to learn how the same motion appears differently across viewpoints, for instance as arm movement within an external view and as motion of the entire scene within a wrist-mounted view.

### S10 · Variable Resolution and Horizon.

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS1.SSS0.Px3)

Because each camera stream is tokenized on its own latent grid rather than stitched into a composite image, the model accepts observations at different spatial resolutions and aspect ratios. Within each sample, all views share the same resolution, remain temporally synchronized, and are conditioned on the same action sequence. The same flexibility extends to the temporal dimension. Inspired by the direct multi-step prediction principle of any-step dynamics models (Lin et al., 2025; Lin et al., 2026), each model invocation jointly predicts a variable-length sequence of future multi-view observations and robot states from the available history and the corresponding action sequence, rather than recursively composing fixed-step transitions.

### S11 · 3.2 Data

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS2)

We curate the training data for an action-conditioned world model that supports downstream policy improvement. During policy optimization, candidate action sequences are evaluated through short rollouts branched from the same observed state. The model therefore needs to resolve how differences in robot actions affect contact and object motion over the next few steps. This objective guides both the composition of our training corpus and the selection of individual clips.

### S12 · Data Sources.

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS2.SSS0.Px1)

Our downstream platforms are primarily bimanual robots and single-arm manipulators, so we emphasize data from robots with similar kinematics and control interfaces.

The continued pretraining (CPT) mixture comprises 5,000 hours of robotic interaction from RoboMIND (Wu et al., 2024), RoboTwin (Chen et al., 2025b), the Galaxea Open-World Dataset (Jiang et al., 2025a), DROID (Khazatsky et al., 2024), RoboChallenge (Yakefu et al., 2025), and RoboDojo (Chen et al., 2026), together with in-house real-world data collected on ALOHA, BAJIE and Unitree G1-D robots. It spans simulated and real-world tasks ranging from basic object interactions in controlled tabletop settings to multi-stage manipulation in everyday environments. Each trajectory pairs robot states and actions with either a single camera view or synchronized observations from multiple cameras. These recordings cover external, head-mounted, and wrist-mounted views at varying resolutions and aspect ratios.

### S13 · Data Curation.

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS2.SSS0.Px2)

We prioritize clips that show both a fine-grained manipulation and its immediate physical outcome, such as how the gripper contacts an object and whether the object moves with it during a lift. We discard segments with misaligned action and video timestamps, camera streams that capture different phases of the same interaction, or motion blur that obscures the interaction. We also exclude segments in which task-relevant scene changes cannot be inferred from the observation history and recorded actions. Typical cases include an object appearing with no indication of its origin in the available views or a person intervening to reposition the target during execution.

### S14 · Training Stages.

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS3.SSS0.Px1)

Saros is trained in two stages using a flow-matching objective. Starting from the pretrained Wan2.2 weights, we first perform continued pretraining (CPT) on a multi-embodiment mixture (Section 3.2), through which the model learns action-conditioned dynamics across robots, viewpoints, and tasks. We then fine-tune the resulting checkpoint on downstream robot data, adapting it to the target camera configurations, control interfaces, and task distributions.

### S15 · Training across Heterogeneous Configurations.

[原文定位](https://arxiv.org/html/2612.34257v1#S3.SS3.SSS0.Px2)

Robot datasets differ widely in camera format, number of cameras, and temporal structure. To accommodate these differences within a shared model, we vary spatial resolution, conditioning length, prediction horizon, and view count during training. Spatially, we randomly sample the resolution of each training clip from configurations covering aspect ratios of 16{:}9 , 4{:}3 , and 1{:}1 , so that the model is not tied to the camera format of any single dataset. Temporally, we vary the conditioning length and prediction horizon across clips, exposing the model to histories and prediction intervals of different lengths. For each training clip, we retain all primary views and independently drop each auxiliary view with probability p . The resulting clips differ in length, view count, and resolution, and we batch them with sequence packing (Dehghani et al., 2023) under a per-GPU token budget, which avoids padding every sample to the largest configuration and keeps training efficient.

### S16 · Rubrics as Rewards.

[原文定位](https://arxiv.org/html/2612.34257v1#S4.SS1.SSS0.Px1)

Figure 5: Rubric-based rewards for four grasp attempts. Each segment reward is the weighted mean of the applicable scores. Dashes mark inapplicable criteria.

Consider two attempts to place a mug on a shelf. In the first, the gripper closes on empty space. In the second, the robot lifts the mug but drops it just before reaching the shelf. A binary success reward assigns the same score to both attempts, giving the policy no credit for the successful grasp. Following Gunjal et al. (2026), we define a rubric for each task with explicit criteria for assessing task progress and execution quality. In this example, lifting the mug off the table marks progress toward the goal, while the stability of the grasp during transport reflects execution quality. We aggregate the scores for the applicable criteria into a single reward for policy optimization.

### S17 · Short-Rollout Adaptation.

[原文定位](https://arxiv.org/html/2612.34257v1#S4.SS1.SSS0.Px2)

Using these rubric-based rewards for world model-based policy optimization requires an evaluation that remains informative over short imagined rollouts. Short rollouts limit the accumulation of model errors (Janner et al., 2019), but may end before the task or even an individual sub-skill is completed. We therefore adapt rubrics to assess the operations and consequences observable within each execution segment. Specifically, we define task criteria by translating task-success requirements into evaluation standards for constituent sub-skills. These criteria assess the validity of task-required operations and their observable effects, allowing ongoing execution and partial progress to be evaluated without requiring sub-skill completion. We complement them with quality criteria that assess task-specific aspects of how the corresponding operations are executed, such as alignment precision, control stability, and motion smoothness. Applicability is determined by the contextual conditions specified for each criterion, rather than by whether its requirements are satisfied. A requirement whose applicability conditions hold therefore remains subject to evaluation when the corresponding operation is omitted or performed incorrectly. This distinguishes requirements that do not apply from those that the execution fails to satisfy, while retaining informative feedback within the rollout horizon.

### S18 · Rubric Generation.

[原文定位](https://arxiv.org/html/2612.34257v1#S4.SS1.SSS1.Px1)

We use a rubric-generation agent to translate these evaluation principles into task-specific rubrics. Guided by the task specification, the agent actively examines successful and failed trajectories, consulting relevant execution segments and keyframes to identify constituent sub-skills, required operations, and observable indicators of progress, failure, and execution quality. Based on this evidence, it formulates criteria with applicability conditions and scoring anchors tailored to short execution segments. Each quality criterion is linked to the task criteria governing the corresponding operation, restricting its evaluation to the relevant execution context without requiring those task criteria to be satisfied. Ongoing or unsuccessful operations can therefore still be assessed for execution quality when the relevant behavior is observable. The resulting rubrics undergo review by both a validation agent and human reviewers before use. We conduct rubric generation and validation offline and retain one fixed rubric per task across rollout contexts and branches, separating the construction of task-specific evaluation standards from repeated execution grading during policy optimization.

### S19 · Rubric Grading.

[原文定位](https://arxiv.org/html/2612.34257v1#S4.SS1.SSS1.Px2)

For a task instruction q , let \mathcal{R}_{q} denote its fixed rubric containing K_{q} criteria. Given the multi-view observations \mathbf{O}_{\sigma} of an execution segment \sigma , the reward model produces criterion-level judgments conditioned on the instruction and rubric:

\bigl\{(m_{i},s_{i})\bigr\}_{i=1}^{K_{q}}=f_{\phi}\bigl(q,\mathcal{R}_{q},\mathbf{O}_{\sigma}\bigr),

(1)

where m_{i}\in\{0,1\} indicates whether criterion i applies, and s_{i} is its score according to the rubric-defined scoring anchors, with higher scores indicating better satisfaction of the corresponding standard. We aggregate these judgments into a segment reward using an applicability-masked weighted average:

r_{\phi}(\sigma,q)=\frac{\sum_{i=1}^{K_{q}}w_{i}m_{i}s_{i}}{\sum_{i=1}^{K_{q}}w_{i}m_{i}},

(2)

where w_{i}\geq 0 is a criterion weight fixed per task and shared across rollout contexts and branches. Inapplicable criteria are excluded from both the weighted score and its normalization, rather than treated as failures (Figure 5). The resulting segment rewards contribute to the branch returns used for policy optimization.

### S20 · 5 RIMPO: Rubric-Guided World Model-Based Policy Optimization

[原文定位](https://arxiv.org/html/2612.34257v1#S5)

With sparse task-completion rewards, existing world model-based VLA policy optimization approaches often face a trade-off between obtaining task-outcome feedback and limiting model error accumulation.

Full-horizon rollouts provide such feedback (Zhu et al., 2026), but compounding model errors can undermine policy learning.

Short-horizon branched rollouts limit this accumulation, but may rely on value bootstrapping to estimate returns beyond the rollout horizon (Zhang et al., 2026b), making policy learning sensitive to value-estimation errors.

We instead define a horizon-reduced policy optimization objective directly over short imagined executions, using rubric-based evaluations of task-relevant progress and execution quality without requiring task completion.

Our approach combines three components:

(1) short-horizon branched rollouts to limit model error accumulation;

(2) selective branched rollouts to concentrate computation on critical decision points; and

(3) rubric-based PPO to learn directly from fine-grained execution feedback without value bootstrapping.

### S21 · Short-horizon Branched Rollouts.

[原文定位](https://arxiv.org/html/2612.34257v1#S5.SS0.SSS0.Px1)

Following Zhang et al. (2026b), we adopt short-horizon branched rollouts to mitigate error compounding.

Instead of rolling out full-horizon trajectories starting from the initial state, we initiate rollouts from states sampled from offline trajectories.

At each rollout step, the policy outputs an action chunk, and the world model predicts the resulting multi-view observations and robot states, which serve as inputs to the next policy decision.

We truncate each rollout to a short horizon to limit error accumulation across successive model-generated transitions.

This decouples the model rollout horizon from the task horizon, allowing the amount of model-generated data to scale with the number of rollouts while keeping individual rollouts short.

### S22 · Selective Rollout Starts.

[原文定位](https://arxiv.org/html/2612.34257v1#S5.SS0.SSS0.Px2)

The utility of model-generated experience for policy improvement varies across states, motivating selective allocation of the rollout budget (Sheng et al., 2026).

Robot trajectories often contain extended periods of routine motion, whereas task success may depend on precise control during grasping, placement, or insertion.

Uniform sampling of rollout starting states can allocate a large share of the rollout budget to states where the policy already performs reliably and further refinement may yield limited gains.

At critical decision states, however, small changes in actions can strongly influence subsequent object interactions and task outcomes.

Prior to training, we combine agent-based screening with human review to select a fixed set of decision-centric keyframes from offline trajectories for rollout initialization.

### S23 · Rubric-based PPO.

[原文定位](https://arxiv.org/html/2612.34257v1#S5.SS0.SSS0.Px3)

We optimize the policy with PPO (Schulman et al., 2017) using the rubric-based rewards defined in Section 4.

For each short imagined branch \sigma generated by the rollout policy under task instruction q , we evaluate the entire branch as a single execution segment.

We use the resulting rubric score R_{\sigma}=r_{\phi}(\sigma,q) (Eq. 2) as the branch return, without value bootstrapping at the endpoint.

Let x_{\sigma,0} denote the starting context of \sigma .

We train a critic V_{\psi} to predict R_{\sigma} from x_{\sigma,0} and use its prediction as the baseline for the branch-level advantage estimate

A_{\sigma}=R_{\sigma}-V_{\psi}(x_{\sigma,0}),

(3)

which is shared across all action chunks in the branch.

We standardize these advantages across the rollout batch to obtain \widehat{A}_{\sigma} and update the policy \pi_{\theta} by maximizing the clipped PPO surrogate objective,

\mathcal{L}(\theta)=\mathbb{E}_{\sigma,j}\!\left[\min\!\left\{\rho_{\sigma,j}(\theta)\,\widehat{A}_{\sigma},\,\operatorname{clip}\!\left(\rho_{\sigma,j}(\theta),1-\epsilon,1+\epsilon\right)\widehat{A}_{\sigma}\right\}\right],

(4)

where j indexes action chunks in \sigma and \epsilon is the clipping parameter.

We compute the likelihood ratio \rho_{\sigma,j}(\theta) of the current policy to the rollout policy following Flow-GRPO (Liu et al., 2025).

### S24 · 6 Experiments

[原文定位](https://arxiv.org/html/2612.34257v1#S6)

A recorded trajectory shows what followed the robot’s actions, leaving the consequences of other choices at the same states unobserved. RIMPO revisits those choices in short imagined rollouts. We test whether learning from these alternatives helps the policy complete tasks more often in simulation and on real robots.

### S25 · 6.1 Experimental Setup

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS1)

We use RoboCasa (Nasiriany et al., 2026) and RoboDojo (Chen et al., 2026) in simulation and recordings from BAJIE, ALOHA, and Unitree G1-D, covering single-arm and bimanual manipulation with different camera layouts. We compare predicted and recorded observations using peak signal-to-noise ratio (PSNR), structural similarity (SSIM (Wang et al., 2004)), and perceptual distance (LPIPS (Zhang et al., 2018)), averaging each metric over camera views. For robot state, we report normalized root mean squared error (nRMSE). Each reward model receives the observations from a short execution segment, the task instruction, and its rubric. For both simulated and real-robot segments, we report criterion-level accuracy against reference rubric annotations. We evaluate policies by task success rate.

For each simulation benchmark, we collect offline trajectories in one full evaluation of the initial policy trained by supervised fine-tuning (SFT). RoboCasa contributes 2,500 trajectories (50 episodes on each of 50 tasks). RoboDojo contributes 4,200 trajectories across 8 long-horizon, 12 generalization, and 8 precision tasks. We run 50 episodes per task for each of three seeds, with 25 standard and 25 randomized episodes per seed on the generalization tasks.

### S26 · Baselines.

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS1.SSS0.Px1)

We post-train Cosmos3-Edge (Aditi et al., 2026) and GigaWorld-1 Pro (GigaWorld Team et al., 2026) on the same data as Saros and express the recorded actions in each model’s native format. For reward evaluation, we compare Qwen3.8-27B before and after fine-tuning with GPT-6 Astra (high). Policy baselines include the initial imitation policy, the model-based methods VLA-MBPO (Zhang et al., 2026b), WMPO (Zhu et al., 2026), and WoVR (Jiang et al., 2026), and the advantage-conditioned offline RL method used in \pi_{0.6}^{*} (Intelligence et al., 2025a).

### S27 · 6.2.1 Prediction Fidelity on Seen Embodiments

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS2.SSS1)

Following adaptation (Section 3.3), we evaluate action-conditioned predictions using 100 held-out trajectories from RoboCasa and RoboDojo, along with 50 held-out trajectories per real-robot platform. Saros outperforms the other evaluated world models on all four metrics in both simulation and real-world evaluations (Table 1). Appendix A.1 provides detailed simulation results by benchmark and camera view.

Table 1: World model evaluation.

Model

Video

State

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

nRMSE \downarrow

Simulation

Cosmos3-Edge

24.73

0.8287

0.0992

0.0479

GigaWorld-1 Pro

22.09

0.7789

0.1716

0.2148

Saros (Ours)

26.99

0.8576

0.0790

0.0383

Real world

Cosmos3-Edge

24.06

0.7801

0.1540

0.2034

GigaWorld-1 Pro

22.26

0.7394

0.2181

0.3749

Saros (Ours)

25.74

0.8081

0.1242

0.1523

### S28 · 6.2.2 Adaptation to a New Embodiment

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS2.SSS2)

To assess transfer to a new embodiment, we adapt Saros to AgiBot G1, which was excluded from continued pretraining, and evaluate it on EWMBench (Yue et al., 2025). The evaluation uses 21 held-out episodes spanning seven tasks to assess scene consistency, end-effector motion, and the order of instructed actions. EnerVerse-AC (Jiang et al., 2025b), pretrained primarily on AgiBot data, is conditioned on a rendered projection of the same recorded end-effector trajectory provided to Saros. Scores for the remaining models are taken from prior work (Zhang et al., 2026a), with general video models conditioned only on the instruction and initial observation. Saros achieves the best overall performance on EWMBench (Table 2), with a particular strength in dynamics consistency.

Table 2: Video prediction on EWMBench after adapting Saros to AgiBot G1.

Model

Scene

Motion

Semantics

Overall

SceneC

HSD

Dyn

nDTW

Diversity

BLEU

CLIP

Logics

General video models

Veo3

0.8415

0.2130

0.1932

0.1613

0.0221

0.2139

0.8965

0.9474

3.49

Wan2.6

0.6712

0.2034

0.0900

0.1715

0.0502

0.1616

0.8743

1.0000

3.22

Kling26

0.8211

0.3272

0.1822

0.3423

0.0173

0.2591

0.9014

1.0000

3.85

LTX-2

0.7850

0.2076

0.1283

0.2443

0.0120

0.1425

0.8869

0.5000

2.91

Sora2

0.8526

0.2807

0.3494

0.2754

0.0314

0.2466

0.9100

0.9474

3.89

Embodied world models

Cosmos

0.7963

0.2500

0.2052

0.2533

0.0803

0.1230

0.8458

0.7333

3.29

GigaWorld

0.8707

0.3050

0.0849

0.2783

0.0278

0.2048

0.8873

0.9000

3.56

LVP

0.8795

0.4248

0.0433

0.6226

0.0093

0.2179

0.8995

0.9524

4.05

Vidar

0.7341

0.1877

0.1520

0.1769

0.0653

0.1607

0.8821

0.9411

3.30

WoW

0.8866

0.2494

0.0529

0.2566

0.0266

0.1932

0.9001

0.9524

3.52

Qwen-RobotWorld

0.9142

0.5660

0.3429

0.6708

0.0114

0.2079

0.8834

1.0000

4.60

Thinker-WM (joint)

0.8877

0.5638

0.3630

0.7102

0.0117

0.2691

0.9020

0.9524

4.66

EnerVerse-AC

0.8830

0.9581

0.6393

0.9858

0.0125

0.3269

0.9071

0.9524

5.67

Saros (Ours)

0.8916

0.9068

0.8059

0.9373

0.0094

0.3420

0.9126

0.9365

5.74

### S29 · 6.2.3 Qualitative Results for Saros

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS2.SSS3)

To complement the quantitative evaluation, we visualize action-conditioned predictions of Saros on held-out trajectories across three real-world robot embodiments in Figure 6. Given the recorded action sequences, Saros closely reproduces the observed robot motion and captures the physical consequences of robot-object interactions, including changes in object position, orientation, and configuration. The generated observations exhibit both temporal and cross-view consistency, preserving object appearance and scene structure over the prediction horizon while depicting consistent robot motion and object dynamics across camera views. These qualitative results illustrate the ability of Saros to model the visual and physical dynamics of diverse robotic interactions, providing a foundation for downstream policy learning.

Figure 6: Qualitative visualization of action-conditioned rollouts generated by Saros across real-world robot embodiments.

### S30 · 6.2.4 Effect of World Model Choice on Policy Improvement

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS2.SSS4)

Beyond prediction fidelity, we evaluate how effectively Saros supports downstream policy improvement (Yu et al., 2026b). To ensure that the comparison is not confounded by our proposed policy optimization algorithm, we adopt VLA-MBPO as a common learning algorithm across world models. Starting from the same base policy, we train for 100 updates using imagined rollouts generated by each world model and evaluate the resulting policies on the same set of 2,500 RoboCasa episodes.

Table 3: Downstream policy improvement with different world models on RoboCasa.

Policy

World model

Success rate (%)

Base

—

39.44

VLA-MBPO

Cosmos3-Edge

50.72

GigaWorld-1 Pro

54.08

Saros

56.96

As shown in Table 3, Saros yields the largest improvement in task success, consistent with its superior prediction fidelity on RoboCasa. However, this correspondence does not hold across all world models. Despite outperforming GigaWorld-1 Pro across all prediction metrics, Cosmos3-Edge yields a smaller improvement in task success. This discrepancy suggests that prediction fidelity on recorded trajectories alone may not fully capture the utility of a world model for policy learning, which also depends on its ability to predict the consequences of alternative actions sampled by the evolving policy.

### S31 · 6.3 Predicting Rubric-Based Rewards with Vision-Language Models

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS3)

We evaluate the ability of vision-language models to reliably assess robot executions against task-specific rubrics. Given a short execution segment, each model determines which criteria apply and evaluates the observed behavior according to the corresponding scoring standards. We measure the accuracy of these criterion-level predictions against reference annotations on execution segments from both simulated and real-world environments. As shown in Table 4, our reward model achieves high accuracy in both settings, slightly outperforming GPT-6 Astra and providing reliable reward signals for downstream policy optimization.

Table 4: Accuracy of rubric-based reward prediction in simulated and real-world environments.

Model

Simulation accuracy (%) \uparrow

Real-world accuracy (%) \uparrow

GPT-6 Astra (high)

90.3

95.6

Qwen3.8-27B

76.3

81.2

Ours

91.8

96.7

### S32 · 6.4 Policy Fine-Tuning with RIMPO

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS4)

RIMPO learns from rubric-based feedback on branched imagined executions rather than relying on rewards tied to task completion. We examine whether policy optimization over these short horizons translates into improved success on full manipulation tasks. We conduct experiments on RoboCasa and RoboDojo, comparing RIMPO with RECAP and existing world model-based policy optimization methods, including VLA-MBPO, WMPO, and WoVR. For each benchmark, all methods start from the same policy obtained through supervised fine-tuning (SFT) on the corresponding demonstrations.

Table 5: Policy performance on RoboCasa and RoboDojo.

Method

RoboCasa

RoboDojo

Atomic

Composite

Overall

Long-Horizon

Generalization

Precision

Score / Overall

Initial SFT

51.9

32.4

39.4

14.7

8.2

5.5

16.0 / 9.3

RECAP

54.3

31.6

39.8

13.6

6.3

4.0

14.1 / 7.7

WMPO

63.6

40.1

48.5

16.1

9.1

6.4

17.6 / 10.3

WoVR

64.6

43.7

51.2

16.9

9.4

7.2

18.6 / 10.9

VLA-MBPO

71.7

48.7

57.0

17.8

9.8

7.9

19.2 / 11.5

RIMPO (Ours)

74.0

51.7

59.7

20.5

13.3

8.8

23.2 / 14.1

Table 5 summarizes the policy performance on both benchmarks. On RoboCasa, RIMPO achieves the highest success rates across both atomic and composite tasks, further improving upon existing world model-based policy optimization methods. RoboDojo presents a more challenging setting in which the initial SFT policy rarely completes tasks successfully. While other methods yield limited or negative improvement in overall success, RIMPO improves upon the initial policy. The gains on RoboDojo are particularly relevant to the motivation behind RIMPO, as rubric-based rewards allow the policy to learn from partial task progress even when successful executions are rare.

### S33 · 6.5 Scaling with RIMPO

[原文定位](https://arxiv.org/html/2612.34257v1#S6.SS5)

We investigate how policy performance scales with offline robot experience and whether model-based post-training can extend the benefits of data scaling beyond imitation learning alone. We use a dataset comprising 2,000 hours of expert demonstrations and non-expert trajectories spanning 200 real-world manipulation tasks across three embodiments. The tasks are grouped into three categories: generalization, long-horizon, and precision. To study the effect of data scale, we construct nested subsets containing 10%, 25%, 50%, 75%, and 100% of the trajectories from each task, keeping the task distribution fixed.

At each scale, we fine-tune Saros on the corresponding subset and pre-train a VLA policy through imitation learning on the expert demonstrations within that subset. We then post-train the policy with RIMPO using the corresponding Saros checkpoint, drawing rollout starting states from both expert and non-expert trajectories in the same subset. We evaluate each policy before and after post-training across all 200 tasks, with 10 trials per task under matched evaluation conditions.

Figure 7: Scaling policy performance with offline robot

experience.

Figure 7 shows that average task success increases with data scale both before and after RIMPO post-training. The two curves exhibit similar trends at smaller data scales but diverge at larger scales, where performance improves more slowly with imitation learning alone while policies post-trained with RIMPO continue to make steady gains. As a result, the performance gap generally widens with increasing data scale, reaching 25.1 percentage points in average task success with the full dataset.

Across all three task categories, RIMPO consistently improves upon the corresponding imitation policies at every data scale. The widening performance gap at larger scales is particularly evident on long-horizon and precision tasks, where post-trained policies benefit more from additional experience. These results suggest that model-based post-training enables policies to make more effective use of growing amounts of offline robot experience, extending the benefits of data scaling beyond those achieved through imitation learning alone.

### S34 · 7.1 World Models

[原文定位](https://arxiv.org/html/2612.34257v1#S7.SS1)

World models learn predictive environment dynamics for planning and policy learning (Ha and Schmidhuber, 2018; Ebert et al., 2018; Hafner et al., 2019b; Hafner et al., 2019a).

Recent generative approaches extend this paradigm to controllable visual simulation and robot imagination (Yang et al., 2023; Zhu et al., 2025b; Bruce et al., 2024; Zhou et al., 2024), with growing emphasis on generalization across embodiments and interaction scenarios (Agarwal et al., 2025; Ali et al., 2025; Liao et al., 2026).

Cosmos 3 (Aditi et al., 2026) unifies multimodal understanding, world simulation, and action generation, while DreamDojo (Gao et al., 2026) leverages large-scale human videos through latent-action pretraining.

Qwen-RobotWorld (Zhang et al., 2026a) adopts natural language as a shared action interface across embodiments and task domains.

WHALE (Zhang et al., 2024), SC3-Eval (Tseng et al., 2026), and Ctrl-World (Guo et al., 2025) explore learned simulation for policy evaluation, addressing challenges in rollout generalization, predictive uncertainty, and closed-loop interaction.

In parallel, unified multimodal models have been adapted to integrate visual dynamics modeling with decision-making (Sun et al., 2025; Zhu et al., 2025a), with UMM-World (Zhang et al., 2026b) jointly predicting observations and rewards while maintaining cross-view consistency.

### S35 · 7.2 World Model-based Reinforcement Learning

[原文定位](https://arxiv.org/html/2612.34257v1#S7.SS2)

Model-based reinforcement learning (MBRL) leverages learned dynamics for sample-efficient policy optimization (Clavera et al., 2018; Luo et al., 2018), with model bias and distribution shift posing central challenges.

MBPO (Janner et al., 2019) limits model bias through short synthetic rollouts branched from real experience.

In offline settings, distribution shift further motivates pessimistic or robust optimization to prevent model exploitation (Yu et al., 2020; Yu et al., 2021; Rigter et al., 2022; Sun et al., 2023), while MAPLE (Chen et al., 2021) addresses generalization beyond the dataset support through policy adaptation.

Beyond controlling how synthetic experience is used, complementary approaches improve the temporal structure of dynamics prediction through multi-step modeling (Lin et al., 2025; Lin et al., 2026) and action-chunk dynamics for value expansion (Park et al., 2026).

For high-dimensional visual environments, learned dynamics support policy optimization through latent imagination (Hafner et al., 2019a; Hafner et al., 2023) and generative visual simulation (Micheli et al., 2022; Alonso et al., 2024).

Recent work brings this paradigm to VLA models, where rollout design remains central: WMPO (Zhu et al., 2026) performs on-policy GRPO over complete imagined trajectories, whereas VLA-MBPO (Zhang et al., 2026b) uses chunk-level branched rollouts to limit error accumulation.

LS-MBPO (Tang et al., 2026) further explores subchunk rollouts in latent world models to train a residual policy that refines action chunks generated by a frozen VLA model.

Complementing these approaches, U-GROW (Sheng et al., 2026) leverages policy uncertainty (Ren et al., 2026) to prioritize rollout initialization at decision-sensitive states.

### S36 · 8 Conclusion

[原文定位](https://arxiv.org/html/2612.34257v1#S8)

In this work, we introduce Rehearsal, a flexible and high-performance framework for scaling offline world model-based reinforcement learning for VLA models. Rehearsal provides a common infrastructure for developing diverse MBRL methods and efficiently executing them at scale. Building on this infrastructure, we develop Saros, a unified action-conditioned world model, and RIMPO, a rubric-guided policy optimization algorithm, demonstrating how imagined interactions grounded in past robot experience can translate into improvements in robot capabilities.

Our scaling experiments across 200 real-world manipulation tasks show that model-based post-training continues to yield substantial improvements as the gains from imitation learning diminish with increasing data scale. These findings suggest that the value of robot experience extends beyond reproducing demonstrated behavior, as it also provides a basis for exploring alternative actions and learning from their consequences. We believe that combining imitation pre-training with model-based post-training offers a promising path toward scaling robot capabilities with both data and computation, and hope that Rehearsal will serve as a foundation for further research in this direction.

### S37 · References

[原文定位](https://arxiv.org/html/2612.34257v1#bib)

Aditi et al. (2026)

Aditi, N. Agarwal, A. Ali, J. Allen, M. Antolini, A. Aubame, A. G. Azzolini, J. Bai, M. Bala, Y. Balaji, J. Bapst, A. Basant, M. Beladiya, M. Q. Bhat, Z. P. Bhat, D. Blick, V. Brighella, H. Cai, T. Cai, E. Cameracci, J. Cao, Y. Cao, M. Carlson, C. Casanova, T. Chang, Y. Chang, Y. Chao, P. Chattopadhyay, R. Chaudhari, C. Chen, J. Chen, K. Chen, Q. Chen, W. Chen, X. Chen, Y. Chen, A. Cheng, C. Cheng, X. Chia, J. Choi, C. Chung, W. Cong, Y. Cui, M. Dadela, N. Dadhich, W. Dai, J. Daw, A. Degirmenci, R. V. D. Monte, R. Denomme, S. Dharur, M. D. Lucca, K. Ding, W. Ding, Y. Ding, Y. Dong, N. Drumheller, Y. Du, A. Dzhumamuratova, A. Efitorov, H. Eghbalzadeh, N. Eigbe, I. E. Hanafi, H. Eslami, B. Falk, J. Fan, J. Fan, A. Fasale, S. Fefilatyev, L. Feng, F. Ferroni, S. Fidler, X. Fu, V. Fugro, P. Gaikwad, T. Galda, K. Gao, Y. Gao, W. Ge, S. Ghosh, A. Goel, V. Goel, A. Gokul, R. Govindaraju, J. Gu, M. Guerrero, E. Guo, A. Gupta, S. Gururani, H. Hadfield, S. Han, A. Handa, Z. Hao, M. Harrim, A. Hassani, N. Hayes-Roth, Y. He, C. Helvig, and C. Hogg

Cosmos 3: omnimodal world models for physical AI.

CoRR abs/2606.02800.

External Links: 2606.02800

Cited by: §3.1,

§6.1,

§7.1.

Agarwal et al. (2025)

N. Agarwal, A. Ali, M. Bala, Y. Balaji, E. Barker, T. Cai, P. Chattopadhyay, Y. Chen, Y. Cui, Y. Ding, et al.

Cosmos world foundation model platform for physical ai.

arXiv preprint arXiv:2501.03575.

Cited by: §7.1.

Ali et al. (2025)

A. Ali, J. Bai, M. Bala, Y. Balaji, A. Blakeman, T. Cai, J. Cao, T. Cao, E. Cha, Y. Chao, et al.

World simulation with video foundation models for physical ai.

arXiv preprint arXiv:2511.00062.

Cited by: §7.1.

Alonso et al. (2024)

E. Alonso, A. Jelley, V. Micheli, A. Kanervisto, A. Storkey, T. Pearce, and F. Fleuret

Diffusion for world modeling: visual details matter in atari.

Advances in Neural Information Processing Systems 37, pp. 58757–58791.

Cited by: §7.2.

Black et al. (2024)

K. Black, N. Brown, D. Driess, A. Esmail, M. Equi, C. Finn, N. Fusai, L. Groom, K. Hausman, B. Ichter, et al.

\pi_{0} : A vision-language-action flow model for general robot control.

arXiv preprint arXiv:2410.24164.

Cited by: §1.

Bruce et al. (2024)

J. Bruce, M. D. Dennis, A. Edwards, J. Parker-Holder, Y. Shi, E. Hughes, M. Lai, A. Mavalankar, R. Steigerwald, C. Apps, et al.

Genie: generative interactive environments.

In Forty-first international conference on machine learning,

Cited by: §7.1.

Chen et al. (2025a)

K. Chen, Z. Liu, T. Zhang, Z. Guo, S. Xu, H. Lin, H. Zang, X. Li, Q. Zhang, Z. Yu, G. Fan, T. Huang, Y. Wang, and C. Yu

\pi_{\texttt{RL}} : Online RL fine-tuning for flow-based vision-language-action models.

arXiv preprint arXiv:2510.25889.

Cited by: §1.

Chen et al. (2026)

T. Chen, Y. Chen, Z. Li, J. Tang, K. Su, H. Lu, W. Wan, B. Chen, S. Liu, H. Yan, et al.

RoboDojo: a unified sim-and-real benchmark for comprehensive evaluation of generalist robot manipulation policies.

arXiv preprint arXiv:2607.04434.

Cited by: §3.2,

§6.1.

Chen et al. (2025b)

T. Chen, Z. Chen, B. Chen, Z. Cai, Y. Liu, Z. Li, Q. Liang, X. Lin, Y. Ge, Z. Gu, et al.

Robotwin 2.0: a scalable data generator and benchmark with strong domain randomization for robust bimanual robotic manipulation.

arXiv preprint arXiv:2506.18088.

Cited by: §3.2.

Chen et al. (2021)

X. Chen, Y. Yu, Q. Li, F. Luo, Z. Qin, W. Shang, and J. Ye

Offline model-based adaptable policy learning.

Advances in neural information processing systems 34, pp. 8432–8443.

Cited by: §7.2.

Clavera et al. (2018)

I. Clavera, J. Rothfuss, J. Schulman, Y. Fujita, T. Asfour, and P. Abbeel

Model-based reinforcement learning via meta-policy optimization.

In Conference on robot learning,

pp. 617–629.

Cited by: §7.2.

Dehghani et al. (2023)

M. Dehghani, B. Mustafa, J. Djolonga, J. Heek, M. Minderer, M. Caron, A. Steiner, J. Puigcerver, R. Geirhos, I. M. Alabdulmohsin, A. Oliver, P. Padlewski, A. Gritsenko, M. Lucic, and N. Houlsby

Patch n’ pack: NaViT, a vision transformer for any aspect ratio and resolution.

In Advances in Neural Information Processing Systems,

Vol. 36.

Cited by: §3.3.

Ebert et al. (2018)

F. Ebert, C. Finn, S. Dasari, A. Xie, A. Lee, and S. Levine

Visual foresight: model-based deep reinforcement learning for vision-based robotic control.

arXiv preprint arXiv:1812.00568.

Cited by: §7.1.

Gao et al. (2026)

S. Gao, W. Liang, K. Zheng, A. Malik, S. Ye, S. Yu, W. Tseng, Y. Dong, K. Mo, C. Lin, et al.

Dreamdojo: a generalist robot world model from large-scale human videos.

arXiv preprint arXiv:2602.06949.

Cited by: §7.1.

GigaWorld Team et al. (2026)

GigaWorld Team, A. Ma, B. Wang, B. Li, C. Ni, G. Li, G. Huang, G. Zhao, H. Li, H. Li, et al.

GigaWorld-1: a roadmap to build world models for robot policy evaluation.

arXiv preprint arXiv:2607.02642.

Cited by: §6.1.

Gunjal et al. (2026)

A. Gunjal, A. Wang, E. Lau, V. Nath, Y. He, B. Liu, and S. M. Hendryx

Rubrics as rewards: reinforcement learning beyond verifiable domains.

In The Fourteenth International Conference on Learning Representations (ICLR’26),

Cited by: §1,

§4.1.

Guo et al. (2025)

Y. Guo, L. X. Shi, J. Chen, and C. Finn

Ctrl-world: A controllable generative world model for robot manipulation.

CoRR abs/2510.10125.

External Links: 2510.10125

Cited by: §3.1,

§7.1.

Ha and Schmidhuber (2018)

D. Ha and J. Schmidhuber

World models.

arXiv preprint arXiv:1803.10122 2 (3), pp. 440.

Cited by: §7.1.

Hafner et al. (2019a)

D. Hafner, T. Lillicrap, J. Ba, and M. Norouzi

Dream to control: learning behaviors by latent imagination.

arXiv preprint arXiv:1912.01603.

Cited by: §7.1,

§7.2.

Hafner et al. (2019b)

D. Hafner, T. Lillicrap, I. Fischer, R. Villegas, D. Ha, H. Lee, and J. Davidson

Learning latent dynamics for planning from pixels.

In International conference on machine learning,

pp. 2555–2565.

Cited by: §7.1.

Hafner et al. (2023)

D. Hafner, J. Pasukonis, J. Ba, and T. Lillicrap

Mastering diverse domains through world models.

arXiv preprint arXiv:2301.04104.

Cited by: §7.2.

Intelligence et al. (2025a)

P. Intelligence, A. Amin, R. Aniceto, A. Balakrishna, K. Black, K. Conley, G. Connors, J. Darpinian, K. Dhabalia, J. DiCarlo, et al.

\pi^{*}_{0.6} : A vla that learns from experience.

arXiv preprint arXiv:2511.14759.

Cited by: §1,

§6.1.

Intelligence et al. (2025b)

P. Intelligence, K. Black, N. Brown, J. Darpinian, K. Dhabalia, D. Driess, A. Esmail, M. Equi, C. Finn, N. Fusai, et al.

\pi_{0.5} : A vision-language-action model with open-world generalization.

arXiv preprint arXiv:2504.16054.

Cited by: §3.1.

Janner et al. (2019)

M. Janner, J. Fu, M. Zhang, and S. Levine

When to trust your model: model-based policy optimization.

Advances in neural information processing systems 32.

Cited by: §1,

§1,

§4.1,

§7.2.

Jiang et al. (2025a)

T. Jiang, T. Yuan, Y. Liu, C. Lu, J. Cui, X. Liu, S. Cheng, J. Gao, H. Xu, and H. Zhao

Galaxea open-world dataset and g0 dual-system vla model.

arXiv preprint arXiv:2509.00576.

Cited by: §3.2.

Jiang et al. (2025b)

Y. Jiang, S. Chen, S. Huang, L. Chen, P. Zhou, Y. Liao, X. He, C. Liu, H. Li, M. Yao, et al.

Enerverse-ac: envisioning embodied environments with action condition.

arXiv preprint arXiv:2505.09723.

Cited by: §6.2.2.

Jiang et al. (2026)

Z. Jiang, S. Zhou, Y. Jiang, Z. Huang, M. Wei, Y. Chen, T. Zhou, Z. Guo, H. Lin, Q. Zhang, et al.

Wovr: world models as reliable simulators for post-training vla policies with rl.

arXiv preprint arXiv:2602.13977.

Cited by: §6.1.

Khazatsky et al. (2024)

A. Khazatsky, K. Pertsch, S. Nair, A. Balakrishna, S. Dasari, S. Karamcheti, S. Nasiriany, M. K. Srirama, L. Y. Chen, K. Ellis, et al.

Droid: a large-scale in-the-wild robot manipulation dataset.

arXiv preprint arXiv:2403.12945.

Cited by: §3.2.

Li et al. (2026)

H. Li, Y. Zuo, J. Yu, Y. Zhang, Z. Yang, K. Zhang, X. Zhu, Y. Zhang, T. Chen, G. Cui, D. Wang, D. Luo, Y. Fan, Y. Sun, J. Zeng, J. Pang, S. Zhang, Y. Wang, Y. Mu, B. Zhou, and N. Ding

SimpleVLA-RL: Scaling VLA training via reinforcement learning.

In Proceedings of the 14th International Conference on Learning Representations (ICLR’26), Rio de Janeiro, Brazil,

Cited by: §1.

Liao et al. (2026)

Y. Liao, P. Zhou, S. Huang, D. Yang, S. Chen, Y. Jiang, Y. Hu, S. Liu, J. Luo, L. Chen, et al.

Genie envisioner: a unified world foundation platform for robotic manipulation.

In International Conference on Learning Representations,

Vol. 2026, pp. 88446–88463.

Cited by: §7.1.

Lin et al. (2026)

H. Lin, S. Xiao, Y. Li, Z. Zhang, Y. Sun, C. Jia, and Y. Yu

ADM-v2: pursuing full-horizon roll-out in dynamics models for offline policy learning and evaluation.

In The Fourteenth International Conference on Learning Representations,

Cited by: §3.1,

§7.2.

Lin et al. (2025)

H. Lin, Y. Xu, Y. Sun, Z. Zhang, Y. Li, C. Jia, J. Ye, J. Zhang, and Y. Yu

Any-step dynamics model improves future predictions for online and offline reinforcement learning.

In International Conference on Learning Representations,

Vol. 2025, pp. 70746–70769.

Cited by: §3.1,

§7.2.

Liu et al. (2025)

J. Liu, G. Liu, J. Liang, Y. Li, J. Liu, X. Wang, P. Wan, D. Zhang, and W. Ouyang

Flow-grpo: training flow matching models via online rl.

arXiv preprint arXiv:2505.05470.

Cited by: §5.

Luo et al. (2018)

Y. Luo, H. Xu, Y. Li, Y. Tian, T. Darrell, and T. Ma

Algorithmic framework for model-based deep reinforcement learning with theoretical guarantees.

arXiv preprint arXiv:1807.03858.

Cited by: §7.2.

Micheli et al. (2022)

V. Micheli, E. Alonso, and F. Fleuret

Transformers are sample-efficient world models.

arXiv preprint arXiv:2209.00588.

Cited by: §7.2.

Nasiriany et al. (2026)

S. Nasiriany, S. Nasiriany, A. Maddukuri, and Y. Zhu

Robocasa365: a large-scale simulation framework for training and benchmarking generalist robots.

In International Conference on Learning Representations,

Vol. 2026, pp. 98643–98667.

Cited by: §6.1.

Park et al. (2026)

K. Park, S. Park, Y. Lee, and S. Levine

Scalable offline model-based rl with action chunks.

In International Conference on Learning Representations,

Vol. 2026, pp. 9599–9623.

Cited by: §7.2.

Rajaraman et al. (2020)

N. Rajaraman, L. F. Yang, J. Jiao, and K. Ramchandran

Toward the fundamental limits of imitation learning.

In Advances in Neural Information Processing Systems 33,

Cited by: §1.

Ren et al. (2026)

H. Ren, Y. Sheng, Z. Zhang, R. Xu, B. Lu, H. Lin, and Y. Yu

When to trust your teacher: uncertainty-aware on-policy distillation for embodied policies.

In RSS 2026 Workshop on Diffusion for Robot Learning,

Cited by: §7.2.

Rigter et al. (2022)

M. Rigter, B. Lacerda, and N. Hawes

Rambo-rl: robust adversarial model-based offline reinforcement learning.

Advances in neural information processing systems 35, pp. 16082–16097.

Cited by: §7.2.

Schulman et al. (2017)

J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov

Proximal policy optimization algorithms.

arXiv preprint arXiv:1707.06347.

Cited by: §5.

Sheng et al. (2026)

Y. Sheng, H. Ren, Z. Zhang, H. Wang, R. Xu, Y. Sun, N. Tang, Z. Wu, L. Yuan, H. Lin, and Y. Yu

Prioritized rollouts for efficient world model-based vision-language-action policy optimization.

External Links: 2609.22879

Cited by: §1,

§5,

§7.2.

Sun et al. (2023)

Y. Sun, J. Zhang, C. Jia, H. Lin, J. Ye, and Y. Yu

Model-bellman inconsistency for model-based offline reinforcement learning.

In International Conference on Machine Learning,

pp. 33177–33194.

Cited by: §7.2.

Sun et al. (2025)

Y. Sun, Z. Zhang, Y. Yu, and P. Bacon

Planning with unified multimodal models.

arXiv preprint arXiv:2509.23014.

Cited by: §7.1.

Sutton and Barto (2018)

R. S. Sutton and A. G. Barto

Reinforcement learning: an introduction.

Second edition, MIT Press.

External Links: ISBN 9780262039246

Cited by: §1.

Tang et al. (2026)

N. Tang, H. Zhang, J. Pang, H. Wang, H. Ren, Y. Sheng, J. Ye, T. Xu, F. Luo, H. Lin, et al.

Efficient vla reinforcement learning via subchunk rollouts in latent world models.

arXiv preprint arXiv:2611.27645.

Cited by: §7.2.

Tseng et al. (2026)

W. Tseng, G. Hussein, Y. Dong, A. Z. Ren, L. X. Shi, X. Wang, S. Levine, Z. Li, J. Gu, F. Shkurti, et al.

SC3-eval: evaluating robot foundation models via self-consistent video generation.

arXiv preprint arXiv:2606.18610.

Cited by: §7.1.

Wang et al. (2025)

A. Wang, B. Ai, B. Wen, C. Mao, C. Xie, D. Chen, F. Yu, H. Zhao, J. Yang, J. Zeng, J. Wang, J. Zhang, J. Zhou, J. Wang, J. Chen, K. Zhu, K. Zhao, K. Yan, L. Huang, X. Meng, N. Zhang, P. Li, P. Wu, R. Chu, R. Feng, S. Zhang, S. Sun, T. Fang, T. Wang, T. Gui, T. Weng, T. Shen, W. Lin, W. Wang, W. Wang, W. Zhou, W. Wang, W. Shen, W. Yu, X. Shi, X. Huang, X. Xu, Y. Kou, Y. Lv, Y. Li, Y. Liu, Y. Wang, Y. Zhang, Y. Huang, Y. Li, Y. Wu, Y. Liu, Y. Pan, Y. Zheng, Y. Hong, Y. Shi, Y. Feng, Z. Jiang, Z. Han, Z. Wu, and Z. Liu

Wan: open and advanced large-scale video generative models.

CoRR abs/2503.20314.

External Links: 2503.20314

Cited by: §1,

§3.1,

§3.

Wang et al. (2004)

Z. Wang, A. C. Bovik, H. R. Sheikh, and E. P. Simoncelli

Image quality assessment: from error visibility to structural similarity.

IEEE transactions on image processing 13 (4), pp. 600–612.

Cited by: §6.1.

Wu et al. (2024)

K. Wu, C. Hou, J. Liu, Z. Che, X. Ju, Z. Yang, M. Li, Y. Zhao, Z. Xu, G. Yang, et al.

Robomind: benchmark on multi-embodiment intelligence normative data for robot manipulation.

arXiv preprint arXiv:2412.13877.

Cited by: §3.2.

Xu et al. (2020)

T. Xu, Z. Li, and Y. Yu

Error bounds of imitating policies and environments.

In Advances in Neural Information Processing Systems 33,

Cited by: §1.

Yakefu et al. (2025)

A. Yakefu, B. Xie, C. Xu, E. Zhang, E. Zhou, F. Jia, H. Yang, H. Fan, H. Zhang, H. Peng, et al.

Robochallenge: large-scale real-robot evaluation of embodied policies.

arXiv preprint arXiv:2510.17950.

Cited by: §3.2.

Yang et al. (2023)

S. Yang, Y. Du, K. Ghasemipour, J. Tompson, L. Kaelbling, D. Schuurmans, and P. Abbeel

Learning interactive real-world simulators.

arXiv preprint arXiv:2310.06114.

Cited by: §7.1.

Ye et al. (2026)

S. Ye, Y. Ge, K. Zheng, S. Gao, S. Yu, G. Kurian, S. Indupuru, Y. L. Tan, C. Zhu, J. Xiang, A. Malik, K. Lee, W. Liang, N. Ranawaka, J. Gu, Y. Xu, G. Wang, F. Hu, A. Narayan, J. Bjorck, J. Wang, G. Kim, D. Niu, R. Zheng, Y. Xie, J. Wu, Q. Wang, R. Julian, D. Xu, Y. Du, Y. Chebotar, S. Reed, J. Kautz, Y. Zhu, L. ". Fan, and J. Jang

World action models are zero-shot policies.

arXiv preprint arXiv:2602.15922.

Cited by: §1.

Yu et al. (2026a)

C. Yu, Y. Wang, Z. Guo, H. Lin, S. Xu, H. Zang, Q. Zhang, Y. Wu, C. Zhu, J. Hu, et al.

RLinf: flexible and efficient large-scale reinforcement learning via macro-to-micro flow transformation.

In 20th USENIX Symposium on Operating Systems Design and Implementation (OSDI 26),

pp. 829–846.

Cited by: §1.

Yu et al. (2021)

T. Yu, A. Kumar, R. Rafailov, A. Rajeswaran, S. Levine, and C. Finn

Combo: conservative offline model-based policy optimization.

Advances in neural information processing systems 34, pp. 28954–28967.

Cited by: §7.2.

Yu et al. (2020)

T. Yu, G. Thomas, L. Yu, S. Ermon, J. Y. Zou, S. Levine, C. Finn, and T. Ma

Mopo: model-based offline policy optimization.

Advances in neural information processing systems 33, pp. 14129–14142.

Cited by: §1,

§7.2.

Yu et al. (2026b)

Y. Yu, S. Zhang, Y. Sheng, H. Ren, and H. Lin

How should world models be evaluated for embodied decision-making? a decision-making-centric position.

arXiv preprint arXiv:2606.15032, pp. 2679–2713.

Cited by: §6.2.4.

Yue et al. (2025)

H. Yue, S. Huang, Y. Liao, S. Chen, P. Zhou, L. Chen, M. Yao, and G. Ren

Ewmbench: evaluating scene, motion, and semantic quality in embodied world models.

arXiv preprint arXiv:2505.09694.

Cited by: §6.2.2.

Zhang et al. (2026a)

J. Zhang, X. Chen, A. Chen, D. Liu, D. Li, G. Zhou, H. Yin, H. Yuan, H. Li, J. Li, et al.

Qwen-robotworld technical report: unifying embodied world modeling through language-conditioned video generation.

arXiv preprint arXiv:2606.17030.

Cited by: §6.2.2,

§7.1.

Zhang et al. (2018)

R. Zhang, P. Isola, A. A. Efros, E. Shechtman, and O. Wang

The unreasonable effectiveness of deep features as a perceptual metric.

In 2018 IEEE/CVF conference on computer vision and pattern recognition,

pp. 586–595.

Cited by: §6.1.

Zhang et al. (2024)

Z. Zhang, R. Chen, J. Ye, Y. Sun, P. Wang, J. Pang, K. Li, T. Liu, H. Lin, Y. Yu, et al.

Whale: towards generalizable and scalable world models for embodied decision-making.

arXiv preprint arXiv:2411.05619.

Cited by: §7.1.

Zhang et al. (2026b)

Z. Zhang, H. Ren, Y. Sun, Y. Sheng, H. Wang, H. Lin, Z. Wu, P. Bacon, and Y. Yu

Towards practical world model-based reinforcement learning for vision-language-action models.

arXiv preprint arXiv:2603.20607.

Cited by: §1,

§1,

§5,

§5,

§6.1,

§7.1,

§7.2.

Zheng et al. (2024)

L. Zheng, L. Yin, Z. Xie, C. Sun, J. Huang, C. H. Yu, S. Cao, C. Kozyrakis, I. Stoica, J. E. Gonzalez, C. Barrett, and Y. Sheng

SGLang: efficient execution of structured language model programs.

In Advances in Neural Information Processing Systems,

Vol. 37.

Cited by: §1.

Zhou et al. (2024)

S. Zhou, Y. Du, J. Chen, Y. Li, D. Yeung, and C. Gan

Robodreamer: learning compositional world models for robot imagination.

arXiv preprint arXiv:2404.12377.

Cited by: §7.1.

Zhu et al. (2025a)

C. Zhu, R. Yu, S. Feng, B. Burchfiel, P. Shah, and A. Gupta

Unified world models: coupling video and action diffusion for pretraining on large robotic datasets.

arXiv preprint arXiv:2504.02792.

Cited by: §7.1.

Zhu et al. (2025b)

F. Zhu, H. Wu, S. Guo, Y. Liu, C. Cheang, and T. Kong

Irasim: a fine-grained world model for robot manipulation.

In 2025 IEEE/CVF International Conference on Computer Vision (ICCV),

pp. 9834–9844.

Cited by: §7.1.

Zhu et al. (2026)

F. Zhu, Z. Yan, Z. Hong, Q. Shou, X. Ma, and S. Guo

Wmpo: world model-based policy optimization for vision-language-action models.

In International Conference on Learning Representations,

Vol. 2026, pp. 62486–62502.

Cited by: §1,

§1,

§5,

§6.1,

§7.2.

Zhu et al. (2025c)

Z. Zhu, C. Xie, X. Lv, and slime Contributors

Slime: an llm post-training framework for rl scaling.

Note: https://github.com/THUDM/slimeGitHub repository. Corresponding author: Xin Lv

Cited by: §2.2.

### S38 · Appendix A Detailed World Model Evaluation Results

[原文定位](https://arxiv.org/html/2612.34257v1#A1)

This section provides a detailed breakdown of the prediction results summarized in Table 1. For each simulation benchmark and real-world platform, we report PSNR, SSIM, and LPIPS averaged over camera views, together with robot-state nRMSE. We also provide video prediction metrics for individual camera views.

### S39 · A.1 World Model Prediction on RoboCasa and RoboDojo

[原文定位](https://arxiv.org/html/2612.34257v1#A1.SS1)

Table 6 reports results separately for RoboCasa and RoboDojo. Table 7 further breaks down the video prediction metrics by camera view.

Table 6: World model prediction on each simulation benchmark.

Benchmark

Model

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

nRMSE \downarrow

RoboCasa

Cosmos3-Edge

22.79

0.8151

0.1017

0.0750

GigaWorld-1 Pro

20.13

0.7696

0.1643

0.2341

Saros (Ours)

24.66

0.8417

0.0860

0.0628

RoboDojo

Cosmos3-Edge

26.66

0.8423

0.0966

0.0207

GigaWorld-1 Pro

24.05

0.7883

0.1789

0.1954

Saros (Ours)

29.33

0.8736

0.0721

0.0139

Table 7: Video prediction by camera view on RoboCasa and RoboDojo.

Cosmos3-Edge

GigaWorld-1 Pro

Saros (Ours)

Benchmark

View

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

RoboCasa

Left

23.84

0.8550

0.0622

21.46

0.8267

0.0940

25.72

0.8771

0.0536

Right

23.86

0.8562

0.0625

21.51

0.8251

0.0973

25.77

0.8785

0.0529

Wrist

20.67

0.7342

0.1804

17.43

0.6569

0.3015

22.48

0.7695

0.1515

RoboDojo

High

27.48

0.9109

0.0386

26.21

0.9025

0.0578

30.65

0.9383

0.0239

Left wrist

25.63

0.7943

0.1341

22.09

0.7151

0.2543

27.96

0.8301

0.1017

Right wrist

26.88

0.8215

0.1171

23.85

0.7472

0.2245

29.37

0.8522

0.0907

### S40 · A.2 World Model Prediction on Real-World Tasks

[原文定位](https://arxiv.org/html/2612.34257v1#A1.SS2)

Table 8 reports results separately for ALOHA, BAJIE, and Unitree G1-D. The corresponding video prediction metrics for individual camera views are provided in Table 9.

Table 8: World model prediction on each real-world platform.

Platform

Model

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

nRMSE \downarrow

ALOHA

Cosmos3-Edge

29.13

0.8598

0.1149

0.0583

GigaWorld-1 Pro

27.70

0.8392

0.1612

0.3104

Saros (Ours)

31.23

0.8840

0.0850

0.0230

BAJIE

Cosmos3-Edge

21.80

0.7295

0.1863

0.1409

GigaWorld-1 Pro

19.49

0.6642

0.2797

0.3291

Saros (Ours)

23.10

0.7569

0.1591

0.1189

Unitree G1-D

Cosmos3-Edge

21.26

0.7510

0.1608

0.4110

GigaWorld-1 Pro

19.58

0.7148

0.2134

0.4853

Saros (Ours)

22.89

0.7833

0.1283

0.3149

Table 9: Video prediction by camera view on real-world platforms.

Cosmos3-Edge

GigaWorld-1 Pro

Saros (Ours)

Platform

View

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

PSNR \uparrow

SSIM \uparrow

LPIPS \downarrow

ALOHA

Head

29.34

0.8846

0.0789

28.87

0.8790

0.0828

31.41

0.9099

0.0555

Left wrist

30.92

0.8548

0.1217

29.37

0.8348

0.1662

32.94

0.8766

0.0924

Right wrist

27.13

0.8399

0.1441

24.86

0.8040

0.2345

29.35

0.8655

0.1072

BAJIE

Head

22.45

0.7450

0.1401

19.68

0.6568

0.2470

23.59

0.7686

0.1232

Right wrist

21.16

0.7141

0.2325

19.30

0.6716

0.3123

22.60

0.7452

0.1950

Unitree G1-D

Head (left)

20.48

0.7508

0.1251

18.67

0.7079

0.1778

22.15

0.7869

0.0979

Head (right)

20.42

0.7501

0.1256

18.62

0.7066

0.1782

22.10

0.7858

0.0989

Left wrist

21.74

0.7421

0.2020

19.82

0.7049

0.2632

23.23

0.7701

0.1669

Right wrist

22.41

0.7609

0.1907

21.20

0.7399

0.2345

24.09

0.7904

0.1496

### S41 · Appendix B Real-World Tasks

[原文定位](https://arxiv.org/html/2612.34257v1#A2)

We present selected demonstrations covering 24 of the 200

real-world manipulation tasks, with eight tasks each for

Unitree G1-D (Fig. 8),

ALOHA (Fig. 9), and

BAJIE (Fig. 10).

Each sequence consists of four frames arranged in

chronological order from left to right.

Figure 8:

Real-world demonstrations on Unitree G1-D.

Figure 9:

Real-world demonstrations on ALOHA.

Figure 10:

Real-world demonstrations on BAJIE.
