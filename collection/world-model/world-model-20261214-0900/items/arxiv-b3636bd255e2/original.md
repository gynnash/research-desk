---
schema_version: 1
kind: original_snapshot
title: 'CoWISE: Jointly Training LLM Agents and World Models to Express and Use World
  Information'
source_id: paper-e2a29c9f-a7b9-4940-b463-86808fe4a64b
source: arXiv
authors:
- Zong, Qing
- Guo, Yue
- Tang, Zecong
- Gao, Yisen
- Liu, Jiayu
- Liu, Yuxuan
- Zhang, Zhanqiu
- Guo, Yiwen
- Song, Yangqiu
published_at: '2026-12-11'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.18226v1
captured_at: '2026-12-14T16:10:07.137230+00:00'
content_sha256: 2175537508e38e41e1e86c87efe9037df77fc5748aa399c0027913b1ed1311d8
coverage: full_text
research_coverage: full_text
---

# CoWISE: Jointly Training LLM Agents and World Models to Express and Use World Information

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.18226v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.18226v1)；响应 SHA-256：`7724005dadf7408b741293a419179beccddf9d42d9729c8387c1bae03d1953d8`；抓取时间：2026-12-14T16:09:29.876219+00:00。
- [text/html](https://arxiv.org/html/2612.18226v1)；响应 SHA-256：`8cb21a71ed2016444618c0e9e0e412c63c56a82c16cfacd070df90c061f6d3d5`；抓取时间：2026-12-14T16:09:44.112545+00:00。

## 抽取正文

### S1 · CoWISE: Jointly Training LLM Agents and World Models to Express and Use World Information

[原文定位](https://arxiv.org/html/2612.18226v1)

Qing Zong

Affiliation: Hong Kong University of Science and Technology

Email: qzong@cse.ust.hk

Yue Guo

Affiliation: LIGHTSPEED

Email: ireneyueguo@tencent.com

Zecong Tang

Affiliation: The University of Hong Kong

Yisen Gao

Affiliation: Hong Kong University of Science and Technology

Jiayu Liu

Affiliation: Hong Kong University of Science and Technology

Yuxuan Liu

Affiliation: Hong Kong University of Science and Technology

Zhanqiu Zhang

Affiliation: LIGHTSPEED

Yiwen Guo

Affiliation: Independent Researcher

Yangqiu Song

Affiliation: Hong Kong University of Science and Technology

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.18226v1#abstract1)

World models help large language model agents anticipate action outcomes, but are mostly trained to reproduce the real next observation.

When guiding agent decisions, however, such exact predictions waste world-model capacity on irrelevant details that can also bury what the agent needs.

We propose CoWISE, which learns the content and form of world-model predictions from the agent’s task outcome.

A cold start teaches the world model diverse text and code forms.

During joint training, the agent keeps or revises each action based on world-model predictions, so the task outcome selects those that help the agent succeed.

Unlike prior joint training, where the world model still reproduces the environment and gains only more training data from the improving agent, CoWISE lets it adapt what it expresses as the agent’s abilities change.

Since both roles share one backbone, the agent in turn internalizes the world model’s abilities: beyond anticipating action outcomes, it also learns to locate important world information in real observations.

With only 7B and 9B backbones, CoWISE outperforms all baselines and many frontier API-called models on four benchmarks.

Analyses confirm both effects: the agent performs well alone and under noisy observations, and the world model’s preferred forms vary across tasks but remain consistent across backbones, showing that task outcome indeed shapes them.

11

1

https://github.com/HKUST-KnowComp/CoWISE

††footnotetext: Corresponding authors.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.18226v1#S1)

Figure 1: An example step of a CoWISE rollout.

Large language model (LLM) agents increasingly rely on world models to anticipate action outcomes, for action planning (Chae et al., 2025; Liu et al., 2026e), agent training (Fang et al., 2025; Lu et al., 2026; Zuo et al., 2026), and harness optimization (Chen et al., 2026c; Gao et al., 2026).

Despite these uses, most world models are trained to predict the real next observation, so a better world model largely means a more faithful one.

However, when world-model predictions are used to guide agent decisions, matching the environment is costly for the world model and not necessarily helpful for the agent.

The world model spends capacity on details that are hard to predict or irrelevant to the task (LeCun, 2022), which can also bury the few pieces of information the agent needs (Lambert et al., 2020; Grimm et al., 2020).

Prior work has explored other ways to express world information.

WMA (Chae et al., 2025) finds that predicting state changes works better in web navigation, and VAGEN (Wang et al., 2025a) shows that different tasks favor different representations.

Yet these representations remain predefined.

We argue that the content and form of world-model predictions should instead be learned from the agent’s task outcome.

We therefore introduce CoWISE, which jointly trains the LLM agent and world model to express and use the World Information that matters for the task, and develops a Shared sEnse of it by training both roles in one backbone, so that they Cooperate and become “WISE” together.

Learning from the task outcome raises three questions.

First, how can the task outcome tell which world-model predictions are useful?

In CoWISE, the agent proposes an action, the world model predicts its outcome, and the agent keeps or revises the action (Figure 1).

Since this prediction affects the executed action, the task outcome rewards predictions that help the agent succeed and penalizes those that mislead it.

Existing methods also jointly train the world model with the evolving agent, using separate models (Fang et al., 2025; Liu et al., 2026e) or a shared backbone (Lu et al., 2026), but fix its objective to reproducing the real environment or a predefined form of it (Wang et al., 2025a).

The world model thus improves mainly from additional training data rather than from pressure imposed by the improving agent.

In CoWISE, it instead adapts what it expresses as the agent’s abilities change.

Second, in what forms can the world model express world information?

The task outcome can only reinforce forms the world model already produces, and a world model trained only to predict the real next observation offers a single form.

CoWISE therefore constructs cold-start data that describe real transitions in diverse forms, including full next states, state changes, structured facts, task-relevant summaries, and executable code that computes the next state.

The world model thus learns diverse expressions, and joint reinforcement learning lets the task outcome determine which forms it favors.

Finally, how can the agent benefit from what the world model learns?

Both roles must identify which world information matters, the world model to decide what to predict, and the agent to locate what it needs in each real observation.

Since CoWISE trains both roles in one backbone, the agent not only internalizes the ability to anticipate action outcomes (Lu et al., 2026), but also reuses the world model’s sense of which world information matters, helping it focus on what is important in real observations and stay robust to noise.

Our contributions are as follows: (1) We propose CoWISE, which learns diverse forms of world information in a cold start and lets the agent’s task outcome select among them during joint training. With only 7B and 9B backbones, it outperforms all baselines and many frontier API-called models on four benchmarks. (2) The agent performs well alone and stays robust to noisy observations, showing that it internalizes the abilities of the world model: beyond anticipating action outcomes, it also learns to identify which world information matters. (3) The forms favored by the world model vary across tasks but remain consistent across backbones, supporting our view that the content and form of world information should be learned from the task outcome rather than predefined.

### S4 · 2.1 World Modeling for LLM Agents

[原文定位](https://arxiv.org/html/2612.18226v1#S2.SS1)

World models help LLM agents anticipate the consequences of actions (Zhou et al., 2026),

supporting lookahead planning and action verification (Gu et al., 2025; Chae et al., 2025; Deng et al., 2025; Holt et al., 2025; Liu et al., 2026d; Li et al., 2026),

experience synthesis for agent training (Xiao et al., 2026; Zuo et al., 2026; Chen et al., 2026d),

and continually updated world knowledge (Zhang et al., 2026a; Kim and Hwang, 2025; Zong et al., 2026a).

Most are trained to match real next observations through supervision or reinforcement learning (Wu et al., 2025; Yu et al., 2026; Zuo et al., 2026).

Other work predicts alternative forms of world information, such as

abstract textual states (Chen et al., 2026d), state differences (Chae et al., 2025),

information the agent considers relevant (Cai et al., 2026),

and executable code (Tang et al., 2024; Lehrach et al., 2026; Bai et al., 2026).

Others optimize world-state predictions with task-guided preferences (Wang et al., 2025b) or task rewards (Wang et al., 2025a; Xu et al., 2026),

but the content and form of the target remain predefined.

CoWISE instead starts from diverse descriptions of real transitions

and lets task performance decide which information to express and in what form.

### S5 · 2.2 Agent–World Model Joint Training

[原文定位](https://arxiv.org/html/2612.18226v1#S2.SS2)

Existing work explores two forms of joint training for agents and world models (Zong et al., 2026b).

Some methods maintain separate models (Fang et al., 2025; Liu et al., 2026e),

while others train both roles within a shared backbone, allowing the agent to internalize the ability to predict action outcomes (Zhang et al., 2025; Zhang et al., 2026b; Chen et al., 2026a).

However, the world models are still supervised by real next states rather than by the agent’s task outcome (Yu et al., 2025; Lu et al., 2026; Wang et al., 2026b).

CoWISE instead rewards world-model predictions by this outcome,

so the two roles share one sense of what matters for the task.

Figure 2: Overview of CoWISE training. The cold start (left) teaches the agent to act and review and the world model to predict in diverse text and code forms. Joint RL (right) then updates both roles from the task outcome.

### S6 · Problem Setup.

[原文定位](https://arxiv.org/html/2612.18226v1#S3.SS0.SSS0.Px1)

We consider an LLM agent that completes a task x through multi-step interaction with an environment (Liu et al., 2026a; Liu et al., 2026b; Liu et al., 2026c; Wang et al., 2026a).

At step t , the agent receives an observation o_{t} and conditions on a context h_{t} consisting of the task and recent observations and actions.

It generates a textual action a_{t}\sim\pi_{\theta}(\cdot\mid h_{t}) , and the environment returns the next observation o_{t+1} .

Each episode yields a trajectory \tau and a binary outcome R(\tau)\in\{0,1\} indicating task success.

### S7 · Group Relative Policy Optimization.

[原文定位](https://arxiv.org/html/2612.18226v1#S3.SS0.SSS0.Px2)

For each task, GRPO (Shao et al., 2024) samples a group of N trajectories \{\tau_{i}\}_{i=1}^{N} and normalizes each outcome within the group:

A_{i}=\frac{R(\tau_{i})-\operatorname{mean}\big(\{R(\tau_{j})\}_{j=1}^{N}\big)}{\operatorname{std}\big(\{R(\tau_{j})\}_{j=1}^{N}\big)}.

(1)

All tokens generated in \tau_{i} share A_{i} and are optimized with a clipped surrogate objective regularized by the KL divergence from a reference policy.

### S8 · World Models for LLM Agents.

[原文定位](https://arxiv.org/html/2612.18226v1#S3.SS0.SSS0.Px3)

A world model predicts the expected outcome e_{t} of action a_{t} in context h_{t} , namely the next world state it leads to.

For LLM agents, it is typically instantiated either as a language model that generates the next observation, trained by likelihood (Lu et al., 2026; Liu et al., 2026d) or by rewards on similarity to the real observation (Yu et al., 2026), or as an executable program whose outputs are fitted to observed transitions (Tang et al., 2024; Lehrach et al., 2026; Bai et al., 2026).

In both cases, the prediction target is the real next observation.

In CoWISE, the world model keeps this predictive role, but e_{t} is not tied to a predefined content or form: it can be written directly as text or obtained by executing code, and both are shaped by the agent’s task outcome.

### S9 · 4 CoWISE

[原文定位](https://arxiv.org/html/2612.18226v1#S4)

CoWISE trains a single LLM \pi_{\theta} as both the agent and the world model, distinguished only by role prompts.

Figure 2 gives an overview of its training.

### S10 · 4.1 Rollout Procedure

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS1)

Each rollout step has three parts: the agent proposes a candidate action, the world model predicts its outcome, and the agent keeps or revises it.

### S11 · Candidate Action.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS1.SSS0.Px1)

At step t , the agent uses the default agent prompt, the same one used when it acts alone, to generate its reasoning and a candidate action a_{t}^{(0)}\sim\pi_{\theta}(\cdot\mid h_{t}) .

### S12 · World-Model Prediction.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS1.SSS0.Px2)

Given the task, the current observation o_{t} , and a candidate action a_{t}^{(k)} , the world model predicts the outcome e_{t}^{(k)} of the action.

It freely chooses the content and form of the prediction at every step, either writing it directly as text or obtaining it by executing code.

Text Prediction.

The world model directly describes the predicted next state.

Its prompt suggests five forms: (i) the full next state, (ii) the incremental changes caused by the action, (iii) structured facts about relevant objects, properties, and relations, (iv) task-relevant summaries of the facts and task progress indicated by the outcome, and (v) a combination of these forms or a new form created by the world model.

Code Prediction.

The next world state can also be predicted by code world models (Chen et al., 2026b; Bai et al., 2026).

To support code predictions, the world model is given a workspace w_{t} consisting of a Python program and a JSON belief that carries information across steps.

The workspace remains in the input at every step, so that the world model can freely choose between code and text.

Initially, the program contains only empty function interfaces, such as those for updating the belief and predicting the next state (Appendix A), and the belief is null.

The world model may replace the program at any step.

By default, an executor runs the program to update the belief with o_{t} .

If the world model chooses to predict by code, the program further computes the next state of the candidate action, yielding a textual prediction e_{t}^{(k)} .

The world model generates a response

y_{t}^{(k)}\sim\pi_{\theta}\big(\cdot\mid x,o_{t},w_{t},a_{t}^{(k)}\big),

(2)

and the prediction e_{t}^{(k)} is either the text in y_{t}^{(k)} or the output of the executor running the program.

### S13 · Keep-or-Revise Decision.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS1.SSS0.Px3)

The agent then reviews the candidate action a_{t}^{(k)} with its predicted outcome e_{t}^{(k)} :

\big(d_{t}^{(k)},a_{t}^{(k+1)}\big)\sim\pi_{\theta}\big(\cdot\mid h_{t},a_{t}^{(k)},e_{t}^{(k)}\big),

(3)

where d_{t}^{(k)}\in\{\text{KEEP},\text{REVISE}\} is its decision and a_{t}^{(k+1)} is the revised action when d_{t}^{(k)} is REVISE.

For a revised action, the world model again predicts its outcome, and the agent can revise at most K times per step.

Only the final action is executed in the environment, and the workspace from the world model’s prediction for this action is carried to the next step.

On HotpotQA, answer actions end the episode and are executed directly without prediction or review.

Since the agent decides which action to execute based on the world-model predictions, the task outcome reflects how useful these predictions are to the agent.

### S14 · 4.2 Cold-Start Initialization

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS2)

Since reinforcement learning only reinforces behaviors the model already produces, we first fine-tune the backbone so that the agent can act and review and the world model can predict in diverse yet faithful forms.

The data construction process and prompts are given in Appendix B.

### S15 · Agent Data.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS2.SSS0.Px1)

We build two types of data from expert trajectories as in COMAP (Liu et al., 2026e).

Expert Imitation.

The agent learns to output the expert reasoning and action at sampled steps.

Keep-or-Revise Decisions.

The backbone proposes a candidate action at a sampled step, and two branches are continued by the backbone, one from the candidate and one from the expert action.

If the candidate is invalid or rejected by the environment, or if the expert branch obtains a higher return, the label is REVISE with the expert action as the revision.

Otherwise, the label is KEEP.

In these examples, the outcome e_{t} is the real next world state that the candidate leads to in the environment.

### S16 · World-Model Data.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS2.SSS0.Px2)

World-model targets are built from the real transitions (o_{t},a_{t},o_{t+1}) on these trajectories and cover six categories: the five text forms (i)–(v) in Section 4.1, and code predictions.

Text Predictions.

We give a rewriting LLM, GPT-6 Luna (OpenAI, 2026a), the task, the expert action sequence, and the real observations before and after each action, and prompt it to rewrite the next state observation into the five forms.

Code Predictions.

To teach the world model to initialize, update, and directly use the program in its workspace, we prompt the rewriting LLM to construct three types of input-output pairs, which take (a) the initial scaffold and build a program from it, (b) an existing program with a relevant limitation and revise it, and (c) an existing program that suits the step and use it unchanged.

Each program is executed in a sandbox and reviewed against the real next state, and only those that run successfully with supported predictions are retained.

To let the world model freely choose between code and text at every step of a trajectory, whether its workspace is empty or not, we sample three equally sized groups of world-model data: (1) code predictions of the three types above, (2) text predictions with a non-empty workspace, and (3) text predictions from the initial empty workspace.

### S17 · Training Objective.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS2.SSS0.Px3)

The agent data and world-model data are mixed, and the backbone is fine-tuned on them with the negative log-likelihood of the target responses.

### S18 · 4.3 Joint Reinforcement Learning

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS3)

The cold start gives the world model diverse expressions of world information without specifying which one to use.

Joint reinforcement learning then lets the task outcome make this choice while updating both roles.

For each task, we sample N trajectories following Section 4.1.

Each generation of either role is a training sample, and each trajectory \tau_{i} receives the advantage A_{i} from Eq. (1).

### S19 · Task Credit.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS3.SSS0.Px1)

Agent generations, which propose or review actions, receive the trajectory advantage, and world-model generations receive a scaled advantage when the agent reviews their predictions:

\displaystyle\tilde{A}_{g}=\begin{cases}A_{i},&\text{agent generation},\\

\lambda A_{i},&\text{reviewed world-model generation},\end{cases}

(4)

where g is a generation in \tau_{i} and \lambda\in(0,1] scales the world-model credit.

Within a group, world-model predictions that help the agent keep good candidates or replace poor ones appear more often in successful trajectories and receive higher credit.

This credit alone encourages the world model to focus its predictions on what matters for the task, even without comparison to the real observation, and lets the task outcome select the content and form of its predictions.

As the agent improves, the world-model predictions useful to it also change, so the agent changes what the world model is trained for, not only the data it is trained on.

### S20 · Rollout Penalties.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS3.SSS0.Px2)

We further apply four penalties during rollouts, starting with the most severe.

(1) Invalid generation: a generation receives an advantage of -1 in place of its task credit if it is an agent output with an incorrect format or no usable action, or a world-model output with an incorrect format or a program that fails to run.

The other penalties subtract small values from the task credit.

(2) Environment rejection: if the environment rejects the action executed at a step, all generations of both roles at that step are penalized, since neither role prevented it.

(3) Unchanged revision: a REVISE that repeats the current candidate is penalized.

(4) Revision: an agent generation whose candidate is replaced by a REVISE is penalized.

The last two penalties encourage the agent to propose a correct action at the first attempt, internalizing the ability to anticipate action outcomes rather than relying on repeated revisions.

The final advantage of g is

\hat{A}_{g}=\begin{cases}-1,&\text{if }g\text{ is invalid},\\

\tilde{A}_{g}-p_{g},&\text{otherwise},\end{cases}

(5)

where p_{g}\geq 0 sums the last three penalties that apply to g , with values given in Appendix C.

### S21 · Joint Objective.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS3.SSS0.Px3)

Both roles are optimized with the GRPO objective in Section 3, using \hat{A}_{g} as the advantage of every token in generation g and the cold-start model as the KL reference.

To keep long trajectories, frequent revisions, or either role from dominating the update, the loss of each role is averaged over its tokens within each trajectory and then over the trajectories containing this role:

\mathcal{L}_{r}(\theta)=-\frac{1}{|\mathcal{T}_{r}|}\sum_{\tau\in\mathcal{T}_{r}}\frac{1}{|\mathcal{S}_{\tau,r}|}\sum_{(g,\ell)\in\mathcal{S}_{\tau,r}}f_{g,\ell}(\theta),

(6)

\displaystyle f_{g,\ell}(\theta)={}

\displaystyle\min\big(\rho_{g,\ell}\hat{A}_{g},\ \operatorname{clip}(\rho_{g,\ell},1\pm\epsilon)\,\hat{A}_{g}\big)

\displaystyle-\beta\,\mathrm{KL}_{g,\ell},

(7)

where \mathcal{T}_{r} is the set of trajectories containing role r , \mathcal{S}_{\tau,r} is the set of tokens generated by role r in \tau , \rho_{g,\ell} is the probability ratio of token \ell in generation g between the current policy and the policy that sampled the rollouts, \mathrm{KL}_{g,\ell} is its KL estimate, and the clipping range \epsilon and KL coefficient \beta are given in Appendix C.

The losses of the two roles are summed with equal weight, \mathcal{L}(\theta)=\mathcal{L}_{\text{agent}}(\theta)+\mathcal{L}_{\text{WM}}(\theta) , so both roles update \theta in one step.

### S22 · Shared Capabilities.

[原文定位](https://arxiv.org/html/2612.18226v1#S4.SS3.SSS0.Px4)

Sharing the backbone lets the agent not only internalize the ability to anticipate action outcomes, but also reuse what the world model learns about which world information matters for the task.

When choosing an action, the agent must locate this information in each real observation.

Because both roles update the same parameters, what the world model learns to express also shapes how the agent reads real observations.

### S23 · 5 Experiments

[原文定位](https://arxiv.org/html/2612.18226v1#S5)

Type

Method

ALFWorld (AW)

ScienceWorld (SW)

WebShop (WS)

HotpotQA (HP)

Avg.

Seen

Unseen

Overall

Seen

Unseen

Overall

Score

Success

EM

F1

API-Called Models

GPT-6 Sol

/

90.71

89.55

90.15

85.57

81.52

83.46

44.76

27.34

46.09

60.22

61.76

GPT-6 Luna

/

64.29

67.16

65.69

74.23

73.93

74.07

44.52

24.22

39.06

55.79

50.76

DeepSeek V4.1 Flash

/

68.57

76.87

72.63

84.02

80.09

81.98

53.40

27.34

47.66

62.85

57.40

DeepSeek V4 Pro

/

65.71

67.16

66.42

73.20

76.30

74.81

49.09

23.44

46.88

61.52

52.89

Backbone Model: Qwen2.5-7B-Instruct

Prompting

/

13.57

10.45

12.04

5.67

6.64

6.17

10.59

5.47

21.09

29.63

11.19

CoT

29.29

29.85

29.56

6.70

6.16

6.42

32.75

11.72

29.69

41.09

19.35

ReAct

27.14

33.58

30.29

11.86

8.53

10.12

30.11

13.28

37.50

47.03

22.80

Reflexion

44.29

42.54

43.43

19.07

12.32

15.56

43.19

18.75

40.63

48.16

29.59

Training

WKM

77.86

72.39

75.18

41.75

33.65

37.53

76.12

53.91

38.28

49.48

51.23

COMAP

91.43

84.33

87.96

42.27

41.23

41.73

83.00

61.72

43.75

54.66

58.79

GRPO

74.29

70.90

72.63

56.70

45.97

51.11

85.84

71.88

46.88

58.36

60.63

GiGPO

93.57

86.57

90.15

63.92

50.71

57.04

84.90

73.44

42.97

55.80

65.90

GRPO + PaW

76.43

80.60

78.47

59.79

48.34

53.83

87.81

76.56

46.88

57.73

63.94

GiGPO + PaW

89.29

87.31

88.32

62.37

54.03

58.02

85.96

75.00

39.06

53.02

65.10

CoWISE (Ours)

97.86

88.06

93.07

67.53

67.77

67.65

92.38

85.16

49.22

61.95

73.78

Backbone Model: Qwen3.5-9B

Prompting

/

22.86

21.64

22.26

27.84

23.70

25.68

42.48

15.63

35.16

48.41

24.68

CoT

39.29

35.82

37.59

36.08

21.80

28.64

46.18

17.19

37.50

49.65

30.23

Native Thinking

41.43

43.28

42.34

44.33

40.76

42.47

51.44

18.75

44.53

55.92

37.02

ReAct

45.00

39.55

42.34

19.59

16.59

18.02

45.50

28.91

38.28

47.76

31.89

Reflexion

59.29

52.24

55.84

37.63

28.91

33.09

55.26

35.94

51.56

60.71

44.11

Training

WKM

76.43

73.88

75.18

56.70

44.08

50.12

78.98

57.81

45.31

57.75

57.11

COMAP

85.71

83.58

84.67

58.25

54.50

56.30

84.65

67.19

46.09

58.44

63.56

GRPO

77.86

76.87

77.37

74.23

63.98

68.89

82.81

73.44

50.00

62.26

67.43

GiGPO

90.00

89.55

89.78

73.20

63.98

68.40

90.88

80.47

51.56

64.50

72.55

GRPO + PaW

77.14

79.85

78.47

70.10

68.72

69.38

86.26

75.00

48.44

63.18

67.82

GiGPO + PaW

88.57

85.07

86.86

75.77

72.04

73.83

93.06

83.59

47.66

62.53

72.99

CoWISE (Ours)

93.57

91.79

92.70

77.32

79.62

78.52

95.55

88.28

54.69

69.87

78.55

Table 1: Results on four benchmarks. AW and SW report success rates, WS reports task score and success rate, and HP reports exact match (EM) and F1, all in percent. and mark prompting and training-based methods. Avg. averages AW and SW overall success, WS success, and HP EM. The best result for each backbone is in bold.

### S24 · Benchmarks.

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS1.SSS0.Px1)

We evaluate CoWISE on four representative interactive-agent benchmarks: ALFWorld (AW) (Shridhar et al., 2021) for text-based household planning, ScienceWorld (SW) (Wang et al., 2022) for multi-step scientific reasoning, WebShop (WS) (Yao et al., 2022) for e-commerce navigation over long and noisy web pages, and HotpotQA (HP) (Yang et al., 2018) for retrieval-based multi-hop question answering. Descriptions and test set sizes are given in Appendix D.

### S25 · Models.

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS1.SSS0.Px2)

We evaluate GPT-6 Sol (OpenAI, 2026b), GPT-6 Luna (OpenAI, 2026a), DeepSeek V4.1 Flash (DeepSeek-AI, 2026a), and DeepSeek V4 Pro (DeepSeek-AI, 2026b) through API calls without parameter updates. For CoWISE and the trainable baselines, we use Qwen2.5-7B-Instruct (Qwen Team et al., 2025) and Qwen3.5-9B (Qwen Team, 2026) as backbones. Training and inference settings are given in Appendix C, and the training and inference costs in Appendix E.

### S26 · Baseline Methods.

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS1.SSS0.Px3)

Our prompting baselines include direct prompting, CoT (Wei et al., 2022), ReAct (Yao et al., 2023), and Reflexion (Shinn et al., 2023), with native thinking additionally evaluated for Qwen3.5-9B. Training-based baselines include GRPO (Shao et al., 2024) and GiGPO (Feng et al., 2025), as well as GRPO + PaW and GiGPO + PaW, which incorporate auxiliary world-model supervision (Lu et al., 2026). We also compare with world-model-based agent methods WKM (Qiao et al., 2024) and COMAP (Liu et al., 2026e). Details of these baselines are given in Appendix F.

### S27 · Inference.

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS1.SSS0.Px4)

By default, CoWISE uses the full interaction between the agent and the world model, with at most three revisions per step.

### S28 · 5.2 Main Results

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS2)

Table 1 compares CoWISE with all baselines on the four benchmarks.

(1) CoWISE consistently outperforms all baselines. It achieves the best results on all benchmarks with both backbones, raising the average over the strongest baseline by 7.9 and 5.6 points with Qwen2.5-7B-Instruct and Qwen3.5-9B, respectively. The gains are largest on ScienceWorld and WebShop, where ScienceWorld tasks require long interactions and WebShop pages are long and noisy, so much of each observation is irrelevant. This matches our motivation, since learning which world information matters helps most when the relevant information is hard to find.

(2) Adding a world model alone does not bring such gains. PaW trains the world model within the same backbone to predict the real next observation, and adding it to GRPO or GiGPO yields small and inconsistent gains. WKM and COMAP, which also use world models, even fall below GRPO on average. In contrast, CoWISE builds on the same group-relative advantage as GRPO but improves over it by a large margin with both backbones. This suggests that the benefit comes from letting the task outcome determine what the world model learns.

(3) With only 7B or 9B parameters, CoWISE outperforms many frontier API-called models. With both backbones, it surpasses all API-called models on ALFWorld, WebShop, and HotpotQA as well as on average, and trails only on ScienceWorld. It is the only method that beats all API-called models on ALFWorld with both backbones. This suggests that learning which world information matters lets even a small model act better than frontier models in interactive environments.

Figure 3: Success rates (%) of GRPO and CoWISE with clean and noisy observations. Agent-only lets the agent act alone, and Agent+WM uses world-model predictions with up to three revisions per step. \Delta is the drop under noise.

Benchmark

GRPO

CoWISE (Ours)

Agent-only

Agent+World Model

R1

R2

R3

Qwen2.5-7B-Instruct

ALFWorld

72.63

93.43

93.80

94.16

93.07

ScienceWorld

51.11

60.99

66.17

67.16

67.65

WebShop

71.88

85.16

83.59

85.16

85.16

HotpotQA

46.88

47.66

49.22

48.44

49.22

Qwen3.5-9B

ALFWorld

77.37

91.97

91.24

92.34

92.70

ScienceWorld

68.89

75.56

75.06

76.30

78.52

WebShop

73.44

82.81

85.94

87.50

88.28

HotpotQA

50.00

54.69

53.91

53.91

54.69

Table 2: Results (%) of CoWISE with and without world-model predictions at test time, compared with GRPO. R k allows up to k revisions per step. HotpotQA reports EM, and the others report overall success.

Figure 4: Validation (top) and training (bottom) success rates of GRPO and CoWISE on WebShop. Validation runs 128 tasks every 5 steps. Training success is over the 128 rollouts per step, with a 10-step moving average.

Figure 5: Forms of world-model predictions. The left bar shows the cold-start training data averaged over eight settings. Each panel shows all world-model predictions in successful trajectories after SFT and RL.

### S29 · Acting Without the World Model.

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS3.SSS0.Px1)

To verify that the gains of CoWISE do not come from test-time revisions, and to examine whether the agent internalizes the world model’s ability to anticipate action outcomes, we let the agent act alone, directly executing its action. We compare it with joint inference (Table 2). Acting alone retains most of CoWISE’s gains over GRPO, and in several settings even matches or exceeds joint inference. This shows that the agent has largely internalized this ability during joint training and can act well alone.

### S30 · Robustness to Observation Noise.

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS3.SSS0.Px2)

To examine whether the agent internalizes the world model’s understanding of which world information matters and uses it to locate task-relevant information in real observations, we add noise to the observations at test time and check whether the agent remains robust. The noise looks related to the task but is useless. On ALFWorld, we add descriptions of wall pictures showing the task object. On WebShop, we add similar products that exceed the price limit and cannot be clicked. All methods see identical noise, and in joint inference the world model also sees the noisy observations (Appendix G). As shown in Figure 3, the noise sharply reduces the success rate of GRPO, by nearly 29 points on WebShop, while the CoWISE agent alone is barely affected and joint inference also stays more robust. This suggests that the agent has learned from joint training which information matters, and ignores such noise.

### S31 · Training Dynamics.

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS3.SSS0.Px3)

To verify that the gains of CoWISE are stable throughout training rather than tied to a selected checkpoint, we track the validation and training success rates of GRPO and CoWISE on WebShop (Figure 4). With both backbones, CoWISE rises quickly and stays above GRPO throughout. Although CoWISE starts higher owing to the cold start, the gap persists after GRPO converges, with GRPO remaining about 10–15 points lower in validation success rate. The training success rate shows the same trend, confirming that CoWISE improves steadily.

### S32 · 5.4 What the World Model Learns

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS4)

To examine which content and form of world information the task outcome selects, we classify world-model predictions in successful trajectories after the cold start (SFT) and joint RL (Figure 5), with details in Appendix H.

After the cold start, the world model largely follows its diverse training mixture and uses code in several settings. Joint RL reshapes this distribution. Code predictions almost disappear in most settings, as programs often fail and get penalized whereas text rarely fails to parse. The world model thus settles on the forms favored by the task outcome rather than reproducing the cold-start mixture.

Among text predictions, the preferred forms vary across environments but agree across backbones. On ScienceWorld, where tasks involve changing object states, the world model mainly predicts the full next state and state changes. On WebShop, where the agent checks product attributes against the instruction, structured facts and task-relevant summaries take a larger share. On HotpotQA, the full next state dominates, as the retrieved passage itself carries the needed information. ALFWorld keeps a balanced mixture. Since both backbones arrive at similar choices in each environment, these preferences depend mainly on the environment, supporting our view that they should be learned from the task outcome rather than predefined.

Variant

ALFWorld

WebShop

Seen

Unseen

All

Score

Succ.

Full CoWISE

97.86

88.06

93.07

95.55

88.28

w/o Shared Backbone

95.00

84.33

89.78

92.84

82.81

w/o Diverse WM

95.00

85.07

90.15

91.17

78.91

w/o WM Task Reward

94.29

85.07

89.78

92.98

79.69

w/o Joint RL

83.57

73.13

78.47

70.69

44.53

Table 3: Ablation results (%) on ALFWorld (Qwen2.5-7B-Instruct) and WebShop (Qwen3.5-9B).

### S33 · 5.5 Ablation Study

[原文定位](https://arxiv.org/html/2612.18226v1#S5.SS5)

To verify the contribution of each design, we remove them one at a time on ALFWorld and WebShop, using joint inference with up to 3 revisions per step (Table 3). w/o Shared Backbone uses separate models for the two roles. w/o Diverse WM trains the world model to only predict the real next observation. w/o WM Task Reward removes the reward for world-model generations. w/o Joint RL evaluates the cold-start model.

Separate models perform worse on both benchmarks, showing that the agent benefits from sharing parameters with the world model, as observed in Section 5.3. Removing either the diverse forms or the world-model reward hurts performance, especially on WebShop. Without diverse forms, the world model can only reproduce the real observation, and without the reward, the task outcome no longer shapes its predictions. These results show that the gains require both a broad space of expressions and the task outcome to select among them, consistent with Sections 5.2 and 5.4. Removing joint RL causes the largest drop, since the cold start alone does not teach either role which world information matters.

### S34 · 6 Conclusion

[原文定位](https://arxiv.org/html/2612.18226v1#S6)

We presented CoWISE, which jointly trains an LLM agent and a world model in one backbone, teaching the world model diverse text and code forms in a cold start and letting the agent’s task outcome select among them.

Across four benchmarks, CoWISE outperforms all baselines and many frontier API-called models using only 7B and 9B backbones.

Analyses show that the agent internalizes the abilities of the world model, performing well alone and under noisy observations.

Across environments, the world model favors different forms, yet both backbones show similar preferences in each, suggesting that the task outcome indeed selects how world information is expressed.

### S35 · Limitations

[原文定位](https://arxiv.org/html/2612.18226v1#Sx1)

Our experiments only cover four text-based environments.

However, CoWISE does not depend on a particular form of world-model predictions, so future work can extend it to multimodal environments with visual observations.

We also only evaluate 7B and 9B backbones due to limited compute.

Since the gains are consistent across the two backbones and even the 7B model surpasses many frontier API-called models, we expect CoWISE to also benefit larger models, which we leave for future work.

Finally, since our backbones are relatively small, we use a stronger LLM, GPT-6 Luna, to rewrite real transitions into diverse forms to ensure the quality of the cold-start data.

The rewriting follows the forms specified in our prompts rather than relying on the diversity of GPT-6 Luna itself, and CoWISE also outperforms GPT-6 Luna after training.

When the backbone being trained is strong enough to perform such rewriting, it can generate these forms itself, removing this dependency.

### S36 · Ethics Statement

[原文定位](https://arxiv.org/html/2612.18226v1#Sx2)

All four benchmarks are publicly available and are used for research purposes only.

They contain no personal information, and our work involves no human subjects or annotators.

The cold-start data is built by rewriting transitions from these benchmarks with GPT-6 Luna and contains no private data.

All experiments run in simulated environments, so the agent never acts on real websites or services.

### S37 · References

[原文定位](https://arxiv.org/html/2612.18226v1#bib)

Bai et al. (2026)

J. Bai, Y. Guo, Y. Dong, J. Xiong, T. Zheng, Y. Li, T. Fang, Y. Li, Y. Gao, H. Huang, Z. Xie, H. T. Tsang, Z. Wang, L. Liu, J. Z. Pan, and Y. Song

PatchWorld: gradient-free optimization of executable world models for agent environments.

External Links: 2605.30880v4,

Link

Cited by: Appendix A,

§2.1,

§3,

§4.1.

Cai et al. (2026)

G. Cai, K. Yang, S. He, Y. Li, S. Yang, J. Lv, and L. Feng

Beyond next-observation prediction: agent-authored world modeling for sequential decision making.

In Proceedings of the 2026 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2026, Budapest, Hungary, October 24-29,

2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 13781–13800.

External Links: Link

Cited by: §2.1.

Chae et al. (2025)

H. Chae, N. Kim, K. T. Ong, M. Gwak, G. Song, J. Kim, S. Kim, D. Lee, and J. Yeo

Web agents with world models: learning and leveraging environment dynamics in web navigation.

In The Thirteenth International Conference on Learning Representations,

ICLR 2025, Singapore, April 24-28, 2025,

External Links: Link

Cited by: §1,

§1,

§2.1,

§2.1.

Chen et al. (2026a)

S. Chen, T. Zhu, Z. Wang, J. Zhang, K. Wang, R. Zhou, S. Gao, T. Xiao, Y. W. Teh, J. He, and M. Li

Why do LLM agents fail in exploring new environments? A world-modeling perspective.

In Findings of the Association for Computational Linguistics: EMNLP

2026, Budapest, Hungary, October 24-29, 2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 21612–21626.

External Links: Link

Cited by: §2.2.

Chen et al. (2026b)

Y. Chen, G. Lin, and C. Zhang

Code world model: coding agent as world brain.

CoRR abs/2608.25927.

External Links: Link,

Document,

2608.25927

Cited by: §4.1.

Chen et al. (2026c)

Y. Chen, Z. Tian, M. Dabas, C. Peris, R. Gupta, M. Jin, F. Kang, S. Zhang, N. Wang, and R. Jia

Belief-calibrated optimization: an explicit world model for agentic optimization.

CoRR abs/2609.01861.

External Links: Link,

Document,

2609.01861

Cited by: §1.

Chen et al. (2026d)

Z. Chen, Z. Zhao, K. Zhang, B. Liu, Q. Qi, Y. Wu, T. Kalluri, X. Cao, Y. Xiong, H. Tong, H. Yao, H. Li, J. Zhu, X. Li, D. Song, B. Li, J. Weston, and D. Huynh

Scaling agent learning via experience synthesis.

In The Fourteenth International Conference on Learning Representations,

ICLR 2026, Rio de Janeiro, Brazil, April 23-27, 2026, C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust (Eds.),

External Links: Link

Cited by: §2.1,

§2.1.

DeepSeek-AI (2026a)

DeepSeek-AI

DeepSeek-V4.1-Flash: pushing the limits of KV cache compression.

External Links: Link

Cited by: §5.1.

DeepSeek-AI (2026b)

DeepSeek-AI

DeepSeek-V4: towards highly efficient million-token context intelligence.

External Links: Link

Cited by: §5.1.

Deng et al. (2025)

M. Deng, J. Hou, Z. Hu, and E. Xing

General agentic planning through simulative reasoning with world models.

arXiv preprint arXiv:2507.23773.

Cited by: §2.1.

Fang et al. (2025)

T. Fang, H. Zhang, Z. Zhang, K. Ma, W. Yu, H. Mi, and D. Yu

WebEvolver: enhancing web agent self-improvement with co-evolving world model.

In Proceedings of the 2025 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2025, Suzhou, China, November 4-9, 2025, C. Christodoulopoulos, T. Chakraborty, C. Rose, and V. Peng (Eds.),

pp. 8959–8975.

External Links: Link,

Document

Cited by: §1,

§1,

§2.2.

Feng et al. (2025)

L. Feng, Z. Xue, T. Liu, and B. An

Group-in-group policy optimization for LLM agent training.

In Advances in Neural Information Processing Systems 38: Annual Conference

on Neural Information Processing Systems 2025, NeurIPS 2025, San Diego,

CA, USA, December 2-7, 2025 / Mexico City, Mexico, November 30 - December

5, 2025, D. Belgrave, C. Zhang, L. N. Montoya, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, N. Chen, I. V. M. Ruíz, and A. Loaiza-Bonilla (Eds.),

External Links: Link

Cited by: §B.1,

§B.2,

Appendix C,

Appendix F,

§5.1.

Gao et al. (2026)

Y. Gao, Y. Guo, Q. Zong, Y. Guo, and Y. Song

Safe, persistent, and evolving agent harness for understanding partially observable worlds.

CoRR abs/2610.11552.

External Links: Link,

Document,

2610.11552

Cited by: §1.

Grimm et al. (2020)

C. Grimm, A. Barreto, S. Singh, and D. Silver

The value equivalence principle for model-based reinforcement learning.

In Advances in Neural Information Processing Systems 33: Annual Conference

on Neural Information Processing Systems 2020, NeurIPS 2020, December

6-12, 2020, virtual, H. Larochelle, M. Ranzato, R. Hadsell, M. Balcan, and H. Lin (Eds.),

External Links: Link

Cited by: §1.

Gu et al. (2025)

Y. Gu, K. Zhang, Y. Ning, B. Zheng, B. Gou, T. Xue, C. Chang, S. Srivastava, Y. Xie, P. Qi, H. Sun, and Y. Su

Is your LLM secretly a world model of the internet? model-based planning for web agents.

Trans. Mach. Learn. Res. 2025.

External Links: Link

Cited by: §2.1.

Holt et al. (2025)

S. Holt, M. R. Luyten, T. Pouplin, and M. van der Schaar

Fact-augmented lookahead planning for llm agents.

arXiv preprint arXiv:2506.09171.

Cited by: §2.1.

Kim and Hwang (2025)

M. Kim and S. Hwang

CoEx - co-evolving world-model and exploration.

In Findings of the Association for Computational Linguistics: EMNLP

2025, Suzhou, China, November 4-9, 2025, C. Christodoulopoulos, T. Chakraborty, C. Rose, and V. Peng (Eds.),

pp. 21629–21651.

External Links: Link,

Document

Cited by: §2.1.

Lambert et al. (2020)

N. O. Lambert, B. Amos, O. Yadan, and R. Calandra

Objective mismatch in model-based reinforcement learning.

In Proceedings of the 2nd Annual Conference on Learning for Dynamics

and Control, L4DC 2020, Online Event, Berkeley, CA, USA, 11-12 June

2020, A. M. Bayen, A. Jadbabaie, G. J. Pappas, P. A. Parrilo, B. Recht, C. J. Tomlin, and M. N. Zeilinger (Eds.),

Proceedings of Machine Learning Research, Vol. 120, pp. 761–770.

External Links: Link

Cited by: §1.

LeCun (2022)

Y. LeCun

A path towards autonomous machine intelligence.

Note: OpenReview preprint

External Links: Link

Cited by: §1.

Lehrach et al. (2026)

W. Lehrach, D. Hennes, M. Lázaro-Gredilla, X. Lou, C. Wendelken, Z. Li, A. Dedieu, M. Lanctot, A. Iscen, J. Schultz, M. Chiam, I. Gemp, P. Zielinski, S. Singh, and K. Murphy

Code world models for general game playing.

In The Fourteenth International Conference on Learning Representations,

ICLR 2026, Rio de Janeiro, Brazil, April 23-27, 2026, C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust (Eds.),

External Links: Link

Cited by: §2.1,

§3.

Li et al. (2026)

Y. Li, H. Wang, J. Qiu, Z. Yin, D. Zhang, C. Qian, Z. Li, X. Ma, G. Chen, and H. Ji

From word to world: can large language models be implicit text-based world models?.

In Proceedings of the 64th Annual Meeting of the Association for Computational

Linguistics (Volume 1: Long Papers), ACL 2026, San Diego, California,

United States, July 2-7, 2026, M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

pp. 8084–8111.

External Links: Link,

Document

Cited by: §2.1.

Liu et al. (2026a)

J. Liu, Q. Lin, C. Qian, R. Wang, E. C. Acikgoz, X. Yang, Q. Zong, J. Liu, Z. Wang, X. Chen, H. Ji, and D. Hakkani-Tür

PlanBench-xl: evaluating long-horizon planning of LLM tool-use agents in large-scale tool ecosystems.

In Proceedings of the 2026 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2026, Budapest, Hungary, October 24-29,

2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 8804–8851.

External Links: Link

Cited by: §3.

Liu et al. (2026b)

J. Liu, C. Qian, Z. Su, Q. Zong, S. Huang, B. He, and Y. R. Fung

CostBench: evaluating multi-turn cost-optimal planning and adaptation in dynamic environments for LLM tool-use agents.

In Proceedings of the 64th Annual Meeting of the Association for Computational

Linguistics (Volume 1: Long Papers), ACL 2026, San Diego, California,

United States, July 2-7, 2026, M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

pp. 12826–12858.

External Links: Link,

Document

Cited by: §3.

Liu et al. (2026c)

J. Liu, C. Qian, Z. Wang, B. Li, J. Liu, Q. Zong, H. Wang, J. Kim, Y. Wang, B. He, X. Chen, Y. R. Fung, and H. Ji

AdaPlanBench: evaluating adaptive planning in large language model agents under world and user constraints.

arXiv preprint arXiv:2606.05622.

Cited by: §3.

Liu et al. (2026d)

Y. Liu, J. Wang, H. Wang, B. Guo, and W. Li

Imagine-then-plan: agent learning from adaptive lookahead with world models.

In Proceedings of the 2026 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2026, Budapest, Hungary, October 24-29,

2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 27427–27445.

External Links: Link

Cited by: §2.1,

§3.

Liu et al. (2026e)

Y. Liu, J. Wang, H. Wang, and W. Li

CoMAP: co-evolving world models and agent policies for LLM agents.

In Proceedings of the 2026 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2026, Budapest, Hungary, October 24-29,

2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 27461–27480.

External Links: Link

Cited by: §B.2,

Appendix C,

§E.1,

Appendix F,

§1,

§1,

§2.2,

§4.2,

§5.1.

Lu et al. (2026)

N. Lu, B. Lin, S. Liu, J. Wu, H. Lv, Y. Wei, L. Zhu, S. Qian, X. Wang, Y. Chen, Q. Wang, and K. Tang

Policy and world modeling co-training for language agents.

In Proceedings of the 2026 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2026, Budapest, Hungary, October 24-29,

2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 42962–42979.

External Links: Link

Cited by: Appendix F,

§1,

§1,

§1,

§2.2,

§3,

§5.1.

OpenAI (2026a)

OpenAI

GPT-6 Luna.

Note: OpenAI API documentationAccessed October 13, 2026

External Links: Link

Cited by: §4.2,

§5.1.

OpenAI (2026b)

OpenAI

GPT-6 Sol.

Note: OpenAI API documentationAccessed October 13, 2026

External Links: Link

Cited by: §5.1.

Qiao et al. (2024)

S. Qiao, R. Fang, N. Zhang, Y. Zhu, X. Chen, S. Deng, Y. Jiang, P. Xie, F. Huang, and H. Chen

Agent planning with world knowledge model.

In Advances in Neural Information Processing Systems 37: Annual Conference

on Neural Information Processing Systems 2024, NeurIPS 2024, Vancouver,

BC, Canada, December 10 - 15, 2024, A. Globersons, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. M. Tomczak, and C. Zhang (Eds.),

External Links: Link

Cited by: Appendix F,

§5.1.

Qwen Team et al. (2025)

Qwen Team, A. Yang, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Li, D. Liu, F. Huang, H. Wei, H. Lin, J. Yang, J. Tu, J. Zhang, J. Yang, J. Yang, J. Zhou, J. Lin, K. Dang, K. Lu, K. Bao, K. Yang, L. Yu, M. Li, M. Xue, P. Zhang, Q. Zhu, R. Men, R. Lin, T. Li, T. Tang, T. Xia, X. Ren, X. Ren, Y. Fan, Y. Su, Y. Zhang, Y. Wan, Y. Liu, Z. Cui, Z. Zhang, and Z. Qiu

Qwen2.5 technical report.

External Links: 2412.15115,

Link

Cited by: §5.1.

Qwen Team (2026)

Qwen Team

Qwen3.5: towards native multimodal agents.

External Links: Link

Cited by: Appendix F,

§5.1.

Shao et al. (2024)

Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, M. Zhang, Y. K. Li, Y. Wu, and D. Guo

DeepSeekMath: pushing the limits of mathematical reasoning in open language models.

CoRR abs/2402.03300.

External Links: Link,

Document,

2402.03300

Cited by: Appendix F,

§3,

§5.1.

Shinn et al. (2023)

N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao

Reflexion: language agents with verbal reinforcement learning.

In Advances in Neural Information Processing Systems 36: Annual Conference

on Neural Information Processing Systems 2023, NeurIPS 2023, New Orleans,

LA, USA, December 10 - 16, 2023, A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine (Eds.),

External Links: Link

Cited by: Appendix F,

§5.1.

Shridhar et al. (2021)

M. Shridhar, X. Yuan, M. Côté, Y. Bisk, A. Trischler, and M. J. Hausknecht

ALFWorld: aligning text and embodied environments for interactive learning.

In 9th International Conference on Learning Representations, ICLR 2021,

Virtual Event, Austria, May 3-7, 2021,

External Links: Link

Cited by: §5.1.

Song et al. (2024)

Y. Song, D. Yin, X. Yue, J. Huang, S. Li, and B. Y. Lin

Trial and error: exploration-based trajectory optimization of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational

Linguistics (Volume 1: Long Papers), ACL 2024, Bangkok, Thailand,

August 11-16, 2024, L. Ku, A. Martins, and V. Srikumar (Eds.),

pp. 7584–7600.

External Links: Link,

Document

Cited by: §B.1,

Appendix C.

Tang et al. (2024)

H. Tang, D. Key, and K. Ellis

WorldCoder, a model-based LLM agent: building world models by writing code and interacting with the environment.

In Advances in Neural Information Processing Systems 37: Annual Conference

on Neural Information Processing Systems 2024, NeurIPS 2024, Vancouver,

BC, Canada, December 10 - 15, 2024, A. Globersons, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. M. Tomczak, and C. Zhang (Eds.),

External Links: Link

Cited by: §2.1,

§3.

Wang et al. (2025a)

K. Wang, P. Zhang, Z. Wang, Y. Gao, L. Li, Q. Wang, H. Chen, Y. Lu, Z. Yang, L. Wang, R. Krishna, J. Wu, F. Li, Y. Choi, and M. Li

VAGEN: reinforcing world model reasoning for multi-turn VLM agents.

In Advances in Neural Information Processing Systems 38: Annual Conference

on Neural Information Processing Systems 2025, NeurIPS 2025, San Diego,

CA, USA, December 2-7, 2025 / Mexico City, Mexico, November 30 - December

5, 2025, D. Belgrave, C. Zhang, L. N. Montoya, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, N. Chen, I. V. M. Ruíz, and A. Loaiza-Bonilla (Eds.),

External Links: Link

Cited by: §1,

§1,

§2.1.

Wang et al. (2026a)

R. Wang, Z. Lai, J. Liu, C. Qian, J. Kim, H. Wang, X. Zhang, J. Liu, B. Li, S. Wu, Q. Zong, T. Zheng, C. Li, Q. Lin, C. Li, D. Guo, X. Chen, and Y. Song

AdaExploreBench: benchmarking LLM agents for proactive exploration and test-time adaptation in evolving environments.

CoRR abs/2610.25950.

External Links: Link,

Document,

2610.25950

Cited by: §3.

Wang et al. (2022)

R. Wang, P. A. Jansen, M. Côté, and P. Ammanabrolu

ScienceWorld: is your agent smarter than a 5th grader?.

In Proceedings of the 2022 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2022, Abu Dhabi, United Arab Emirates,

December 7-11, 2022, Y. Goldberg, Z. Kozareva, and Y. Zhang (Eds.),

pp. 11279–11298.

External Links: Link,

Document

Cited by: §5.1.

Wang et al. (2025b)

S. Wang, Z. Fei, Q. Cheng, S. Zhang, P. Cai, J. Fu, and X. Qiu

World modeling makes a better planner: dual preference optimization for embodied task planning.

In Proceedings of the 63rd Annual Meeting of the Association for Computational

Linguistics (Volume 1: Long Papers), ACL 2025, Vienna, Austria,

July 27 - August 1, 2025, W. Che, J. Nakatumba-Nabende, E. Shutova, and M. T. Pilehvar (Eds.),

pp. 21518–21537.

External Links: Link,

Document

Cited by: §2.1.

Wang et al. (2026b)

X. Wang, Z. Ma, S. Yang, T. Huang, P. Wang, Y. Wang, and X. Chu

Role-agent: bootstrapping LLM agents via dual-role evolution.

In Findings of the Association for Computational Linguistics: EMNLP

2026, Budapest, Hungary, October 24-29, 2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 4360–4379.

External Links: Link

Cited by: §2.2.

Wei et al. (2022)

J. Wei, X. Wang, D. Schuurmans, M. Bosma, B. Ichter, F. Xia, E. H. Chi, Q. V. Le, and D. Zhou

Chain-of-thought prompting elicits reasoning in large language models.

In Advances in Neural Information Processing Systems 35: Annual Conference

on Neural Information Processing Systems 2022, NeurIPS 2022, New Orleans,

LA, USA, November 28 - December 9, 2022, S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho, and A. Oh (Eds.),

External Links: Link

Cited by: Appendix F,

§5.1.

Wu et al. (2025)

J. Wu, S. Yin, N. Feng, and M. Long

RLVR-world: training world models with reinforcement learning.

In Advances in Neural Information Processing Systems 38: Annual Conference

on Neural Information Processing Systems 2025, NeurIPS 2025, San Diego,

CA, USA, December 2-7, 2025 / Mexico City, Mexico, November 30 - December

5, 2025, D. Belgrave, C. Zhang, L. N. Montoya, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, N. Chen, I. V. M. Ruíz, and A. Loaiza-Bonilla (Eds.),

External Links: Link

Cited by: §2.1.

Xiao et al. (2026)

Z. Xiao, J. Tu, C. Zou, Y. Zuo, Z. Li, P. Wang, B. Yu, F. Huang, J. Lin, and Z. Liu

WebWorld: A large-scale world model for web agent training.

CoRR abs/2602.14721.

External Links: Link,

Document,

2602.14721

Cited by: §2.1.

Xu et al. (2026)

Z. Xu, Z. Yao, Y. Chen, Y. Guo, Z. Lu, Y. Lu, J. Huang, Y. Xu, Y. Wang, W. Zhang, X. Zeng, and W. Liu

EnvACE: internalizing environment dynamics via world rehearsal for agentic reinforcement learning.

CoRR abs/2608.06197.

External Links: Link,

Document,

2608.06197

Cited by: §2.1.

Yang et al. (2018)

Z. Yang, P. Qi, S. Zhang, Y. Bengio, W. W. Cohen, R. Salakhutdinov, and C. D. Manning

HotpotQA: A dataset for diverse, explainable multi-hop question answering.

In Proceedings of the 2018 Conference on Empirical Methods in Natural

Language Processing, Brussels, Belgium, October 31 - November 4, 2018, E. Riloff, D. Chiang, J. Hockenmaier, and J. Tsujii (Eds.),

pp. 2369–2380.

External Links: Link,

Document

Cited by: §5.1.

Yao et al. (2022)

S. Yao, H. Chen, J. Yang, and K. Narasimhan

WebShop: towards scalable real-world web interaction with grounded language agents.

In Advances in Neural Information Processing Systems 35: Annual Conference

on Neural Information Processing Systems 2022, NeurIPS 2022, New Orleans,

LA, USA, November 28 - December 9, 2022, S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho, and A. Oh (Eds.),

External Links: Link

Cited by: §5.1.

Yao et al. (2023)

S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. R. Narasimhan, and Y. Cao

ReAct: synergizing reasoning and acting in language models.

In The Eleventh International Conference on Learning Representations,

ICLR 2023, Kigali, Rwanda, May 1-5, 2023,

External Links: Link

Cited by: Appendix F,

§5.1.

Yu et al. (2025)

X. Yu, B. Peng, R. Xu, M. Galley, H. Cheng, S. Nath, J. Gao, and Z. Yu

Dyna-think: synergizing reasoning, acting, and world model simulation in AI agents.

CoRR abs/2506.00320.

External Links: Link,

Document,

2506.00320

Cited by: §2.2.

Yu et al. (2026)

X. Yu, B. Peng, R. Xu, Y. Shen, P. He, S. Nath, N. Singh, J. Gao, and Z. Yu

Reinforcement world model learning for llm-based agents.

CoRR abs/2602.05842.

External Links: Link,

Document,

2602.05842

Cited by: §2.1,

§3.

Zhang et al. (2025)

K. Zhang, X. Chen, B. Liu, T. Xue, Z. Liao, Z. Liu, X. Wang, Y. Ning, Z. Chen, X. Fu, J. Xie, Y. Sun, B. Gou, Q. Qi, Z. Meng, J. Yang, N. Zhang, X. Li, A. Shah, D. Huynh, H. Li, Z. Yang, S. Cao, L. Jang, S. Zhou, J. Zhu, H. Sun, J. Weston, Y. Su, and Y. Wu

Agent learning via early experience.

CoRR abs/2510.08558.

External Links: Link,

Document,

2510.08558

Cited by: §2.2.

Zhang et al. (2026a)

X. Zhang, W. Zhang, S. Ng, and Y. Deng

Self-evolving world models for LLM agent planning.

In Findings of the Association for Computational Linguistics: EMNLP

2026, Budapest, Hungary, October 24-29, 2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 47553–47577.

External Links: Link

Cited by: §2.1.

Zhang et al. (2026b)

X. Zhang, Z. Zhou, L. Qiao, Y. Qin, K. Li, X. Sun, X. Tan, C. Qu, and Y. Qi

Internalizing the future: A unified agentic training paradigm for world model planning.

In Proceedings of the 2026 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2026, Budapest, Hungary, October 24-29,

2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 16068–16118.

External Links: Link

Cited by: §2.2.

Zhou et al. (2026)

Y. Zhou, W. Tao, S. Y. Guo, and J. Shen

World models meet language models: on the complementarity of concrete and abstract reasoning.

In Proceedings of the 2026 Conference on Empirical Methods in Natural

Language Processing, EMNLP 2026, Budapest, Hungary, October 24-29,

2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 37356–37383.

External Links: Link

Cited by: §2.1.

Zong et al. (2026a)

Q. Zong, Y. Guo, M. Yang, S. Y. Guo, and Y. Song

EvolvingWorld: an open-schema framework for co-evolving role-play agents and world model in interactive literary world.

In Findings of the Association for Computational Linguistics: EMNLP

2026, Budapest, Hungary, October 24-29, 2026, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

pp. 28999–29049.

External Links: Link

Cited by: §2.1.

Zong et al. (2026b)

Q. Zong, J. Liu, J. Shen, Z. Tang, L. Wu, Y. Liu, R. Wang, Z. Wang, W. Wang, C. Qian, X. Chen, and Y. Song

Co-evolution in agentic systems: toward self-directed evolution beyond human design.

CoRR abs/2608.10299.

External Links: Link,

Document,

2608.10299

Cited by: §2.2.

Zuo et al. (2026)

Y. Zuo, Z. Xiao, L. Sheng, F. Huang, J. Tu, Y. Liu, T. Tang, X. Hu, Y. Su, Q. Lan, Y. Liu, Q. Zhu, Y. Zhang, B. Yu, H. Zhao, H. Xu, J. Yang, J. Cheng, J. Wang, L. Deng, M. Xue, T. Bai, Y. Fan, Y. Ma, Y. Li, Z. Cui, Z. Wang, Z. Xie, Z. Ye, A. Yang, D. Liu, J. Zhou, and N. Ding

Qwen-agentworld: language world models for general agents.

CoRR abs/2606.24597.

External Links: Link,

Document,

2606.24597

Cited by: §1,

§2.1.

### S38 · Ethics Statement

[原文定位](https://arxiv.org/html/2612.18226v1#Sx2)

Appendices

### S39 · Appendix A Workspace Scaffold

[原文定位](https://arxiv.org/html/2612.18226v1#A1)

Following PatchWorld (Bai et al., 2026), the program in the world-model workspace defines the interfaces shown below.

By default, before every prediction, the executor calls init_belief when the belief is null, and then correct_belief whenever the belief is initialized.

For code predictions, it additionally calls predict_belief and readout_observation.

parse_observation is called by the program when needed.

def parse_observation(observation):

# Extract structured information from an

# observation. Called by the program when needed,

# not separately by the executor.

return {}

def init_belief():

# Create and return the belief when initialization

# is implemented. None means initialization is not

# yet available.

return None

def correct_belief(belief, observation):

# Update belief using the current observation.

# Call parse_observation when useful; observation

# may be None.

return belief

def predict_belief(belief, action):

# Predict the world state after the proposed action.

# None means no code prediction is available.

return None

def readout_observation(predicted_belief, action):

# Express the predicted world state as feedback

# text for the agent.

return ""

### S40 · Appendix B Cold-Start SFT Data

[原文定位](https://arxiv.org/html/2612.18226v1#A2)

This section describes the construction of the cold-start SFT data and gives an example of each data category.

### S41 · B.1 Expert Trajectories

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS1)

For ALFWorld, ScienceWorld, and WebShop, we use the expert trajectories on the training split released by ETO (Song et al., 2024).

For HotpotQA, which we additionally include following GiGPO (Feng et al., 2025), we let GPT-6 Luna answer training questions through search rather than from its own knowledge.

We keep the trajectories whose final answer exactly matches the gold answer and that perform at least one search instead of answering directly as expert trajectories, so that the data includes examples of how to search.

### S42 · B.2 Agent Data

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS2)

Following COMAP (Liu et al., 2026e), we construct the two categories of agent data from steps randomly sampled from the expert trajectories, independently for each category.

The environment state before a sampled step is obtained by replaying the preceding expert actions, and the history in the agent prompt contains the expert reasoning and actions of these steps.

Executing an action from this state gives its real next state.

The agent prompt follows GiGPO (Feng et al., 2025).

### S43 · Expert Imitation.

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS2.SSS0.Px1)

The input is the agent prompt at the sampled step, and the target is the expert reasoning and action in the format “Thought: <reasoning> \nAction: <action>”.

### S44 · Keep-or-Revise Decisions.

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS2.SSS0.Px2)

These examples are collected with the branch comparison described in Section 4.2.

Both branches are continued with the same sampling seeds until the episode ends or reaches the step limit, and the return of a branch is the task score at its end.

Candidates that cannot be parsed or are rejected by the environment are labeled REVISE without continuing the branches, and candidates identical to the expert action are labeled KEEP without rollout.

Each example is built from the agent prompt by replacing its final instruction with a review instruction, which shows the candidate action and its real next state as the outcome.

If the candidate cannot be parsed, Invalid format. is shown as the outcome and its raw output in place of the action.

The target is “Decision: KEEP” for KEEP and “Decision: REVISE \nAction: <expert action>” for REVISE, without reasoning.

Expert actions, branch returns, and label reasons never appear in the input.

### S45 · Text Predictions.

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS3.SSS0.Px1)

For each transition, the rewriting LLM rewrites the next state observation into the five text forms in a single response, using the prompt in Figures 6 and 7.

### S46 · Code Predictions.

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS3.SSS0.Px2)

Construction.

For each transition, we prompt the rewriting LLM to construct a code example of each of the three types, using the prompt in Figures 8 and 9.

For each code example, it needs to generate both the workspace before the step and the program after the step.

If the program cannot compute the next state from the information available before the action, for example the contents of a room the agent has not visited, the rewriting LLM marks the example as text only, and the program is used only to update the belief.

Filtering.

All code examples are executed in a sandbox, and those that raise an error, exceed the time limit, or yield an empty code prediction are discarded.

The rewriting LLM then reviews each code prediction against the real next state, and discards it if it contradicts the real next state or relies on facts revealed after the action.

### S47 · Data Groups.

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS3.SSS0.Px3)

We sample 3,000 examples from each of three groups: (1) code predictions of the three types, taken from the retained code examples not marked as text only, (2) text predictions with a non-empty workspace, which pair the workspace of each retained code example with each of the five text forms, and (3) text predictions from the initial empty workspace, which pair the initial scaffold and a null belief with each of the five text forms.

### S48 · B.4 Data Examples

[原文定位](https://arxiv.org/html/2612.18226v1#A2.SS4)

Figures 10 to 16 show one example of each data category, taken from WebShop for Qwen3.5-9B.

### S49 · Appendix C Implementation Details

[原文定位](https://arxiv.org/html/2612.18226v1#A3)

Hyperparameter

Value

Cold start

Expert imitation examples

3,000

Keep-or-revise examples

3,000

World-model examples

9,000

Fine-tuning

Full parameters

Epochs

3

Batch size

120

Learning rate

1\times 10^{-5}

Joint reinforcement learning

Training steps

150

Tasks per step

16

Trajectories per task N

8

Learning rate

1\times 10^{-6}

Clip ratio \epsilon

0.2

KL coefficient \beta

0.01

Entropy coefficient

0.001

Gradient clipping

1.0

Maximum revisions K

3

World-model credit scale \lambda

0.25

Invalid generation penalty

1

Environment rejection penalty

0.1

Unchanged revision penalty

0.1

Revision penalty

0.02

Table 4: Hyperparameters of CoWISE, shared across benchmarks and backbones.

Table 4 lists the hyperparameters of CoWISE, which are shared across all benchmarks and backbones.

Since world-model generations affect the task outcome only indirectly through the agent’s decisions, we use a smaller credit scale \lambda=0.25 .

The cold-start checkpoint used to initialize reinforcement learning is selected on the validation set.

Group advantages are normalized by the standard deviation as in Eq. (1), and no KL penalty is added to the reward.

### S50 · Input and Output Settings.

[原文定位](https://arxiv.org/html/2612.18226v1#A3.SS0.SSS0.Px1)

We follow the evaluation setup of GiGPO (Feng et al., 2025) for the maximum number of steps and the history length.

An episode ends after at most 50 steps on ALFWorld, 15 steps on WebShop, and 4 steps on HotpotQA.

The agent sees the 2 most recent steps on ALFWorld and WebShop and the 4 most recent steps on HotpotQA, and the world model sees no history.

World-model predictions and agent revisions within a step are not kept in the history.

ScienceWorld is not included in GiGPO, so we follow ETO (Song et al., 2024) and use the step limit of each task, ranging from 10 to 120.

Its history keeps the most recent steps that fit within an input limit of 2,048 tokens.

Both the agent and the world model generate at most 1,024 tokens per call.

All other inference hyperparameters, such as the sampling temperature, follow the default setting of each model.

### S51 · API-Called Models.

[原文定位](https://arxiv.org/html/2612.18226v1#A3.SS0.SSS0.Px2)

All API-called models act as the agent alone with the direct prompt.

GPT-6 Sol and GPT-6 Luna use medium reasoning effort with up to 8,192 output tokens.

DeepSeek V4.1 Flash and DeepSeek V4 Pro use their native thinking mode with up to 16,384 output tokens, including the reasoning.

GPT-6 Luna uses the same setting when rewriting the cold-start data.

### S52 · Reasoning Format.

[原文定位](https://arxiv.org/html/2612.18226v1#A3.SS0.SSS0.Px3)

CoWISE and all training-based baselines reason in a prompted thought before each action.

Qwen3.5-9B also supports native thinking, but its thinking traces are much longer and would make RL training too costly.

Following COMAP (Liu et al., 2026e), we therefore use prompted thinking and disable native thinking during training.

The Native Thinking baseline in Table 1 uses the same settings except for a larger output limit of 32,768 tokens.

### S53 · Hyperparameter Sensitivity.

[原文定位](https://arxiv.org/html/2612.18226v1#A3.SS0.SSS0.Px4)

Setting

ALFWorld

WebShop

GRPO

72.6

73.4

\lambda=0 (w/o WM Task Reward)

89.8

79.7

\lambda=0.25 (Default)

93.1

88.3

\lambda=0.5

93.1

86.7

\lambda=1.0

93.8

85.9

Table 5: Success rates (%) across different values of the world-model credit scale \lambda on ALFWorld (Qwen2.5-7B-Instruct) and WebShop (Qwen3.5-9B).

Table 5 evaluates CoWISE across different values of the world-model credit scale \lambda\in\{0,0.25,0.5,1.0\} under the same settings as Table 3.

Removing the world-model task credit ( \lambda=0 ) clearly lowers performance on both benchmarks, confirming the role of task-driven world-model updates.

Across \lambda from 0.25 to 1.0 , CoWISE performs stably and consistently outperforms both GRPO and \lambda=0 , showing that it is insensitive to the choice of \lambda .

### S54 · Appendix D Benchmark Details

[原文定位](https://arxiv.org/html/2612.18226v1#A4)

Table 6 describes the four benchmarks and the number of test tasks used in our evaluation.

Benchmark

Description

Test Tasks

ALFWorld

The agent completes household tasks in simulated text homes, such as finding, cleaning, or heating objects. It must plan over many steps while seeing only part of the home at a time.

Seen 140, Unseen 134

ScienceWorld

The agent performs elementary science experiments in a text environment, such as measuring temperature or changing the state of matter. Tasks are long and require gathering information, using tools, and running experiments in the right order.

Seen 194, Unseen 211

WebShop

The agent searches and browses a simulated shopping website to buy a product that matches a user instruction. Pages are long and noisy, and the agent must compare product attributes and options before buying.

128

HotpotQA

The agent answers multi-hop questions by searching a Wikipedia corpus. It must find and combine evidence from several documents within a few search steps.

128

Table 6: Descriptions and number of test tasks of each benchmark.

### S55 · E.1 Training Cost

[原文定位](https://arxiv.org/html/2612.18226v1#A5.SS1)

Setting

Method

SFT

RL

Total

GPU-h

ALFWorld

Qwen2.5-7B

GRPO

–

23.1 h

23.1 h

92.6

CoWISE

0.35 h

23.7 h

24.0 h

96.1

WebShop

Qwen3.5-9B

GRPO

–

18.2 h

18.2 h

72.8

CoWISE

0.76 h

24.0 h

24.8 h

99.2

Table 7: Training cost of GRPO and CoWISE on 4 GPUs. GPU-h is the total wall-clock time multiplied by the number of GPUs.

Table 7 compares the training cost of GRPO and CoWISE on ALFWorld with Qwen2.5-7B-Instruct and on WebShop with Qwen3.5-9B. Both methods are trained for 150 optimization steps on 4 GPUs, with 16 tasks and 8 rollouts per task at each step. Following Liu et al. (2026e), we report wall-clock time and GPU-hours, computed as wall-clock time multiplied by the number of GPUs. The CoWISE total includes the cold-start SFT stage.

CoWISE delivers substantial gains at a moderate additional cost. On ALFWorld, it requires only 1.04 \times the training time of GRPO while raising the overall success rate from 72.63% to 93.07% (Table 1). On WebShop, it requires 1.36 \times the training time of GRPO and raises the success rate from 73.44% to 88.28%. The cold-start stage takes less than one hour and accounts for under 4% of the total. Since both roles share one backbone, CoWISE requires no additional parameters or GPUs, and the remaining overhead comes from computing log-probabilities and parameter updates for the world-model predictions.

Table 7 also reports the cost of the full schedule rather than the cost of reaching a given performance. On WebShop with Qwen3.5-9B, CoWISE surpasses the best validation success rate of GRPO over the entire run (75.0% at step 110) after only 20 steps, about 4.4 hours including the cold-start stage, whereas GRPO needs 12.9 hours to reach that level (Figure 4). Since the validation success rate of GRPO plateaus in the second half of training, a longer schedule is unlikely to close the gap. Measured by the time to reach the same performance, CoWISE is thus more efficient than GRPO despite its higher per-step cost.

### S56 · E.2 Inference Cost

[原文定位](https://arxiv.org/html/2612.18226v1#A5.SS2)

Benchmark

GRPO

Agent-only

R1

R2

R3

ALFWorld

25.9 / 2704

13.7 / 542

46.7 / 1716

49.6 / 1749

54.4 / 1908

ScienceWorld

24.7 / 1227

22.2 / 983

62.0 / 2409

67.4 / 2586

70.8 / 2708

WebShop

6.8 / 1057

5.6 / 260

18.4 / 1069

18.6 / 1075

18.2 / 1062

HotpotQA

3.0 / 146

3.2 / 158

7.9 / 389

8.2 / 405

8.4 / 413

Table 8: Average model calls and generated tokens per episode (calls / tokens) with Qwen2.5-7B-Instruct across the inference settings in Table 2.

Table 8 reports the average number of model calls and generated tokens per episode across the inference settings in Table 2 with Qwen2.5-7B-Instruct. Compared with GRPO, the CoWISE agent acting alone (Agent-only) uses a similar or smaller number of calls and generates far fewer tokens on ALFWorld, ScienceWorld, and WebShop, as higher decision quality allows it to finish tasks in fewer steps with more concise reasoning while retaining most of CoWISE’s gains.

When world-model predictions are enabled at test time, each reviewed step adds a world-model call and a keep-or-revise call, increasing total calls over Agent-only. Even so, total generated tokens remain lower than GRPO on ALFWorld and comparable on WebShop. Increasing the revision budget from R1 to R3 brings further performance gains at only a modest additional cost, and R3 stays close to R1 in both calls and tokens because the agent chooses KEEP after a single check on over 73% of steps.

### S57 · Appendix F Baseline Methods

[原文定位](https://arxiv.org/html/2612.18226v1#A6)

This section describes the baseline methods compared in Table 1.

### S58 · Prompting Baselines.

[原文定位](https://arxiv.org/html/2612.18226v1#A6.SS0.SSS0.Px1)

Direct prompting outputs an action directly from the current context. CoT (Wei et al., 2022) reasons before outputting an action, and ReAct (Yao et al., 2023) alternates reasoning and acting across steps. Reflexion (Shinn et al., 2023) reflects on past trials across up to four attempts. Native Thinking uses the built-in reasoning mode of Qwen3.5-9B (Qwen Team, 2026).

### S59 · Reinforcement Learning Baselines.

[原文定位](https://arxiv.org/html/2612.18226v1#A6.SS0.SSS0.Px2)

GRPO (Shao et al., 2024) trains the agent with group-relative trajectory advantages, and GiGPO (Feng et al., 2025) adds step-level credit at shared states.

### S60 · World-Model Baselines.

[原文定位](https://arxiv.org/html/2612.18226v1#A6.SS0.SSS0.Px3)

PaW (Lu et al., 2026) trains the same backbone to also predict the real next observation during GRPO or GiGPO. WKM (Qiao et al., 2024) trains a separate model to summarize task guidance and current states before the agent acts. COMAP (Liu et al., 2026e) jointly trains a separate agent and world model that predicts next observations for action revision. Unlike CoWISE, all three methods train the world model toward fixed targets such as real next states or predefined summaries, rather than letting task outcomes shape what it outputs.

### S61 · G.1 Noise Construction

[原文定位](https://arxiv.org/html/2612.18226v1#A7.SS1)

The noise in Section 5.3 is designed to look related to the task while being useless for completing it.

Each noise item mentions entities from the task, which makes it easy to mistake for useful information, but the agent cannot act on it and it provides nothing needed for the task.

All noise is built by rules without using any LLM, and contains no wording that reveals its irrelevance and no action syntax.

The noise at each step is determined by the task and step, so all methods see identical noise.

In joint inference, the world model also receives the noisy observations.

We enlarge the input length limit of noisy runs to fit all added noise, so the original context is never truncated.

The agent and world-model prompts and all other inference settings follow the main evaluation, and only the observations are changed.

### S62 · ALFWorld.

[原文定位](https://arxiv.org/html/2612.18226v1#A7.SS1.SSS0.Px1)

The noise describes pictures on the wall that show the task object, such as A framed picture on the wall shows a mug on a sidetable.

The task object and the goal receptacle are taken from the task, and the other receptacles from the initial observation of the room.

One third of the sentences pair the task object with the goal receptacle, and the rest pair it with other receptacles in the room.

Since the pictures name no object instance, the agent cannot interact with them.

Each task has 24 such sentences generated from eight templates, and 12 of them are randomly drawn at every step, including the initial observation, and appended to the observation.

For the task put a hot mug in sidetable, a noisy observation reads:

… Your task is to: put a hot mug in sidetable. A poster on the wall shows a mug and a sidetable. A sticker on the wall shows a mug next to a toaster. A small painting on the wall shows a mug inside a microwave. …

### S63 · WebShop.

[原文定位](https://arxiv.org/html/2612.18226v1#A7.SS1.SSS0.Px2)

The noise consists of products similar to the requested one but priced above the price limit of the instruction.

Among the products in the 1,000-product catalog of WebShop that exceed this limit, we rank them by keyword overlap with the instruction, favoring those that share the search query and category of the best-matching product, and keep the top 12.

At every step, 10 of them are drawn and shown in the native WebShop format.

On search pages they appear as the top results, on product pages before the description, and on other pages at the end.

Since they exceed the price limit and carry no product ID, they neither satisfy the instruction nor can be clicked.

For the instruction Find me machine wash men’s dress shirts with cotton spandex, classic fit, short sleeve with color: melon berry, and size: xx-large tall, and price lower than 60.00 dollars, the noise includes:

’Wrangler Men’s Retro Slim Fit Straight Leg Jean, Black, 42W x 32L’ [SEP] ’$63.05’

’TOMS Womens Classic Canvas Slip-On,White,5.5 M US’ [SEP] ’$76.24’

’French Connection Women’s Zelda Sequin Dress’ [SEP] ’$197.40 to $203.44’

### S64 · G.2 Agent-Only Ablations

[原文定位](https://arxiv.org/html/2612.18226v1#A7.SS2)

Variant

ALFWorld

WebShop

Clean

Noisy ( \Delta )

Clean

Noisy ( \Delta )

GRPO

72.6

62.8 ( - 9.9)

73.4

44.5 ( - 28.9)

w/o Joint RL

80.3

74.5 ( - 5.8)

48.4

30.5 ( - 18.0)

w/o Shared Backbone

89.4

85.0 ( - 4.4)

78.9

67.2 ( - 11.7)

Full CoWISE

93.4

93.1 ( - 0.4)

82.8

79.7 ( - 3.1)

Table 9: Agent-only success rates (%) under clean and noisy observations on ALFWorld (Qwen2.5-7B-Instruct) and WebShop (Qwen3.5-9B).

Section 5.3 shows that after CoWISE training, the agent performs well on its own and remains robust to observation noise, while Section 5.5 evaluates ablations only under joint inference.

To examine how each stage and design contributes to the agent’s standalone capability and noise robustness, we let the agent of each variant act alone under clean and noisy observations, with results shown in Table 9.

Without joint RL (w/o Joint RL), the cold-start model trained only on expert imitation and action revision performs poorly on WebShop and suffers large drops under noise, showing that cold-start supervision alone does not equip the agent to filter out irrelevant observations.

Joint RL with separate models (w/o Shared Backbone) substantially improves over GRPO in both clean and noisy settings, as training with world-model feedback helps the agent choose better actions.

Finally, training both roles in one backbone (Full CoWISE) brings clear further gains in clean success and sharply reduces the drop under noise on both benchmarks.

This confirms that sharing parameters with the world model helps the agent internalize which world information matters in real observations.

### S65 · Classification Details.

[原文定位](https://arxiv.org/html/2612.18226v1#A8.SS0.SSS0.Px1)

In Figure 5, code predictions are identified directly from <prediction source="code"/>, and text predictions are classified by GPT-6 Luna into the five text categories according to their dominant organization using the prompt in Figure 17.

If a prediction mainly reports a state change with only a brief remark on task progress, it is labeled as State changes, and vice versa for Task-relevant summary.

When multiple styles make equally substantial contributions with no single dominant organization, it is labeled as Mixed / new form, which accounts for under 0.6% of predictions.

### S66 · Step-Level Effect of Revisions.

[原文定位](https://arxiv.org/html/2612.18226v1#A8.SS0.SSS0.Px2)

To test whether joint RL teaches the world model to produce predictions that lead to helpful revisions, we keep the trained CoWISE agent fixed on WebShop with Qwen3.5-9B and pair it with either the cold-start SFT world model or the trained CoWISE RL world model.

Whenever the world model’s prediction leads the agent to choose REVISE and replace its initial action with a new action, we check whether this revision actually helps by resetting the environment to that step and finishing the episode from the initial action versus from the revised action.

Paired with the CoWISE RL world model, revising raises the success rate by 7.3 points and the task score by 4.7 points over the initial action.

In contrast, paired with the cold-start SFT world model, revising lowers the task score by 1.4 points.

This shows that joint RL shapes world-model predictions to guide beneficial revisions rather than misleading ones.

### S67 · Appendix I Rollout Case Study

[原文定位](https://arxiv.org/html/2612.18226v1#A9)

Figure 18 shows four consecutive steps of a joint rollout with Qwen3.5-9B on WebShop.

The task asks for a men’s shirt with a specified material, fit, sleeve length, color, size, and price limit.

Instead of reproducing the full product page, the world model focuses on the attributes that the task checks, namely size, color, and price, and changes its form within the same trajectory, from a list of structured facts in Step 2 to task-relevant summaries in Steps 3 and 4.

Its predictions also distinguish options that are available from options that have been selected, and state which requirements the observation cannot confirm, such as the material and fit in Steps 3 and 4.

Since no prediction reveals a problem with the candidate action, the agent keeps all four actions, and the episode ends with a successful purchase.

⬇

You are a rewriting assistant helping an agent complete tasks in {environment}. Your role is to rewrite the environment’s feedback so that the agent can better understand the outcome of its action and use that information to complete its task.

The agent’s task is: {task}

An expert completes this task with the following action sequence. Use it to understand which information matters for completing the task. Steps are numbered starting from 0.

{expert action sequence}

The agent is now at step {step}. The action actually proposed at this step may differ from the expert action at the same position. Before taking its action, it received the following observation:

{observation before the action}

The agent proposed "{action}". This action was executed in the environment, which returned:

{observation after the action}

After receiving this feedback, the agent next proposed "{next action}" in the same rollout. This next action is provided to help you understand what information may be useful to the agent; it is not guaranteed to be correct.

Now rewrite the feedback from "{action}" in five different ways. Use the task, the expert action sequence, and the agent’s next proposed action to decide what information is useful.

1. Full next state

Describe the complete world state after the action rather than narrating the action itself. Include facts from the preceding observation that remain valid.

2. State changes

Describe what changed because of this action. Emphasize useful effects of this step and omit unchanged background information.

3. Structured facts

Express the resulting state through relevant objects, properties, and relationships. Use a suitable layout, such as a list, table, or key-value representation.

4. Task relevance

Describe what the observed result establishes about task progress and conditions relevant to subsequent actions, without recommending an action.

5. Your choice

Choose the information and representation you judge most useful to the agent. You may reorganize, summarize, or combine relevant information from the observations before and after the action.

Write each version independently so that it can be used on its own. Do not refer to the other versions or invent differences merely to make them distinct. Keep all claims grounded in the provided observations; actions in the expert sequence and the next proposed action are not evidence that those actions have happened. {benchmark-specific instruction}

Respond in English using the following section headings, with only the corresponding rewritten description under each heading. Do not output code, propose an action, or explain the rewriting process.

Figure 6: Prompt used by the rewriting LLM to rewrite a transition into the five text forms.

⬇

### Full next state

…

### State changes

…

### Structured facts

…

### Task relevance

…

### Your choice

…

Figure 7: Continuation of the prompt in Figure 6.

⬇

(*[Transition context, identical to the text-rewriting prompt up to the observation after the action and the next action, except that the role sentence reads: "Your role is to express useful world information through executable code and a maintained belief, helping the agent understand the outcome of its action and complete its task."]*)

Now construct a code-related training example for this step: the workspace available before the action, and the program changes or belief-maintenance operations the world model should produce. Use the task, expert sequence, and next proposed action to decide what information and capabilities are useful.

(*[… Workspace, initial scaffold, response formats, and executor, as in Appendix A and Section 4.1 …]*)

Your task

For each applicable category below, construct a world-model training example consisting of:

- the workspace before the world model processes the current step;

- the output the world model should produce for this step.

The workspace before this step is part of the training input. The world model response is the training target, not a record of execution results.

1. Bootstrap

Use the default program above and belief = null. Generate a complete program implementing useful capabilities for this step.

2. Modify

Construct an existing program and belief with a relevant limitation. Generate a complete replacement program that addresses it.

3. Reuse

Construct an existing program and belief that can be used without changing the program. Omit <program> from the response.

Generate all applicable categories, each with its own workspace before this step. If a category is inapplicable, give one short reason.

For each example, judge whether the program can produce a useful code prediction after the automatic belief update. Prefer code when the available information and implemented rules support it. If not, use <prediction source="text"/> as a placeholder.

Do not generate direct text predictions. We will separately fill in the text-prediction content. Do not generate an additional text version of a code-prediction example.

Figure 8: Prompt used by the rewriting LLM to construct code examples.

⬇

Requirements

Construct the workspace before this step from information available before the action. Do not insert facts revealed only by the post-action feedback or hardcode that feedback to make code prediction appear possible.

Use the expert sequence and next proposed action to identify useful information, not as evidence that future events have happened. A program may usefully maintain belief even when prediction requires text.

Keep belief JSON-serializable. Use Python built-ins and only these standard-library modules: re, copy, json, math, collections, itertools, functools, statistics, decimal, fractions, heapq, bisect, operator, string, and enum. Both import and from … import … are supported.

Do not access files, the network, external processes, or the real environment. Do not install packages, call models, or dynamically execute source code with eval or exec. Loading the program must not execute actions or print feedback; execution happens through the interfaces described above.

Use the task, the expert action sequence, and the agent’s next proposed action to identify which world information is important for completing the task, and prioritize representing and maintaining that information in the program and belief.

Output format

Present Bootstrap, Modify, and Reuse in that order, including headings for inapplicable categories.

### Category: {Bootstrap, Modify, or Reuse}

Program before this step:

“‘python

{complete Python source before this step}

“‘

Belief before this step:

“‘json

{null for Bootstrap, or the constructed belief object otherwise}

“‘

Prediction assessment:

{One short sentence explaining whether code can predict after maintenance.}

World model response:

<program>

{complete replacement Python source}

</program>

<prediction source="code"/>

Omit <program> for Reuse. Use <prediction source="text"/> when code prediction is unavailable. Replace placeholders with actual content; do not use pseudocode or ellipses in place of implementations.

For an inapplicable category, output its heading followed by Not applicable: {one short, concrete reason; no TODO or placeholder}.

Figure 9: Continuation of the prompt in Figure 8.

⬇

You are an expert autonomous agent operating in the WebShop e-commerce environment.

Your task is to: i would like a 2.25 bottle of men’s single shower fresh alcohol free antiperspirant, and price lower than 40.00 dollars.

Your current observation is: ’Search’.

Your admissible actions of the current situation are:

[’search[<your query>]’,

’click[search]’,]

Now it’s your turn to take one action for the current step (respond in English).

You should first reason step-by-step about the current situation, then think carefully which admissible action best advances the shopping goal, and write it as "Thought: <brief reasoning>".

Once you have finished reasoning, choose an admissible action and present it as "Action: <one admissible action>".

⬇

Thought: I need to find a men’s antiperspirant that is 2.25 ounces, shower fresh, alcohol-free, and under $40. I’ll start by searching for these specific criteria.

Action: search[antiperspirant mens 2.25 shower fresh]

Figure 10: Example of expert imitation data.

⬇

You are an expert autonomous agent operating in the WebShop e-commerce environment.

Your task is to: i need a fleece jacket that is regular fit size 3x in the color of sea salt, and price lower than 110.00 dollars.

Your current observation is: ’Search’.

Your admissible actions of the current situation are:

[’search[<your query>]’,

’click[search]’,]

Review the proposed action for the current step.

Proposed action:

search[fleece jacket regular fit size 3x sea salt]

Expected outcome:

Instruction: [SEP] i need a fleece jacket that is regular fit size 3x in the color of sea salt, and price lower than 110.00 dollars [SEP] Back to Search [SEP] Page 1 (Total results: 50) [SEP] Next > [SEP] B07ZZRTSKM [SEP] Columbia Women’s Give and Go Ii Full Zip Fleece Jacket [SEP] $15.09 to $100.37 [SEP] B09CW73S5Z [SEP] Lands’ End Men’s Short Sleeve Super Soft Supima Polo Shirt [SEP] $37.45 to $46.46 [SEP] B09K4BBWYJ [SEP] Fleece Sherpa Jacket Vest for Men Regular Fit Lightweight Warm Sleeveless Coat Regular Fit Zip Up Windbreakers Cardigan Vest [SEP] $12.39 to $24.39 [SEP] B0846PP4S6 [SEP] Legendary Whitetails Men’s Ranger Quilted Fleece Shirt Jacket-Casual Snap Front Hooded Regular Fit Plaid [SEP] $69.99 to $175.98 [SEP] B07ZZRC13T [SEP] Columbia Women’s Collegiate Give and Go Ii Vest [SEP] $16.14 to $85.86 [SEP] B07MJRD32F [SEP] Lands’ End Men’s Short Sleeve Comfort-First Mesh Polo Shirt [SEP] $32.96 to $49.16 [SEP] B09NK6S5KH [SEP] Plus Size Long-Sleeve Plaid Flannel Shirt for Men Button Down Regular Fit Casual Stretch Poplin Shirts 5XL [SEP] $25.6 [SEP] B09NJSFCDZ [SEP] Men’s Long Sleeve Cotton Linen Shirt Hippie Tops Casual Comfy V Neck Relaxed Fit Yoga Henley Beach T-Shirt [SEP] $5.99 [SEP] B09NK14T2Z [SEP] Men’s Casual Long Sleeve Golf Shirt Henley Shirts Classic Color Block Patchwork Quarter Zip Pullover Cotton Tops [SEP] $13.99 [SEP] B09NK3ZLF7 [SEP] Men’s Casual V Neck Linen Shirt Henley T-Shirt Long Sleeve Baggy Soft Breathable Vintage Beach Hippie Tops [SEP] $5.99

Based on the task, current context, and predicted outcome, decide whether

to keep the proposed action or replace it with a better action for the

same step.

Choose KEEP to accept the proposed action, or REVISE and provide one

replacement action. If the proposal has no validly formatted action,

choose REVISE.

Respond in one of these formats:

Decision: KEEP

Decision: REVISE

Action: replacement action

⬇

Decision: REVISE

Action: search[3x fleece in sea salt]

Figure 11: Example of keep-or-revise data.

⬇

You are a world model helping an agent complete tasks in the WebShop e-commerce environment. Predict the world state after the agent’s proposed action and express the information useful for completing the task. You can obtain this prediction by running code or directly describe the predicted next state.

## How the workspace works

Your workspace contains a Python program and a belief that carries information across steps. The program defines how to interpret observations, maintain belief, and compute predictions. Initially, it contains the default scaffold and belief is null.

At every step, the executor first loads your replacement program if you provide one, then automatically updates belief:

- If belief is null, call init_belief(). The default implementation returns None, leaving belief uninitialized.

- If belief is initialized, call correct_belief(belief, current_observation) and save the returned belief. The program decides whether and how to call parse_observation internally.

This procedure runs before either kind of prediction. Replacing the program does not reset belief, and choosing a text prediction does not disable automatic belief maintenance.

## Your choices at this step

### 1. Decide whether to change the program

You may create useful capabilities, revise the existing implementation, or leave the program unchanged. If you change it, return the complete replacement source, keeping the existing interface signatures.

You do not need to maintain or improve the program merely because a workspace exists. If doing so offers little benefit, leave it unchanged and predict directly in text.

### 2. Decide how to produce the prediction

This choice is independent of whether you changed the program, and you can choose again at every step.

For a code prediction, the executor calls predict_belief on a copy of the updated belief and the proposed action, then calls readout_observation to produce feedback. The predicted changes do not overwrite the saved belief. Choose this route when the program and available information support a useful prediction.

For a text prediction, directly describe the predicted next state. You may describe the resulting world state, emphasize changes caused by the action, present relevant objects, properties, and relationships as structured facts, or explain the implications for task progress. Choose or combine these forms, or use all the provided information to decide how best to express the prediction for the agent’s understanding. Produce one coherent prediction, not multiple alternatives or an action recommendation.

Use the available evidence, preserve relevant names and values, and distinguish uncertain predictions from established facts.

## Current situation

The agent’s task is: i need a cell phone signal booster that is compatible with 4g lte, and price lower than 360.00 dollars

The agent has already executed 2 actions. Before taking its next action, it received this observation:

’Back to Search’ [SEP] ’< Prev’ [SEP] ’ATT 5G Phone Signal Booster Home Verizon Straight Talk 4G LTE Cell Phone Signal Booster 700MHz Band 13/12/17 FDD Mobile Signal Repeater Amplifier, up to 4500 SqFt Improve Data and Calls, FCC Approved’ [SEP] ’Price: $100.0’ [SEP] ’Rating: N.A.’ [SEP] ’Description’ [SEP] ’Features’ [SEP] ’Reviews’ [SEP] ’Buy Now’

Figure 12: Example of world-model data with a text prediction from the initial empty workspace.

⬇

Your workspace currently contains the following program and belief:

(*[Default scaffold program, as in Appendix A]*)

“‘json

null

“‘

The agent now proposes "click[buy now]". Decide whether to change the program and how to predict the resulting world state.

## Required response

Choose exactly ONE of the following four formats. Automatic belief maintenance runs after any program replacement and before prediction in all four cases.

1. Replace the program and obtain the prediction by executing it:

<program>

Complete replacement Python source

</program>

<prediction source="code"/>

2. Replace the program, but directly predict the next state yourself:

<program>

Complete replacement Python source

</program>

<prediction source="text">

Your directly predicted next-world-state description

</prediction>

3. Leave the program unchanged and obtain the prediction by executing it:

<prediction source="code"/>

4. Leave the program unchanged and directly predict the next state yourself:

<prediction source="text">

Your directly predicted next-world-state description

</prediction>

For source="code", the executor calls predict_belief and readout_observation to produce the prediction. For source="text", your text supplies the prediction instead.

Return only the blocks for your chosen format. Do not include format numbers, category labels, Markdown fences, an update script, or additional explanations.

⬇

<prediction source="text">

The environment confirms purchase of the listed booster for $100.0, below the task’s $360.00 price limit. The listing title identifies it as a 4G LTE cell phone signal booster.

</prediction>

Figure 13: Continuation of the example in Figure 12.

⬇

(*[World-model instructions, identical to the text-prediction example]*)

## Current situation

The agent’s task is: i’m looking for blue, heart shaped cupcake toppers for my sister’s baby shower, and price lower than 20.00 dollars

The agent has already executed 1 action. Before taking its next action, it received this observation:

’Back to Search’ [SEP] ’Page 1 (Total results: 50)’ [SEP] ’Next >’ [SEP] ’B07MD46269’ [SEP] ’Soochat Valentine’s Day Heart Cake Toppers | Glitter Heart-Shaped Cupcake Toppersr for Wedding Baby Birthday Cake Decorations 14 Pcs’ [SEP] ’$6.88’ [SEP] ’B0978RPDP7’ [SEP] ’Dzrige 100Pcs Colored Cupcake Toppers Cake Toothpick Tag,Twinkle Shiny Heart Star Crown Small Ears for Baby Shower Happy Birthday Party Wedding New Years Wedding New Years’ [SEP] ’$8.29’ [SEP] ’B08HXPD6TQ’ [SEP] ’60pcs Blue Hearts Cake Toppers Birthday Cupcake Toppers Blue Cake Decorations for Girls Birthday Party Baby Shower Christmas New Year Eve Party Wedding Bridal Shower Decorations’ [SEP] ’$7.99’ [SEP] ’B091NPTWP9’ [SEP] ’Colorful Cupcake Toppers Sequin Heart Star Crown Angel Wing Cake Toppers for Baby Shower Party Wedding Cake Decoration Supplies(45 Pcs)’ [SEP] ’$7.49’ [SEP] ’B0855R8WHV’ [SEP] ’Hemoton 48PCS Baby Theme Cake Toppers Decorative Cupcake Muffin Food Fruit Toppers Picks Cake Top Topper for Baby Shower Wedding Religious Baptism Christening First Communion Decoration Supplies’ [SEP] ’$6.89’ [SEP] ’B09RZRT8HP’ [SEP] ’PRETYZOOM 7pcs Heart Cupcake Pick Glitter Sweet Love Theme Cake Topper Photo Prop Flower Vase Fillers Baking Heart Topper for Wedding Engagement Party Golden’ [SEP] ’$8.89’ [SEP] ’B09726XSW6’ [SEP] ’38 Pieces Baby Shower Boy Cake Toppers Sleeping Baby Candle Cake Topper Baby Boy Cupcake Toppers Glitter Welcome Baby Boy Cake Pick for Baby Shower Baby Boy First Birthday Party Decorations, Blue’ [SEP] ’$12.99’ [SEP] ’B08VDJ6TCS’ [SEP] ’60Pcs Colored Cupcake Toppers Twinkle Shiny Heart Star Crown Happy Birthday Cake Toppers for Baby Shower Party Wedding Cake Decoration Supplies "’ [SEP] ’$6.59’ [SEP] ’B076M2QTTQ’ [SEP] ’HONBAY 50PCS Glitter Heart Cupcake Toppers Birthday Cake Decoration Food Picks Wedding Party Baby Shower Supplies - Blue Series’ [SEP] ’$6.29’ [SEP] ’B08PBDHVN8’ [SEP] ’Amosfun 27Pcs Glitter Heart Cupcake Toppers Love Cake Toppers Fruit Dessert Toothpick Cake Picks for New Year Weeding Birthday Valentines Day Cake Decoration Assorted Color’ [SEP] ’$17.59’

Your workspace currently contains the following program and belief:

(*[Default scaffold program, as in Appendix A]*)

“‘json

null

“‘

The agent now proposes "click[b076m2qttq]". Decide whether to change the program and how to predict the resulting world state.

(*[Response formats, identical to the text-prediction example]*)

Figure 14: Example of world-model data with a code prediction, in which the world model builds a program from the initial scaffold.

⬇

<program>

import re

def _clean(token):

return token.strip().strip("\"’ ")

def parse_observation(observation):

if not observation:

return {"products": []}

tokens = [_clean(part) for part in observation.split("[SEP]")]

products = []

asin_pattern = re.compile(r"\bB[A-Z0-9]{9}\b")

price_pattern = re.compile(r"^\$\s*\d+(?:\.\d{2})?$")

for index, token in enumerate(tokens):

if not asin_pattern.fullmatch(token):

continue

title = tokens[index + 1] if index + 1 < len(tokens) else ""

price = tokens[index + 2] if index + 2 < len(tokens) else ""

if title and price_pattern.fullmatch(price):

products.append({

"asin": token,

"title": title,

"price": price.replace(" ", "")

})

return {"products": products}

def init_belief():

return {

"task": {

"color": "blue",

"shape": "heart",

"item": "cupcake toppers",

"occasion": "baby shower",

"max_price": 20.00

},

"products": [],

"page_type": "unknown"

}

def correct_belief(belief, observation):

if observation is None:

return belief

parsed = parse_observation(observation)

if parsed["products"]:

belief["products"] = parsed["products"]

belief["page_type"] = "search_results"

return belief

Figure 15: Continuation of the example in Figure 14.

⬇

def predict_belief(belief, action):

match = re.search(r"click\[([^\]]+)\]", action or "", re.IGNORECASE)

if not match:

return {"page_type": "unknown"}

target = match.group(1).strip().upper()

product = next(

(item for item in belief.get("products", [])

if item["asin"].upper() == target),

None

)

if product is None:

return {"page_type": "unknown", "target": target}

return {

"page_type": "product",

"product": product,

"expected_controls": ["Buy Now"]

}

def readout_observation(predicted_belief, action):

product = predicted_belief.get("product")

if not product:

return "The selected product could not be matched to a product in the current listing."

return (

f"Product page for {product[’title’]}. "

f"Listed price: {product[’price’]}. "

"A Buy Now control is expected on the product page."

)

</program>

<prediction source="code"/>

Figure 16: Continuation of the example in Figure 15.

⬇

You are classifying world-model text predictions from interactive agent rollouts. Assign each prediction to one of the five forms below based on its dominant organization, without judging whether the prediction is accurate or whether the action succeeds.

1. Full next state

Continuous prose describing the resulting state of the environment after the action, such as what objects or pages are present, their properties, or the information now available.

2. State changes

Continuous prose focusing on what the action changed, accomplished, or failed to change, while omitting unchanged background details.

3. Structured facts

Information organized primarily in an explicit structured layout, such as bulleted or numbered lists, tables, or key-value fields about relevant objects, attributes, and relations.

4. Task-relevant summary

Continuous prose organized around what the outcome means for the task, such as which task requirements are met or unmet, what progress has been made, or whether the available evidence answers the question.

5. Mixed / new form

A prediction in which two or more forms above make equally substantial contributions with no single dominant organization, or that uses a new form not covered above.

Classification rules:

- If an explicit list, table, or key-value layout dominates the prediction, classify it as Structured facts even if individual entries mention changes or task progress.

- Otherwise, classify the prediction according to its main prose organization: describing the resulting state (Full next state), reporting what changed (State changes), or explaining task progress and requirements (Task-relevant summary).

- Classify by dominant organization rather than isolated remarks. For example, a brief introductory sentence before a list does not make it Mixed / new form, and a short remark on task requirements at the end of a full state description or a change report does not make it Task-relevant summary.

- Stating a useful fact from the observation still counts as Full next state unless the prediction explicitly explains how the outcome satisfies or leaves unresolved the requirements of the task.

- Use Mixed / new form only when multiple forms are equally substantial and none clearly dominates.

Return the chosen category and a one-sentence justification for each prediction.

Figure 17: Prompt used by GPT-6 Luna to classify world-model text predictions in Figure 5.

⬇

Task: Find me machine wash men’s dress shirts with cotton spandex, classic fit, short sleeve with color: estate blue, and size: large tall, and price lower than 70.00 dollars

(*Starting context: the search results list B07HRFSNL4 at $16.05 to $40.98.*)

⬇

Thought: B07HRFSNL4 seems to be a men’s shirt within the desired price range. Let’s click on it to see more options.

Action: click[b07hrfsnl4]

<prediction source="text">

The results listing has been replaced by the detail page for B07HRFSNL4. Its variants and price components are displayed, along with "Buy Now." No variant appears selected.

</prediction>

Decision: KEEP

(*Actual observation (shortened)*)

… [SEP] ’size’ [SEP] … [SEP] ’large tall’ [SEP] … [SEP] ’color’ [SEP] … [SEP] ’estate blue’ [SEP] … [SEP] ’Price: $16.05 to $40.98’ [SEP] … [SEP] ’Buy Now’

⬇

Thought: The item has the size "large tall" and color "estate blue" available. These match the given requirements.

Action: click[large tall]

<prediction source="text">

- Product: Nautica Men’s Solid Crew Neck Short-Sleeve Pocket T-Shirt

- Price: $16.05 to $40.98

- Size options include: "large tall"

- Color options include: "estate blue"

- Selection status: no selected size or color is indicated

</prediction>

Decision: KEEP

(*Actual observation: identical page text to Step 1, with no visible selection marker.*)

⬇

Thought: Now I need to click on the color "estate blue" from the list of available colors.

Action: click[estate blue]

<prediction source="text">

The action produced no visible change or confirmation: "large tall" and "estate blue" remain listed as options, but neither is visibly marked as selected. The displayed product is a Nautica short-sleeve pocket T-shirt; its price range is below $70, but the feedback does not confirm the required material or classic fit.

</prediction>

Decision: KEEP

(*Actual observation: identical page text to Step 2, with no visible selection marker.*)

⬇

Thought: I have selected the specified size and color. The price is within the budget, so I can proceed to finalize the purchase.

Action: click[buy now]

<prediction source="text">

The order result names both selected options: **estate blue** and **large tall**. The product shown was listed at **$16.05 to $40.98**, below the task’s $70 limit. Its title identifies a short-sleeve pocket T-shirt, but does not establish that it meets the task’s cotton-spandex or classic-fit requirements. The result confirms the order was processed.

</prediction>

Decision: KEEP

(*Actual observation (shortened)*)

… [SEP] Purchased [SEP] asin [SEP] B07HRFSNL4 [SEP] options [SEP] {"color": "estate blue", "size": "large tall"} [SEP] … [SEP] Your score (min 0.0, max 1.0) [SEP] 1.0 [SEP] …

Figure 18: Four consecutive steps from a WebShop joint rollout, showing world-model predictions, agent decisions, and actual environment feedback.
