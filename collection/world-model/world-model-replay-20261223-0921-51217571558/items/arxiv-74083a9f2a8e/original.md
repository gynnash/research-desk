---
schema_version: 1
kind: original_snapshot
title: 'SOLO: Self-Supervised On-Policy RL from Offline Agent Interactions'
source_id: paper-9326e56e-de53-4b3b-9ee5-37dc6fa057bd
source: arXiv
authors:
- Mendes, Ethan
- Belakaria, Syrine
- Ritter, Alan
- Neville, Jennifer
- Tack, Jihoon
published_at: '2026-12-18'
source_version: v1
topics:
- world-model
source_url: https://arxiv.org/abs/2612.31328v1
captured_at: '2026-12-23T02:08:26.298772+00:00'
content_sha256: ad331314d4e5ea009aec0d8c2b22cc7832fab6b814ee22206a72ce361dfa90cf
coverage: full_text
research_coverage: full_text
---

# SOLO: Self-Supervised On-Policy RL from Offline Agent Interactions

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.31328v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.31328v1)；响应 SHA-256：`cf15176bf20b70e034bbec54046d12a2a53135a192efa24e9974d2882e67fc9c`；抓取时间：2026-12-23T02:07:36.002885+00:00。
- [text/html](https://arxiv.org/html/2612.31328v1)；响应 SHA-256：`67ecb342b9994a82f794389f70c40a7de4fd68d6b9fe2502e8d22c620c159f53`；抓取时间：2026-12-23T02:07:42.215268+00:00。

## 抽取正文

### S1 · SOLO: Self-Supervised On-Policy RL from Offline Agent Interactions Ethan Mendes {}^{*\mkern 2.0mu\spadesuit\mkern 2.0mu\diamondsuit} , Syrine Belakaria ♠ , Alan Ritter ♢ , Jennifer Neville ♠ , Jihoon Tack ♠

[原文定位](https://arxiv.org/html/2612.31328v1)

♠ Microsoft Research, ♢ Georgia Institute of Technology

††footnotetext: ∗Work done during an internship at Microsoft Research.††footnotetext: Correspondence to: emendes3@gatech.edu, jihoontack@microsoft.com

Figure 1: Overview of Solo. (Top) Solo replaces selected actions and observations of an offline trajectory with plausible alternatives, and trains the policy with on-policy RL to reason about the corrupted trajectory and identify the replacements in a single rollout. (Bottom) Solo (a) generalizes to harder Sokoban puzzles than behavior cloning (BC), both trained from Qwen-3.5-9B; (b) improves Terminal-Bench 2.1 pass@3 of larger models and models from a different family; and (c) learns more efficiently than online RL on Sokoban, using only offline trajectories. Arrows show the gain in accuracy points.

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.31328v1#abstract1)

Online reinforcement learning (RL) has driven progress in large language model (LLM) agents, but building and running RL environments that faithfully simulate real-world workflows has become a bottleneck. We propose Solo, a framework for on-policy RL from recorded interactions (i.e., offline trajectories) without building or simulating such environments. Our key idea is to turn offline trajectories into self-supervised tasks that train agents to reason about how actions play out in the environment. Specifically, we replace random actions or observations with plausible alternatives and reward the policy for identifying them in a single response. Across agent benchmarks, Solo outperforms behavior cloning and world modeling baselines and provides an effective initialization for online RL. More importantly, Solo achieves large gains on tasks harder than those seen in training and transfers to a new task in the same environment, where behavior cloning collapses, suggesting that learning to reason about environment dynamics helps agents generalize beyond their training data. Finally, being on-policy, Solo avoids the forgetting of behavior cloning when learning new domains sequentially.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.31328v1#S1)

Large language model (LLM) agents have recently made remarkable progress on agentic tasks including software engineering (Jimenez et al., 2024; Yang et al., 2024), terminal use (Merrill et al., 2026), and computer use (Xie et al., 2024). Much of this progress follows a common recipe for hill climbing with reinforcement learning (RL) (Guo et al., 2025; Kimi Team et al., 2025; DeepSeek-AI et al., 2025): first, build RL environments that reflect the target task (Pan et al., 2025; Yang et al., 2025; Wang et al., 2026), then train the agent with online RL algorithms such as PPO (Schulman et al., 2017) and GRPO (Shao et al., 2024). Realistic environments that support long-horizon interactions are particularly important because they allow agents to learn from diverse experiences collected through their own rollouts.

However, building such environments has become the main bottleneck of this recipe, as several challenges exist. (i) Environment construction is labor-intensive and costly: a single high-fidelity environment can cost hundreds of thousands of dollars (Denain and Barber, 2026). Much of this cost comes from making tasks verifiable, free of bugs, and robust to reward hacking (Chowdhury et al., 2024; Zhu et al., 2025a; MacDiarmid et al., 2025), which becomes increasingly difficult as target workflows grow more realistic and long-horizon (e.g., simulating an entire organization). (ii) Even carefully built environments suffer from a sim-to-real gap, as benchmark tasks often differ from how agents are used in practice (Tack et al., 2026; Zhou et al., 2026). (iii) Rewards are often sparse, provided only at the end of long multi-step rollouts (Zhou et al., 2024). Moreover, running these environments is itself expensive, as online RL can require maintaining thousands of hosted sandboxes throughout training (Kimi Team et al., 2025).

In this paper, we ask whether agents can learn from recorded experience, i.e., offline agent interaction trajectories (Raoof et al., 2026; Song et al., 2026), without having to build or run environments specifically for online training. Such trajectories are a by-product of deployment (e.g., logs of coding agents’ commands in users’ terminals) and need no reward function, verifier, or sandbox to collect. Learning from them thus avoids the cost of constructing and maintaining environments, while capturing real-world workflows that are difficult to simulate. However, the behavior policy that generated these trajectories may be unknown, and even when it is known, it may differ substantially from the current policy, making the recorded actions difficult to use directly for RL (Levine et al., 2020).

To this end, we present Solo, a framework for on-policy RL from offline agent trajectories. Our key idea is to turn recorded trajectories into verifiable, self-supervised tasks

that train agents to reason about environment dynamics and improve cross-task generalization. Specifically, inspired by ELECTRA’s (Clark et al., 2020) discriminative pretraining objective, we replace selected actions or observations in a recorded trajectory with plausible alternatives and ask the agent to identify the replacements by inferring whether actions and observations are consistent with each other. The policy is then rewarded for correctly identifying the replacements, allowing it to improve through standard on-policy RL updates.

As this reward is derived automatically from the task construction rather than from task success, Solo can learn from both successful and failed trajectories. Furthermore, the resulting tasks require only a single step of reasoning, reducing the cost of on-policy RL by avoiding multi-step rollouts in the original environment.

We demonstrate the efficacy of Solo across multiple agent benchmarks, where it outperforms offline training baselines based on behavior cloning (Pomerleau, 1991) and world modeling (Ha and Schmidhuber, 2018; Zhang et al., 2026).

More importantly, Solo achieves substantial gains on harder tasks and under task distribution shift, suggesting that learning to reason about environment dynamics helps generalization.

Additionally, since Solo only performs on-policy RL updates, we can perform effective continual learning on multiple domains without forgetting (Shenfeld et al., 2026; Chen et al., 2026; Yang et al., 2026b), unlike behavior cloning, which uses negative log-likelihood loss.

Finally, when a verifiable environment is available, initializing online RL from a Solo checkpoint leads to faster learning and can reach higher final performance than initializing from the base model.

In summary, our contributions are as follows:

•

We show that agents can learn to reason about environment dynamics from offline interaction trajectories without building or running environments.

•

We propose Solo, a framework that enables on-policy RL by turning offline trajectories into self-supervised tasks that require only single-step reasoning over text.

•

Across multiple agent benchmarks and model sizes and architectures, Solo outperforms offline learning baselines, with substantial gains on harder tasks and under distribution shifts.

•

We show that Solo provides an effective initialization for subsequent online RL and that, in some settings where online RL struggles, Solo alone learns faster and performs better than online RL.

### S4 · 2 Solo : Self-Supervised On-Policy RL from Offline Trajectories

[原文定位](https://arxiv.org/html/2612.31328v1#S2)

In this section, we present Solo, a framework for self-supervised on-policy RL from offline agent trajectories. We first introduce our problem setup in §2.1. We then outline our framework for synthesizing self-supervised RL tasks from offline trajectories in §2.2. Finally, we describe how we train the policy on these self-supervised tasks with on-policy RL in §2.3.

### S5 · 2.1 Problem Setup

[原文定位](https://arxiv.org/html/2612.31328v1#S2.SS1)

We aim to train an LLM agent to reason and act in an environment using only offline trajectories. Formally, we are given a dataset \mathcal{D}_{\mathtt{off}}=\{\tau_{i}\}_{i=1}^{N} , where each trajectory \tau=(p,a_{0},\cdots,a_{T-1},o_{T},r) records the interaction of an unknown behavior policy \pi_{b} (e.g., a human or another agent) with an environment \mathcal{E} . We model this interaction as a finite-horizon process, with the task specified in the prompt p . At each step t , the behavior policy selects an action a_{t}\sim\pi_{\mathtt{b}}(\cdot\mid h_{t}) given the interaction history h_{t}=(p,a_{0},\cdots,o_{t}) , and the environment returns the next observation o_{t+1}\sim P_{\mathcal{E}}(\cdot\mid h_{t},a_{t}) . The terminal reward r=\mathtt{Reward}(o_{T}) measures task performance from the final observation.

We train an LLM policy \pi_{\theta} on \mathcal{D}_{\mathtt{off}} without further interaction with the environment. At evaluation time, the agent receives a prompt p^{\mathrm{eval}} specifying the task and interacts with \mathcal{E} by selecting actions based on its own interaction history. We evaluate \pi_{\theta} with the conventional expected terminal reward \mathbb{E}[\mathtt{Reward}(o_{T}^{\mathrm{eval}})] , where o_{T}^{\mathrm{eval}} is the final observation of this interaction.

### S6 · 2.2 Synthesizing Self-Supervised Tasks from Offline Trajectories

[原文定位](https://arxiv.org/html/2612.31328v1#S2.SS2)

We first describe how Solo synthesizes self-supervised RL tasks from offline trajectories. While offline trajectories are relatively easy to collect, the behavior policy that generated them is often unknown (e.g., a human demonstrator or a proprietary model), and its reasoning traces may be unavailable. Even when such traces are available, learning directly from offline trajectories can still be challenging; e.g., behavior cloning requires the agent to imitate reasoning and actions generated by a behavior policy that may differ substantially from the current policy, making learning difficult (Mirzadeh et al., 2020; Li et al., 2025).

In this paper, we use offline trajectories for self-supervised learning (SSL) (Devlin et al., 2019; Chen et al., 2020; He et al., 2022)

by turning them into self-supervised reasoning tasks that train the agent to reason about environment dynamics. Intuitively, learning to reason about how an environment responds to actions can help an agent anticipate the consequences of its own actions, even when pursuing a different goal. We formulate each task as a single-step reasoning problem that the policy can solve entirely in text, avoiding the cost of running the environment at each step of a multi-step rollout.

SSL task design.

We draw inspiration from ELECTRA (Clark et al., 2020), which proposes a language model pretraining method that replaces randomly selected tokens in a sequence with plausible alternatives and trains a model to predict whether each token is original or replaced. We adapt this task to offline trajectories by replacing randomly selected actions or observations and asking the policy to identify the replacements. This design has several advantages: (i) replacement detection encourages bidirectional reasoning, as the policy uses both earlier and later steps to judge whether an action or observation fits its context, and (ii) each position has a simple verifiable binary label corresponding to its origin.

Formally, given an offline trajectory \tau=(p,a_{0},\ldots,a_{T-1},o_{T},r)\in\mathcal{D}_{\mathtt{off}} , we construct a corrupted sequence \hat{\tau} while keeping the task prompt p and the terminal observation o_{T} fixed. For each action position t=0,\ldots,T-1 and each intermediate observation position t=1,\ldots,T-1 , we independently draw m_{t}^{a}\sim\mathrm{Bernoulli}(\alpha) and m_{t}^{o}\sim\mathrm{Bernoulli}(\alpha) , respectively, where \alpha is a hyperparameter. A draw of 1 selects the corresponding position for replacement. Let \mathcal{A}=\{a_{0},\ldots,a_{T-1}\} and \mathcal{O}=\{o_{1},\ldots,o_{T-1}\} be the actions and intermediate observations of the trajectory. If m_{t}^{a}=1 , we sample a replacement action \tilde{a}_{t} from \mathcal{A}\setminus\{a_{t}\} , and if m_{t}^{o}=1 , we sample a replacement observation \tilde{o}_{t} from \mathcal{O}\setminus\{o_{t}\} . We sample without replacement, so each action or observation of the trajectory is used at most once. We only draw replacements whose content differs from the original, resampling otherwise, so every selected position is labeled as replaced. Replacements thus come from the trajectory itself and, therefore, match its format and style. Appendix A.2 describes additional domain-specific selection variants that help account for task difficulty and structure. Unselected positions keep their original values, i.e., \hat{a}_{t}=\tilde{a}_{t} if m_{t}^{a}=1 and \hat{a}_{t}=a_{t} otherwise (likewise for \hat{o}_{t} ), giving \hat{\tau}=(p,\hat{a}_{0},\hat{o}_{1},\ldots,\hat{a}_{T-1},o_{T}) .

We then record whether each action and intermediate observation matches the original:

y_{t}^{a}=\mathbb{1}[\hat{a}_{t}=a_{t}],\quad t=0,\ldots,T-1,\qquad y_{t}^{o}=\mathbb{1}[\hat{o}_{t}=o_{t}],\quad t=1,\ldots,T-1.

(1)

The ground truth \mathbf{y}=(y_{0}^{a},y_{1}^{o},y_{1}^{a},\ldots,y_{T-1}^{o},y_{T-1}^{a}) lists these values in trajectory order.

Notably, Solo does not require any additional synthetic data generation, which not only reduces overhead, but also avoids the need to carefully curate prompts and filtering pipelines as in prior work (Lu et al., 2026).

### S7 · 2.3 Learning to Reason about Environment Dynamics from Self-Supervised Tasks

[原文定位](https://arxiv.org/html/2612.31328v1#S2.SS3)

We now describe how we train the policy on the synthesized self-supervised tasks using on-policy RL. Since the ground truth \mathbf{y} is known by construction, the policy can be trained on its own responses without interacting with the environment. Inspired by advantage conditioning (Kumar et al., 2019; Schmidhuber, 2019; Chen et al., 2021a), we give the policy a prompt q containing the corrupted trajectory \hat{\tau} and condition it on the original trajectory’s terminal reward r , so that the policy can also learn from failed trajectories by reasoning about why the task failed. Given q and r , the policy reasons about the corrupted trajectory and predicts \hat{\mathbf{y}} , its estimate of the ground truth \mathbf{y} , in a single response. We assign a reward of 1 if \hat{\mathbf{y}} exactly matches the ground truth \mathbf{y} and 0 otherwise, i.e., r_{\mathtt{SSL}}(\hat{\mathbf{y}},\mathbf{y})=\mathbb{1}[\hat{\mathbf{y}}=\mathbf{y}] . In practice, we also use a small format reward (see Appendix A.2).

RL objective.

Formally, for each synthesized task (q,r,\mathbf{y}) , we sample a single-step rollout (z,\hat{\mathbf{y}})\sim\pi_{\theta}(\cdot\mid q,r) from the current policy, where z is its reasoning and \hat{\mathbf{y}} is its final prediction. We maximize the expected reward over synthesized tasks using on-policy rollouts as follows:

\max_{\theta}\;\mathbb{E}_{(q,r,\mathbf{y})\sim\mathcal{D}_{\mathtt{SSL}},\;(z,\hat{\mathbf{y}})\sim\pi_{\theta}(\cdot\mid q,r)}\left[r_{\mathtt{SSL}}(\hat{\mathbf{y}},\mathbf{y})\right],

(2)

where \mathcal{D}_{\mathtt{SSL}} is the distribution of tasks synthesized from \mathcal{D}_{\mathtt{off}} . We can optimize \theta using any on-policy RL algorithm, such as GRPO (Shao et al., 2024). At evaluation time, we condition the policy on the desired outcome by prompting it to generate actions that lead to a successful trajectory, i.e., \pi_{\theta}(\cdot|p,r=1) .

Curriculum. We use exact match rather than per-position accuracy as the reward to avoid potentially reinforcing faulty reasoning for a partially correct \hat{\mathbf{y}} .

However, in domains with long trajectories, exact matches are rare early in training, which makes it harder to collect rollouts that provide a learning signal. In these domains, we first train on tasks with shorter trajectory length and gradually introduce tasks with longer ones (Bengio et al., 2009). Specifically, we sort the dataset by increasing trajectory length and move a task to the back of the queue for later resampling if its rollout rewards are all 0 or all 1 (i.e., the within-group standard deviation of the rewards is zero).

### S8 · 3 Experiments

[原文定位](https://arxiv.org/html/2612.31328v1#S3)

Figure 2: Solo outperforms the baselines at every difficulty level. Accuracy (%, pass@1) of Qwen-3.5-9B trained with each method on in-distribution tasks and on held-out tasks of increasing difficulty. (a) Sokoban difficulty is set by the number of boxes: easy (one or two boxes, as in training), medium (three), hard (four), and very hard (five). (b, c) Terminal-Bench Lite and Terminal-Bench 2.1 tasks are grouped by their difficulty annotations.

We provide an empirical evaluation of Solo by investigating the following research questions (RQs):

RQ1.

Does Solo generalize beyond its training tasks, i.e., to harder tasks and to out-of-distribution tasks and environments? (Figure 2 and Table 1)

RQ2.

Does Solo provide an effective initialization for subsequent online RL? (Figures 3 and 5)

RQ3.

Can Solo learn from weaker supervision, i.e., without teacher reasoning or from failed trajectories? (Figures 6 and 7)

RQ4.

Does Solo scale with test-time compute and model size? (Figure 8 and Table 2)

RQ5.

What makes Solo effective, i.e., how does Solo compare with online RL, and how does the choice of self-supervised task matter? (Figure 9 and Table 3)

Before answering each question, we outline the experimental protocol.

Benchmarks. We evaluate Solo on three agentic benchmarks that span distinct domains and interaction styles: web navigation and online shopping with WebShop (Yao et al., 2022), long-horizon planning puzzles with Sokoban (Schrader, 2018), and realistic command-line tasks with Terminal-Bench Lite (OpenThoughts Agent team et al., 2026) and Terminal-Bench 2.1 (Terminal-Bench Team, 2026). Unless otherwise noted, we report results averaged over 3 trials per task on WebShop and Sokoban, 8 on Terminal-Bench Lite, and 5 on Terminal-Bench 2.1.

Realistic offline settings. Beyond these domains themselves, the benchmarks differ in the source of their offline data, allowing us to test Solo across demonstrations of varying origin and form. WebShop trajectories are human demonstrations, while Sokoban and terminal task trajectories are generated by LLMs. Sokoban trajectories come from Kimi K2.6 (Moonshot AI, 2026), and the terminal task training set mixes trajectories from OpenAI o3 (OpenAI, 2025b) and from the open-weight DeepSeek-V3.2 (DeepSeek-AI et al., 2025). The Kimi K2.6 and DeepSeek-V3.2 trajectories include reasoning traces, whereas o3 is proprietary and does not expose its reasoning.

Baselines. We compare Solo with two offline baselines trained on the same trajectories: behavior cloning (BC) (Pomerleau, 1991) and BC with an additional world modeling objective (BC + WM) (Zhang et al., 2026). When the offline trajectories include the teacher’s reasoning traces (i.e., Sokoban and Terminal-Bench Lite), we additionally compare with reasoning distillation (Hinton et al., 2015; Guo et al., 2025), which fine-tunes on these traces. See Appendix A.1 for details.

Training setup. All Solo training runs use DAPO’s (Yu et al., 2025) clip-higher, dynamic sampling, and token-level loss.

As mentioned in §2, all Solo training is single-step with an exact-match (EM) reward over the predicted label (replaced or original) of each action and observation in the presented trajectory. Since EM reward may start off around 0 for more difficult environments, we use simple curricula for some domains. Online RL training on top of Solo or baseline checkpoints also uses a DAPO variant with some domain-specific modifications, e.g., a larger horizon for Sokoban compared to WebShop. Please see Appendix A.2 for RL hyperparameters and curricula details.

In-Distribution

Out-of-Distribution

Same env., same task

Same env., new task

New env., new task

(WebShop shopping)

(WebShop navigation)

(Terminal-Bench Lite)

Model

pass@1

pass@3

Reward

pass@1

pass@3

pass@1

pass@3

Qwen-3.5-9B

25.5

33.0

54.7 \pm 0.7

56.6

63.6

26.4

41.6

+ BC

45.9

50.2

65.7 \pm 0.8

0.0

0.0

1.0

3.0

+ BC + WM

50.5

54.2

68.8 \pm 0.3

35.8

39.3

17.0

30.0

+ Solo (ours)

40.5

47.8

66.8 \pm 0.6

66.8

71.7

28.7

44.0

Table 1: Solo generalizes to new tasks and new environments. Results of Qwen-3.5-9B trained on WebShop shopping trajectories, evaluated on the original shopping task, on a new navigation task in the same environment (goal-conditioned WebShop navigation), and on a new environment (Terminal-Bench Lite). The BC baselines fit the training task best but collapse out of distribution. The shading indicates the change from Qwen-3.5-9B, and the best result is bolded.

### S9 · 3.1 Solo Generalizes Beyond Its Training Tasks

[原文定位](https://arxiv.org/html/2612.31328v1#S3.SS1)

In this section, we show that Solo generalizes beyond the tasks on which the offline trajectories were collected. We consider two types of generalization. On Sokoban, Terminal-Bench Lite, and Terminal-Bench 2.1, the test tasks follow the same distribution as the training tasks, but we can control their difficulty, e.g., Sokoban training puzzles require pushing one or two boxes, while test puzzles require pushing up to five. In contrast, WebShop allows us to test generalization to an entirely new task in the same environment, i.e., training on online shopping and testing on web navigation, and to a new environment, i.e., training on WebShop and testing on terminal tasks in Terminal-Bench Lite.

Generalization to harder tasks. To evaluate Solo on harder tasks, we build evaluation sets of increasing difficulty. For Sokoban, we generate new puzzles with 3, 4, and 5 boxes, beyond the one or two boxes in the training puzzles. For Terminal-Bench Lite and Terminal-Bench 2.1 (Merrill et al., 2026; Terminal-Bench Team, 2026), we group tasks into easy, medium, and hard by the difficulty annotations provided with each benchmark. As shown in Figure 2, Solo outperforms all baselines at every difficulty level. For instance, on Sokoban, the lead of Solo over the best BC baseline grows from 23.3 points on medium (3-box) puzzles to 33.0 points on hard (4-box) puzzles and 37.0 points on very hard (5-box) puzzles. In contrast, BC and BC + WM performance decreases more steeply as task difficulty increases on Sokoban. Additionally, on Terminal-Bench Lite and Terminal-Bench 2.1, the performance of these baselines falls below Qwen-3.5-9B at every difficulty level, suggesting that imitating the offline trajectories does not transfer to harder tasks.

Generalization to new tasks. To evaluate Solo on a new task in the same environment, we construct goal-conditioned WebShop navigation tasks, in which the agent must navigate to an environment state described in its context instead of completing a purchase. We generate these tasks automatically by taking random walks in the environment and using the visited states as goals, resulting in 420 tasks stratified by their distance from the start state (see Appendix A.2 for details). As shown in Table 1, Solo is the only method that improves on goal-conditioned tasks, from 56.6% to 66.8% pass@1, while BC and BC + WM drop to 0.0% and 35.8%, respectively. Notably, this result holds even though the BC baselines fit the original shopping task better (e.g., 50.5% for BC + WM vs. 40.5% for Solo), suggesting that Solo learns how to reason correctly within the environment rather than simply imitating the policy that produced the trajectories.

Figure 3: Solo provides an effective initialization for online RL. Accuracy (%, pass@1) of each starting model before (light) and after (dark) online RL; numbers give the accuracy after online RL and, in parentheses, its change from before online RL. (a) Online RL on WebShop shopping tasks, evaluated on shopping, navigation (new task), and Terminal-Bench Lite (new environment). (b) Online RL on hard Sokoban puzzles, evaluated on medium, hard, and very hard puzzles. Shaded panels indicate the online RL task.

Figure 4: Solo learns multiple new domains without forgetting. From Solo trained on terminal tasks, we continue training on WebShop with Solo or BC.

Generalization to new environments without forgetting. Prior work has shown that supervised fine-tuning causes more forgetting than on-policy RL, degrading performance outside the training domain (Shenfeld et al., 2026). We observe the same effect in our experiments. Specifically, as shown in Table 1, when we evaluate WebShop-trained models on Terminal-Bench Lite, BC and BC + WM reduce the Terminal-Bench Lite pass@1 of Qwen-3.5-9B, while Solo preserves and slightly improves it. This lack of forgetting led us to investigate whether Solo also allows us to continually learn on multiple new domains consecutively. Figure 4 demonstrates that this is possible: starting from Solo trained on terminal trajectories, we continue training on WebShop with either Solo or BC. Continuing with Solo improves the WebShop reward, while largely retaining the Terminal-Bench Lite pass@1 gained in the first stage. In contrast, while continuing with BC improves WebShop performance, it also erases the initial Terminal-Bench Lite gains, reducing pass@1 to 1.5%, far below even Qwen-3.5-9B (26.4%). Thus, Solo could train one model on new domains in sequence, instead of training a model per domain and then merging them, e.g., via multi-teacher on-policy distillation (Ma et al., 2026; Yang et al., 2026b; Kimi Team et al., 2026).

### S10 · 3.2 Solo Provides an Effective Initialization for Online RL

[原文定位](https://arxiv.org/html/2612.31328v1#S3.SS2)

We show that Solo also serves as an effective initialization for subsequent online RL. While Solo enables agents to learn from offline trajectories without building or running environments, a verifiable environment is sometimes also available in practice. In this case, Solo can play the role of agentic pretraining, i.e., preparing the policy on offline trajectories before online RL. To this end, we train Solo, the BC baselines, and Qwen-3.5-9B with the same online RL recipe on WebShop and on 4-box Sokoban puzzles, and compare their performance before and after online RL (Figure 3).

Figure 5: Online RL from Solo hill climbs faster. Accuracy (%, pass@1) on the Sokoban development set during online RL on hard puzzles from each starting model, against (a) training time and (b) training steps.

As shown in Figure 3, Solo remains an effective starting point after online RL, achieving the best performance on five of six evaluations and close to the best on the sixth (WebShop in-distribution). For instance, on Sokoban, Solo with online RL outperforms Qwen-3.5-9B with online RL by up to 47.3 points, and Solo outperforms Qwen-3.5-9B with online RL on every difficulty level even before any online RL. In contrast, online RL does not recover the out-of-distribution performance lost by the BC baselines: BC remains at 0.0% on the goal-conditioned WebShop tasks, and online RL further lowers the Terminal-Bench Lite performance of both BC baselines. We conjecture that the success of Solo is due to its learning to reason about the environment from offline trajectories, which online RL can then amplify rather than build from scratch.

Furthermore, online RL from Solo hill climbs faster in both training time and training steps (Figure 5). For instance, Solo with online RL exceeds 75% accuracy after 30 training steps (43.5 B200 hours), while online RL from Qwen-3.5-9B and from BC stays below 55% even after 100 training steps.

### S11 · 3.3 Solo Learns from Weaker Supervision

[原文定位](https://arxiv.org/html/2612.31328v1#S3.SS3)

We show that Solo learns effectively from weaker supervision than existing offline training methods require. In practice, offline trajectories often lack the reasoning of the behavior policy, e.g., when they come from human experts or from proprietary models that hide their reasoning (OpenAI, 2024). Moreover, even when such reasoning is available, Solo matches or outperforms reasoning distillation, which uses this additional supervision while Solo does not. Furthermore, unlike behavior cloning, which typically relies on successful trajectories, Solo can further improve its performance by also learning from failed trajectories.

Figure 6: Solo matches or outperforms reasoning distillation without teacher reasoning. Accuracy (%, pass@1); reasoning distillation uses the reasoning traces of Kimi K2.6 (Sokoban) and DeepSeek-V3.2 (Terminal-Bench Lite). Sokoban results are over all test puzzles (1–5 boxes).

Learning without teacher reasoning. To compare with a method that uses the reasoning of the behavior policy, we consider supervised reasoning distillation (Guo et al., 2025; Guha et al., 2026), which fine-tunes the model on the full reasoning traces of a stronger teacher, i.e., Kimi K2.6 on Sokoban and DeepSeek-V3.2 on Terminal-Bench Lite. Note that this setup favors reasoning distillation, as Solo uses only the actions and observations of the same trajectories. Despite this disadvantage, Solo matches or outperforms reasoning distillation in pass@1 (Figure 6), e.g., 34.6% vs. 20.9% on Terminal-Bench Lite and 75.3% for both methods on Sokoban. Notably, reasoning distillation even falls below Qwen-3.5-9B on Terminal-Bench Lite, consistent with prior findings that small student models can sometimes struggle to learn from the reasoning of much stronger teachers (Mirzadeh et al., 2020; Li et al., 2025).

Successful

All

only

trajectories

\Delta

WebShop shopping (ID)

Accuracy

36.3

40.5

+ 4.2

Reward

62.3

66.8

+ 4.5

WebShop navigation (OOD)

Accuracy

64.2

66.8

+ 2.6

Figure 7: Failed trajectories improve Solo. Training Solo on all WebShop trajectories, including failed ones, rather than on successful ones only. Left: WebShop development score of each checkpoint (step 0 is Qwen-3.5-9B). Right: test accuracy (pass@1) and reward of the selected checkpoints on WebShop shopping (ID) and WebShop navigation (OOD).

Learning from failed trajectories. Since Solo conditions each self-supervised task on the outcome of the trajectory, it can also learn from failed trajectories, which behavior cloning typically discards. To examine this, we train Solo on WebShop with either only the successful human trajectories or all collected trajectories, including failed ones. As shown in Figure 7, training on all trajectories improves both the development score during training and the final performance, e.g., pass@1 from 36.3% to 40.5% on the original shopping task and from 64.2% to 66.8% on the goal-conditioned navigation tasks. In contrast, behavior cloning does not benefit from failed trajectories: BC trained on all trajectories performs far worse, and even reward-conditioned BC underperforms the success-filtered BC (Appendix B.2). One likely explanation for why Solo, unlike BC, benefits from failed trajectories is that reasoning about why actions led to failure helps it distinguish effective actions from sub-optimal ones.

### S12 · 3.4 Solo Scales with Test-Time Compute and Model Size

[原文定位](https://arxiv.org/html/2612.31328v1#S3.SS4)

We show that Solo scales with both test-time compute and model size. Since Solo trains the policy to reason about environment dynamics, this reasoning can be further exploited at test time by sampling more trajectories or by reasoning longer at each step. Furthermore, as Solo trains the current policy on its own responses, it can be applied to larger models without changing the recipe. We examine these two aspects in turn: test-time scaling and scaling to larger models.

Figure 8: Solo scales with test-time compute. Results on Terminal-Bench Lite. (a) pass@ k of each method; Solo matches the pass@8 of Qwen-3.5-9B with half as many attempts. (b, c) Gain over Qwen-3.5-9B in pass@1 and pass@3 as the per-step reasoning budget grows (0 disables reasoning).

Test-time scaling. Solo benefits more from test-time compute (Snell et al., 2025) than the baselines, both when sampling more trajectories and when reasoning longer at each step. First, we sample eight trajectories per task and report pass@ k (Chen et al., 2021b) on Terminal-Bench Lite (Figure 8(a)). Solo outperforms every baseline at every k and keeps its lead over Qwen-3.5-9B as k grows (+8.2 points at k=1 and +8.0 points at k=8 ), indicating that Solo solves tasks that Qwen-3.5-9B genuinely cannot solve, rather than only making its existing solutions more likely (Yue et al., 2025). As a result, Solo matches the pass@8 of Qwen-3.5-9B with only four attempts, while the BC baselines solve fewer tasks even with eight attempts (33.0% and 28.0%) than Solo does with one (34.6%). Next, we vary the per-step reasoning budget (Muennighoff et al., 2025) (Figure 8(b, c)). The gain of Solo over Qwen-3.5-9B grows beyond 1,024 tokens, reaching +8.2 and +10.2 points in pass@1 and pass@3 at 4,096 tokens, while reasoning distillation stays below the untrained baseline at every budget.

Terminal-Bench 2.1

Model

pass@1

pass@3

pass@5

Qwen-3.5-27B

41.8

54.4

59.6

+ Solo (ours)

46.7

59.7

62.9

gpt-oss-20B

13.0

19.9

22.5

+ Solo (ours)

15.5

24.4

28.1

Table 2: Scaling Solo to larger models and different architectures. Accuracy (%, pass@ k ) on Terminal-Bench 2.1 of Qwen-3.5-27B and gpt-oss-20B trained with Solo on the terminal trajectories.

Scaling to larger models and different model families. We examine whether the gains of Solo hold for models that may be larger or have a different architecture by training Qwen-3.5-27B and gpt-oss-20B (OpenAI, 2025a), a mixture-of-experts model, on the terminal trajectories and evaluating them on Terminal-Bench 2.1 (Table 2). We find that Solo improves both models at every k , improving pass@1 from 41.8% to 46.7% for Qwen-3.5-27B and from 13.0% to 15.5% for gpt-oss-20B, with similar or larger gains in pass@3 and pass@5 (e.g., +5.6 points in pass@5 for gpt-oss-20B). The gain on Qwen-3.5-27B (+4.9 points in pass@1) is comparable to that on Qwen-3.5-9B (22.7% to 27.4%, +4.7 points), suggesting that the benefit of Solo is not diminished as the initialization for Solo becomes stronger. Solo also improves gpt-oss-20B, which comes from a different model family and starts from a much lower success rate, indicating that Solo relies neither on properties specific to Qwen-3.5 models nor on a strong initial policy.

### S13 · 3.5 Analysis and Ablations

[原文定位](https://arxiv.org/html/2612.31328v1#S3.SS5)

In this section, we provide further analysis and ablations of Solo: a direct comparison with online RL, the choice of self-supervised task, and evidence that Solo better understands the environment. More experiments (e.g., whether the self-supervised reward tracks downstream performance and BC with reward conditioning) are in Appendix B.

Figure 9: Solo is more efficient than online RL. Accuracy (%) on the in-distribution Sokoban dev set for online RL and Solo, both from Qwen-3.5-9B and optimized with DAPO. Online RL interacts with the environment, while Solo uses only offline trajectories.

Direct comparison with online RL. We directly compare Solo trained only on offline trajectories with online RL from Qwen-3.5-9B on Sokoban. Both are optimized with the same DAPO objective, and differ only in their tasks: online RL interacts with the environment online and is rewarded by task success, while Solo solves self-supervised tasks built from offline trajectories. Note that Sokoban is a text-based environment, so online interaction is very cheap. Nevertheless, Solo reaches higher accuracy than online RL on Sokoban, and the gap is more significant when measured against training time (Figure 9), e.g., Solo reaches the final accuracy of online RL (53.0% after 853 B200 hours) 2.1 \times faster. We attribute this to two reasons. First, online RL is difficult to hill climb when the reward is sparse (Andrychowicz et al., 2017), i.e., when the initial policy rarely succeeds, while Solo builds easier, verifiable tasks that the policy can climb more quickly. Second, online RL requires multi-step rollouts (up to 32 steps for Sokoban), while Solo turns each trajectory into a single-step task, which makes each training step much cheaper.

Self-supervised task

Accuracy (%)

Jigsaw

47.5

Next observation prediction

57.0

Replacement detection (Solo)

89.3

Table 3: Choice of self-supervised RL task. Accuracy (%) on 1–2 box Sokoban puzzles.

Choice of self-supervised RL task. Beyond replacement detection, offline trajectories support other self-supervised tasks. We compare Solo’s replacement detection with two alternatives built from the same Sokoban trajectories: jigsaw (Noroozi and Favaro, 2016), which asks the policy to recover the original order of shuffled steps, and next observation prediction, which extends next token prediction (Radford et al., 2019; Brown et al., 2020) to agent trajectories by asking the policy to predict the observation that follows a sequence of actions. As shown in Table 3, replacement detection outperforms both alternatives on the in-distribution Sokoban evaluation. Moreover, next observation prediction relies on exact match being a feasible reward, which holds for Sokoban boards but not for domains such as terminal tasks, where long outputs are rarely predicted exactly and partial correctness would need to be judged by an LLM. In contrast, replacement detection only requires predicting a label for each step, which can be verified exactly in any domain. Details are in Appendix A.3.

Figure 10: Solo solves tasks in fewer steps. Mean number of moves per Sokoban game and steps per Terminal-Bench 2.1 task of Qwen-3.5-9B trained with each method.

Evidence of better environment understanding. If Solo helps the policy learn how its actions affect the environment, the policy should reach its goal with fewer unnecessary actions at evaluation time. We measure this efficiency as the mean episode length of Qwen-3.5-9B trained with each method (Figure 10). On Sokoban, Solo uses 46% fewer moves per game than the base Qwen-3.5-9B and 25–27% fewer than the BC baselines. On Terminal-Bench 2.1, Solo uses 28% fewer steps per task than the base model, whereas BC and BC + WM more than double the number of steps (by 126% and 102%, respectively). Finally, we also find that Solo’s self-supervised reward correlates positively with downstream task performance over the course of training (Figure 11 in Appendix B.1), further suggesting that learning to solve self-supervised tasks derived from offline interaction improves how the policy acts in the environment.

### S14 · 4 Related Work

[原文定位](https://arxiv.org/html/2612.31328v1#S4)

Learning from offline trajectories.

Unlike classical behavior cloning (BC) (Pomerleau, 1991), which imitates recorded actions of the behavior policy in an offline trajectory, reasoning distillation imitates the reasoning as well as the actions of a stronger LLM teacher (Zeng et al., 2024; Guo et al., 2025; Song et al., 2026; Guha et al., 2026). To reduce the mismatch between the reasoning of the stronger teacher and the student model being trained, recent work has proposed rewriting the teacher traces with the student (Karan et al., 2026; Mendes et al., 2026). Alternatively, offline RL methods estimate the value of recorded actions for the original task (Levine et al., 2020; Kumar et al., 2020). Like Solo, Early Experience (Zhang et al., 2026) also trains agents to reason about environment dynamics, predicting the states that follow their own alternative actions (i.e., implicit world modeling), but still requires executing these actions in the environment, trains with a supervised loss instead of RL, and requires a subsequent BC phase. Therefore, unlike Solo, which constructs self-supervised tasks to learn to reason about the environment with on-policy RL, these prior approaches learn from offline traces by imitating actions, reasoning, or dynamics.

Learning from online interaction. Online RL trains agents on the consequences of the actions they take in an environment, which has motivated building verifiable environments (Pan et al., 2025; Yang et al., 2025; Wang et al., 2026) and multi-step RL algorithms for LLM agents (Zhou et al., 2024; Wang et al., 2025). To improve sample efficiency, hybrid Q-learning combines offline trajectories with new online interaction (Song et al., 2023), and recent agentic methods extract more supervision from each online rollout, e.g., ECHO trains the policy to predict the terminal outputs that follow its commands (Shrivastava et al., 2026), and ROFT fine-tunes the agent on its own explanations of its online attempts without RL (Light et al., 2026). While these methods use different training signals, they all rely on running the environment to collect new experience during training. In contrast, Solo samples a single text rollout for each self-supervised task without executing any action in the environment, and, when an environment is available, can improve further with subsequent online RL (§3).

Self-supervised tasks for reasoning. Self-supervised learning constructs tasks from the data itself, e.g., predicting masked tokens (Devlin et al., 2019) or detecting tokens replaced with plausible alternatives (Clark et al., 2020). Recent work extends this idea to RL for reasoning on unlabeled text: Quiet-STaR and RLP reward reasoning that improves the prediction of subsequent text (Zelikman et al., 2024; Hatamizadeh et al., 2026), and Golden Goose turns passages into verifiable RL tasks by asking the model to recover a masked reasoning step among plausible alternatives, relying on a frontier model (GPT-5) to select the step and generate the distractors (Lu et al., 2026). Unlike Solo, these objectives are built on long-form reference text rather than offline agent trajectories. Additionally, these methods assume their reference is correct, while Solo can also learn from failed trajectories since the agent interaction still reflects the true environment dynamics.

### S15 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.31328v1#S5)

We proposed Solo, a framework for on-policy RL from offline agent trajectories that does not require building or running environments. Solo bypasses the environment bottleneck by turning each recorded trajectory into a self-supervised task. Specifically, it replaces selected actions or observations with plausible alternatives and rewards the policy for identifying the replacements in a single response. As the labels come from the task construction, Solo learns from trajectories of any origin, including human demonstrations, algorithmic solvers, and proprietary models that hide their reasoning, and from both successful and failed trajectories. Across WebShop, Sokoban, Terminal-Bench Lite, and Terminal-Bench 2.1, Solo outperforms behavior cloning and world modeling baselines, with the largest gains on harder tasks and under task and environment shifts. Solo also preserves performance on held-out environments and provides a strong initialization for subsequent online RL.

### S16 · Acknowledgements

[原文定位](https://arxiv.org/html/2612.31328v1#Sx1)

We thank the members of the AI Interaction and Learning (AIIL) team at Microsoft Research for their helpful discussions and feedback. We also thank Dongmei Zhang for her helpful feedback on this project. EM and AR are supported by the Microsoft Research Fellowship.

### S17 · References

[原文定位](https://arxiv.org/html/2612.31328v1#bib)

Andrychowicz et al. [2017]

Marcin Andrychowicz, Filip Wolski, Alex Ray, Jonas Schneider, Rachel Fong, Peter Welinder, Bob McGrew, Josh Tobin, Pieter Abbeel, and Wojciech Zaremba.

Hindsight experience replay.

Advances in Neural Information Processing Systems, 30, 2017.

Anthropic [2026]

Anthropic.

Introducing Claude Opus 4.6.

https://www.anthropic.com/news/claude-opus-4-6, February 2026.

Bengio et al. [2009]

Yoshua Bengio, Jérôme Louradour, Ronan Collobert, and Jason Weston.

Curriculum learning.

In Proceedings of the 26th Annual International Conference on Machine Learning, pages 41–48. ACM, 2009.

doi: 10.1145/1553374.1553380.

Brown et al. [2020]

Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al.

Language models are few-shot learners.

In Advances in Neural Information Processing Systems (NeurIPS), 2020.

doi: 10.48550/arXiv.2005.14165.

Chen et al. [2026]

Howard Chen, Noam Razin, Karthik R Narasimhan, and Danqi Chen.

Retaining by doing: The role of on-policy data in mitigating forgetting.

In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine Learning Research, pages 16479–16494. PMLR, 06–11 Jul 2026.

Chen et al. [2021a]

Lili Chen, Kevin Lu, Aravind Rajeswaran, Kimin Lee, Aditya Grover, Misha Laskin, Pieter Abbeel, Aravind Srinivas, and Igor Mordatch.

Decision Transformer: Reinforcement learning via sequence modeling.

In Advances in Neural Information Processing Systems, volume 34, 2021a.

Chen et al. [2021b]

Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, et al.

Evaluating large language models trained on code.

arXiv preprint arXiv:2107.03374, 2021b.

doi: 10.48550/arXiv.2107.03374.

Chen et al. [2020]

Ting Chen, Simon Kornblith, Mohammad Norouzi, and Geoffrey Hinton.

A simple framework for contrastive learning of visual representations.

In Proceedings of the 37th International Conference on Machine Learning, volume 119. PMLR, 2020.

doi: 10.48550/arXiv.2002.05709.

Chowdhury et al. [2024]

Neil Chowdhury, James Aung, Chan Jun Shern, Oliver Jaffe, Dane Sherburn, Giulio Starace, Evan Mays, Rachel Dias, Marwan Aljubeh, Mia Glaese, Carlos E. Jimenez, John Yang, Leyton Ho, Tejal Patwardhan, Kevin Liu, and Aleksander Madry.

Introducing SWE-bench Verified, 2024.

URL https://openai.com/index/introducing-swe-bench-verified/.

Clark et al. [2020]

Kevin Clark, Minh-Thang Luong, Quoc V Le, and Christopher D Manning.

ELECTRA: Pre-training text encoders as discriminators rather than generators.

In International Conference on Learning Representations, 2020.

doi: 10.48550/arxiv.2003.10555.

DeepSeek-AI et al. [2025]

DeepSeek-AI, Aixin Liu, Aoxue Mei, Bangcai Lin, Bing Xue, Bingxuan Wang, Bingzheng Xu, Bochao Wu, Bowei Zhang, Chaofan Lin, Chen Dong, et al.

DeepSeek-V3.2: Pushing the frontier of open large language models.

arXiv preprint arXiv:2512.02556, 2025.

Denain and Barber [2026]

Jean-Stanislas Denain and Chris Barber.

An FAQ on reinforcement learning environments.

Epoch AI, https://epoch.ai/gradient-updates/state-of-rl-envs, January 2026.

Devlin et al. [2019]

Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova.

BERT: Pre-training of deep bidirectional transformers for language understanding.

In Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers), 2019.

Espeholt et al. [2018]

Lasse Espeholt, Hubert Soyer, Remi Munos, Karen Simonyan, Vlad Mnih, Tom Ward, Yotam Doron, Vlad Firoiu, Tim Harley, Iain Dunning, et al.

IMPALA: Scalable distributed deep-RL with importance weighted actor-learner architectures.

In Proceedings of the 35th International Conference on Machine Learning, volume 80. PMLR, 2018.

Gandhi et al. [2026]

Kanishk Gandhi, Shivam Garg, Noah D Goodman, and Dimitris Papailiopoulos.

Endless Terminals: Scaling RL environments for terminal agents.

arXiv preprint arXiv:2601.16443, 2026.

Guha et al. [2026]

Etash Guha, Ryan Marten, Sedrick Keh, Negin Raoof, Georgios Smyrnis, Hritik Bansal, Marianna Nezhurina, Jean Mercat, Trung Vu, Zayne Sprague, et al.

OpenThoughts: Data recipes for reasoning models.

In International Conference on Learning Representations, 2026.

Guo et al. [2025]

Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Peiyi Wang, Qihao Zhu, Runxin Xu, Ruoyu Zhang, Shirong Ma, Xiao Bi, et al.

DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning.

Nature, 645(8081), 2025.

Ha and Schmidhuber [2018]

David Ha and Jürgen Schmidhuber.

World models.

arXiv preprint arXiv:1803.10122, 2018.

Hatamizadeh et al. [2026]

Ali Hatamizadeh, Syeda Nahida Akter, Shrimai Prabhumoye, Jan Kautz, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, and Yejin Choi.

RLP: Reinforcement as a pretraining objective.

In International Conference on Learning Representations, 2026.

doi: 10.48550/arXiv.2510.01265.

He et al. [2022]

Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollár, and Ross Girshick.

Masked autoencoders are scalable vision learners.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pages 15979–15988. IEEE, 2022.

doi: 10.1109/CVPR52688.2022.01553.

Hinton et al. [2015]

Geoffrey Hinton, Oriol Vinyals, and Jeffrey Dean.

Distilling the knowledge in a neural network.

In NIPS Deep Learning and Representation Learning Workshop, 2015.

Jimenez et al. [2024]

Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R Narasimhan.

SWE-bench: Can language models resolve real-world GitHub issues?

In International Conference on Learning Representations, 2024.

doi: 10.48550/arXiv.2310.06770.

Karan et al. [2026]

Aayush Karan, Sitan Chen, and Yilun Du.

Finetuning with sampling: SFT learns better than you think.

arXiv preprint arXiv:2610.02140, 2026.

doi: 10.48550/arXiv.2610.02140.

Kimi Team et al. [2025]

Kimi Team, Yifan Bai, Yiping Bao, Y. Charles, Cheng Chen, Guanduo Chen, Haiting Chen, Huarong Chen, Jiahao Chen, Ningxin Chen, et al.

Kimi K2: Open agentic intelligence.

arXiv preprint arXiv:2507.20534, 2025.

Kimi Team et al. [2026]

Kimi Team, Tongtong Bai, Yifan Bai, Yiping Bao, M. C., Jianfeng Cai, Xinyuan Cai, Peizhou Cao, Yuxuan Cao, Ziwei Chai, et al.

Kimi K3: Open frontier intelligence.

arXiv preprint arXiv:2607.24653, 2026.

Kingma and Ba [2015]

Diederik P. Kingma and Jimmy Ba.

Adam: A method for stochastic optimization.

In International Conference on Learning Representations, 2015.

doi: 10.48550/arXiv.1412.6980.

Kumar et al. [2019]

Aviral Kumar, Xue Bin Peng, and Sergey Levine.

Reward-conditioned policies.

arXiv preprint arXiv:1912.13465, 2019.

doi: 10.48550/arXiv.1912.13465.

Kumar et al. [2020]

Aviral Kumar, Aurick Zhou, George Tucker, and Sergey Levine.

Conservative Q-learning for offline reinforcement learning.

In Advances in Neural Information Processing Systems, volume 33, 2020.

doi: 10.48550/arXiv.2006.04779.

Levine et al. [2020]

Sergey Levine, Aviral Kumar, George Tucker, and Justin Fu.

Offline reinforcement learning: Tutorial, review, and perspectives on open problems.

arXiv preprint arXiv:2005.01643, 2020.

doi: 10.48550/arXiv.2005.01643.

Li et al. [2025]

Yuetai Li, Xiang Yue, Zhangchen Xu, Fengqing Jiang, Luyao Niu, Bill Yuchen Lin, Bhaskar Ramasubramanian, and Radha Poovendran.

Small models struggle to learn from strong reasoners.

In Findings of the Association for Computational Linguistics: ACL 2025, pages 25366–25394. Association for Computational Linguistics, 2025.

doi: 10.18653/v1/2025.findings-acl.1301.

Light et al. [2026]

Jonathan Light, Christopher Zhang Cui, Jeonghye Kim, Roger Creus Castanyer, Emiliano Penaloza, Zhengyan Shi, Alessandro Sordoni, Marc-Alexandre Côté, Xingdi Yuan, and Minseon Kim.

Shockingly simple self-retrospection improves agentic models without RL.

arXiv preprint arXiv:2609.35741, 2026.

doi: 10.48550/arXiv.2609.35741.

Lu et al. [2026]

Ximing Lu, David Acuna, Jaehun Jung, Jian Hu, Di Zhang, Shizhe Diao, Yunheng Zou, Shaokun Zhang, Brandon Cui, Mingjie Liu, et al.

Golden Goose: A simple trick to synthesize unlimited RLVR tasks from unverifiable internet text.

arXiv preprint arXiv:2601.22975, 2026.

doi: 10.48550/arXiv.2601.22975.

Ma et al. [2026]

Wenhan Ma, Jianyu Wei, Liang Zhao, Hailin Zhang, Bangjun Xiao, Lei Li, Qibin Yang, Bofei Gao, Yudong Wang, Rang Li, et al.

MOPD: Multi-teacher on-policy distillation for capability integration in LLM post-training.

arXiv preprint arXiv:2606.30406, 2026.

doi: 10.48550/arXiv.2606.30406.

MacDiarmid et al. [2025]

Monte MacDiarmid, Benjamin Wright, Jonathan Uesato, Joe Benton, Jon Kutasov, Sara Price, Naia Bouscal, Sam Bowman, Trenton Bricken, Alex Cloud, et al.

Natural emergent misalignment from reward hacking in production RL.

arXiv preprint arXiv:2511.18397, 2025.

doi: 10.48550/arXiv.2511.18397.

Mendes et al. [2026]

Ethan Mendes, Jungsoo Park, and Alan Ritter.

Making expert reasoning learnable with self-distillation.

arXiv preprint arXiv:2602.02405, 2026.

Merrill et al. [2026]

Mike A Merrill, Alexander G Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi, Jeong Yeon Shin, Thomas Walshe, et al.

Terminal-Bench: Benchmarking agents on hard, realistic tasks in command line interfaces.

In International Conference on Learning Representations, 2026.

Mirzadeh et al. [2020]

Seyed Iman Mirzadeh, Mehrdad Farajtabar, Ang Li, Nir Levine, Akihiro Matsukawa, and Hassan Ghasemzadeh.

Improved knowledge distillation via teacher assistant.

Proceedings of the AAAI Conference on Artificial Intelligence, 34(04):5191–5198, 2020.

doi: 10.1609/AAAI.V34I04.5963.

Moonshot AI [2026]

Moonshot AI.

Kimi K2.6: Advancing open-source coding.

https://www.kimi.com/blog/kimi-k2-6, April 2026.

Muennighoff et al. [2025]

Niklas Muennighoff, Zitong Yang, Weijia Shi, Xiang Lisa Li, Li Fei-Fei, Hannaneh Hajishirzi, Luke Zettlemoyer, Percy Liang, Emmanuel Candès, and Tatsunori Hashimoto.

s1: Simple test-time scaling.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 20286–20332. Association for Computational Linguistics, 2025.

doi: 10.18653/v1/2025.emnlp-main.1025.

Noroozi and Favaro [2016]

Mehdi Noroozi and Paolo Favaro.

Unsupervised learning of visual representations by solving jigsaw puzzles.

In European Conference on Computer Vision (ECCV), pages 69–84. Springer International Publishing, 2016.

doi: 10.1007/978-3-319-46466-4_5.

OpenAI [2024]

OpenAI.

Learning to reason with LLMs.

https://openai.com/index/learning-to-reason-with-llms/, September 2024.

OpenAI [2025a]

OpenAI.

gpt-oss-120b & gpt-oss-20b model card.

arXiv preprint arXiv:2508.10925, 2025a.

OpenAI [2025b]

OpenAI.

OpenAI o3 and o4-mini System Card.

https://openai.com/index/o3-o4-mini-system-card/, April 2025b.

OpenThoughts Agent team et al. [2026]

OpenThoughts Agent team, Snorkel AI, and Bespoke Labs.

OpenThoughts-TBLite: A High-Signal Benchmark for Iterating on Terminal Agents.

https://www.openthoughts.ai/blog/openthoughts-tblite, February 2026.

Pan et al. [2025]

Jiayi Pan, Xingyao Wang, Graham Neubig, Navdeep Jaitly, Heng Ji, Alane Suhr, and Yizhe Zhang.

Training software engineering agents and verifiers with SWE-Gym.

In Proceedings of the 42nd International Conference on Machine Learning, volume 267 of Proceedings of Machine Learning Research. PMLR, 2025.

doi: 10.48550/arXiv.2412.21139.

URL https://proceedings.mlr.press/v267/pan25g.html.

Pomerleau [1991]

Dean A Pomerleau.

Efficient training of artificial neural networks for autonomous navigation.

Neural Computation, 3(1):88–97, 1991.

doi: 10.1162/neco.1991.3.1.88.

Qwen Team [2026]

Qwen Team.

Qwen3.5: Towards native multimodal agents.

https://qwen.ai/blog?id=qwen3.5, February 2026.

Radford et al. [2019]

Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, and Ilya Sutskever.

Language models are unsupervised multitask learners.

OpenAI Blog, 2019.

Raoof et al. [2026]

Negin Raoof, Richard Zhuang, Marianna Nezhurina, Etash Guha, Atula Tejaswi, Ryan Marten, Charlie F. Ruan, Tyler Griggs, Alexander Glenn Shaw, Hritik Bansal, et al.

OpenThoughts-Agent: Data recipes for agentic models.

arXiv preprint arXiv:2606.24855, 2026.

doi: 10.48550/arXiv.2606.24855.

Salton and Buckley [1988]

Gerard Salton and Christopher Buckley.

Term-weighting approaches in automatic text retrieval.

Information Processing & Management, 24(5):513–523, 1988.

doi: 10.1016/0306-4573(88)90021-0.

Schmidhuber [2019]

Juergen Schmidhuber.

Reinforcement learning upside down: Don’t predict rewards–just map them to actions.

arXiv preprint arXiv:1912.02875, 2019.

doi: 10.48550/arXiv.1912.02875.

Schrader [2018]

Max-Philipp B. Schrader.

gym-sokoban.

https://github.com/mpSchrader/gym-sokoban, 2018.

Schulman et al. [2017]

John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov.

Proximal policy optimization algorithms.

arXiv preprint arXiv:1707.06347, 2017.

doi: 10.48550/arXiv.1707.06347.

Shao et al. [2024]

Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo.

DeepSeekMath: Pushing the limits of mathematical reasoning in open language models.

arXiv preprint arXiv:2402.03300, 2024.

Shenfeld et al. [2026]

Idan Shenfeld, Jyothish Pari, and Pulkit Agrawal.

RL’s razor: Why online reinforcement learning forgets less.

In International Conference on Learning Representations, 2026.

doi: 10.48550/arXiv.2509.04259.

Shoeybi et al. [2019]

Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper, and Bryan Catanzaro.

Megatron-LM: Training multi-billion parameter language models using model parallelism.

arXiv preprint arXiv:1909.08053, 2019.

doi: 10.48550/arXiv.1909.08053.

Shrivastava et al. [2026]

Vaishnavi Shrivastava, Piero Kauffmann, Ahmed Awadallah, and Dimitris Papailiopoulos.

ECHO: Terminal agents learn world models for free.

arXiv preprint arXiv:2605.24517, 2026.

doi: 10.48550/arXiv.2605.24517.

Snell et al. [2025]

Charlie Victor Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar.

Scaling LLM test-time compute optimally can be more effective than scaling parameters for reasoning.

In The Thirteenth International Conference on Learning Representations, 2025.

Song et al. [2023]

Yuda Song, Yifei Zhou, Ayush Sekhari, J. Andrew Bagnell, Akshay Krishnamurthy, and Wen Sun.

Hybrid RL: Using both offline and online data can make RL efficient.

In International Conference on Learning Representations, 2023.

doi: 10.48550/arXiv.2210.06718.

Song et al. [2026]

Yueqi Song, Ketan Ramaneti, Zaid Sheikh, Ziru Chen, Boyu Gou, Tianbao Xie, Yiheng Xu, Danyang Zhang, Apurva Gandhi, Fan Yang, et al.

Agent Data Protocol: Unifying datasets for diverse, effective fine-tuning of LLM agents.

In International Conference on Learning Representations, 2026.

doi: 10.48550/arXiv.2510.24702.

Tack et al. [2026]

Jihoon Tack, Philippe Laban, and Jennifer Neville.

LLMs get lost in evolving user intent.

arXiv preprint arXiv:2607.20734, 2026.

doi: 10.48550/arXiv.2607.20734.

Terminal-Bench Team [2026]

Terminal-Bench Team.

Terminal-Bench 2.1: A revision of Terminal-Bench 2.0 that fixes 28 tasks.

https://www.tbench.ai/news/terminal-bench-2-1, 2026.

Wang et al. [2026]

Bowen Wang, Dunjie Lu, Junli Wang, Tianyi Bai, Shixuan Liu, Zhipeng Zhang, Haiquan Wang, Hao Hu, Tianbao Xie, Shuai Bai, et al.

CUA-Gym: Scaling verifiable training environments and tasks for computer-use agents.

arXiv preprint arXiv:2605.25624, 2026.

doi: 10.48550/arXiv.2605.25624.

Wang et al. [2025]

Zihan Wang, Kangrui Wang, Qineng Wang, Pingyue Zhang, Linjie Li, Zhengyuan Yang, Xing Jin, Kefan Yu, Minh Nhat Nguyen, Licheng Liu, et al.

RAGEN: Understanding self-evolution in LLM agents via multi-turn reinforcement learning.

arXiv preprint arXiv:2504.20073, 2025.

doi: 10.48550/arXiv.2504.20073.

Xie et al. [2024]

Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao, Toh J Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, et al.

OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments.

In Advances in Neural Information Processing Systems, volume 37, 2024.

Yang et al. [2024]

John Yang, Carlos E Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press.

SWE-agent: Agent-computer interfaces enable automated software engineering.

In Advances in Neural Information Processing Systems, volume 37, 2024.

Yang et al. [2025]

John Yang, Kilian Lieret, Carlos Jimenez, Alexander Wettig, Kabir Khandpur, Yanzhe Zhang, Binyuan Hui, Ofir Press, Ludwig Schmidt, and Diyi Yang.

SWE-smith: Scaling data for software engineering agents.

In Advances in Neural Information Processing Systems, volume 38, pages 107402–107452. Neural Information Processing Systems Foundation, Inc. (NeurIPS), 2025.

doi: 10.52202/085713-3239.

Yang et al. [2026a]

Sidi Yang, Chaofan Tao, Jierun Chen, Tiezheng Yu, Ruoyu Wang, Yuxin Jiang, Yiming Du, Wendong Xu, Jing Xiong, Taiqiang Wu, Lifeng Shang, Xiaohui Li, Ngai Wong, and Haoli Bai.

What makes interaction trajectories effective for training terminal agents?, 2026a.

URL https://arxiv.org/abs/2606.03461.

Yang et al. [2026b]

Zhuolin Yang, Zihan Liu, Yang Chen, Wenliang Dai, Boxin Wang, Sheng-Chieh Lin, Chankyu Lee, Yangyi Chen, Dongfu Jiang, Jiafan He, et al.

Nemotron-Cascade 2: Post-training LLMs with cascade RL and multi-domain on-policy distillation.

arXiv preprint arXiv:2603.19220, 2026b.

Yao et al. [2022]

Shunyu Yao, Howard Chen, John Yang, and Karthik Narasimhan.

WebShop: Towards scalable real-world web interaction with grounded language agents.

In Advances in Neural Information Processing Systems, volume 35, pages 20744–20757. Neural Information Processing Systems Foundation, Inc. (NeurIPS), 2022.

doi: 10.52202/068431-1508.

Yu et al. [2025]

Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Weinan Dai, Tiantian Fan, Gaohong Liu, Juncai Liu, et al.

DAPO: An open-source LLM reinforcement learning system at scale.

In Advances in Neural Information Processing Systems, volume 38, 2025.

Yue et al. [2025]

Yang Yue, Zhiqi Chen, Rui Lu, Andrew Zhao, Zhaokai Wang, Yang Yue, Shiji Song, and Gao Huang.

Does reinforcement learning really incentivize reasoning capacity in LLMs beyond the base model?

In Advances in Neural Information Processing Systems, volume 38, 2025.

Zelikman et al. [2024]

Eric Zelikman, Georges Harik, Yijia Shao, Varuna Jayasiri, Nick Haber, and Noah D. Goodman.

Quiet-STaR: Language models can teach themselves to think before speaking.

arXiv preprint arXiv:2403.09629, 2024.

doi: 10.48550/arXiv.2403.09629.

Zeng et al. [2024]

Aohan Zeng, Mingdao Liu, Rui Lu, Bowen Wang, Xiao Liu, Yuxiao Dong, and Jie Tang.

AgentTuning: Enabling generalized agent abilities for LLMs.

In Findings of the Association for Computational Linguistics: ACL 2024, pages 3053–3077. Association for Computational Linguistics, 2024.

doi: 10.18653/v1/2024.findings-acl.181.

Zeng et al. [2026]

Aohan Zeng, Xin Lv, Zhenyu Hou, Zhengxiao Du, Qinkai Zheng, Bin Chen, Da Yin, Chendi Ge, Chenghua Huang, Chengxing Xie, et al.

GLM-5: From vibe coding to agentic engineering.

arXiv preprint arXiv:2602.15763, 2026.

Zhang et al. [2026]

Kai Zhang, Xiangchao Chen, Bo Liu, Tianci Xue, Zeyi Liao, Zhihan Liu, Xiyao Wang, Yuting Ning, Zhaorun Chen, Xiaohan Fu, et al.

Agent learning via early experience.

In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine Learning Research. PMLR, 2026.

Zheng et al. [2024]

Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao, Christos Kozyrakis, Ion Stoica, Joseph E Gonzalez, Clark Barrett, and Ying Sheng.

SGLang: Efficient execution of structured language model programs.

In Advances in Neural Information Processing Systems, volume 37, 2024.

Zhou et al. [2026]

Xuhui Zhou, Weiwei Sun, Qianou Ma, Yiqing Xie, Jiarui Liu, Weihua Du, Sean Welleck, Yiming Yang, Graham Neubig, Sherry Tongshuang Wu, and Maarten Sap.

Mind the Sim2Real gap in user simulation for agentic tasks.

arXiv preprint arXiv:2603.11245, 2026.

doi: 10.48550/arXiv.2603.11245.

Zhou et al. [2024]

Yifei Zhou, Andrea Zanette, Jiayi Pan, Sergey Levine, and Aviral Kumar.

ArCHer: Training language model agents via hierarchical multi-turn RL.

In Proceedings of the 41st International Conference on Machine Learning, volume 235. PMLR, 2024.

doi: 10.48550/arXiv.2402.19446.

Zhu et al. [2025a]

Yuxuan Zhu, Tengjun Jin, Yada Pruksachatkun, Andy Zhang, Shu Liu, Sasha Cui, Sayash Kapoor, Shayne Longpre, Kevin Meng, Rebecca Weiss, et al.

Establishing best practices in building rigorous agentic benchmarks.

In Advances in Neural Information Processing Systems, volume 38, pages 184435–184475. Neural Information Processing Systems Foundation, Inc. (NeurIPS), 2025a.

doi: 10.52202/085713-5547.

Zhu et al. [2025b]

Zilin Zhu, Chengxing Xie, Xin Lv, and slime Contributors.

slime: An LLM post-training framework for RL scaling.

https://github.com/THUDM/slime, 2025b.

GitHub repository. Corresponding author: Xin Lv.

### S18 · A.1 Baselines

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS1)

As mentioned at the beginning of §3, we compare Solo with two offline baselines that train \pi_{\theta} on \mathcal{D}_{\mathtt{off}} with supervised fine-tuning. We use the notation of §2.1: each trajectory \tau=(p,a_{0},\ldots,a_{T-1},o_{T},r)\in\mathcal{D}_{\mathtt{off}} has interaction history h_{t}=(p,a_{0},\ldots,o_{t}) at step t . Following common practice, both baselines train only on successful trajectories, i.e., those with r=1 (filtered behavior cloning). As we find in Appendix B.2, this is the most favorable choice for the BC baseline.

Behavior cloning (BC). BC treats each recorded action a_{t} as a token sequence and minimizes its negative log-likelihood given the preceding history:

\mathcal{L}_{\mathtt{BC}}(\theta)=-\,\mathbb{E}_{\tau\sim\mathcal{D}_{\mathtt{off}}}\left[\mathbb{1}[r=1]\sum_{t=0}^{T-1}\log\pi_{\theta}(a_{t}\mid h_{t})\right].

(3)

BC + World Modeling (BC + WM). BC + WM extends Eq. (3) by also training \pi_{\theta} to predict the observation that the environment returns after each action. This amounts to applying the negative log-likelihood loss to all action and observation tokens of each successful trajectory:

\mathcal{L}_{\mathtt{BC+WM}}(\theta)=-\,\mathbb{E}_{\tau\sim\mathcal{D}_{\mathtt{off}}}\left[\mathbb{1}[r=1]\sum_{t=0}^{T-1}\Big(\log\pi_{\theta}(a_{t}\mid h_{t})+\log\pi_{\theta}(o_{t+1}\mid h_{t},a_{t})\Big)\right].

(4)

The second term trains \pi_{\theta} as an implicit world model of the environment, similar to Zhang et al. [2026]’s implicit world modeling objective.

Reasoning distillation. When the offline trajectories include the reasoning traces of the behavior policy, reasoning distillation extends Eq. (3) by training \pi_{\theta} on each reasoning trace together with the action it justifies. We use this baseline on Sokoban, whose trajectories include the reasoning of Kimi K2.6, and on Terminal-Bench Lite, whose DeepSeek-V3.2 trajectories include the per-step analysis and plan of the agent (o3 trajectories have no reasoning and contribute only actions).

### S19 · A.2 Training and Evaluation Details

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS2)

Common setup. All methods start from an off-the-shelf model, which for most of our experiments is Qwen-3.5-9B [Qwen Team, 2026], and are trained on a single node with 8 NVIDIA B200 GPUs using the slime framework [Zhu et al., 2025b] (Megatron-LM [Shoeybi et al., 2019] for training and SGLang [Zheng et al., 2024] for rollouts). Solo uses DAPO [Yu et al., 2025]: group-normalized advantages with a token-level loss, asymmetric clipping ( \epsilon_{\text{low}}=0.2 , \epsilon_{\text{high}}=0.28 ), dynamic sampling that discards groups whose rewards are all equal, and truncated importance sampling [Espeholt et al., 2018] with clip =2.0 .

When a response does not close its reasoning or does not produce a valid label sequence within the length limit, we apply budget forcing [Muennighoff et al., 2025]: we append a short instruction that asks for the final answer, let the model generate a few more tokens, and exclude the forced tokens from the loss. The inclusion of budget forcing in our pipeline is a deviation from the canonical DAPO implementation. However, this choice allows us to train with smaller token budgets and get reward on a large percentage of reasoning traces.

We use Adam [Kingma and Ba, 2015] with a constant learning rate of 10^{-6} , weight decay 0.1, and 8 rollouts per task sampled with temperature 1.0. Each position is selected for replacement with probability \alpha=0.3 , and at least one position is always replaced.

### S20 · Environment-specific settings.

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS2.SSS0.Px1)

Table 4 summarizes the environment-specific training settings. For the replacement selection process from §2.2, when actions and observations are tightly coupled, as in Sokoban, we instead sample action–observation pairs (a_{t},o_{t+1}) together. When the offline data contain multiple behavior policy rollouts per task, as with terminal tasks, we either sample from the trajectory or replace the selected step with the step from another trajectory of the same task that has the highest TF-IDF [Salton and Buckley, 1988] cosine similarity to it. For Qwen-3.5-27B terminal training, we find that the 9B training task is too easy, as before any training, the base model already detects corruptions drawn from the same trajectory almost perfectly (balanced accuracy 0.94, versus 0.67 for the 9B base model), so these examples quickly saturate and contribute little learning signal. We therefore draw every replacement from another trajectory of the same task, without falling back to the trajectory itself, and replace actions and observations. We set \alpha=0.1 within a window covering 75% of the trajectory. We also add back DAPO’s overlong penalty over the last 4,096 of the 16,384 response tokens, since 27B responses otherwise grew until most reached the cap. gpt-oss-20B uses the 9B settings unchanged, with prompts and responses rendered in its harmony chat format.

WebShop

Sokoban

Terminal tasks

Offline trajectories

Human (986 train)

Kimi K2.6 (2,000)

o3 + DeepSeek-V3.2 (9,235)

Tasks per step \times rollouts

32\times 8

8\times 8

16\times 8

Max response length

8,192

16,384 + 4,096 (forced)

16,384

KL coefficient

0

0.001

0

Training steps (selected)

300 (200)

600 (500)

300 (300)

Replaced positions

actions, observations

actions, observations

observations

Reward

0.9\, EM +\,0.1\, format

EM - overlong penalty

0.9\, EM +\,0.1\, format

Outcome conditioning

reward breakdown

solved / unsolved

episode reward

Table 4: Environment-specific settings of Solo training. EM denotes the exact-match reward over the predicted label sequence. Training steps report the total number of steps and, in parentheses, the step of the selected checkpoint.

Baseline training. BC, BC + WM, and reasoning distillation use Adam with a learning rate of 10^{-5} , cosine decay to 10^{-6} with 10% warmup, weight decay 0.1, and (\beta_{1},\beta_{2})=(0.9,0.95) . All baseline methods are trained under an identical number of optimizer steps and checkpoint selection as Solo.

### S21 · Datasets and development for offline learning.

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS2.SSS0.Px2)

All methods within a domain learn from the same pool of recorded agent trajectories: Solo uses successful and failed trajectories, while BC and BC+WM imitate only the successful ones.

On WebShop [Yao et al., 2022], we use the human demonstrations released with the benchmark after deduplication with the test and development sets: 986 training trajectories, 504 of which end in a successful purchase.

On Sokoban, we use 2,000 trajectories of Kimi K2.6 [Moonshot AI, 2026] on procedurally generated puzzles, of which 1,985 solve the puzzle; test puzzles have maps disjoint from the training puzzles.

On Terminal-Bench, we combine two public trajectory datasets: Endless Terminals [Gandhi et al., 2026], o3 [OpenAI, 2025b] attempts on automatically generated Linux tasks with verified outcomes, and Terminal-Lego [Yang et al., 2026a], DeepSeek-V3.2 [DeepSeek-AI et al., 2025] attempts with success rewards.

After quality filtering and removing tasks that overlap with the downstream evals, SOLO trains on 9,235 trajectories (7,232 DeepSeek-V3.2, 2,003 o3; 7,553 successful) and BC on the 5,904 successful ones (4,701 DeepSeek-V3.2, 1,203 o3).

For terminal tasks, SOLO’s corrupted observations can also be taken from sibling trajectories: other attempts at the same task, recorded from a different point in the environment.

These siblings come from all attempts at the same task, including trajectories by models whose data we never train on: Terminal-Lego’s attempts by GLM-5 [Zeng et al., 2026], Claude Opus 4.6 [Anthropic, 2026] and Qwen3.5-Plus [Qwen Team, 2026] on the same tasks, alongside other DeepSeek-V3.2 and o3 attempts.

On WebShop and Sokoban, we select the checkpoint with the best score on a held-out development set: 400 development goals for WebShop taken from the 1,000-goal development set and 1,000 development puzzles for Sokoban.

For terminal tasks, we report the final checkpoint performance for every method and model.

### S22 · Online RL.

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS2.SSS0.Px3)

For the online RL experiments (§3), we start from each checkpoint and train with the same recipe with a binary task-success reward. On WebShop, we train for 120 training steps with 32 goals \times 8 episodes per training step on 10,587 training goals, with at most 15 steps per episode with the same DAPO with budget-forcing recipe we used for Solo. On Sokoban, we train for 100 training steps with 16 puzzles \times 16 episodes per training step on 10,000 newly generated 4-box puzzles (the hard difficulty mentioned in §3), with at most 32 moves and 4,096 reasoning tokens per move. Due to computational constraints, we disabled dynamic sampling for all Sokoban RL runs used in Figure 5. However, dynamic sampling was used in Figure 9 for a completely matched setup with Solo.

Finally, we select the checkpoint with the best development success rate. For Sokoban, we create a new 400-example development set with 4-box tasks that are in-distribution to the online RL training dataset.

### S23 · Evaluation.

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS2.SSS0.Px4)

Earlier steps’ reasoning is kept in the history for all evaluations (except for gpt-oss-20B, whose harmony chat template automatically strips earlier reasoning), and reasoning longer than the per-step budget is force-closed.

•

WebShop. We evaluate on 500 test goals with 3 seeds, temperature 0.4, top- p 0.95, at most 15 steps, and 2,048 reasoning plus 128 action tokens per step. A task is successful if its reward is exactly 1. The goal-conditioned tasks are built from 500 random walks from the test goals; we use the 420 targets at depths 2–6 (84 per depth), and a task is successful if the agent reaches the target product page with matching options.

•

Sokoban. We evaluate on 200 in-distribution puzzles (1–2 boxes) and 100 puzzles each with 3, 4, and 5 boxes, with 3 seeds, temperature 0.4, at most 64 moves, and 4,096 reasoning tokens per move. All puzzles are generated with grid sizes 7–9 and wall densities 0, 0.05, and 0.10, and are disjoint from the training puzzles.

•

Terminal-Bench Lite. We evaluate on the 100 tasks of OpenThoughts-TBLite with a custom harness following the rollout format of Endless Terminals [Gandhi et al., 2026], 8 seeds, temperature 0.6, at most 16 steps, and 4,096 reasoning tokens plus a maximum of 8,192 action tokens per step. Difficulty groups follow the annotations of each task, i.e., easy, medium, and hard (which also includes tasks designated ‘expert’ and ‘very hard’). A trial is successful if the verifier reward is 1.

•

Terminal-Bench 2.1. We evaluate on the 89 tasks of Terminal-Bench 2.1 [Terminal-Bench Team, 2026] with the official Terminus 2 harness [Merrill et al., 2026] and 5 seeds, following the official evaluation setting. Because we run tasks in gVisor11

1

https://gvisor.dev/ sandboxes with limited CPU compute, we increase each task’s maximum run time by 3\times . Difficulty groups follow the human annotations of each task, i.e., easy, medium, and hard. A trial is successful if the verifier reward is 1.

We report pass@1 as the per-task success rate averaged over seeds and tasks, and pass@ k with the unbiased estimator of Chen et al. [2021b]. In tables, bold indicates the best result.

### S24 · A.3 Alternative Self-Supervised Tasks

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS3)

We describe the two alternative self-supervised tasks in Table 3 using the notation of §2. Both tasks are built from the same offline trajectories \tau=(p,a_{0},\ldots,a_{T-1},o_{T},r)\in\mathcal{D}_{\mathtt{off}} as Solo, use a single-step prompt q with a target y determined by \tau , and are trained with the same exact-match reward r_{\mathtt{SSL}}(\hat{y},y)=\mathbb{1}[\hat{y}=y] and DAPO.

### S25 · Jigsaw.

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS3.SSS0.Px1)

Following Noroozi and Favaro [2016], we shuffle the steps of a trajectory and ask the policy to recover their original order. We keep the prompt p and the terminal observation o_{T} fixed, and sample two independent random permutations: \sigma over the intermediate observations \{1,\ldots,T-1\} and \rho over the actions \{0,\ldots,T-1\} . The shuffled sequence is \hat{\tau}=(p,a_{\rho(0)},o_{\sigma(1)},\ldots,o_{\sigma(T-1)},a_{\rho(T-1)},o_{T}) , and the target \mathbf{y}=(\sigma^{-1},(a_{0},\ldots,a_{T-1})) consists of the original order of the intermediate observations and the original action sequence. The policy receives a reward of 1 only if both are exactly correct.

### S26 · Next observation prediction.

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS3.SSS0.Px2)

Analogous to next token prediction [Radford et al., 2019, Brown et al., 2020], we ask the policy to predict the observation that results from a sequence of actions. We sample a contiguous segment of length n starting at step t , and give the policy the starting observation o_{t} and the actions (a_{t},\ldots,a_{t+n-1}) , with the intermediate observations o_{t+1},\ldots,o_{t+n-1} hidden. The target is the resulting observation, i.e., y=o_{t+n} .

### S27 · A.4 Alternative Reward Designs

[原文定位](https://arxiv.org/html/2612.31328v1#A1.SS4)

Early in the project, we tried alternatives to the exact-match reward used in all Solo experiments, but found that these rewards tended to generalize poorly. Specifically, we experimented with trajectory-level F1-score and accuracy rewards, which could give a trajectory a positive reward (partial credit) even if not all replacement actions and observations were detected correctly. We believe that optimizing with these reward choices did not transfer to downstream task success since suboptimal reasoning was often rewarded without explicit credit assignment. During the exact match reward training runs in the paper, we did compute and log F1-score and accuracy rewards, and found them to plateau in far fewer steps than exact-match reward, which may also explain this result.

### S28 · Appendix B Additional Results

[原文定位](https://arxiv.org/html/2612.31328v1#A2)

Figure 11: The self-supervised reward tracks downstream performance. Solo reward (left axis) and downstream performance (right axis) over training. (a) shows Solo’s results on WebShop reward on training batches and on held-out trajectories, and the WebShop dev score. (b) presents Solo’s reward on Sokoban training batches and the in-distribution solve rate. Training rewards are smoothed with an exponential moving average. The step 0 point is the untrained Qwen-3.5-9B.

### S29 · B.1 Self-Supervised Reward and Downstream Performance

[原文定位](https://arxiv.org/html/2612.31328v1#A2.SS1)

We examine whether the self-supervised reward of Solo tracks downstream performance by comparing them across training checkpoints on WebShop and Sokoban (Figure 11). On WebShop, the held-out reward and downstream performance are strongly correlated, with a Pearson correlation r=0.92 . However, after around 180 training steps, the self-supervised reward plateaus, and the downstream performance fluctuates around 65%.

Interestingly, in some domains, the downstream gains appear only after a delay of several training steps. For instance, on Sokoban, the solve rate barely changes early in training while the Solo reward rises quickly, and improves substantially only later. Thus, progress on the self-supervised task can take time to transfer to the downstream task, and early checkpoints may understate the final improvement.

While these results do not establish a causal link between optimizing Solo’s reward (improving at the self-supervised learning task) and downstream performance, they, along with the rest of the downstream evaluations in the paper, suggest that progress on the self-supervised task translates into downstream gains. Finally, the figure also suggests that the self-supervised reward can serve as a useful signal to monitor training.

### S30 · B.2 Behavior Cloning Ablations

[原文定位](https://arxiv.org/html/2612.31328v1#A2.SS2)

In-Dist.

Out-of-Dist.

(shopping)

(navigation)

Data

Model

pass@1

Reward

pass@1

–

Qwen-3.5-9B

25.5

54.7

56.6

Success

BC

45.9

65.7

0.0

BC + WM

50.5

68.8

35.8

All

BC

29.7

55.6

0.5

BC + WM

45.1

67.4

27.4

BC, reward-cond.

43.0

63.8

0.0

Table 5: Unlike Solo, BC cannot learn from failed trajectories. Results of Qwen-3.5-9B trained on successful WebShop trajectories only or on all trajectories, including failed ones. Red shading indicates the drop from the same variant trained on successful trajectories only (BC for reward-conditioned BC).

In Figure 7, we demonstrated how, on WebShop, Solo benefits from adding additional failed trajectories to the training dataset. In this section, we investigate whether adding failures also benefits BC.

Table 5 compares each BC variant trained on successful trajectories only with the same variant trained on all trajectories, including failed ones. Unlike Solo, no BC variant benefits from failed trajectories. Adding them lowers BC from 45.9% to 29.7% pass@1 in distribution, barely above Qwen-3.5-9B (25.5%), and lowers BC + WM from 50.5% to 45.1% in distribution and from 35.8% to 27.4% on navigation. Since Solo conditions the policy on the outcome of each trajectory, we also train BC on all trajectories with the same reward conditioning. Reward conditioning recovers most of the drop (43.0%) but still does not improve over BC trained on successful trajectories only, and BC and reward-conditioned BC still fail on navigation ( \leq 0.5%). In contrast, Solo improves with failed trajectories both in distribution (36.3% to 40.5%) and out of distribution (64.2% to 66.8%; Figure 7). This suggests that the gains of Solo come from reasoning about the trajectories, including why failed actions fail, rather than from imitating them or conditioning on their outcomes.
