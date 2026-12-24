---
schema_version: 1
kind: original_snapshot
title: 'WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model'
source_id: paper-bbbdd709-af62-4882-86c6-d5dd3fd7d2f3
source: arXiv
authors:
- Wu, Guangyang
- Qin, Zhibin
- Luan, Wenting
- Song, Xiufeng
- Li, Wenzhen
- Wang, Xinchao
- Zheng, Yongbin
- Liu, Xiaohong
published_at: '2026-12-23'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.38306v1
captured_at: '2026-12-24T15:16:10.929561+00:00'
content_sha256: d54bc7effd0a2f2e11dd1643b69faae9e4c31a22d921310bccd11fd9485868d5
coverage: full_text
research_coverage: full_text
---

# WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.38306v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.38306v1)；响应 SHA-256：`6d3459d0c81985eb2854b7a2b74696e164f806d931e4711181a95cf75e05628a`；抓取时间：2026-12-24T15:14:41.145485+00:00。
- [text/html](https://arxiv.org/html/2612.38306v1)；响应 SHA-256：`6632ed827557501ec406484fd688d61e6fef666e9476587eff539d1912ccc981`；抓取时间：2026-12-24T15:14:57.890541+00:00。

## 抽取正文

### S1 · Front matter

[原文定位](https://arxiv.org/html/2612.38306v1)

Figure 1: A world model of its own. To insert a test tube, WorldRUA rehearses the move in a world model it builds itself: precise where the gripper will touch next, rough elsewhere, and inferred where no camera has seen (top left). The model grows one look at a time, each adding only what the next step needs (top right; blue: precise, grey points: rough). Bottom: what it buys in success, precision, and time.

*Equal contribution.

†Corresponding author.

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.38306v1#abstract1)

Robot-use agents let an off-the-shelf language-model agent operate a robot through software, with no robot data and no training.

A coding agent, however, owes much of its competence to its environment: a repository keeps what it has learned, and tests check a change before it ships.

A robot’s world offers neither and has no undo, so robot-use agents learn by trial and error on the robot and largely relearn in every task.

We argue that the agent should grow its own world model while it acts, and present WorldRUA, which rehearses every program in this model and runs on the robot only the steps that the rehearsal certifies as safe.

Growing the model raises three questions.

How much to model: only enough to decide the next step, a criterion we call plan sufficiency, which yields a foveated model, coarse everywhere and precise where the next contact depends on it.

When to look: only when a step cannot be certified; the model then names what is in doubt, and the agent actively moves a camera to find out.

What to keep: the model itself, which is persistent and stays with the scene, so later tasks start from what is already known.

On RoboTwin 2.0, WorldRUA succeeds in 90.6% of episodes, against 85.0% for the strongest robot-use agent with the same agent model, and takes 37% less time per episode.

The gain holds with a weaker open-weights agent model, with which WorldRUA takes 58% fewer environment steps than the same baseline on LIBERO-PRO.

Relative to the stronger model, the weaker one doubles the model calls but adds only a tenth more environment steps: its extra trial and error stays in the world model, off the robot.

On a real dual-arm robot, the same system completes 8 of 12 trials across three multi-stage tasks without human intervention, against 5 for the best prior robot-use agent, and scene memory makes later tasks in a familiar scene 1.7 \times faster.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.38306v1#S1)

Language-guided manipulation requires a robot to turn an open-ended instruction, such as “put the books back on the shelf”, into a sequence of precise actions in a scene it may never have seen. The prevailing approach learns this mapping end to end. Vision-language-action models (VLAs) map observations and instructions to motor commands [55, 6, 84, 78, 63], and world action models (WAMs) additionally predict how the scene will evolve [115, 120, 25, 109, 77, 66]. However, both draw their competence from robot data. What they can do is bounded by the embodiments and tasks this data covers, and they remain brittle on long-horizon tasks in unfamiliar scenes [121]. Agentic methods offer an alternative. Robot-use agents (RUAs) let an off-the-shelf language-model agent operate a robot through software, writing control code or calling robot tools itself [17, 81, 116, 27, 15, 101]. They require no robot data or training, transfer to a new embodiment through its documentation, and improve with the underlying model. They also fit long-horizon tasks, whose difficulty often lies less in motor skill than in judgment, such as what to do next, whether the last step succeeded, and how to recover if it did not [13].

Yet RUAs learn in a way that the physical world does not permit. They inherit their loop from computer-use agents (CUAs) [110], which act, observe the result, and correct. In digital environments this trial and error is inexpensive, because the environment itself absorbs mistakes: erroneous operations can be reverted, changes can be tested before deployment, and a repository keeps what earlier work has learned [113, 45]. The physical world, however, has no undo. A dropped glass cannot be restored, and a collision cannot be taken back. Nor does a robot’s world keep what was learned, so an agent largely relearns each scene in every task. Trial and error of this kind is therefore unacceptable for a robot. Instead, the agent should try out its actions in an internal world model before executing them in the real world [21]. Real-to-sim-to-real methods move in this direction. Some reconstruct the workspace as a digital twin and plan in it [79, 112, 31, 68]. Their designs, however, leave three gaps. First, the twin mostly serves to check a plan before execution. What contact reveals during execution, such as a slipped grasp, rarely flows back into it. Second, most reconstruct the whole workspace before acting. This is costly and often unnecessary, since most of the scene never comes close to the gripper. Third, the twin is built before the tasks and is not refined by them, even though an explicit model of the scene could improve with every task.

Human manipulation suggests a different way to model the world. To thread a needle, one does not survey the whole room. The eyes settle on the needle’s eye just before the thread arrives, and the rest of the scene is perceived only well enough to avoid collisions [57, 46]. Human vision is thus foveated, sharp where the next contact will happen and coarse elsewhere. Humans also look actively. They lean in, turn an object over, or glance behind it, choosing the view the task requires rather than accepting the one they are given [3, 4]. In contrast, existing RUAs and twin-based methods mostly perceive passively, from viewpoints they do not choose.

Inspired by these observations, we propose WorldRUA, a robot-use agent that builds and maintains its own world model while it acts. Our key idea is that the agent should rehearse before it acts. Just as a coding agent tests a program before shipping it, WorldRUA rehearses every program in its world model and executes on the robot only the steps that the rehearsal confirms to be safe (Fig. 2). The agent reads the outcome of a rehearsal as it would read a failing test and revises the program, so mistakes are made and corrected in the model rather than on the robot. This world model is not a static copy of the scene. It stays synchronized with the real world and is updated by every look and every contact as the task unfolds. On top of this loop, WorldRUA follows three principles.

Foveated: model only what is necessary. The model stays coarse overall and becomes precise only where the task demands it. We call the criterion plan sufficiency: a model suffices for a step when its remaining uncertainty cannot change whether the step is safe (Secs. 3.3 and 1).

Active: look for what the task needs. Rather than passively receiving observations, the agent decides what it needs to know and moves its cameras to find out. When the model cannot decide a step, it tells the agent which object is in doubt and how precisely it must be seen, so looks are spent only where a decision depends on them.

Persistent: the model belongs to the scene, not the task. What the agent learns about a scene, including the robot within it, is kept and reused by later tasks, so each new task starts from what is already known.

Our contributions are threefold.

•

We build WorldRUA, a zero-shot robot-use agent with a built-in world model. It replaces trial and error on the robot with rehearsal in a model that stays synchronized with the real world.

•

We introduce three principles into the system, namely foveated modeling, active perception, and persistent scene memory. Plan sufficiency decides both how much to model and when to look.

•

On RoboTwin 2.0 [14], WorldRUA succeeds in 90.6% of episodes, compared with 85.0% for the strongest robot-use agent with the same agent model. On the long-horizon suite of LIBERO-PRO [121], its success is higher and it takes 58% fewer environment steps. It also outperforms other RUAs in real robot experiments.

Figure 2: Comparison with existing pipelines, on placing a book in a rack. (a) A robot-use agent has no model. It acts, observes, and corrects on the robot. (b) Reconstruct-then-plan methods typically scan the scene into a twin once, plan in it, and execute open loop. (c) Ours. The agent writes a program, and WorldRUA rehearses each step in the world model \mathcal{W} , which is precise where a camera has looked closely and coarse elsewhere. A step is feasible if its clearance h exceeds the margin \rho that the uncertainty of \mathcal{W} requires (Eq. 1), and only feasible steps run on the robot. An undecided step needs a look first, and a report tells the agent which step and why. What the robot sees and touches updates \mathcal{W} , which is kept as scene memory. Blue, in the model. Orange, on the robot. The frames are renders.

### S4 · 2 Related Work

[原文定位](https://arxiv.org/html/2612.38306v1#S2)

Robot-use agents.

Language models first wrote robot programs over hand-built perception and control interfaces [70, 92, 39, 40, 26], with scene descriptions and success detectors as feedback [38, 72], and ROS-LLM packages such interfaces as a library of ROS actions [76]. Robot-use agents give a general-purpose agent the robot itself: OpenRUA gives a coding agent the robot’s native ROS 2 interface [17], and later harnesses vary the model, the embodiment, and the action interface, from writing code to calling curated tools or choosing discrete actions [81, 116, 27, 15, 101, 95]. Agents also coordinate several robots [85, 49, 50] and can be attacked through their tools [64]. Robo-Harness K1 adds calibrated 3D perception tools with tracked anchors [69], SafeHarness obstacle checks around execution [111], Thea a scene graph kept outside the agent’s context [101], and AMP1 an object-level collision model the agent can correct [11]. WorldRUA turns such scene state into a model in which every program is rehearsed before the robot moves, and keeps it across tasks.

Modeling before acting.

Real-to-sim pipelines build simulators of the deployment scene to train policies in [97, 16, 24] or to plan in [79, 112, 31], and agents now perform the reconstruction themselves [12, 68]; a twin can be kept aligned with tracked poses [37], and its physical parameters identified by probing [1, 83] or from video [44]. WorldSketch has a language model sketch the kinematics of the task-relevant objects, plans whole-body motion on the sketch, and revises it when execution disagrees [100]. Task and motion planning checks feasibility in a model before acting, over a domain specified in advance [47, 28, 30]; in belief space it also plans observations [48, 29, 23], and TAMPAgent has a language agent draft such plans over perception and control tools [74]. Learned world models capture how scenes behave in general and predict future observations [34, 35, 114, 9, 80, 43]. They build on image and video generation [59, 61, 60, 119, 107, 105, 22, 67, 102] and visual understanding [96, 71, 33, 104, 65, 73]. In most of these the model, or at least its domain, is made before the task, by an engineer, a pipeline, or training, and is at most re-synchronized or rebuilt during it; WorldSketch builds its sketch for the task at hand. In WorldRUA the model is grown during the task, by the agent, where its decisions need it, and kept for the tasks that follow.

Seeing and guessing.

That perception should serve the task goes back to active and animate vision [3, 2, 4], next-best-view planning [20, 42], and interactive perception [7]; recent policies learn where to look [18, 52] or process images at gaze-dependent resolution [19]. Dense motion estimation tracks what moves [103, 108, 58, 106]. Hidden geometry can be inferred by shape completion [117, 98] or primitive fitting [88, 82], and human vision completes occluded objects amodally [51]. In WorldRUA the agent looks first and guesses second.

Memory and self-models.

Language agents keep experience as reflections, skills, or principles [91, 99, 62], and manipulation agents carry notes and code across episodes [11]. Spatial perception systems keep persistent scene representations [41, 32] that language planners query [86, 75], and robots can learn models of their own bodies [8, 56, 10, 36]. The scene memory of WorldRUA joins the last two: one metric model of the workspace and of the robot within it, inherited by later tasks.

### S5 · 3.1 System overview

[原文定位](https://arxiv.org/html/2612.38306v1#S3.SS1)

WorldRUA is a robot-use agent: an off-the-shelf language-model agent that operates a robot through our harness. The robot has one or more arms, each with a parallel gripper and a wrist RGB-D camera, and a head RGB-D camera that overlooks the workspace. A scene is a robot at a workspace, and a session is a sequence of language tasks in one scene.

The agent acts by writing programs against three interfaces. arms moves the arms and grippers. model answers geometric queries, such as where an object can be grasped. look captures from the cameras the agent chooses. Behind these interfaces, WorldRUA keeps a world model \mathcal{W} of the scene and runs one loop (Fig. 2). The agent writes a program, WorldRUA rehearses it in \mathcal{W} , and the robot executes only the steps that the rehearsal approves. What the robot then sees and touches updates \mathcal{W} , and the loop continues.

The rest of this section follows this loop. Section 3.2 describes rehearsal and execution. Sections 3.3, 3.4 and 3.5 then describe how \mathcal{W} is built under the three principles. It is foveated, it grows through active looks, and it persists across tasks.

### S6 · 3.2 Rehearse before acting

[原文定位](https://arxiv.org/html/2612.38306v1#S3.SS2)

A robot cannot undo a mistake. WorldRUA therefore checks every program in \mathcal{W} before the arm moves.

Rehearsal.

Programs do not hard-code poses. They ask \mathcal{W} for them when they run, such as a grasp of the book or the pose that brings the book into the slot. The same program therefore serves both rehearsal and execution. During rehearsal, \mathcal{W} moves the robot along each step and measures the clearance h_{j} between the moving body and every entity j the step does not intend to touch; a program declares its intended contacts (the touch argument in Fig. 4). The clearance must exceed a margin that covers what \mathcal{W} does not know,

\rho_{j}=k\,\bigl(\sigma_{j}+\sigma_{r}+\sigma_{\mathrm{held}}\bigr),

(1)

where \sigma_{j} is the uncertainty of entity j (Sec. 3.3), \sigma_{r} is the error of the arm, \sigma_{\mathrm{held}} is the uncertainty of any object in the hand, and k is a confidence factor ( k{=}2 in all experiments). A step is feasible if every clearance exceeds its margin, infeasible if some clearance is negative, and undecided otherwise. The agent reads the resulting trace as it would read a failing test.

Execution.

Only the steps up to the first one that is not feasible run on the robot. A later step runs only after a look in the program has updated \mathcal{W} , and it is then checked again against \mathcal{W} as it now stands. One program can thus carry a whole task, and the agent is called back only when a program stops.

Staying synchronized.

\mathcal{W} follows the real world through contacts and looks. When a gripper closes or opens on an object, \mathcal{W} applies the expected outcome and widens that object’s uncertainty by a bound on what such a contact can do to its pose. When a camera sees the object again, \mathcal{W} re-registers it and narrows the uncertainty to the registration residual. When the robot disagrees with \mathcal{W} , for example when a grasp misses or a guarded move meets resistance, the program stops and \mathcal{W} records what the failure revealed. The agent then continues from the real state.

A plan that is checked once and executed open loop cannot react to what contact reveals. In WorldRUA, every step is checked against the latest state of the scene.

### S7 · 3.3 Foveated world model

[原文定位](https://arxiv.org/html/2612.38306v1#S3.SS3)

Most of a scene never comes near the gripper. WorldRUA therefore models the scene coarsely by default and precisely only where a step needs it.

What the model holds.

\mathcal{W} holds the robot state and a set of entities, one per object. Each entity e_{i} has observed points, a pose, and an uncertainty \sigma_{i} that bounds the position error of its surface. \mathcal{W} starts from one head-camera frame and grows with every look. The uncertainty of an entity comes from the depth error of the camera, which grows with range [53], and from the contacts since it was last seen,

\sigma_{i}=\beta_{0}+\beta_{1}z_{i}^{2}+\sigma^{\mathrm{touch}}_{i},

(2)

where z_{i} is the closest range from which the entity was seen and \beta_{0},\beta_{1} come from the sensor’s data sheet. A head camera a metre away cannot deliver millimetre geometry. A wrist camera at 20 cm can.

How precise is precise enough.

The margin of Eq. 1 answers this question. A step that passes the check stays clear even if every entity is off by its full uncertainty, so \mathcal{W} is precise enough for that step. We call this plan sufficiency. Entities far from every step pass with a coarse model, and only entities near a contact must be known precisely. The precision of an entity is thus set by how close the program comes to it, not by its category or a global resolution (Fig. 1).

Method

Agent model

Train.

World

model

SR (%) \uparrow

OpenVLA

–

✓

✗

0.0

\pi_{0}

–

✓

✗

0.0

\pi_{0.5}

–

✓

✗

8.0

OpenRUA

Opus 5

✗

✗

60.4

ORA

DeepSeek

✗

✗

66.4

Opus 5.5

✗

✗

80.6

DeepSeek

✗

✓

71.4

WorldRUA

Opus 5.5

✗

✓

82.0

Table 1: LIBERO-PRO (LIBERO-10) under the position perturbation. Success rate (%). The trained policies are from the benchmark’s leaderboard.

Figure 3: LIBERO-PRO (LIBERO-10) efficiency. Mean time, environment steps, and model calls per episode. OpenRUA and ORA use their official models, Opus 5 and DeepSeek. Lower is better.

### S8 · 3.4 Active perception

[原文定位](https://arxiv.org/html/2612.38306v1#S3.SS4)

An undecided step means that \mathcal{W} is too uncertain about some entity. The next frame from a fixed camera rarely fixes this. The agent instead goes and looks.

What to look at.

WorldRUA tells the agent which entity is in doubt and how precise it must become for the step to be decided,

\sigma^{\star}_{j}=h_{j}/k-\sigma_{r}-\sigma_{\mathrm{held}}.

(3)

If \sigma^{\star}_{j} is below what a close look can deliver, the step needs more room or a declared contact instead of a look.

How to look.

The agent decides. It can aim a free wrist camera at the entity from a chosen side and distance, carry a held object into a camera’s view, or take a frame from a fixed camera. Each capture is fused into \mathcal{W} .

What cannot be seen.

Some space cannot be seen until an object is moved, such as the back of a mug. There, the agent guesses from common sense [51] and moves into the guessed space with a guarded motion that stops at the first resistance.

Perception thus follows the task. Looks are spent only where a decision depends on them.

### S9 · 3.5 Persistent scene memory

[原文定位](https://arxiv.org/html/2612.38306v1#S3.SS5)

A scene outlasts a task. The shelf measured for the first book is the same shelf for the twentieth. WorldRUA keeps what the agent learns in a scene in three parts.

The robot as it is.

A robot’s description lists the joint ranges it allows, not always what happens within them. On our platform, the forearm meets the upper arm well inside the declared range. Once per scene, a check-up drives each joint through its range with the contact guard on and records the real limits, which then bound every later plan.

The workspace.

\mathcal{W} is kept between tasks. A new task checks it against one head-camera frame. Entities that agree need not be looked at again, entities that have moved are re-posed, and new ones are added.

The notebook.

What the agent learns beyond any one task is written down in prose, such as how to grasp a slender object with this gripper or which camera sees which part of the workspace well. The agent adds to it at the end of a task and reads it at the start of the next.

Later tasks inherit all three parts. The cost of a task therefore depends on what has changed in the scene, not on its size.

### S10 · 4 Experiments

[原文定位](https://arxiv.org/html/2612.38306v1#S4)

We test whether rehearsing in a world model serves a robot-use agent better than trial and error on the robot. Section 4.2 compares WorldRUA with robot-use agents (RUAs) that keep no model, first in success and then in cost, and Sec. 4.3 moves to a physical robot. Section 5 then analyzes where the gains come from.

### S11 · 4.1 Experimental setup

[原文定位](https://arxiv.org/html/2612.38306v1#S4.SS1)

Evaluation benchmarks.

We evaluate WorldRUA on two simulated benchmarks and on a real robot.

Simulation.

(1) RoboTwin 2.0 [14] has 50 dual-arm tasks for the Agilex-Aloha platform, each in a clean and a randomized scene.

(2) LIBERO-PRO [121] perturbs the LIBERO tasks on a Franka arm. We use its LIBERO-10 suite of ten long-horizon tasks under its position perturbation (libero_10_swap), which relocates the objects in the scene.

Real robot. We deploy on a physical dual-arm ARX X5 with overhead and wrist RGB-D cameras across three representative multi-stage tasks: long-horizon pipetting, egg placement, and block stacking (Tab. 3).

Baselines.

Our baselines are two open RUAs, OpenRUA [17] and ORA [81]. Both follow the act, observe, and correct loop and keep no model of the scene, so the comparison sets an agent with a world model against agents without one. We run each from its official code with its official agent model, Claude Code with Opus 5 for OpenRUA and DeepSeek for ORA. We also run ORA with Opus 5.5, the model WorldRUA uses, which fixes the agent model between the two. WorldRUA itself runs with Opus 5.5 and with the same DeepSeek version as ORA. On LIBERO-PRO we add the trained policies from the benchmark’s leaderboard: OpenVLA [55], \pi_{0} [6], and \pi_{0.5} [84].

Protocol.

Each benchmark’s own criteria decide success. On RoboTwin 2.0, every task runs with 5 fixed seeds in clean and in randomized scenes, 250 episodes each, with 30 minutes per episode. On LIBERO-PRO, each task runs 50 times as the benchmark prescribes, 500 episodes in total, with 40 minutes per episode. An episode that reaches its limit counts as a failure, and Time is the mean over all episodes, failed ones included. Agents receive the RGB-D streams and the task instruction. WorldRUA uses one system manual for all tasks and benchmarks, and outside Sec. 5.3 every episode starts with an empty model and notebook. In all tables, the World model column marks whether a method keeps a model of the scene and the Train. column whether it is trained on robot demonstrations; the best result is in bold and the second best underlined.

### S12 · 4.2 Main results

[原文定位](https://arxiv.org/html/2612.38306v1#S4.SS2)

WorldRUA with Opus 5.5 has the highest success rate on both benchmarks (Tabs. 2 and 1) and the lowest cost (Tabs. 2 and 3).

Success with the agent model fixed.

WorldRUA succeeds more often than ORA when both use the same agent model. On RoboTwin 2.0, WorldRUA succeeds in 96.4% of clean and 84.8% of randomized episodes, and ORA with the same Opus 5.5 in 88.8% and 81.2% (Tab. 2). The agent model is identical in the two rows, so the 5.6 points between their averages come from the harness rather than the model. Put as failures, WorldRUA fails in 3.6% of clean episodes, about a third of ORA’s 11.2%. On LIBERO-PRO (LIBERO-10) the two are closer, 82.0% against 80.6% (Tab. 1). The trained policies fail once the objects are relocated, and the best of them, \pi_{0.5} , succeeds in 8.0% of episodes. Their competence is tied to the layouts in their data, whereas an agent reasons about the scene in front of it. Even the weakest agent, OpenRUA at 60.4%, is more than 50 points above the best trained policy, a gap between paradigms that is larger than the gap among agents.

A weaker agent model.

The gain holds with a weaker agent model. With DeepSeek, WorldRUA reaches 77.0% on RoboTwin 2.0 and 71.4% on LIBERO-PRO, against 73.4% and 66.4% for ORA. The margin is widest in randomized scenes with DeepSeek, 73.6% against 67.2%, and in clean scenes with Opus 5.5, 96.4% against 88.8%. With DeepSeek, WorldRUA also exceeds OpenRUA with Opus 5 on both benchmarks. Section 5.2 examines how the two models use the harness.

Table 2: RoboTwin 2.0. Success rate (%) in clean and randomized scenes, their mean, and the mean time per episode.

Method

Agent model

World

model

Clean \uparrow

Random \uparrow

Avg \uparrow

Time

(min) \downarrow

OpenRUA

Opus 5

✗

78.8

64.0

71.4

20.4

ORA

DeepSeek

✗

79.6

67.2

73.4

16.7

Opus 5.5

✗

88.8

81.2

85.0

12.7

DeepSeek

✓

80.4

73.6

77.0

9.5

WorldRUA

Opus 5.5

✓

96.4

84.8

90.6

8.0

Cost.

Rehearsal moves trial and error off the robot, so the robot does less (Fig. 3). On LIBERO-PRO with the same DeepSeek model, WorldRUA takes 1,061 environment steps per episode where ORA takes 2,533, 58% fewer, and finishes in 12.9 minutes instead of 19.2, with 54.9 model calls instead of 65.7. Model calls thus fall by 16% while environment steps fall by 58%: the agent is consulted almost as often, but each call leads to about half as much robot motion (19 against 39 steps per call). RoboTwin 2.0 shows the same order (Tab. 2): episodes of WorldRUA average 8.0 minutes with Opus 5.5 and 9.5 with DeepSeek, against 12.7 and 16.7 for ORA and 20.4 for OpenRUA.

Figure 4: Real-robot execution traces for (a) pipetting and (b) egg placement. Left: the agent’s program. Top rows: the world model \mathcal{W} at each keyframe. Bottom rows: the robot at the same moment, seen by its cameras.

Table 3: Real-robot success rates (%), 4 trials per task. Overall counts completions without human intervention. P1–P4: initial pipetting transfer, refill, second transfer, and tool return; E1–E4: sequential egg placements; B1–B4: colored block stacking.

Method

Agent model

World

model

Long-horizon pipetting

Egg placement

Block stacking

P1

P2

P3

P4

Overall

E1

E2

E3

E4

Overall

B1

B2

B3

B4

Overall

OpenRUA

Opus 5

✗

50

50

50

75

25

75

50

50

25

25

75

50

50

75

25

ORA

DeepSeek

✗

75

50

75

75

50

75

75

50

50

25

75

75

50

75

50

WorldRUA

Opus 5.5

✓

75

75

100

100

75

100

75

100

75

50

100

100

75

100

75

### S13 · 4.3 Real-robot experiments

[原文定位](https://arxiv.org/html/2612.38306v1#S4.SS3)

The same harness and manual run a physical robot without change. WorldRUA completes pipetting in 75% of trials, egg placement in 50%, and block stacking in 75%, with no human intervention (Tab. 3). ORA completes 50%, 25%, and 50%, and OpenRUA 25% of each. Both baselines run with their official agent models. When a subtask fails, we reset the scene and evaluate the later stages, so every subtask is scored over all four trials. WorldRUA is best or tied for best on every one of them. Counted per subtask, WorldRUA succeeds in 43 of 48 attempts, ORA in 32, and OpenRUA in 27. Errors compound over the four stages of a trial, which is why complete trials are rarer than subtask successes for every agent.

Figure 4 follows two of these runs. In each, the agent writes one program against the world model \mathcal{W} , which returns grasps and placements that are kinematically feasible. Before a tight contact, such as inserting the pipette into the tube in (a) or lowering the egg into the tray in (b), a wrist look sharpens the entity the next touch depends on, and the step runs once its rehearsal certifies the clearance. Through every look and touch, the model in the top rows stays in step with the scene in the bottom rows.

### S14 · 5 Analysis

[原文定位](https://arxiv.org/html/2612.38306v1#S5)

The benchmark and real-robot evaluations show that WorldRUA works; this section asks why, in three parts:

(1) foveated modeling and targeted looks resolve tight clearances without dense rescanning (Sec. 5.1);

(2) rehearsal turns the world model into a search space that agent models of different strength can use (Sec. 5.2); and

(3) persistent scene memory amortizes modeling across the tasks of a session (Sec. 5.3).

### S15 · 5.1 Foveated geometry and active perception

[原文定位](https://arxiv.org/html/2612.38306v1#S5.SS1)

(a) Touches per task

(b) Uncertainty of each entity

(c) Paired uncertainty change

Figure 5: Foveated geometry in practice. (a) Success across tasks grouped by number of touches. (b) Entity uncertainty versus required clearance: close looks are concentrated on narrow clearances, while unvisited objects remain at head-camera uncertainty (grey band). (c) Uncertainty reduction from wrist-camera observations across clearance bins.

Robustness to contact and clearance.

To evaluate how WorldRUA handles multi-step interactions and tight tolerances, we track task success across episodes grouped by the number of physical touches (Fig. 5a) and minimum clearance margins.

As tasks require more physical touches, WorldRUA maintains 86% success even on tasks requiring five or more touches, which we attribute to updating and re-checking \mathcal{W} after each contact (Sec. 3.2).

Similarly, as clearances shrink toward millimeter tolerances, WorldRUA stays at 82% even under <5 mm clearances, certifying narrow passages in \mathcal{W} rather than discovering them through physical collision.

Selective foveation.

To investigate how visual precision is allocated in practice, we record the relationship between each entity’s clearance distance h and its surface uncertainty \sigma across the experiments (Fig. 5b).

The results show that rather than performing costly dense reconstruction of the entire workspace, WorldRUA allocates visual attention foveally: entities far from planned interactions remain at the coarse head-camera uncertainty of 3–6 mm (grey band), whereas only objects with narrow clearance margins receive targeted looks, bringing their uncertainty below the target \sigma^{\star} that the step requires (Eq. 3).

Efficiency of targeted looks.

To quantify the precision gain of each close observation, we collect the paired uncertainty of each entity before and after every wrist-camera look across clearance bins (Fig. 5c).

The results show that active perception achieves the required precision with minimal visual overhead: for an entity seen only by the head camera, the first wrist-camera look (Eq. 2) cuts uncertainty roughly in half.

Subsequent looks on the same entity yield diminishing returns, suggesting that one targeted look is usually enough and that dense rescanning is unnecessary.

Figure 6: The weaker model reasons more, not less. (a) Median thinking text per episode: DeepSeek emits 27.5\times more characters than Opus 5.5. (b) Physical commands remain comparable, while thinking blocks double. (c) Deliberation rises from about 30% to about 70% of episode time.

### S16 · 5.2 Rehearsal as a search space across agent models

[原文定位](https://arxiv.org/html/2612.38306v1#S5.SS2)

WorldRUA supports agent models of very different capability. Replacing Opus 5.5 with the weaker open-weights DeepSeek preserves about 85% of the success rate on both RoboTwin and LIBERO-PRO, and WorldRUA stays ahead of ORA under the same model (Tabs. 2 and 1). This raises a natural question: if the weaker model is less capable, where does the capability gap go?

The answer is that the gap moves from the robot into the agent’s thinking. Physical execution barely changes: per episode, DeepSeek issues about 30 robot commands against 30–50 for Opus 5.5, and on LIBERO-PRO its environment steps rise by only a tenth (Fig. 3). Reasoning, by contrast, grows sharply. DeepSeek produces a median of 302k characters of thinking per episode against 11k for Opus 5.5 ( 27\times ), makes about twice the model calls, and spends 60–78% of episode time deliberating against about 30% (Fig. 6a,c). The weaker model reasons more, not less.

This conversion is what the world model provides. The weaker model forms worse spatial hypotheses: it repeatedly re-derives camera frames and object identities that Opus 5.5 resolves at once. Without a world model, a wrong hypothesis can only be exposed by acting on it: ORA with the same DeepSeek model takes 2.4 \times the environment steps of WorldRUA on LIBERO-PRO (Fig. 3). In WorldRUA, every program is rehearsed in \mathcal{W} before the arm moves (Eq. 1), so a wrong hypothesis fails in rehearsal, is discarded, and is revised. Rehearsal thus makes the world model a backtrackable search space, and the weaker model makes up for poorer one-shot intuition by searching it longer.

The two models use this search space differently (Fig. 6b). DeepSeek emits 52 thinking blocks for about 30 commands, testing the task in small, conservative steps. Opus 5.5 emits 23 blocks for 30–50 commands, committing to longer sequences and adapting from physical feedback. In both cases, a failed attempt costs thinking time rather than a physical mistake.

### S17 · 5.3 Persistent scene memory across sessions

[原文定位](https://arxiv.org/html/2612.38306v1#S5.SS3)

Figure 7: Scene memory in real-robot deployment. Minutes per episode over 20 sequential tasks in one physical workspace under three persistence regimes: none rebuilds the world model from scratch in every episode; robot retains only the measured joint limits; full additionally retains the workspace fixtures and object geometries.

A physical workspace outlasts any single task. Robot-use agents without a world model start every task from raw observations, so knowledge gathered in one episode is lost in the next. In WorldRUA, the world model persists across tasks (Sec. 3.5): measured joint limits, static fixtures, and object geometries acquired in earlier episodes serve as a grounded prior for later ones, which need only verify and update the parts of the scene that have changed.

We measure this effect with an ablation over 20 sequential real-robot tasks in a single workspace (Fig. 7), adding persistent components one at a time. Without memory, per-episode time stays flat, averaging 8.3 minutes from the eleventh task onward. Retaining the measured joint limits reduces this to 6.5 minutes, since plans no longer stop at kinematic boundaries that the robot description does not declare. Additionally retaining the workspace and object geometries reduces it to 4.8 minutes, 1.7 \times faster than without memory, as later tasks re-verify existing entities against a single head-camera frame instead of looking at them again. The gains saturate within the first ten tasks, after which the cost of an episode reflects what has changed in the scene rather than its size. Scene memory thus turns the world model from a per-task cost into an amortized asset.

### S18 · 6 Conclusion

[原文定位](https://arxiv.org/html/2612.38306v1#S6)

We asked who should build the world model of a robot-use agent, and how much of it. In WorldRUA, the agent grows it as it acts: precise where the next touch needs it, rough elsewhere, and kept with the scene. Every program is rehearsed there before the arm moves. With the agent model fixed, it succeeds in 90.6% of RoboTwin 2.0 episodes, against 85.0% for the strongest agent without a world model. It also takes less time and fewer robot steps, and the same harness runs a real robot. With scene memory, later tasks finish 1.7 \times faster.

### S19 · References

[原文定位](https://arxiv.org/html/2612.38306v1#bib)

[1]

Alessandro Adami, Sebastian Zudaire, Ruggero Carli, and Pietro Falco.

Real2Sim via active perception with behavior trees automatically

generated by VLMs.

arXiv preprint arXiv:2601.08454, 2026.

[2]

John Aloimonos, Isaac Weiss, and Amit Bandyopadhyay.

Active vision.

International Journal of Computer Vision, 1(4):333–356, 1988.

[3]

Ruzena Bajcsy.

Active perception.

Proceedings of the IEEE, 76(8):966–1005,

1988.

[4]

Dana H. Ballard.

Animate vision.

Artificial Intelligence, 48(1):57–86,

1991.

[5]

Paul J. Besl and Neil D. McKay.

A method for registration of 3-D shapes.

IEEE Transactions on Pattern Analysis and Machine

Intelligence, 14(2):239–256, 1992.

[6]

Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea

Finn, Niccolo Fusai, Lachy Groom, Karol Hausman, Brian Ichter, et al.

\pi_{0} : A vision-language-action flow model for general robot

control.

arXiv preprint arXiv:2410.24164, 2024.

[7]

Jeannette Bohg, Karol Hausman, Bharath Sankaran, Oliver Brock, Danica Kragic,

Stefan Schaal, and Gaurav S. Sukhatme.

Interactive perception: Leveraging action in perception and

perception in action.

IEEE Transactions on Robotics, 33(6):1273–1291, 2017.

[8]

Josh Bongard, Victor Zykov, and Hod Lipson.

Resilient machines through continuous self-modeling.

Science, 314(5802):1118–1121, 2006.

[9]

Jake Bruce, Michael Dennis, Ashley Edwards, Jack Parker-Holder, Yuge Shi,

Edward Hughes, et al.

Genie: Generative interactive environments.

In ICML, 2024.

[10]

Boyuan Chen, Robert Kwiatkowski, Carl Vondrick, and Hod Lipson.

Fully body visual self-modeling of robot morphologies.

Science Robotics, 7(68):eabn1944, 2022.

[11]

Chen Chen, Omid Bagherieh, Naveen Nikamanth Appiah Balaji, Jesse T. Gonzalez,

Negin Heravi, Fahad Islam, Xueting Li, Jean-Baptiste Regli, Kejia Ren, Petr

Švec, David J. Yoon, Matthias Müller, and Vladlen Koltun.

On agentic manipulation policies.

arXiv preprint arXiv:2611.09892, 2026a.

[12]

Guanxiong Chen, Qianjun Xia, Jiawei Peng, Heng Zhang, Pengyu Jing, Bole Ma,

et al.

Agentic Real2Sim: Physics-based world modeling with vision-language

agents.

arXiv preprint arXiv:2607.19190, 2026b.

[13]

Haoyuan Chen, Shuo Liang, Hexin Wang, Yixing Ma, Zhongjie Lao, Hongzhan Lin,

Enqiao Lu, Guangyang Wu, Zeyu Liang, Meng Luo, et al.

ARC-AGI-3D: Benchmarking task execution from abstract goals in

simulated 3D environments.

arXiv preprint arXiv:2612.28817, 2026c.

[14]

Tianxing Chen, Zanxin Chen, Baijun Chen, Zijian Cai, Yibin Liu, Zixuan Li,

Qiwei Liang, Xianliang Lin, et al.

RoboTwin 2.0: A scalable data generator and benchmark with strong

domain randomization for robust bimanual robotic manipulation.

arXiv preprint arXiv:2506.18088, 2025.

[15]

Yanzhe Chen, Zechen Bai, Zhijun Cao, Wenzheng Zeng, Kevin Qinghong Lin, Yiqi

Lin, Guoqiang Liang, Kevin Yuchen Ma, Qiming Huang, and Mike Zheng Shou.

Show-Harness: Just a VLM agent can play robots.

arXiv preprint arXiv:2609.10522, 2026d.

[16]

Zoey Chen, Aaron Walsman, Marius Memmel, Kaichun Mo, Alex Fang, Karthikeya

Vemuri, Alan Wu, Dieter Fox, and Abhishek Gupta.

URDFormer: A pipeline for constructing articulated simulation

environments from real-world images.

In RSS, 2024.

[17]

Zhaoyang Chu, Earl T. Barr, Claire Le Goues, Peter O’Hearn, Mark Harman,

Federica Sarro, and He Ye.

OpenRUA: Robot-use agents are zero-shot visuomotor policies.

arXiv preprint arXiv:2610.02459, 2026.

[18]

Ian Chuang, Andrew Lee, Dechen Gao, M-Mahdi Naddaf-Sh, and Iman Soltani.

Active vision might be all you need: Exploring active vision in

bimanual robotic manipulation.

arXiv preprint arXiv:2409.17435, 2024.

[19]

Ian Chuang, Jinyu Zou, Andrew Lee, Dechen Gao, and Iman Soltani.

Look, focus, act: Efficient and robust robot learning via human gaze

and foveated vision transformers.

arXiv preprint arXiv:2507.15833, 2025.

[20]

Cl Connolly.

The determination of next best views.

In ICRA, pages 432–435, 1985.

[21]

Kenneth J. W. Craik.

The Nature of Explanation.

Cambridge University Press, 1943.

[22]

Xuehao Cui, Guangyang Wu, Zhenghao Gan, Guangtao Zhai, and Xiaohong Liu.

Face2QR: A unified framework for aesthetic, face-preserving, and

scannable QR code generation.

In Advances in Neural Information Processing Systems, 2024.

[23]

Aidan Curtis, Xiaolin Fang, Leslie Pack Kaelbling, Tomás Lozano-Pérez,

and Caelan Reed Garrett.

Long-horizon manipulation of unknown objects via task and motion

planning with estimated affordances.

In ICRA, 2022.

[24]

Tianyuan Dai, Josiah Wong, Yunfan Jiang, Chen Wang, Cem Gokmen, Ruohan Zhang,

Jiajun Wu, and Li Fei-Fei.

Automated creation of digital cousins for robust policy learning.

In CoRL, 2024.

[25]

Liaoyuan Fan, Zetian Xu, Chen Cao, Wenyao Zhang, Mingqi Yuan, and Jiayu Chen.

AIM: Intent-aware unified world action modeling with spatial value

maps.

arXiv preprint arXiv:2604.11135, 2026.

[26]

Letian Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli

Xiao, Fei-Fei Li, Guanya Shi, Jiajun Wu, Shankar Sastry, Yuke Zhu, Ken

Goldberg, and Linxi Fan.

CaP-X: A framework for benchmarking and improving coding agents for

robot manipulation.

In ICML, 2026.

[27]

Hongcheng Gao, Jianshu Zeng, Alex Zhou, Shijia Ge, Xuan Shangguan, Yazhe Wang,

et al.

HexaShell: A universal harness for robot coding agents in

simulation and the real world.

arXiv preprint arXiv:2610.23479, 2026.

[28]

Caelan Reed Garrett, Tomás Lozano-Pérez, and Leslie Pack Kaelbling.

PDDLStream: Integrating symbolic planners and blackbox samplers via

optimistic adaptive planning.

In ICAPS, 2020a.

[29]

Caelan Reed Garrett, Chris Paxton, Tomás Lozano-Pérez, Leslie Pack

Kaelbling, and Dieter Fox.

Online replanning in belief space for partially observable task and

motion problems.

In ICRA, 2020b.

[30]

Caelan Reed Garrett, Rohan Chitnis, Rachel Holladay, Beomjoon Kim, Tom Silver,

Leslie Pack Kaelbling, and Tomás Lozano-Pérez.

Integrated task and motion planning.

Annual Review of Control, Robotics, and Autonomous Systems,

4:265–293, 2021.

[31]

Charlie Gauthier, Sacha Morin, and Liam Paull.

PerceptTwin: Semantic scene reconstruction for iterative LLM

planning and verification.

arXiv preprint arXiv:2606.04226, 2026.

[32]

Qiao Gu, Alihusein Kuwajerwala, Sacha Morin, Krishna Murthy Jatavallabhula,

Bipasha Sen, Aditya Agarwal, Corban Rivera, William Paul, et al.

ConceptGraphs: Open-vocabulary 3D scene graphs for perception and

planning.

In ICRA, 2024.

[33]

Xiao Guo, Xiufeng Song, Yue Zhang, Xiaohong Liu, and Xiaoming Liu.

Rethinking vision-language model in face forensics: Multi-modal

interpretable forged face detector.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, 2025.

[34]

David Ha and Jürgen Schmidhuber.

World models.

arXiv preprint arXiv:1803.10122, 2018.

[35]

Danijar Hafner, Jurgis Pasukonis, Jimmy Ba, and Timothy Lillicrap.

Mastering diverse domains through world models.

arXiv preprint arXiv:2301.04104, 2023.

[36]

Yuhang Hu, Jiong Lin, and Hod Lipson.

Teaching robots to build simulations of themselves.

Nature Machine Intelligence, 7(3):484–494, 2025.

[37]

Ruopeng Huang, Boyu Yang, Wenlong Gui, Jeremy Morgan, Erdem Biyik, and Jiachen

Li.

SyncTwin: Fast digital twin construction and synchronization for

safe robotic manipulation.

arXiv preprint arXiv:2601.09920, 2026.

[38]

Wenlong Huang, Fei Xia, Ted Xiao, Harris Chan, Jacky Liang, Pete Florence, Andy

Zeng, Jonathan Tompson, Igor Mordatch, Yevgen Chebotar, et al.

Inner monologue: Embodied reasoning through planning with language

models.

In CoRL, 2022.

[39]

Wenlong Huang, Chen Wang, Ruohan Zhang, Yunzhu Li, Jiajun Wu, and Li Fei-Fei.

VoxPoser: Composable 3D value maps for robotic manipulation with

language models.

In CoRL, 2023.

[40]

Wenlong Huang, Chen Wang, Yunzhu Li, Ruohan Zhang, and Li Fei-Fei.

ReKep: Spatio-temporal reasoning of relational keypoint constraints

for robotic manipulation.

In CoRL, 2024.

[41]

Nathan Hughes, Yun Chang, and Luca Carlone.

Hydra: A real-time spatial perception system for 3D scene graph

construction and optimization.

In RSS, 2022.

[42]

Stefan Isler, Reza Sabzevari, Jeffrey Delmerico, and Davide Scaramuzza.

An information gain formulation for active volumetric 3D

reconstruction.

In ICRA, 2016.

[43]

Arnav Kumar Jain, Yilin Wu, Jesse Farebrother, Gokul Swamy, and Andrea Bajcsy.

WEAVER, better, faster, longer: An effective world model for

robotic manipulation.

arXiv preprint arXiv:2606.13672, 2026.

[44]

Hanxiao Jiang, Hao-Yu Hsu, Kaifeng Zhang, Hsin-Ni Yu, Shenlong Wang, and Yunzhu

Li.

PhysTwin: Physics-informed reconstruction and simulation of

deformable objects from videos.

In ICCV, 2025.

[45]

Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir

Press, and Karthik Narasimhan.

SWE-bench: Can language models resolve real-world GitHub issues?

In ICLR, 2024.

[46]

Roland S. Johansson, Göran Westling, Anders Bäckström, and

J. Randall Flanagan.

Eye–hand coordination in object manipulation.

Journal of Neuroscience, 21(17):6917–6932, 2001.

[47]

Leslie Pack Kaelbling and Tomás Lozano-Pérez.

Hierarchical task and motion planning in the now.

In ICRA, 2011.

[48]

Leslie Pack Kaelbling and Tomás Lozano-Pérez.

Integrated task and motion planning in belief space.

The International Journal of Robotics Research, 32(9–10):1194–1227, 2013.

[49]

Li Kang, Xiufeng Song, Heng Zhou, Yiran Qin, Jie Yang, Xiaohong Liu, Philip

Torr, Lei Bai, and Zhenfei Yin.

VIKI-R: Coordinating embodied multi-agent cooperation via

reinforcement learning.

In Advances in Neural Information Processing Systems, Datasets

and Benchmarks Track, 2025.

[50]

Li Kang, Heng Zhou, Xiufeng Song, Rui Li, Bruno N. Y. Chen, Ziye Wang, Ximeng

Meng, Stone Tao, Yiran Qin, Xiaohong Liu, et al.

Advances and innovations in the multi-agent robotic system (MARS)

challenge.

arXiv preprint arXiv:2601.18733, 2026.

[51]

Gaetano Kanizsa.

Organization in Vision: Essays on Gestalt Perception.

Praeger, 1979.

[52]

Justin Kerr, Kush Hari, Ethan Weber, Chung Min Kim, Brent Yi, Tyler Bonnen, Ken

Goldberg, and Angjoo Kanazawa.

Eye, robot: Learning to look to act with a BC-RL perception-action

loop.

In CoRL, 2025.

[53]

Kourosh Khoshelham and Sander Oude Elberink.

Accuracy and resolution of Kinect depth data for indoor mapping

applications.

Sensors, 12(2):1437–1454, 2012.

[54]

Chung Min Kim, Brent Yi, Hongsuk Choi, Yi Ma, Ken Goldberg, and Angjoo

Kanazawa.

PyRoki: A modular toolkit for robot kinematic optimization.

arXiv preprint arXiv:2505.03728, 2025.

[55]

Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Ted Xiao, Ashwin Balakrishna,

Suraj Nair, Rafael Rafailov, Ethan Foster, Grace Lam, Pannag Sanketi, et al.

OpenVLA: An open-source vision-language-action model.

In Conference on Robot Learning (CoRL), 2024.

[56]

Robert Kwiatkowski and Hod Lipson.

Task-agnostic self-modeling machines.

Science Robotics, 4(26):eaau9354, 2019.

[57]

Michael Land, Neil Mennie, and Jennifer Rusted.

The roles of vision and eye movements in the control of activities of

daily living.

Perception, 28(11):1311–1328, 1999.

[58]

Changlin Li, Guangyang Wu, Yanan Sun, Xin Tao, Chi-Keung Tang, and Yu-Wing Tai.

H-VFI: Hierarchical frame interpolation for videos with large

motions.

arXiv preprint arXiv:2211.11309, 2022.

[59]

Guangzhao Li, Kangrui Cen, Baixuan Zhao, Yi Xin, Siqi Luo, Guangtao Zhai, Lei

Zhang, and Xiaohong Liu.

LayerT2V: A unified multi-layer video generation framework.

In Proceedings of the 43rd International Conference on Machine

Learning, pages 66143–66172. PMLR, 2026a.

[60]

Guangzhao Li, Qingyan Wei, Huayu Zheng, Yige Zheng, Chaoyang Zhang, Jie Yang,

Yunan Ding, Yan Tai, Siqi Luo, and Xiaohong Liu.

InsertFuse: A unified framework for multi-category reference-guided

image insertion.

arXiv preprint arXiv:2608.06490, 2026b.

[61]

Guangzhao Li, Yanming Yang, Chenxi Song, Xiaohong Liu, and Chi Zhang.

FlowDirector: Training-free flow steering for precise text-to-video

editing.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, pages 7805–7815, 2026c.

[62]

Haoyang Li, Yang You, Hao Su, and Leonidas Guibas.

PhysMem: Scaling test-time memory for embodied physical reasoning.

arXiv preprint arXiv:2602.20323, 2026d.

[63]

Qi Li and Xinchao Wang.

Jeva: System one models from first principles.

arXiv preprint arXiv:2610.18773, 2026a.

[64]

Qi Li and Xinchao Wang.

Sponge tool attack: Stealthy denial-of-efficiency against

tool-augmented agentic reasoning.

In International Conference on Machine Learning,

2026b.

[65]

Qi Li, Runpeng Yu, and Xinchao Wang.

Vid-SME: Membership inference attacks against large video

understanding models.

Advances in Neural Information Processing Systems,

38:111572–111596, 2026e.

[66]

Qi Li, Xingyi Yang, and Xinchao Wang.

BadWAM: When world-action models dream right but act wrong.

In International Conference on Learning Representations, 2027.

[67]

Wenhao Li, Guangyang Wu, Wenyi Wang, Peiran Ren, and Xiaohong Liu.

FastLLVE: Real-time low-light video enhancement with

intensity-aware look-up table.

In Proceedings of the 31st ACM International Conference on

Multimedia, pages 8134–8144, 2023.

[68]

Yihan Li, Yating Feng, Shengjiu Sun, Jianing Chen, Hao Ren, Bowen Yang,

Weisheng Xu, Qiwei Wu, Hui Cheng, and Renjing Xu.

Agentic RSR: Real-to-sim-to-real through scene reconstruction and

execution-grounded robot policies.

arXiv preprint arXiv:2610.10479, 2026f.

[69]

Zexi Li, Yehang Zhang, Wenqian Li, Haojian Huang, Chenxu Wang, Shiyuan Deng,

et al.

Robo-Harness K1: Harnessing robot-use agents via perception

augmentation.

arXiv preprint arXiv:2609.29389, 2026g.

[70]

Jacky Liang, Wenlong Huang, Fei Xia, Peng Xu, Karol Hausman, Brian Ichter, Pete

Florence, and Andy Zeng.

Code as policies: Language model programs for embodied control.

In ICRA, 2023.

[71]

Liangzhen Liu, Guangzhao Li, Qi Xie, Zhaowen Wang, Li Kuang, Yingjie Xia, and

Jianwei Yin.

SceneVLP: Augmenting vision-language pre-training models for video

action recognition with video scene graphs.

IEEE Transactions on Circuits and Systems for Video

Technology, 36(10):14491–14503, 2026.

[72]

Zeyi Liu, Arpit Bahety, and Shuran Song.

REFLECT: Summarizing robot experiences for failure explanation and

correction.

In CoRL, 2023.

[73]

Siqi Luo, Haoran Yang, Yi Xin, Mingyang Yi, Guangyang Wu, Guangtao Zhai, and

Xiaohong Liu.

TR-PTS: Task-relevant parameter and token selection for efficient

tuning.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, pages 4360–4369, 2025.

[74]

Utkarsh A. Mishra, Alperen Degirmenci, Yongxin Chen, Danfei Xu, Tucker Hermans,

and Caelan Garrett.

TAMPAgent: Agentic belief-space planning for mobile manipulation.

arXiv preprint arXiv:2611.03584, 2026.

[75]

Sacha Morin, Kumaraditya Gupta, Mahtab Sandhu, Charlie Gauthier, Francesco

Argenziano, Kirsty Ellis, and Liam Paull.

Agentic scene policies.

In IROS, 2026.

[76]

Christopher E. Mower, Yuhui Wan, Hongzhan Yu, Antoine Grosnit, Jonas

Gonzalez-Billandon, Matthieu Zimmer, Puze Liu, Daniel Palenicek, Davide

Tateo, Jan Peters, et al.

A robot operating system framework for using large language models in

embodied AI.

Nature Machine Intelligence, 8(3):313–325, 2026.

[77]

NeoteAI Team and Fudan TEAI Team.

N_{0} -TWAM: Scaling tactile-native world-action model for

contact-rich manipulation.

arXiv preprint arXiv:2607.23783, 2026a.

[78]

NeoteAI Team and Fudan TEAI Team.

N_{0} -VTLA: Scaling vision-tactile-language-action model with

latent tactile tokens.

arXiv preprint arXiv:2607.23782, 2026b.

[79]

Chuanruo Ning, Kuan Fang, and Wei-Chiu Ma.

Prompting with the future: Open-world model predictive control with

interactive digital twins.

In RSS, 2025.

[80]

NVIDIA, Niket Agarwal, Arslan Ali, Maciej Bala, Yogesh Balaji, Erik Barker,

et al.

Cosmos world foundation model platform for physical AI.

arXiv preprint arXiv:2501.03575, 2025.

[81]

ORA Team.

ORA: Open robot-use agents.

Hao AI Lab blog, https://haoailab.com/blogs/ora/, 2026.

[82]

Despoina Paschalidou, Ali Osman Ulusoy, and Andreas Geiger.

Superquadrics revisited: Learning 3D shape parsing beyond cuboids.

In CVPR, 2019.

[83]

Nicholas Pfaff, Evelyn Fu, Jeremy Binagia, Phillip Isola, and Russ Tedrake.

Scalable Real2Sim: Physics-aware asset generation via robotic

pick-and-place setups.

In IROS, 2025.

[84]

Physical Intelligence, Kevin Black, Noah Brown, James Darpinian, Karan

Dhabalia, Danny Driess, et al.

\pi_{0.5} : a vision-language-action model with open-world

generalization.

arXiv preprint arXiv:2504.16054, 2025.

[85]

Yiran Qin, Li Kang, Xiufeng Song, Zhenfei Yin, Xiaohong Liu, Xihui Liu, Ruimao

Zhang, and Lei Bai.

RoboFactory: Exploring embodied agent collaboration with

compositional constraints.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, 2025.

[86]

Krishan Rana, Jesse Haviland, Sourav Garg, Jad Abou-Chakra, Ian Reid, and Niko

Suenderhauf.

SayPlan: Grounding large language models using 3D scene graphs

for scalable robot task planning.

In CoRL, 2023.

[87]

Nikhila Ravi, Valentin Gabeur, Yuan-Ting Hu, Ronghang Hu, Chaitanya Ryali,

Tengyu Ma, Haitham Khedr, Roman Rädle, Chloe Rolland, Laura Gustafson,

et al.

SAM 2: Segment anything in images and videos.

arXiv preprint arXiv:2408.00714, 2024.

[88]

Ruwen Schnabel, Roland Wahl, and Reinhard Klein.

Efficient RANSAC for point-cloud shape detection.

Computer Graphics Forum, 26(2):214–226,

2007.

[89]

William Shen, Caelan Garrett, Nishanth Kumar, Ankit Goyal, Tucker Hermans,

Leslie Pack Kaelbling, Tomás Lozano-Pérez, and Fabio Ramos.

Differentiable GPU-parallelized task and motion planning.

In RSS, 2025.

[90]

William Shen, Nishanth Kumar, Sahit Chintalapudi, Ryan Lindeborg, Jie Wang,

Christopher Watson, Edward Hu, Jing Cao, Dinesh Jayaraman, Leslie Pack

Kaelbling, and Tomás Lozano-Pérez.

TiPToP: A modular open-vocabulary robot manipulation system that

plans.

arXiv preprint arXiv:2603.09971, 2026.

[91]

Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik

Narasimhan, and Shunyu Yao.

Reflexion: Language agents with verbal reinforcement learning.

In NeurIPS, 2023.

[92]

Ishika Singh, Valts Blukis, Arsalan Mousavian, Ankit Goyal, Danfei Xu, Jonathan

Tremblay, Dieter Fox, Jesse Thomason, and Animesh Garg.

ProgPrompt: Generating situated robot task plans using large

language models.

In ICRA, 2023.

[93]

Balakumar Sundaralingam, Siva Kumar Sastry Hari, Adam Fishman, Caelan Garrett,

Karl Van Wyk, Valts Blukis, Alexander Millane, Helen Oleynikova, Ankur Handa,

Fabio Ramos, Nathan Ratliff, and Dieter Fox.

cuRobo: Parallelized collision-free minimum-jerk robot motion

generation.

arXiv preprint arXiv:2310.17274, 2023.

[94]

Martin Sundermeyer, Arsalan Mousavian, Rudolph Triebel, and Dieter Fox.

Contact-GraspNet: Efficient 6-DoF grasp generation in cluttered

scenes.

In ICRA, 2021.

[95]

Raman Talwar, Elias Nijs, Andreas Verleysen, and Francis wyffels.

Generalizing manipulation skills with a local coding agent.

arXiv preprint arXiv:2609.26499, 2026.

[96]

Chen Tang, Xinzhu Ma, Encheng Su, Xiufeng Song, Xiaohong Liu, Wei-Hong Li, Lei

Bai, Wanli Ouyang, and Xiangyu Yue.

UniSTD: Towards unified spatio-temporal learning across diverse

disciplines.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, 2025.

[97]

Marcel Torne, Anthony Simeonov, Zechu Li, April Chan, Tao Chen, Abhishek Gupta,

and Pulkit Agrawal.

Reconciling reality through simulation: A real-to-sim-to-real

approach for robust manipulation.

In RSS, 2024.

[98]

Jacob Varley, Chad DeChant, Adam Richardson, Joaquín Ruales, and Peter

Allen.

Shape completion enabled robotic grasping.

In IROS, 2017.

[99]

Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu,

Linxi Fan, and Anima Anandkumar.

Voyager: An open-ended embodied agent with large language models.

Transactions on Machine Learning Research, 2024.

[100]

Jiaming Wang.

WorldSketch: Sketching world models for zero-shot mobile

manipulation.

arXiv preprint arXiv:2611.00513, 2026.

[101]

Qi Wang, Tianyi Wang, Chengyang Li, Shikun Ban, Yurun Chen, Yizhong Ge, Jason

Qin, Chengtai Li, and Wentao Zhu.

Towards the harness of embodied agents.

arXiv preprint arXiv:2608.11246, 2026.

[102]

Qingyan Wei, Guangzhao Li, Xiaobing Tu, Yinggui Wang, Xiantao Zhang, Jinkui

Ren, Xiaohong Liu, and Linfeng Zhang.

STEP-OPD: Rethinking output targets and internal dynamics in

on-policy distillation for diffusion models.

arXiv preprint arXiv:2608.04887, 2026.

[103]

Guangyang Wu, Xiaohong Liu, Kunming Luo, Xi Liu, Qingqing Zheng, Shuaicheng

Liu, Xinyang Jiang, Guangtao Zhai, and Wenyi Wang.

AccFlow: Backward accumulation for long-range optical flow.

In Proceedings of the IEEE/CVF International Conference on

Computer Vision, pages 12085–12094, 2023a.

[104]

Guangyang Wu, Weijie Wu, Xiaohong Liu, Kele Xu, Tianjiao Wan, and Wenyi Wang.

Cheap-fake detection with LLM using prompt engineering.

In IEEE International Conference on Multimedia and Expo

Workshops, 2023b.

[105]

Guangyang Wu, Xiaohong Liu, Jun Jia, Xuehao Cui, and Guangtao Zhai.

Text2QR: Harmonizing aesthetic customization and scanning

robustness for text-guided QR code generation.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, pages 8456–8465, 2024a.

[106]

Guangyang Wu, Xin Tao, Changlin Li, Wenyi Wang, Xiaohong Liu, and Qingqing

Zheng.

Perception-oriented video frame interpolation via asymmetric

blending.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, pages 2753–2762, 2024b.

[107]

Guangyang Wu, Huayu Zheng, Siqi Luo, Guangtao Zhai, and Xiaohong Liu.

AnimateQR: Bridging aesthetics and functionality in dynamic QR

code generation.

In Advances in Neural Information Processing Systems, pages

3472–3490, 2025.

[108]

Guangyang Wu, Youran Ding, Xinyu Che, Benyuan Sun, Yi Yang, and Xiaohong Liu.

Matching every pair to track every point: PairFormer for all-pairs

tracking and video trajectory fields.

In Proceedings of the IEEE/CVF Conference on Computer Vision

and Pattern Recognition, pages 35187–35196, 2026a.

[109]

Guangyang Wu, Dingyi Zhao, Xiaohong Liu, Xiufeng Song, Qi Li, Qiuhong Shen,

Guangzhao Li, Yueming Lyu, Guangtao Zhai, and Xinchao Wang.

M-WAM: Motion-centric world action model.

arXiv preprint arXiv:2611.37674, 2026b.

[110]

Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng

Cao, Toh Jing Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu,

Yiheng Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao

Yu.

OSWorld: Benchmarking multimodal agents for open-ended tasks in

real computer environments.

In NeurIPS Datasets and Benchmarks Track, 2024.

[111]

Bingxin Xu, Yuzhang Shang, Zhen Dong, and Emilio Ferrara.

Coding agents with harness for safe robot control.

arXiv preprint arXiv:2609.20822, 2026a.

[112]

Wenjiang Xu, Mingkang Zhang, Cindy Wang, Rui Fang, Lusong Li, Jing Xu, Jiayuan

Gu, Zecui Zeng, and Rui Chen.

Embodied tree of thoughts: Deliberate manipulation planning with

embodied world model.

IEEE Robotics and Automation Letters, 11(9):10807–10814, 2026b.

[113]

John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao,

Karthik Narasimhan, and Ofir Press.

SWE-agent: Agent-computer interfaces enable automated software

engineering.

In NeurIPS, 2024a.

[114]

Sherry Yang, Yilun Du, Kamyar Ghasemipour, Jonathan Tompson, Leslie Kaelbling,

Dale Schuurmans, and Pieter Abbeel.

Learning interactive real-world simulators.

In ICLR, 2024b.

[115]

Seonghyeon Ye, Yunhao Ge, Kaiyuan Zheng, Shenyuan Gao, Sihyun Yu, George

Kurian, Suneel Indupuru, You Liang Tan, Chuning Zhu, Jiannan Xiang, Ayaan

Malik, Kyungmin Lee, William Liang, Nadun Ranawaka, Jiasheng Gu, Yinzhen Xu,

Guanzhi Wang, Fengyuan Hu, Avnish Narayan, Johan Bjorck, Jing Wang, Gwanghyun

Kim, Dantong Niu, Ruijie Zheng, Yuqi Xie, Jimmy Wu, Qi Wang, Ryan Julian,

Danfei Xu, Yilun Du, Yevgen Chebotar, Scott Reed, Jan Kautz, Yuke Zhu, Linxi

Fan, and Joel Jang.

World action models are zero-shot policies.

arXiv preprint arXiv:2602.15922, 2026.

[116]

Jiarui Yuan, Yuxin Zuo, Xiaoyu Huang, Wenbo Zhang, Kwanyoung Park, Junlin Yang,

et al.

Democratizing robot-use agents: A unified harness with open models.

arXiv preprint arXiv:2611.01560, 2026.

[117]

Wentao Yuan, Tejas Khot, David Held, Christoph Mertz, and Martial Hebert.

PCN: Point completion network.

In 3DV, 2018.

[118]

Wentao Yuan, Adithyavairavan Murali, Arsalan Mousavian, and Dieter Fox.

M2T2: Multi-task masked transformer for object-centric pick and

place.

In CoRL, 2023.

[119]

Huayu Zheng, Guangzhao Li, Baixuan Zhao, Siqi Luo, Hantao Jiang, Guangtao Zhai,

and Xiaohong Liu.

A^{2} -Edit: Precise reference-guided image editing of arbitrary

objects and ambiguous masks, 2026.

ECCV 2026.

[120]

Pengfei Zhou, Shengcong Chen, Di Chen, Jiaxu Wang, Rongjun Jin, Bingwen Zhu,

Yike Pan, Songen Gu, Kuanning Wang, Shufeng Nan, Xingyu Qiu, Chenhao Qiu, Pu

Yang, Yunuo Cai, Jianxiong Gao, Yifan Li, Yanwei Fu, Xiangyu Yue, Zhi Chen,

and Jianlan Luo.

\tau_{0} -WM: A unified video-action world model for robotic

manipulation.

arXiv preprint arXiv:2606.01027, 2026.

[121]

Xueyang Zhou, Yangming Xu, Guiyao Tie, Yongchao Chen, Guowen Zhang, Duanfeng

Chu, Pan Zhou, and Lichao Sun.

LIBERO-PRO: Towards robust and fair evaluation of

vision-language-action models beyond memorization.

arXiv preprint arXiv:2510.03827, 2025.

### S20 · Appendix

[原文定位](https://arxiv.org/html/2612.38306v1#Ax1)

This appendix has six parts: system details (Appendix A), scene memory (Appendix B), statistics of rehearsal (Appendix C), additional baselines (Appendix D), ablations (Appendix E), and evaluation details (Appendix F).

### S21 · Appendix A System Details

[原文定位](https://arxiv.org/html/2612.38306v1#A1)

This section gives what Sec. 3 leaves out: the calls an agent can make, how \mathcal{W} is built, its parameters, how a step is judged, the solvers behind the queries, the report, and the manual.

### S22 · A.1 Interfaces

[原文定位](https://arxiv.org/html/2612.38306v1#A1.SS1)

A program is plain Python that runs inside the harness. It reaches the robot through the three interfaces of Sec. 3.1, and Tab. 4 lists their calls. Programs do not hard-code poses. They ask model for them when they run. Figure 2 writes these calls in short form: model.grasp and model.place are the grasp and the placement query, and look(book) is a look at the named entity. The programs of Fig. 4 are as the agent wrote them. There the grasp query is geo.grasps, and the placement queries are plan_align, plan_hover, plan_place, and plan_return.

Table 4: The three interfaces. T is a pose of the tool centre point.

Call

What it does

arms

move(T)

Free move to T ; the harness chooses the path

move(T, linear=True)

Straight line to T

touch=name

Declares the entity this move is meant to contact; it is left out of the clearance check

guard=True

Stops at the first resistance; for space no camera has seen

close(), open()

Close or open the gripper; each counts as a touch

lift(), back_off()

Straight up after a grasp; straight away after a release

model

entity state

Points, centre, size, and \sigma of an entity

entity features

Box, cylinder, open container and its free spots, handle, plane, rod, hole

grasps(e)

Reachable grasps of entity e , best first, each with an approach pose and a grasp pose

plan_*(e, t)

Placement of the held entity e at target t : an approach pose and a final pose that bring a feature of e onto a feature of t

look

look(camera)

Captures from the chosen camera and fuses the frame into \mathcal{W}

inspect(e, arm)

A free arm aims its wrist camera at entity e and captures

### S23 · A.2 Building the world model

[原文定位](https://arxiv.org/html/2612.38306v1#A1.SS2)

\mathcal{W} is built from the RGB-D frames of the robot’s cameras. Each look updates it in six steps.

1.

Back-projection. Depth pixels become world points through the camera’s intrinsics and pose. Points on the robot itself are dropped, and points on a held object are tracked with the hand.

2.

Carving. An old point that lies between the camera and the surface it now sees marks space that has become empty. It is removed.

3.

Fusion. New points are merged with the old ones, and each point keeps the closest range from which it was seen. The closest range over an entity is the z_{i} of Eq. 2.

4.

Segmentation. The supporting surface is removed, and the remaining points are clustered by distance. Each cluster is an entity. Distance can split one object into several clusters, so SAM 2 [87] is prompted on the image with each pair of neighbouring clusters. If one mask covers both, they are joined.

5.

Identity. Each cluster inherits the number, name, and features of the entity it overlaps most in the previous model. A cluster without a match is a new entity. An entity without a cluster is marked missing.

6.

Features. An entity the agent names is fitted with parametric features. Every later look refits them.

The points of \mathcal{W} are observed points. Where no camera has seen, the shape of an entity is inferred: a fitted feature extends it, or the agent guesses from common sense. A guarded move tests the guess (Sec. 3.4).

### S24 · A.3 Uncertainty and parameters

[原文定位](https://arxiv.org/html/2612.38306v1#A1.SS3)

Table 5 gives the values behind Eqs. 1, 2 and 3. \beta_{0} and \beta_{1} come from the data sheet of the depth camera on each platform. The other values are set empirically and are the same in all experiments.

Table 5: Parameters of the margin and the uncertainty.

Symbol

Meaning

Value

k

Confidence factor

2

\beta_{0} , \beta_{1}

Depth error of the camera

data sheet

\sigma_{r}

Arm kinematics and calibration error

0.1 mm

\sigma^{\mathrm{touch}} , grasp

Added when a gripper closes

4 mm

\sigma^{\mathrm{touch}} , release

Added when a gripper opens

3 mm

Contacts and looks change \sigma^{\mathrm{touch}} by two rules.

•

A close or an open first applies the expected outcome to the object, then adds the touch term of Tab. 5.

•

A look at the object re-registers it with ICP [5] and sets \sigma^{\mathrm{touch}} to the registration residual. For a held object, registration starts from several rotations about the closing axis of the gripper, because a pinched object pivots there.

### S25 · A.4 Judging a step

[原文定位](https://arxiv.org/html/2612.38306v1#A1.SS4)

A program is first rehearsed in \mathcal{W} . \mathcal{W} is then restored to its state before the rehearsal, and the robot executes the steps that the rehearsal approves.

Clearance.

Along the path of a step, we take the distance from the moving arm, and from any object in its hand, to every entity. The clearance h_{j} is the smallest distance to entity j on the path.

Intended contacts.

An entity that the step declares with touch is left out of the check. Every other entity is still judged. The pose of the contact comes from a query on the geometry of the declared entity, so a tight contact is preceded by a close look at it (Fig. 4).

Verdict.

The step is feasible if every h_{j} exceeds its margin \rho_{j} (Eq. 1), infeasible if some h_{j} is negative, and undecided otherwise.

Execution.

The robot runs the steps before the first one that is not feasible. Steps after a look are only forecasts during rehearsal. Once the robot has taken that look, each of them is planned and judged again against \mathcal{W} as it then stands.

### S26 · A.5 Solvers

[原文定位](https://arxiv.org/html/2612.38306v1#A1.SS5)

The geometric queries of model are answered by solvers, so the agent does not compute poses itself.

Grasps.

Grasps come from a parallel-jaw pinch test on the points of an entity. At sampled anchor points the test tries 25 approach directions: one straight down, twelve horizontal, and twelve tilted. A candidate survives if something graspable lies between the open fingers and the fingers themselves lie in free space. Candidates whose fingers stay in space a camera has seen empty come first. A grasp that reaches into unseen space is approached with a guarded move (Sec. 3.4).

Kinematics and paths.

Inverse kinematics and free moves use cuRobo [93], batched on the GPU. A linear move interpolates in Cartesian space.

Choosing a path.

When several paths reach the target, they are ranked by verdict: feasible before undecided, undecided before infeasible. The verdict of the step is that of the best path.

Placement.

A placement query searches over the arm, the grasp, and the spin about the target axis. It returns an approach pose and a final pose, and the last segment is a straight line along the target axis.

### S27 · A.6 The report

[原文定位](https://arxiv.org/html/2612.38306v1#A1.SS6)

Every run returns two blocks of text: the rehearsal, and how far the robot got. Below is the format, for the program of Fig. 2, which places a book in a rack, with the values of Tab. 5. Both objects have been seen by the head camera only, with \sigma{=}3.3 mm. With an empty hand the margin to the rack is 6.8 mm. The grasp raises the book to \sigma{=}7.3 mm, and the look that follows brings it to 1.2 mm. The margin of the insertion is then 9.2 mm against 6.0 mm of clearance, so the step is undecided. Equation 3 gives the precision the rack must reach, 1.7 mm.

REHEARSAL steps=5 certified=2

0 move grasp FEASIBLE touch book; rack 31.0/6.8

1 close FEASIBLE grasped book, sigma 7.3

2 look book (the steps below are forecasts)

3 move place UNDECIDED rack 6.0/21.4

4 open

REAL ran_steps=3 (program has 5)

2 look book book sigma 1.2

3 move place UNDECIDED rack 6.0/9.2

QUERY rack: clearance 6.0 < margin 9.2 mm;

sigma now 3.3 mm, needs <= 1.7 mm

•

Each step has one line: the operation, the verdict, and the tightest clearances with their margins, in millimetres.

•

Steps after a look are forecasts in the REHEARSAL block. The REAL block judges them again once the robot has taken the look.

•

An undecided step carries a QUERY. It names the entity, the shortfall, and the precision the entity must reach (Eq. 3).

•

An infeasible step carries a REASON that names the entity it collides with.

•

The REAL block says how many steps the robot ran and why the program stopped.

### S28 · A.7 The manual

[原文定位](https://arxiv.org/html/2612.38306v1#A1.SS7)

One manual serves all tasks and benchmarks. It has four parts.

1.

The rule. A touch adds uncertainty, a look removes it, and the robot runs a program only as far as its steps are feasible. The manual states what each verdict means and what to do about it.

2.

Commands. Query the robot and its cameras, look, name an entity and fit its features, rehearse a program, rehearse and then execute it, and view \mathcal{W} from the top and the front.

3.

Names in a program. The three interfaces of Tab. 4, with the conventions for frames and poses.

4.

How to work. Look, then name. Let the solvers search instead of guessing poses. Write the task as one program. \mathcal{W} can expect the outcome of a contact but cannot certify it, so a look follows each grasp or release that a later step depends on. Look where the model does not know. After a stop, continue from the state the robot is in.

### S29 · Appendix B Scene Memory

[原文定位](https://arxiv.org/html/2612.38306v1#A2)

Memory belongs to the scene, not to a task (Sec. 3.5). As long as the robot works in one scene, it keeps one \mathcal{W} and adds to it. The work may be one long task or many tasks in a row. Either way, each stage starts from the model the last one left. Three things carry over.

•

Identity. Once an entity is named, its number and name stay. Later programs refer to it by the same name.

•

Precision. An entity keeps the closest range from which it was seen. Once looked at closely, it keeps its small \sigma until it is touched.

•

Features. Fitted features stay with the entity and are refitted after every look.

When the next task begins, or the next stage of a long one, one head-camera frame checks \mathcal{W} . Each cluster of the new frame is compared with the entities of \mathcal{W} , with the four outcomes of Tab. 6. Only what has changed needs a new look, so the cost of the work follows the changes in the scene, not its size.

Table 6: Checking \mathcal{W} against one head-camera frame.

Outcome

Evidence

Action

Agrees

The cluster coincides with an entity

Kept; no look needed

Moved

The cluster overlaps an entity only in part; or a named entity is gone from its place and an unmatched cluster matches its geometry

Name kept, pose updated, features refitted

New

No entity matches the cluster

Added to \mathcal{W}

Missing

A named entity has no cluster

Marked missing and reported to the agent

### S30 · Appendix C Rehearsal in Numbers

[原文定位](https://arxiv.org/html/2612.38306v1#A3)

We count what rehearsal does over the 500 RoboTwin 2.0 episodes of WorldRUA with Opus 5.5 (Tab. 2). Table 7 gives the totals.

Table 7: Rehearsal over the 500 RoboTwin 2.0 episodes of WorldRUA with Opus 5.5. A wrist look is a look for which an arm moves its wrist camera.

Count

Share

Programs

3,892

feasible throughout

2,124

54.6%

infeasible

833

21.4%

undecided

188

4.8%

stopped in rehearsal

747

19.2%

Rehearsed steps

26,000

feasible

24,774

95.3%

infeasible

903

3.5%

undecided

323

1.2%

Looks

4,672

wrist looks

844

18.1%

Program outcomes during rehearsal.

An episode takes 7.8 programs on average. Of 3,892 programs, 833 were judged infeasible, 188 were undecided, and 747 stopped during rehearsal. Of the 2,854 programs submitted for execution, 731 did not move the robot at all.

Faults are local.

95.3% of the rehearsed steps are feasible. The 1,021 programs judged infeasible or undecided hold 1,226 such steps, 1.2 each, and the report names them.

A coarse model is usually enough.

Only 323 of 26,000 steps are undecided, and they occur in 177 of the 500 episodes. For every other step, the uncertainty left in \mathcal{W} cannot change the verdict, which is what plan sufficiency asks for (Sec. 3.3).

Few looks move an arm.

An episode takes 9.3 looks. They come where \mathcal{W} cannot certify what follows: after a contact, whose outcome \mathcal{W} can only expect, and before a step whose geometry is in doubt. Most are frames from a camera where it stands. For 1.7 looks per episode an arm moves its wrist camera, and 140 episodes need no such look at all.

### S31 · Appendix D Additional Baselines

[原文定位](https://arxiv.org/html/2612.38306v1#A4)

Tables 2 and 1 compare WorldRUA with robot-use agents under the models of Sec. 4.1. Here we add two sets of baselines on both benchmarks, under the same protocol. The first is OpenRUA [17] with the two agent models of WorldRUA, Opus 5.5 and DeepSeek, in place of its official Opus 5. DeepSeek, here and in the main text, is DeepSeek v4.1-Flash. The second is three zero-shot systems of other kinds, all with Opus 5.5. CaP-X [26] writes robot programs over hand-built perception and control interfaces. VoxPoser [39] has a language model compose 3D value maps and plans motions over them. TiPToP [90] reconstructs the objects once, plans with a task and motion planner, and executes the plan open loop.

Setup.

All baselines follow the protocol of Sec. 4.1. They run the tasks, seeds, and instructions of Tabs. 2 and 1, with one rollout per episode, 30 minutes on RoboTwin 2.0 and 40 on LIBERO-PRO. The benchmark’s own check decides success. A failed policy, a missing plan, and a reached limit all count as failures, and Time averages over all episodes. Each system receives the task instruction, the RGB-D frames, the camera calibration, and the robot’s own state. The object states of the simulator stay with the environment. OpenRUA runs from its official code with the agent model replaced. The other three keep their original pipelines and use Opus 5.5, in the configuration of WorldRUA, as their language model. VoxPoser and TiPToP reach it through Claude Code, and CaP-X through the Messages API.

•

CaP-X keeps its multi-turn executor with the upstream limit of ten turns, Contact-GraspNet [94] for grasps, its box fitting, and PyRoki [54] for kinematics. Opus 5.5 locates the objects, SAM 2 segments them, and their point clouds come from RGB-D. The generated code can query observations, the end-effector pose, object point clouds, and grasp candidates, and it calls goto_pose and the gripper. On LIBERO-PRO it drives the 7-joint Franka Panda. On RoboTwin 2.0 it drives the two 6-joint arms of the Agilex-Aloha and picks the active one with select_arm, while the other arm holds its pose and its grasp.

•

VoxPoser keeps its hierarchy of language model programs, its voxel value maps, its path planner, and its controller. Opus 5.5 and SAM 2 locate and segment the objects, and the point clouds and normals from RGB-D feed its object queries. End-effector waypoints and gripper commands go to the Panda on LIBERO-PRO, with PyRoki for pose moves, and to the Aloha on RoboTwin 2.0, where the programs choose the arm with select_arm.

•

TiPToP keeps SAM 2, M2T2 [118] for grasps, its scene reconstruction, and cuTAMP [89] for planning. Opus 5.5 locates the objects and writes the task predicates. Planning has 60 seconds, 256 particles, and 500 optimization steps per plan skeleton. The input is the head RGB-D frame with the calibration and the kinematics of the robot. On LIBERO-PRO it executes joint trajectories and gripper actions on the Panda. On RoboTwin 2.0 Opus 5.5 chooses one arm per episode, and TiPToP plans and executes for that arm.

Table 8: Additional baselines on RoboTwin 2.0. Success rate (%) and mean time per episode. ORA and WorldRUA are repeated from Tab. 2.

Method

Agent model

Clean \uparrow

Random \uparrow

Avg \uparrow

Time

(min) \downarrow

TiPToP

Opus 5.5

10.4

8.8

9.6

0.9

VoxPoser

Opus 5.5

19.6

15.6

17.6

3.1

CaP-X

Opus 5.5

39.6

33.6

36.6

4.5

OpenRUA

DeepSeek

36.0

30.0

33.0

24.3

Opus 5.5

82.4

65.6

74.0

20.0

ORA

Opus 5.5

88.8

81.2

85.0

12.7

DeepSeek

80.4

73.6

77.0

9.5

WorldRUA

Opus 5.5

96.4

84.8

90.6

8.0

Table 9: Additional baselines on LIBERO-PRO (LIBERO-10). Success rate (%) and mean time, environment steps, and model calls per episode. WorldRUA is repeated from Tabs. 1 and 3.

Method

Agent model

SR \uparrow

Time

(min) \downarrow

Env.

steps \downarrow

Model

calls \downarrow

TiPToP

Opus 5.5

0.0

1.4

831

1.0

VoxPoser

Opus 5.5

3.4

5.5

2,871

42.7

CaP-X

Opus 5.5

16.6

12.3

5,586

52.9

OpenRUA

DeepSeek

46.6

35.5

5,061

111.6

Opus 5.5

63.6

31.1

4,452

106.5

DeepSeek

71.4

12.9

1,061

54.9

WorldRUA

Opus 5.5

82.0

9.8

966

25.8

OpenRUA with the same models.

With Opus 5.5, OpenRUA succeeds in 74.0% of RoboTwin 2.0 episodes and 63.6% of LIBERO-PRO episodes, a little above the 71.4% and 60.4% of its official Opus 5 and against 90.6% and 82.0% for WorldRUA (Tabs. 8 and 9). With DeepSeek it falls to 33.0% and 46.6%, against 77.0% and 71.4%. On RoboTwin 2.0 the gap to WorldRUA widens with the weaker model, from 16.6 to 44.0 points. On LIBERO-PRO OpenRUA stays 18.4 and 24.8 points behind.

Other zero-shot systems.

With Opus 5.5, all three systems have lower success rates than OpenRUA and WorldRUA on both benchmarks. CaP-X succeeds in 36.6% of RoboTwin 2.0 episodes, VoxPoser in 17.6%, and TiPToP in 9.6%. On LIBERO-PRO they succeed in 16.6%, 3.4%, and 0.0%. Their episodes are short, and most end in failure.

A model built once is not enough.

TiPToP also plans in a model of the scene. It builds that model once and executes open loop, so nothing the robot sees or touches afterwards reaches the plan. It is the fastest system in both tables and succeeds least. WorldRUA keeps its model synchronized with the scene and checks every step against it (Sec. 3.2).

### S32 · Appendix E Ablations

[原文定位](https://arxiv.org/html/2612.38306v1#A5)

We remove parts of WorldRUA on LIBERO-PRO (LIBERO-10) with both agent models, under the protocol of Sec. 4.1. Scene memory is ablated on the real robot in Sec. 5.3.

•

Without active perception. \mathcal{W} and rehearsal stay. The agent cannot move a camera to look, and an undecided step runs on the current estimate.

•

Without the world model. There is no \mathcal{W} and no rehearsal. The agent controls the arm directly from the current RGB-D frame and the robot state.

Table 10: Ablations on LIBERO-PRO (LIBERO-10). Success rate (%) and mean environment steps per episode.

Opus 5.5

DeepSeek

Variant

SR \uparrow

Steps \downarrow

SR \uparrow

Steps \downarrow

WorldRUA

82.0

966

71.4

1,061

w/o active perception

80.4

858

69.4

915

w/o world model

78.6

1,692

65.2

2,495

The world model.

Without it, the robot does far more. An episode takes 2,495 environment steps instead of 1,061 with DeepSeek, and 1,692 instead of 966 with Opus 5.5 (Tab. 10). A wrong hypothesis is now found on the robot instead of in rehearsal (Sec. 5.2). With DeepSeek, the step count is close to the 2,533 of ORA with the same model (Fig. 3), an agent without a world model. Success is lower as well, 65.2% against 71.4% with DeepSeek and 78.6% against 82.0% with Opus 5.5.

The weaker model gains more.

With the world model, DeepSeek takes a tenth more steps than Opus 5.5. Without it, its steps more than double, while those of Opus 5.5 grow less. The world model absorbs the trial and error that the weaker model adds.

Active perception.

Without it, success is slightly lower, 80.4% against 82.0% with Opus 5.5 and 69.4% against 71.4% with DeepSeek. Undecided steps now run on the current estimate instead of waiting for a look. The robot also takes fewer steps, since no arm moves to look. The change is small next to that of removing the world model, as few steps are undecided in the first place (1.2% on RoboTwin 2.0, Tab. 7).

### S33 · F.1 Metrics

[原文定位](https://arxiv.org/html/2612.38306v1#A6.SS1)

All metrics are per episode and are averaged over all episodes, failed ones included (Sec. 4.1).

•

Success. The benchmark’s own check.

•

Time. Measured on the task clock, which does not count the overhead of the simulator. The limit of an episode is on the same clock, and an episode that reaches it counts as a failure.

•

Environment steps. The control steps the simulator executes for the robot. On LIBERO-PRO one step is 40 ms of simulated control. The count covers the whole episode, waiting and settling included, so it measures how much the robot does.

•

Model calls. The requests sent to the agent model.

### S34 · F.2 Real-robot experiments

[原文定位](https://arxiv.org/html/2612.38306v1#A6.SS2)

Platform.

The robot is a dual-arm ARX X5 (Sec. 4.1). A fixed RealSense D435 looks down on the workspace, and each wrist carries a RealSense D405. All three give RGB-D with 16-bit depth. The harness and the manual are the ones used in simulation.

Tasks.

Each task has four stages, and each stage is given as one instruction (Tab. 11).

Table 11: Real-robot tasks and their stages, as scored in Tab. 3.

Task

Stages

Pipetting

P1 first transfer from the beaker to the test tube; P2 refill at the beaker; P3 second transfer to the same tube; P4 return of the pipette

Egg placement

E1–E4 four eggs placed one after another

Block stacking

B1–B4 the pink, dark blue, light blue, and green pieces, each aligned with its peg and placed onto it

Scoring.

Each agent runs every task four times. A trial is complete when all four stages succeed with no human intervention. When a stage fails, we reset the scene and evaluate the later stages. Every stage is thus scored over all four trials, which gives 48 stage attempts per agent.

Scene memory.

The experiment of Sec. 5.3 is a checkout sequence of 20 tasks in one workspace (Tab. 12). The table holds six items, a scanner, and a paper bag. The first task stands the bag up and opens it. The next eighteen take the items one at a time, three tasks per item: pick it up, scan it, and put it into the bag. The last task closes the bag and moves it to the hand-over area. Each task moves one object, and the rest of the scene stays as the task before left it. The sequence runs under three regimes: no memory, the measured joint limits only, and full memory (Fig. 7). The measure is the time each task takes.

Table 12: The 20 tasks of the scene-memory experiment. Tasks 2–19 repeat three instructions for six items in this order: pen case, small bottle of drink, medicine box, hand cream, pack of tissues, snack.

Task

Instruction

What changes

1

Stand the paper bag up and open it

The bag: flat and closed, then upright and open

2–19

Pick up the [item] from the table

The item: table to hand

Move the [item] to the scanner and scan its code

The item: held at the scanner

Put the [item] into the paper bag

The item: scanner to bag

20

Close the paper bag and move it to the hand-over area

The bag and the six items in it: packing area to hand-over area
