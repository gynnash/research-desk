---
schema_version: 1
kind: original_snapshot
title: Long-Term Agent Memory through Complementary Curation and Consolidation
source_id: paper-b694fcca-ea98-4e95-8a09-de6a6b30838c
source: arXiv
authors:
- Gupta, Abhishek
- Han, Dongge
- Diaz, Daniel Madrigal
- Chen, Wei-Ning
- Das, Mayukh
- Rühle, Victor
- Rajmohan, Saravan
published_at: '2026-10-29'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2610.39790v1
captured_at: '2026-12-07T09:40:27.674486+00:00'
content_sha256: be8ef1d91a50b526e01998babbf2c743488d8ed8903539a037e9762645afd689
coverage: full_text
research_coverage: full_text
---

# Long-Term Agent Memory through Complementary Curation and Consolidation

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2610.39790v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2610.39790v1)；响应 SHA-256：`94aeed397f25516ed8864719c8ac13309937fd845248579da6540221e96b392e`；抓取时间：2026-12-07T09:39:48.213920+00:00。
- [text/html](https://arxiv.org/html/2610.39790v1)；响应 SHA-256：`1b4325dceef14f64f65fcfe840a0544580bd9fbebc6fba520695351960fba3d9`；抓取时间：2026-12-07T09:39:51.317778+00:00。

## 抽取正文

### S1 · Long-Term Agent Memory through Complementary Curation and Consolidation

[原文定位](https://arxiv.org/html/2610.39790v1)

Abhishek Gupta Dongge Han Daniel Madrigal Diaz Wei-Ning Chen

Affiliation: Mayukh Das Victor Rühle Saravan Rajmohan

Affiliation: Microsoft

### S2 · Abstract

[原文定位](https://arxiv.org/html/2610.39790v1#abstract1)

Long-horizon dialogue agents require effective memory systems to recall facts, events, and relationships

from interaction histories. In this work, we propose a hybrid-memory architecture comprising episodic memories and structured relational memories and a consolidation mechanism which improves efficiency.

We conduct an empirical study across two benchmarks:

LoCoMo and LongMemEval-S.

Our experiments demonstrate that the two memory types are consistently

complementary, combining both outperforms state-of-the-art memory frameworks and achieves 90.2% accuracy on LoCoMo and 85.5% on LongMemEval-S.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2610.39790v1#S1)

Recent advances in large language models (LLMs) have enabled agentic capability of sustaining multi-turn interactions Wang et al. (2024); Hu et al. (2025). However, their ability to recall, integrate, and reason over long interaction histories remains fundamentally limited.

These limitations have motivated the development of long-term memory systems that explicitly store and retrieve learning from past interactions Zhang et al. (2025). By enabling selective access to historical experience, these mechanisms mitigate the need for massive context windows, fostering more coherent and efficient agent behavior.

Prior work on agentic memories can be primarily categorized into two types. Parametric memory Wei et al. (2025); Wang et al. (2025); Li et al. (2025) embeds knowledge directly into model parameters through training, enabling low-latency inference; however, encoding is computationally expensive, frequent updates are infeasible, and unconstrained modifications may induce hallucination. In contrast, non-parametric memory Chhikara et al. (2025); Rasmussen et al. (2025); Nan et al. (2025) leverages external memory systems that store and retrieve information on demand, offering scalability and adaptability without training, though at the expense of additional retrieval latency.

In this work, we focus on the latter approach, and propose a hybrid memory system of episodic memory which stores distinct events from the interactions, preserving the temporal ordering and contextual richness, and

structured relational memory which extracts entity specific tuples from dialogues, making implicit connections between people, places, and facts explicit and enabling relational inference across sessions.

These two representations reflect fundamentally different assumptions about

what makes memory useful: episodic memory preserves narrative context

and sequence, while structured relational memory prioritizes compact,

queryable relational structure.

Furthermore, we introduce an offline memory consolidation mechanism that selectively merges related or redundant memories and removes conflicting or outdated entries, enabling scalable and efficient long-term memory management.

We evaluate our system on two long-horizon dialogue benchmarks,

LoCoMo Maharana et al. (2024) and

LongMemEval-S Wu et al. (2025).

Our empirical results demonstrate that episodic and structured relational memory together deliver strong empirical performance, with our hybrid system outperforming state-of-the-art baseline methods on both benchmarks. Our memory consolidation method further shows effective compression of the memory store by 16.34% without much loss in performance. Moreover, on the LoCoMo benchmark, the consolidated system improves accuracy on both single-hop and multi-hop QA tasks.

Figure 1: Architecture Overview. Stage 1 (Memory Curation): The Episodic Memory Manager stores timestamped summaries, while the Relational Memory Manager extracts structured knowledge triplets with conversational context. Stage 2 (Consolidation): Memory entries are clustered based on semantic similarity, with memories merged or deleted to maintain efficiency. Stage 3 (Memory Retrieval and QA): Given a user query, relevant memories are retrieved from both episodic and relational stores to generate contextually grounded responses.

### S4 · 2 Related Work

[原文定位](https://arxiv.org/html/2610.39790v1#S2)

Recent work on long-term memory includes virtual context management: MemoryOS Kang et al. (2025), MemGPT Packer et al. (2023), and ReadAgent Lee et al. (2024) page information between a context window and external storage to handle inputs that exceed the model’s attention span. A second line of work extracts and maintains salient content across sessions: Mem0 Chhikara et al. (2025) applies per-turn CRUD operations over extracted facts, A-Mem Xu et al. (2026) organizes memories as evolving Zettelkasten notes with adaptive linking, and H-Mem Sun and Zeng (2025) adds hierarchical indexing for scalable routing. Zep Rasmussen et al. (2025) builds a temporal graph to support structured multi-hop traversal, while Nemori Nan et al. (2025) forms coherent episodes through adaptive distillation.

Our work differs in two ways. First, we combine episodic memory with a lightweight relational tuple store retrieved by semantic similarity and grounded with timestamps and source context, leveraging complementary narrative and entity-relation memories. Second, our offline consolidation phase merges redundant memories, improving efficiency without much loss in accuracy. A detailed comparison is provided in Appendix E.

### S5 · 3 Method

[原文定位](https://arxiv.org/html/2610.39790v1#S3)

Hybrid memory operates in three phases: an offline curation phase that

processes each conversation session, an offline consolidation phase, and a final retrieval-and-generation phase that responds to user queries.

Figure 1 presents an overview of our proposed memory system.

### S6 · 3.1 Memory Curation

[原文定位](https://arxiv.org/html/2610.39790v1#S3.SS1)

Both memory stores are populated at session granularity: after each

conversation session concludes, we run curation over its transcript.

### S7 · Episodic Memory.

[原文定位](https://arxiv.org/html/2610.39790v1#S3.SS1.SSS0.Px1)

For each session, we create holistic episodic memories using an LLM. As shown in Figure 1, each entry contains three fields:

a short title identifying the episode, a one-sentence summary distilling its key point, and a details paragraph preserving the narrative context, including the event and any relevant background. Each episodic record is additionally annotated with the session timestamp. The prompt for episodic memory curation is shown in Appendix A.

### S8 · Structured Relational Memory.

[原文定位](https://arxiv.org/html/2610.39790v1#S3.SS1.SSS0.Px2)

We observe that conversations naturally express persistent facts about entities and their relationships, including who someone is, what they do, who they are connected to. These relationships are better represented as structured relational tuples. To this end, we prompt an LLM to extract entity-relation tuples from the dialogues.

Each tuple is stored as (e,\,r,\,o,\,t,\,c) . As shown in Figure 1,

e is the entity, r the relation label, o the object,

t the timestamp, and c the source context which captures the richer context from which the tuple was extracted. The contextual description c provides provenance: it records not just

what the tuple asserts but in what context it was mentioned,

which is important for preserving nuance that structured extraction

inevitably loses, such as the speaker’s intent, the circumstances under which a fact was stated, and additional details. The timestamp t additionally grounds each triplet temporally, addressing a common failure mode of relation-based memory where relational facts are stored without any record of when they were true.

The prompt for relational memory curation is shown in Appendix B.

Model

Method

Single-Hop

Multi-Hop

Open Domain

Temporal

Overall

F1

BLEU

LLM Score

F1

BLEU

LLM Score

F1

BLEU

LLM Score

F1

BLEU

LLM Score

F1

BLEU

LLM Score

gpt-4o-mini

FullContext

0.294

0.220

0.804

0.247

0.168

0.532

0.192

0.146

0.604

0.386

0.269

0.903

0.328

0.232

0.790

LangMem

0.388

0.331

0.614

0.335

0.239

0.524

0.294

0.235

0.476

0.319

0.262

0.249

0.358

0.294

0.513

Mem0

0.444

0.377

0.681

0.343

0.252

0.603

0.271

0.194

0.406

0.444

0.376

0.504

0.415

0.342

0.613

RAG

0.222

0.186

0.320

0.186

0.117

0.313

0.190

0.135

0.326

0.195

0.157

0.237

0.208

0.164

0.302

Zep

0.397

0.337

0.632

0.275

0.193

0.505

0.229

0.157

0.396

0.448

0.381

0.589

0.375

0.309

0.585

Nemori

0.544

0.432

0.821

0.365

0.256

0.653

0.208

0.151

0.448

0.567

0.466

0.710

0.495

0.385

0.744

Ours

0.297

0.223

0.765

0.410

0.296

0.813

0.201

0.164

0.645

0.410

0.296

0.888

0.377

0.274

0.835

​ + CONSOLIDATION

0.304

0.271

0.797

0.428

0.316

0.764

0.182

0.143

0.625

0.391

0.281

0.875

0.370

0.230

0.823

gpt-4.1-mini

FullContext

0.325

0.246

0.893

0.334

0.217

0.878

0.267

0.225

0.781

0.407

0.290

0.948

0.368

0.263

0.913

LangMem

0.510

0.436

0.845

0.415

0.325

0.710

0.328

0.264

0.590

0.485

0.409

0.508

0.476

0.400

0.734

Mem0

0.486

0.420

0.714

0.401

0.303

0.682

0.237

0.177

0.479

0.392

0.332

0.569

0.435

0.365

0.663

RAG

0.258

0.220

0.359

0.201

0.128

0.317

0.179

0.139

0.288

0.223

0.191

0.274

0.235

0.192

0.329

Zep

0.455

0.400

0.669

0.305

0.204

0.537

0.242

0.193

0.438

0.239

0.200

0.602

0.369

0.309

0.616

Nemori

0.588

0.515

0.849

0.417

0.319

0.751

0.258

0.193

0.510

0.577

0.502

0.776

0.534

0.456

0.794

Ours

0.298

0.223

0.858

0.312

0.199

0.872

0.249

0.205

0.697

0.400

0.282

0.952

0.354

0.249

0.902

​ + CONSOLIDATION

0.298

0.223

0.861

0.309

0.208

0.878

0.248

0.203

0.666

0.391

0.275

0.934

0.348

0.246

0.892

Table 1: Performance on the LoCoMo dataset using LLM-as-a-judge, F1 and BLEU scores. Baselines LangMem, Mem0, RAG, Zep and Nemori were taken from Nan et al. (2025). Bold indicates the best among memory methods.

### S9 · 3.2 Memory Consolidation

[原文定位](https://arxiv.org/html/2610.39790v1#S3.SS2)

As interactions accumulate, the memory store grows monotonically, increasing storage costs, retrieval overhead, and introduction of noise. To address this, we introduce a periodic clustering-based consolidation mechanism that groups semantically similar memories using HDBSCAN Campello et al. (2013), enabling the merging of evolving concepts, resolution of conflicting information, and de-duplication of redundant entries across sessions. As shown in Figure 1, all memories in a cluster are fed to an LLM which then decides whether to merge or delete memories. Formally,

let \mathcal{M}=\{m_{1},m_{2},\dots,m_{N}\} denote the set of stored memory items accumulated from user interactions, where each memory m_{i} is represented by a semantic embedding \mathbf{e}_{i}\in\mathbb{R}^{d} and associated metadata (e.g., timestamp, type).

We perform unsupervised clustering over \mathcal{M} , yielding a set of clusters

\mathcal{C}=\{C_{1},C_{2},\dots,C_{K}\},\quad C_{k}\subseteq\mathcal{M},

(1)

where each cluster C_{k} groups semantically similar memories corresponding to an evolving concept. For each cluster C_{k} , we apply a consolidation operator \Phi(\cdot) that maps the cluster to a reduced memory set, \Phi(C_{k})\rightarrow\mathcal{M}_{k}^{\prime}, via the following operations.

•

MERGE: merging memories in C_{k} that are redundant or complementary into a single piece of consolidated memory, preserving salient information while reducing duplication:

\tilde{\mathcal{M}}_{k}=\operatorname{merge}(C_{k})

(2)

•

DELETE: removing a piece of memory m_{i}\in C_{k} that is outdated, conflicting, or superseded:

\mathcal{M}_{k}^{\prime}=\tilde{\mathcal{M}}_{k}\setminus\{m_{i}\}

(3)

After applying both operations, the consolidated memory store is defined as

\mathcal{M}^{\prime}=\bigcup_{k=1}^{K}\mathcal{M}_{k}^{\prime}

(4)

yielding a compact, denoised memory set.

### S10 · 3.3 Memory Retrieval & Question Answering

[原文定位](https://arxiv.org/html/2610.39790v1#S3.SS3)

At query time, we perform independent top- k semantic similarity searches over the

episodic memory and structured relational memory stores separately.

For episodic memory, each episode’s details field is indexed, yielding

one vector per episode.

For structured relational memory, each tuple is indexed as a natural-language string

concatenating its components (e.g., “Subject, Relation,

Object”), yielding one vector per triplet.

The two stores are searched independently, returning the top- k episodes from episodic memory and the top- 2k tuples from structured relational memory. The episodic memories are more verbose than relational tuples, so within the same budget approximately twice as many relational entries can be retrieved.

We set k=10 since performance plateaus beyond this value (see the budget analysis in Section 5.2).

Question Type

Full-context

Nemori

Ours

(101K tokens)

(3.7–4.8K tokens)

(3–6.9K tokens)

single-session-preference

0.167

0.867

0.500

single-session-assistant

0.982

0.929

0.982

temporal-reasoning

0.602

0.722

0.858

multi-session

0.511

0.556

0.801

knowledge-update

0.769

0.795

0.902

single-session-user

0.857

0.900

0.953

Average

0.656

0.746

0.855

Table 2: Detailed performance comparison on LongMemEval-S (gpt-4.1-mini) across question types.

Method

LLM Score

Tokens

FullContext

0.790

21,788

RAG-4096

0.302

3,430

LangMem

0.513

125

Zep

0.585

2,247

Mem0

0.613

1,027

Nemori

0.744

2,745

Ours

0.835

2,738

Table 3: Performance and efficiency comparison on LoCoMo dataset with gpt-4o-mini.

### S11 · 4 Experiments

[原文定位](https://arxiv.org/html/2610.39790v1#S4)

We evaluate our framework on two long-horizon dialogue benchmarks:

LoCoMo Maharana et al. (2024), featuring 1,540 QA pairs from 10 distinct dialogues across four reasoning categories: Single-Hop, Multi-Hop, Temporal, and Open-domain. On average, the conversations in LoCoMo span multiple sessions with 24K tokens; and LongMemEval-S Wu et al. (2025), a substantially more challenging evaluation setting, comprising 500 meticulously curated questions embedded within synthetic but realistic chat histories that average 115K tokens per question.

### S12 · Baselines.

[原文定位](https://arxiv.org/html/2610.39790v1#S4.SS1.SSS0.Px1)

We compare with state-of-the-art memory frameworks, including FullContext (all sessions placed in context) RAG-4096 (sessions chunked into 4096 token segments), LangMem Chase (2022), Mem0 Chhikara et al. (2025), Zep Rasmussen et al. (2025), and Nemori Nan et al. (2025).

### S13 · Implementation.

[原文定位](https://arxiv.org/html/2610.39790v1#S4.SS1.SSS0.Px2)

We report results where memory curation, consolidation and answer generation are backed by gpt-4.1-mini and gpt-4o-mini models. We use text-embedding-3-small for vector embedding and retrieval. For clustering we have used UMAP McInnes et al. (2018) for dimension reduction and density based HDBSCAN Campello et al. (2013) for clustering. Detailed hyperparameters are in Appendix C.

### S14 · Main Results.

[原文定位](https://arxiv.org/html/2610.39790v1#S4.SS2.SSS0.Px1)

Table 1 shows the performance on the LoCoMo benchmark. Our system consistently outperforms all baselines when using gpt-4o-mini, achieving a score of 83.5\% . Notably, this surpasses the FullContext baseline, empirically validating that the addition of long context can lead to performance degradation. With gpt-4.1-mini, our approach reaches 90.2\% , a significant 6.7\% absolute improvement over the gpt-4o-mini results. While this score is slightly below the FullContext performance of 91.3\% , our system remains highly competitive while utilizing 87\% fewer tokens.

The most significant gains are observed in Multi-Hop and Temporal reasoning tasks, which directly reflect the strengths of our dual-memory setup. Episodic memory preserves interactions as a timestamped timeline, allowing the model to track the order of events for temporal questions. Meanwhile, structured relational memories capture complex entity-relation dependencies, facilitating effective multi-hop inference over distinct facts.

Appendix D provides an ablation study on the contribution of each component. The results demonstrate that the most substantial improvements (+6.3 points in Multi-Hop and +6.8 points in Temporal reasoning on gpt-4o-mini) emerge due to interaction between the two memory types.

Table 2 presents the results for the LongMemEval-S benchmark. Our method attains an overall score of 85.5\% , consistently surpassing both the FullContext baseline and Nemori across nearly all evaluation categories.

### S15 · Efficiency.

[原文定位](https://arxiv.org/html/2610.39790v1#S4.SS2.SSS0.Px2)

In Table 3, we compare our system against the baselines in terms of the average number of tokens consumed per question. Our approach uses comparable tokens to Nemori, while achieving a 9.1 point improvement in accuracy.

Furthermore, as in Table 5, our consolidation method reduces the size of the memory store by 16.34\% with only 1% degradation in performance, demonstrating effective memory compression without much loss in accuracy.

### S16 · 5 Analysis and Ablations

[原文定位](https://arxiv.org/html/2610.39790v1#S5)

We analyse the sensitivity of the system to its two main hyperparameters and

its robustness across backbone LLMs. The contribution of each individual

memory type is reported in Appendix D. All

experiments in this section use LoCoMo.

### S17 · 5.1 Generalization Across Models

[原文定位](https://arxiv.org/html/2610.39790v1#S5.SS1)

To assess robustness across backbones, we additionally evaluate a stronger

proprietary model (gpt-5.4) and a smaller open-weight model

(Qwen3-8B), shown in Table 4.

Model

Overall

S-Hop

M-Hop

Open

Temp.

gpt-5.4

0.906

0.865

0.903

0.729

0.941

gpt-4.1-mini

0.902

0.858

0.872

0.697

0.952

gpt-4o-mini

0.835

0.765

0.813

0.645

0.888

Qwen3-8B

0.762

0.748

0.629

0.552

0.841

Table 4: Performance of our framework with different backbone LLMs on LoCoMo.

The proposed memory system generalizes across backbones of varying capacity.

Notably, gpt-4.1-mini performs comparably to gpt-5.4,

supporting our claim that the primary challenge lies in designing an

effective memory system rather than relying on increased model capacity. The

open-weight Qwen3-8B backbone, despite being substantially smaller,

still attains 76.2% overall accuracy, confirming that our method is not

restricted to stronger models.

### S18 · 5.2 Effect of Retrieval Budget

[原文定位](https://arxiv.org/html/2610.39790v1#S5.SS2)

To study how much retrieved evidence the system needs, we vary the number of

retrieved memories k (both episodic and relational) and report overall LLM

Score with gpt-4.1-mini in Figure 2.

Figure 2: Effect of retrieval budget k on LLM Score with gpt-4.1-mini. Performance plateaus at k{=}10 .

Performance increases sharply from k{=}2 to k{=}10 and then plateaus,

with diminishing returns of < 1 point between k{=}10 and k{=}20 .

Notably, even at k{=}2 the system retains 0.811 score, indicating that

retrieval is reasonably precise rather than relying on a large budget.

### S19 · 5.3 Effect of Consolidation Cluster Size

[原文定位](https://arxiv.org/html/2610.39790v1#S5.SS3)

We conduct a sensitivity analysis on the primary clustering hyperparameter,

min_cluster_size (mcs), which controls the minimum number of

memory points required to form a cluster. We evaluate

mcs \in\{2,5,10,20\} with gpt-4.1-mini in

Table 5.

mcs

Compression

LLM Score

Clusters

2

30.9%

0.876

2208

5

21.7%

0.896

693

10

16.3%

0.892

325

20

9.6%

0.898

144

Table 5: Effect of min_cluster_size on consolidation.

Performance is largely stable for mcs \in[5,20] , with LLM Score ranging from

0.892–0.898, all within 1 point of the no-consolidation baseline (0.902). At

mcs =2 , performance drops by 2.6 points, which we attribute to

over-aggressive consolidation where small groups of similar embeddings are

prematurely merged. As mcs increases, memory compression decreases

monotonically from 30.9% to 9.6%, while the number of clusters (and

corresponding LLM consolidation calls) is reduced by up to 15 \times . This

highlights a favorable trade-off: moderate cluster sizes (mcs \in[5,10] )

achieve meaningful compression (16–22%) with negligible accuracy loss.

### S20 · 6 Conclusion

[原文定位](https://arxiv.org/html/2610.39790v1#S6)

We presented a Hybrid memory system for agents that

curates and retrieves both episodic memory and structured relational memory, and conducted an

empirical study across LoCoMo and LongMemEval-S.

Our results demonstrate strong performance combining both memory types, and improved efficiency with memory consolidation without much loss in performance.

### S21 · 7 Limitations

[原文定位](https://arxiv.org/html/2610.39790v1#S7)

While our proposed memory system demonstrates strong performance, several areas remain for further refinement.

First, our current evaluation focuses exclusively on textual conversational data.

Although the system is modality agnostic, extending it to support non-textual modalities such as vision and audio remains an important direction for future work.

Second, our experiments reveal that memory curation quality can vary substantially across different backbone LLMs, as observed shifting from gpt-4.1-mini to gpt-4o-mini resulted in a 6.7 percentage point drop.

This sensitivity reflects a broader challenge faced by existing agentic memory systems, where memory curation and consolidation are inherently influenced by model-specific reasoning and representation biases.

Developing memory mechanisms that are robust and consistent across diverse model families remains an open and important research problem.

### S22 · References

[原文定位](https://arxiv.org/html/2610.39790v1#bib)

Campello et al. (2013)

Ricardo J.G.B. Campello, Davoud Moulavi, and Joerg Sander. 2013.

Density-based clustering based on hierarchical density estimates.

In Pacific-Asia Conference on Knowledge Discovery and Data Mining.

Chase (2022)

Harrison Chase. 2022.

LangChain.

Accessed: 2025-07-20.

Chhikara et al. (2025)

Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. 2025.

Mem0: Building production-ready ai agents with scalable long-term memory.

arXiv preprint arXiv:2504.19413.

Grootendorst (2022)

Maarten Grootendorst. 2022.

BERTopic: Neural topic modeling with a class-based tf-idf procedure.

arXiv preprint arXiv:2203.05794.

Hu et al. (2025)

Xueyu Hu, Tao Xiong, Biao Yi, Zishu Wei, Ruixuan Xiao, Yurun Chen, Jiasheng Ye, Meiling Tao, Xiangxin Zhou, Ziyu Zhao, and Others. 2025.

OS agents: A survey on MLLM-based agents for computer, phone and browser use.

In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 7436–7465, Vienna, Austria. Association for Computational Linguistics.

Kang et al. (2025)

Jiazheng Kang, Mingming Ji, Zhe Zhao, and Ting Bai. 2025.

Memory OS of AI agent.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 25961–25970, Suzhou, China. Association for Computational Linguistics.

Lee et al. (2024)

Kuang-Huei Lee, Xinyun Chen, Hiroki Furuta, John Canny, and Ian Fischer. 2024.

A human-inspired reading agent with gist memory of very long contexts.

In International Conference on Machine Learning, volume 235 of Proceedings of Machine Learning Research, pages 26396–26415. PMLR.

Li et al. (2025)

Jiaang Li, Quan Wang, Zhongnan Wang, Yongdong Zhang, and Zhendong Mao. 2025.

ELDER: enhancing lifelong model editing with mixture-of-LoRA.

In Proceedings of the AAAI Conference on Artificial Intelligence, volume 39 of AAAI’25/IAAI’25/EAAI’25, pages 24440–24448. AAAI Press.

Maharana et al. (2024)

Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco Barbieri, and Yuwei Fang. 2024.

Evaluating very long-term conversational memory of llm agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 13851–13870.

McInnes et al. (2018)

Leland McInnes, John Healy, and James Melville. 2018.

Umap: Uniform manifold approximation and projection for dimension reduction.

arXiv preprint arXiv:1802.03426.

Nan et al. (2025)

Jiayan Nan, Wenquan Ma, Wenlong Wu, and Yize Chen. 2025.

Nemori: Self-organizing agent memory inspired by cognitive science.

arXiv preprint arXiv:2508.03341.

Packer et al. (2023)

Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez. 2023.

MemGPT: Towards llms as operating systems.

arXiv preprint arXiv:2310.08560.

Rasmussen et al. (2025)

Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, and Daniel Chalef. 2025.

Zep: a temporal knowledge graph architecture for agent memory.

arXiv preprint arXiv:2501.13956.

Sun and Zeng (2025)

Haoran Sun and Shaoning Zeng. 2025.

Hierarchical memory for high-efficiency long-term reasoning in llm agents.

arXiv preprint arXiv:2507.22925.

Wang et al. (2024)

Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang, Xu Chen, Yankai Lin, Wayne Xin Zhao, Zhewei Wei, and Jirong Wen. 2024.

A survey on large language model based autonomous agents.

Frontiers of Computer Science, 18(6):186345.

Wang et al. (2025)

Yu Wang, Xinshuang Liu, Xiusi Chen, Sean O’Brien, Junda Wu, and Julian J. McAuley. 2025.

Self-updatable large language models by integrating context into model parameters.

In International Conference on Learning Representations.

Wei et al. (2025)

Rubin Wei, Jiaqi Cao, Jiarui Wang, Jushi Kai, Qipeng Guo, Bowen Zhou, and Zhouhan Lin. 2025.

Mlp memory: A retriever-pretrained memory for large language models.

arXiv preprint arXiv:2508.01832.

Wu et al. (2025)

Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, and Dong Yu. 2025.

LongMemEval: Benchmarking chat assistants on long-term interactive memory.

In International Conference on Learning Representations, volume 2025, pages 86809–86836.

Xu et al. (2026)

Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang. 2026.

A-mem: Agentic memory for llm agents.

Advances in Neural Information Processing Systems, 38:17577–17604.

Zhang et al. (2025)

Zeyu Zhang, Quanyu Dai, Xiaohe Bo, Chen Ma, Rui Li, Xu Chen, Jieming Zhu, Zhenhua Dong, and Ji-Rong Wen. 2025.

A survey on the memory mechanism of large language model-based agents.

ACM Transactions on Information Systems, 43(6):1–47.

### S23 · Appendix C Implementation details

[原文定位](https://arxiv.org/html/2610.39790v1#A3)

The consolidation pipeline follows a two-phase architecture inspired by BERTopic Grootendorst (2022). In the first phase, all stored memories with their pre-computed 1536-dimensional embeddings produced by OpenAI’s text-embedding-3-small model are projected into a lower-dimensional space using UMAP McInnes et al. (2018) with cosine distance, 10 neighbors, 5 target components, and minimum distance of zero. The reduced representations are then clustered using HDBSCAN Campello et al. (2013) with Euclidean distance, Excess of Mass cluster selection, minimum cluster size of 10, and minimum samples of 1.

### S24 · Appendix D Memory Component Analysis

[原文定位](https://arxiv.org/html/2610.39790v1#A4)

To understand the contributions of each component, we evaluate the

episodic-only, relational-only, full hybrid, and consolidated variants on

LoCoMo. Results are shown in Table 6.

Component

Overall

S-Hop

M-Hop

Open

Temp.

gpt-4o-mini

Episodic only

0.776

0.765

0.710

0.645

0.820

Relational only

0.730

0.680

0.750

0.572

0.757

Ours

0.835

0.765

0.813

0.645

0.888

+ Consolidation

0.823

0.797

0.764

0.625

0.875

gpt-4.1-mini

Episodic only

0.871

0.822

0.847

0.687

0.918

Relational only

0.837

0.781

0.831

0.625

0.882

Ours

0.902

0.858

0.872

0.697

0.952

+ Consolidation

0.892

0.861

0.878

0.666

0.934

Table 6: Memory component ablation on LoCoMo with gpt-4o-mini and gpt-4.1-mini.

The combined system consistently outperforms either single memory type.

Substantial gains over the stronger individual component appear on

Multi-Hop (+6.3 points with gpt-4o-mini, +2.5 points with

gpt-4.1-mini) and Temporal (+6.8 points with

gpt-4o-mini, +3.4 points with gpt-4.1-mini), where the two

memory types are complementary. On Single-Hop and Open-Domain, the hybrid

matches the best single component with gpt-4o-mini and further

improves performance by 3.6 and 1.0 points, respectively, with

gpt-4.1-mini.

### S25 · Appendix E Extended Comparison with Prior Work

[原文定位](https://arxiv.org/html/2610.39790v1#A5)

Prior memory systems differ from ours along three axes: representation, curation strategy, and operational cost. We summarize the key contrasts below.

### S26 · Representation.

[原文定位](https://arxiv.org/html/2610.39790v1#A5.SS0.SSS0.Px1)

Zep Rasmussen et al. (2025) maintains a temporal knowledge graph with entity nodes, fact edges, and validity intervals, enabling graph traversal at the cost of entity resolution, edge deduplication, and conflict detection. A-Mem Xu et al. (2026) organizes memories as Zettelkasten-style notes with evolving links between entries, while H-Mem Sun and Zeng (2025) relies on hierarchical indexing for routing. In contrast, we use two complementary flat stores: episodic records that preserve narrative context and relational tuples retrieved by semantic similarity. This sacrifices native graph traversal but avoids the overhead of graph construction and hierarchy maintenance.

### S27 · Curation strategy.

[原文定位](https://arxiv.org/html/2610.39790v1#A5.SS0.SSS0.Px2)

Mem0 Chhikara et al. (2025) processes each turn individually with add/update/delete/no-op operations, which fragments inter-turn context. Nemori Nan et al. (2025) adaptively distills semantic knowledge based on prediction error against an anticipatory schema, focusing on what to store. Our method instead targets how memory should be represented: we perform a single session-level curation pass that produces episodic and relational entries, and we apply offline clustering-based consolidation to merge redundant memories and remove outdated ones.

### S28 · Operational cost.

[原文定位](https://arxiv.org/html/2610.39790v1#A5.SS0.SSS0.Px3)

Turnwise systems such as Mem0 and A-Mem scale LLM calls linearly with conversation length, and dynamic retrieval schemes incur additional LLM rounds at query time. Our session-level curation amortizes extraction across many turns, and a fixed top- k retrieval avoids extra LLM calls. Consolidation runs offline and can be triggered infrequently (e.g., every 10-20 sessions), keeping long-horizon operation tractable while preserving QA accuracy.
