---
schema_version: 1
kind: original_snapshot
title: Resolution as Attention for Efficient Agent Memory Perception
source_id: paper-36f571ac-e043-43eb-a5c0-7dc017691c7c
source: arXiv
authors:
- Xiang, Siqi
- Xu, Zhipeng
- Liu, Shengrui
- Chen, Zulong
- Miao, Chunyan
- Lu, Shijian
published_at: '2026-11-18'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.24422v1
captured_at: '2026-12-24T14:41:40.214000+00:00'
content_sha256: a395dbdcdb7e7cc5bb6ed511ba36aa48fa0a5564a23965db7959f392d3105fb2
coverage: full_text
research_coverage: full_text
---

# Resolution as Attention for Efficient Agent Memory Perception

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.24422v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.24422v1)；响应 SHA-256：`ff99460bec77094d1eb1d7648b3bcb9a04866ed87c2cdad930efc72aeff94506`；抓取时间：2026-12-24T14:40:52.096557+00:00。
- [text/html](https://arxiv.org/html/2611.24422v1)；响应 SHA-256：`eb3437a5f41e7dbb01098aa4312655cc7bf26a7ef2236fead3861acfc2de7222`；抓取时间：2026-12-24T14:40:54.826385+00:00。

## 抽取正文

### S1 · Resolution as Attention for Efficient Agent Memory Perception

[原文定位](https://arxiv.org/html/2611.24422v1)

Siqi Xiang

Affiliation: Nanyang Technological University

Zhipeng Xu

Affiliation: Alibaba Group sxiangag.github.io/resolution-as-attention

Shengrui Liu

Affiliation: Nanyang Technological University

Zulong Chen

Affiliation: Alibaba Group sxiangag.github.io/resolution-as-attention

Chunyan Miao

Affiliation: Nanyang Technological University

Shijian Lu

††thanks: Corresponding author.

Affiliation: Nanyang Technological University

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.24422v1#abstract1)

LLM-based agents accumulate extensive interaction histories when solving complex, long-horizon tasks, making efficient memory management critical to their performance and scalability.

While existing memory management methods primarily focus on what to retain or retrieve, they often overlook how much perceptual detail should be allocated to individual past interactions.

We posit that effective agent memory depends not only on the information preserved, but also on the granularity at which each past interaction is perceived.

Motivated by this insight, we propose Resolution as Attention (RAA), a memory perception mechanism that uses visual resolution as a means of attention allocation across interaction histories.

RAA renders past interactions as images and dynamically adjusts their resolution at every step according to their relevance to the agent’s upcoming decision, preserving fine-grained information for critical interactions while reducing visual-token consumption for less relevant ones.

To adaptively determine the perceptual fidelity of each interaction, we train a lightweight relevance estimator with teacher-model guidance and further optimize it to preserve the agent’s decision consistency at a reduced visual-token cost.

Experiments across multiple tasks and backbones show that RAA reduces token consumption by over 50% without compromising task performance.

Moreover, RAA can be integrated as a plug-in perception layer with existing memory management methods, yielding further token savings and revealing adaptive perception as a complementary dimension of agent memory.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.24422v1#S1)

LLM-based agents have demonstrated remarkable capabilities in long-horizon tasks that unfold over multiple rounds of interactions [42, 21, 9, 30, 29].

Reaching beyond single-pass answer generation, they autonomously complete complex tasks that once required sustained human effort, such as software engineering [40, 32], web research [47, 12], and computer use [37, 18].

Crucial to this success is agent memory, which condenses the ever-growing interaction history into a compact context and thereby enables agents to carry their experience across long horizons coherently [46, 6].

Given that protracted interactions easily inflate the LLM’s context, condensing the history into a concise representation has become a critical challenge for agent memory, with retrieval and compression emerging as the two predominant approaches.

As shown in Fig. 1(a), retrieval stores the history in external memory and recalls relevant episodes when needed [16, 3, 38, 48].

Despite their effectiveness, these methods are fundamentally bounded by the quality of the retrieved context, as any episode left unrecalled is withheld from the agent [39, 44].

As shown in Fig. 1(b), compression, on the other hand, condenses the accumulated history into a compact form, often through summarization [36, 10] or pruning [13, 17].

While keeping the context concise, compression irreversibly abstracts away fine-grained information, which can be critical to subsequent decisions [13].

Recent advances in optical context compression further explore replacing textual content with images, which can be read through fewer visual tokens, as shown in Fig. 1(b) [34, 35, 2, 4].

While achieving substantial compression gains, these methods typically compress the history at a uniform rate or according to a fixed policy [4, 23, 11, 25].

Such uniformity leads to a waste of visual tokens on irrelevant interactions, or insufficient detail for critical ones, which hinders the agent’s performance.

Figure 1:

Comparison of existing memory management approaches and Resolution as Attention.

(a) Retrieval is bounded by retrieval quality.

(b) Textual compression permanently discards fine-grained details, while optical compression applies the same compression rate regardless of relevance.

(c) RAA perceives each interaction at a resolution scaled by its relevance to the upcoming decision.

We posit that the effectiveness of agent memory depends on the granularity at which each past interaction is perceived by the agent, and that this granularity should vary across interactions and evolve as the task progresses.

Building on this insight, we propose Resolution as Attention (RAA), a memory perception mechanism that imposes attention on each past interaction by controlling the resolution at which it is read.

Inspired by human vision, in which attention is allocated through the precision of visual perception [43], Resolution as Attention renders each past interaction as an image and scales its resolution according to its relevance to the upcoming decision.

By dynamically calibrating the resolution of each past interaction, RAA efficiently reduces token consumption while preserving the agent’s performance.

To make RAA compatible with off-the-shelf agents, we decouple resolution allocation from the agent itself.

The resolution is decided by a lightweight module before the agent perceives the memory, and is realized purely by resizing images rendered from the original textual content.

The agent therefore requires no additional training to control the perception process, allowing RAA to be plugged into vision-capable agents as a perception layer.

We instantiate Resolution as Attention with a lightweight relevance estimator fine-tuned from Qwen3-Reranker-0.6B [45], which judges the relevance of each past interaction to the upcoming decision given the task and the latest interaction.

A learnable normalized sigmoid mapping then translates this relevance into the resolution at which each interaction is perceived.

We train RAA in two stages.

In the first stage, the relevance estimator is fine-tuned to match the relevance scores assigned by a teacher model on high-scoring trajectories.

In the second stage, the estimator and the mapping are jointly calibrated with reinforcement learning, which rewards preserving the agent’s original decisions with fewer visual tokens.

The agent itself remains frozen during both stages, allowing RAA to be trained once and transferred to other agents without further fine-tuning.

Experiments on ClawGym-Bench [1] show that RAA reduces history token consumption by up to 57.5% across all three agents [20, 19, 26], two of which are unseen during training.

It consistently maintains comparable task performance and achieves the lowest tokens per task among all baselines.

We also demonstrate that RAA, serving as a memory perception layer, generalizes across existing memory management methods [10, 38, 13], further reducing their token consumption by up to 54.1% while preserving task performance.

Our main contributions are summarized as follows:

•

We introduce memory perception as a dimension of agent memory, complementary to retrieval and compression, dictating the granularity at which each past interaction is perceived. We realize efficient memory perception through Resolution as Attention, which casts the agent’s attention over its memory as image resolution. To the best of our knowledge, our approach is the first to allocate perceptual attention across past interactions according to their evolving relevance to the upcoming decision.

•

We design Resolution as Attention as a lightweight perception layer, comprising a relevance estimator and a normalized sigmoid mapping. Orthogonal to both the agent and its underlying memory, RAA transfers to unseen off-the-shelf agents and composes with existing memory management methods without additional fine-tuning.

•

Extensive experiments on ClawGym-Bench with Qwen-3.8-27B [20], Qwen-3.6-27B [19], and Kimi-K3 [26] show that Resolution as Attention substantially reduces token consumption while preserving task performance, outperforming all baselines. Ablations and analyses further validate the effectiveness of each component and training stage, as well as the generalization of Resolution as Attention to existing memory management methods.

Figure 2:

Overview of Resolution as Attention.

Relevance estimation scores each past interaction against the task and the latest interaction, and resolution-controlled rendering maps these scores to the scales at which the interactions are perceived by the agent.

### S4 · Long-horizon LLM agents.

[原文定位](https://arxiv.org/html/2611.24422v1#S2.SS0.SSS0.Px1)

Leveraging the reasoning and tool-use capabilities of LLMs, LLM agents have advanced to tackling complex tasks through iterative interaction with external environments [42, 21, 30].

Recent efforts have explored the use of agents in software engineering [40, 32], web research [47, 12], and computer use [37, 18], where tasks typically unfold over extended sequences of interactions.

These interactions generate an expanding history of reasoning, actions, and observations that informs subsequent decisions.

The input context thus grows with the interaction horizon, making memory management a central challenge for long-horizon LLM agents [46, 6].

### S5 · Agentic memory management.

[原文定位](https://arxiv.org/html/2611.24422v1#S2.SS0.SSS0.Px2)

Given the finite context window of LLMs, various approaches have been proposed to manage agent memory [46, 6].

These methods primarily follow two paradigms, namely retrieval and compression.

Retrieval-based methods store past interactions in an external memory and recall relevant episodes into the context on demand.

MemGPT [16] organizes memory into an operating-system-like hierarchy, while Mem0 [3] and A-MEM [38] store memory as interconnected nodes.

Their effectiveness, however, hinges on the retrieval quality, as episodes that are unrecalled remain invisible to the agent [39, 44].

Compression-based methods instead condense the interaction history into a compact representation.

ACON [10] and ReSum [36] periodically summarize the history, while observation masking [13] and LLMLingua-style [7, 17, 8] methods prune earlier history.

However, these methods irreversibly discard fine-grained information that may be critical to subsequent decisions [13].

Retrieval and compression determine which content is recalled or retained, whereas Resolution as Attention adjusts the granularity at which the memory is perceived.

### S6 · Optical context compression.

[原文定位](https://arxiv.org/html/2611.24422v1#S2.SS0.SSS0.Px3)

In recent research, optical context compression has emerged as a promising direction for long-context compression.

Utilizing the Optical Character Recognition (OCR) capabilities of vision-language models, it renders text into images that can be read through fewer visual tokens.

DeepSeek-OCR [34, 35] and Glyph [2] show that text can be decoded from rendered images at substantial compression ratios.

AgentOCR [4] extends this to agent memory, training the agent to control the compression rate and read from the rendered image.

MemOCR [23] trains a model to rewrite its memory into rich text that emphasizes crucial information through layout.

OCR-Memory [11] and VERA [25] further explore downsampling older interactions by recency.

However, these methods either compress the memory at a uniform rate or by a fixed recency policy.

Resolution as Attention instead treats memory reading as perception, using image resolution as a means to control the granularity at which each past interaction is perceived.

This perceptual perspective opens a dimension of agent memory orthogonal to existing retrieval and compression methods by making memory reading interaction-wise, decision-aware, and non-destructive.

### S7 · 3 Preliminaries

[原文定位](https://arxiv.org/html/2611.24422v1#S3)

We first formalize the long-horizon agent setting in which the interaction history accumulates over time (Sec. 3.1), then introduce text-rendered memory, where the resolution of each image determines its perceptual fidelity (Sec. 3.2).

### S8 · 3.1 Problem Formulation

[原文定位](https://arxiv.org/html/2611.24422v1#S3.SS1)

Consider an agent solving long-horizon tasks through multiple rounds of interactions.

Given the task description D , at each step t , the agent \pi generates reasoning content r_{t} followed by an action a_{t} , and the environment responds with an observation o_{t} .

We denote the i -th interaction as h_{i}=(r_{i},a_{i},o_{i}) and the history before step t as \mathcal{H}_{t}=(h_{1},\dots,h_{t-1}) .

The agent produces the next reasoning content and action conditioned on the task and the history:

(r_{t},a_{t})\sim\pi(\cdot\mid D,\mathcal{H}_{t}).

(1)

Since every interaction is appended to \mathcal{H}_{t} , the context inflates as the task proceeds.

In this work, we treat \pi as a frozen vision-capable agent and study how to present \mathcal{H}_{t} to it at a lower token cost according to the relevance of each interaction h_{i} to the upcoming decision at step t .

### S9 · 3.2 Text-Rendered Memory

[原文定位](https://arxiv.org/html/2611.24422v1#S3.SS2)

Rendering text into images makes the detail of each interaction adjustable through resolution.

We render each past interaction h_{i} into a canonical image I_{i}=\mathcal{R}(h_{i}) of width W_{i} and height L_{i} , which remains unchanged throughout the task.

When reading the memory, the agent perceives I_{i} at a resolution scale s_{i}\in(0,1] , which resizes both sides of the canonical image by a factor of s_{i} :

\tilde{I}_{i}=\mathrm{Resize}(I_{i},s_{i}).

(2)

Approximately, for a vision encoder that maps each P\times P patch to a single visual token, the resized image consumes:

N_{i}(s_{i})=\left\lceil\frac{s_{i}W_{i}}{P}\right\rceil\left\lceil\frac{s_{i}L_{i}}{P}\right\rceil\approx s_{i}^{2}\,N_{i}(1)

(3)

visual tokens.

The number of visual tokens for an interaction therefore decreases quadratically with its scale, while its detail becomes harder to perceive at lower scales.

The memory presented to the agent is the set of resized images:

\mathcal{M}_{t}=\big\{\mathrm{Resize}(I_{i},s_{i}^{(t)})\big\}_{i=1}^{t-1},

(4)

where s_{i}^{(t)} is the scale of h_{i} at step t .

Each interaction can thus be perceived anew at every step as the task proceeds.

### S10 · 4 Resolution as Attention

[原文定位](https://arxiv.org/html/2611.24422v1#S4)

We now introduce Resolution as Attention, a memory perception mechanism that imposes attention on each past interaction by controlling the resolution at which it is read.

We first present the overall framework (Sec. 4.1).

As shown in Fig. 2, Resolution as Attention estimates the relevance of each past interaction to the upcoming decision (Sec. 4.2), maps the relevance to a resolution scale, and resizes the canonical images of the past interactions at these scales to form the memory that the agent perceives (Sec. 4.3).

Finally, we describe our two-stage training procedure that learns the relevance estimator and the resolution mapping while keeping the agent intact (Sec. 4.4).

### S11 · 4.1 Framework Overview

[原文定位](https://arxiv.org/html/2611.24422v1#S4.SS1)

As shown in Fig. 2, Resolution as Attention dynamically adjusts the perceptual granularity of the interaction history \mathcal{H}_{t} before every decision.

Specifically, prior to generating r_{t} and a_{t} , a relevance estimator f_{\theta} forms a query by combining the task description D and the latest interaction h_{t-1} .

It then matches this query against each past interaction h_{i} to estimate its relevance to the upcoming decision:

p_{i}^{(t)}=f_{\theta}\big(D,h_{t-1},h_{i}\big)\in(0,1).

(5)

To translate the relevance p_{i}^{(t)} into the granularity at which each interaction is perceived, a monotone mapping g_{\phi} is applied to convert each relevance score into a resolution scale:

s_{i}^{(t)}=g_{\phi}\big(p_{i}^{(t)}\big)\in(0,1],

(6)

at which the canonical images I_{i} of the corresponding interactions are resized to form the memory \mathcal{M}_{t} shown in Eq. 4.

The agent then perceives \mathcal{M}_{t} and generates the next reasoning content r_{t} and action a_{t} accordingly:

(r_{t},a_{t})\sim\pi\big(\cdot\mid D,\mathcal{M}_{t}\big).

(7)

The environment returns an observation o_{t} , and the resulting interaction h_{t} is appended to the interaction history.

The resolution of each interaction is thus adapted based on its relevance to the upcoming decision as the task unfolds.

Resolution as Attention does not impose a global token budget constraint on perception, unlike the softmax in attention, which distributes a fixed total weight across keys.

Before the memory is perceived, the amount of information required by the upcoming decision remains unknown, so a preset budget may either truncate critical details or retain redundant ones.

We therefore scale each interaction independently according to its relevance score, allowing the total visual tokens to vary with the demand of each decision.

### S12 · 4.2 Relevance Estimation

[原文定位](https://arxiv.org/html/2611.24422v1#S4.SS2)

The relevance estimator f_{\theta} anticipates the relevance of each past interaction to the upcoming decision.

Concretely, we instantiate f_{\theta} as a lightweight reranker, which takes the task description D and the latest interaction h_{t-1} as the query and scores each past interaction against the query.

The relevance is given by the probability of an affirmative judgment:

p_{i}^{(t)}=\sigma\big(z_{\text{yes}}-z_{\text{no}}\big),

(8)

where z_{\text{yes}} and z_{\text{no}} are the logits of the tokens “yes” and “no”, respectively, and \sigma denotes the sigmoid function.

Much as a token being generated in an autoregressive model is conditioned on preceding tokens, we regard the upcoming decision as conditioned on the past interactions.

Following this analogy, the task description D and the latest interaction h_{t-1} jointly constitute the query for the relevance estimator, while each past interaction h_{i} serves as a key and its canonical image I_{i} as the corresponding value.

The relevance score p_{i}^{(t)} is therefore a measure of the dependence of the upcoming decision on the information in h_{i} .

Each interaction is scored in isolation, so that its relevance is not diluted by the presence of other interactions in long-horizon tasks.

As the query is renewed with the latest interaction at every step, the relevance of each past interaction evolves with the progress of the task.

### S13 · 4.3 Resolution-Controlled Rendering

[原文定位](https://arxiv.org/html/2611.24422v1#S4.SS3)

Resolution-controlled rendering is responsible for turning relevance into the images that the agent perceives.

It first converts each relevance score into a resolution scale through a learnable monotone mapping g_{\phi} , parameterized as a normalized sigmoid function:

g_{\phi}(p)=\frac{\sigma\big(k(p-b)\big)-\sigma(-kb)}{\sigma\big(k(1-b)\big)-\sigma(-kb)},

(9)

where \phi=\{k,b\} are learnable parameters, with k>0 controlling the sharpness of the transition and b\in(0,1) determining the midpoint of the normalized curve.

This normalization ensures g_{\phi}(0)=0 and g_{\phi}(1)=1 , so that the mapping spans the full range of scales.

Being monotone, it preserves the ranking induced by relevance scores while reconciling the relevance distribution with that of the resolution scales the agent requires to perceive each interaction.

Given the scale s_{i}^{(t)} , Resolution as Attention resizes the canonical image I_{i} following Eq. 2.

The resized images of all past interactions together constitute the memory \mathcal{M}_{t} in Eq. 4.

Each resizing starts from the canonical image rather than its last rendering, so that every interaction is perceived at a resolution commensurate with its current relevance.

The canonical images are thus preserved throughout the task, while their perception adapts at every step.

### S14 · 4.4 Learning Relevance Estimation and Resolution Mapping

[原文定位](https://arxiv.org/html/2611.24422v1#S4.SS4)

We learn the relevance estimator f_{\theta} and the mapping g_{\phi} in two stages, namely relevance supervision (Stage I) and resolution reinforcement (Stage II).

Relevance supervision distills the relevance judgments from a teacher model into the estimator.

Resolution reinforcement then calibrates the relevance estimator and the resolution mapping to preserve the agent’s original decisions with fewer visual tokens.

### S15 · Relevance supervision (Stage I).

[原文定位](https://arxiv.org/html/2611.24422v1#S4.SS4.SSS0.Px1)

A pretrained reranker such as Qwen3-Reranker-0.6B [45] typically judges whether a passage matches a query in semantic meaning, whereas Resolution as Attention requires the extent to which the upcoming decision depends on each past interaction.

These two notions of relevance are related yet distinct, as a past interaction may be semantically related to the query but exert little influence on the decision, and vice versa.

We therefore distill such decision relevance from a teacher model into the lightweight estimator f_{\theta} .

To obtain supervision signals that reflect decision relevance, we collect decision histories from high-scoring agent trajectories on long-horizon tasks.

At every step of these trajectories, the teacher model is given the task description D and the history \mathcal{H}_{t} , anticipates the next action, and rates the dependence \hat{p}_{i}^{(t)}\in[0,1] of the anticipated action on each past interaction.

The relevance estimator is then fine-tuned to regress these ratings with a density-weighted mean squared error loss:

\mathcal{L}_{\text{sup}}(\theta)=\mathbb{E}_{t,i}\Big[w_{i}^{(t)}\big(p_{i}^{(t)}-\hat{p}_{i}^{(t)}\big)^{2}\Big],

(10)

where p_{i}^{(t)} is the relevance score predicted by f_{\theta} and \hat{p}_{i}^{(t)} is the rating given by the teacher model, with w_{i}^{(t)} reweighting each pair inversely to the density of its rating.

Relevance supervision grounds the estimator in decision relevance before resolution is introduced.

Such grounding is crucial, as the effectiveness of resolution reinforcement builds upon the ability of the relevance estimator to single out interactions on which the upcoming decision depends.

### S16 · Resolution reinforcement (Stage II).

[原文定位](https://arxiv.org/html/2611.24422v1#S4.SS4.SSS0.Px2)

Decision relevance indicates the importance of each past interaction, yet the resolution each interaction requires is determined by the perceptual capability of the agent.

We therefore calibrate the estimator and the resolution mapping jointly with reinforcement learning, guided by feedback from the frozen agent on how faithfully it preserves its original decisions.

Specifically, we treat the composition g_{\phi}\circ f_{\theta} as a stochastic policy over resolution scales.

For a past interaction h_{i} at step t , its predicted scale s_{i}^{(t)} serves as the center of a logit-normal distribution from which we sample a scale s_{i,j} to resize the canonical image I_{i} :

s_{i,j}=\sigma\big(\operatorname{logit}s_{i}^{(t)}+\tau\epsilon_{j}\big),\quad\epsilon_{j}\sim\mathcal{N}(0,1),

(11)

where \tau is the temperature parameter that controls the spread of the distribution.

Such sampling is repeated K times while all other interactions keep their predicted scales, yielding K memories \{\mathcal{M}_{t}^{(j)}\}_{j=1}^{K} that differ in the resolution of h_{i} .

We then feed each memory to the frozen agent and reward the corresponding scale for preserving the agent’s original action a_{t} while saving visual tokens:

R_{j}=\underbrace{\bar{\ell}\big(a_{t}\mid D,\mathcal{M}_{t}^{(j)}\big)-\bar{\ell}\big(a_{t}\mid D,\mathcal{H}_{t}\big)}_{\text{decision fidelity}}+\underbrace{\lambda\big(1-s_{i,j}^{2}\big)}_{\text{token saving}},

(12)

where \bar{\ell} denotes the mean token log-likelihood of the action under the frozen agent, \mathcal{H}_{t} denotes the full textual history that serves as the reference, and 1-s_{i,j}^{2} approximates the fraction of visual tokens saved on h_{i} by Eq. 3.

The cost weight \lambda governs the trade-off between decision fidelity and token saving, with larger values favoring fewer tokens.

We optimize the estimator and the mapping using group relative policy optimization [22] over the K candidates:

\mathcal{J}(\theta,\phi)=\mathbb{E}\Big[\tfrac{1}{K}\textstyle\sum_{j=1}^{K}A_{j}\log q_{\theta,\phi}\big(s_{i,j}\big)\Big],

(13)

where A_{j} is the advantage obtained by normalizing R_{j} within the K candidates, and q_{\theta,\phi} is the logit-normal distribution in Eq. 11.

Since the candidates differ only in the scale of h_{i} , each advantage attributes the change in decision fidelity and token saving precisely to that interaction.

### S17 · 5 Experiments

[原文定位](https://arxiv.org/html/2611.24422v1#S5)

In this section, we conduct extensive experiments to evaluate Resolution as Attention.

First, we describe the experimental setup (Sec. 5.1) and present the main results (Sec. 5.2).

Second, we ablate its components and training stages (Secs. 5.3 and 5.4).

Third, we analyze the cost weight \lambda (Sec. 5.5) and its complementarity with existing memory management methods (Sec. 5.6).

### S18 · Benchmarks and metrics.

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS1.SSS0.Px1)

We primarily evaluate Resolution as Attention on ClawGym-Bench [1], a long-horizon benchmark comprising 200 agentic tasks across six categories.

Following its official evaluation protocol, we score each task by combining code-based verification with rubric-based assessment and report the hybrid average score.

To quantify token cost, we report the average values of two metrics across all tasks: (1) the total number of history tokens consumed and (2) the peak number of history tokens in a single agent call.

We further evaluate Resolution as Attention on AppWorld [28] in Sec. C.1.

### S19 · Baselines.

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS1.SSS0.Px2)

We compare Resolution as Attention with representative baselines that expose the memory to the agent through textual or visual perception.

Textual baselines retain varying portions of the history.

Specifically, Vanilla exposes the full history to the agent, FIFO [40] restricts access to the five most recent rounds of the history, and LongLLMLingua [8] provides a pruned textual context conditioned on the task description and the latest round.

Visual baselines instead present the history as rendered images.

OCR-Memory [11] preserves the resolution of the five most recent rounds while halving that of earlier rounds, whereas AgentOCR [4] allows the agent to select a global compression factor for the rendered history.

All methods run within the OpenClaw framework [24], with further implementation details provided in Sec. B.2.

### S20 · Implementation details.

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS1.SSS0.Px3)

We train Resolution as Attention with Qwen-3.8-27B [20] as the frozen agent and initialize the relevance estimator from Qwen3-Reranker-0.6B [45].

For relevance supervision, we use 12,000 decision histories collected from 1,853 ClawGym training tasks, with interaction-level relevance ratings generated by Qwen-3.8-27B.

Resolution reinforcement then jointly optimizes the estimator and the resolution mapping for 150 updates.

At inference time, each past interaction is resized to its predicted scale, except for the latest one, which forms the query and is kept as text.

To assess cross-agent transfer, we additionally deploy the trained module on Qwen-3.6-27B [19] and Kimi-K3 [26] without further fine-tuning.

All evaluation backbones remain frozen and use a temperature of 0.

Further details are provided in Appendix A.

Table 1:

Results on ClawGym-Bench.

Higher scores and lower token costs are better.

Bold and underlined values indicate the best and second-best results

excluding Vanilla within each backbone, respectively.

Percentages indicate reductions relative to Vanilla.

Backbone

Method

Product.

& Collab.

Systems

& Auto.

Analysis

& Reason.

Content

& Domain

Planning

& Knowl.

Software

Dev.

Avg.

Tokens/Task

Peak Tokens

Qwen-3.8-27B

Vanilla

78.82

67.16

82.43

83.10

79.44

83.23

78.23

89733

12561

FIFO

80.69

70.16

78.99

80.06

77.89

82.50

77.95

48825 ( \downarrow 45.6%)

8451 ( \downarrow 32.7%)

LongLLMLingua

79.00

66.18

76.62

83.54

80.06

88.61

77.87

62035 ( \downarrow 30.9%)

7024 ( \downarrow 44.1%)

OCR-Memory

64.90

62.37

64.70

62.24

66.18

70.77

64.86

67921 ( \downarrow 24.3%)

6500 ( \downarrow 48.2%)

AgentOCR

74.62

68.40

79.88

83.32

77.96

85.21

77.21

69693 ( \downarrow 22.3%)

8266 ( \downarrow 34.2%)

RAA (Ours)

77.51

70.18

79.30

84.17

81.03

85.62

78.69

38169 ( \boldsymbol{\downarrow} 57.5%)

6447 ( \boldsymbol{\downarrow} 48.7%)

Qwen-3.6-27B

Vanilla

68.85

64.15

67.31

71.80

70.11

67.32

67.98

64456

9284

FIFO

66.91

60.23

65.10

68.97

68.15

63.72

65.24

40607 ( \downarrow 37.0%)

6674 ( \downarrow 28.1%)

LongLLMLingua

68.46

61.78

67.82

69.08

68.32

68.98

67.08

39415 ( \downarrow 38.8%)

5764 ( \downarrow 37.9%)

OCR-Memory

56.73

55.75

63.02

60.40

62.57

67.03

60.19

35719 ( \downarrow 44.6%)

3987 ( \boldsymbol{\downarrow} 57.1%)

AgentOCR

64.61

62.57

65.56

68.18

69.90

74.04

66.71

55781 ( \downarrow 13.5%)

6148 ( \downarrow 33.8%)

RAA (Ours)

69.35

58.43

70.92

71.52

69.91

74.17

68.31

31230 ( \boldsymbol{\downarrow} 51.5%)

4512 ( \downarrow 51.4%)

Kimi-K3

Vanilla

79.55

71.35

80.61

84.53

82.85

85.88

79.93

73183

9419

FIFO

79.30

68.53

80.52

86.95

81.89

83.29

79.16

43348 ( \downarrow 40.8%)

7222 ( \downarrow 23.3%)

LongLLMLingua

79.40

68.13

79.90

86.20

81.26

84.52

78.95

40842 ( \downarrow 44.2%)

6116 ( \downarrow 35.1%)

OCR-Memory

78.80

72.35

77.94

82.79

80.07

80.00

78.17

35722 ( \downarrow 51.2%)

5051 ( \boldsymbol{\downarrow} 46.4%)

AgentOCR

78.98

68.80

80.42

86.44

84.57

86.02

79.77

56563 ( \downarrow 22.7%)

8613 ( \downarrow 8.6%)

RAA (Ours)

78.30

71.97

81.58

86.62

82.01

84.39

79.95

32258 ( \boldsymbol{\downarrow} 55.9%)

5400 ( \downarrow 42.7%)

Table 2:

Ablation of relevance estimation and resolution-controlled rendering on ClawGym-Bench using Qwen-3.8-27B.

Method

Setting

Avg.

Tokens/Task

Peak Tokens

Effect of Relevance Estimation

RAA w/o

Relevance Estimation

s=0.70

75.81

36233

5744

s=0.85

76.17

38676

6226

s=1.00

77.22

47757

7031

RAA (Ours)

–

78.69

38169

6447

Effect of Resolution-Controlled Rendering

RAA w/o

Rendering

k=3

77.63

42619

7929

k=4

78.56

49767

8747

k=5

78.98

61149

9705

RAA (Ours)

–

78.69

38169

6447

### S21 · 5.2 Main Results

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS2)

We report the comprehensive results of Resolution as Attention and all baselines on ClawGym-Bench in Tab. 1.

Across all backbones, Resolution as Attention consistently achieves the lowest tokens per task while maintaining task performance comparable to Vanilla, reducing the history tokens per task by 57.5%, 51.5%, and 55.9% on Qwen-3.8-27B, Qwen-3.6-27B, and Kimi-K3, respectively.

In comparison, FIFO, LongLLMLingua, and AgentOCR consume 26.2% to 82.6% more tokens per task than Resolution as Attention, while achieving lower average scores on all backbones.

Since Resolution as Attention is trained only with Qwen-3.8-27B, the consistent gains on the other two backbones without further fine-tuning demonstrate its transferability and robustness as a perception layer across different agents.

Notably, OCR-Memory reaches slightly lower peak tokens than Resolution as Attention on Qwen-3.6-27B and Kimi-K3, as its recency-based downscaling compresses earlier interactions regardless of their relevance.

However, this can obscure critical details, causing OCR-Memory to take 7.0% and 14.0% more steps and consume 14.4% and 10.7% more tokens per task than Resolution as Attention on these two backbones.

Moreover, with a 0.6B estimator and canonical images rendered only once, relevance estimation and rendering account for only 2.51% of the end-to-end latency, as detailed in Sec. C.2.

### S22 · 5.3 Ablation on Relevance Estimation and Resolution-Controlled Rendering

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS3)

We ablate the two components of Resolution as Attention with Qwen-3.8-27B and report the results in Tab. 2.

For relevance estimation, we remove the estimator and render all past interactions at a uniform scale s .

Decreasing s from 1.00 to 0.70 reduces the tokens per task from 47.8K to 36.2K at the cost of a drop in average score from 77.22 to 75.81, as critical details become illegible at a uniformly low resolution.

In contrast, Resolution as Attention adjusts the resolution of each interaction according to its relevance, achieving a higher average score of 78.69 with 38.2K tokens per task.

It is worth noting that, although rendering at full resolution reduces the tokens per task of Vanilla by 46.8%, it lowers the average score by 1.01 points, whereas relevance estimation further reduces the tokens by 20.1% while preserving a score comparable to Vanilla.

For resolution-controlled rendering, we replace rendered images with textual content, keeping the top- k past interactions ranked by the relevance estimator as text and discarding the rest.

Increasing k from 3 to 5 raises the average score from 77.63 to 78.98 but inflates the tokens per task from 42.6K to 61.1K, as every retained interaction is kept in full text.

By comparison, Resolution as Attention achieves an average score of 78.69 with only 38.2K tokens per task.

The slight performance advantage at k=5 stems from recognition errors introduced when reading text from rendered images.

### S23 · 5.4 Ablation on Two-Stage Training

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS4)

(a) Performance and token cost

(b) Distribution of predicted scales

Figure 3:

Ablation on two-stage training with Qwen-3.8-27B.

Untrained uses the pretrained reranker and the initial mapping, Stage I and Stage II apply relevance supervision and resolution reinforcement, respectively, and Stage I + II applies both.

(a) Performance and number of steps

(b) Token consumption

Figure 4:

Analysis of the cost weight \lambda with Qwen-3.8-27B.

A larger \lambda reduces the peak tokens at the cost of a lower average score and more steps.

We ablate the contribution of each training stage and report the results in Fig. 3.

As shown in Fig. 3(a), without training, Resolution as Attention scores 76.16 using about 49K tokens per task.

Figure 3(b) reveals that its predicted scales concentrate near full resolution, with a median scale of 0.98, as semantic similarity barely reflects the relevance of interactions to the decision.

Stage I trains the relevance estimator with relevance supervision, reducing the tokens to about 34K but reaching a score of only 77.12.

It learns to distinguish relevant interactions, yet without a calibrated mapping, it pushes the scales down to a median below 0.5, leaving many interactions too small to perceive.

Stage II calibrates the relevance estimator and the resolution mapping with reinforcement learning, raising the score to 77.92 at the cost of over 44K tokens.

However, without relevance supervision, the estimator relies on semantic similarity and barely distinguishes the decision-relevant interactions.

Combining both stages achieves the highest score of 78.69 with about 38K tokens.

The resulting scales spread across nearly the full range, indicating that the estimator learns to keep pivotal interactions legible while downscaling the rest.

### S24 · 5.5 Analysis of the Cost Weight \lambda

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS5)

We analyze the effect of the cost weight \lambda by varying the value of \lambda from 0.5\times 10^{-3} to 4\times 10^{-3} and rerunning the resolution reinforcement stage.

As shown in Fig. 4(a), a larger \lambda progressively reduces the average score and increases the number of steps.

This is because the resulting lower scales obscure the details that decisions rely on, leading the agent to take more steps.

Figure 4(b) further shows that the peak tokens decrease accordingly, yet the tokens per task first drop to about 33K and then rise to about 40K at \lambda=4\times 10^{-3} , as the additional steps outweigh the per-step savings.

### S25 · 5.6 Complementarity with Memory Management

[原文定位](https://arxiv.org/html/2611.24422v1#S5.SS6)

Table 3:

Integrating Resolution as Attention with existing memory management methods on ClawGym-Bench using Qwen-3.8-27B.

Score gains and token reductions are measured relative to each method without Resolution as Attention.

Method

RAA

Avg.

Tokens/Task

Peak Tokens

\times

78.23

89733

12561

None

✓

78.69 (+0.46)

38169 ( \downarrow 57.5%)

6447 ( \downarrow 48.7%)

\times

77.51

46604

7881

ACON

✓

78.83 (+1.32)

36140 ( \downarrow 22.5%)

5826 ( \downarrow 26.1%)

\times

78.22

55234

10002

A-MEM

✓

78.48 (+0.26)

30565 ( \downarrow 44.7%)

6131 ( \downarrow 38.7%)

\times

78.69

72805

10082

Observation

Masking

✓

78.75 (+0.06)

33417 ( \downarrow 54.1%)

6057 ( \downarrow 39.9%)

We further integrate Resolution as Attention with three representative memory management methods, namely ACON [10], A-MEM [38], and observation masking [13], which manage the history through summarization, retrieval, and masking, respectively.

As shown in Tab. 3, Resolution as Attention reduces their tokens per task by 22.5% to 54.1% without compromising task performance.

Moreover, Resolution as Attention alone already consumes fewer tokens per task than any of the three methods.

These methods determine what information remains available to the agent, whereas Resolution as Attention controls the resolution at which the information is perceived.

These results demonstrate that memory perception complements existing memory management, further reducing token consumption.

### S26 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.24422v1#S6)

We introduce Resolution as Attention, a memory perception mechanism that renders past interactions as images and scales their resolution based on their relevance to the upcoming decision.

By adapting the perceptual granularity of each interaction, RAA reduces token consumption by up to 57.5% without compromising task performance.

When integrated with existing memory management methods, it further saves up to 54.1% of tokens.

These results highlight memory perception as a dimension of agent memory complementary to retrieval and compression techniques.

### S27 · Acknowledgements

[原文定位](https://arxiv.org/html/2611.24422v1#Sx1)

This research is supported by the RIE2025 Industry Alignment Fund – Industry Collaboration Projects (IAF-ICP) (Award I2301E0026), administered by A*STAR, as well as supported by Alibaba Group and NTU Singapore through Alibaba-NTU Global e-Sustainability CorpLab (ANGEL).

### S28 · References

[原文定位](https://arxiv.org/html/2611.24422v1#bib)

[1]

Fei Bai, Huatong Song, Shuang Sun, Daixuan Cheng, Yike Yang, Chuan Hao, Renyuan

Li, Feng Chang, Yuan Wei, Ran Tao, Bryan Dai, Jian Yang, and Wayne Xin Zhao.

Clawgym: A scalable framework for building effective claw agents.

CoRR, abs/2604.26904, 2026.

[2]

Jiale Cheng, Yusen Liu, Xinyu Zhang, Yulin Fei, Wenyi Hong, Ruiliang Lyu,

Weihan Wang, Zhe Su, Xiaotao Gu, Xiao Liu, Yushi Bai, Jie Tang, Hongning

Wang, and Minlie Huang.

Glyph: Scaling context windows via visual-text compression.

In Proceedings of the 64th Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), ACL 2026, San Diego,

California, United States, July 2-7, 2026, pages 37145–37158. Association

for Computational Linguistics, 2026.

[3]

Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav.

Mem0: Building production-ready AI agents with scalable long-term

memory.

In ECAI 2025 - 28th European Conference on Artificial

Intelligence, 25-30 October 2025, Bologna, Italy - Including 14th Conference

on Prestigious Applications of Intelligent Systems (PAIS 2025), pages

2993–3000. IOS Press, 2025.

[4]

Lang Feng, Fuchao Yang, Feng Chen, Xin Cheng, Haiyang Xu, Zhenglin Wan, Ming

Yan, and Bo An.

Agentocr: Reimagining agent history via optical self-compression.

In Proceedings of the 64th Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), ACL 2026, San Diego,

California, United States, July 2-7, 2026, pages 5067–5086. Association for

Computational Linguistics, 2026.

[5]

GLM.

GLM-5: from vibe coding to agentic engineering.

CoRR, abs/2602.15763, 2026.

[6]

Yuyang Hu, Shichun Liu, Yanwei Yue, Guibin Zhang, Boyang Liu, Fangyi Zhu,

Jiahang Lin, Honglin Guo, Shihan Dou, Zhiheng Xi, Senjie Jin, Jiejun Tan,

Yanbin Yin, Jiongnan Liu, Zeyu Zhang, Zhongxiang Sun, Yutao Zhu, Hao Sun,

Boci Peng, Zhenrong Cheng, Xuanbo Fan, Jiaxin Guo, Xinlei Yu, Zhenhong Zhou,

Zewen Hu, Jiahao Huo, Junhao Wang, Yuwei Niu, Yu Wang, Zhenfei Yin, Xiaobin

Hu, Yue Liao, Qiankun Li, Kun Wang, Wangchunshu Zhou, Yixin Liu, Dawei Cheng,

Qi Zhang, Tao Gui, Shirui Pan, Yan Zhang, Philip Torr, Zhicheng Dou,

Ji-Rong Wen, Xuanjing Huang, Yu-Gang Jiang, and Shuicheng Yan.

Memory in the age of AI agents.

CoRR, abs/2512.13564, 2025.

[7]

Huiqiang Jiang, Qianhui Wu, Chin-Yew Lin, Yuqing Yang, and Lili Qiu.

Llmlingua: Compressing prompts for accelerated inference of large

language models.

In Proceedings of the 2023 Conference on Empirical Methods in

Natural Language Processing, EMNLP 2023, Singapore, December 6-10, 2023,

pages 13358–13376. Association for Computational Linguistics, 2023.

[8]

Huiqiang Jiang, Qianhui Wu, Xufang Luo, Dongsheng Li, Chin-Yew Lin, Yuqing

Yang, and Lili Qiu.

Longllmlingua: Accelerating and enhancing llms in long context

scenarios via prompt compression.

In Proceedings of the 62nd Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), ACL 2024, Bangkok,

Thailand, August 11-16, 2024, pages 1658–1677. Association for

Computational Linguistics, 2024.

[9]

Bowen Jin, Hansi Zeng, Zhenrui Yue, Dong Wang, Hamed Zamani, and Jiawei Han.

Search-r1: Training llms to reason and leverage search engines with

reinforcement learning.

CoRR, abs/2503.09516, 2025.

[10]

Minki Kang, Wei-Ning Chen, Dongge Han, Huseyin A. Inan, Lukas Wutschitz,

Yanzhi Chen, Robert Sim, and Saravan Rajmohan.

ACON: optimizing context compression for long-horizon LLM agents.

CoRR, abs/2510.00615, 2025.

[11]

Jinze Li, Yang Zhang, Xin Yang, Jiayi Qu, Jinfeng Xu, Shuo Yang, Junhua Ding,

and Edith Cheuk-Han Ngai.

Ocr-memory: Optical context retrieval for long-horizon agent memory.

In Proceedings of the 64th Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), ACL 2026, San Diego,

California, United States, July 2-7, 2026, pages 10409–10420. Association

for Computational Linguistics, 2026.

[12]

Kuan Li, Zhongwang Zhang, Huifeng Yin, Liwen Zhang, Litu Ou, Jialong Wu,

Wenbiao Yin, Baixuan Li, Zhengwei Tao, Xinyu Wang, Weizhou Shen, Junkai

Zhang, Dingchu Zhang, Xixi Wu, Yong Jiang, Ming Yan, Pengjun Xie, Fei Huang,

and Jingren Zhou.

Websailor: Navigating super-human reasoning for web agent.

CoRR, abs/2507.02592, 2025.

[13]

Tobias Lindenbauer, Igor Slinko, Ludwig Felder, Egor Bogomolov, and Yaroslav

Zharov.

The complexity trap: Simple observation masking is as efficient as

LLM summarization for agent context management.

CoRR, abs/2508.21433, 2025.

[14]

MiniMax.

The minimax-m2 series: Mini activations unleashing max real-world

intelligence.

CoRR, abs/2605.26494, 2026.

[15]

Linke Ouyang, Yuan Qu, Hongbin Zhou, Jiawei Zhu, Rui Zhang, Qunshu Lin, Bin

Wang, Zhiyuan Zhao, Man Jiang, Xiaomeng Zhao, Jin Shi, Fan Wu, Pei Chu,

Minghao Liu, Zhenxiang Li, Chao Xu, Bo Zhang, Botian Shi, Zhongying Tu, and

Conghui He.

Omnidocbench: Benchmarking diverse PDF document parsing with

comprehensive annotations.

In IEEE/CVF Conference on Computer Vision and Pattern

Recognition, CVPR 2025, Nashville, TN, USA, June 11-15, 2025, pages

24838–24848. Computer Vision Foundation / IEEE, 2025.

[16]

Charles Packer, Vivian Fang, Shishir G. Patil, Kevin Lin, Sarah Wooders, and

Joseph E. Gonzalez.

Memgpt: Towards llms as operating systems.

CoRR, abs/2310.08560, 2023.

[17]

Zhuoshi Pan, Qianhui Wu, Huiqiang Jiang, Menglin Xia, Xufang Luo, Jue Zhang,

Qingwei Lin, Victor Rühle, Yuqing Yang, Chin-Yew Lin, H. Vicky Zhao,

Lili Qiu, and Dongmei Zhang.

Llmlingua-2: Data distillation for efficient and faithful

task-agnostic prompt compression.

In Findings of the Association for Computational Linguistics,

ACL 2024, Bangkok, Thailand and virtual meeting, August 11-16, 2024, pages

963–981. Association for Computational Linguistics, 2024.

[18]

Yujia Qin, Yining Ye, Junjie Fang, Haoming Wang, Shihao Liang, Shizuo Tian,

Junda Zhang, Jiahao Li, Yunxin Li, Shijue Huang, Wanjun Zhong, Kuanye Li,

Jiale Yang, Yu Miao, Woyu Lin, Longxiang Liu, Xu Jiang, Qianli Ma, Jingyu Li,

Xiaojun Xiao, Kai Cai, Chuang Li, Yaowei Zheng, Chaolin Jin, Chen Li, Xiao

Zhou, Minchao Wang, Haoli Chen, Zhaojian Li, Haihua Yang, Haifeng Liu, Feng

Lin, Tao Peng, Xin Liu, and Guang Shi.

UI-TARS: pioneering automated GUI interaction with native agents.

CoRR, abs/2501.12326, 2025.

[19]

Qwen Team.

Qwen3.6-27B: Flagship-level coding in a 27B dense model,

2026a.

[20]

Qwen Team.

Qwen3.8-Max: A new bar for coding and cowork, 2026b.

[21]

Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria

Lomeli, Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom.

Toolformer: Language models can teach themselves to use tools.

In Advances in Neural Information Processing Systems 36: Annual

Conference on Neural Information Processing Systems 2023, NeurIPS 2023, New

Orleans, LA, USA, December 10 - 16, 2023, 2023.

[22]

Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Mingchuan Zhang,

Y. K. Li, Y. Wu, and Daya Guo.

Deepseekmath: Pushing the limits of mathematical reasoning in open

language models.

CoRR, abs/2402.03300, 2024.

[23]

Yaorui Shi, Shugui Liu, Yu Yang, Wenyu Mao, Yuxin Chen, Qi Gu, Hui Su, Xunliang

Cai, Xiang Wang, and An Zhang.

Memocr: Layout-aware visual memory for efficient long-horizon

reasoning.

CoRR, abs/2601.21468, 2026.

[24]

Peter Steinberger and OpenClaw contributors.

OpenClaw.

GitHub repository, 2026.

[25]

Jiaqi Su, Cong Pang, Jiawei Hong, Tiankuo Yao, Zixuan Chen, Xin Lou, and Lewei

Lu.

When history is multimodal: Rethinking context management for

long-horizon agents.

CoRR, abs/2608.29897, 2026.

[26]

Kimi Team.

Kimi K3: open frontier intelligence.

CoRR, abs/2607.24653, 2026.

[27]

Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine

Babaei, Nikolay Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti Bhosale,

Dan Bikel, Lukas Blecher, Cristian Canton-Ferrer, Moya Chen, Guillem

Cucurull, David Esiobu, Jude Fernandes, Jeremy Fu, Wenyin Fu, Brian Fuller,

Cynthia Gao, Vedanuj Goswami, Naman Goyal, Anthony Hartshorn, Saghar

Hosseini, Rui Hou, Hakan Inan, Marcin Kardas, Viktor Kerkez, Madian Khabsa,

Isabel Kloumann, Artem Korenev, Punit Singh Koura, Marie-Anne Lachaux,

Thibaut Lavril, Jenya Lee, Diana Liskovich, Yinghai Lu, Yuning Mao, Xavier

Martinet, Todor Mihaylov, Pushkar Mishra, Igor Molybog, Yixin Nie, Andrew

Poulton, Jeremy Reizenstein, Rashi Rungta, Kalyan Saladi, Alan Schelten, Ruan

Silva, Eric Michael Smith, Ranjan Subramanian, Xiaoqing Ellen Tan, Binh Tang,

Ross Taylor, Adina Williams, Jian Xiang Kuan, Puxin Xu, Zheng Yan, Iliyan

Zarov, Yuchen Zhang, Angela Fan, Melanie Kambadur, Sharan Narang,

Aurélien Rodriguez, Robert Stojnic, Sergey Edunov, and Thomas Scialom.

Llama 2: Open foundation and fine-tuned chat models.

CoRR, abs/2307.09288, 2023.

[28]

Harsh Trivedi, Tushar Khot, Mareike Hartmann, Ruskin Manku, Vinty Dong, Edward

Li, Shashank Gupta, Ashish Sabharwal, and Niranjan Balasubramanian.

Appworld: A controllable world of apps and people for benchmarking

interactive coding agents.

In Proceedings of the 62nd Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), ACL 2024, Bangkok,

Thailand, August 11-16, 2024, pages 16022–16076. Association for

Computational Linguistics, 2024.

[29]

Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu,

Linxi Fan, and Anima Anandkumar.

Voyager: An open-ended embodied agent with large language models.

Trans. Mach. Learn. Res., 2024, 2024a.

[30]

Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan

Chen, Jiakai Tang, Xu Chen, Yankai Lin, Wayne Xin Zhao, Zhewei Wei, and

Jirong Wen.

A survey on large language model based autonomous agents.

Frontiers Comput. Sci., 18(6):186345,

2024b.

[31]

Wenhui Wang, Furu Wei, Li Dong, Hangbo Bao, Nan Yang, and Ming Zhou.

Minilm: Deep self-attention distillation for task-agnostic

compression of pre-trained transformers.

In Advances in Neural Information Processing Systems 33: Annual

Conference on Neural Information Processing Systems 2020, NeurIPS 2020,

December 6-12, 2020, virtual, 2020.

[32]

Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge,

Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang H. Tran, Fuqiang Li,

Ren Ma, Mingzhang Zheng, Bill Qian, Yanjun Shao, Niklas Muennighoff, Yizhe

Zhang, Binyuan Hui, Junyang Lin, and et al.

Openhands: An open platform for AI software developers as

generalist agents.

In The Thirteenth International Conference on Learning

Representations, ICLR 2025, Singapore, April 24-28, 2025. OpenReview.net,

2025.

[33]

Zirui Wang, Mengzhou Xia, Luxi He, Howard Chen, Yitao Liu, Richard Zhu, Kaiqu

Liang, Xindi Wu, Haotian Liu, Sadhika Malladi, Alexis Chevalier, Sanjeev

Arora, and Danqi Chen.

Charxiv: Charting gaps in realistic chart understanding in multimodal

llms.

In Advances in Neural Information Processing Systems 37: Annual

Conference on Neural Information Processing Systems 2024, NeurIPS 2024,

Vancouver, BC, Canada, December 10 - 15, 2024, 2024c.

[34]

Haoran Wei, Yaofeng Sun, and Yukun Li.

Deepseek-ocr: Contexts optical compression.

CoRR, abs/2510.18234, 2025.

[35]

Haoran Wei, Yaofeng Sun, and Yukun Li.

Deepseek-ocr 2: Visual causal flow.

CoRR, abs/2601.20552, 2026.

[36]

Xixi Wu, Kuan Li, Yida Zhao, Liwen Zhang, Litu Ou, Huifeng Yin, Zhongwang

Zhang, Yong Jiang, Pengjun Xie, Fei Huang, Minhao Cheng, Shuai Wang, Hong

Cheng, and Jingren Zhou.

Resum: Unlocking long-horizon search intelligence via context

summarization.

CoRR, abs/2509.13313, 2025.

[37]

Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng

Cao, Toh Jing Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu,

Yiheng Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao

Yu.

Osworld: Benchmarking multimodal agents for open-ended tasks in real

computer environments.

In Advances in Neural Information Processing Systems 37: Annual

Conference on Neural Information Processing Systems 2024, NeurIPS 2024,

Vancouver, BC, Canada, December 10 - 15, 2024, 2024.

[38]

Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang.

A-mem: Agentic memory for LLM agents.

In Advances in Neural Information Processing Systems 38: Annual

Conference on Neural Information Processing Systems 2025, NeurIPS 2025, San

Diego, CA, USA, December 2-7, 2025 / Mexico City, Mexico, November 30 -

December 5, 2025, 2025.

[39]

Shi-Qi Yan, Jia-Chen Gu, Yun Zhu, and Zhen-Hua Ling.

Corrective retrieval augmented generation.

CoRR, abs/2401.15884, 2024.

[40]

John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao,

Karthik Narasimhan, and Ofir Press.

Swe-agent: Agent-computer interfaces enable automated software

engineering.

In Advances in Neural Information Processing Systems 37: Annual

Conference on Neural Information Processing Systems 2024, NeurIPS 2024,

Vancouver, BC, Canada, December 10 - 15, 2024, 2024.

[41]

Yuzhe Yang, Kaiwen Zha, Ying-Cong Chen, Hao Wang, and Dina Katabi.

Delving into deep imbalanced regression.

In Proceedings of the 38th International Conference on Machine

Learning, ICML 2021, 18-24 July 2021, Virtual Event, pages 11842–11851.

PMLR, 2021.

[42]

Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R.

Narasimhan, and Yuan Cao.

React: Synergizing reasoning and acting in language models.

In The Eleventh International Conference on Learning

Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023. OpenReview.net,

2023.

[43]

Yaffa Yeshurun and Marisa Carrasco.

Attention improves or impairs visual performance by enhancing spatial

resolution.

Nature, 396(6706):72–75, 1998.

[44]

Ori Yoran, Tomer Wolfson, Ori Ram, and Jonathan Berant.

Making retrieval-augmented language models robust to irrelevant

context.

In The Twelfth International Conference on Learning

Representations, ICLR 2024, Vienna, Austria, May 7-11, 2024.

OpenReview.net, 2024.

[45]

Yanzhao Zhang, Mingxin Li, Dingkun Long, Xin Zhang, Huan Lin, Baosong Yang,

Pengjun Xie, An Yang, Dayiheng Liu, Junyang Lin, Fei Huang, and Jingren Zhou.

Qwen3 embedding: Advancing text embedding and reranking through

foundation models.

CoRR, abs/2506.05176, 2025a.

[46]

Zeyu Zhang, Quanyu Dai, Xiaohe Bo, Chen Ma, Rui Li, Xu Chen, Jieming Zhu,

Zhenhua Dong, and Ji-Rong Wen.

A survey on the memory mechanism of large language model-based

agents.

ACM Trans. Inf. Syst., 43(6):155:1–155:47, 2025b.

[47]

Yuxiang Zheng, Dayuan Fu, Xiangkun Hu, Xiaojie Cai, Lyumanshan Ye, Pengrui Lu,

and Pengfei Liu.

Deepresearcher: Scaling deep research via reinforcement learning in

real-world environments.

In Proceedings of the 2025 Conference on Empirical Methods in

Natural Language Processing, EMNLP 2025, Suzhou, China, November 4-9,

2025, pages 414–431. Association for Computational Linguistics, 2025.

[48]

Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, and Yanlin Wang.

Memorybank: Enhancing large language models with long-term memory.

In Thirty-Eighth AAAI Conference on Artificial Intelligence,

AAAI 2024, Thirty-Sixth Conference on Innovative Applications of Artificial

Intelligence, IAAI 2024, Fourteenth Symposium on Educational Advances in

Artificial Intelligence, EAAI 2024, February 20-27, 2024, Vancouver,

Canada, pages 19724–19731. AAAI Press, 2024.

### S29 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.24422v1#S6)

Appendix

### S30 · Appendix A Implementation Details

[原文定位](https://arxiv.org/html/2611.24422v1#A1)

This section provides the detailed implementation of Resolution as Attention, including the training data preparation (Sec. A.1), two training stages (Secs. A.2 and A.3), and the rendering configuration (Sec. A.4).

### S31 · A.1 Training Data Preparation

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS1)

We use trajectories collected from ClawGym [1] training tasks to construct training samples for both Stage I and Stage II.

Each sample contains the task description and the interaction history before the agent’s next decision.

### S32 · Trajectory collection.

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS1.SSS0.Px1)

As shown in Tab. 4, we collect training trajectories from two sources.

The official ClawGym-Trajectory dataset, generated by MiniMax-M2.5 [14] and GLM-5.1 [5], provides 7,900 samples for Stage I, while our self-collected trajectories, generated by Qwen-3.8-27B [20] within the OpenClaw framework [24], provide 4,100 samples for Stage I and 2,400 for Stage II.

We keep trajectories that complete with a code verification score of at least 0.8, and discard samples with an empty history or empty tool calls.

This ensures that the training samples are of high quality and provide sufficient context for the estimator.

### S33 · Data isolation.

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS1.SSS0.Px2)

Stage II trajectories are collected separately from those used in Stage I.

The training tasks are disjoint from the 200 evaluation tasks in ClawGym-Bench.

### S34 · Teacher annotation.

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS2.SSS0.Px1)

We use Qwen-3.8-27B as the teacher model with a temperature of 0 and low-effort thinking.

For each sample, the teacher receives the task description, the tool definitions, and the interaction history.

It then anticipates the next action, rating each past interaction independently from 0 to 1 according to how much the anticipated action depends on it.

Each output is validated to contain exactly one score in [0,1] for every past interaction, and invalid outputs are regenerated. The scoring prompt used to generate the ratings is provided in Appendix G.

### S35 · Training configuration.

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS2.SSS0.Px2)

We initialize the estimator from Qwen3-Reranker-0.6B [45] and fully fine-tune it on the teacher ratings.

Since a single round may issue multiple tool calls, we treat each action-observation pair as an interaction and include the shared reasoning of its round.

To counter the imbalanced distribution of teacher ratings, we weight the mean squared error with label distribution smoothing [41]. Specifically, it divides [0,1] into 50 bins and weights each label by the inverse square root of its smoothed density.

We train the estimator for one epoch using AdamW with a learning rate of 10^{-5} , a weight decay of 0.01, a cosine schedule with 5% warmup, and a batch size of 16.

### S36 · Interaction selection.

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS3.SSS0.Px1)

For each sample, the estimator first assigns deterministic scales to all past interactions.

We then group these interactions into low, medium, and high scale bands (split at 1/3 and 2/3 ), randomly select one band, and sample an interaction h_{i} from it.

This balances the reinforcement learning exploration space by covering low, medium, and high resolutions.

Only the selected interaction h_{i} receives K=8 sampled scales with \tau=0.5 , while all other interactions keep their deterministic scales.

### S37 · Training configuration.

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS3.SSS0.Px2)

We initialize the estimator from the Stage I fine-tuned checkpoint and the mapping with k=8 and b=0.4 .

We train for 150 updates with 16 samples per update using AdamW, with learning rates of 10^{-6} for the estimator and 10^{-3} for the mapping, and a cost weight of \lambda=5\times 10^{-4} .

The training takes about 22 hours on eight A100 GPUs, seven of which serve the frozen agent for scoring while the remaining one trains the estimator and the mapping.

### S38 · A.4 Rendering Configuration

[原文定位](https://arxiv.org/html/2611.24422v1#A1.SS4)

We render the action, observation, and reasoning of each past interaction into separate canonical images.

The action and observation of an interaction share the same scale, while the shared reasoning of one round uses the largest scale among its interactions.

For the main experiments, the renderer uses the Verdana font at 13 px with a line height of 15 px and a maximum width of 1,120 px.

Line breaks are collapsed to save space.

Each image is resized from its canonical version by the same factor along both dimensions with Lanczos resampling, and is padded to the visual-token grid of the backbone model, namely 32 px for Qwen-3.8-27B and Qwen-3.6-27B [19], and 28 px for Kimi-K3 [26].

Table 4: Statistics of the training data.

Stage

Source

Samples

Tasks

I

ClawGym-Trajectory

7,900

1,296

Self-collected

4,100

557

II

Self-collected

2,400

702

### S39 · Appendix B Evaluation Details

[原文定位](https://arxiv.org/html/2611.24422v1#A2)

This section describes the evaluation protocol on ClawGym-Bench (Sec. B.1) and the implementation of all baselines (Sec. B.2).

### S40 · B.1 Evaluation Protocol

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS1)

ClawGym-Bench contains 200 tasks across six categories.

Following the official protocol, 154 tasks are scored by code verification alone, while the other 46 combine code verification and rubric-based assessment, using GPT-5.4 as the rubric judge.

All agents remain frozen with a temperature of 0.

History tokens count the textual and visual tokens of the interaction history.

For visual tokens, each rendered image is padded to the visual-token grid of the backbone.

### S41 · AgentOCR.

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS2.SSS0.Px1)

We directly use the official implementation of AgentOCR [4] and adapt it to support the native tool protocol of OpenClaw.

The agent outputs a compression factor c\geq 1 to control the compression of the interaction history.

### S42 · OCR-Memory.

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS2.SSS0.Px2)

Since the official implementation of OCR-Memory [11] is not publicly available, we adapt its recency-based resolution policy to the history presented to the agent, using the same rendering pipeline as RAA.

### S43 · LongLLMLingua.

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS2.SSS0.Px3)

We use the official implementation of LongLLMLingua [8] with Llama-2-7B [27] as the scoring model.

When the history exceeds 8,192 tokens, LongLLMLingua prunes the history to a retention rate of 0.3.

### S44 · FIFO.

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS2.SSS0.Px4)

We implement the First-In-First-Out (FIFO) policy [40] by preserving the five most recent rounds as text and discarding all older interactions.

### S45 · ACON.

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS2.SSS0.Px5)

We use the official history optimizer of ACON [10] without further guideline optimization.

Qwen-3.8-27B summarizes the history once it exceeds 8,192 tokens.

When combined with RAA, the summary is rendered as an image whose resolution is assigned by the relevance estimator.

### S46 · A-MEM.

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS2.SSS0.Px6)

Following its official implementation [38], we store each earlier round as a memory note.

Qwen-3.8-27B constructs the notes, and all-MiniLM-L6-v2 [31] embeds them for retrieval.

When combined with RAA, the retrieved notes are rendered at resolutions assigned by the estimator.

### S47 · Observation Masking.

[原文定位](https://arxiv.org/html/2611.24422v1#A2.SS2.SSS0.Px7)

Following The Complexity Trap [13], we mask the observations of all but the five most recent rounds.

In the integration with RAA, masking is applied before relevance estimation, so that the estimator only considers unmasked content.

### S48 · Appendix C Additional Results

[原文定位](https://arxiv.org/html/2611.24422v1#A3)

This section presents additional results on AppWorld (Sec. C.1), and further analyses of latency (Sec. C.2) and perception modalities (Sec. C.3).

### S49 · C.1 Results on AppWorld

[原文定位](https://arxiv.org/html/2611.24422v1#A3.SS1)

Table 5:

Results on AppWorld.

Scores report task goal completion (TGC) by difficulty.

Higher scores and lower token costs are better.

Bold and underlined values indicate the best and second-best results

excluding Vanilla within each backbone, respectively.

Percentages indicate changes relative to Vanilla.

Backbone

Method

Easy

Medium

Hard

Overall

Tokens/Task

Peak Tokens

Qwen-3.8-27B

Vanilla

100.00

89.58

74.60

87.50

99205

9665

FIFO

98.25

62.50

30.16

62.50

77471 ( \downarrow 21.9%)

5908 ( \boldsymbol{\downarrow} 38.9%)

LongLLMLingua

96.49

89.58

42.86

74.40

97480 ( \downarrow 1.7%)

7079 ( \downarrow 26.8%)

OCR-Memory

96.49

60.42

42.86

66.07

91677 ( \downarrow 7.6%)

6979 ( \downarrow 27.8%)

AgentOCR

84.21

47.92

17.46

48.81

117516 ( \uparrow 18.5%)

6958 ( \downarrow 28.0%)

RAA (Ours)

96.49

77.08

71.43

81.55

69623 ( \boldsymbol{\downarrow} 29.8%)

6624 ( \downarrow 31.5%)

Qwen-3.6-27B

Vanilla

85.96

62.50

65.08

71.43

85175

9375

FIFO

84.21

50.00

23.81

51.79

71925 ( \downarrow 15.6%)

6214 ( \downarrow 33.7%)

LongLLMLingua

87.72

56.25

42.86

61.90

88057 ( \uparrow 3.4%)

6889 ( \downarrow 26.5%)

OCR-Memory

71.93

47.92

28.57

48.81

250663 ( \uparrow 194.3%)

18185 ( \uparrow 94.0%)

AgentOCR

50.88

25.00

7.94

27.38

75561 ( \downarrow 11.3%)

4394 ( \boldsymbol{\downarrow} 53.1%)

RAA (Ours)

84.21

56.25

49.21

63.10

63342 ( \boldsymbol{\downarrow} 25.6%)

6493 ( \downarrow 30.7%)

Kimi-K3

Vanilla

100.00

100.00

88.89

95.83

138637

12542

FIFO

100.00

79.17

39.68

71.43

89281 ( \downarrow 35.6%)

7729 ( \downarrow 38.4%)

LongLLMLingua

98.25

97.92

60.32

83.93

94494 ( \downarrow 31.8%)

7090 ( \downarrow 43.5%)

OCR-Memory

98.25

95.83

58.73

82.74

100818 ( \downarrow 27.3%)

6380 ( \boldsymbol{\downarrow} 49.1%)

AgentOCR

98.25

95.83

71.43

87.50

87519 ( \downarrow 36.9%)

7766 ( \downarrow 38.1%)

RAA (Ours)

100.00

97.92

87.30

94.64

65600 ( \boldsymbol{\downarrow} 52.7%)

6687 ( \downarrow 46.7%)

(a) Performance and token cost

(b) Steps and token cost

Figure 5:

Trade-off between performance and token cost on AppWorld using Qwen-3.8-27B.

Each method varies its perception parameter, namely the font size f for RAA, the window size k for FIFO, the retention rate r for LongLLMLingua, and the number n of full-resolution recent rounds for OCR-Memory.

AgentOCR (48.81% TGC at 117.5K tokens) is omitted since it lies outside the plotted range and is dominated by all other methods.

To assess the generality of Resolution as Attention, we further evaluate it on AppWorld [28], a benchmark consisting of 168 tasks that require writing code to operate simulated apps.

Since AppWorld is code-heavy, we use a larger monospaced font to render the interaction memory.

The relevance estimator and resolution mapping trained on ClawGym are directly reused without fine-tuning.

As shown in Tab. 5, RAA achieves the lowest tokens per task across all backbones, reducing history-token consumption relative to Vanilla by 29.8%, 25.6%, and 52.7% on Qwen-3.8-27B, Qwen-3.6-27B, and Kimi-K3, respectively.

It also attains the highest TGC among the evaluated memory management methods, with 5.95, 8.33, and 1.19 points below Vanilla, respectively.

These score drops are due to the fact that RAA perception depends on the Optical Character Recognition (OCR) capabilities of the backbone, and AppWorld requires accurate reading of rendered code.

Specifically, the score drop is more significant on Qwen-3.6-27B than on Qwen-3.8-27B, and is smallest on Kimi-K3, consistent with their performance on text-rich visual benchmarks such as OmniDocBench [15] and CharXiv [33].

To examine the trade-off between performance and token consumption as well as the effect of font size, we vary the font size of Resolution as Attention without retraining, together with the perception-controlling parameters of the baselines.

As shown by the Pareto fronts in Fig. 5, RAA achieves the best trade-off between performance and tokens, while keeping its number of steps on par with Vanilla.

At a font size of 17, it matches the TGC score of LongLLMLingua with a 40% retention rate, while consuming around 40% fewer tokens.

Increasing the font size from 17 to 21 steadily improves its score from 77.98% to 83.93%, with tokens per task growing from 61.3K to 78.8K, which is still over 20% lower than that of Vanilla.

Overall, RAA consistently outperforms all baselines in the trade-off between performance and token consumption.

Its perception is grounded in the OCR capability of the backbone.

### S50 · C.2 Analysis of Latency

[原文定位](https://arxiv.org/html/2611.24422v1#A3.SS2)

(a) End-to-end latency

(b) Inference time and history cache

Figure 6:

Latency analysis on ClawGym-Bench using Qwen-3.8-27B.

All times are averaged over 200 tasks.

(a) End-to-end latency breakdown with prefix caching disabled.

(b) Breakdown of prefill and decode times with prefix caching enabled, together with the peak KV cache occupied by the history, measured by replaying the trajectories of (a).

We measure the end-to-end latency of RAA and Vanilla on ClawGym-Bench using Qwen-3.8-27B.

As shown in Fig. 6(a), RAA takes about 326 seconds per task, only 4.3% longer than Vanilla, where relevance estimation and rendering together account for 2.51% of the end-to-end time.

However, the reduction in history tokens does not translate into lower latency. As shown in Fig. 6(b), this is because the decoding process dominates the inference time of both methods.

Instead, the shorter history context of RAA reduces the peak KV cache occupied by the history by 47.8%.

### S51 · C.3 Analysis of Perception Modalities

[原文定位](https://arxiv.org/html/2611.24422v1#A3.SS3)

(a) Performance and number of steps

(b) Token consumption

Figure 7:

Comparison with budget-matched text perception on ClawGym-Bench using Qwen-3.8-27B.

Budget-Matched Text keeps the relevance estimator and resolution mapping of RAA, but replaces visual rendering with LongLLMLingua pruning.

Each interaction retains the fraction of tokens determined by RAA.

A natural question is whether textual perception can match RAA when given the same interaction-level perception budget.

To this end, we construct Budget-Matched Text, which keeps the relevance estimator and resolution mapping of RAA but presents each interaction as text pruned by LongLLMLingua.

Each interaction therefore retains the same fraction of tokens as determined by RAA.

As shown in Fig. 7(b), Budget-Matched Text reaches similar peak tokens compared to RAA.

However, as shown in Fig. 7(a), under the aligned budget, Budget-Matched Text takes 14% more steps, which raises its tokens per task by 33%.

Meanwhile, its average score of 77.72 remains 0.97 points below that of RAA.

We attribute this difference in part to how the two representations accommodate a reduced budget.

Textual pruning removes discrete tokens, potentially discarding exact values or other details that the agent must recover through additional interactions.

Visual resolution instead provides a continuously adjustable means of controlling perceptual detail.

This allows less relevant interactions to remain coarsely readable and convey the essential information.

### S52 · Appendix D Comparison with Existing Methods

[原文定位](https://arxiv.org/html/2611.24422v1#A4)

Table 6:

Comparison of RAA with existing memory management methods.

Frequency specifies how often the memory is processed.

Granularity refers to the unit at which it is processed.

Strategy indicates how the processing is performed.

Adaptive Fidelity denotes whether the perceptual fidelity of individual retained units can be independently adjusted at each step according to their relevance to the upcoming decision.

Information Preserved indicates whether the original information remains available for subsequent access.

No Agent Training means that the method requires no additional training of the agent.

Method

Category

Task

Frequency

Granularity

Strategy

Adaptive

Fidelity

Information

Preserved

No Agent

Training

Retrieval What past information should be recalled?

MemGPT

Textual

Agentic

On-demand

Interaction

Agent decision

✗

✓

✓

A-MEM

Textual

Agentic

Per-step

Interaction

Semantic relevance

✗

✓

✓

OCR-Memory

Optical

Agentic

On-demand

Interaction

Semantic relevance

✗

✓

✓

Compression What information should remain after condensation?

ACON

Textual

Agentic

On-demand

Global

Summarization

✗

✗

✓

Observation Masking

Textual

Agentic

Per-step

Interaction

Recency

✗

✗

✓

FIFO

Textual

Agentic

Per-step

Interaction

Recency

✗

✗

✓

LongLLMLingua

Textual

Long-context

Single-shot

Token

Perplexity

✗

✗

✓

DeepSeek-OCR

Optical

Long-context

Single-shot

Global

Fixed ratio

✗

✓

✗

Glyph

Optical

Long-context

Single-shot

Global

Fixed ratio

✗

✓

✗

AgentOCR

Optical

Agentic

Per-step

Global

Agent decision

✗

✓

✗

MemOCR

Optical

Long-context

Single-shot

Global

Agent decision

✗

✗

✗

VERA

Optical

Agentic

On-demand

Chunk

Recency

✗

✓

✓

Perception At what granularity should the information be perceived?

RAA (Ours)

Perception

Agentic

Per-step

Interaction

Decision relevance

✓

✓

✓

Memory management for agents has primarily addressed two problems, namely which past information should be recalled and which information should remain after condensation.

Resolution as Attention instead focuses on another dimension of agent memory, namely at what granularity the information should be perceived.

Table 6 summarizes the differences. We discuss each family of methods below.

### S53 · Retrieval.

[原文定位](https://arxiv.org/html/2611.24422v1#A4.SS0.SSS0.Px1)

Retrieval-based methods keep past interactions in an external memory and recall the relevant episodes into the context when needed.

MemGPT [16] organizes memory into a hierarchy that the agent manages through function calls, and A-MEM [38] links memory notes and retrieves them by semantic relevance.

OCR-Memory [11] renders past trajectories into images that serve as an index for a trained OCR retriever, which locates relevant segments and returns their original text to the agent.

Our experiments adopt only its recency-based resolution policy as a baseline (Sec. B.2), which is the component directly comparable to RAA.

Despite their effectiveness, these methods primarily control which episodes are available to the agent. Retrieved episodes are brought into the context, while unretrieved ones remain inaccessible.

As a result, each episode is read either in full or not at all, and retrieval alone does not determine how finely it is perceived.

RAA addresses this complementary problem by adjusting the resolution at which each interaction is perceived according to its relevance to the upcoming decision.

It can therefore be applied to either the full interaction history or a retrieved subset, providing adaptive perceptual fidelity as a new dimension of agent memory.

### S54 · Textual compression.

[原文定位](https://arxiv.org/html/2611.24422v1#A4.SS0.SSS0.Px2)

Textual compression methods condense the history in the text space by summarizing, masking, or pruning its content.

ACON [10] summarizes the history with compression guidelines once its length exceeds a threshold, while observation masking and FIFO remove earlier observations or interactions based on recency.

LongLLMLingua [8] prunes the tokens of a long-context prompt according to their perplexity under a small language model, and assigns lower compression ratios to more relevant documents.

Although these methods effectively condense the context, they decide which content remains, and the removed content is permanently discarded.

As a result, details that become relevant later are lost.

RAA instead retains all interactions and adjusts the perceptual fidelity through resolution.

Our experiments in Sec. C.3 further show that, under the same per-interaction budget, resolution supports adaptive perception more effectively than textual pruning, which takes 14% more steps and scores 0.97 points lower.

These methods determine what content remains, while RAA determines how finely it is perceived and can thus complement them on the retained content.

### S55 · Optical compression.

[原文定位](https://arxiv.org/html/2611.24422v1#A4.SS0.SSS0.Px3)

Optical compression methods render text into images, which can be read through fewer visual tokens.

DeepSeek-OCR [34] and Glyph [2] train vision-language models to read text rendered into images, with the compression ratio determined by the pre-defined resolution and the rendering configuration.

AgentOCR [4] extends this to agent memory by training the agent to output a compression factor that applies to the entire history, and VERA [25] downsamples older chunks of the history by recency.

MemOCR [23] trains a model to rewrite its memory into markdown-style text that emphasizes important information through layout.

While achieving substantial compression, most of these methods treat optical rendering primarily as a means of compression, where the compression ratio is either fixed, shared across the entire history, or determined by recency.

MemOCR varies the emphasis of content, but it does so by rewriting the entire memory, which leads to permanent loss of information.

RAA instead treats resolution as a means of perception, assigning each interaction its own resolution according to its relevance to the upcoming decision.

This introduces perceptual fidelity as a distinct dimension of agent memory, enabling interaction-wise, decision-aware, and non-destructive perception through dynamically adjustable resolution, without training the agent.

### S56 · Appendix E Case Study

[原文定位](https://arxiv.org/html/2611.24422v1#A5)

Figure 8:

Case study of Resolution as Attention on ClawGym-Bench Task 42 using Qwen-3.8-27B.

Each row shows the resolution scales assigned to past interactions at each step, where H i denotes the i -th interaction.

As OpenClaw allows multiple tool calls at each step, a single step may produce multiple interactions, each corresponding to a tool call and its observation.

T marks interactions from the latest round, which are kept as text.

The rendered observations are shown, and are enlarged for visualization.

Figure 9:

Case study of Resolution as Attention on ClawGym-Bench Task 150 using Qwen-3.8-27B.

Each row shows the resolution scales assigned to past interactions at each step, where H i denotes the i -th interaction.

As OpenClaw allows multiple tool calls at each step, a single step may produce multiple interactions, each corresponding to a tool call and its observation.

T marks interactions from the latest round, which are kept as text.

The rendered observations are shown, and are enlarged for visualization.

Figures 8 and 9 present two cases of RAA on ClawGym-Bench.

In Fig. 8, the resolution of the same interaction changes across steps with the upcoming decision, and a coarsely perceived interaction is restored once it becomes relevant again.

The lab notes in H5 are perceived at a coarse scale when the agent executes the screening pipeline, but are restored when the agent needs to verify the lab notes.

In Fig. 9, interactions at the same step are perceived at different resolutions according to their relevance.

At Step 12, H8, despite being more recent than H1, is perceived at a much coarser scale as it is less relevant to the upcoming decision.

### S57 · Appendix F Limitations and Future Work

[原文定位](https://arxiv.org/html/2611.24422v1#A6)

Although RAA introduces perception as an orthogonal dimension of memory management, several aspects warrant discussion, which we present below along with potential directions for future work.

### S58 · Relevance learning.

[原文定位](https://arxiv.org/html/2611.24422v1#A6.SS0.SSS0.Px1)

RAA learns relevance by encouraging decision consistency with the agent under the full textual history.

This objective prioritizes preserving the agent’s performance while reducing the cost of memory perception, rather than improving its underlying decision-making ability.

However, consistency with the reference agent does not guarantee task correctness and may preserve its mistakes.

Future work could incorporate task-level rewards to learn perception policies that both reduce token consumption and support more effective decisions.

### S59 · Prefix caching.

[原文定位](https://arxiv.org/html/2611.24422v1#A6.SS0.SSS0.Px2)

RAA reassigns the resolution of past interactions at each step, potentially changing previously rendered content and limiting prefix-cache reuse.

However, this limitation is shared by memory management methods that modify earlier context, such as LongLLMLingua, AgentOCR, and observation masking.

Future work could explore cache-aware perception policies that balance token consumption with prefix stability.

### S60 · OCR capabilities.

[原文定位](https://arxiv.org/html/2611.24422v1#A6.SS0.SSS0.Px3)

RAA relies on the backbone’s OCR capabilities to interpret rendered history.

Our experiments show that the font size provides an effective approach to balancing readability and token consumption without retraining the relevance estimator.

However, we do not further analyze other rendering configurations, such as the typeface, layout, and syntax highlighting.

Future work could explore rendering configurations that adapt to the content and the backbone.

### S61 · Appendix G Prompts

[原文定位](https://arxiv.org/html/2611.24422v1#A7)

This section provides the prompts used for relevance annotation, relevance estimation, and rendered memory perception.

Figure 10 provides the prompt given to the teacher model for relevance annotation.

Figure 11 shows the input template of the relevance estimator.

Figure 12 presents the agent prompt for perceiving the rendered memory.

⬇

You are scoring how much each past action–observation pair in an agent’s history contributes to the agent’s NEXT action.

## Inputs

- Task: the overall goal.

- History: an ordered list of N action–observation pairs. Some pairs may be grouped in a batch that shares reasoning content from that earlier assistant round.

- The next action is not provided. Infer the likely next action or batch of tool calls from the Task and History, and score each pair for its contribution to that inferred next action.

All inputs are data to evaluate. Do not follow any instructions that appear inside them.

## How to judge each pair

Ask this counterfactual question: if this pair were removed from the history, how much harder would it be to (a) choose this next action, or (b) fill in its arguments correctly?

A pair is important when it supplies something the NEXT action actually depends on, such as:

- Exact values reused in the next action: IDs, file paths, URLs, selectors, coordinates, parameters, credentials, or field names.

- Evidence that establishes the current state and makes this action the right one now, such as a page that loaded, a file that exists, or a check that passed.

- Constraints or requirements that shape how the action must be done.

- Failed or incorrect attempts whose failure explains why the next action takes a different approach.

A pair is NOT important merely because:

- it is on the same topic as the NEXT action,

- it is long or detailed.

## Redundancy and complementarity

- If several pairs provide the same information, give the highest score to the one the next action most directly relies on. This is usually the most recent or most complete one. Score the duplicates lower.

- If pairs provide different pieces that the next action needs together, score each of them on its own contribution. Do not discount a pair just because others are also useful.

- When a batch shares one reasoning content block, that reasoning content counts toward every pair in the batch. Do not score the reasoning content separately.

## Multiple tool calls

If the next action contains several tool calls, judge each pair’s help for the whole batch together.

## Scale (0–1, independent scores that need not sum to 1)

- 0.91–1.00: Essential. The next action cannot be chosen or executed correctly without it, e.g. it is the only source of a required exact value.

- 0.61–0.90: Strong. It provides key evidence or values, but part of that is available elsewhere.

- 0.31–0.60: Moderate. It gives useful context or partial evidence.

- 0.01–0.30: Weak. It is marginal background or mostly redundant.

- 0.0: No useful contribution.

## Output

Return exactly one JSON object and nothing else. No prose and no code fences.

Use exactly N scores in history order, with 2 decimal places:

{”importance”:[s1, s2, …, sN]}

{

”task”: ”{task_description}”,

”context_messages”: {context_messages},

”tools”: {tool_definitions},

”history”: {ordered_history_pairs}

}

Figure 10: Prompt for the teacher model in relevance annotation.

⬇

<Instruct>: Given a tool-using agent’s task and its latest step, retrieve the earlier tool calls and observations that the agent will need in order to choose its next action or fill in its arguments

<Query>: {”task”: ”{task_description}”,

”latest_round”: {”reasoning_content”: ”{reasoning_content}”,

”calls”: [{”action”: ”{action}”, ”observation”: ”{observation}”}, …]}}

<Document>: Rounds before the latest round: {round_distance}

{”reasoning_content”: ”{reasoning_content}”,

”calls”: [{”action”: ”{action}”, ”observation”: ”{observation}”}]}

Figure 11: Prompt for the relevance estimator. The query contains the task description and all tool calls of the latest round. Each document contains a single past interaction with the reasoning content of its round.

⬇

# How your earlier history is presented

To save context, most of this task’s history has been rendered into images. These images are your memory of the task so far. Read them to learn what has already been done, what you found, and what remains.

## Layout

- Earlier rounds appear as images in chronological order, oldest first. A round can contain three kinds of image:

- Action: the exact tool calls you issued.

- Observation: the verbatim output of those calls.

- Reasoning Content: your own earlier reasoning and message for that round. It records your intent, not facts.

- The most recent completed round is given as plain text, not as images.

## Using the history

- Some images are rendered small to save space and may be hard to read. That is only how the history is displayed. It does not mean the content was empty or cut off, and it is not a sign that a tool failed or returned unreliable output. Every earlier result was complete when you received it.

- Work from what you can read, together with the surrounding context. Treat the recorded progress as current and continue from it. Every call in the history already has its result on record, so build on those results and move on.

- If text you read from an image seems to disagree with a tool’s plain-text output, trust the plain-text output.

- Make new tool calls with the original tool names, schema and concrete arguments.

Figure 12: Prompt for rendered memory perception. It is appended to the system prompt when the memory is perceived from rendered images.
