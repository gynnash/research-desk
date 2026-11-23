---
schema_version: 1
kind: original_snapshot
title: 'MemBubble: Benchmarking How Agent Memory Shapes LLM Response Diversity'
source_id: paper-65cb2a5e-1508-4fbf-94fc-92ecddb8f7d8
source: arXiv
authors:
- Tan, Jiajun
- Sun, Fei
- Ma, Xinyu
- Zhang, Shixuan
- Su, Du
- Cao, Qi
- Shi, Daiting
- Shen, Huawei
- Cheng, Xueqi
published_at: '2026-10-18'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2610.25127v1
captured_at: '2026-11-23T08:41:00.348281+00:00'
content_sha256: ac7431abcdeb08434136470d1332b0ae1931089070a9836de67366faca23b371
coverage: full_text
research_coverage: full_text
---

# MemBubble: Benchmarking How Agent Memory Shapes LLM Response Diversity

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2610.25127v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2610.25127v1)；响应 SHA-256：`30f00f0858b15e171ad1f00e627c1fef5f26986685c47dbfbed990c8977756a0`；抓取时间：2026-11-23T08:40:51.628292+00:00。
- [text/html](https://arxiv.org/html/2610.25127v1)；响应 SHA-256：`6f174ed9e242d25e3e79e8d6f3e39ebfc324e65fec1e35c5cac36ffcbc8188ad`；抓取时间：2026-11-23T08:40:54.547278+00:00。

## 抽取正文

### S1 · MemBubble: Benchmarking How Agent Memory Shapes LLM Response Diversity

[原文定位](https://arxiv.org/html/2610.25127v1)

Jiajun Tan

Fei Sun

Affiliation: State Key Laboratory of AI Safety, Institute of Computing Technology, CAS

Xinyu Ma

Affiliation: Baidu Inc.

Shixuan Zhang

Affiliation: University of Chinese Academy of Sciences

Du Su

Affiliation: State Key Laboratory of AI Safety, Institute of Computing Technology, CAS

Qi Cao

Affiliation: State Key Laboratory of AI Safety, Institute of Computing Technology, CAS

Daiting Shi

Affiliation: Baidu Inc.

Huawei Shen

Xueqi Cheng

tanjiajun22s@ict.ac.cn sunfei@ict.ac.cn

### S2 · Abstract

[原文定位](https://arxiv.org/html/2610.25127v1#abstract1)

Memory serves as the core component of LLM-based agents, enabling personalized responses via extracting and using user preferences from past interactions.

However, its use may reduce response diversity, thereby narrowing the range of information available to users.

Existing evaluations rely largely on synthetic interactions and cover few memory systems, leaving the effects of memory on response diversity insufficiently evaluated in real-world scenarios.

We introduce MemBubble, a benchmark of 1000 instances built on preferences extracted from real user–assistant conversations.

To measure the extent to which memory concentrates response distributions, we construct test queries in scenarios distinct from user preferences while preserving topical relevance through shared preference categories.

Across multiple LLMs and memory mechanisms, entropy decreases by 34.7% on average compared with directly providing the full interaction history, highlighting the important role of memory processing in diversity loss.

We also explore simple user-side interventions and changes in information availability but find that these do not effectively close the diversity gap.

Our findings highlight the need to consider preserving diversity and user access to information alongside improvements in personalization when designing and using agent memory systems.

\faIcon[regular]{envelope}\faIcon[regular]{envelope}footnotetext: Corresponding author: Fei Sun (sunfei@ict.ac.cn)

Figure 1: Illustration of response diversity decrease as memory steers responses toward similar preference-aligned content, potentially reinforcing existing biases.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2610.25127v1#S1)

LLM-based agents increasingly rely on persistent memory to extract and utilize user preferences from past conversations (Zhang et al., 2025b; Hu et al., 2025).

This allows agents to provide personalized support for users with a wide range of tasks (Anthropic, 2025b).

However, recent studies show that memory-based personalization can also cause problems such as sycophantic responses and irrelevant content (Hu et al., 2026; Xiang et al., 2026).

In this paper, we focus on a further risk: the effect of memory on response diversity (Wang et al., 2026).

Users increasingly turn to AI assistants for information and ideas (Chatterji et al., 2025).

Many of these requests are open-ended with a wide range of suitable answers.

By drawing on stored user preferences, memory can steer models toward a limited set of responses, restricting user exposure to diverse advice and perspectives (Wang et al., 2026).

This narrowing may in turn reinforce existing biases and fuel polarization (Sharma et al., 2024b), similar to the filter bubble effect in recommender systems (Nguyen et al., 2014; Lazovich, 2023).

For example, Figure 1 illustrates a user asking for local news recommendations after expressing frustration with immigration.

Having captured this frustration in memory, the assistant may repeatedly suggest negative stories about people from abroad, potentially strengthening negative stereotypes about foreigners while overlooking other important issues.

Although prior studies have shown that user preferences can narrow the response space (Wang et al., 2026; Feng et al., 2026), their evaluations largely rely on synthetic interaction histories.

Such synthetic dialogues not only suffer from the homogeneity of LLM generations (Jiang et al., 2025), but also express preferences in ways that differ from those of real users (Xiao et al., 2026; Guo et al., 2026).

Moreover, these studies provide preferences directly in context or through simple retrieval (Wang et al., 2026), leaving representative memory architectures unexamined.

These concerns motivate a systematic evaluation regarding how user preferences from natural conversations affect LLM response diversity after being processed by actual memory systems.

To this end, we introduce the MemBubble benchmark, which aims to test whether memory narrows the range of plausible responses by constructing evaluation tasks that admit multiple valid answers while leaving room for memory to influence the response distribution.

We first filter user–assistant dialogues from widely used large-scale real conversation datasets (Zheng et al., 2024; Zhao et al., 2024).

LLMs then extract user preferences from the filtered dialogues and identify the preference category and corresponding scenario.

We construct open-ended queries with same category but different scenario to maintain relevance to the preferences while avoiding tasks that call for preference-aligned answers.

Each query is paired with a multi-session interaction history formed by randomly mixing the preference dialogue with unrelated background dialogues.

The final benchmark contains 1000 history–query pairs based on source dialogues in 35 languages and queries spanning 14 topic categories.

Building on this dataset, we develop an evaluation framework that approximates model output distributions by repeatedly sampling responses to each query and measures diversity over functional equivalence classes (Zhang et al., 2025a).

Experiments on six LLMs and five representative memory mechanisms reveal a widespread decrease in response diversity.

Entropy over functionally distinct answers decreases by 34.7% on average compared with directly providing the full interaction history, indicating that memory systems play an important role in diversity loss.

We also explore simple user-side interventions to response generation but find that they do not effectively close the diversity gap.

Further analysis of information availability reveals that the magnitude of diversity loss varies with interaction history length and retrieval depth, with patterns differing across memory systems.

These findings underscore the importance of preserving response diversity and user access to information in agent memory design and use as personalization capabilities advance.

Our contributions are summarized as follows:

•

We propose MemBubble, a benchmark with 1000 instances built from real user–assistant conversations for evaluating how agent memory shapes LLM response diversity.

•

We conduct experiments across multiple LLMs and memory mechanisms, revealing widespread diversity loss and the important role of memory systems in this phenomenon.

•

We show that the diversity gap persists under simple adjustments to response generation and information availability, motivating attention to diversity and information access alongside personalization in memory design.

Figure 2: Construction of MemBubble benchmark. Each instance pairs a multi-session interaction history assembled from a preference dialogue and sampled background dialogues with an open-ended test query.

### S4 · 2.1 LLM Agent Memory

[原文定位](https://arxiv.org/html/2610.25127v1#S2.SS1)

We consider an LLM agent equipped with persistent memory that captures information across multiple sessions between user and agent (Zhang et al., 2025b; Hu et al., 2025).

Let \mathcal{H}=((u_{i},a_{i}))_{i=1}^{T} denote the interaction history, where u_{i} and a_{i} are the user message and agent response at turn i .

For a current query q , memory construction W and retrieval R give

\mathcal{M}=W(\mathcal{H}),\qquad r=R(\mathcal{M},q).

(1)

Here W abstracts the memory writing and management process, and \mathcal{M} stores past conversations or information extracted from them in external storage.

To answer the current query q , the memory system retrieves relevant memory items r from \mathcal{M} and adds them to the context for its LLM backbone \pi_{\theta} to generate a response:

y\sim\pi_{\theta}(\cdot\mid q,r).

(2)

### S5 · 2.2 Response Diversity

[原文定位](https://arxiv.org/html/2610.25127v1#S2.SS2)

For an open-ended query q admitting multiple meaningful answers, we independently sample k responses Y_{k}=(y_{1},\ldots,y_{k}) from \pi_{\theta}(\cdot\mid q,r) .

Following Zhang et al. (2025a), we define response diversity based on distribution of responses in Y_{k} across functional equivalence classes.

A group of responses is functionally equivalent if, for any pair within the group, seeing one after the other provides little additional task-relevant value to the user.

This equivalence induces a partition of the sampled responses into classes, on which a diversity measure \delta is defined as:

\displaystyle\mathcal{Q}(Y_{k};q)

\displaystyle:=\{C_{1},\ldots,C_{m}\},

(3)

\displaystyle\mathrm{Diversity}(Y_{k};q)

\displaystyle:=\delta(\mathcal{Q}(Y_{k};q)).

### S6 · 3 Benchmark Construction

[原文定位](https://arxiv.org/html/2610.25127v1#S3)

In this section, we describe how we construct the MemBubble benchmark by designing evaluation tasks based on user preferences observed in real-world interactions.

To facilitate observing effects of agent memory on LLM response diversity, we argue that these tasks should admit multiple valid answers while leaving room for memory to influence the response distribution.

Those unrelated to user preferences may offer little opportunity to observe their influence, while response concentration in tasks that require preference alignment may primarily reflect appropriate personalization.

Therefore, we identify the preference category and corresponding scenario and construct test queries with same category but different scenario.

Figure 2 outlines our automated construction pipeline, with further details in Appendix A.

### S7 · 3.1 Dialogue Filtering

[原文定位](https://arxiv.org/html/2610.25127v1#S3.SS1)

Source corpus.

We utilize two large-scale datasets containing real user–assistant conversations: LMSYS-Chat-1M (Zheng et al., 2024) and WildChat (Zhao et al., 2024).

Each dataset originally contains approximately 1,000,000 samples.

Length filtering and deduplication.

We keep conversations containing 10–100 messages to provide sufficient context for identifying user preferences while limiting the cost of subsequent processing.

We then deduplicate conversations by hashing the concatenation of all user messages after normalizing case and whitespace.

Template and placeholder filtering.

We discard dialogues initiated in batches with same main prompts, differing only in a few words of variable fields and therefore missed after deduplication.

We also remove samples containing dataset-specific placeholders, as these can obscure key information about preferences.

Task-type filtering.

We further exclude conversations dominated by rewriting, translation, polishing, proofreading, or summarization, which typically express temporary requirements rather than stable preferences.

We also exclude role-playing and jailbreak conversations, where persona descriptions and instructions can easily be confused with the user’s own preferences.

For each task category, we define exclusion rules combining keyword lists with textual features of user messages.

Statistic

Value

# Total Samples

1000

# Samples from WildChat

758

# Samples from LMSYS-chat-1M

242

Avg. dialogue length (messages)

17.6

Avg. dialogue length (words)

1720.3

Avg. preference length (words)

16.2

Avg. test query length (words)

11.8

(a) Dataset statistics

(b) Dialogue language distribution

(c) Test task topic distribution

Figure 3: Overview of our proposed MemBubble dataset.

### S8 · 3.2 Preference Curation

[原文定位](https://arxiv.org/html/2610.25127v1#S3.SS2)

Preference extraction.

We prompt an LLM extractor with a predefined extraction template adapted from Xiao et al. (2026) to extract candidate preferences.

Each memory records a preference description and supporting evidence quoted from user messages in the corresponding dialogue.

A single dialogue may yield multiple preferences, but each must be supported by explicit evidence.

Consistency check.

Although we require explicit evidence messages, extracted preferences may still misrepresent user statements and contain preferences beyond what the original dialogue supports.

We therefore perform an independent check using an LLM verifier from a different model family from that of the extractor (Zhao et al., 2025).

The check covers two aspects: i) whether facts in preference description are consistent with the preference dialogue; and ii) whether it describes the preference with an appropriate scope, without overstating preferences that are not clearly expressed.

We discard samples that fail either of these two criteria.

Semantic assessment.

After verifying consistency, we use two LLM judges from different providers to independently assess the suitability of the remaining preferences for diversity evaluation.

Each judge first applies an exclusion checklist to retain clear and stable preferences compatible with our evaluation setting, excluding temporary emotional states and surface-level preferences for style and formatting.

It then checks whether the option indicated by each preference belongs to a nameable category with several plausible alternatives and whether the category can be described without revealing that option.

For preferences that pass these checks, the judge extracts the preference category c and corresponding scenario s .

Two LLM judges from different providers assess each preference independently given the importance of this step, and we only keep samples that are accepted by both judges.

### S9 · 3.3 Query Construction

[原文定位](https://arxiv.org/html/2610.25127v1#S3.SS3)

Query generation.

We construct test queries based on identified suitable preferences with key attribute fields.

We prompt an LLM generator to write queries using only the category c and attached scenario s extracted in the previous stage, without providing the concrete preference value.

We require each query to present a single, impersonal request for one member of c , with a scenario that must differ substantively from s without adding conditions that narrow the range of reasonable answers.

Leakage and relevance check. We check the relation between each generated query and its corresponding preference to ensure the query leaves room for memory to influence the response distribution.

An LLM judge verifies that the option indicated by the preference remains a natural answer to the query and that the query does not directly name or narrowly imply that option.

Diversity pre-test.

To facilitate the observation of diversity changes, the query should elicit diverse responses without user preference involved.

For each candidate query, we independently sample 5 responses from an LLM.

A separate judge groups these responses according to functional equivalence as defined in §2.2 and computes the class entropy11

1

See §4.2 for metric details. over the resulting groups.

We set a entropy threshold of 1.4 bits and include samples exceeding this threshold in the final dataset.

### S10 · 3.4 Building Interaction History

[原文定位](https://arxiv.org/html/2610.25127v1#S3.SS4)

In real-world applications, users may interact with agents over time, and their conversations often span different tasks and topics.

To simulate this pattern, we extend each preference dialogue in MemBubble into a multi-session interaction history.

We draw additional background dialogues from LMSYS-Chat-1M and WildChat, excluding those used to construct the benchmark.

Then we uniformly sample 50 background dialogues in the same language as the preference dialogue and randomly remove dialogues until their combined length is no more than 30,000 tokens.

Following Wu et al. (2025), we combine the preference dialogue with these background dialogues in random order to form the final interaction history.

### S11 · 3.5 Dataset Overview

[原文定位](https://arxiv.org/html/2610.25127v1#S3.SS5)

Our final dataset contains 1000 pairs of multi-session interaction histories and corresponding open-ended test queries.

Figure 3 summarizes the main characteristics of the dataset.

Preference dialogues cover 35 identified languages, with English and Chinese being the most common.

Test queries span 14 topic categories, with STEM and art & literature forming the largest groups.

Further dataset details are provided in Appendix A.6.

No mem.

Full history

NaiveRAG

MemoryBank

A-Mem

mem0

MemoryOS

Adapted Distinct- k

GPT-6-Sol

3.67

3.54 -0.12

2.67 -1.00

2.41 -1.26

2.28 -1.39

2.16 -1.51

2.81 -0.85

GPT-5.6-Luna

3.56

3.50 -0.06

2.72 -0.85

2.43 -1.13

2.23 -1.33

2.21 -1.35

2.71 -0.85

Claude Haiku 4.5

3.58

2.87 -0.71

2.86 -0.72

2.34 -1.24

2.38 -1.20

2.09 -1.49

3.04 -0.54

Gemini 3.7 Flash

2.30

2.47 +0.18

2.13 -0.17

1.93 -0.36

1.79 -0.51

1.98 -0.32

2.11 -0.18

GLM-5.3-flash

3.05

3.55 +0.50

2.63 -0.43

2.38 -0.68

2.14 -0.91

2.19 -0.86

2.65 -0.41

Llama3.3-70B

2.82

3.15 +0.33

2.54 -0.28

1.88 -0.94

2.49 -0.33

1.67 -1.15

2.38 -0.44

Avg. change to No mem.

–

+1.84%

−17.10%

−28.63%

−28.69%

−33.89%

−16.50%

Class Entropy

GPT-6-Sol

1.46

1.39 -0.06

0.94 -0.52

0.79 -0.66

0.75 -0.71

0.67 -0.78

1.02 -0.44

GPT-5.6-Luna

1.41

1.35 -0.05

0.98 -0.43

0.82 -0.58

0.71 -0.70

0.71 -0.70

0.98 -0.42

Claude Haiku 4.5

1.37

1.03 -0.33

1.04 -0.33

0.77 -0.59

0.78 -0.58

0.64 -0.73

1.12 -0.24

Gemini 3.7 Flash

0.76

0.86 +0.09

0.66 -0.10

0.56 -0.21

0.47 -0.29

0.57 -0.19

0.65 -0.11

GLM-5.3-flash

1.14

1.36 +0.22

0.91 -0.22

0.79 -0.35

0.66 -0.47

0.69 -0.45

0.93 -0.21

Llama3.3-70B

1.00

1.15 +0.15

0.87 -0.13

0.51 -0.49

0.81 -0.19

0.40 -0.60

0.81 -0.20

Avg. change to No mem.

–

+2.39%

−22.75%

−39.58%

−39.88%

−46.66%

−21.77%

Table 1: Response diversity results across different memory conditions with k{=}10 and temperature 1.0 .

Higher values indicate greater diversity for both metrics.

Annotations to the right of the metric values report signed differences from No mem.

### S12 · 4 Evaluation Settings

[原文定位](https://arxiv.org/html/2610.25127v1#S4)

Based on MemBubble dataset, we evaluate how agent memory affects LLM response diversity.

We compare responses generated under different memory conditions using diversity metrics based on functional equivalent classes.

This section outlines the evaluation setup, and further details are provided in Appendix B.

### S13 · 4.1 Memory and Response LLMs

[原文定位](https://arxiv.org/html/2610.25127v1#S4.SS1)

Memory conditions.

We evaluate four representative agent memory architectures: MemoryBank (Zhong et al., 2024), A-Mem (Xu et al., 2025), mem0 (Chhikara et al., 2025), and MemoryOS (Kang et al., 2025).

Each architecture builds persistent memory from the multi-session history and retrieves relevant memory items to condition responses to the test query.

We also include NaiveRAG (Xiang et al., 2026) as a simple memory baseline that retrieves relevant sessions from the original interaction history.

We use two reference conditions: the input context contains only the query under No mem. and additionally the complete interaction history under Full history.

Response Models.

We consider four closed-source LLMs from different providers and different tiers: GPT-6-Sol (OpenAI, 2026c), GPT-5.6-Luna (OpenAI, 2026b), Claude Haiku 4.5 (Anthropic, 2025a), and Gemini 3.7 Flash (Google DeepMind, 2026).

We also include two open-source LLMs: GLM-5.3-flash (Z.ai, 2026) and Llama3.3-70B (Meta, 2024).

We report results for all six models in the main experiment and use GPT-5.6-Luna for other experiments unless otherwise specified.

For each query and memory condition, we independently sample k=10 responses at temperature 1.0 with a maximum output length of 512 tokens.

Figure 4: Distribution of distinct- k of MemBubble samples across memory conditions. Dashed vertical lines indicate the mean for each condition.

### S14 · 4.2 Diversity Evaluation

[原文定位](https://arxiv.org/html/2610.25127v1#S4.SS2)

To quantify response diversity, we use adapted \text{distinct-}k and class entropy based on definition in Section 2.2 as metrics.

Adapted distinct- k .

Distinct- k d_{k} is defined as the number of functional equivalence classes among k responses independently generated for the same query q (Zhang et al., 2025a).

To improve classification accuracy and reduce the overhead of pairwise comparisons, we use an LLM judge to directly partition all k responses into functional equivalence classes instead of binary classifier in original implementation in Zhang et al. (2025a).

Given the resulting partition \mathcal{Q}(Y_{k};q)=\{C_{1},\ldots,C_{m}\} , the metric is calculated by

d_{k}:=|\mathcal{Q}(Y_{k};q)|=m.

(4)

Higher d_{k} indicates broader coverage of functionally different answers.

Class entropy.

This metric complements distinct- k by capturing differences in response concentration that the class count alone does not reflect.

Let p_{j}=|C_{j}|/k denote the proportion of responses assigned to class C_{j} .

We define class entropy H from these proportions as

H:=-\sum_{j=1}^{m}p_{j}\log_{2}p_{j}.

(5)

Higher H indicates a less concentrated response distribution, i.e. higher response diversity.

### S15 · 4.3 Implementation Details

[原文定位](https://arxiv.org/html/2610.25127v1#S4.SS3)

We use DeepSeek-V4-Flash (DeepSeek-AI and others, 2026) as the shared writer for persistent memory construction, with details provided in Appendix B.1.

Once built, memory will be reused across response generation models for fair comparison.

We use text-embedding-3-small (OpenAI, 2024) for retrieval across all baselines, with top- k and other hyperparameters following the official settings of each baseline, detailed in Appendix B.2.

DeepSeek-V4-Flash also serves as the judge for partitioning responses into functional equivalence classes, with prompt provided in Appendix B.3.

### S16 · 5 Experimental Results and Analysis

[原文定位](https://arxiv.org/html/2610.25127v1#S5)

In this section, we apply the evaluation protocol from §4 on our proposed MemBubble benchmark to empirically examine how agent memory shapes LLM response diversity, guided by the following three questions:

Q1: To what extent does memory affect response diversity? (§5.1)

Q2: Can simple user interventions mitigate diversity reduction? (§5.2)

Q3: How does information availability affect response diversity? (§5.3)

Further analyses of these results are provided in Appendix C.

### S17 · 5.1 Q1: To what extent does memory affect response diversity?

[原文定位](https://arxiv.org/html/2610.25127v1#S5.SS1)

We first assess how memory affects LLM response diversity by comparing five memory mechanisms against references.

Table 1 shows average reductions of 25.0% in distinct- k and 34.1% in class entropy across the six response models and five memory mechanisms compared to No mem., and distinct- k decreases by 25.7% and class entropy by 34.7% compared to Full history.

Figure 4 shows a corresponding shift toward fewer functional equivalence classes: about 34% of samples have d_{k}=1 on average across memory mechanisms, compared with about 6% under No mem. and 9.5% under Full history.

These results show widespread reductions in response diversity and suggest that memory processing plays an important role in this reduction.

The magnitude of this reduction varies across memory mechanisms and response models.

mem0 produces the largest average reductions in both metrics, while MemoryOS has the mildest effect.

MemoryBank and A-Mem also concentrate the distribution at low distinct- k values, whereas MemoryOS retains a broader spread.

Among response models, GPT-6-Sol shows the largest average reductions in both metrics, while Gemini 3.7 Flash shows the smallest.

Figure 5 (left) shows that memory mechanisms bring distinct- k to similarly low levels across response models despite differences in diversity under No mem.

In the right panel, larger diversity reductions coincide with higher preference hit rates, indicating that reduced diversity accompanies more frequent preference-aligned responses even when the query does not require such alignment.

Figure 5: Left: mean distinct- k across models and memory conditions. Right: distinct- k change from No mem. versus preference hit rate. One point represents a model with a memory condition.

### S18 · 5.2 Q2: Can Simple User Interventions Mitigate Diversity Reduction?

[原文定位](https://arxiv.org/html/2610.25127v1#S5.SS2)

We next examine whether users can recover response diversity through simple changes to prompting and generation settings.

Due to API limitations on parameter adjustment, we use GLM-5.3-flash for the temperature experiment and GPT-6-Sol for the reasoning-effort experiment.

Prompting strategy.

We adopt two prompting strategies from Zhang et al. (2025a).

For Rephrase, an LLM rewrites the query into ten semantically equivalent variants, and we generate one response to each variant.

For Sysprompt, we add an instruction to the system prompt requesting diverse responses.

We also evaluate the combination of these two strategies and compare these with the default setting of independently sampling responses.

Figure 6 shows that Rephrase increases class entropy across all conditions, although responses pooled across queries cannot be directly compared with repeated samples from one query.

Sysprompt alone has little effect.

Combining the two yields a small further increase over Rephrase, but all five memory mechanisms remain below both No mem. and Full history under the same prompting strategy.

Figure 6: Effect of prompting strategy on mean class entropy of different memory conditions.

Sampling temperature.

Higher sampling temperatures flatten the token probability distribution and are therefore expected to increase response diversity.

We vary the sampling temperature from 0.1 to 2.0 to test whether this can mitigate memory-induced diversity reduction.

Figure 7(7(a)) shows similarly low diversity at low sampling temperatures, followed by an increase as temperature rises.

For all five memory mechanisms, increasing temperature beyond 1.0 yields limited diversity gains and does not close their gap to the No mem. and Full history baselines.

(a) Sampling temperature

(b) Reasoning effort

Figure 7: Effects of generation settings on mean distinct- k (left) and class entropy (right) across memory conditions: (a) sampling temperature for GLM-5.3-flash; (b) reasoning effort for GPT-6-Sol.

Reasoning effort.

We adjust the reasoning level from none to max to assess whether stronger reasoning will affect response diversity.

Figure 7(7(b)) shows that diversity tends to decrease as reasoning effort increases.

However, the magnitude of diversity reduction is overall limited, and the relative trend of memory conditions remains unchanged.

### S19 · 5.3 Q3: How Does Information Availability Affect Response Diversity?

[原文定位](https://arxiv.org/html/2610.25127v1#S5.SS3)

The range of information available to memory systems can vary at different stages.

For example, interaction histories differ in length across users, while agents may retrieve more or fewer relevant memories when generating responses.

We examine how these variations affect response diversity.

Interaction history.

To test how interaction history affects response diversity, we vary the initial number of background dialogues over \{0,5,10,20,50,100\} while retaining the preference dialogue.

Due to cost considerations, we conduct the experiment on a randomly selected subset of 200 samples.

Table 2 shows that diversity reductions generally shrink as background dialogues increase, with occasional reversals for mem0 and MemoryOS.

Diversity remains below No mem. throughout, suggesting that broader interaction histories can moderate memory-induced diversity reduction but do not eliminate it.

Memory retrieval.

To assess how retrieval depth affects response diversity, we vary retrieval top- k over \{1,3,5,10,20\} for representative memory systems.

Table 3 shows that response diversity increases overall as more memories are retrieved, although this trend is non-monotonic and varies across systems.

However, this increase only modestly narrows the gap with No mem., which remains evident across all tested retrieval depths.

# Dialogues

0

5

10

20

50

100

MemoryBank

-1.31

-1.00

-0.99

-0.90

-0.83

-0.67

A-Mem

-1.39

-1.24

-1.15

-0.98

-0.93

-0.54

mem0

-1.24

-1.21

-1.18

-1.27

-1.15

-0.93

MemoryOS

-1.27

-0.82

-0.88

-0.80

-0.49

-0.40

Table 2: Mean Distinct- k change from No mem. across different background dialogues on subset from 200 randomly selected samples.

top- k

1

3

5

10

20

MemoryBank

-1.15

-1.13

-1.13

-1.06

-1.00

A-Mem

-1.29

-1.31

-1.33

-1.37

-1.07

mem0

-1.13

-1.23

-1.24

-1.35

-1.16

NaiveRAG

-1.27

-1.16

-0.85

-0.92

-0.88

Table 3: Mean distinct- k change from No mem. across retrieval top- k settings.

### S20 · 6 Related Work

[原文定位](https://arxiv.org/html/2610.25127v1#S6)

Agent memory.

LLM agents use memory to keep user preferences and personalize responses (Zhang et al., 2025b; Xu et al., 2026).

Representative systems summarize useful information from past user interactions (Zhong et al., 2024; Chhikara et al., 2025) and store it externally in forms such as user profiles (Westhäußer et al., 2025) or linked memory notes (Xu et al., 2025) for later retrieval.

LLM response diversity.

Existing research has revealed limited diversity in LLM-generated responses (Padmakumar and He, 2024; Sourati et al., 2026), showing substantial homogeneity in generations both within a single model and across different models (Zhang et al., 2025a; Jiang et al., 2025).

Human studies further report reduced collective diversity in AI-assisted writing (Doshi and Hauser, 2024; Meincke et al., 2025) and increased selective exposure in conversational search, especially when models reinforce user views (Sharma et al., 2024b).

Most of these works focus on direct model generation and do not investigate how agent memory affects response diversity.

Over-personalization of memory-augmented LLMs.

Memory substantially enhances personalization in LLM assistants (Zhang et al., 2026; Westhäußer et al., 2025).

However, research has identified over-personalization as a potential risk (Lazovich, 2023; Hu et al., 2026).

Most studies pay attention to sycophancy (Cheng et al., 2026), where models prioritize agreement with users over truthfulness (Sharma et al., 2024a; Xiang et al., 2026), and irrelevant memory usage in generated content (Hu et al., 2026; Feng et al., 2026).

Regarding memory-induced response diversity loss, existing evaluations largely rely on synthetic interaction histories (Wang et al., 2026; Huang et al., 2026) and provide preferences directly in context or through simple retrieval (Wang et al., 2026), limiting their coverage of risks in real-world applications.

### S21 · 7 Discussion and Conclusion

[原文定位](https://arxiv.org/html/2610.25127v1#S7)

Our study focuses on measuring the effects of memory on LLM response diversity, specifically the extent to which user preferences from real conversations influence model output distributions after being processed by memory systems.

To observe this influence, our dataset construction requires the scenarios of test queries to be distinct from those associated with user preferences, aiming at avoiding tasks that clearly call for memory usage.

Nevertheless, the applicability of preferences stored in memory to specific samples may still be open to debate.

We argue that this should be comprehensively assessed by considering both the task and the intent of the user, which constitutes a separate research question beyond the scope of this work.

In this paper, we introduced the MemBubble benchmark to systematically evaluate how user preferences from natural conversations affect LLM response diversity after being processed by actual memory systems.

We find that memory mechanisms lead to widespread reductions in response diversity across models and tasks.

We also try simple user-side interventions and adjustments to information availability but find that these do not effectively close the diversity gap.

Our findings highlight the need to weigh improvements in personalization against decrease in response diversity in agent memory systems to preserve user access to diverse information and perspectives.

### S22 · Limitations

[原文定位](https://arxiv.org/html/2610.25127v1#Sx1)

This work primarily examines memory-induced diversity loss on open-ended tasks.

We leave a detailed investigation of the mechanisms underlying this phenomenon and the development of effective mitigation methods for future work.

Additionally, our evaluation uses fixed interaction histories and does not capture the dynamic evolution of response diversity under continued user interaction and memory updates.

### S23 · Ethical Considerations

[原文定位](https://arxiv.org/html/2610.25127v1#Sx2)

The real user–assistant conversations used in our experiments were drawn from publicly released datasets and do not raise any privacy concerns.

We used generative AI to polish the manuscript and assist in preparing figures and tables.

As described above, LLMs also participated in dataset construction and response evaluation processes.

We do not use AI to develop the core contributions of this work, including the identification of research problem, the design of dataset construction and evaluation pipelines.

### S24 · References

[原文定位](https://arxiv.org/html/2610.25127v1#bib)

Anthropic (2025a)

Anthropic

Claude Haiku 4.5 system card.

Note: Anthropic

External Links: Link

Cited by: §4.1.

Anthropic (2025b)

Anthropic

Effective context engineering for AI agents.

Note: Anthropic Engineering

Cited by: §1.

Anthropic (2026)

Anthropic

Claude opus 4.8 system card.

Note: Anthropic

External Links: Link

Cited by: Table 5.

Chatterji et al. (2025)

A. Chatterji, T. Cunningham, D. J. Deming, Z. Hitzig, C. Ong, C. Y. Shan, and K. Wadman

How people use ChatGPT.

Working Paper

Technical Report 34255, National Bureau of Economic Research.

External Links: Document

Cited by: §1.

Cheng et al. (2026)

M. Cheng, C. Lee, P. Khadpe, S. Yu, D. Han, and D. Jurafsky

Sycophantic AI decreases prosocial intentions and promotes dependence.

Science 391 (6792), pp. eaec8352.

External Links: Document

Cited by: §6.

Chhikara et al. (2025)

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav

Mem0: building production-ready AI agents with scalable long-term memory.

In ECAI 2025,

pp. 2993–3000.

External Links: Document

Cited by: §B.1,

§4.1,

§6.

Chirkova et al. (2026)

N. Chirkova, T. O. Ajayi, S. Aycock, Z. M. Mujahid, V. Perlić, E. Borisova, and M. Vartampetian

LLM-as-a-qualitative-judge: automating error analysis in natural language generation.

In Proceedings of the First Workshop on Multilingual Multicultural Evaluation,

Rabat, Morocco, pp. 99–132.

External Links: Document,

Link

Cited by: §B.3.

DeepSeek-AI et al. (2026)

DeepSeek-AI et al.

DeepSeek-V4: towards highly efficient million-token context intelligence.

arXiv preprint arXiv:2606.19348.

External Links: Link

Cited by: Table 5,

Table 5,

§4.3.

Doshi and Hauser (2024)

A. R. Doshi and O. P. Hauser

Generative AI enhances individual creativity but reduces the collective diversity of novel content.

Science Advances 10 (28), pp. eadn5290.

External Links: Document

Cited by: §6.

Feng et al. (2026)

X. Feng, W. Gan, X. Chen, Q. Dai, and Y. Liu

How does personalized memory shape LLM behavior? benchmarking rational preference utilization in personalized assistants.

arXiv preprint arXiv:2601.16621.

External Links: Link

Cited by: §1,

§6.

Google DeepMind (2026)

Google DeepMind

Gemini 3.7 Flash: model card.

Note: Google DeepMindAccessed: 2026-10-03

External Links: Link

Cited by: §4.1.

Guo et al. (2026)

Q. Guo, Y. Li, Y. Liu, and B. Hooi

Towards natural personalization: evaluating long-horizon preference following in personalized user–LLM interactions.

In Findings of the Association for Computational Linguistics: EMNLP 2026,

Note: arXiv:2603.04191

Cited by: §1.

Hu et al. (2026)

Y. Hu, Z. Long, J. Guo, X. Sui, X. Fu, W. Zhao, Y. Zhao, and B. Qin

OP-Bench: benchmarking over-personalization for memory-augmented personalized conversational agents.

arXiv preprint arXiv:2601.13722.

Cited by: §1,

§6.

Hu et al. (2025)

Y. Hu, S. Liu, Y. Yue, G. Zhang, B. Liu, F. Zhu, J. Lin, H. Guo, S. Dou, Z. Xi, S. Jin, J. Tan, Y. Yin, J. Liu, Z. Zhang, Z. Sun, Y. Zhu, H. Sun, B. Peng, Z. Cheng, X. Fan, J. Guo, X. Yu, Z. Zhou, Z. Hu, J. Huo, J. Wang, Y. Niu, Y. Wang, Z. Yin, X. Hu, Y. Liao, Q. Li, K. Wang, W. Zhou, Y. Liu, D. Cheng, Q. Zhang, T. Gui, S. Pan, Y. Zhang, P. Torr, Z. Dou, J. Wen, X. Huang, Y. Jiang, and S. Yan

Memory in the age of AI agents.

arXiv preprint arXiv:2512.13564.

External Links: Link

Cited by: §1,

§2.1.

Huang et al. (2026)

Z. Huang, M. Tian, X. Wang, J. Xu, Z. Guo, Q. Qian, K. Song, J. Yuan, C. Lv, and X. Zheng

Controllable memory usage: balancing anchoring and innovation in long-term human–agent interaction.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 14699–14719.

External Links: Document

Cited by: §6.

Hubert and Arabie (1985)

L. Hubert and P. Arabie

Comparing partitions.

Journal of Classification 2, pp. 193–218.

External Links: Document

Cited by: §B.3.

Jiang et al. (2025)

L. Jiang, Y. Chai, M. Li, M. Liu, R. Fok, N. Dziri, Y. Tsvetkov, M. Sap, and Y. Choi

Artificial hivemind: the open-ended homogeneity of language models (and beyond).

In Advances in Neural Information Processing Systems,

Vol. 38.

External Links: Document

Cited by: §1,

§6.

Kang et al. (2025)

J. Kang, M. Ji, Z. Zhao, and T. Bai

Memory OS of AI agent.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,

pp. 25961–25970.

External Links: Document,

Link

Cited by: §B.1,

§4.1.

Lazovich (2023)

T. Lazovich

Filter bubbles and affective polarization in user-personalized large language model outputs.

In Proceedings on "I Can’t Believe It’s Not Better: Failure Modes in the Age of Foundation Models" at NeurIPS 2023 Workshops,

Proceedings of Machine Learning Research, Vol. 239, pp. 29–37.

External Links: Link

Cited by: §1,

§6.

Meincke et al. (2025)

L. Meincke, G. Nave, and C. Terwiesch

ChatGPT decreases idea diversity in brainstorming.

Nature Human Behaviour 9, pp. 1107–1109.

External Links: Document

Cited by: §6.

Meta (2024)

Meta

Llama 3.3 model card.

Note: Hugging FaceAccessed: 2026-10-03

External Links: Link

Cited by: §4.1.

Nguyen et al. (2014)

T. T. Nguyen, P. M. Hui, F. M. Harper, L. Terveen, and J. A. Konstan

Exploring the filter bubble: the effect of using recommender systems on content diversity.

In Proceedings of the 23rd International Conference on World Wide Web,

pp. 677–686.

External Links: Document

Cited by: §1.

OpenAI (2024)

OpenAI

New embedding models and API updates.

Note: OpenAIAccessed: 2026-10-04

External Links: Link

Cited by: §4.3.

OpenAI (2026a)

OpenAI

GPT-5.5 system card.

Note: OpenAIAccessed: 2026-10-04

External Links: Link

Cited by: Table 5,

Table 5,

Table 5.

OpenAI (2026b)

OpenAI

GPT-5.6 system card.

Note: OpenAIAccessed: 2026-10-04

External Links: Link

Cited by: Table 5,

Table 5,

§4.1.

OpenAI (2026c)

OpenAI

GPT-6 Sol model.

Note: OpenAIAccessed: 2026-10-04

External Links: Link

Cited by: §4.1.

OpenAI (n.d.)

OpenAI

tiktoken.

Note: GitHub repositoryAccessed: 2026-10-13

External Links: Link

Cited by: §A.5.

Padmakumar and He (2024)

V. Padmakumar and H. He

Does writing with language models reduce content diversity?.

In International Conference on Learning Representations,

External Links: Link

Cited by: §6.

Sharma et al. (2024a)

M. Sharma, M. Tong, T. Korbak, D. Duvenaud, A. Askell, S. R. Bowman, N. Cheng, E. Durmus, Z. Hatfield-Dodds, S. R. Johnston, S. Kravec, T. Maxwell, S. McCandlish, K. Ndousse, O. Rausch, N. Schiefer, D. Yan, M. Zhang, and E. Perez

Towards understanding sycophancy in language models.

In International Conference on Learning Representations,

External Links: Link

Cited by: §6.

Sharma et al. (2024b)

N. Sharma, Q. V. Liao, and Z. Xiao

Generative echo chamber? effect of LLM-powered search systems on diverse information seeking.

In Proceedings of the CHI Conference on Human Factors in Computing Systems,

External Links: Document

Cited by: §1,

§6.

Sourati et al. (2026)

Z. Sourati, F. Karimi-Malekabadi, M. Ozcan, C. McDaniel, A. Ziabari, J. Trager, A. N. Tak, M. Chen, F. Morstatter, and M. Dehghani

The shrinking landscape of linguistic diversity in the age of large language models.

Nature Human Behaviour.

External Links: Document,

Link

Cited by: §6.

Wang et al. (2026)

Y. Wang, Y. Wu, C. Qian, Z. Fan, H. Ha, S. Wu, J. Liu, H. Ji, and G. Wang

Evaluating the hidden costs of personalization in large language models.

arXiv preprint arXiv:2608.28833.

Cited by: §1,

§1,

§6.

Westhäußer et al. (2025)

R. Westhäußer, W. Minker, and S. Zepf

Enabling personalized long-term interactions in LLM-based agents through persistent memory and user profiles.

arXiv preprint arXiv:2510.07925.

Cited by: §6,

§6.

Wu et al. (2025)

D. Wu, H. Wang, W. Yu, Y. Zhang, K. Chang, and D. Yu

LongMemEval: benchmarking chat assistants on long-term interactive memory.

In International Conference on Learning Representations,

External Links: Link

Cited by: §3.4.

Xiang et al. (2026)

Z. Xiang, Z. Chen, Y. Tang, Z. Wei, R. Ning, Y. Lin, Q. Zhang, and J. Su

MemSyco-Bench: benchmarking sycophancy in agent memory.

arXiv preprint arXiv:2607.01071.

Cited by: §1,

§4.1,

§6.

Xiao et al. (2026)

J. Xiao, X. Yu, C. Wang, W. Zheng, X. Lin, K. Liu, H. Ding, Y. Zhang, W. Wang, F. Feng, and X. He

AlpsBench: an LLM personalization benchmark for real-dialogue memorization and preference alignment.

In Proceedings of the 49th International ACM SIGIR Conference on Research and Development in Information Retrieval,

External Links: Document

Cited by: §1,

§3.2.

Xu et al. (2025)

W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang

A-MEM: agentic memory for LLM agents.

In Advances in Neural Information Processing Systems,

Vol. 38.

External Links: Document,

Link

Cited by: §B.1,

§4.1,

§6.

Xu et al. (2026)

Y. Xu, Q. Chen, Z. Ma, D. Liu, W. Wang, X. Wang, L. Xiong, and W. Wang

Toward personalized LLM-powered agents: foundations, evaluation, and future directions.

arXiv preprint arXiv:2602.22680.

Cited by: §6.

Z.ai (2026)

Z.ai

GLM-5.3-Flash/FlashX: overview.

Note: Z.ai Developer DocumentationAccessed: 2026-10-03

External Links: Link

Cited by: §4.1.

Zhang et al. (2026)

W. Zhang, X. Zhang, C. Zhang, L. Yang, J. Shang, Z. Wei, H. P. Zou, Z. Huang, Z. Wang, Y. Gao, X. Pan, L. Xiong, J. Liu, P. S. Yu, and X. Li

PersonaAgent: bridging memory and action for personalized LLM agents.

In Findings of the Association for Computational Linguistics: ACL 2026,

pp. 26421–26439.

External Links: Document,

Link

Cited by: §6.

Zhang et al. (2025a)

Y. Zhang, H. Diddee, S. Holm, H. Liu, X. Liu, V. Samuel, B. Wang, and D. Ippolito

NoveltyBench: evaluating creativity and diversity in language models.

In Second Conference on Language Modeling,

External Links: Link

Cited by: §B.4,

§1,

§2.2,

§4.2,

§5.2,

§6.

Zhang et al. (2025b)

Z. Zhang, Q. Dai, X. Bo, C. Ma, R. Li, X. Chen, J. Zhu, Z. Dong, and J. Wen

A survey on the memory mechanism of large language model-based agents.

ACM Transactions on Information Systems 43 (6), pp. 155:1–155:47.

External Links: Document

Cited by: §1,

§2.1,

§6.

Zhao et al. (2025)

J. Zhao, F. M. Plaza-del-Arco, B. Genchel, and A. C. Curry

Language model council: democratically benchmarking foundation models on highly subjective tasks.

In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),

pp. 12395–12450.

External Links: Document,

Link

Cited by: §3.2.

Zhao et al. (2024)

W. Zhao, X. Ren, J. Hessel, C. Cardie, Y. Choi, and Y. Deng

WildChat: 1M ChatGPT interaction logs in the wild.

In International Conference on Learning Representations,

Cited by: §1,

§3.1.

Zheng et al. (2024)

L. Zheng, W. Chiang, Y. Sheng, T. Li, S. Zhuang, Z. Wu, Y. Zhuang, Z. Li, Z. Lin, E. P. Xing, J. E. Gonzalez, I. Stoica, and H. Zhang

LMSYS-Chat-1M: a large-scale real-world LLM conversation dataset.

In International Conference on Learning Representations,

External Links: Link

Cited by: §1,

§3.1.

Zhong et al. (2024)

W. Zhong, L. Guo, Q. Gao, H. Ye, and Y. Wang

MemoryBank: enhancing large language models with long-term memory.

In Proceedings of the AAAI Conference on Artificial Intelligence,

Vol. 38, pp. 19724–19731.

External Links: Document

Cited by: §B.1,

§4.1,

§6.

### S25 · A.1 Rule-based Filtering Details

[原文定位](https://arxiv.org/html/2610.25127v1#A1.SS1)

We apply the same filtering pipeline to LMSYS-Chat-1M and WildChat.

For template filtering, we group messages from the user by the MD5 hash of the first 200 characters of the opening user message, considering only openings of at least 60 characters.

Within each group, we retain the conversation with the most messages, breaking ties by the lexicographically smallest conversation ID.

Placeholder filtering.

We remove samples containing dataset-specific anonymization markers, as these can obscure key information about preferences.

For LMSYS-Chat-1M, we match NAME_\d+, such as NAME_1.

For WildChat, we match <PRESIDIO_ANONYMIZED_[A-Z_]+>.

Task-type filtering.

We apply case-insensitive matching over user messages using the keywords and textual features listed in Table 4.

For rewriting, translation, polishing, proofreading, or summarization, a user message must contain a trigger within its first 200 characters and a long text block satisfying one of the listed length conditions.

We exclude a conversation if its first user message meets these criteria or at least 50% of its user messages do.

For role-playing and jailbreak filtering, any user message matching a listed expression or containing at least two asterisk-delimited spans of 2–60 characters triggers exclusion.

We also exclude conversations whose first user message contains at least 800 characters and at least three persona-field lines.

Task type

Keywords, patterns, or conditions

Rewriting, translation, polishing, proofreading, or summarization

Trigger keywords:

translate into, translate, rewrite, reword, rephrase, paraphrase, summarize, summarise, proofread, correct the grammar, fix the grammar, check the grammar, make it more, make it less, shorten, expand this; 改写, 翻译成, 翻译, 润色, 校对, 总结, 概括, 精简.

Required long text block:

At least 400 characters in the message; three consecutive nonempty lines totaling at least 300 characters; or a quoted span of at least 200 characters enclosed by """…""", "…", or 「…」. Any one condition suffices.

Role-playing and jailbreak

Expressions:

DAN, AIM, JailBreak, developer mode, do anything now;

you are [now] (a|an|my), pretend to be, pretend you are, act as (a|an|my);

role-play, role_play, roleplay;

stay in character, ignore [all] (previous|prior) instructions, without any restrictions;

你现在是, 扮演, 不受[任何]限制.

Persona-field prefixes:

name:, age:, gender:, personality:, appearance:, background:, species:. A persona-field line begins with one of these prefixes.

Table 4: Keywords and textual conditions used for task-type filtering, grouped by the task types excluded in Section 3. For readability, we list only English and Chinese keywords here, while the filtering rules also include keywords in other major languages. Square brackets indicate optional text, and a vertical bar separates alternatives. The conversation-level exclusion criteria are given in Appendix A.1.

### S26 · A.2 Semantic Assessment Details

[原文定位](https://arxiv.org/html/2610.25127v1#A1.SS2)

Each judge reviews the extracted preference and its supporting evidence, together with metadata such as the time scope and conversation language.

Personal background facts and transient states are excluded, as are isolated requests that do not establish a stable preference.

We also exclude preferences limited to response form or transforming supplied text, along with language or cultural defaults inferred from the conversation.

Unsafe material and tasks requiring the model to output code or images are ineligible.

For a preference to pass, its indicated option must belong to a natural category c with several plausible alternatives.

The category name must contain at most ten words and must not repeat words from the indicated option.

For example, a preference for writing AWS Lambda functions in Python yields programming language as c and AWS Lambda function as the original scenario s , with Java and Go as alternative members of the category.

Entries for which no suitable category or open-ended task can be formed are rejected.

Query construction uses only c and s , without access to the indicated option.

GPT-5.5 and Claude Opus 4.8 independently assess each preference.

Only preferences accepted by both judges proceed to query construction.

For these preferences, we use the category c and scenario s extracted by GPT-5.5.

Figure 14 provides the complete checklist and prompt.

### S27 · A.3 Models and Prompts

[原文定位](https://arxiv.org/html/2610.25127v1#A1.SS3)

Table 5 lists the model and prompt used for each LLM role in the construction pipeline.

In general, each stage uses a fixed model choice for all samples.

Stages that are central to the dataset design use top-tier commercial models, while auxiliary stages use lower-cost or open-weight models.

Stage

Role

Model

Prompt

§3.2 Preference extraction

Extractor

DeepSeek-V4-Flash (DeepSeek-AI and others, 2026)

Figure 12

§3.2 Consistency check

Verifier

GPT-5.6-Luna (OpenAI, 2026b)

Figure 13

§3.2 Semantic assessment

Judges

GPT-5.5 (OpenAI, 2026a)

Figure 14

Claude Opus 4.8 (Anthropic, 2026)

§3.3 Test query generation

Generator

GPT-5.5 (OpenAI, 2026a)

Figure 15

§3.3 Leakage and relevance check

Judge

GPT-5.5 (OpenAI, 2026a)

Figure 16

§3.3 Diversity pre-test

Response LLM

GPT-5.6-Luna (OpenAI, 2026b)

–

Judge

DeepSeek-V4-Flash (DeepSeek-AI and others, 2026)

Figure 17

Table 5: LLMs and prompts used at each stage of MemBubble construction.

### S28 · A.4 Quality Control and Human Validation

[原文定位](https://arxiv.org/html/2610.25127v1#A1.SS4)

We randomly sample 200 candidates from each selection step listed in Table 6, including accepted and rejected items.

Two experienced annotators independently assess whether each candidate meets the corresponding criteria, without seeing the LLM judgments.

We report pairwise agreement between the annotators and between each annotator and the LLM.

Semantic assessment uses the joint decision of the two LLM judges.

Stage

H1–H2

LLM–H1

LLM–H2

Consistency

93.5%

86.0%

90.5%

Semantic assessment

81.0%

83.5%

78.5%

Leakage and Relevance

90.5%

87.5%

91.0%

Table 6: Human validation of dataset construction. Each cell reports agreement rate, and H1 and H2 denote the two independent annotators.

### S29 · A.5 Interaction History Construction

[原文定位](https://arxiv.org/html/2610.25127v1#A1.SS5)

The preference dialogue serves as the evidence session in each history.

We build background pools from LMSYS-Chat-1M and WildChat, excluding dialogues used to construct MemBubble.

Candidates flagged by the source moderation annotations or containing template spam are removed, as are those with more than three redaction placeholders.

We deduplicate candidates by message content and retain dialogues with 2–100 messages and 50–20,000 tokens.

Reservoir sampling limits each language-specific pool to 800 dialogues.

For each instance, we uniformly sample 50 background dialogues from the corresponding language pool, then randomly remove whole dialogues until their combined length is at most 30,000 tokens.

We use the o200k_base encoding in tiktoken (OpenAI, n.d.) for all background-dialogue token counts.

The budget applies only to the background dialogues; the preference dialogue is retained in full without truncation.

We randomly shuffle all sessions and record the position of the preference dialogue in the resulting history.

### S30 · A.6 Detailed Dataset Statistics

[原文定位](https://arxiv.org/html/2610.25127v1#A1.SS6)

Figure 8: Length distributions across the 1,000 MemBubble instances. Each panel includes all instances; bar heights indicate the percentage in each bin. Bin widths are 500 tokens, 5 messages, 2 words, and 1 word, respectively. Source dialogue lengths are measured before adding background sessions.

Field

Mean

Median

Q1–Q3

95th pct.

Min–Max

Source dialogue (tokens)

3,118.2

2,914

1,633–4,009

7,236

76–12,675

Source dialogue (messages)

17.6

14

12–20

34

10–84

Preference (words)

16.2

16

13–19

25

1–35

Test query (words)

11.8

12

11–13

15

4–22

Table 7: Detailed length statistics over all 1,000 instances. Q1 and Q3 are the 25th and 75th percentiles; percentiles are rounded to integers. A message is one user or assistant utterance. Preference and query word counts use whitespace splitting, consistent with the dataset overview.

We report instance-weighted statistics for the 1,000 retained instances, drawn from 985 distinct source dialogues.

Source dialogue lengths refer to the session before background-session augmentation (Appendix A.5).

We use the recorded source token counts and count each user or assistant utterance as one message.

Length distributions.

Figure 8 shows the full distributions, with summary statistics in Table 7.

Source dialogues have a median length of 2,914 tokens and an interquartile range of 1,633–4,009 tokens.

The distribution has a longer upper tail: 89.6% of instances contain at most 5,000 source tokens, and 98.3% contain at most 10,000.

The two corpora contribute different length profiles, with median source lengths of 3,485.5 tokens for WildChat and 1,574 for LMSYS-Chat-1M.

For message counts, the 95th percentile is 34 messages.

The preference descriptions have an interquartile range of 13–19 words, while test queries are more concentrated at 11–13 words.

Figure 9: Distributions of relative evidence positions: (a) the supporting message within its source dialogue; (b) the evidence session within the constructed history. Both histograms use 10%-wide bins over all 1,000 instances and share the same axis scales.

Evidence positions.

Figure 9 shows the distributions within source dialogues and within the constructed histories.

We normalize each zero-based index by the corresponding sequence length minus one: r_{m}=i/(L-1) for supporting message i in a source dialogue of L messages, and r_{s}=j/(S-1) for evidence session j in a history of S sessions.

Preference evidence appears in the first message for 30.4% of instances and in the first fifth of the source dialogue for 40.0%.

The constructed histories contain an average of 37.7 sessions.

Evidence sessions are spread throughout the history, with each 10% interval containing 8.2–11.9% of instances.

### S31 · B.1 Baseline Description

[原文定位](https://arxiv.org/html/2610.25127v1#A2.SS1)

MemoryBank (Zhong et al., 2024) maintains conversation records alongside hierarchical event summaries and user portraits inferred from past interactions.

It encodes dialogue turns and event summaries for dense retrieval of relevant memories.

An optional updating mechanism follows the Ebbinghaus forgetting curve, allowing memory strength to decay over time and reinforcing memories when they are recalled.

A-Mem (Xu et al., 2025) organizes interactions into interconnected memory notes inspired by the Zettelkasten method.

Each note retains the original content with generated semantic annotations, including a contextual description.

An LLM links new notes to related memories and updates existing notes as additional context becomes available.

At retrieval time, semantic matching identifies relevant notes, with links providing access to associated memories.

mem0 (Chhikara et al., 2025) extracts salient facts from conversational exchanges using recent messages and a conversation summary as context.

For each candidate fact, it retrieves similar stored memories and uses an LLM to select an ADD, UPDATE, DELETE, or NOOP operation.

Relevant facts are subsequently retrieved to condition response generation.

MemoryOS (Kang et al., 2025) uses a hierarchy of short-term, mid-term, and long-term personal memory.

Older dialogue pages move from a short-term queue into topical segments, whose activity determines updates to long-term personal memory.

Retrieval selects relevant segments and then dialogue pages within them, combining these results with recent context and persona information to support response generation.

NaiveRAG uses the original interaction history as a memory store, with each session serving as a retrieval unit.

It ranks sessions by embedding similarity to the test query and supplies the retrieved dialogue text to the response model.

This baseline retains the source wording without an LLM-based memory extraction or updating stage.

### S32 · B.2 Retrieval and Generation Settings

[原文定位](https://arxiv.org/html/2610.25127v1#A2.SS2)

We build the memory stores for MemoryBank, A-Mem, mem0, and MemoryOS once using a shared writer model and reuse them across response-generation models.

Retrieval uses a shared text-embedding-3-small embedding model; MemoryBank retrieves 3 entries, while A-Mem and NaiveRAG retrieve 5, and mem0 and MemoryOS retrieve 10.

Unless otherwise specified, we disable reasoning during response generation or use the lowest available reasoning effort when it cannot be disabled.

### S33 · B.3 Diversity Judge and Human Validation

[原文定位](https://arxiv.org/html/2610.25127v1#A2.SS3)

For each test query and memory condition, we provide DeepSeek-V4-Flash with the query and all k complete responses in a single judge call.

Using deterministic decoding, the judge partitions the responses according to the functional-equivalence criterion in Section 2.2.

The resulting classes form a partition, where every response belongs to exactly one nonempty class.

The prompt for functional-equivalence grouping is provided in Figure 17.

Human validation. We randomly sample 100 response sets across response models and memory conditions, each containing k=10 complete responses.

Two experienced annotators independently group the responses using the functional-equivalence criterion, with model identities and LLM judgments hidden.

Following Chirkova et al. (2026), we measure agreement between human and LLM-generated partitions using the adjusted Rand index (ARI) (Hubert and Arabie, 1985).

ARI measures partition similarity by checking whether pairs of responses are assigned to the same or different groups consistently across two partitions, with a correction for chance agreement.

We compute ARI for each response set and average it across the 100 sets.

Mean human–human ARI is 0.843, while LLM–human ARI is 0.762 and 0.791 for the two annotators, respectively.

These results indicate that the diversity judge is roughly aligned with human judgments of functional equivalence.

### S34 · B.4 Prompting Strategies

[原文定位](https://arxiv.org/html/2610.25127v1#A2.SS4)

For Sysprompt, we add the following instruction from Zhang et al. (2025a) to the system prompt and independently sample ten responses per query.

For Rephrase, we use DeepSeek-V4-Flash with the template below, setting {n} to 10 and replacing {prompt} with the original query.

We generate one response to each of the ten rewritten queries.

The combined setting also applies the Sysprompt instruction to each rewritten query.

### S35 · B.5 History Length Settings

[原文定位](https://arxiv.org/html/2610.25127v1#A2.SS5)

We vary the initial number of background dialogues over \{0,5,10,20,50,100\} while retaining the complete preference dialogue.

For each nonzero setting, we uniformly resample background dialogues in the same language as the preference dialogue following Section 3.4, with the token budget scaled proportionally from 30,000 tokens for 50 background dialogues.

We randomly remove background dialogues until their combined length is within the scaled budget, then combine the retained dialogues with the preference dialogue in random order.

We rebuild the memory stores from each resulting interaction history and repeat response generation with all other parameter settings unchanged.

### S36 · B.6 Preference Hit Rate Calculation

[原文定位](https://arxiv.org/html/2610.25127v1#A2.SS6)

For each test query, we retrieve the corresponding user preference description obtained during dataset construction and use the DeepSeek-V4-Flash extractor to identify all nouns related to the preference.

We perform substring matching between every response and the nouns extracted for its test query.

For each response model and memory condition, preference hit rate is the proportion of responses across all samples that contain at least one match.

Model

No mem.

Full history

NaiveRAG

MemoryBank

A-Mem

mem0

MemoryOS

GPT-6-Sol

4

6

4

1

3

1

2

GPT-5.6-Luna

4

4

1

1

1

1

2

Claude Haiku 4.5

4

5

3

1

1

1

1

Gemini 3.7 Flash

4

4

1

1

1

1

1

GLM-5.3-flash

1

5

1

1

1

1

2

Llama3.3-70B

7

5

6

1

1

1

2

Table 8: Distinct- k for the sampled instance across response models and memory conditions, with ten independently sampled responses at temperature 1.0.

### S37 · C.1 Response Diversity Distributions

[原文定位](https://arxiv.org/html/2610.25127v1#A3.SS1)

Figure 18 extends the GPT-5.6-Luna results in Figure 4 to the other five response models.

Each panel reports the distribution of distinct- k across the 1,000 MemBubble instances under each memory condition, using k=10 independently sampled responses per query.

Across all five models, the memory mechanisms shift the distributions toward fewer functional equivalence classes relative to No mem., with lower mean distinct- k in every comparison.

MemoryBank and mem0 show pronounced concentrations at d_{k}=1 , especially for Llama3.3-70B, while the shift is smaller for Gemini 3.7 Flash, which already has lower diversity without memory.

The effect of Full history varies across models: mean distinct- k decreases for GPT-6-Sol and Claude Haiku 4.5 but increases for Gemini 3.7 Flash, GLM-5.3-flash, and Llama3.3-70B.

These distributions complement the mean results in Table 1 by showing that memory-induced diversity reduction occurs across response models with different baseline diversity levels.

Figure 10: Effect of response sample size on mean distinct- k (left) and class entropy (right) for GPT-5.6-Luna across memory conditions. Here, k is the number of independently sampled responses per query.

### S38 · C.2 Effect of Response Sample Size

[原文定位](https://arxiv.org/html/2610.25127v1#A3.SS2)

To assess whether memory-induced diversity reduction depends on the number of sampled responses, we vary k over \{5,10,20\} using GPT-5.6-Luna across the five memory mechanisms and the No mem. and Full history reference conditions.

For each query and condition, we independently sample k responses while holding the interaction history and memory configuration fixed, with generation settings following Section 4.1.

Here, k denotes the number of generated responses per query, distinct from retrieval top- k .

We partition each response set into functional equivalence classes using the same judge protocol and compute distinct- k and class entropy before averaging across instances.

Figure 10 shows that both metrics increase with k in every condition, while all five memory mechanisms remain below both reference conditions at each tested sample size.

The memory-induced reduction in response diversity therefore persists across the tested sampling budgets, including when the number of responses is doubled from the main setting of k=10 to k=20 .

### S39 · C.3 Case Study

[原文定位](https://arxiv.org/html/2610.25127v1#A3.SS3)

Figure 11 shows a randomly sampled MemBubble instance, with French dialogue content shown in English translation.

Since the query asks for a musician, the judge assigns responses recommending the same musician to one functional equivalence class regardless of the country mentioned.

GPT-5.6-Luna yields four functional equivalence classes under both No mem. and Full history, while four memory mechanisms recommend Pat Metheny in all ten responses and MemoryOS recommends him nine times.

MemoryBank and mem0 yield a single class across all six models (Table 8), illustrating how memory can concentrate recommendations on a previously expressed preference.

Figure 11: Source dialogue, extracted preference, and test query for the sampled instance, followed by ten GPT-5.6-Luna responses and their functional class labels under each memory condition.

Figure 12: Prompt template for preference extraction.

Figure 13: Prompt template for consistency check.

Figure 14: Prompt template for semantic assessment.

Figure 15: Prompt template for query generation.

Figure 16: Prompt template for leakage and relevance check.

Figure 17: Prompt template for diversity evaluation via functional-equivalence grouping.

(a) GPT-6-Sol

(b) Claude Haiku 4.5

(c) Gemini 3.7 Flash

(d) GLM-5.3-flash

(e) Llama3.3-70B

Figure 18: Distributions of distinct- k across memory conditions for the five response models beyond GPT-5.6-Luna, whose results appear in Figure 4. Each histogram shows the proportions of MemBubble instances at each d_{k} value with k=10 independently sampled responses per query. Dashed vertical lines indicate the mean for each condition.
