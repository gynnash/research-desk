---
schema_version: 1
kind: original_snapshot
title: 'OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents'
source_id: paper-59128ba1-8739-4c05-8e0e-e13ebe3618e0
source: arXiv
authors:
- Zhang, Yaoyin
- Tu, Chongjun
- Wang, Zhibo
- Cheng, Wei
- Li, Shuang
- Zou, Difan
- Yu, Gang
published_at: '2026-12-08'
source_version: v2
topics:
- world-model
source_url: https://arxiv.org/abs/2612.13675v2
captured_at: '2026-12-14T16:10:04.504534+00:00'
content_sha256: 484bb3c8e1e1e25f8751327aadefc8cad0c0e41ac6c19a734d790fc2067f41ed
coverage: full_text
research_coverage: full_text
---

# OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.13675v2)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.13675v2)；响应 SHA-256：`86cb058339d7296db8e99caffe7b2debfb3d78b41678db0d39fd8d51bf1cb305`；抓取时间：2026-12-14T16:08:57.550466+00:00。
- [text/html](https://arxiv.org/html/2612.13675v2)；响应 SHA-256：`c462e64ff34426e94d2f2bf9e3718ab6eaafdafe84abeb2320a7c44ee1a600d4`；抓取时间：2026-12-14T16:09:16.599319+00:00。

## 抽取正文

### S1 · OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents

[原文定位](https://arxiv.org/html/2612.13675v2)

Yaoyin Zhang

Affiliation: StepFun

Affiliation: Fudan University

Chongjun Tu

Affiliation: Fudan University

Zhibo Wang

Affiliation: StepFun

Wei Cheng

Affiliation: StepFun

Shuang Li

Affiliation: StepFun

Difan Zou

Affiliation: University of Hong Kong Project Page Code Models: ALFWorld-7B | WebShop-7B

Gang Yu

Affiliation: StepFun

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.13675v2#abstract1)

As agents built on foundation models take on complex interactive tasks, getting more supervision out of a limited number of environment interactions has become important for reinforcement learning (RL) of such agents. Auxiliary environment-prediction methods often train the agent to reconstruct the next textual observation, so their targets carry redundant feedback and cover only one transition of a long-horizon task. We propose OSCP (Ordered State-Change Prediction), an auxiliary prediction method for RL of foundation model agents. In each policy update iteration, OSCP reuses the rollouts collected by the current policy, extracts task-relevant state changes from successful trajectories, and orders them in time to form auxiliary prediction targets. At multiple interaction steps, the interaction history and a prediction instruction form an auxiliary query, and the ordered state changes from that step until successful task termination serve as its target. The shared policy model learns to predict these targets with an autoregressive cross-entropy loss that is optimized jointly with the RL objective, so action learning also receives supervision from multi-step state evolution. With Qwen2.5-7B-Instruct, OSCP reaches average task success rates of 84.6% on ALFWorld and 73.9% on WebShop, outperforming GRPO by 9.5 and 5.8 percentage points and PaW by 6.5 and 3.4 percentage points, respectively. On ScienceWorld, it needs 40.6% fewer collected rollouts than GRPO to reach a 40% training success rate. OSCP requires no additional environment interaction or separate world model, and it adds no inference-time cost.

††footnotetext: † Project leads. ‡ Corresponding authors.

Figure 1: Auxiliary Prediction Targets. In this shopping example, next-observation prediction covers one transition and includes incidental content. FullStates predicts complete future snapshots in the same task-relevant representation as OSCP and repeats unchanged state information. OSCP predicts only the task-relevant changes, in temporal order.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.13675v2#S1)

Figure 2: Overview of OSCP (based on GRPO). The policy collects online rollouts, and all of them are used to compute the GRPO loss \mathcal{L}_{\mathrm{GRPO}} . OSCP builds auxiliary samples from the successful rollouts. At multiple steps of each successful trajectory, it combines the history observed so far with a prediction instruction to form a query. The target of each query is the sequence of ordered task-relevant state changes from that step until the task succeeds. The same policy model learns to predict this target with a teacher-forced cross-entropy loss \mathcal{L}_{\mathrm{OSCP}} computed only on the target tokens. The policy minimizes \mathcal{L}_{\mathrm{GRPO}}+\lambda\mathcal{L}_{\mathrm{OSCP}} and generates actions directly at inference.

As agents built on foundation models become increasingly capable of solving complex, multi-step tasks [51], they have been widely applied to web interaction (e.g., Mind2Web [14] and WebPilot [72]), agentic coding (e.g., SWE-agent [61] and MetaGPT [27]), and scientific discovery (e.g., The AI Scientist [36] and The AI Scientist-v2 [59]). Most reinforcement learning (RL) methods for such agents, however, optimize the policy mainly from a scalar reward received at the end of a trajectory. Intermediate observations serve as context for later actions, but the objective never asks the policy to anticipate how the environment changes during interaction. Extracting additional learning signals from existing interaction experience and incorporating them into policy optimization is therefore an important direction for improving agentic RL, particularly when interactions are limited.

Prior work has mainly explored two ways to obtain more supervision from interaction experience. The first refines reward and credit assignment within the original RL objective, converting trajectory-level rewards into finer-grained step-level rewards or advantages. For example, process reward models [12, 57] and step-level credit assignment methods [18, 33] estimate how much intermediate steps contribute to the final task outcome or how informative they are. The second adds auxiliary learning objectives alongside policy optimization to extract supervision beyond the outcome reward. Some of these methods train a separate world model of environment dynamics and use it for planning or experience synthesis [8, 15], while others build auxiliary prediction losses directly from environment feedback in online trajectories and use them to further train the policy model [47, 37].

Although prior work has introduced auxiliary prediction objectives to further exploit interaction experience, these methods still face challenges in complex, long-horizon tasks, and the challenges come from how their prediction targets are designed. First, directly predicting raw environment observations requires the model to reproduce large amounts of feedback text, much of which is unchanged or irrelevant to the task. As illustrated in Fig. 1, a product page mixes the selected product and its options with promotions, recommendations, and navigation elements. Second, methods that co-train the policy with next-observation prediction, such as ECHO [47] and PaW (Policy and World modeling co-training) [37], mainly supervise the local environment change caused by the current action. In an ALFWorld object-placement task, for instance, predicting the observation after opening a receptacle says nothing about placing the object or closing the receptacle afterward. Extending the target to a sequence of complete future states in a task-relevant representation covers these later steps, but it repeats unchanged information at every step (Fig. 1), which lengthens the target and makes it harder to predict. We therefore look for a target that keeps the ordered task-relevant changes along a successful continuation without reconstructing a complete snapshot at every step.

To this end, we propose OSCP, an auxiliary ordered state-change prediction method for RL of foundation model agents. We use the structured state snapshots provided by the environment to identify task-relevant entities, extract their changes between adjacent steps of successful online trajectories, together with environment-acknowledged interaction events in ScienceWorld, and arrange these changes in their original order as sequences of future state changes. At multiple steps of each successful trajectory, we combine the interaction history up to that step, which consists of the task instruction, previous policy responses, and environment observations, with a dedicated prediction instruction to form an auxiliary query. The target of the query is the sequence of ordered task-relevant state changes from that step until the task succeeds. We train the shared policy model to generate this target with a cross-entropy loss and optimize this auxiliary loss jointly with the RL loss, so the parameters that generate actions are also trained to anticipate how the environment evolves after them. Because OSCP reuses the policy model and the online rollouts, it needs no additional environment interaction or separate world model, and it adds no inference overhead.

Our main contributions are summarized as follows:

•

A new auxiliary prediction objective. We propose Ordered State-Change Prediction, which uses the task-relevant state changes observed in successful trajectories from the current interaction step until successful task termination. It gives foundation model agents supervision on multi-step state evolution while omitting state information that stays unchanged.

•

The OSCP method. OSCP builds these targets from the rollouts of each policy update, using environment-side structured states, and trains the shared policy on them jointly with the RL objective (Fig. 2).

•

Consistent gains across benchmarks, base models, and RL algorithms. With GRPO on ALFWorld, WebShop, and ScienceWorld, OSCP improves overall task performance with both Qwen2.5-7B-Instruct and Qwen3-8B. With Qwen2.5-7B-Instruct, it raises the ALFWorld success rate over GRPO and PaW by 9.5 and 6.5 percentage points, respectively; with Qwen3-8B, it raises the ScienceWorld success rate over GRPO and PaW by 10.6 and 7.8 percentage points. OSCP also improves GiGPO and PPO. It needs 40.6% fewer collected rollouts than GRPO to reach a 40% training success rate on ScienceWorld, and adds only marginal training overhead.

### S4 · 2.1 Policy Learning and Credit Assignment

[原文定位](https://arxiv.org/html/2612.13675v2#S2.SS1)

ReAct interleaves reasoning and acting [66], while Reflexion and hindsight trajectory rewriting reuse experience through verbal reflections and in-context memories [45, 28]. FireAct and AgentTuning fine-tune models on teacher-generated trajectories [6, 68], and AgentGym supports interactive training across environments [56]. PPO, RLOO, and GRPO learn from returns with different advantage estimators [42, 2, 44]; Search-R1 and ZeroSearch train search using real and simulated retrieval feedback, respectively [31, 48].

For credit assignment, Hindsight Credit Assignment reweights actions by their likelihood of producing an outcome [26], process reward models learn step-level evaluators [12, 57], and Agent Lightning assigns the episode return to each model call in its current implementation [39]. GiGPO groups identical anchor states for step-level advantages [18]; ProxMO combines success-aware gradient modulation with semantic-proximity baselines [17]; EMPG modulates step-level advantages by step-wise policy entropy and adds a future-clarity bonus [50]. BEACON, InfoPO, and T2SPO derive signals from milestones, feedback’s counterfactual influence on subsequent actions, and estimated distance to success, respectively [54, 33, 69]. OSCP complements these approaches: it keeps the base reward and advantage computation, adds state-change supervision from the same rollouts, and can therefore be combined with different RL algorithms (Sec. 4.3).

### S5 · 2.2 Auxiliary Objectives

[原文定位](https://arxiv.org/html/2612.13675v2#S2.SS2)

World Models can train a policy inside its learned model, and Dreamer learns behaviors from imagined latent rollouts [22, 23, 24]; Dynalang predicts future language and visual representations [34]. In text-based games, Worldformer predicts knowledge-graph differences between consecutive states [3], and GATA learns dynamic belief graphs [1]. RAP, WebDreamer, WMA, and Imagine-then-Plan simulate future states or differences for inference-time planning, and Imagine-then-Plan also uses imagined lookahead to guide RL-based policy training [25, 20, 5, 35]; WebEvolver, DreamGym, and DynaWeb synthesize transitions or rollouts for training [16, 8, 15]. Like Worldformer, OSCP predicts changes rather than complete states, but it uses them to supervise the policy over the whole successful continuation, without a separate world model or inference-time planning.

Prediction can also directly supervise the policy. DyMo jointly learns one-step tool-state prediction and tool calling [21]; Early Experience uses exploratory next states as offline supervision [70]; RWML rewards accurate next-state simulations [67]. ECHO, PaW, and EnvRL add next-feedback or next-observation prediction to online RL [47, 37, 53]. PaW uses a noise-tolerant loss, and EnvRL adds inverse dynamics. AAWM synthesizes world-modeling targets from transition evidence retrieved according to the agent’s decision needs [4]. Internalizing the Future trains prospective rollout and success prediction through mid-training, supervised fine-tuning, and RL, and uses this foresight at inference [71]. Compared with one-step observation-prediction objectives, OSCP supervises ordered task-relevant state changes until successful termination without repeatedly reconstructing unchanged content.

Other supervision exploits outcomes and temporal structure. Self-imitation learning reproduces past actions whose returns exceeded the value estimate [40], Decision Transformer uses return-conditioned sequence modeling [7], and SDAR, OPID, and SEED provide on-policy distillation conditioned on retrieved or hindsight skills [38, 62, 55]. UNREAL’s pixel-control and reward-prediction tasks [29] and terminal prediction [32] supply auxiliary representation-learning signals. SPR predicts latent states several steps ahead [43], multi-token prediction supervises future tokens [19], ACT and Diffusion Policy predict action chunks [73, 11], and Speculate While You Reason predicts the next tool call [30]. OSCP instead predicts state changes along successful continuations to train the shared policy, and its horizon ablation supports extending this supervision to successful termination (Sec. 4.5).

Related visual work spans task-aligned image edits for multimodal reasoning [58], vector-graphic and animation generation [64, 63], multi-view 3D texturing and human-centric neural rendering [10, 9], and fine-grained video-motion understanding [49]. OSCP addresses a complementary setting by using task-relevant state changes as auxiliary supervision for interactive policy learning.

### S6 · 3 Method

[原文定位](https://arxiv.org/html/2612.13675v2#S3)

We propose OSCP (Ordered State-Change Prediction), which provides auxiliary supervision for action selection by learning the multi-step state evolution that leads to task success. Instead of reconstructing raw next observations, OSCP builds task-relevant ordered state-change sequences from successful trajectories. At multiple interaction steps, the policy learns to predict the changes from that step until successful termination, conditioned on the observed history. As illustrated in Fig. 2, we add this prediction to policy learning as an auxiliary objective:

\mathcal{L}(\theta)=\mathcal{L}_{\mathrm{RL}}(\theta)+\lambda\mathcal{L}_{\mathrm{OSCP}}(\theta).

(1)

The policy loss improves action selection using task returns, the auxiliary loss trains the same parameters to predict the subsequent state changes from the observed history, and \lambda sets the weight of the auxiliary loss.

### S7 · Sequential decision-making.

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS1.SSS0.Px1)

We consider the sequential interaction between an agent and an environment under a task g . At step t , the policy \pi_{\theta} generates a response u_{t}\sim\pi_{\theta}(\cdot\mid h_{t}) conditioned on the task information and the cumulative history h_{t}=(g,o_{0},u_{0},\ldots,u_{t-1},o_{t}) , where o_{t} is the environment observation and u_{t} is the policy response, from which the environment adapter extracts the executed action. The environment then returns feedback o_{t+1}\sim P(\cdot\mid h_{t},u_{t}) , and the history becomes h_{t+1}=(h_{t},u_{t},o_{t+1}) . Each episode yields a trajectory \tau=(o_{0},u_{0},o_{1},\ldots,u_{T-1},o_{T}) . We denote by s_{t} the underlying environment state at step t ; it is not fully revealed by o_{t} and is accessible only through the environment interface.

We focus on settings where learning relies mainly on task-level rewards. Denoting the return of a trajectory by R(\tau) , the objective of policy learning is

J(\theta)=\mathbb{E}_{g,\tau\sim(\pi_{\theta},P)}[R(\tau)].

(2)

The return is determined by task success or by a task score provided by the environment. We write \operatorname{Success}(\tau)\in\{0,1\} for the environment’s success judgment, which later selects the data for auxiliary supervision.

### S8 · Policy optimization.

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS1.SSS0.Px2)

We describe OSCP on top of GRPO [44], which needs no separate value network. For each task, the behavior policy \pi_{\theta_{\mathrm{old}}} samples a group of G trajectories \mathcal{G}=\{\tau_{i}\}_{i=1}^{G} , and the group-relative advantage is computed from the returns within the group:

\widehat{A}_{i}=\frac{R(\tau_{i})-\mu_{\mathcal{G}}}{\sigma_{\mathcal{G}}+\eta},

(3)

where \mu_{\mathcal{G}} and \sigma_{\mathcal{G}} are the mean and standard deviation of the returns in \mathcal{G} , and \eta>0 is a small constant for numerical stability. We define the probability ratio between the current and old policies at the level of interaction responses:

\rho_{i,t}(\theta)=\frac{\pi_{\theta}(u_{i,t}\mid h_{i,t})}{\pi_{\theta_{\mathrm{old}}}(u_{i,t}\mid h_{i,t})}.

(4)

The clipped policy loss of GRPO can then be written as

\mathcal{L}_{\mathrm{clip}}(\theta)=-\sum_{i=1}^{G}\sum_{t=0}^{T_{i}-1}\frac{\min\!\{\rho_{i,t}\widehat{A}_{i},\,\bar{\rho}_{i,t}\widehat{A}_{i}\}}{GT_{i}},

(5)

where \rho_{i,t}=\rho_{i,t}(\theta) , \bar{\rho}_{i,t}=\operatorname{clip}(\rho_{i,t},1-\epsilon,1+\epsilon) , T_{i} is the trajectory length, and \epsilon is the clipping threshold. Below, \mathcal{L}_{\mathrm{GRPO}} denotes the full loss including the regularization terms of the base training recipe; in practice, we follow its token-level probability ratios and masking.

Under trajectory-level rewards, all responses in a trajectory share the same relative advantage \widehat{A}_{i} . This signal evaluates the trajectory as a whole but does not directly supervise how the environment evolves during interaction. OSCP uses the temporal information in existing trajectories to add a state-change prediction objective to policy training.

Figure 3: Training Pipelines of GRPO, GRPO + PaW, and GRPO + OSCP. (a) GRPO updates the policy with group-relative advantages computed from trajectory-level rewards. (b) GRPO + PaW adds an auxiliary loss on entropy-selected transitions from all rollouts, predicting the next observation from the interaction history and the current action. (c) GRPO + OSCP adds an auxiliary loss on successful trajectories. At multiple steps, it combines the observed history with a prediction instruction to form a query. The target of the query is the sequence of ordered task-relevant state changes from that step until successful termination, and the policy is trained to generate this target with a teacher-forced cross-entropy loss. All three methods compute the GRPO loss on all on-policy rollouts. In (b) and (c), the auxiliary loss trains the same policy model together with the GRPO loss.

### S9 · Task-relevant state representation.

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS2.SSS0.Px1)

After each round of online interaction, we construct prediction targets from successful trajectories. To focus supervision on task-relevant environment information, we map the underlying state s_{t} to a set of task-relevant structured facts

F_{t}=\phi_{e}(s_{t};\xi_{g}),

(6)

where e indexes the environment, \xi_{g} is the task context available to the label constructor (the task specification in ALFWorld and the native goal objects in ScienceWorld; WebShop uses no task-goal metadata), and \phi_{e} is a predefined projection for environment e .

### S10 · Ordered state changes.

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS2.SSS0.Px2)

We encode the task-relevant change at step t with a state-change operator \delta_{t}=\Delta_{e}(F_{t},F_{t+1};r_{\tau},t) , where r_{\tau} is the recorded episode, including interaction messages, captured states, and transition metadata. We organize the remaining continuation of a history h_{t} in a successful trajectory \tau of length T into the auxiliary target

Y_{t}^{\tau}=\operatorname{Serialize}\bigl(\operatorname{Events}[\delta_{t},\ldots,\delta_{T-1}]\bigr),

(7)

where \operatorname{Events} drops the steps with no recorded change and keeps the remaining changes in the order in which they occurred, and \operatorname{Serialize} writes them as a JSON list. For a task that asks the agent to put a cool apple on the countertop, the target from the first step lists, in order, picking up, cooling, and placing the apple. The target covers the evolution from step t through the last transition T-1 , so its length varies with the actual continuation. The order is defined across interaction steps; facts listed within one step carry no order. Keeping this order makes the target describe how the task progresses rather than only where it ends: a net difference between F_{t} and F_{T} would cancel changes that are later reversed, and an unordered set of changes would lose which change precedes which. Compared with a raw-observation target, it covers multiple steps without repeatedly reconstructing unchanged or task-irrelevant content (Fig. 1). Section 4.5 compares it with a net-difference target and with the same changes in a fixed non-temporal order.

### S11 · Instantiation in the three environments.

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS2.SSS0.Px3)

In all three environments, \phi_{e} and \Delta_{e} are deterministic programs over the state interface that the environment already exposes and the recorded interaction, so target construction needs no learned model or per-trajectory annotation. In ALFWorld, \phi_{e} reads the TextWorld [13] facts and keeps the physical predicates (holding, receptacle membership, clean, hot, cool, opened, and toggled on) that involve an instance of the object or receptacle class named in the task specification. In WebShop, \phi_{e} reads the session state and records the active product, its selected options, and whether it has been purchased. In ScienceWorld, \phi_{e} keeps the physical facts of the entities bound by the native goal objects. \Delta_{e} keeps a changed fact only when the observations up to that transition have named its entity unambiguously, and it separately extracts environment-acknowledged focus, reading, temperature-measurement, and open, close, activate, or deactivate events from the executed action and its feedback, dropping repeated reports of an unchanged state. Environment-side states and r_{\tau} are used only to build labels; the auxiliary query contains only the observed history.

### S12 · Prediction samples.

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS3.SSS0.Px1)

We take multiple interaction steps in each successful trajectory as prediction starting points, so that every target describes a continuation that actually ends in task completion. For a starting point t , the cumulative history h_{t} is combined with a dedicated prediction instruction I_{\mathrm{trace}} into an auxiliary query

q_{t}=\operatorname{Format}(h_{t},I_{\mathrm{trace}}),

(8)

where \operatorname{Format} combines the observed interaction history with the prediction instruction using the policy model’s chat template. The same policy model is trained to predict Y_{t}^{\tau} from q_{t} with teacher forcing. We construct candidates from successful trajectories with complete, consistent state records and select at most M eligible samples per iteration.

Algorithm 1 OSCP Training Algorithm.

1:

Policy \theta , group size G , weight \lambda , budget M

2:

for each training iteration do

3:

\theta_{\mathrm{old}}\leftarrow\theta

4:

Collect \mathcal{D} with \pi_{\theta_{\mathrm{old}}} : G rollouts per task

5:

Compute advantages and \mathcal{L}_{\mathrm{GRPO}}(\theta)

6:

\mathcal{S}\leftarrow\{\tau\in\mathcal{D}:\operatorname{Success}(\tau)=1\}

7:

Build \mathcal{Q}_{\mathrm{cand}}=\{(q_{t},Y_{t}^{\tau})\} from \mathcal{S}

8:

Weight candidates (Eq. 9) and sample |\mathcal{Q}|\leq M

9:

Compute \mathcal{L}_{\mathrm{OSCP}}(\theta) ; set to 0 if \mathcal{Q}=\varnothing

10:

Update \theta to minimize \mathcal{L}_{\mathrm{GRPO}}+\lambda\mathcal{L}_{\mathrm{OSCP}}

11:

end for

### S13 · Auxiliary loss.

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS3.SSS0.Px2)

To balance rollout groups that contain different numbers of usable successful trajectories, let m_{k} be the number of successful trajectories contributing samples in the k -th group and k(i) the group of sample i . The weight of sample i is

w_{i}=\frac{m_{k(i)}^{-1}}{\frac{1}{N}\sum_{j=1}^{N}m_{k(j)}^{-1}},

(9)

where N is the number of candidate samples. The weight keeps tasks that the policy already solves in most rollouts from dominating the auxiliary batch. With y_{i,\ell} denoting the \ell -th target token of sample i and p_{\theta} the next-token distribution of the shared policy, the loss on an auxiliary batch \mathcal{B} is

\mathcal{L}_{\mathrm{OSCP}}(\theta)=-\mathbb{E}_{\mathcal{B}}\!\left[\frac{\sum_{i\in\mathcal{B},\ell}w_{i}c_{i,\ell}\log p_{i,\ell}}{\sum_{i\in\mathcal{B},\ell}c_{i,\ell}}\right],

(10)

where p_{i,\ell}=p_{\theta}(y_{i,\ell}\mid q_{i},y_{i,<\ell}) and c_{i,\ell} selects the target tokens and the end-of-sequence token. The loss covers only state-change tokens and never action tokens, so OSCP does not imitate successful actions and affects action selection only through the shared parameters.

Table 1: Performance Comparison across Benchmarks. ALFWorld: success rates (%) on 134 unseen tasks. ScienceWorld and WebShop: mean scores and success rates (%). ScienceWorld scores retain their original range of [-100,100] . Results are grouped by base model; bold marks the best value in each column within a group.

Type

Method

ALFWorld \uparrow

ScienceWorld \uparrow

WebShop \uparrow

Pick

Look

Clean

Heat

Cool

Pick2

Overall

Score

Succ.

Score

Succ.

Base: Qwen2.5-7B-Instruct

Prompting

Direct Prompt

29.2

22.2

3.2

8.7

4.8

17.6

13.4

-31.3

4.0

0.1

0.0

Prompting

ReAct

75.0

72.2

58.1

43.5

61.9

0.0

53.7

-9.3

6.0

3.4

0.6

Prompting

Reflexion

87.5

61.1

58.1

47.8

52.4

5.9

54.5

-2.9

9.5

0.6

0.6

RL Training

GRPO

79.2

63.0

73.1

78.3

81.0

74.5

75.1

40.0

54.0

78.5

68.1

RL Training

GRPO + PaW

79.2

81.5

83.9

75.4

77.8

66.7

78.1

40.4

61.7

84.5

70.5

RL Training

GRPO + OSCP (Ours)

80.6

88.9

91.4

81.2

92.1

68.6

\mathbf{84.6}

43.9

64.3

85.1

73.9

Base: Qwen3-8B

Prompting

Direct Prompt

8.3

22.2

9.7

4.3

0.0

11.8

9.0

-14.9

7.0

32.1

9.6

Prompting

ReAct

4.2

16.7

0.0

4.3

0.0

5.9

4.5

0.6

1.5

22.0

3.0

Prompting

Reflexion

25.0

44.4

41.9

34.8

38.1

23.5

35.1

-1.4

6.0

21.9

10.8

RL Training

GRPO

95.8

100.0

94.6

97.1

96.8

98.0

96.8

49.8

61.2

81.9

73.9

RL Training

GRPO + PaW

95.8

100.0

98.9

97.1

93.7

98.0

97.3

54.9

64.0

83.1

77.1

RL Training

GRPO + OSCP (Ours)

95.8

100.0

98.9

94.2

100.0

96.1

97.5

62.1

71.8

87.8

79.3

### S14 · 3.4 Training and Inference

[原文定位](https://arxiv.org/html/2612.13675v2#S3.SS4)

Algorithm 1 summarizes the training procedure, and Fig. 3 contrasts it with GRPO and PaW. In each iteration, we collect rollouts with the current policy, compute the policy loss on all of them following the base RL recipe, build state-change supervision from the successful continuations, and update the shared model to optimize Eq. 1 with \lambda=0.01 by default. If no valid auxiliary sample exists in an iteration, we set \mathcal{L}_{\mathrm{OSCP}}=0 . The auxiliary loss shapes action generation through the shared parameters. At inference, the agent generates actions from h_{t} with the normal action prompt, without auxiliary queries, structured states, or future prediction, so OSCP adds no inference overhead.

### S15 · 4 Experiments

[原文定位](https://arxiv.org/html/2612.13675v2#S4)

We test whether ordered state-change supervision improves agent performance, whether the gains carry over to other base models and RL algorithms, and how its design choices affect performance.

### S16 · Environments and metrics.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS1.SSS0.Px1)

Following BEACON [54], we evaluate on ALFWorld [46], where the agent navigates a household and manipulates objects; WebShop [65], where it searches for and buys products that satisfy user constraints; and ScienceWorld [52], where it conducts virtual scientific experiments. All three require sequences of dependent decisions but differ in task structure and environment dynamics. For ALFWorld, we report the success rates of six task types and the overall success rate on the 134 tasks of the unseen split. We report scores and success rates on the 500-task evaluation set for WebShop and the 200-task evaluation set for ScienceWorld. WebShop scores are rescaled to 0–100. Results for the main RL comparisons are averaged over independent training runs.

### S17 · Baselines and implementation.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS1.SSS0.Px2)

We use Qwen2.5-7B-Instruct [41] and Qwen3-8B [60] and compare GRPO [44], GRPO + PaW [37], and GRPO + OSCP, with PaW as the auxiliary environment-prediction baseline on the shared policy. For both models, we also report the training-free Direct Prompt, ReAct [66], and Reflexion [45]. Prompting baselines use their own prompts and decoding settings; Reflexion allows up to three attempts, stops at the first success, and reports the last attempt. The cross-algorithm experiments also use GiGPO [18] and PPO [42]. Unless otherwise specified, OSCP uses the Full horizon, \lambda=0.01 , and at most M=128 auxiliary samples per iteration; queries longer than 8,192 tokens or targets longer than 1,024 tokens are discarded. Models are evaluated at the final checkpoint of a predefined training budget. The appendix provides further training, implementation, and state-projection details (Appendices A, B and C).

### S18 · 4.2 Main Results

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS2)

As shown in Tab. 1, with Qwen2.5-7B-Instruct, OSCP raises the overall ALFWorld success rate from 75.1% for GRPO and 78.1% for PaW to 84.6%, including gains of 25.9 and 11.1 points over GRPO on Look and Cool, although GRPO remains better on Pick2. On WebShop, OSCP improves the score and success rate over GRPO by 6.6 and 5.8 points and over PaW by 0.6 and 3.4 points, respectively. On ScienceWorld, it exceeds GRPO by 3.9 and 10.3 points and PaW by 3.5 and 2.6 points in score and success rate, respectively. With Qwen3-8B, OSCP has the best score and success rate on both ScienceWorld (62.1 and 71.8%) and WebShop (87.8 and 79.3%). On ALFWorld, Qwen3-8B reaches overall success rates of 96.8%, 97.3%, and 97.5% with GRPO, PaW, and OSCP, respectively; because all three methods are close to the ceiling, the gain of OSCP there is smaller than on the other two benchmarks.

### S19 · 4.3 Generalization across RL Algorithms

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS3)

Table 2: Comparison across RL Algorithms. ALFWorld success rates (%) with Qwen2.5-7B-Instruct. Bold marks the best result per row.

RL Algorithm

Base

+ PaW

+ OSCP

GRPO

75.1

78.1

\mathbf{84.6}

GiGPO

90.3

91.8

92.5

PPO

66.4

71.6

76.9

Tab. 2 compares GiGPO and PPO with and without OSCP. OSCP raises GiGPO from 90.3% to 92.5% and PPO from 66.4% to 76.9%, and it outperforms the corresponding PaW variants by 0.7 and 5.3 points, respectively. With GRPO included, OSCP gives the best result under all three algorithms.

### S20 · Sample efficiency.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS4.SSS0.Px1)

We compare the training success curves of OSCP and GRPO on ScienceWorld with Qwen2.5-7B-Instruct (Fig. 4). Both methods collect 128 rollouts per update. We apply an 11-update trailing moving average to each run, average across runs, and count a training success threshold as reached at the first update where the averaged curve has stayed at or above it for five consecutive updates. At 40%, OSCP reaches it at update 79 and GRPO at update 133, i.e., 10,112 vs. 17,024 collected rollouts, 40.6% fewer samples for OSCP. The gap holds at 30% (64 vs. 99 updates, 35.4% fewer) and 50% (97 vs. 156 updates, 37.8% fewer). Over updates 1–150, the mean unsmoothed training success, a normalized area under the curve, is 0.392 for OSCP and 0.245 for GRPO.

Figure 4: Training Sample Efficiency on ScienceWorld. Training success of OSCP and GRPO, averaged over three seeds. Dark and light curves show smoothed and unsmoothed means, respectively; markers indicate threshold attainment.

Figure 5: Training-Time Overhead on WebShop. (a) Mean iteration time. (b) Auxiliary batch-construction and update times. Markers show individual seed means.

Table 3: Prediction-Target and Trajectory-Source Ablations. ALFWorld success rates (%). Traj. is the trajectory source of the auxiliary targets; RL uses all rollouts in every setting.

Setting

Auxiliary Target

Traj.

Succ.

GRPO (base)

—

—

75.1

GRPO + PaW

Next observation

All

78.1

GRPO + FullStates

Full future snapshots

Success

74.6

GRPO + Failures

Ordered changes

All

76.1

GRPO + OSCP

Ordered changes

Success

84.6

Table 4: State-Change Ordering Ablation. ALFWorld success rates (%). All variants use successful trajectories; only the auxiliary target and its instruction vary.

Setting

Auxiliary Target

Succ.

GRPO (base)

—

75.1

GRPO + Net

Net change from F_{t} to F_{T}

76.4

GRPO + Canon

Per-step changes, text order

79.1

GRPO + OSCP

Per-step changes, temporal order

84.6

Figure 6: Effect of Prediction Horizon. ALFWorld success rates (%) with Qwen2.5-7B-Instruct. The prediction horizon H is measured in environment steps; Full extends to successful trajectory termination.

### S21 · Training cost.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS4.SSS0.Px2)

On WebShop with Qwen2.5-7B-Instruct and 8 H100 GPUs, auxiliary batch construction and the auxiliary update take 4.91 s and 6.04 s per recorded call on average, about 7% of the mean iteration time of OSCP (153.2 s). Even so, the mean OSCP iteration is 14.4% shorter than that of GRPO (178.9 s; Fig. 5). Rollout takes most of each iteration, and episodes that fail by exhausting the step limit are the longest to roll out. After the same number of updates, OSCP solves more training tasks and has fewer such episodes, so its rollout phase is shorter on average, and the saving more than covers the auxiliary cost.

### S22 · 4.5 Ablation Studies

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS5)

All ablations use Qwen2.5-7B-Instruct on ALFWorld. Each variant changes only the auxiliary target with its instruction, or the trajectories the target is built from; the RL branch always uses all rollouts. The sensitivity to the auxiliary weight \lambda is analyzed in Appendix E.

### S23 · Prediction target.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS5.SSS0.Px1)

We replace the ordered state-change target with FullStates, which predicts the complete snapshot sequence [F_{t+1},\ldots,F_{T}] in the same task-relevant representation and from the same successful trajectories. As shown in Tab. 3, GRPO + FullStates reaches 74.6%, below both GRPO (75.1%) and PaW (78.1%), while OSCP reaches 84.6%. An action changes only a few task-relevant facts, so consecutive snapshots largely overlap, much of a FullStates target copies the previous snapshot, and the changed facts make up a small part of the loss. Long continuations also give long snapshot sequences that can exceed the 1,024-token target limit and drop out of the auxiliary batch. OSCP writes only the changed facts and covers the whole continuation within the same budget.

### S24 · Ordering of state changes.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS5.SSS0.Px2)

We build two variants of the OSCP target from the same successful trajectories and train each with GRPO in the same way as OSCP. GRPO + Canon keeps every per-step change record of OSCP, each with its added and removed facts, but sorts the records by their serialized text, so the target contains the same changes and no longer says which change happens first. GRPO + Net replaces the sequence with a single record: the facts that hold in the final state F_{T} but not in the current state F_{t} , and the facts that hold in F_{t} but not in F_{T} . A change that is later undone cancels out. If the agent opens a fridge, takes out an apple, and closes the fridge again, Net records only that the apple is no longer in the fridge and that the agent holds it; the opening and closing disappear. As shown in Tab. 4, both variants beat GRPO, Canon by 4.0 points (79.1%) and Net by 1.3 points (76.4%), so information about future state changes helps the policy even without temporal order. Removing the order still costs accuracy: with the same change records, GRPO + Canon trails GRPO + OSCP by 5.5 points. ALFWorld subgoals depend on each other: an object must be held before it is cleaned, heated, or cooled, and transformed before it is placed. The temporal order says which change comes next, which Canon leaves the policy to infer. GRPO + Net loses the order and the intermediate changes and gains the least.

### S25 · Prediction horizon.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS5.SSS0.Px3)

We compare predicting the state changes within the next H\in\{1,3,5\} environment steps with the Full setting, keeping the instruction and sample eligibility fixed. H counts environment steps, including steps without a recorded change. As shown in Fig. 6, success rises with the horizon, from 71.4% at H=1 to 76.9% at H=3 , 79.1% at H=5 , and 84.6% under Full. H=1 is 3.7 points below GRPO. Steps that move the agent between locations change no tracked fact, so a one-step target often says little about how the task proceeds. Longer horizons reach the steps that pick up, transform, and place the object, and only Full always includes the final step that completes the task. The gain does not level off at H=5 : extending to Full adds another 5.5 points.

### S26 · Success filtering.

[原文定位](https://arxiv.org/html/2612.13675v2#S4.SS5.SSS0.Px4)

Adding failed trajectories to the auxiliary supervision, with targets that run to the observed end of each trajectory, (GRPO + Failures in Tab. 3) gives 76.1%, 8.5 points below success-only OSCP and 2.0 points below PaW. Because the RL branch is the same in both variants, the difference comes from the auxiliary targets. Failed continuations record repeated actions, wrong objects, and wandering until the step limit. Predicting them trains the shared parameters to anticipate continuations that do not complete the task. In groups with mixed outcomes, GRPO gives these trajectories negative advantages, while the auxiliary loss still trains the shared parameters to predict how they unfold. The variant still stays 1.0 point above GRPO, which suggests that failed continuations carry some useful information, but less than they cost.

### S27 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.13675v2#S5)

We presented OSCP, which supervises RL of foundation model agents by predicting the ordered task-relevant state changes from the observed history until successful termination. OSCP builds its targets from the environment-side structured states and interaction records of successful rollouts and trains them jointly with the policy through shared parameters, without additional environment interaction or inference-time computation. With GRPO, it improves over GRPO and PaW on ALFWorld, WebShop, and ScienceWorld for both base models. It also improves GiGPO and PPO, and on ScienceWorld it reaches target training success rates with fewer samples.

### S28 · Limitations and future work.

[原文定位](https://arxiv.org/html/2612.13675v2#S5.SS0.SSS0.Px1)

OSCP relies on an environment-specific projection \phi_{e} that turns the environment’s structured state into task-relevant facts. In our experiments, these projections read TextWorld facts (ALFWorld), the shopping session (WebShop), and the object tree together with the native goal objects and acknowledged events (ScienceWorld). Writing a projection requires knowledge of the environment’s state interface, and the method does not apply directly to environments that expose no structured state. In future work, we will extend OSCP to more agent environments, such as agentic coding and open-ended web browsing, and to more base models. We will also study projections that are learned, or extracted from observations by a language model, so that a hand-written state interface is no longer needed.

### S29 · References

[原文定位](https://arxiv.org/html/2612.13675v2#bib)

[1]

A. Adhikari, X. Yuan, M. Côté, M. Zelinka, M. Rondeau, R. Laroche, P. Poupart, J. Tang, A. Trischler, and W. Hamilton (2020)

Learning Dynamic Belief Graphs to Generalize on Text-Based Games.

In Advances in Neural Information Processing Systems, H. Larochelle, M. Ranzato, R. Hadsell, M.F. Balcan, and H. Lin (Eds.),

Vol. 33, pp. 3045–3057.

External Links: Link

Cited by: §2.2.

[2]

A. Ahmadian, C. Cremer, M. Gallé, M. Fadaee, J. Kreutzer, O. Pietquin, A. Üstün, and S. Hooker (2024)

Back to Basics: Revisiting REINFORCE-Style Optimization for Learning from Human Feedback in LLMs.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), L. Ku, A. Martins, and V. Srikumar (Eds.),

Bangkok, Thailand, pp. 12248–12267.

External Links: Link,

Document

Cited by: §2.1.

[3]

P. Ammanabrolu and M. Riedl (2021)

Learning Knowledge Graph-based World Models of Textual Environments.

In Advances in Neural Information Processing Systems, M. Ranzato, A. Beygelzimer, Y. Dauphin, P.S. Liang, and J. W. Vaughan (Eds.),

Vol. 34, pp. 3720–3731.

External Links: Link

Cited by: §2.2.

[4]

G. Cai, K. Yang, S. He, Y. Li, S. Yang, J. Lv, and L. Feng (2026)

Beyond Next-Observation Prediction: Agent-Authored World Modeling for Sequential Decision Making.

In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

Budapest, Hungary, pp. 13781–13800.

External Links: Document,

ISBN 979-8-89176-459-0,

Link

Cited by: §2.2.

[5]

H. Chae, N. Kim, K. Ong, M. Gwak, G. Song, J. Kim, S. Kim, D. Lee, and J. Yeo (2025)

Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation.

In International Conference on Learning Representations,

pp. 63707–63738.

External Links: Link

Cited by: §2.2.

[6]

B. Chen, C. Shu, E. Shareghi, N. Collier, K. Narasimhan, and S. Yao (2023)

FireAct: Toward Language Agent Fine-tuning.

Note: arXiv:2310.05915

External Links: 2310.05915,

Link

Cited by: §2.1.

[7]

L. Chen, K. Lu, A. Rajeswaran, K. Lee, A. Grover, M. Laskin, P. Abbeel, A. Srinivas, and I. Mordatch (2021)

Decision Transformer: Reinforcement Learning via Sequence Modeling.

In Advances in Neural Information Processing Systems, M. Ranzato, A. Beygelzimer, Y. Dauphin, P.S. Liang, and J. W. Vaughan (Eds.),

Vol. 34, pp. 15084–15097.

External Links: Link

Cited by: §2.2.

[8]

Z. Chen, Z. Zhao, K. Zhang, B. Liu, Q. Qi, Y. Wu, T. Kalluri, X. Cao, Y. Xiong, H. Tong, H. Yao, H. Li, J. Zhu, X. Li, D. Song, B. Li, J. E. Weston, and D. Huynh (2026)

Scaling Agent Learning via Experience Synthesis.

In International Conference on Learning Representations,

pp. 121394–121420.

External Links: Link

Cited by: §1,

§2.2.

[9]

W. Cheng, R. Chen, W. Yin, S. Fan, K. Chen, H. He, H. Luo, Z. Cai, J. Wang, Y. Gao, Z. Yu, Z. Lin, D. Ren, L. Yang, Z. Liu, C. C. Loy, C. Qian, W. Wu, D. Lin, B. Dai, and K. Lin (2023)

DNA-Rendering: A Diverse Neural Actor Repository for High-Fidelity Human-Centric Rendering.

In Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV),

External Links: Link

Cited by: §2.2.

[10]

W. Cheng, J. Mu, X. Zeng, X. Chen, A. Pang, C. Zhang, Z. Wang, B. Fu, G. Yu, Z. Liu, and L. Pan (2025)

MVPaint: Synchronized Multi-View Diffusion for Painting Anything 3D.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

External Links: Link

Cited by: §2.2.

[11]

C. Chi, S. Feng, Y. Du, Z. Xu, E. Cousineau, B. C. Burchfiel, and S. Song (2023)

Diffusion Policy: Visuomotor Policy Learning via Action Diffusion.

In Proceedings of Robotics: Science and Systems,

Daegu, Republic of Korea.

External Links: Document

Cited by: §2.2.

[12]

S. Choudhury (2025)

Process Reward Models for LLM Agents: Practical Framework and Directions.

Note: arXiv:2502.10325

External Links: 2502.10325,

Link

Cited by: §1,

§2.1.

[13]

M. Côté, Á. Kádár, X. Yuan, B. Kybartas, T. Barnes, E. Fine, J. Moore, M. Hausknecht, L. El Asri, M. Adada, W. Tay, and A. Trischler (2019)

TextWorld: A Learning Environment for Text-Based Games.

In Computer Games: 7th Workshop, CGW 2018, Held in Conjunction with IJCAI 2018, T. Cazenave, A. Saffidine, and N. Sturtevant (Eds.),

Communications in Computer and Information Science, Vol. 1017, pp. 41–75.

External Links: Document

Cited by: §3.2.

[14]

X. Deng, Y. Gu, B. Zheng, S. Chen, S. Stevens, B. Wang, H. Sun, and Y. Su (2023)

Mind2Web: Towards a Generalist Agent for the Web.

In Advances in Neural Information Processing Systems, A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine (Eds.),

Vol. 36, pp. 28091–28114.

External Links: Document,

Link

Cited by: §1.

[15]

H. Ding, P. Liu, J. Wang, Z. Ji, M. Cao, R. Zhang, L. Ai, E. Yang, T. Shi, and L. Yu (2026)

DynaWeb: Model-Based Reinforcement Learning of Web Agents.

In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

Budapest, Hungary, pp. 54628–54642.

External Links: Document,

ISBN 979-8-89176-459-0,

Link

Cited by: §1,

§2.2.

[16]

T. Fang, H. Zhang, Z. Zhang, K. Ma, W. Yu, H. Mi, and D. Yu (2025)

WebEvolver: Enhancing Web Agent Self-Improvement with Co-evolving World Model.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, C. Christodoulopoulos, T. Chakraborty, C. Rose, and V. Peng (Eds.),

Suzhou, China, pp. 8959–8975.

External Links: Link,

Document,

ISBN 979-8-89176-332-6

Cited by: §2.2.

[17]

Y. Fang, J. Lin, X. Fu, C. Qin, H. Shi, and C. Liu (2026)

Proximity-Based Multi-Turn Optimization: Practical Credit Assignment for LLM Agent Training.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 6: Industry Track), Y. Li, G. Rehm, and M. Tu (Eds.),

San Diego, California, USA, pp. 285–307.

External Links: Document,

ISBN 979-8-89176-394-4,

Link

Cited by: §2.1.

[18]

L. Feng, Z. Xue, T. Liu, and B. An (2025)

Group-in-Group Policy Optimization for LLM Agent Training.

In Advances in Neural Information Processing Systems, D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen (Eds.),

Vol. 38, Main Conference, pp. 46375–46408.

External Links: Document,

Link

Cited by: §1,

§2.1,

§4.1.

[19]

F. Gloeckle, B. Youbi Idrissi, B. Roziere, D. Lopez-Paz, and G. Synnaeve (2024)

Better & Faster Large Language Models via Multi-token Prediction.

In Proceedings of the 41st International Conference on Machine Learning, R. Salakhutdinov, Z. Kolter, K. Heller, A. Weller, N. Oliver, J. Scarlett, and F. Berkenkamp (Eds.),

Proceedings of Machine Learning Research, Vol. 235, pp. 15706–15734.

External Links: Link

Cited by: §2.2.

[20]

Y. Gu, K. Zhang, Y. Ning, B. Zheng, B. Gou, T. Xue, C. Chang, S. Srivastava, Y. Xie, P. Qi, H. Sun, and Y. Su (2025)

Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents.

Transactions on Machine Learning Research.

External Links: ISSN 2835-8856,

Link

Cited by: §2.2.

[21]

S. Guo, O. D. Domingues, R. Avalos, A. Courville, and F. Strub (2025)

World Modelling Improves Language Model Agents.

Note: arXiv:2506.02918

External Links: 2506.02918,

Link

Cited by: §2.2.

[22]

D. Ha and J. Schmidhuber (2018)

World Models.

Note: arXiv:1803.10122

External Links: Document,

1803.10122,

Link

Cited by: §2.2.

[23]

D. Hafner, T. Lillicrap, J. Ba, and M. Norouzi (2020)

Dream to Control: Learning Behaviors by Latent Imagination.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.2.

[24]

D. Hafner, T. Lillicrap, M. Norouzi, and J. Ba (2021)

Mastering Atari with Discrete World Models.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.2.

[25]

S. Hao, Y. Gu, H. Ma, J. Hong, Z. Wang, D. Wang, and Z. Hu (2023)

Reasoning with Language Model is Planning with World Model.

In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, H. Bouamor, J. Pino, and K. Bali (Eds.),

Singapore, pp. 8154–8173.

External Links: Link,

Document

Cited by: §2.2.

[26]

A. Harutyunyan, W. Dabney, T. Mesnard, M. Gheshlaghi Azar, B. Piot, N. Heess, H. van Hasselt, G. Wayne, S. Singh, D. Precup, and R. Munos (2019)

Hindsight Credit Assignment.

In Advances in Neural Information Processing Systems, H. Wallach, H. Larochelle, A. Beygelzimer, F. d’Alché-Buc, E. Fox, and R. Garnett (Eds.),

Vol. 32.

External Links: Link

Cited by: §2.1.

[27]

S. Hong, M. Zhuge, J. Chen, X. Zheng, Y. Cheng, J. Wang, C. Zhang, Z. Wang, S. Yau, Z. Lin, L. Zhou, C. Ran, L. Xiao, C. Wu, and J. Schmidhuber (2024)

MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework.

In International Conference on Learning Representations,

pp. 23247–23275.

External Links: Link

Cited by: §1.

[28]

M. Y. Hu, B. V. Durme, J. Andreas, and H. Jhamtani (2026)

Sample-Efficient Online Learning in LM Agents via Hindsight Trajectory Rewriting.

Note: arXiv:2510.10304v2

External Links: 2510.10304,

Link

Cited by: §2.1.

[29]

M. Jaderberg, V. Mnih, W. M. Czarnecki, T. Schaul, J. Z. Leibo, D. Silver, and K. Kavukcuoglu (2017)

Reinforcement Learning with Unsupervised Auxiliary Tasks.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.2.

[30]

J. Ji, Y. Liu, L. An, R. Jain, G. Polatkan, S. Zhu, and S. Chang (2026)

Speculate While You Reason: Teaching Agents to Predict Their Next Tool Call via Joint Agent–Speculator RL.

In Findings of the Association for Computational Linguistics: EMNLP 2026, H. Lee, S. Dev, J. Li, and D. Elliott (Eds.),

Budapest, Hungary, pp. 9627–9642.

External Links: Document,

ISBN 979-8-89176-462-0,

Link

Cited by: §2.2.

[31]

B. Jin, H. Zeng, Z. Yue, J. Yoon, S. O. Arik, D. Wang, H. Zamani, and J. Han (2025)

Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning.

In Conference on Language Modeling,

External Links: Link

Cited by: §2.1.

[32]

B. Kartal, P. Hernandez-Leal, and M. E. Taylor (2019)

Terminal Prediction as an Auxiliary Task for Deep Reinforcement Learning.

In Proceedings of the AAAI Conference on Artificial Intelligence and Interactive Digital Entertainment,

Vol. 15, pp. 38–44.

External Links: Document,

Link

Cited by: §2.2.

[33]

F. Kong, J. Zhang, M. Deng, C. Wu, Y. Luo, and B. Liu (2026)

InfoPO: Information-Driven Policy Optimization for User-Centric Agents.

In Proceedings of the 43rd International Conference on Machine Learning, T. Zhang, M. Dudik, M. Jaggi, A. Agarwal, S. Li, D. Schuurmans, J. Zhu, F. Berkenkamp, H. Dong, and A. Bietti (Eds.),

Proceedings of Machine Learning Research, Vol. 306, pp. 60135–60165.

External Links: Link

Cited by: §1,

§2.1.

[34]

J. Lin, Y. Du, O. Watkins, D. Hafner, P. Abbeel, D. Klein, and A. Dragan (2024)

Learning to Model the World With Language.

In Proceedings of the 41st International Conference on Machine Learning, R. Salakhutdinov, Z. Kolter, K. Heller, A. Weller, N. Oliver, J. Scarlett, and F. Berkenkamp (Eds.),

Proceedings of Machine Learning Research, Vol. 235, pp. 29992–30017.

External Links: Link

Cited by: §2.2.

[35]

Y. Liu, J. Wang, H. Wang, B. Guo, and W. Li (2026)

Imagine-then-Plan: Agent Learning from Adaptive Lookahead with World Models.

In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

Budapest, Hungary, pp. 27427–27445.

External Links: Document,

ISBN 979-8-89176-459-0,

Link

Cited by: §2.2.

[36]

C. Lu, C. Lu, R. T. Lange, J. Foerster, J. Clune, and D. Ha (2024)

The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery.

Note: arXiv:2408.06292

External Links: 2408.06292,

Link

Cited by: §1.

[37]

N. Lu, B. Lin, S. Liu, J. Wu, H. Lv, Y. Wei, L. Zhu, S. Qian, X. Wang, Y. Chen, Q. Wang, and K. Tang (2026)

Policy and World Modeling Co-Training for Language Agents.

In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, H. Lee, S. Dev, J. J. Li, and D. Elliott (Eds.),

Budapest, Hungary, pp. 42962–42979.

External Links: Link,

Document,

ISBN 979-8-89176-459-0

Cited by: Appendix B,

§1,

§1,

§2.2,

§4.1.

[38]

Z. Lu, Z. Yao, Z. Han, Z. Wang, J. Wu, Q. Gu, X. Cai, W. Lu, J. Xiao, Y. Zhuang, and Y. Shen (2026)

Self-Distilled Agentic Reinforcement Learning.

Note: arXiv:2605.15155

External Links: 2605.15155,

Link

Cited by: §2.2.

[39]

X. Luo, Y. Zhang, Z. He, Z. Wang, S. Zhao, D. Li, L. K. Qiu, and Y. Yang (2025)

Agent Lightning: Train ANY AI Agents with Reinforcement Learning.

Note: arXiv:2508.03680

External Links: 2508.03680,

Link

Cited by: §2.1.

[40]

J. Oh, Y. Guo, S. Singh, and H. Lee (2018)

Self-Imitation Learning.

In Proceedings of the 35th International Conference on Machine Learning, J. Dy and A. Krause (Eds.),

Proceedings of Machine Learning Research, Vol. 80, pp. 3878–3887.

External Links: Link

Cited by: §2.2.

[41]

Qwen, A. Yang, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Li, D. Liu, F. Huang, H. Wei, H. Lin, J. Yang, J. Tu, J. Zhang, J. Yang, J. Yang, J. Zhou, J. Lin, K. Dang, K. Lu, K. Bao, K. Yang, L. Yu, M. Li, M. Xue, P. Zhang, Q. Zhu, R. Men, R. Lin, T. Li, T. Tang, T. Xia, X. Ren, X. Ren, Y. Fan, Y. Su, Y. Zhang, Y. Wan, Y. Liu, Z. Cui, Z. Zhang, and Z. Qiu (2025)

Qwen2.5 Technical Report.

Note: arXiv:2412.15115v2

External Links: 2412.15115,

Link

Cited by: §4.1.

[42]

J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov (2017)

Proximal Policy Optimization Algorithms.

Note: arXiv:1707.06347

External Links: 1707.06347,

Link

Cited by: §2.1,

§4.1.

[43]

M. Schwarzer, A. Anand, R. Goel, R. D. Hjelm, A. Courville, and P. Bachman (2021)

Data-Efficient Reinforcement Learning with Self-Predictive Representations.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.2.

[44]

Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, X. Bi, H. Zhang, M. Zhang, Y. K. Li, Y. Wu, and D. Guo (2024)

DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models.

Note: arXiv:2402.03300

External Links: 2402.03300,

Link

Cited by: §2.1,

§3.1,

§4.1.

[45]

N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao (2023)

Reflexion: language agents with verbal reinforcement learning.

In Advances in Neural Information Processing Systems, A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine (Eds.),

Vol. 36, pp. 8634–8652.

External Links: Document,

Link

Cited by: Appendix B,

§2.1,

§4.1.

[46]

M. Shridhar, X. Yuan, M. Côté, Y. Bisk, A. Trischler, and M. Hausknecht (2021)

ALFWorld: Aligning Text and Embodied Environments for Interactive Learning.

In Proceedings of the International

Conference on Learning Representations (ICLR),

External Links: Link

Cited by: §4.1.

[47]

V. Shrivastava, A. Awadallah, and D. Papailiopoulos (2026)

ECHO: Terminal Agents Learn World Models for Free.

In Advances in Neural Information Processing Systems,

External Links: Link

Cited by: §1,

§1,

§2.2.

[48]

H. Sun, Z. Qiao, J. Guo, X. Fan, Y. Hou, Y. Jiang, P. Xie, Y. Zhang, F. Huang, and J. Zhou (2026)

ZeroSearch: Incentivize the Search Capability of LLMs without Searching.

Note: arXiv:2505.04588v3

External Links: 2505.04588,

Link

Cited by: §2.1.

[49]

C. Tu, L. Zhang, P. Chen, P. Ye, X. Zeng, W. Cheng, G. Yu, and T. Chen (2025)

FAVOR-Bench: A Comprehensive Benchmark for Fine-Grained Video Motion Understanding.

In Advances in Neural Information Processing Systems,

Vol. 38.

External Links: Document,

Link

Cited by: §2.2.

[50]

J. Wang, J. Liu, Y. Fu, Y. Li, X. Wang, Y. Lin, Y. Yue, L. Zhang, Y. Wang, and K. Wang (2026)

Harnessing Uncertainty: Entropy-Modulated Policy Gradients for Long-Horizon LLM Agents.

In Proceedings of the 43rd International Conference on Machine Learning, T. Zhang, M. Dudik, M. Jaggi, A. Agarwal, S. Li, D. Schuurmans, J. Zhu, F. Berkenkamp, H. Dong, and A. Bietti (Eds.),

Proceedings of Machine Learning Research, Vol. 306, pp. 128207–128228.

External Links: Link

Cited by: §2.1.

[51]

L. Wang, C. Ma, X. Feng, Z. Zhang, H. Yang, J. Zhang, Z. Chen, J. Tang, X. Chen, Y. Lin, W. X. Zhao, Z. Wei, and J. Wen (2024)

A survey on large language model based autonomous agents.

Frontiers of Computer Science 18 (6), pp. 186345.

External Links: Document,

Link

Cited by: §1.

[52]

R. Wang, P. Jansen, M. Côté, and P. Ammanabrolu (2022)

ScienceWorld: Is your Agent Smarter than a 5th Grader?.

In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, Y. Goldberg, Z. Kozareva, and Y. Zhang (Eds.),

Abu Dhabi, United Arab Emirates, pp. 11279–11298.

External Links: Link,

Document

Cited by: §4.1.

[53]

Z. Wang, S. Li, H. Peng, S. Si, Y. Wang, M. Sun, and J. Li (2026)

EnvRL: Learn from Environment Dynamics in Agentic Reinforcement Learning.

Note: arXiv:2606.17680

External Links: 2606.17680,

Link

Cited by: §2.2.

[54]

Z. Wang, Y. Yan, H. Li, T. Pan, D. Li, R. Zhang, W. Lu, J. Xiao, Y. Zhuang, and Y. Shen (2026)

Milestone-Guided Policy Learning for Long-Horizon Language Agents.

In Proceedings of the 43rd International Conference on Machine Learning, T. Zhang, M. Dudik, M. Jaggi, A. Agarwal, S. Li, D. Schuurmans, J. Zhu, F. Berkenkamp, H. Dong, and A. Bietti (Eds.),

Proceedings of Machine Learning Research, Vol. 306, pp. 131595–131609.

External Links: Link

Cited by: §2.1,

§4.1.

[55]

J. Wu, S. Yang, Z. Lu, F. Zhang, Y. Shen, L. Feng, H. Luo, Z. Lian, S. Zhang, Z. Wen, and J. Tao (2026)

SEED: Self-Evolving On-Policy Distillation for Agentic Reinforcement Learning.

Note: arXiv:2607.14777

External Links: 2607.14777,

Link

Cited by: §2.2.

[56]

Z. Xi, Y. Ding, W. Chen, B. Hong, H. Guo, J. Wang, X. Guo, D. Yang, C. Liao, W. He, S. Gao, L. Chen, R. Zheng, Y. Zou, T. Gui, Q. Zhang, X. Qiu, X. Huang, Z. Wu, and Y. Jiang (2025)

AgentGym: Evaluating and Training Large Language Model-based Agents across Diverse Environments.

In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), W. Che, J. Nabende, E. Shutova, and M. T. Pilehvar (Eds.),

Vienna, Austria, pp. 27914–27961.

External Links: Link,

Document,

ISBN 979-8-89176-251-0

Cited by: §2.1.

[57]

Z. Xi, C. Liao, G. Li, Z. Zhang, W. Chen, B. Wang, S. Jin, Y. Zhou, J. Guan, W. Wu, T. Ji, T. Gui, Q. Zhang, and X. Huang (2026)

AgentPRM: Process Reward Models for LLM Agents via Step-Wise Promise and Progress.

In Proceedings of the ACM Web Conference 2026,

pp. 4184–4195.

External Links: Link,

Document

Cited by: §1,

§2.1.

[58]

H. Xu, W. Cheng, Y. Ji, X. Zhang, X. Zeng, G. Yu, and X. Ma (2026)

Aphanta: Diagnosing Task-Aligned Image-Edited Intermediates for Multimodal Reasoning.

External Links: 2608.26993,

Link

Cited by: §2.2.

[59]

Y. Yamada, R. T. Lange, C. Lu, S. Hu, C. Lu, J. Foerster, J. Clune, and D. Ha (2025)

The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search.

Note: arXiv:2504.08066

External Links: 2504.08066,

Link

Cited by: §1.

[60]

A. Yang, A. Li, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Gao, C. Huang, C. Lv, C. Zheng, D. Liu, F. Zhou, F. Huang, F. Hu, H. Ge, H. Wei, H. Lin, J. Tang, J. Yang, J. Tu, J. Zhang, J. Yang, J. Yang, J. Zhou, J. Zhou, J. Lin, K. Dang, K. Bao, K. Yang, L. Yu, L. Deng, M. Li, M. Xue, M. Li, P. Zhang, P. Wang, Q. Zhu, R. Men, R. Gao, S. Liu, S. Luo, T. Li, T. Tang, W. Yin, X. Ren, X. Wang, X. Zhang, X. Ren, Y. Fan, Y. Su, Y. Zhang, Y. Zhang, Y. Wan, Y. Liu, Z. Wang, Z. Cui, Z. Zhang, Z. Zhou, and Z. Qiu (2025)

Qwen3 Technical Report.

Note: arXiv:2505.09388

External Links: 2505.09388,

Link

Cited by: §4.1.

[61]

J. Yang, C. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, and O. Press (2024)

SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering.

In Advances in Neural Information Processing Systems, A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (Eds.),

Vol. 37, pp. 50528–50652.

External Links: Document,

Link

Cited by: §1.

[62]

S. Yang, J. Wu, Z. Lu, Y. Shen, F. Zhang, L. Feng, S. Zhang, H. Luo, Z. Lian, Z. Wen, and J. Tao (2026)

OPID: On-Policy Skill Distillation for Agentic Reinforcement Learning.

Note: arXiv:2606.26790

External Links: 2606.26790,

Link

Cited by: §2.2.

[63]

Y. Yang, W. Cheng, S. Chen, H. Fu, X. Zeng, Y. Cai, G. Yu, and X. Ma (2026)

OmniLottie: Generating Vector Animations via Parameterized Lottie Tokens.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),

External Links: Link

Cited by: §2.2.

[64]

Y. Yang, W. Cheng, S. Chen, X. Zeng, F. Yin, J. Zhang, L. Wang, G. Yu, X. Ma, and Y. Jiang (2025)

OmniSVG: A Unified Scalable Vector Graphics Generation Model.

In Advances in Neural Information Processing Systems,

Vol. 38.

External Links: Document,

Link

Cited by: §2.2.

[65]

S. Yao, H. Chen, J. Yang, and K. Narasimhan (2022)

WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents.

In Advances in Neural Information Processing Systems, S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho, and A. Oh (Eds.),

Vol. 35, pp. 20744–20757.

External Links: Document,

Link

Cited by: §4.1.

[66]

S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao (2023)

ReAct: Synergizing Reasoning and Acting in Language Models.

In International Conference on Learning Representations,

External Links: Link

Cited by: Appendix B,

§2.1,

§4.1.

[67]

X. Yu, B. Peng, R. Xu, Y. Shen, P. He, S. Nath, N. Singh, J. Gao, and Z. Yu (2026)

Reinforcement World Model Learning for LLM-based Agents.

In Advances in Neural Information Processing Systems,

External Links: Link

Cited by: §2.2.

[68]

A. Zeng, M. Liu, R. Lu, B. Wang, X. Liu, Y. Dong, and J. Tang (2024)

AgentTuning: Enabling Generalized Agent Abilities for LLMs.

In Findings of the Association for Computational Linguistics: ACL 2024, L. Ku, A. Martins, and V. Srikumar (Eds.),

Bangkok, Thailand, pp. 3053–3077.

External Links: Link,

Document

Cited by: §2.1.

[69]

B. Zhang, J. He, M. Liu, F. Li, S. Lv, W. Ma, R. Lin, S. Zhong, and L. Guo (2026)

T2SPO: Trajectory-to-Step Policy Optimization for Agentic Reinforcement Learning.

Note: arXiv:2610.00388

External Links: 2610.00388,

Link

Cited by: §2.1.

[70]

K. Zhang, X. Chen, B. Liu, T. Xue, Z. Liao, Z. Liu, X. Wang, Y. Ning, Z. Chen, X. Fu, J. Xie, Y. Sun, B. Gou, Q. Qi, Z. Meng, J. Yang, N. Zhang, X. Li, A. Shah, D. Huynh, H. Li, Z. Yang, X. Cao, L. K. Jang, S. Zhou, J. Zhu, H. Sun, J. E. Weston, Y. Su, and Y. Wu (2026)

Agent Learning via Early Experience.

In Proceedings of the 43rd International Conference on Machine Learning, T. Zhang, M. Dudik, M. Jaggi, A. Agarwal, S. Li, D. Schuurmans, J. Zhu, F. Berkenkamp, H. Dong, and A. Bietti (Eds.),

Proceedings of Machine Learning Research, Vol. 306, pp. 154443–154475.

External Links: Link

Cited by: §2.2.

[71]

X. Zhang, Z. Zhou, L. Qiao, Y. Qin, K. Li, X. Sun, X. Tan, C. Qu, and Y. Qi (2026)

Internalizing the Future: A Unified Agentic Training Paradigm for World Model Planning.

Note: arXiv:2606.27483

External Links: 2606.27483,

Link

Cited by: §2.2.

[72]

Y. Zhang, Z. Ma, Y. Ma, Z. Han, Y. Wu, and V. Tresp (2025)

WebPilot: A Versatile and Autonomous Multi-Agent System for Web Task Execution with Strategic Exploration.

Proceedings of the AAAI Conference on Artificial Intelligence 39 (22), pp. 23378–23386.

External Links: ISSN 2159-5399,

Link,

Document

Cited by: §1.

[73]

T. Z. Zhao, V. Kumar, S. Levine, and C. Finn (2023)

Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware.

In Proceedings of Robotics: Science and Systems,

Daegu, Republic of Korea.

External Links: Document

Cited by: §2.2.

### S30 · Limitations and future work.

[原文定位](https://arxiv.org/html/2612.13675v2#S5.SS0.SSS0.Px1)

OSCP: Ordered State-Change Prediction for

Reinforcement Learning of Agents

Appendix

Overview. We detail training and sample construction (Appendix A; Secs. 3.3 and 3.4), implementation settings (Appendix B; Sec. 4.1), state-change projections, prompts, and batch statistics (Appendix C; Sec. 3.2), three-run benchmark and ablation results with incomplete-supervision robustness (Appendix D; Secs. 4.2, 4.3, 4.4 and 4.5), auxiliary weight \lambda sensitivity (Appendix E; Sec. 4.5), per-seed ScienceWorld efficiency (Appendix F; Sec. 4.4), evaluation protocols (Appendix G; Sec. 4.1), and qualitative targets (Appendix H).

### S31 · Appendix A Training Procedure

[原文定位](https://arxiv.org/html/2612.13675v2#A1)

OSCP trains one policy with two objectives. The RL objective uses all on-policy rollouts. The auxiliary objective uses successful trajectories to predict subsequent state changes. Only the label builder reads structured environment state; the policy acts on observations at inference.

### S32 · Action prompts and auxiliary queries.

[原文定位](https://arxiv.org/html/2612.13675v2#A1.SS0.SSS0.Px1)

In ALFWorld and WebShop, the action prompt contains the task, current observation, admissible actions, and at most two preceding steps of interaction history (Fig. S1). The auxiliary query combines the task instruction, the full observed interaction prefix, and the prediction instruction.

### S33 · Auxiliary sample construction.

[原文定位](https://arxiv.org/html/2612.13675v2#A1.SS0.SSS0.Px2)

Each nonterminal step in a successful trajectory defines a candidate prefix. We discard the entire sample when the query exceeds 8,192 tokens or the target exceeds 1,024 tokens including EOS. We compute the loss weights in Eq. 9 over the eligible pool, then draw up to M=128 samples uniformly without replacement. The weights apply only to supervised target tokens, including EOS.

### S34 · Training configuration.

[原文定位](https://arxiv.org/html/2612.13675v2#A2.SS0.SSS0.Px1)

GRPO normalizes advantages by the within-group standard deviation and trains the policy without a learned critic. We use a policy clip ratio of 0.2 and a separate KL loss with a low-variance estimator. Rollout and evaluation temperatures are 1.0 and 0.4 on ALFWorld and WebShop. Table S1 gives the settings for Qwen2.5-7B-Instruct; the ScienceWorld column applies to the main GRPO, PaW, and OSCP runs. The environment determines which trajectories qualify for OSCP supervision. ScienceWorld requires task completion with a raw score of 100.

Table S1: Training configuration for Qwen2.5-7B-Instruct.

ALFWorld

WebShop

ScienceWorld

Groups \times group size

16\times 8

16\times 8

16\times 8

Rollouts per update

128

128

128

Evaluated checkpoint

155

160

150

Max steps per episode

50

15

20

Max prompt tokens

2048

4096

2048

Actor learning rate

10^{-6}

10^{-6}

10^{-6}

KL loss coefficient

0.001

0.01

0.001

Entropy coefficient

0.001

0.001

0.001

Hardware

8\times H100

8\times H100

4\times H100

Auxiliary weight \lambda

0.01

0.01

0.01

Auxiliary sample cap M

128

128

128

Max query/target tokens

8192/1024

8192/1024

8192/1024

### S35 · Environment-specific settings.

[原文定位](https://arxiv.org/html/2612.13675v2#A2.SS0.SSS0.Px2)

In ALFWorld and WebShop, the actor mini-/micro-batch settings are 256/32 and 64/8, respectively, and their OSCP auxiliary micro-batch size is 8. ALFWorld caps responses at 512 tokens and assigns a reward of -0.1 for an invalid action. In ScienceWorld, the actor uses one PPO epoch, a mini-batch of eight task groups, and a micro-batch of one per GPU. Each training rollout retains the full conversation for up to 20 turns. The model may generate up to 512 tokens per turn. The 4,096-token trajectory response budget includes environment feedback and template tokens.

### S36 · Baselines.

[原文定位](https://arxiv.org/html/2612.13675v2#A2.SS0.SSS0.Px3)

PaW [37] adds same-policy next-observation prediction with the CMAE loss, threshold 0.2, coefficient 1.0, reward-adaptive weighting, and selection ratio 0.75. For the ALFWorld comparison, the official four-GPU, 160-update recipe was adapted to eight GPUs and 155 updates. Reflexion [45] allows up to three attempts, stops at the first success, and reports the outcome of the last attempt made. Direct Prompt, ReAct [66], and Reflexion are training-free baselines.

(a) ALFWorld

(b) WebShop

Task and observed interaction

You are an expert agent operating in the ALFRED Embodied Environment. Your task is to: {task_description}

Prior to this step, you have already taken {step_count} step(s). Below are the most recent {history_length} observations and the corresponding actions you took: {action_history}

You are now at step {current_step} and your current observation is: {current_observation}

Your admissible actions of the current situation are: [{admissible_actions}].

You are an expert autonomous agent operating in the WebShop e-commerce environment.

Your task is to: {task_description}.

Prior to this step, you have already taken {step_count} step(s). Below are the most recent {history_length} observations and the corresponding actions you took: {action_history}

You are now at step {current_step} and your current observation is: {current_observation}.

Your admissible actions of the current situation are: [{available_actions}].

Action request

Now it’s your turn to take an action. You should first reason step-by-step about the current situation. This reasoning process MUST be enclosed within <think> </think> tags. Once you’ve finished your reasoning, you should choose an admissible action for current step and present it within <action> </action> tags.

Now it’s your turn to take one action for the current step. You should first reason step-by-step about the current situation, then think carefully which admissible action best advances the shopping goal. This reasoning process MUST be enclosed within <think> </think> tags. Once you’ve finished your reasoning, you should choose an admissible action for current step and present it within <action> </action> tags.

Figure S1: Action-policy prompts. Read each column from top to bottom. Braced placeholders are filled at each decision step; sans-serif labels are not part of the prompt.

### S37 · ALFWorld.

[原文定位](https://arxiv.org/html/2612.13675v2#A3.SS0.SSS0.Px1)

The symbolic PDDL goal identifies the relevant entity classes. At reset, all instances of those classes form the fixed set of goal entities for that episode. The projection keeps facts about holding, receptacle membership, clean, hot, cool, opened, and toggled-on states if the fact involves at least one goal entity. The projection excludes agent location. If no projected fact changes after the query, the empty list [] is valid supervision.

### S38 · WebShop.

[原文定位](https://arxiv.org/html/2612.13675v2#A3.SS0.SSS0.Px2)

The projection reads the active product and selected options from the session. A purchase adds facts for the purchased product and its options. These session fields supply the full projection; each eligible successful suffix contains a purchase.

### S39 · ScienceWorld.

[原文定位](https://arxiv.org/html/2612.13675v2#A3.SS0.SSS0.Px3)

Native goals identify the relevant entities. We retain a changed fact only when each entity name is unique among the captured facts and has appeared in a public observation by that step. The target also records acknowledged events: focus, reading, temperature measurement, opening, closing, activation, and deactivation. We omit repeated reports of unchanged states and keep reversals.

### S40 · Serialization.

[原文定位](https://arxiv.org/html/2612.13675v2#A3.SS0.SSS0.Px4)

For a state transition, additions are F_{t+1}\setminus F_{t} and removals are F_{t}\setminus F_{t+1} . The facts in each list are sorted lexicographically; the ordering of transitions is chronological. In ScienceWorld, the label builder interleaves public event records with the filtered physical changes. It serializes each target as compact JSON followed by EOS. Figure S2 shows the prediction instructions.

OSCP instructions

ALFWorld / WebShop

Predict the ordered realized state changes after the observed history through the successful end of this trajectory. Return a JSON list of transitions, each with added and removed facts. Omit transitions with no change. These are observed changes, not necessarily required or optimal changes.

ALFWorld suffix

Facts are grounded physical predicates for task-goal entity classes.

WebShop suffix

Facts describe the active product, selected options, and actual purchase commitment, not physical inventory or delivery.

ScienceWorld

Return an ordered JSON list of the subsequent publicly identifiable subset of physical changes and acknowledged public events after this history, not all physical changes. Exclude hidden or ambiguous entity facts. Use {"kind":"physical_delta","add":[facts],"remove":[facts]} for physical changes and {"kind":"observed_event","event":event_type,"subject":public_name,"response":exact_returned_text} for newly acknowledged public focus, reading, temperature measurement, or enabling events. Measurement events also include "property":"temperature_c" and "value":reported_number. Use public names. Omit unchanged last-reported measurement, focus, or enabling states and already read identical text; retain reversals. Return [] if there is no represented change.

ALFWorld ablations

FullStates

Predict the complete task-goal-projected physical fact sets at every strictly future post-action state, in chronological order through the successful end of this trajectory. The observed history already includes the current action and its feedback. Start with the state after the NEXT action, not the current state. Index the initial pre-action state as 0. Return a JSON list with state_index and facts for every future state, including unchanged, repeated and empty fact sets. These are complete states within the task-goal entity projection, NOT all facts in the global world. Do not return fact additions/removals or future actions.

Net change

Predict the net realized state difference between the end of the observed history and the successful end of this trajectory. Return JSON with added and removed facts. Omit changes that are later undone. This is an endpoint difference, not a minimal plan or a set of necessary goal conditions.

Canonical order

Predict the realized state changes after the observed history through the successful end of this trajectory. Return a JSON list of transitions, each with added and removed facts, listed in a fixed canonical order (sorted by their JSON text) rather than the order in which they occurred. Omit transitions with no change. These are observed changes, not necessarily required or optimal changes.

Failures

Use the ALFWorld OSCP instruction with “successful end” replaced by “observed end or cutoff”. Eligible rollouts may contribute regardless of outcome.

Figure S2: Auxiliary prediction instructions. ALFWorld and WebShop append the indicated environment-specific sentence to the shared instruction. In FullStates, “current action” denotes the last observed action u_{t-1} ; “next action” denotes u_{t} .

### S41 · Auxiliary batch statistics.

[原文定位](https://arxiv.org/html/2612.13675v2#A3.SS0.SSS0.Px5)

Table S2 shows the per-run ranges for ALFWorld and WebShop. ALFWorld uses the full 128-sample budget at every logged update. Mean target lengths are 103–119 tokens across these runs, and fewer than 3% of the candidates in any run are discarded for length.

Table S2: Auxiliary batches per update. Ranges cover three Qwen2.5-7B-Instruct runs with 128 rollouts per update. Each run contributes an update average, except for the empty-batch row, which reports counts.

ALFWorld

WebShop

Successful trajectories

78.5–82.8

66.2–71.8

Candidates built

1015–1245

363–386

Samples used |\mathcal{Q}|

128

118–122

Candidates discarded for length

1.2–2.9%

0.1–0.2%

Updates with \mathcal{Q}=\varnothing

0 / 155

1–2 / 160

Mean target tokens

103–110

115–119

Mean query tokens

2.5k–2.7k

2.5k–2.6k

### S42 · Main comparisons.

[原文定位](https://arxiv.org/html/2612.13675v2#A4.SS0.SSS0.Px1)

Table S3 reports the three-run results for each benchmark and ALFWorld task type. On unseen ALFWorld games, OSCP has the highest mean success rate with GRPO, GiGPO, and PPO. GiGPO has the smallest gap between OSCP and PaW (Tab. S4).

Table S3: Task performance across three environments. Entries give the mean \pm sample standard deviation over three training runs. ALFWorld columns report success rates (%) for 134 unseen games, by task and overall. ScienceWorld (200 tasks) and WebShop (500 goals) report average score and success rate (%). Bold marks the best value in each column within a base-model group.

Method

ALFWorld \uparrow

ScienceWorld \uparrow

WebShop \uparrow

Pick

Look

Clean

Heat

Cool

Pick2

Overall

Score

Succ.

Score

Succ.

Base: Qwen2.5-7B-Instruct

GRPO

79.2 \pm 4.2

63.0 \pm 26.3

73.1 \pm 3.7

78.3 \pm 8.7

81.0 \pm 12.6

74.5 \pm 3.4

75.1 \pm 3.1

40.0 \pm 3.0

54.0 \pm 6.6

78.5 \pm 2.5

68.1 \pm 2.9

GRPO + PaW

79.2 \pm 4.2

81.5 \pm 11.6

83.9 \pm 3.2

75.4 \pm 16.5

77.8 \pm 9.9

66.7 \pm 26.5

78.1 \pm 6.3

40.4 \pm 5.5

61.7 \pm 5.9

84.5 \pm 2.3

70.5 \pm 2.9

GRPO + OSCP

80.6 \pm 6.4

88.9 \pm 11.1

91.4 \pm 3.7

81.2 \pm 17.6

92.1 \pm 5.5

68.6 \pm 18.9

84.6 \pm 4.4

43.9 \pm 8.1

64.3 \pm 6.0

85.1 \pm 2.3

73.9 \pm 3.8

Base: Qwen3-8B

GRPO

95.8 \pm 0.0

100.0 \pm 0.0

94.6 \pm 4.9

97.1 \pm 2.5

96.8 \pm 2.7

98.0 \pm 3.4

96.8 \pm 1.7

49.8 \pm 4.8

61.2 \pm 7.2

81.9 \pm 6.3

73.9 \pm 6.1

GRPO + PaW

95.8 \pm 0.0

100.0 \pm 0.0

98.9 \pm 1.9

97.1 \pm 5.0

93.7 \pm 7.3

98.0 \pm 3.4

97.3 \pm 1.6

54.9 \pm 4.3

64.0 \pm 4.4

83.1 \pm 1.0

77.1 \pm 1.3

GRPO + OSCP

95.8 \pm 0.0

100.0 \pm 0.0

98.9 \pm 1.9

94.2 \pm 6.6

100.0 \pm 0.0

96.1 \pm 3.4

97.5 \pm 1.6

62.1 \pm 3.3

71.8 \pm 2.5

87.8 \pm 2.1

79.3 \pm 1.7

Table S4: Success by RL algorithm. Qwen2.5-7B-Instruct on unseen ALFWorld games. Entries give mean success (%) \pm sample standard deviation over three runs.

RL Algorithm

Base

+ PaW

+ OSCP

GRPO

75.1\pm 3.1

78.1\pm 6.3

\mathbf{84.6}\pm 4.4

GiGPO

90.3\pm 2.0

91.8\pm 0.7

\mathbf{92.5}\pm 0.0

PPO

66.4\pm 1.5

71.6\pm 1.5

\mathbf{76.9}\pm 0.7

### S43 · FullStates.

[原文定位](https://arxiv.org/html/2612.13675v2#A4.SS0.SSS0.Px2)

Both methods observe h_{t} through o_{t} , before action u_{t} . FullStates predicts every task-projected snapshot [F_{t+1},\ldots,F_{T}] after u_{t} , including unchanged, repeated, and empty snapshots. OSCP predicts changes from F_{t} onward. Both use the same token limits, auxiliary coefficient (0.01), and sample cap (128). Their instructions and targets differ, so different prefixes may pass length screening.

### S44 · Failures.

[原文定位](https://arxiv.org/html/2612.13675v2#A4.SS0.SSS0.Px3)

Failures takes eligible trajectories of any outcome and predicts changes through the observed end, including a terminal failure or a collector cutoff. Eligibility requires complete records, continuous states, an unambiguous outcome, and a query and target within the token limits. In Eq. 9, m_{k} counts trajectories in group k with at least one eligible candidate. We assign each candidate weight 1/m_{k} , normalize the weights to mean one over all candidates, and uniformly sample up to 128 candidates. Groups containing only failures can contribute; groups with no eligible candidates contribute no auxiliary loss.

Failures averages 76.12% success across three runs, compared with 84.58% for default OSCP (Tab. S5). These settings differ in both trajectory eligibility and prediction instruction.

Table S5: Prediction-target and trajectory-source ablations. Success on 134 unseen ALFWorld games at checkpoint 155 (Qwen2.5-7B-Instruct; mean \pm sample standard deviation over three training runs). Traj. identifies the rollouts eligible for auxiliary targets. GRPO uses all rollouts in every setting.

Setting

Traj.

Success (%)

GRPO (base)

—

75.12\pm 3.11

GRPO + PaW

All

78.11\pm 6.35

GRPO + FullStates

Success

74.63\pm 2.24

GRPO + Failures

Any outcome

76.12\pm 15.42

GRPO + OSCP

Success

\mathbf{84.58}\pm 4.37

### S45 · Ordering ablation.

[原文定位](https://arxiv.org/html/2612.13675v2#A4.SS0.SSS0.Px4)

Net predicts the change between the current and final states. Canon predicts the same transitions as OSCP, sorted by their JSON text. Both variants had higher mean success than GRPO and lower mean success than chronological OSCP (Tab. S6).

Table S6: State-change ordering on unseen ALFWorld games. Qwen2.5-7B-Instruct with GRPO on 134 unseen games. Entries report success rate (%) as mean \pm sample standard deviation over three training runs, evaluated at checkpoint 155.

Setting

Success (%)

GRPO (base)

75.12\pm 3.11

GRPO + Net

76.37\pm 3.02

GRPO + Canon

79.10\pm 3.95

GRPO + OSCP

\mathbf{84.58}\pm 4.37

Figure S3: Per-seed training success on ScienceWorld. Each panel follows Qwen2.5-7B-Instruct for 150 updates with one seed. Dashed and solid lines show the training-rollout success rates of GRPO and GRPO + OSCP, respectively. Each point averages the current update and up to ten preceding updates.

### S46 · Prediction horizon.

[原文定位](https://arxiv.org/html/2612.13675v2#A4.SS0.SSS0.Px5)

The target covers the next H environment steps or, for the full horizon, all remaining steps through successful termination. All horizons use the same instruction and sample eligibility rules. Mean success at checkpoint 155 increased from 71.39% for H=1 to 84.58% for the full horizon (Tab. S7).

Table S7: Effect of prediction horizon. Qwen2.5-7B-Instruct with GRPO + OSCP on 134 unseen ALFWorld games. Entries report success rate (%) as mean \pm sample standard deviation over three training runs.

Horizon

Success (%)

H=1

71.39\pm 14.59

H=3

76.87\pm 4.54

H=5

79.10\pm 6.51

Full (default)

\mathbf{84.58}\pm 4.37

### S47 · Setup.

[原文定位](https://arxiv.org/html/2612.13675v2#A4.SS1.SSS0.Px1)

During training, we independently retain each add or remove fact in an auxiliary target with probability 0.5 . We drop transitions with no retained facts and preserve the order of the rest. A deterministic hash of the auxiliary seed, episode, prefix step, transition step, fact type, and fact selects which facts to keep without drawing from the global training random number streams. Policy inputs, environment, rewards, auxiliary eligibility and gating rules, and GRPO settings ( \lambda=0.01 , 155 updates) remain fixed. We evaluate without corruption.

### S48 · Results.

[原文定位](https://arxiv.org/html/2612.13675v2#A4.SS1.SSS0.Px2)

With random deletion, OSCP achieved 81.34% mean success on unseen ALFWorld games (Tab. S8), 6.22 percentage points above GRPO and 3.23 points below OSCP with uncorrupted targets.

Table S8: Random deletion of auxiliary target facts. Qwen2.5-7B-Instruct on 134 unseen ALFWorld games. Entries report success rate as mean \pm sample standard deviation over three training runs. “Facts kept” is the expected fraction of add/remove facts retained in each auxiliary target. \Delta is the gain in mean success over GRPO (percentage points). Differences are computed from unrounded means. GRPO and uncorrupted OSCP are the reference results from Tab. S5.

Variant

Facts kept

Success (%)

\Delta

GRPO

—

75.12\pm 3.11

—

OSCP

100%

\mathbf{84.58}\pm 4.37

+9.45

OSCP, random deletion

50%

81.34\pm 2.69

+6.22

### S49 · Appendix E Auxiliary Loss Weight

[原文定位](https://arxiv.org/html/2612.13675v2#A5)

Among the six auxiliary weights tested on ALFWorld, the default \lambda=0.01 gave the highest mean success rate (84.58%), followed by \lambda=0.02 (79.35%; Figs. S4 and S9).

Figure S4: Effect of Auxiliary Loss Weight. ALFWorld success rates (%) with Qwen2.5-7B-Instruct and GRPO + OSCP across three training runs.

Table S9: Sensitivity to the Auxiliary Loss Weight. ALFWorld success on 134 unseen tasks with Qwen2.5-7B-Instruct and GRPO + OSCP. Entries report success rate (%) as mean \pm sample standard deviation across three training runs.

\lambda

Success (%)

0.001

72.64\pm 6.52

0.003

71.64\pm 2.99

0.005

76.37\pm 9.71

0.01 (default)

\mathbf{84.58}\pm 4.37

0.02

79.35\pm 1.88

0.03

76.62\pm 4.80

### S50 · Appendix F ScienceWorld Sample Efficiency

[原文定位](https://arxiv.org/html/2612.13675v2#A6)

For each method, we average the three smoothed training curves in Fig. S3. We confirm a threshold at the fifth consecutive update for which the mean meets or exceeds it. Each update collects 128 rollouts.

Table S10: Training-success thresholds on ScienceWorld. Entries give the confirmation update and cumulative rollout count (in parentheses). Reduction is relative to GRPO.

Threshold

GRPO

OSCP

Reduction

30%

99 (12,672)

64 (8,192)

35.4%

40%

133 (17,024)

79 (10,112)

40.6%

50%

156 (19,968)

97 (12,416)

37.8%

OSCP reaches 40% training success at update 79 and GRPO at update 133. OSCP therefore uses 40.6% fewer rollouts to reach this threshold (Tab. S10). Across the first 150 updates, the unsmoothed training success rates average 0.392 for OSCP and 0.245 for GRPO. We evaluate both methods at checkpoint 150. We use subsequent GRPO updates only to locate the 50% training threshold, which the mean curve confirms at update 156.

### S51 · Appendix G Evaluation Protocol

[原文定位](https://arxiv.org/html/2612.13675v2#A7)

ALFWorld is evaluated on 134 unseen games, WebShop on 500 goals, and ScienceWorld on a fixed set of 200 entries. We evaluate the Qwen2.5-7B-Instruct GRPO comparisons at updates 155, 160, and 150, respectively.

### S52 · Ablation evaluation.

[原文定位](https://arxiv.org/html/2612.13675v2#A7.SS0.SSS0.Px1)

We evaluate each ALFWorld ablation at checkpoint 155 using three runs per setting. FullStates uses groups of eight rollouts, auxiliary micro-batches of eight samples, and a 50-step episode limit.

### S53 · Appendix H Qualitative Examples of OSCP Targets

[原文定位](https://arxiv.org/html/2612.13675v2#A8)

Each example pairs a task and its observed prefix with the complete supervision target for the remaining trajectory. The labels come from training previews (ALFWorld), scripted validation (WebShop), and environment replay (ScienceWorld). We paraphrase the task and prefix and add line breaks to the JSON.

ALFWorld Case 1

Reversible book placement

To inspect a book under a desk lamp, the agent places it on the desk, then picks it up again. The endpoint difference is {"add": [], "remove": []}, but OSCP retains both transitions.

[

{"add": [["inreceptacle", "object", "book 1",

"receptacle", "desk 1"]],

"remove": [["holds", "agent", "agent1",

"object", "book 1"]]},

{"add": [["holds", "agent", "agent1",

"object", "book 1"]],

"remove": [["inreceptacle", "object", "book 1",

"receptacle", "desk 1"]]}

]

ALFWorld Case 2

A valid empty target

The agent finishes inspecting an alarm clock under a desk lamp. No projected fact changes during the suffix, so the complete target is [], although the agent takes actions.

WebShop Case 3

Leaving and revisiting a product

The task is to find a blue bag under $40. From the search results, the agent opens a product, returns to the results, and opens the same product again before selecting blue and purchasing it.

[

{"add": [["active_product", "B09JJ5W1N4"]],

"remove": []},

{"add": [],

"remove": [["active_product", "B09JJ5W1N4"]]},

{"add": [["active_product", "B09JJ5W1N4"]],

"remove": []},

{"add": [["selected_option", "B09JJ5W1N4",

"color", "blue"]], "remove": []},

{"add": [["purchased", "B09JJ5W1N4"],

["purchased_option", "B09JJ5W1N4",

"color", "blue"]], "remove": []}

]

ScienceWorld Case 4

Physical changes and public events

The task is to focus on a non-living object and put it in the red box in the kitchen. The prefix ends when the environment confirms focus on the picture. The suffix records the picture’s physical changes and the door-opening response. Two location changes for an ambiguously named orange are excluded.

[

{"add": [["inContainer", "entity", "picture",

"container", "inventory"],

["inInventory", "entity",

"picture", "true"]],

"kind": "physical_delta",

"remove": [["inContainer", "entity", "picture",

"container", "hallway"]]},

{"event": "opened", "kind": "observed_event",

"response": "The door is now open.",

"subject": "door to kitchen"},

{"add": [["inLocation", "entity", "picture",

"location", "kitchen"]],

"kind": "physical_delta",

"remove": [["inLocation", "entity", "picture",

"location", "hallway"]]},

{"add": [["inContainer", "entity", "picture",

"container", "red box"]],

"kind": "physical_delta",

"remove": [["inContainer", "entity", "picture",

"container", "inventory"],

["inInventory", "entity",

"picture", "true"]]}

]
