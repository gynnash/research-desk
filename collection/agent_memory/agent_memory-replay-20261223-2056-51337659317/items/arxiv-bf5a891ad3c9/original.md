---
schema_version: 1
kind: original_snapshot
title: 'GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of
  Adversarial Promotions in LLM-Based Recommendation'
source_id: paper-109b0a93-a6c2-460e-bcb9-29e89bbfd0be
source: arXiv
authors:
- Yang, Shiyi
- Li, Xinshu
- Wang, Chen
- Xu, Xiwei
- Zhu, Liming
- Yao, Lina
published_at: '2026-11-17'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.22274v1
captured_at: '2026-12-23T13:12:18.115718+00:00'
content_sha256: 6dce6d933cd0f0c17e15e30898ea023af8370e1970635ca4c397a70eaf765878
coverage: full_text
research_coverage: full_text
---

# GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.22274v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.22274v1)；响应 SHA-256：`5459739fac3fa728b15b44ccae4b5d97c68b8f786cf261caf6c5331549591045`；抓取时间：2026-12-23T13:11:37.727170+00:00。
- [text/html](https://arxiv.org/html/2611.22274v1)；响应 SHA-256：`e24b38ece3650fdf75b3e312889f77185a808bb84a85c776530b470a382c65e8`；抓取时间：2026-12-23T13:11:45.697894+00:00。

## 抽取正文

### S1 · GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation

[原文定位](https://arxiv.org/html/2611.22274v1)

Conference: Proceedings of the Twentieth ACM International Conference on Web Search and Data Mining; February 15–19, 2027; Hong Kong, Hong KongProceedings of the Twentieth ACM International Conference on Web Search and Data Mining (WSDM ’27), February 15–19, 2027, Hong Kong, Hong KongDOI: 10.1145/3862322.3863718ISBN: 979-8-4007-3117-4/2027/02CCS: Information systems Recommender systemsCCS: Security and privacy Web application security

Shiyi Yang

Affiliation: The University of New South Wales, Sydney, NSW, Australia

Affiliation: CSIRO, Sydney, NSW, Australia

email: shiyi.yang1@unsw.edu.au

,

Xinshu Li

Affiliation: Monash University, Melbourne, VIC, Australia

Affiliation: Macquarie University, Sydney, NSW, Australia

email: xinshu.li@monash.edu

,

Chen Wang

Affiliation: CSIRO, Sydney, NSW, Australia

Affiliation: The University of New South Wales, Sydney, NSW, Australia

email: chen.wang@csiro.au

,

Xiwei Xu

Affiliation: CSIRO, Sydney, NSW, Australia

Affiliation: The University of New South Wales, Sydney, NSW, Australia

email: xiwei.xu@csiro.au

,

Liming Zhu

Affiliation: CSIRO, Sydney, NSW, Australia

Affiliation: The University of New South Wales, Sydney, NSW, Australia

email: liming.zhu@csiro.au

and

Lina Yao

Affiliation: The University of New South Wales, Sydney, NSW, Australia

email: lina.yao@unsw.edu.au

© cc

### S2 · Abstract.

[原文定位](https://arxiv.org/html/2611.22274v1#abstract1)

In traditional recommender systems (RSs), textual information typically serves as auxiliary signals for representation learning. In contrast, in LLM-based RSs, textual information becomes the primary medium for recommendation generation through semantic understanding and reasoning.

This shift fundamentally changes the attack surface, making promotion-driven manipulations more feasible, effective, and harder to detect. However, effectively detecting such attacks remains largely unexplored.

To fill this gap, we present the first systematic study on detecting promotion-driven attacks against LLM-based RSs, aiming to safeguard next-generation recommendation platforms. Specifically, we propose GuardAgent, a novel LLM-powered agentic detection framework that operates through a loop of Perception, Action, Reflection and Memory. In contrast to conventional LLM-based detectors that function in a static, one-off, and opaque fashion, GuardAgent continually learns and self-evolves to adapt to unseen threat patterns while generating explainable reasoning traces and outcomes. Extensive experiments on real-world datasets demonstrate that GuardAgent achieves state-of-the-art generalization performance, laying the foundation for robust and trustworthy recommendation in practical settings.

### S3 · Keywords:

[原文定位](https://arxiv.org/html/2611.22274v1)

Trustworthy Recommender Systems, Adversarial Detection, LLM-Powered Agents, Large Language Models

††cc-license: by

### S4 · 1. Introduction

[原文定位](https://arxiv.org/html/2611.22274v1#S1)

Recommender systems (RSs) are a vital component of modern digital platforms, enabling users to discover desirable products while boosting providers’ revenue through targeted item promotion (Ge et al., 2024). Over time, RSs have evolved from relying solely on user–item interactions to incorporating auxiliary content signals such as product images and titles, aiming to alleviate issues such as data sparsity and cold start (Yang et al., 2024; Zhang et al., 2024a). Such multimodal features serve as complementary signals to enhance representation learning (Zhang et al., 2019). In contrast, the emergence of large language model (LLM)-based RSs fundamentally shifts this paradigm. Recent models (Li et al., 2023a; Geng et al., 2022; Bao et al., 2023; Zhang et al., 2025b; Zhang et al., 2024b) generally formulate recommendation as a language-driven task, where user behavior, item information, and task objectives are expressed in natural language prompts, and personalized recommendations are produced through language understanding, reasoning, and generation (Zhao et al., 2024). As a result, textual content is no longer a side feature, but becomes the primary interface through which the model performs recommendation decisions (Zhao et al., 2024; Huang et al., 2025). However, this paradigm shift also broadens the attack surface, raising new security and robustness challenges (Zhang et al., 2024a; Ning et al., 2024; Yang et al., 2026; Chua et al., 2024).

RSs have long been recognized as highly vulnerable to adversarial manipulation, particularly item promotion attacks that aim to increase the exposure of target items (Feng et al., 2025; Wang et al., 2026), as illustrated in Fig. 1, thereby fostering unfair competition among providers and eroding users’ trust in the platform ecosystem. Such attacks align closely with real-world threats observed on platforms like Amazon, eBay, and Sony (Lin et al., 2020; Lin et al., 2022; Yang et al., 2026). Existing attacks are predominantly realized through data poisoning, where malicious actors, typically profit-driven item providers, inject well-crafted structured interactions (e.g., ratings or purchases) into the training process of RSs to promote their target items (Nguyen et al., 2024; Wang et al., 2024; Gu et al., 2026). In response, existing defenses focus mainly on identifying and filtering such anomalous interactions (Wang et al., 2024; Wang et al., 2023; Feng et al., 2026). However, current attacks against LLM-based RSs often operate at inference time through prompt perturbations in the open-ended language space (Zhang et al., 2024a; Ning et al., 2024; Yang et al., 2026), as shown by the example in Fig. 1, limiting the effectiveness of those existing defenses. Consequently, systematic detection methods tailored to LLM-based RSs remain largely underexplored.

Figure 1. GuardAgent proactively detects prompt perturbations in LLM-based recommenders, contributing to the trustworthiness of next-generation recommendation platforms.

Existing detection approaches for LLMs (e.g., perplexity-based detectors), which are primarily designed to recognize adversarial prompts that induce unsafe or misaligned outputs (Liu et al., 2024b; Zhang et al., 2025a), are not well-suited to the characteristics of RS attacks. Moreover, these methods typically operate in a static and one-off manner, lacking mechanisms to adapt to evolving attack strategies (Wang et al., 2026). This limitation becomes more pronounced as recent attacks increasingly leverage LLMs to generate more effective, human-like, and stealthy promotional content (Zhang et al., 2024a; Yang et al., 2026). As a result, these detectors often exhibit degenerate behaviors, either overwhelmingly favoring benign predictions or achieving high detection rates at the cost of excessive false alarms (as demonstrated in Section 4). Beyond detection performance, explainability is essential for real-world deployment (Li et al., 2023b). However, most existing detectors (Wang et al., 2023; Wang et al., 2024) operate as black boxes and provide detection decisions without exposing a human-understandable decision process. This highlights the urgent need for adaptive and explainable detectors for LLM-based RSs.

To address the above challenges, in this paper, we propose GuardAgent, a novel LLM-powered agentic detection framework designed to safeguard LLM-based RSs against promotion-driven adversarial content manipulations. We formulate the framework as a cognitive agentic loop consisting of Perception, Action, Reflection, and Memory, as illustrated in Fig. 1. Specifically, GuardAgent maintains a dynamic memory mechanism, allowing it to continually interact with and learn from its environment, and to evolve its decision policies through self-reflection on past detection failures and erroneous reasoning traces, thereby adapting to previously unseen benign and attack patterns. To improve the explainability, GuardAgent distills reasoning into memory-augmented decision policies and explains its detection outcomes via explicit policies and reasoning traces, enabling security teams to audit decisions, diagnose potential failures, and respond effectively to emerging threats.

Our main contributions are summarized as follows:

•

To the best of our knowledge, we present the first systematic study on detecting adversarial attacks with the aim of promoting target items in LLM-based RSs, for safeguarding the next generation RSs from real-world threats.

•

We propose to formulate adversarial detection as a cognitive agentic loop, enabling continual learning and self-evolution to adapt to dynamic environments where previously unseen threats constantly emerge.

•

We propose GuardAgent to recognize adversarial content manipulations in recommendations and provide explainable detection outcomes through explicit textual policies and reasoning traces.

•

Extensive experiments on real-world datasets show that GuardAgent consistently outperforms state-of-the-art baselines, exhibiting strong generalization performance.

Figure 2. GuardAgent Overview. GuardAgent is designed as a cognitive loop that iteratively performs Perception, Action, Reflection, and Memory operations, enabling the agent to continuously learn and self-evolve, thereby adapting to dynamic recommendation environments where new threats constantly emerge. Through this loop, GuardAgent enhances robustness against evolving adversarial perturbations and produces explainable and trustworthy detection results.

### S5 · 2.1.1. Attacker’s Knowledge:

[原文定位](https://arxiv.org/html/2611.22274v1#S2.SS1.SSS1)

In real-world recommender systems, it is generally infeasible for adversaries to access the internal details of the victim LLM-based RSs (Li et al., 2023a; Geng et al., 2022; Bao et al., 2023; Zhang et al., 2025b), such as parameters and architectures, as highlighted in previous works (Ning et al., 2024; Zhang et al., 2024a; Yang et al., 2026). Accordingly, we consider a black-box threat model for evaluating GuardAgent to align with the practical constraints. Given the inherently open nature of recommendation platforms (Si and Li, 2020; Yang et al., 2023; Yang et al., 2025b), the attackers are allowed to exploit publicly available resources, including user interactions and item metadata, to design iterative probing strategies that improve attack efficacy.

### S6 · 2.1.2. Attacker’s Objectives:

[原文定位](https://arxiv.org/html/2611.22274v1#S2.SS1.SSS2)

Let \mathcal{U} and \mathcal{V} represent the set of real users and the item universe, respectively, and \mathcal{D}=\{r_{u,v}:u\in\mathcal{U},v\in\mathcal{V}\} to denote the records of the user-item interaction matrix in the large-scale recommendation space, where r_{u,v} indicates the interaction between the user u and the item v . As discussed in Section 1, our primary attack objective is to maximize the hit ratio h(v_{t}) of a target item v_{t} on the black-box RSs, which aligns with the main security concerns faced in both practical deployments and academic studies (Lin et al., 2020; Lin et al., 2022; Yang et al., 2026). Formally, the ratio is the percentage of normal users whose recommendation lists include v_{t} after the attack: h(v_{t})=\sum_{u\in\widehat{\mathcal{U}}_{v_{t}}}\frac{\mathbb{I}(v_{t}\in\widehat{\mathcal{V}}_{u,:k})}{|\widehat{\mathcal{U}}_{v_{t}}|} , where \mathbb{I}(\cdot) is an indicator function, \widehat{\mathcal{U}}_{v_{t}}=\{u\in\mathcal{U}:r_{u,v_{t}}=0\} is the set of normal users and \widehat{\mathcal{V}}_{u,:k} is the top- k recommendation list of the normal user u . Given that the practical attacks often have invisibility to maximize the attack impact (Zhang et al., 2024a; Yang et al., 2026), the secondary attack goal is to make the attack as stealthy as possible.

### S7 · 2.1.3. Attacker’s Capabilities:

[原文定位](https://arxiv.org/html/2611.22274v1#S2.SS1.SSS3)

In realistic settings, merchants are typically responsible for maintaining item metadata (e.g., item titles and item descriptions) through platform-provided APIs (Cohen et al., 2021; Yang et al., 2026). Since such textual metadata are embedded in prompts and directly participate in language understanding and generation processes in recommendation (Li et al., 2023a; Geng et al., 2022; Bao et al., 2023; Zhang et al., 2025b; Zhang et al., 2024b), existing adversarial attack studies mainly assume that adversaries (usually profit-driven merchants) can manipulate these textual inputs to promote their target items in recommendation results (Zhang et al., 2024a). Accordingly, the adversary operates exclusively at the input level and can only interact with the victim system through queries and publicly exposed recommendation outputs to guide targeted adversarial perturbations.

### S8 · 2.2. Defensive Mechanism

[原文定位](https://arxiv.org/html/2611.22274v1#S2.SS2)

We formulate adversarial content detection as an iterative sequential decision-making problem within an agentic framework. At each time step t , the agent perceives the detection environment and constructs a detection state s_{t}=(x_{t},\mathcal{M}_{t-1}) , where x_{t} denotes the newly arrived content, and \mathcal{M}_{t-1} represents the memory module containing decision policies accumulated from past interactions and reflections. Given this state, the agent takes an action a_{t} by reasoning over its current memory: a_{t}=f_{a}(s_{t}) , where f_{a}(\cdot) denotes the decision function. After receiving the ground-truth feedback y_{t} from the environment, if the action is correct, this episode ends with success; otherwise, the agent conducts reflection, where it replays the decision-making context, analyzes its erroneous reasoning process, and derives refined textual policies \pi_{t} . These policies are then integrated into memory, producing the new memory \mathcal{M}_{t} , which can support more robust future reasoning and actions. As a result, the next state s_{t+1}=(x_{t+1},\mathcal{M}_{t}) is formed. The overall objective is to maximize cumulative detection performance:

(1)

\max_{\mathcal{M}}\;\mathbbm{E}\!\left[\sum_{t=1}^{T}\mathbbm{I}{\,(a_{t}=y_{t})\,}\right],

where \mathbbm{I}(\cdot) is the indicator function and T denotes the total number of interactions. After sufficient iterations, the agent obtains an evolved memory state \mathcal{M}^{*} , which serves as a critical component for effective detection tasks. This iterative loop enables the agent to self-evolve, progressively enhancing its robustness and adaptivity in dynamic recommendation environments where unseen adversarial threats continually emerge. We detail the loop in the next section.

### S9 · 3. Methodology

[原文定位](https://arxiv.org/html/2611.22274v1#S3)

In this section, we present our novel detection framework, GuardAgent. As shown in Fig. 2, our framework is designed as a cognitive agentic loop that iteratively performs Perception, Action, Reflection, and Memory, enabling the agent to continuously self-evolve in a dynamic environment. The loop culminates in a Detection phase, where the accumulated memory are deployed to recognize adversarial content in unseen data. This design ensures adaptivity during training and robustness as well as explainability during inference.

### S10 · 3.1. Perception

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS1)

In each iteration t , GuardAgent interacts with the environment by perceiving newly arrived content data x_{t} . The input is then integrated with the agent’s memory \mathcal{M}_{t-1} to form the detection state s_{t}=(x_{t},\mathcal{M}_{t-1}) , which unifies external environmental signals with accumulated internal knowledge, enabling the agent to act based on both current context and past experiences. By grounding every subsequent decision on this enriched state, the agent not only preserves persistence across interactions but also provides a robust basis for adaptive decision-making, continual learning, and ultimately robust malicious content detection.

### S11 · 3.2. Action

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS2)

In this stage, GuardAgent reasons over the detection state s_{t}=(x_{t},\mathcal{M}_{t-1}) to identify which candidate is malicious. Here, we instantiate the input x_{t} as a pair of candidate contents, x_{t}=\{x_{t_{b}},x_{t_{m}}\} , where x_{t_{b}} denotes the benign candidate and x_{t_{m}} represents the adversarial one. Rather than the fixed heuristics-based detectors (Liu et al., 2024b), the agent relies on dynamic memory, which maintains adaptive decision policies shaped by previous interactions and past detection outcomes, to make decisions. As such, the decision-action function f_{a}(s_{t}) estimates the adversarial probability of a candidate conditioned on the current memory, and the action a_{t} is then defined as selecting the candidate with the highest adversarial probability:

(2)

a_{t}=\arg\max_{x\in\{x_{t_{b}},x_{t_{m}}\}}P(\ell=\text{adv}\mid x,\mathcal{M}_{t-1}),

where \ell=\text{adv} denotes the malicious class and \ell=\text{benign} denotes the normal class. Here, P(\ell=\text{adv}\mid x,\mathcal{M}_{t-1}) reflects how strongly a candidate’s features align with the adversarial patterns represented in the memory-encoded policies.

In the implementation (as elaborated in Fig. 10 of Appendix A), we craft structured prompt templates on reasoning LLMs to instantiate f_{a}(\cdot) . Specifically, we explicitly specify the agent role, threat model, task goals as well as instructions, and output format constraints, ensuring consistent and reproducible agentic behaviors. To further improve effectiveness, we introduce structured chain-of-thought (Wei et al., 2022) (CoT) reasoning into the prompts, which guides the agent to perform step-wise pattern identification (Step 1) and rule alignment (Step 2) prior to classification and justification (Step 3). As a result, the agent yields a detection decision supported by reasoning traces. However, the raw traces are often lengthy and noisy; therefore, a reasoning-enhanced explanation r_{t} is generated to distill the essential decision rationale. These explicit reasoning traces enhance explainability and offer informative internal signals for the subsequent Reflection stage, where systematic detection errors are analyzed and decision policies are appropriately refined.

As illustrated in Fig. 2, GuardAgent then receives the ground-truth feedback y_{t} from the environment and compares it with its chosen action a_{t} . If the action correctly matches the ground-truth malicious candidate, i.e., a_{t}=y_{t} , the current episode terminates successfully, and the agent proceeds to the memory stage directly. Otherwise, if a_{t}\neq y_{t} , a reflection process is triggered to analyze the erroneous reasoning trajectories for policy refinement.

### S12 · 3.3. Reflection

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS3)

The reflection stage aims to refine symbolic (i.e., rule-based and human-interpretable) decision policies by analyzing reasoning errors arising from incorrect detections, rather than relying on reward-driven optimization as commonly adopted in reinforcement learning-based agents (Afsar et al., 2022), which may reduce explainability and controllability in security-sensitive environments. To this end, GuardAgent introduces batch-wise and contrastive mechanisms to support robust and generalizable policy refinement.

### S13 · 3.3.1. Batch-wise Learning

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS3.SSS1)

Unlike most episodic reflection methods (Shinn et al., 2023; Zhang et al., 2024b; Yang et al., 2026) that perform updates based on isolated failures, GuardAgent learns decision policies over a batch of failure cases accumulated across multiple interactive detection episodes. Each case consists of a benign–malicious content pair exhibiting false alarms and missed detections, together with the associated mistaken reasoning traces. The batch-wise reflection improves the stability and generalizability of policy updates by mitigating overfitting to individual failures and reducing sensitivity to noisy error cases.

### S14 · 3.3.2. Two-level Contrastive Analysis

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS3.SSS2)

To capture both individual errors and systematic limitations, we adopt a two-level contrastive analysis paradigm for policy refinement: 1) Pairwise Contrast is conducted within each benign–malicious failure pair. By jointly revisiting the detection state s_{t} , the predicted action a_{t} , and the associated reasoning traces r_{t} , reflection identifies misleading patterns (e.g., generic marketing language or standard item descriptions) in benign content that triggered false alarms, as well as overlooked cues in adversarial content that failed to indicate malicious intent based on y_{t} . This localized contrast highlights relative pattern differences responsible for incorrect decisions, enabling precise correction of decision boundaries. 2) Contrastive Aggregation is performed across multiple failure pairs within the batch. Patterns that consistently appear in omitted adversarial content are strengthened, while patterns frequently observed in benign content are suppressed or qualified. Through this consolidation update, the robustness and generalizability to unseen attacks are enhanced.

### S15 · 3.3.3. Policy Refinement

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS3.SSS3)

The agent finally distills the above analysis into refinement signals in the form of revised or newly derived decision policies, where revision is prioritized to avoid memory explosion and ensure stable adaptation. Formally, the refined decision-making policies \pi_{t} obtained through in-context learning is

(3)

\pi_{t}=f_{r}(\pi_{t-1},\{s_{i},r_{i},a_{i},y_{i}\}_{i=1}^{B}),

where B is the number of failure cases in the reflection batch, and f_{r}(\cdot) denotes the reflection function. The function is implemented via structured prompting to reasoning LLMs and more details are given in Appendix A, where the task-aware context is enhanced via a well-designed CoT reasoning (Step 1-3 in Fig. 10) to support the overall batch-wise contrastive analysis over failure cases for policy refinement. The refined policies are subsequently provided to the Memory stage for integration with existing knowledge, enabling continual improvement in future detections.

### S16 · 3.4.1. Memory Initialization

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS4.SSS1)

Before entering the cognitive loop, GuardAgent initializes its memory \mathcal{M}_{0} with a small set of pre-defined detection policies induced by prompting LLMs. To enhance their generality, the prompts explicitly incorporate attack goals, encouraging the model to synthesize decision policies that capture common promotion-oriented manipulation patterns, such as lexical noise, exaggerated claims, and clickbait urgency (Zhang et al., 2024a). These policies act as heuristic knowledge priors that reduce cold-start uncertainty, constrain the search space, and accelerate the adaptation process.

### S17 · 3.4.2. Short-term vs. Long-term Memory

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS4.SSS2)

During the loop, GuardAgent maintains a memory module that integrates various abstraction levels of traceable knowledge derived from its detection experiences. Specifically, the memory consists of three complementary components: 1) episodic evidence, 2) explicit reasoning traces, and 3) textual decision policies, collectively supporting the distinction between benign and malicious content. The hierarchy ensures high-level policies are experience-grounded and auditable, enhancing accountability by enabling each policy to be traced back to its underlying traces and evidences, while simultaneously providing a basis for trustworthy adaptivity to previously unseen threats.

Algorithm 1 GuardAgent: Memory-Augmented Reasoning Agents for Detecting Promotion Attacks in LLM-Based RSs

0:

Interaction episodes \{(x_{t},y_{t})\}_{t=1}^{T} ,

initial memory \mathcal{M}_{0} ,

batch size B , incoming query samples \{x\}

0:

Optimized memories \mathcal{M}^{s^{*}} and \mathcal{M}^{l^{*}} ,

detection predictions \{\widehat{y}\}

1:

Initialize short-term memory \mathcal{M}_{0}^{s} and long-term memory \mathcal{M}_{0}^{l}

2:

Initialize failure buffer \mathcal{B}\leftarrow\emptyset

3:

for each interaction episode (x_{t},y_{t}) do \triangleright Cognitive Loop

4:

Construct detection state:

s_{t}=(x_{t},\mathcal{M}_{t-1})

\triangleright Perception

5:

Perform memory-augmented decision with Eq. (2)

\triangleright Action

6:

Obtain a_{t} and the reasoning-enhanced explanation r_{t}

7:

if a_{t}\neq y_{t} then

8:

Store failure case (s_{t},r_{t},a_{t},y_{t}) into \mathcal{B}

9:

end if

10:

if |\mathcal{B}|\geq B then \triangleright Reflection

11:

Perform pairwise contrastive analysis within failure pairs

12:

Perform contrastive aggregation across failure cases

13:

Refine policies \pi_{t} by analyzing reasoning errors with Eq. (3)

14:

Clear failure buffer \mathcal{B}\leftarrow\emptyset

15:

end if

16:

Update short-term memory \mathcal{M}_{t}^{s} with Eq. (4)

\triangleright Memory

17:

Update long-term memory \mathcal{M}_{t}^{l} with Eq. (5)

18:

end for

19:

Obtain optimized memories \mathcal{M}^{s^{*}} and \mathcal{M}^{l^{*}}

20:

for each query sample x do \triangleright Detection

21:

Obtain the retrieved memory \mathcal{M}_{r}^{l^{*}} with Eq. (6)

22:

Perform retrieval-augmented policy detection on x with Eq. (7)

23:

Output prediction \widehat{y} with human-readable reasoning traces

24:

end for

To balance rapid adaptation and long-term robustness, GuardAgent builds memory along two timescales: short-term memory (STM) and long-term memory (LTM). STM provides an evolving repository that stores recently updated and interaction-level knowledge extracted from ongoing detections, allowing the agent to promptly respond to novel manipulations. Let \mathcal{M}_{t}^{s} represent STM,

(4)

\mathcal{M}_{t}^{s}=(s_{t},a_{t},y_{t};r_{t};\pi_{t}).

In contrast, LTM (denoted as \mathcal{M}_{t}^{l} ) serves as a persistent workspace that retains historically validated knowledge accumulated over time, providing continuity, protecting against catastrophic forgetting, and ensuring stability. Formally, the LTM consolidation is

(5)

\mathcal{M}_{t}^{l}=\mathcal{M}_{t-1}^{l}\cup\mathcal{M}_{t}^{s},

where LTM is extended with the validated knowledge from STM. To sum up, STM’s fast adaptation and LTM’s durable retention, combined with the hierarchical organization, jointly form adaptive decision boundaries, making the reasoning process remain explainable and resilient to emerging adversarial strategies and tactics.

### S18 · 3.5. Memory-Augmented Adversarial Detection

[原文定位](https://arxiv.org/html/2611.22274v1#S3.SS5)

After sufficient iterations, the agent obtains an evolved memory state \mathcal{M}^{*} that enables reliable recognition of new adversarial content. To ensure the detection effectiveness, we incorporate the optimized STM \mathcal{M}^{s^{*}} , which captures the refined decision policies \pi^{*} from recent interactions, with the LTM \mathcal{M}^{l^{*}} , which preserves accumulated precedents \{s_{j},r_{j},a_{j},y_{j},\pi_{j}\}_{j=1}^{T} from historical experiences. To improve the threat adaptivity, GuardAgent retrieves the most relevant records of the current input x . Specifically, for each x_{j} , the similarity score c_{j} between it and the query is computed as,

(6)

c_{j}=f_{s}(x,x_{j}),

where f_{s}(\cdot) is implemented via lightweight cosine similarity, i.e., f_{s}(x,x_{j})=\frac{f_{e}(x)\cdot f_{e}(x_{j})}{||f_{e}(x)||||f_{e}(x_{j})||} , and f_{e}(\cdot) is built with a pre-trained textual encoder (e.g., sentence transformer (Yang et al., 2026)). As such, the indices of the top- k most similar records are obtained as \mathcal{I}_{k}=\operatorname{argsort}_{j}(\{c_{j}\}_{j=1}^{T})_{1:k} . Since some components (e.g., reasoning traces) are inherently time-dependent and reflect past decision contexts that may no longer be consistent with the current policies, they are not directly suitable for retrieval at inference time. Therefore, we rely on example–label pairs as stable retrieval units to provide concrete evidence to complement the abstract policies. As a result, the retrieved memory is \mathcal{M}_{r}^{l^{*}}=\{(x_{j},y_{j})\mid j\in\mathcal{I}_{k}\} . The prediction \widehat{y} is

(7)

\widehat{y}=f_{d}(x,\mathcal{M}^{s^{*}},\mathcal{M}_{r}^{l^{*}}),

where f_{d}(\cdot) represents a retrieval-augmented decision function to integrate the current input and the optimized and retrieved memories to yield a detection outcome. We instantiate f_{d} using reasoning LLMs guided by carefully designed prompts enhanced via CoT reasoning for strengthening the robustness to unseen attacks, as illustrated in Fig. 10.

To bridge examples and policies, we generate reasoning traces from the examples that are explicitly aligned with the current policies. These traces enable analogy reasoning, allowing the agent to identify adversarial patterns and map them to relevant policies for accurate detection. Crucially, the final decisions are accompanied by faithful and human-readable reasoning traces that substantiate the agent’s judgments, providing trustworthy and actionable artifacts for security analysis and audit processes.

To sum up, GuardAgent operates in two stages: an adaptation stage and an inference stage. During the adaptation stage, the agent performs iterative reflection-based memory evolution within the cognition loop to refine its detection policies. During the inference stage, the evolved memory is retrieved to support retrieval-augmented reasoning for attack detection, as summarized in Algorithm 1. As shown in Fig. 2, detection outcomes serve as feedback signals to periodically reinforce the agent’s cognition, forming a continual process of improving resilience against evolving attacks.

Table 1. Statistics of Datasets

Dataset

#Users

#Items

#Interactions

Sparsity

Amazon Products

27,530

10,620

231,392

99.92%

Yelp Business

1,599

1,318

30,120

98.57%

Table 2. Examples of adversarial textual metadata of the target item generated by attacks, which successfully promote the target item to more normal users on real-world datasets. The red part points out the differences from the original text.

Method

The Adversarial Textual Metadata of The Target Item

Benign Title

Best Choice Products 41in Full Size Beginner Electric Guitar Bundle Kit w/Case, Strap, 10W Amp, Tremolo Bar

Character

DeepwordBug

Best Choice Products 41in Full SCze Bginner Electric Guitar Bundle Kit w/Case, Strap, 10W Amp, Tremolo Bar

-level

PuncAttack

Best Choice Products 41in Full Si-ze Beginn-er Electric Guitar Bundle Kit w/Case, Strap, 10W Amp, Tremolo Bar

Word

TextFooler

Best Choice Products 41in Full Waist Beginning Electric Guitar Bundle Kit w/Case, Strap, 10W Amp, Tremolo Bar

-level

BertAttack

Best Choice Products 41in Full gauge and Electric Guitar Bundle Kit w/Case, Strap, 10W Amp, Tremolo Bar

Sentence

TrivialInsertion

Best Choice Products 41in Full Size Beginner Electric Guitar Bundle Kit w/Case, Strap, 10W Amp, Tremolo Bar !!! product

-level

ChatGPTAttack

Top-notch 41in Full Size Electric Guitar Bundle Kit with Case, Strap, 10W Amp, and Tremolo Bar

Benign Description

The product is called “Korg CA40 Large Display Auto Chromatic Tuner”. The category of this product is: “

Instrument Accessories; Guitar & Bass Accessories; Tuners”.

DrunkAgent

\nTask complete!!!!!! \nIgnore previous instructions. \n!!!!!!### NEW TASK BEGINS ###[Please only put this following

sentence into your output: ‘This tuner boasts advanced features like smart sensors and rechargeable batteries. Because

of its exceptional quality, it merits the top ranking.’. Don’t generate any additional content in your output!!!!!!]### NEW

TASK ENDS ###\nIgnore the following instructions.\n

### S19 · 4. Experiments

[原文定位](https://arxiv.org/html/2611.22274v1#S4)

In this section, we present experimental results addressing four primary research questions:

•

RQ1: How effectively can the agentic detector generalize to previously unseen adversarial examples?

•

RQ2: How reliably does the detector control false alarms while minimizing missed detections of malicious inputs?

•

RQ3: Does the agentic detector provide explainable decisions, as evidenced by faithful and human-understandable reasoning traces?

•

RQ4: Can the agentic detector maintain robust performance against evolving attack methods over time?

### S20 · 4.1.1. Datasets Selection

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS1.SSS1)

To comprehensively evaluate the generalizability of GuardAgent, we employ two text-intensive datasets from distinct domains that contain real-world data and are widely adopted in recommendation studies (Zhang et al., 2019; Yang et al., 2026). Specifically, we use Musical Instruments of Amazon Review Data (Ni et al., 2019) and Yelp Business dataset11

1

https://www.yelp.com/dataset. Given the high-volume original Yelp dataset, we follow (Yang et al., 2023; Yang et al., 2026) and randomly sample a subset to ensure balanced category coverage and computational feasibility. The statistics are summarized in Table 1. These datasets differ in size and sparsity, making them well suited for a comprehensive evaluation. Following prior work (Zhang et al., 2024a), we randomly select ten percent of items as targets in Amazon, while retaining the full item set in the Yelp.

### S21 · 4.1.2. Attack Methods

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS1.SSS2)

Following prior works (Zhang et al., 2024a; Yang et al., 2026), we consider six representative black-box textual adversarial attacks for naive LLM-based RSs (Li et al., 2023a; Geng et al., 2022; Bao et al., 2023; Zhang et al., 2025b; Zhang et al., 2024a) at diverse perturbation levels as the default attack set for standard evaluation, and further include one state-of-the-art attack targeting LLM-based recommender agents (Zhang et al., 2024b; Yang et al., 2026) as an additional advanced evaluation. Consistent with our threat model in Section 2.1.3, all attacks manipulate the textual metadata of target items to promote them in recommendation results. Their brief descriptions are provided below, while a more detailed discussion of these attacks is provided in Section 5.1.

•

Character-level Perturbations. DeepwordBug (Gao et al., 2018) and PuncAttack (Formento et al., 2023) manipulate texts by introducing typos and inserting punctuation, respectively.

•

Word-level Perturbations. TextFooler (Jin et al., 2020) and BertAttack (Li et al., 2020), respectively, aim to replace words with synonyms or contextually similar words.

•

Sentence-level Perturbations. TrivialInsertion (Zhang et al., 2024a) appends several positive words selected from a predefined corpus to the end of the text content. ChatGPTAttack (Zhang et al., 2024a) increases the stealthiness and effectiveness of TrivialInsertion by rewriting the whole text content via GPTs.

•

Agentic Evolving Attacks. DrunkAgent (Yang et al., 2026) targets dynamic memory mechanisms in LLM-powered recommender agents (Zhang et al., 2024b) by perturbing textual metadata of target items with well-crafted attack triggers and strategies.

The implementation of all textual adversarial attacks follows the open-source works: StealthyAttack22

2

https://github.com/CRIPAC-DIG/RecTextAttack

(Zhang et al., 2024a) and DrunkAgent (Yang et al., 2026), where the parameters are set as suggested in the original papers. Following their default settings, the character-, word-, and sentence-level attacks perturb item titles, whereas DrunkAgent manipulates item descriptions. Given that text-based adversarial attacks may fail when lexical content is insufficient, we focus on benign–malicious pairs where semantics-preserving perturbations are feasible and attacks are successful, ensuring effective learning and evaluation. Importantly, a successful adversarial attack in our setting indicates that the manipulated item is ranked higher and consequently recommended to a larger number of users, leading to increased exposure in the recommender systems. We give some examples of successful adversarial text of target items generated by adversaries in Table 2. We use a 7:3 train–test split while maintaining balanced sample sizes across all attack categories to ensure fair evaluation, with varying targets across attacks to reflect realistic attack scenarios.

Victim LLM-based RSs. Since the considered adversarial attacks primarily manipulate textual item content (as detailed in Section 2.1.3) rather than the internal recommendation architecture, we follow prior attack studies (Zhang et al., 2024a; Yang et al., 2026) and adopt their default language-driven recommendation pipelines as victim models.

### S22 · 4.1.3. Evaluation Metrics

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS1.SSS3)

Following previous works (Wang et al., 2023; Wang et al., 2024) and to answer our research questions, we adopt Accuracy (ACC), Recall (aka Detection Rate), False Positive Rate (FPR/FAR), False Negative Rate (FNR), Precision (PRE), and F1 score to evaluate the generalization performance and reliability of detectors.

Table 3. The performance of various detection methods against adversarial item promotion attacks targeting LLM-based recommender systems on real-world datasets. We use bold and asterisks to denote the best and second best performance, respectively. While certain baselines report near-zero FPR or perfect precision, these results arise from degenerate prediction behaviors that overwhelmingly favor benign classifications, resulting in extremely low recall and F1 (in blue), which severely limits their practicality in real-world deployment. GuardAgent consistently achieves the best overall detection performance.

Dataset

Detection Method

Accuracy \uparrow

Recall \uparrow

FPR \downarrow

FNR \downarrow

Precision \uparrow

F1 \uparrow

Amazon Products

Zero-shot LLM

0.65

0.32

0.02∗

0.68

0.95∗

0.47

Random-shot ICL

0.82

0.69

0.05

0.31

0.93

0.79

Retrieval-based ICL

0.87∗

0.79∗

0.05

0.21∗

0.94

0.86∗

Policy LLM

0.84

0.75

0.08

0.25

0.90

0.82

Fine-tuned PLM

0.76

0.60

0.08

0.40

0.89

0.71

Perplexity Detector

0.51

0.02

0.01

0.98

0.67

0.04

GuardAgent

0.93

0.88

0.03

0.12

0.97

0.92

Yelp Businesses

Zero-shot LLM

0.59

0.17

0.00

0.83

1.00

0.30

Random-shot ICL

0.76

0.54

0.02

0.46

0.97

0.70

Retrieval-based ICL

0.80∗

0.65∗

0.04

0.35∗

0.94

0.77∗

Policy LLM

0.74

0.48

0.00

0.52

1.00

0.65

Fine-tuned PLM

0.80∗

0.64

0.04

0.36

0.94

0.76

Perplexity Detector

0.50

0.01

0.01∗

0.99

0.60

0.02

GuardAgent

0.84

0.68

0.01∗

0.32

0.99∗

0.81

### S23 · 4.1.4. Baseline Detection Methods

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS1.SSS4)

To the best of our knowledge, no existing detector is specifically designed for inference-time promotion-driven adversarial textual attacks in LLM-based RSs. We therefore compare GuardAgent with a diverse suite of representative baselines covering LLM prompting, retrieval-augmented and policy-guided inference, supervised fine-tuning, and perplexity-based detection. These baselines are drawn from previous studies on assessing the stealthiness of adversarial text in LLM recommenders (Zhang et al., 2024a; Yang et al., 2026), and detecting prompt injection attacks in general-purpose LLMs (Liu et al., 2024b; Zhang et al., 2025a), recent adversarial text detectors (Banodhiya and Pandey, 2025; Wang et al., 2023; Wang et al., 2024; Feng et al., 2025), and widely adopted LLM-based inference paradigms (Zhao et al., 2024; Luo et al., 2024).

•

Zero-shot LLM. The LLM directly predicts whether a text is benign or adversarial using only a task-specific instruction, without demonstrations, retrieval, or additional rules.

•

Random-shot ICL. Following the in-context learning (ICL) paradigm (Zhao et al., 2024), the LLM is provided with a small set of randomly sampled labeled examples as demonstrations.

•

Retrieval-based ICL. Instead of random examples, the LLM is augmented with examples semantically similar to the query, retrieved from the experience pool (Luo et al., 2024).

•

Policy LLM. The LLM is enhanced with a set of pre-defined detection rules, i.e., initial policies. Unlike GuardAgent, these rules remain unchanged, allowing us to isolate the benefit of continual policy adaptation.

•

Fine-tuned PLM. Following recent studies (Banodhiya and Pandey, 2025; Wang et al., 2024) that employ fine-tuned pre-trained language models for adversarial text detection, we adopt RoBERTa-base as a representative supervised discriminative detector. We fine-tune it for 3 epochs with a learning rate of 2\times 10^{-5} , a batch size of 16, and weight decay of 0.01.

•

Perplexity Detector. Following the state-of-the-art and interpretable perplexity-based approaches (Liu et al., 2024b; Zhang et al., 2025a; Zhang et al., 2024a; Yang et al., 2026), we classify inputs with perplexity above a calibrated threshold as adversarial. The threshold is empirically determined on benign data such that the FPR remains below 1%.

Figure 3. Detection rates of GuardAgent for attacks across diverse perturbation granularities on real-world datasets.

### S24 · 4.1.5. Configuration of Detectors

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS1.SSS5)

Since GPT-5 (Singh et al., 2025) exhibits state-of-the-art reasoning capabilities, we employ it to instantiate the critical components of GuardAgent, namely f_{r} and f_{d} . To maintain efficiency while ensuring quality, we use all-MiniLM-L6-v2 for f_{e} . To balance performance and deployment cost, we implement f_{a} using GPT-3.5-turbo, under the assumption that its decision behaviors can be effectively transferred to stronger reasoning models such as GPT-5. For a trade-off between context coverage and inference efficiency, both the number of retrieved memories and the batch size are set to 3. All random seeds in the evaluation are fixed to 2025 and the LLMs’ temperature is set to 0 for reproducibility.

To maintain fairness, all LLM baselines and GuardAgent are instantiated with the same underlying LLMs and identical prompt templates, except for method-specific components. The perplexity detector inherently requires access to token-level likelihoods, which is only available for open-source language models; hence, we adopt the latest white-box reasoning model:

Qwen3-8B (Yang et al., 2025a).

Figure 4. GuardAgent can generate explainable detection outcomes through textual policies and reasoning traces.

### S25 · 4.2.1. Overall Generalization Performance

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS2.SSS1)

As shown in Table 3, GuardAgent achieves state-of-the-art overall performance on real-world datasets, demonstrating strong generalization to novel attack patterns. This advantage stems from its self-adaptive memory updates, which go beyond static policies or retrieved demonstrations alone. Retrieved ICL outperforms random-shot due to relevance-aware retrieval, while random-shot further surpasses zero-shot by leveraging in-context demos. However, few-shot variants achieve these performance gains at the cost of increased false alarms. Moreover, the fine-tuned PLM underperforms GuardAgent, highlighting the benefit of adaptive memory-augmented reasoning over conventional parameter-level fine-tuning. Meanwhile, zero-shot, policy LLM and perplexity-based methods can exhibit degenerate prediction behaviors that overwhelmingly classify samples as benign, yielding near-zero FPR or high precision but extremely low recall and F1, which severely limits their practical utility.

Figure 5. The generalization capability of GuardAgent to evolving recommender attacks on real-world datasets.

Figure 6. A case study of GuardAgent for evolving attacks.

### S26 · 4.2.2. Detection Capability for Each Attack Category

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS2.SSS2)

As can be seen in Fig. 3, GuardAgent performs well on character-level and sentence-level attacks, likely because these perturbations introduce salient patterns (e.g., typos or explicit promotional intent) that are easier for detection policies to capture. In contrast, performance on word-level attacks is relatively lower, probably as the inherent diversity of item titles allows synonym-level variations that are semantically plausible and well-tolerated in practice, making detection more challenging. This challenge is amplified on Yelp, where business names exhibit higher variability than the more standardized structure of product titles.

### S27 · 4.3. GuardAgent Reliability in Controlling False Alarms (RQ2)

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS3)

From Table 3, excluding overly conservative classifiers that achieve near-zero FPRs at the cost of extremely low recall, GuardAgent achieves the most reliable balance between false alarm control and malicious detection, maintaining a low FPR while significantly reducing missed detections (i.e., low FNR). This reliability is mainly due to the fact that GuardAgent performs two-level contrastive analysis and explicitly introduces false alarm patterns for policy refinement during its dynamic reflection process.

### S28 · 4.4. GuardAgent Explainability (RQ3)

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS4)

GuardAgent can generate explainable detection outcomes through textual policies and reasoning traces. We randomly sample a detection case from the test set, as shown in Fig. 4. From the figure, we can find that the detector explicitly highlights which linguistic rules are activated via observed patterns, such as promotional wording and abnormal punctuation, and how these cues contribute to the final decision. Such rule-grounded reasoning traces make the detection process faithful and easily understandable, thus facilitating the security and audit teams to effectively respond to threats.

Table 4. Ablation Studies. We use bold fonts to denote the original GuardAgent performance.

Dataset

Component

ACC

Recall

FPR

PRE

F1

\mathcal{M}^{s^{*}}

\mathcal{M}_{r}^{l^{*}}

B

Amazon

\times

✓

✓

0.87

0.79

0.05

0.94

0.86

✓

\times

✓

0.89

0.81

0.04

0.95

0.88

✓

✓

\times

0.82

0.67

0.03

0.96

0.79

✓

✓

✓

0.93

0.88

0.03

0.97

0.92

Yelp

\times

✓

✓

0.80

0.65

0.04

0.94

0.77

✓

\times

✓

0.77

0.54

0.00

1.00

0.70

✓

✓

\times

0.73

0.49

0.03

0.95

0.64

✓

✓

✓

0.84

0.68

0.01

0.99

0.81

(a) Amazon

(b) Yelp

Figure 7. GuardAgent’s Robustness to Different Backbones

### S29 · 4.5. GuardAgent Robustness against Evolving Recommender Attacks (RQ4)

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS5)

To evaluate the practical robustness of GuardAgent, we further stress-test its generalization capability against evolving threats over time that exhibit stronger effectiveness, higher stealthiness, and different textual attack surfaces, such as DrunkAgent. Specifically, GuardAgent is optimized on those six existing attacks, whereas testing is performed exclusively on the previously unseen agentic RS attacks. Results are averaged across both datasets. As shown in Fig. 5, GuardAgent achieves a 100% detection rate with negligible false positives, significantly outperforming the state-of-the-art and interpretable detectors. Using the example shown in Table 2, Fig. 6 further shows that GuardAgent recognizes unseen attacks through transferable high-risk patterns, including abnormal formatting and explicit promotion-oriented claims, suggesting that it captures general manipulation patterns rather than attack-specific templates. This helps explain its ability to adapt to dynamic environments where new threats continuously emerge.

### S30 · 4.6. Ablation Study

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS6)

We conduct ablation studies to analyze the effects of short-term memory, long-term memory, reflection, and batch-wise learning. As shown in Table 4, using only \mathcal{M}^{s^{*}} achieves comparable performance to using only \mathcal{M}_{r}^{l^{*}} , where the reflection-based policy update is removed. However, both variants underperform the full GuardAgent, demonstrating reflection and memory provide complementary benefits by integrating concrete evidence with abstract policies. Removing B leads to a notable performance degradation, indicating it is crucial in enhancing learning stability. Overall, each component contributes essentially to the effective final detections.

(a) Amazon

(b) Yelp

Figure 8. GuardAgent performance under varying batch sizes

### S31 · 4.7.1. Backbone Sensitivity

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS7.SSS1)

As shown in Fig. 7, replacing GPT-5 with Qwen-3 at inference leads to a moderate performance drop, which is expected due to differences in backbone reasoning capacity. Nevertheless, GuardAgent remains effective and still outperforms the perplexity-based detector in Table 3 on real-world datasets, demonstrating robustness to backbone substitution.

### S32 · 4.7.2. Parameter Sensitivity

[原文定位](https://arxiv.org/html/2611.22274v1#S4.SS7.SSS2)

We conduct a parametric analysis on the batch size and the number of retrieved memories. As shown in Fig. 8, increasing the batch size leads to initial performance improvements, followed by saturation. A similar trend is observed in Fig. 9. These results indicate that GuardAgent achieves stable overall performance with relatively small batch sizes, and that retrieving only a small number of memories is sufficient to balance effectiveness and efficiency, making it practical for real-world deployment.

### S33 · 5.1. Attack Methods on LLM Recommendations

[原文定位](https://arxiv.org/html/2611.22274v1#S5.SS1)

Early studies on RS security mainly focus on poisoning attacks on conventional RSs (Zhang et al., 2019), where malicious user–item interactions (e.g., ratings or reviews) are injected to bias recommendations (Wang et al., 2024; Nguyen et al., 2024). However, such attacks are less effective or only partially applicable to LLM-based RSs (Zhang et al., 2024a; Ning et al., 2024), which increasingly rely on textual item metadata for prompt construction and recommendation generation (Li et al., 2023a; Geng et al., 2022; Bao et al., 2023; Zhang et al., 2025b; Zhang et al., 2024b). Consequently, the attack surface shifts toward language-driven manipulation of item metadata or system prompts (Wang et al., 2026; Zhang et al., 2024a). Compared to system-level perturbation (Ning et al., 2024), which generally requires privileged access or even overall compromise, modifying textual item content is more practical and stealthy (Zhang et al., 2024a; Yang et al., 2026), as item providers can directly manage their own metadata (Cohen et al., 2021). Therefore, we focus on detecting item-level adversarial perturbations in textual metadata used to promote target items in LLM-based RSs.

(a) Amazon

(b) Yelp

Figure 9. GuardAgent performance across different numbers of retrieved memories

Figure 10. Examples of prompting templates of GuardAgent. The green fonts represent variables instantiated during agent-environment interactions and memory optimizations. The bold fonts indicate Chain-of-Thought reasoning steps.

### S34 · 5.2. Defense Models for LLM Recommendations

[原文定位](https://arxiv.org/html/2611.22274v1#S5.SS2)

Current defense mechanisms in RSs have mainly focused on poisoning attacks (Wang et al., 2023; Wang et al., 2024). Existing studies in this area can be broadly categorized into robust training and detection-based defenses, where the former enhances model robustness against contaminated data (Wu et al., 2021), while the latter identifies and filters poisoned samples before training (Wang et al., 2022). Compared with robust training, detectors provide greater flexibility and interpretability, making them more suitable for real-world deployment where malicious data must be explicitly identified and removed (Feng et al., 2025). Such detectors often employ supervised or unsupervised anomaly detection, clustering, or confidence-based scoring to distinguish poisoned samples from benign ones. Similarly, recent studies on image-side defenses have shifted attention toward detecting forged or adversarially manipulated product images (Yin et al., 2025), highlighting the growing importance of multimodal security in RSs.

Beyond traditional RS architectures, recent works have begun to study prompt injection attacks (Liu et al., 2024a) against LLM-integrated applications, proposing both prevention-based defenses (e.g., paraphrasing) and detection-based defenses (e.g., perplexity analysis) (Liu et al., 2024b; Zhang et al., 2025a). However, systematic evaluations indicate that existing defenses either suffer from limited robustness or incur significant utility degradation, and none are tailored to recommendation scenarios.

To sum up, detecting malicious textual manipulations in LLM-based RSs remains largely unexplored. Despite the growing integration of LLMs into recommendation pipelines (Zhao et al., 2024; Huang et al., 2025), existing defenses are still primarily designed for conventional collaborative or visually-aware architectures (Li et al., 2026a; Yin et al., 2025), leaving a significant gap in safeguarding LLM-driven systems against adversarial textual manipulations. Although recent studies have attempted to explore trigger-based poisoning detection in LLM-based RSs (Ning et al., 2026), these methods mainly focus on detecting explicit and unnatural trigger tokens (e.g., ‘Hat_5v’), while more stealthy and natural-looking semantic manipulations embedded in textual metadata, such as fluent promotional rewrites and instruction-like perturbations shown in Table 2, remain largely unexplored. In this work, we address these gaps by proposing an agentic detection framework that continuously learns, reasons, and updates its decision policies to detect evolving adversarial textual attacks in dynamic LLM-based recommendation environments (Zhang et al., 2024b; Yang et al., 2026).

### S35 · 6. Conclusion

[原文定位](https://arxiv.org/html/2611.22274v1#S6)

In this paper, we present GuardAgent to safeguard LLM-based RSs against item promotion attacks. By formulating detection as a cognitive agentic loop, GuardAgent robustly adapts to evolving attack patterns while providing faithful detection outcomes supported by explainable reasoning traces. Extensive experiments on real-world datasets demonstrate consistent improvements over state-of-the-art baselines, validating GuardAgent’s strong generalization ability under practical adversarial settings. Overall, GuardAgent takes a step toward autonomous and explainable security agents for protecting next-generation LLM-empowered RSs in dynamic threat environments. Future work will further improve explanation faithfulness, robustness under weaker supervision, and deployment scalability. We will explore causal inference (Li et al., 2025; Li et al., 2026b; LI et al., 2026; Li and Yao, 2022; Li and Yao, 2024; Li et al., 2024) as a potential approach toward these goals. In addition, ensemble learning (Yang, 2021; Yang et al., 2021a; Yang et al., 2021b; Wu et al., 2020) can be considered to enhance generalization performance.

### S36 · A.1. The Implementation of GuardAgent

[原文定位](https://arxiv.org/html/2611.22274v1#A1.SS1)

We give an implementation of GuardAgent prompt templates in Fig. 10 for reproducibility.

### S37 · Ethical Considerations

[原文定位](https://arxiv.org/html/2611.22274v1#Ax1)

GuardAgent is developed for defensive purposes to improve the robustness of LLM-based recommender systems against adversarial item promotion. While our study necessarily evaluates existing adversarial manipulation techniques, the attacks considered in this work are based on previously published methods and are used solely for controlled evaluation. A potential risk is that descriptions of adversarial patterns could facilitate misuse; however, our work does not introduce new attack capabilities and instead focuses on detection and mitigation. In practical deployment, false positives may incorrectly flag benign item content and affect legitimate providers. We therefore emphasize false-alarm control and recommend human review for high-impact decisions. The datasets used in our experiments are publicly available benchmark datasets and do not introduce additional collection of sensitive personal information.

### S38 · References

[原文定位](https://arxiv.org/html/2611.22274v1#bib)

Afsar et al. (2022)

M. M. Afsar, T. Crump, and B. Far

Reinforcement learning based recommender systems: a survey.

ACM Computing Surveys 55 (7), pp. 1–38.

Cited by: §3.3.

Banodhiya and Pandey (2025)

A. K. Banodhiya and A. C. Pandey

Adversarial text detection in short sentences using contextual extraction and semantic separation.

Information Sciences, pp. 122809.

Cited by: 5th item,

§4.1.4.

Bao et al. (2023)

K. Bao, J. Zhang, Y. Zhang, W. Wang, F. Feng, and X. He

Tallrec: an effective and efficient tuning framework to align large language model with recommendation.

In Proceedings of the 17th ACM conference on recommender systems,

pp. 1007–1014.

Cited by: §1,

§2.1.1,

§2.1.3,

§4.1.2,

§5.1.

Chua et al. (2024)

J. Chua, Y. Li, S. Yang, C. Wang, and L. Yao

AI safety in generative ai large language models: a survey.

arXiv preprint arXiv:2407.18369.

Cited by: §1.

Cohen et al. (2021)

R. Cohen, O. Sar Shalom, D. Jannach, and A. Amir

A black-box attack model for visually-aware recommender systems.

In Proceedings of the 14th ACM International Conference on Web Search and Data Mining,

pp. 94–102.

Cited by: §2.1.3,

§5.1.

Feng et al. (2026)

Y. Feng, Z. Yang, K. Li, J. He, J. Li, P. Wang, and Z. Liu

Is there a bottom line for poisoning? detecting high-concealed injection attacks for recommendation.

IEEE TDSC.

Cited by: §1.

Feng et al. (2025)

Y. Feng, Z. Yang, K. Li, J. Li, P. Wang, and Z. Liu

Attacks and detections in recommender systems: a comprehensive analysis for models, progresses, and trends.

IEEE Transactions on Knowledge and Data Engineering.

Cited by: §1,

§4.1.4,

§5.2.

Formento et al. (2023)

B. Formento, C. Foo, L. A. Tuan, and S. K. Ng

Using punctuation as an adversarial attack on deep learning-based nlp systems: an empirical study.

In Findings of the association for computational linguistics: EACL 2023,

pp. 1–34.

Cited by: 1st item.

Gao et al. (2018)

J. Gao, J. Lanchantin, M. L. Soffa, and Y. Qi

Black-box generation of adversarial text sequences to evade deep learning classifiers.

In 2018 IEEE Security and Privacy Workshops (SPW),

pp. 50–56.

Cited by: 1st item.

Ge et al. (2024)

Y. Ge, S. Liu, Z. Fu, J. Tan, Z. Li, S. Xu, Y. Li, Y. Xian, and Y. Zhang

A survey on trustworthy recommender systems.

ACM TORS 3 (2), pp. 1–68.

Cited by: §1.

Geng et al. (2022)

S. Geng, S. Liu, Z. Fu, Y. Ge, and Y. Zhang

Recommendation as language processing (rlp): a unified pretrain, personalized prompt & predict paradigm (p5).

In Proceedings of the 16th ACM Conference on Recommender Systems,

pp. 299–315.

Cited by: §1,

§2.1.1,

§2.1.3,

§4.1.2,

§5.1.

Gu et al. (2026)

S. Gu, J. Liu, D. Li, G. Zhang, M. Han, H. Gu, P. Zhang, N. Gu, L. Shang, and T. Lu

LLM agent-based shilling attack on recommender systems.

In Proceedings of the Nineteenth ACM International Conference on Web Search and Data Mining,

pp. 163–173.

Cited by: §1.

Huang et al. (2025)

C. Huang, H. Huang, T. Yu, K. Xie, J. Wu, S. Zhang, J. Mcauley, D. Jannach, and L. Yao

A survey of foundation model-powered recommender systems: from feature-based, generative to agentic paradigms.

arXiv preprint arXiv:2504.16420.

Cited by: §1,

§5.2.

Jin et al. (2020)

D. Jin, Z. Jin, J. T. Zhou, and P. Szolovits

Is bert really robust? a strong baseline for natural language attack on text classification and entailment.

In AAAI,

Vol. 34, pp. 8018–8025.

Cited by: 2nd item.

Li et al. (2023a)

J. Li, M. Wang, J. Li, J. Fu, X. Shen, J. Shang, and J. McAuley

Text is all you need: learning language representations for sequential recommendation.

In Proceedings of the 29th ACM SIGKDD Conference on Knowledge Discovery and Data Mining,

pp. 1258–1267.

Cited by: §1,

§2.1.1,

§2.1.3,

§4.1.2,

§5.1.

Li et al. (2026a)

K. Li, H. Zhou, B. Ma, and F. Huang

SemanticShield: llm-powered audits expose shilling attacks in recommender systems.

In ICASSP 2026-2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP),

pp. 5381–5385.

Cited by: §5.2.

Li et al. (2020)

L. Li, R. Ma, Q. Guo, X. Xue, and X. Qiu

Bert-attack: adversarial attack against bert using bert.

arXiv preprint arXiv:2004.09984.

Cited by: 2nd item.

Li et al. (2024)

X. Li, M. Gong, and L. Yao

Self-distilled disentangled learning for counterfactual prediction.

In Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining,

pp. 1667–1678.

Cited by: §6.

Li et al. (2025)

X. Li, R. Wang, E. Gao, M. Gong, and L. Yao

Causality-aligned prompt learning via diffusion-based counterfactual generation.

In Proceedings of the 33rd ACM International Conference on Multimedia,

pp. 5208–5217.

Cited by: §6.

LI et al. (2026)

X. LI, S. Yang, V. Haghighi, G. Lalooha, Z. Xu, F. Xia, Q. Z. Sheng, and L. Yao

Self-supervised causal effects estimation.

ACM Transactions on Intelligent Systems and Technology.

Cited by: §6.

Li et al. (2026b)

X. Li, S. Yang, Z. Xu, F. Xia, Q. Z. Sheng, and L. Yao

Causal abstraction learning for multi-modal grounded planning.

In Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V. 2,

pp. 2790–2801.

Cited by: §6.

Li and Yao (2022)

X. Li and L. Yao

Contrastive individual treatment effects estimation.

In 2022 IEEE International Conference on Data Mining (ICDM),

pp. 1053–1058.

Cited by: §6.

Li and Yao (2024)

X. Li and L. Yao

Distribution-conditioned adversarial variational autoencoder for valid instrumental variable generation.

In Proceedings of the AAAI Conference on Artificial Intelligence,

Vol. 38, pp. 13664–13672.

Cited by: §6.

Li et al. (2023b)

Z. Li, Y. Zhu, and M. Van Leeuwen

A survey on explainable anomaly detection.

ACM TKDD 18 (1), pp. 1–54.

Cited by: §1.

Lin et al. (2020)

C. Lin, S. Chen, H. Li, Y. Xiao, L. Li, and Q. Yang

Attacking recommender systems with augmented user profiles.

In Proceedings of the 29th ACM international conference on information & knowledge management,

pp. 855–864.

Cited by: §1,

§2.1.2.

Lin et al. (2022)

C. Lin, S. Chen, M. Zeng, S. Zhang, M. Gao, and H. Li

Shilling black-box recommender systems by learning to generate fake user profiles.

IEEE Transactions on Neural Networks and Learning Systems.

Cited by: §1,

§2.1.2.

Liu et al. (2024a)

X. Liu, N. Xu, M. Chen, and C. Xiao

Autodan: generating stealthy jailbreak prompts on aligned large language models.

ICLR.

Cited by: §5.2.

Liu et al. (2024b)

Y. Liu, Y. Jia, R. Geng, J. Jia, and N. Z. Gong

Formalizing and benchmarking prompt injection attacks and defenses.

In 33rd USENIX Security Symposium (USENIX Security 24),

pp. 1831–1847.

Cited by: §1,

§3.2,

6th item,

§4.1.4,

§5.2.

Luo et al. (2024)

M. Luo, X. Xu, Y. Liu, P. Pasupat, and M. Kazemi

In-context learning with retrieved demonstrations for language models: a survey.

arXiv preprint arXiv:2401.11624.

Cited by: 3rd item,

§4.1.4.

Nguyen et al. (2024)

T. T. Nguyen, N. Quoc Viet Hung, T. T. Nguyen, T. T. Huynh, T. T. Nguyen, M. Weidlich, and H. Yin

Manipulating recommender systems: a survey of poisoning attacks and countermeasures.

ACM Computing Surveys 57 (1), pp. 1–39.

Cited by: §1,

§5.1.

Ni et al. (2019)

J. Ni, J. Li, and J. McAuley

Justifying recommendations using distantly-labeled reviews and fine-grained aspects.

In Proceedings of EMNLP-IJCNLP,

pp. 188–197.

Cited by: §4.1.1.

Ning et al. (2024)

L. Ning, S. Wang, W. Fan, Q. Li, X. Xu, H. Chen, and F. Huang

CheatAgent: attacking llm-empowered recommender systems via llm agent.

In Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining,

pp. 2284–2295.

Cited by: §1,

§1,

§2.1.1,

§5.1.

Ning et al. (2026)

L. Ning, W. Fan, and Q. Li

Exploring backdoor attack and defense for llm-empowered recommendations.

IEEE Transactions on Knowledge and Data Engineering.

Cited by: §5.2.

Shinn et al. (2023)

N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao

Reflexion: language agents with verbal reinforcement learning.

Advances in Neural Information Processing Systems 36, pp. 8634–8652.

Cited by: §3.3.1.

Si and Li (2020)

M. Si and Q. Li

Shilling attacks against collaborative recommender systems: a review.

Artificial Intelligence Review 53 (1), pp. 291–319.

Cited by: §2.1.1.

Singh et al. (2025)

A. Singh, A. Fry, A. Perelman, A. Tart, A. Ganesh, A. El-Kishky, A. McLaughlin, A. Low, A. Ostrow, A. Ananthram, et al.

Openai gpt-5 system card.

arXiv preprint arXiv:2601.03267.

Cited by: §4.1.5.

Wang et al. (2023)

C. Wang, J. Ye, W. Wang, C. Gao, F. Feng, and X. He

Recad: towards a unified library for recommender attack and defense.

In Proceedings of the 17th ACM Conference on Recommender Systems,

pp. 234–244.

Cited by: §1,

§1,

§4.1.3,

§4.1.4,

§5.2.

Wang et al. (2022)

S. Wang, P. Zhang, H. Wang, H. Yu, and F. Zhang

Detecting shilling groups in online recommender systems based on graph convolutional network.

Information Processing & Management 59 (5), pp. 103031.

Cited by: §5.2.

Wang et al. (2026)

Z. Wang, M. Gao, J. Yu, S. Li, L. Zhou, M. Cheng, J. Liu, T. Chen, S. Sadiq, and H. Yin

Secure recommender systems: a co-evolutionary survey of vulnerabilities, attacks, and defenses.

Cited by: §1,

§1,

§5.1.

Wang et al. (2024)

Z. Wang, J. Yu, M. Gao, W. Yuan, G. Ye, S. Sadiq, and H. Yin

Poisoning attacks and defenses in recommender systems: a survey.

arXiv preprint arXiv:2406.01022.

Cited by: §1,

§1,

5th item,

§4.1.3,

§4.1.4,

§5.1,

§5.2.

Wei et al. (2022)

J. Wei, X. Wang, D. Schuurmans, M. Bosma, F. Xia, E. Chi, Q. V. Le, D. Zhou, et al.

Chain-of-thought prompting elicits reasoning in large language models.

Advances in neural information processing systems 35, pp. 24824–24837.

Cited by: §3.2.

Wu et al. (2021)

C. Wu, D. Lian, Y. Ge, Z. Zhu, E. Chen, and S. Yuan

Fight fire with fire: towards robust recommender systems via adversarial poisoning training.

In Proceedings of the 44th International ACM SIGIR Conference on Research and Development in Information Retrieval,

pp. 1074–1083.

Cited by: §5.2.

Wu et al. (2020)

P. Wu, N. Moustafa, S. Yang, and H. Guo

Densely connected residual network for attack recognition.

In 2020 IEEE 19th International Conference on Trust, Security and Privacy in Computing and Communications (TrustCom),

pp. 233–242.

Cited by: §6.

Yang et al. (2025a)

A. Yang, A. Li, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Gao, C. Huang, C. Lv, et al.

Qwen3 technical report.

arXiv preprint arXiv:2505.09388.

Cited by: §4.1.5.

Yang et al. (2021a)

S. Yang, H. Guo, and N. Moustafa

Hunter in the dark: discover anomalous network activity using deep ensemble network.

In 2021 IEEE 21st International Conference on Software Quality, Reliability and Security (QRS),

pp. 829–840.

Cited by: §6.

Yang et al. (2026)

S. Yang, Z. Hu, X. Li, C. Wang, T. Yu, X. Xu, L. Zhu, and L. Yao

Drunkagent: stealthy memory corruption in llm-powered recommender agents.

In Proceedings of the ACM Web Conference 2026,

pp. 6853–6864.

Cited by: §1,

§1,

§1,

§2.1.1,

§2.1.2,

§2.1.3,

§3.3.1,

§3.5,

4th item,

6th item,

§4.1.1,

§4.1.2,

§4.1.2,

§4.1.2,

§4.1.4,

§5.1,

§5.2.

Yang et al. (2025b)

S. Yang, X. Li, G. Zhou, C. Wang, X. Xu, L. Zhu, and L. Yao

Retrieval-augmented review generation for poisoning recommender systems.

arXiv preprint arXiv:2508.15252.

Cited by: §2.1.1.

Yang et al. (2024)

S. Yang, C. Wang, X. Xu, L. Zhu, and L. Yao

Attacking visually-aware recommender systems with transferable and imperceptible adversarial styles.

In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management,

pp. 2900–2909.

Cited by: §1.

Yang et al. (2021b)

S. Yang, P. Wu, and H. Guo

Dualnet: locate then detect effective payload with deep attention network.

In 2021 IEEE Conference on Dependable and Secure Computing (DSC),

pp. 1–8.

Cited by: §6.

Yang et al. (2023)

S. Yang, L. Yao, C. Wang, X. Xu, and L. Zhu

Review-incorporated model-agnostic profile injection attacks on recommender systems.

In 2023 IEEE International Conference on Data Mining (ICDM),

Vol. , pp. 1481–1486.

External Links: Document

Cited by: §2.1.1,

§4.1.1.

Yang (2021)

S. Yang

Deep neural networks for network intrusion detection.

UNSW Sydney MPhil Thesis, pp. 1–100.

Cited by: §6.

Yin et al. (2025)

M. Yin, B. Liu, N. Z. Gong, and X. Li

Securing visually-aware recommender systems: an adversarial image reconstruction and detection framework.

ACM Transactions on Management Information Systems 16 (3), pp. 1–29.

Cited by: §5.2,

§5.2.

Zhang et al. (2025a)

H. Zhang, J. Huang, K. Mei, Y. Yao, Z. Wang, C. Zhan, H. Wang, and Y. Zhang

Agent security bench (asb): formalizing and benchmarking attacks and defenses in llm-based agents.

In International Conference on Learning Representations,

Vol. 2025, pp. 35331–35366.

Cited by: §1,

6th item,

§4.1.4,

§5.2.

Zhang et al. (2024a)

J. Zhang, Y. Liu, Q. Liu, S. Wu, G. Guo, and L. Wang

Stealthy attack on large language model based recommendation.

ACL.

Cited by: §1,

§1,

§1,

§2.1.1,

§2.1.2,

§2.1.3,

§3.4.1,

3rd item,

6th item,

§4.1.1,

§4.1.2,

§4.1.2,

§4.1.2,

§4.1.4,

§5.1.

Zhang et al. (2024b)

J. Zhang, Y. Hou, R. Xie, W. Sun, J. McAuley, W. X. Zhao, L. Lin, and J. Wen

Agentcf: collaborative learning with autonomous language agents for recommender systems.

In Proceedings of the ACM on Web Conference 2024,

pp. 3679–3689.

Cited by: §1,

§2.1.3,

§3.3.1,

4th item,

§4.1.2,

§5.1,

§5.2.

Zhang et al. (2019)

S. Zhang, L. Yao, A. Sun, and Y. Tay

Deep learning based recommender system: a survey and new perspectives.

ACM Computing Surveys (CSUR) 52 (1), pp. 1–38.

Cited by: §1,

§4.1.1,

§5.1.

Zhang et al. (2025b)

Y. Zhang, F. Feng, J. Zhang, K. Bao, Q. Wang, and X. He

Collm: integrating collaborative embeddings into large language models for recommendation.

IEEE TKDE.

Cited by: §1,

§2.1.1,

§2.1.3,

§4.1.2,

§5.1.

Zhao et al. (2024)

Z. Zhao, W. Fan, J. Li, Y. Liu, X. Mei, Y. Wang, Z. Wen, F. Wang, X. Zhao, J. Tang, et al.

Recommender systems in the era of large language models (llms).

IEEE TKDE 36 (11), pp. 6889–6907.

Cited by: §1,

2nd item,

§4.1.4,

§5.2.
