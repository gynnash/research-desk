---
schema_version: 1
kind: original_snapshot
title: 'MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for
  Long-Horizon Agent Memory'
source_id: paper-1b22c1cc-ce91-43f0-9203-db06ace67b7b
source: arXiv
authors:
- Huang, Junhong
- Tong, Xin
- Xia, Jun
published_at: '2026-10-21'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.33174v1
captured_at: '2026-11-30T09:44:12.240052+00:00'
content_sha256: 1b6f898255f46b0f1936648c83ab7ffd5a499f9d5738e4cc0569269b89fd6c10
coverage: full_text
research_coverage: full_text
---

# MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.33174v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.33174v1)；响应 SHA-256：`ce967f8bf7fe66c5da6019bd58372df293f6b116d38cec7f8230aae012b3ef1c`；抓取时间：2026-11-30T09:42:52.897439+00:00。
- [text/html](https://arxiv.org/html/2611.33174v1)；响应 SHA-256：`22481890727e2b6475e0e0e35625b8b37303f96c9fa90bf8176a2cb3a28b858c`；抓取时间：2026-11-30T09:43:03.541289+00:00。

## 抽取正文

### S1 · MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory

[原文定位](https://arxiv.org/html/2611.33174v1)

Junhong Huang

Affiliation: The Hong Kong University of Science and Technology (Guangzhou)

Email: jhuang341@connect.hkust-gz.edu.cn

Xin Tong

Affiliation: The Hong Kong University of Science and Technology (Guangzhou)

Affiliation: The Hong Kong University of Science and Technology

Email: xint@hkust-gz.edu.cn

Jun Xia

††thanks: Corresponding author.

Affiliation: The Hong Kong University of Science and Technology (Guangzhou)

Affiliation: The Hong Kong University of Science and Technology

Email: junxia@hkust-gz.edu.cn

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.33174v1#abstract1)

Long-horizon Large Language Model (LLM) agents need persistent memory that surfaces the right past interaction at the right time across thousands of turns.

Many systems index by invoking generative LLMs to rewrite history into summaries, facts, or knowledge graphs—a step that is (a) costly (thousands of generative calls per build), (b) non-deterministic (undermining reproducibility and giving inconsistent answers across runs), and (c) provenance-erasing (the reader sees synthesized text, not the original turn).

We propose MGMem, a framework with no generative indexing calls that replaces this step with a deterministic discriminative-parser pipeline: recurring mentions across sessions are organized into an incidence graph, question mentions are resolved by a subject-conditioned three-stage resolver, and raw dialogue episodes are returned to the reader.

On English multi-session dialogue QA, MGMem outperforms matched-protocol baselines on LoCoMo without generative indexing calls; on the full LongMemEval-S, it remains competitive overall and leads or ties on single-session types among local retrieval comparisons. code: https://github.com/junhong-h/MGMem.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.33174v1#S1)

Figure 1: Generative indexing calls vs. LoCoMo accuracy. Updated local results use three-run means; † denotes quoted references (Section 4.2).

Long-horizon Large Language Model (LLM) agents—conversational companions, productivity assistants, multi-agent systems—are increasingly expected to remember interactions that span days, weeks, and months (Packer et al., 2023; Maharana et al., 2024; Wu et al., 2025).

Because language models are stateless beyond their context window, sustained interaction requires either ever-longer prompts—expensive, vulnerable to lost-in-the-middle effects that drop information from long contexts (Liu et al., 2024; Laban et al., 2026), and prone to LLM-side hallucination as context length stresses the model’s capacity—or an external memory system that indexes past interactions and surfaces the right episode at query time.

The dominant design pattern for such indexed memory is generate-then-retrieve: a generative LLM rewrites past interactions into summaries, facts, or knowledge graphs that the retriever then indexes (Zhong et al., 2024; Xu et al., 2025; Kang et al., 2025; Chhikara et al., 2025; Edge et al., 2024; Gutiérrez et al., 2025).

This places generative LLM inference on the indexing path: new interactions require extraction or rewriting calls, and the artifact that the reader ultimately consumes is no longer a turn from the original interaction.

This generative indexing step incurs three concrete drawbacks.

(a) Cost. Building memory for ten LoCoMo conversations requires 309 – 6{,}081 generative indexing calls on average in our local runs of LightMem, AnchorMem, and EMem; complete build times range from 984 to 2{,}816 seconds (Table 3).

(b) Non-determinism. Generative inference yields different summaries, facts, or graphs on repeated runs of the same input, so two indexing passes over the same dialogue may produce two different memories—and two different downstream answers, further undermining reproducibility, complicating debugging and ablation attribution, and giving end users an inconsistent agent across sessions.

(c) Loss of provenance. The reader consumes synthesized text rather than the original interaction; the trace from a returned answer back to the dialogue turn that supports it is broken or indirect.

We propose MGMem, a framework with no generative indexing calls for long-horizon agent memory that addresses all three drawbacks. MGMem replaces the generative indexing step with a deterministic discriminative-parser mention extractor, organizes recurring mentions across sessions into an incidence graph, and returns the original dialogue episodes to the reader so that the audit trail from answer to source is preserved by construction.

The framework is efficient (zero generative LLM calls during indexing), deterministic (the same input produces the same index), and provenance-preserving (the reader sees raw dialogue episodes, never synthesized text).

Figure 1 positions MGMem on the indexing-cost vs. end-to-end QA-accuracy plane, where it combines high accuracy with zero generative indexing calls.

Figure 2: An illustrative example of how three memory paradigms handle the same query.

### S4 · Contributions.

[原文定位](https://arxiv.org/html/2611.33174v1#S1.SS0.SSS0.Px1)

(1)

MGMem provides a memory-system architecture that is simultaneously efficient (zero generative indexing calls), deterministic, and provenance-preserving (raw dialogue episodes are returned to the reader).

(2)

We introduce a subject-conditioned three-stage resolver (exact \to subject-local bridge \to full-graph bridge) over an incidence graph of mention recurrence, with a stratified analysis pinpointing when the surface-recurrence prior is informative.

(3)

On English multi-session dialogue QA in LoCoMo, three locally matched runs yield 75.89\pm 0.10\% accuracy ( +2.60 pp over EMem; +9.27 pp over Hybrid) with zero generative indexing calls; on LongMemEval-S, MGMem remains competitive overall and leads or ties on single-session types among local retrieval comparisons (Appendix G).

### S5 · Long-horizon memory for LLM agents.

[原文定位](https://arxiv.org/html/2611.33174v1#S2.SS0.SSS0.Px1)

Memory systems for multi-session dialogue differ in what they store and how aggressively they rewrite the interaction stream, with many adopting generative LLMs to produce the artifacts—notes, facts, summaries, hierarchical abstractions—that the reader consumes at query time.

A context-extension family pages or retrieves dialogue itself (Packer et al., 2023; Zhong et al., 2024); a rewriting family compresses the stream into structured artifacts—A-Mem (Xu et al., 2025) into evolving notes, Mem0 (Chhikara et al., 2025) into compact facts and graph memories, MemoryOS (Kang et al., 2025) and MemOS (Li et al., 2025) into system-level memory tiers, LightMem (Fang et al., 2026) into compressed summary streams; and a reference-indexing family explores finer units—AnchorMem (Shen et al., 2026) atomic facts with preserved contexts, EMem (Zhou and Han, 2025) event-like EDUs, HyperMem (Yue et al., 2026) hyperedges over topics, episodes, and facts.

For systems with LLM-generated indexing targets, cost, non-determinism, and indirect provenance enter during memory construction.

### S6 · Graph- and IDF-based retrieval.

[原文定位](https://arxiv.org/html/2611.33174v1#S2.SS0.SSS0.Px2)

A second line of work organizes retrieval through graph structure or surface-text statistics over a static external corpus: classical sparse retrieval grounded in Inverse Document Frequency (IDF) weighting (Robertson and Zaragoza, 2009), the Retrieval-Augmented Generation (RAG) family that pairs such retrievers with a downstream reader (Gao et al., 2023), and graph-based extensions such as GraphRAG (Edge et al., 2024), LightRAG (Guo et al., 2025), and HippoRAG (Gutiérrez et al., 2025) that build entity or community graphs from documents and traverse them with personalized PageRank or graph summaries. These methods establish that surface and structural priors carry strong retrieval signal, but they operate over corpora that are external to the agent and stable across queries.

### S7 · Positioning.

[原文定位](https://arxiv.org/html/2611.33174v1#S2.SS0.SSS0.Px3)

MGMem draws on both lines: it adopts the IDF-style scoring and graph-traversal access patterns from the second, and targets the multi-session, user-specific interaction stream studied by the first.

The point of departure is the indexing target. Rather than organizing external documents by general semantic similarity or compressing dialogue through a generative LLM, MGMem indexes raw dialogue episodes by deterministic recurrence of user-specific mentions—a friend, a recurring activity, a project name—and returns the original episodes to the reader, so that the resulting memory is personalized by construction, reproducible, and directly traceable to the dialogue turns that support each answer.

### S8 · 3.1 Problem Setup and Design Principles

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS1)

A long-horizon interaction stream consists of sessions \mathcal{D}=\{S_{1},\ldots,S_{T}\} , partitioned into a set \mathcal{E} of topical episodes (Section 3.3); we instantiate this on English multi-session dialogue. The formulation could in principle extend to assistant logs and other multi-session interaction records (untested; Section 7).

Given a query q , the memory system returns an ordered subset \mathcal{C}_{q}\subseteq\mathcal{E} on which the reader conditions its answer.

Three design commitments instantiate the three advantages of MGMem.

Efficient: the indexing pipeline must not call a generative LLM, with computation governed by parsing, graph construction, and retrieval (Appendix J).

Deterministic: every index component—nodes, edges, and the incidence relation—is a function of the surface text under fixed extractor and normalizer settings.

Provenance-preserving: raw episodes are the source of truth; the memory locates them and never substitutes a generated artifact, so every retrieved episode has an audit trail back to specific dialogue turns; this does not guarantee faithful reader generation.

Concretely: nodes are surface handles, not LLM-generated propositions; edges encode observed episode-level co-occurrence, not entailment or causation.

Figure 3: Overview of the MGMem framework. Top: offline episodic indexing of the dialogue stream into the mention incidence graph G . Bottom: online retrieval resolves question mentions through the three-stage resolver, ranks candidate episodes, and returns raw dialogue to the reader.

### S9 · 3.2 Cross-Session Mention Incidence Graph

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS2)

MGMem represents long-term memory as an undirected weighted graph

G\;=\;(\mathcal{V},\,\mathcal{E}_{G},\,\mathcal{R},\,\phi),

(1)

where \mathcal{V} is a set of normalized mention types—people, places, objects, activities, dates, and other content-bearing expressions—each identified by a deterministic lexical key, so distinct surfaces such as rainbow sidewalks and the rainbow sidewalk collapse to a single node.

For each e\in\mathcal{E} , let T_{e}\subseteq\mathcal{V} be its mention set.

Edges are weighted by episode-level co-occurrence,

w_{uv}\;=\;\bigl|\{e\in\mathcal{E}:u,v\in T_{e}\}\bigr|,

(2)

and the incidence relation \mathcal{R}=\{(v,e):v\in T_{e}\} records every node’s source episodes, giving G its provenance: any node, edge, or downstream score can be traced back to specific dialogue turns.

Finally, \phi(\cdot):\mathcal{V}\to\mathbb{R}^{d} is a dense embedding map over mention keys, used only for query-time bridging.

The graph is intentionally weaker than a knowledge graph: an edge records co-occurrence, not entailment or causation, and \phi never rewrites dialogue content—this is what makes MGMem auditable.

### S10 · Mention identification.

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS3.SSS0.Px1)

Following the memory literature, “LLM call” denotes generative LLM inference; MGMem issues none during indexing.

We extract mentions with spaCy (Honnibal et al., 2020) using the transformer-based pipeline en_core_web_trf, a discriminative parser that returns deterministic token-level annotations (POS, dependency, named entity).

A progressive cascade over the parse—named entities on a closed proper-noun whitelist, noun chunks, verb-headed subtrees, POS patterns, and content singletons—collects each turn’s mentions in trust order; the union of a turn’s mentions with the speaker identifier forms the episode mention set T_{e} . Cascade stages, the proper-noun whitelist, and a worked example are deferred to Appendix A.

### S11 · Lexical normalization and merging.

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS3.SSS0.Px2)

A normalizer \nu(\cdot) maps each surface to a canonical key via speaker alias resolution if the surface matches a known speaker; otherwise by casefolding, stripping leading articles and punctuation, and per-token lemmatization. Two surfaces collapse iff \nu(s_{1})=\nu(s_{2}) . The merge is deliberately lexical: husband and spouse stay apart at indexing time, since committing to a paraphrase before the query is known would no longer be reversible; semantic proximity is recovered at query time (Section 3.4).

### S12 · Episode boundaries and incidence completion.

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS3.SSS0.Px3)

Sessions are segmented at embedding change points (cohesion-drop peaks); a closed-world pass adds any literal-but-missed mention to \mathcal{R} via word-boundary regex. Both passes are deterministic. Parameters and recomputation of \mathrm{df}_{v} , \phi(v) are in Appendix D.

### S13 · 3.4 Subject-Conditioned Memory Resolution

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS4)

The question q is mapped to content mentions M_{q} and subjects A_{q}\subseteq M_{q} by running the same extractor as indexing over the question text. A mention enters A_{q} iff its dependency tag is nsubj/nsubjpass or it matches a known speaker alias. Source-aligned parsing is critical: with one extractor on both sides, modifier and verb tokens (e.g. specific themes, explored) become valid lookup keys rather than being silently dropped by a question-only LLM parser. Each m\in M_{q} is then localized by a three-stage resolver, with at most k{=}5 accepted evidence nodes per mention (Stage 1 first; up to k_{\mathrm{ego}}{=}3 from Stage 2; remaining slots from Stage 3).

Stage 1 (exact).

If \nu(m)\in\mathcal{V} , the corresponding node is taken with \omega=1.0 .

Stage 2 (subject-local bridge).

Subjects are projected into the graph as A_{q}^{\star}=\{\nu(a):a\in A_{q}\}\cap\mathcal{V} , defining the ego graph

N(A_{q}^{\star})\;=\;\Bigl(\bigcup_{a\in A_{q}^{\star}}\{v\in\mathcal{V}:w_{av}>0\}\Bigr)\setminus A_{q}^{\star}.

(3)

For each m unresolved by Stage 1, the top k_{\mathrm{ego}}=3 neighbors in N(A_{q}^{\star}) above similarity floor \theta=0.45 are accepted with \omega=\cos(\phi(m),\phi(v)) .

Stage 3 (full-graph bridge).

The remaining quota up to k=5 per mention is filled from \mathcal{V}\setminus N(A_{q}^{\star}) above the same floor.

Stage 2 is the principal personalization mechanism (an abstract cue such as “family” is grounded in the queried subject’s co-occurring mentions, not a global synonym pool); Stage 3’s noisier provenance is propagated as lower confidence into the ranker.

### S14 · 3.5 Episode Scoring and Selection

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS5)

Let Z_{q}^{\mathcal{V}} be the set of evidence nodes from the resolver, with confidence \omega(v) and a flag indicating an exact or bridged origin.

For each episode e , the hit set H(e,q)=T_{e}\cap Z_{q}^{\mathcal{V}} collects matched nodes; episodes with H=\varnothing are excluded.

The remaining episodes are ranked by an additive composition

S(e,q)\;=\;S_{\mathrm{evi}}(e,q)+S_{\mathrm{cov}}(e,q)+S_{\mathrm{coh}}(e,q).

(4)

The evidence term aggregates the IDF-weighted, confidence-modulated contribution of every hit:

S_{\mathrm{evi}}(e,q)\;=\;\sum_{v\in H(e,q)}\mathrm{idf}(v)\cdot\omega(v)^{\alpha},

(5)

with \omega(v)=1 for an exact (Stage 1) hit and \omega(v)\in(0,1) for a bridged hit (the \cos similarity recorded by Stage 2 or 3).

The IDF is a square-root variant, \mathrm{idf}(v)=\sqrt{\log(N/\mathrm{df}_{v})} for 0<\mathrm{df}_{v}<N (and zero for hub nodes with \mathrm{df}_{v}=N , such as the two speaker identifiers that appear in every episode), with N=|\mathcal{E}| . The \sqrt{\cdot} compresses dynamic range so a single rare proper noun does not dominate scoring; the exponent \alpha=2 amplifies the gap between an exact hit ( \omega=1 ) and a low-confidence bridge ( \omega\approx 0.5 ) by a factor of four, encoding the prior that one literal match outweighs several weak paraphrastic ones.

The coverage and coherence terms are

\displaystyle S_{\mathrm{cov}}(e,q)

\displaystyle=\beta\,\frac{|H(e,q)|}{|Z_{q}^{\mathcal{V}}|},\quad S_{\mathrm{coh}}(e,q)=\begin{cases}\gamma\,\dfrac{\sum_{\{u,v\}\subseteq H(e,q)}w_{uv}}{\binom{|H(e,q)|}{2}w_{\max}},&|H(e,q)|\geq 2,\\

0,&|H(e,q)|<2,\end{cases}

(6)

with production weights \beta=0.3 , \gamma=0.2 , and w_{\max}=\max_{u\neq v}w_{uv} . Both terms are bounded tie-shapers ( S_{\mathrm{cov}}\in[0,\beta] , S_{\mathrm{coh}}\in[0,\gamma] ) around the IDF-weighted evidence; the graph’s deeper role is the incidence relation \mathcal{R} plus subject-local ego expansion (Section 3.4), which together define how memory is accessed.

### S15 · Selection, tie-breaking, and reader context.

[原文定位](https://arxiv.org/html/2611.33174v1#S3.SS5.SSS0.Px1)

We rank the top- 10 episodes for retrieval evaluation and pass the top- 5 to the reader as raw dialogue (utterances with speaker labels, captions, and timestamps; no graph artifacts are surfaced). When two adjacent episodes’ graph scores agree within numerical tolerance, a conservative dense tie-break consults whole-episode similarity to decide order; outside ties dense similarity is ignored. Tolerance value, dense similarity formulation, and the matched-protocol top- k choice are documented in Appendix A.

### S16 · 4.1 Settings

[原文定位](https://arxiv.org/html/2611.33174v1#S4.SS1)

Datasets.

We evaluate on two long-term dialogue memory benchmarks.

The primary benchmark is LoCoMo (Maharana et al., 2024), a multi-session conversational QA dataset with gold evidence annotations.

Following matched-protocol memory work (Shen et al., 2026; Fang et al., 2026), we use the four-category subset (single-hop, multi-hop, temporal, open-domain), 1{,}540 questions from ten conversations; the 446 adversarial questions are evaluated separately (Appendix F).

The second benchmark is LongMemEval-S (Wu et al., 2025), an independently constructed long-horizon memory QA benchmark; we report results on the full 500 -question test set across six question types (single-session-user, single-session-assistant, single-session-preference, multi-session, temporal, knowledge-update) run end-to-end with the same reader and judge models as LoCoMo, with dataset-specific prompts and retrieval budgets detailed in Appendix G (Table 8).

Baselines and baseline provenance.

We compare against retrieval baselines (BM25 (Robertson and Zaragoza, 2009), Dense, BM25+Dense Hybrid via reciprocal-rank fusion (Cormack et al., 2009), NaiveRAG, HippoRAG 2 (Gutiérrez et al., 2025)) and generated-memory systems (A-Mem (Xu et al., 2025), Mem0 (Chhikara et al., 2025), LightMem (Fang et al., 2026), MemoryOS (Kang et al., 2025), AnchorMem (Shen et al., 2026), EMem (Zhou and Han, 2025)).

Dense and Hybrid use the all-MiniLM-L6-v2 episode encoder (Reimers and Gurevych, 2019) consistent with prior LoCoMo memory comparisons.

MGMem, EMem, AnchorMem, LightMem, and Hybrid are locally rerun with seeds 42–44 under the same raw conversations, question set, reader, judge, QA prompt, and evaluation code. Other generated-memory rows are retained as reference values from Shen et al. (2026); Fang et al. (2026); Xu et al. (2026); other local rows retain the original single-run results.

Primary comparisons use the locally matched reruns; literature values are contextual references rather than controlled local comparisons. We use the same judge prompt (Appendix L).

Implementation.

The reader is GPT-4o-mini (gpt-4o-mini-2024-07-18) and the judge is Qwen2.5-32B-Instruct, both held fixed across methods; the separate graph-guidance ablation uses GPT-4o-mini as judge, while a Qwen2.5-32B-Instruct reader-substitution check is reported in Appendix G (Table 7). MGMem uses spaCy en_core_web_trf as the source-aligned mention extractor on both dialogue and question sides, all-MiniLM-L6-v2 for mention embeddings, and the production scoring configuration ( \sqrt{} -IDF, \alpha{=}2 , \beta{=}0.3 , \gamma{=}0.2 , \theta{=}0.45 ). Local reruns report mean \pm sample standard deviation across seeds 42–44. The six retrieval settings were fixed on conv-26; its 152 answerable questions are also excluded in a separate 1,388-question analysis (Appendix F); full model identifiers, hyperparameter neighborhoods, prompts, and trial pointers are in Appendices A, I, and L.

Metrics.

End-to-end QA accuracy is measured by an LLM-as-a-judge (primary) with token-level F1/BLEU-1 as secondary signals, on all 1{,}540 four-category LoCoMo questions. Episode-level hit@ k /MRR is reported on the 1{,}531 questions with gold-episode annotations (the remaining 9 unanchored queries are predominantly open-domain, with one each in multi-hop and temporal). Indexing cost includes complete wall time, generative calls/tokens, memory, and persisted index size.

### S17 · 4.2 Main Results

[原文定位](https://arxiv.org/html/2611.33174v1#S4.SS2)

Table 1 reports end-to-end QA accuracy, broken down by LoCoMo question category in addition to the overall column.

We organize the comparison into two parts: against generated-memory systems (which rewrite the dialogue into LLM-generated artifacts before indexing), and against retrieval baselines operating on raw dialogue units.

### S18 · Versus generated-memory systems.

[原文定位](https://arxiv.org/html/2611.33174v1#S4.SS2.SSS0.Px1)

MGMem reaches \mathbf{75.89\pm 0.10\%} overall judge accuracy, surpassing locally rerun EMem ( 73.29\pm 0.10\% , +2.60 pp), AnchorMem ( 71.69\pm 0.36\% , +4.20 pp), and LightMem ( 62.42\pm 0.10\% , +13.47 pp). The paired MGMem–EMem conversation-bootstrap 95% interval is [+0.22,+5.15] pp; removing the development conversation preserves the ranking (Appendix F).

The gap holds with zero generative indexing calls for MGMem; complete local indexing costs are reported in Section 4.3.

### S19 · Versus retrieval baselines.

[原文定位](https://arxiv.org/html/2611.33174v1#S4.SS2.SSS0.Px2)

MGMem improves over the locally rerun Hybrid ( 66.62\pm 0.34\% ) by 9.27 pp and has the largest mean accuracy in all four categories among the three-run comparisons. On open-domain, however, its mean accuracy of 49.65\% is below the 50.00\% reference results of Dense and HippoRAG 2. Original single-run retrieval rows remain reference results; Section 5.1 analyzes the surface-recurrence prior separately.

### S20 · Episode-level retrieval.

[原文定位](https://arxiv.org/html/2611.33174v1#S4.SS2.SSS0.Px3)

MGMem reaches hit@1 =0.591 , hit@5 =0.837 , hit@10 =0.893 , MRR =0.701 (Table 2), exceeding BM25, Dense, and Hybrid on every metric. Generated-memory systems retrieve synthesized artifacts whose units do not align with LoCoMo gold episodes, so episode-level metrics are restricted to raw-episode retrievers. The “Full Context” row in Table 1 feeds the entire dialogue with no retrieval; its 15.06\% accuracy reflects the lost-in-the-middle effect (Appendix B) and motivates indexed memory access.

Method

Single-Hop

Multi-Hop

Open-Domain

Temporal

Overall

Retrieval baselines

BM25

71.11

34.75

38.54

55.76

59.22

Dense†

64.21

48.23

50.00

48.91

57.14

Hybrid‡

78.83

46.45

47.22

58.15

66.62

NaiveRAG

61.24

41.49

45.83

43.61

52.99

HippoRAG 2

66.11

55.67

50.00

59.50

61.82

Full Context

14.15

18.79

27.08

10.59

15.06

Generated-memory systems

A-Mem

57.40

42.91

23.96

51.09

51.35

Mem0

45.54

30.85

28.12

33.96

39.31

LightMem

67.30

51.30

45.83

64.38

62.42

MemoryOS

55.65

56.74

42.71

23.36

48.31

AnchorMem

81.21

56.62

48.26

66.98

71.69

EMem

85.77

54.61

46.18

65.11

73.29

Ours

\mathbf{87.79}

\mathbf{57.80}

\mathbf{49.65}

\mathbf{68.43}

\mathbf{75.89}

Table 1: LoCoMo QA accuracy (%); reader: GPT-4o-mini, judge: Qwen2.5-32B-Instruct. MGMem, Hybrid, EMem, AnchorMem, and LightMem report means over three locally matched runs (seeds 42–44); bold marks the largest mean among these methods. Other retrieval rows retain original single-run values; A-Mem, Mem0, MemoryOS, and HippoRAG 2 are quoted references. † MiniLM encoder; ‡ BM25+Dense RRF ( k=60 ).

Method

hit@1

hit@5

hit@10

MRR

BM25

0.182

0.611

0.746

0.369

Dense†

0.325

0.590

0.704

0.451

Hybrid‡

0.443

0.706

0.805

0.564

NaiveRAG

0.249

0.550

0.678

0.392

Ours

0.591

0.837

0.893

0.701

Table 2: Episode-level retrieval quality; hit@ k and MRR as fractions in [0,1] . Best in bold, second-best underlined. † all-MiniLM-L6-v2 encoder; ‡ BM25 fused with Dense† via reciprocal-rank fusion

Method

Complete indexing (s)

Gen. calls

Gen. tokens (M)

MGMem

199.02\pm 43.37

0

0

AnchorMem

984.26\pm 41.76

4{,}058.7\pm 21.1

3.989\pm 0.029

EMem

2{,}816.44\pm 273.39

6{,}081.3\pm 5.5

3.792\pm 0.004

LightMem

2{,}552.47\pm 100.63

309.0\pm 4.4

0.860\pm 0.003

BM25

1.67\pm 0.08

0

0

Dense

13.62\pm 0.17

0

0

Hybrid

13.53\pm 0.76

0

0

NaiveRAG

12.98\pm 0.39

0

0

Table 3: Complete indexing cost over all ten LoCoMo conversations, mean \pm sample standard deviation across three fresh-index local runs. Wall time includes initialization, segmentation, parsing, embedding, graph construction, and serialization as applicable. Software installation and model downloads are excluded. Generative calls/tokens are separate from total computation.

### S21 · 4.3 Efficiency and Provenance

[原文定位](https://arxiv.org/html/2611.33174v1#S4.SS3)

Table 3 reports complete indexing costs over three fresh-index runs on the same Apple M5 Pro, from raw input to persisted retrieval-ready indices; installation and model downloads are excluded.

MGMem takes 199.02\pm 43.37 s, versus 984.26\pm 41.76 s for AnchorMem, 2{,}816.44\pm 273.39 s for EMem, and 2{,}552.47\pm 100.63 s for LightMem, with zero generative indexing calls/tokens. BM25, Dense, and Hybrid build faster than MGMem; zero generative calls do not imply zero computation.

The contrast is structural: every generated-memory system pays for an extraction or summarization step whose output becomes the storage layer the reader consumes; MGMem replaces that step with a deterministic discriminative parser plus a co-occurrence graph, removing the generative inference path during indexing entirely.

Provenance.

Because the reader sees raw dialogue episodes, retrieved evidence is traceable to specific turns through \mathcal{R} ; generated answers can still be unsupported. A stratified 200-answer human audit finds 94.00\% evidence support and 94.50\% human–judge agreement (Appendix F).

Online cost.

In the three-run profiling experiment, retrieval and reader wall totals over LoCoMo are 159.36\pm 45.10 s and 207.28\pm 4.34 s, respectively; resource details are in Appendix A.

The reader sees at most five raw episodes. This bounds the returned item count, while token count depends on segmentation and retrieval still depends on graph size.

LongMemEval transfer.

On the full LongMemEval-S benchmark ( 500 questions, six types), MGMem reaches 72.60\% overall, versus BM25 at 74.60\% and Hybrid at 73.80\% ,and leads or ties on single-session types among local retrieval comparisons (Table 8; quoted generated-memory rows are not strictly matched-protocol).

Additional ablations on the IDF variant and dense-fusion strategy, as well as sensitivity sweeps over the resolver hyperparameters \theta , k , and the scoring weights \alpha,\beta,\gamma , are reported in Appendices H–I.

### S22 · 5.1 When is the surface-recurrence prior informative?

[原文定位](https://arxiv.org/html/2611.33174v1#S5.SS1)

To explain the category-dependent pattern in Section 4.2, we stratify the 1{,}540 LoCoMo queries by (i) whether at least one non-subject content mention exact-matches a graph node, and (ii) the maximum IDF tertile of the query’s content mentions; subjects and speakers are excluded so the stratification reflects content-reference recurrence.

This is the original single-run stratification, separate from the three-run main table. Figure 4 (a) reports the judge accuracy of MGMem and the Hybrid retriever in each bucket.

The gap is largest in the No exact match bucket ( +13.10 pp, n{=}84 ): when no query mention exact-matches a graph node, Stage 2/3 bridges recover evidence. This tests English query-side lexical mismatch, rather than a dedicated paraphrase benchmark.

Among exact-match buckets, the Medium-IDF tertile leads ( +9.85 pp, n{=}485 ) over the High-IDF ( +7.96 pp, n{=}540 ) and Low-IDF ( +7.89 pp, n{=}431 ) tertiles: High-IDF queries typically resolve on a single rare proper-noun match where Stage 1 alone suffices, while Medium-IDF queries combine multiple moderately rare mentions, which is where subject-local bridging contributes most.

Within LoCoMo’s answerable categories, mention indexing provides gains across the analyzed surface-match and IDF buckets: the largest gain occurs when surface match is absent ( +13.1 pp on No exact match, where dense retrieval would normally be the fallback), and gains remain +7.9 to +9.9 pp across IDF tertiles when surface match is present, supporting its use as an always-on substrate in this LoCoMo setting.

### S23 · 5.2 What carries the personalization gain?

[原文定位](https://arxiv.org/html/2611.33174v1#S5.SS2)

The following original single-run component analysis remains separate from the main reruns. Figure 4 (b) removes one mechanism at a time and breaks the judge-accuracy drop down by category; full retrieval metrics are in Appendix H, Table 10.

Subject-conditioned bridging is the largest lever. Removing the subject-local bridge stage costs -6.1 pp ( -5.7 pp hit@1, the largest single drop); removing all bridging (exact match only) costs a near-identical -6.0 pp, while disabling only Stage 3 (full-graph bridge) costs -0.26 pp hit@1. Subject-local bridging carries the largest gain; Stage 3 provides residual recall when subject anchors are unavailable (Appendix H).

Source-aligned parsing and conservative dense are next. Replacing the spaCy question parser with a separate LLM parser drops accuracy by -2.6 pp; conservative dense tie-breaking ( -4.3 pp) and IDF weighting ( -4.1 pp) contribute secondary lifts.

Per-category. Subject-local bridge removal has the deepest single-category drop ( -9.4 pp on open-domain) and hurts every category; removing IDF improves open-domain by +3.1 pp because square-root IDF zeroes hub nodes (speaker names) that open-domain preference questions actually benefit from.

(a) Stratification by exact-match \times IDF tertile.

(b) Component ablation by LoCoMo category ( \Delta pp vs. Full).

Figure 4: (a) Stratification of LoCoMo queries by exact-match \times IDF tertile. Each bucket pairs Hybrid (orange) with MGMem (blue, hatched); \Delta above the bar pair is the judge-accuracy gap in pp. The first three buckets cover queries with at least one exact-matched content mention split by Low / Med / High IDF tertile; the rightmost No exact bucket groups queries with no exact-matched content mention. (b) Component ablation by LoCoMo category: each cell shows \Delta judge accuracy in pp relative to Full MGMem (red = drop, blue = gain).

### S24 · 6 Conclusion

[原文定位](https://arxiv.org/html/2611.33174v1#S6)

We presented MGMem, a framework with no generative indexing calls that replaces generative indexing with a deterministic discriminative-parser pipeline over a mention incidence graph, addressing cost, non-determinism, and provenance loss in one move. On LoCoMo, it exceeds the strongest matched-protocol baselines at zero generative indexing calls (three locally matched runs); on LongMemEval-S, it remains competitive overall and leads or ties on single-session question types among local retrieval comparisons. The substrate composes with dense or LLM-generated complements without changing the indexing path.

### S25 · 7 Limitations

[原文定位](https://arxiv.org/html/2611.33174v1#S7)

MGMem prioritizes deterministic, source-traceable access over richer semantic, temporal, or relational structure. Evaluation is on English conversational QA with en_core_web_trf; non-English and code-switched settings need dedicated evaluation. Fixed retrieval budgets can omit evidence for multi-session and temporal reasoning, and graph operations depend on history size. Transfer to other interaction streams is left for future work.

### S26 · Acknowledgments and Disclosure of Funding

[原文定位](https://arxiv.org/html/2611.33174v1#Sx1)

We sincerely thank the anonymous reviewers for their insightful comments and constructive suggestions. This research is supported by the National Natural Science Foundation of China Project (No.62606430, No. 623B2086), Sponsored by CCF-GHFund (No. OF 2026005), Sponsored by CIPS-SMP-Zhipu Large Model Fund, Ant Group and Shanghai AI Lab. We acknowledge funding support from the Guangzhou Municipal–University Joint Research Program (Grant No. SL2025A03J4490).

This work is partially supported by the Research Travel Grant of the Base of Red Bird MPhil (RBM) at The Hong Kong University of Science and Technology (Guangzhou). We would like to thank our RBM Project Supervisor Landu Jiang for the academic support.

### S27 · References

[原文定位](https://arxiv.org/html/2611.33174v1#bib)

Chhikara et al. (2025)

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav

Mem0: building production-ready AI agents with scalable long-term memory.

In ECAI 2025,

Frontiers in Artificial Intelligence and Applications, pp. 2993–3000.

External Links: Document,

2504.19413,

Link

Cited by: §1,

§2,

§4.1.

Cormack et al. (2009)

G. V. Cormack, C. L. A. Clarke, and S. Büttcher

Reciprocal rank fusion outperforms Condorcet and individual rank learning methods.

In Proceedings of the 32nd International ACM SIGIR Conference on Research and Development in Information Retrieval,

pp. 758–759.

External Links: Document

Cited by: Appendix A,

§4.1.

Edge et al. (2024)

D. Edge, H. Trinh, N. Cheng, J. Bradley, A. Chao, A. Mody, S. Truitt, D. Metropolitansky, R. O. Ness, and J. Larson

From local to global: a graph RAG approach to query-focused summarization.

arXiv preprint arXiv:2404.16130.

External Links: Link

Cited by: §1,

§2.

Fang et al. (2026)

J. Fang, X. Deng, H. Xu, Z. Jiang, Y. Tang, Z. Xu, S. Deng, Y. Yao, M. Wang, S. Qiao, H. Chen, and N. Zhang

LightMem: lightweight and efficient memory-augmented generation.

In The Fourteenth International Conference on Learning Representations,

External Links: 2510.18866,

Link

Cited by: Appendix A,

NeurIPS Paper Checklist,

§2,

§4.1,

§4.1.

Gao et al. (2023)

Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai, J. Sun, M. Wang, and H. Wang

Retrieval-augmented generation for large language models: a survey.

arXiv preprint arXiv:2312.10997.

External Links: Link

Cited by: §2.

Guo et al. (2025)

Z. Guo, L. Xia, Y. Yu, T. Ao, and C. Huang

LightRAG: simple and fast retrieval-augmented generation.

In Findings of the Association for Computational Linguistics: EMNLP 2025,

pp. 10746–10761.

External Links: Document,

Link

Cited by: §2.

Gutiérrez et al. (2025)

B. J. Gutiérrez, Y. Shu, W. Qi, S. Zhou, and Y. Su

From RAG to memory: non-parametric continual learning for large language models.

In Proceedings of the 42nd International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 267, pp. 21497–21515.

External Links: Link

Cited by: §1,

§2,

§4.1.

Honnibal et al. (2020)

M. Honnibal, I. Montani, S. Van Landeghem, and A. Boyd

spaCy: industrial-strength natural language processing in python.

External Links: Document,

Link

Cited by: Appendix A,

NeurIPS Paper Checklist,

§3.3.

Kang et al. (2025)

J. Kang, M. Ji, Z. Zhao, and T. Bai

Memory OS of AI agent.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,

pp. 25961–25970.

External Links: Document,

Link

Cited by: §1,

§2,

§4.1.

Laban et al. (2026)

P. Laban, H. Hayashi, Y. Zhou, and J. Neville

LLMs get lost in multi-turn conversation.

In The Fourteenth International Conference on Learning Representations,

External Links: 2505.06120,

Link

Cited by: §1.

Li et al. (2025)

Z. Li, S. Song, H. Wang, S. Niu, D. Chen, J. Yang, C. Xi, H. Lai, J. Zhao, Y. Wang, J. Ren, Z. Lin, J. Huo, T. Chen, K. Chen, K. Li, Z. Yin, Q. Yu, B. Tang, H. Yang, Z. J. Xu, and F. Xiong

MemOS: an operating system for memory-augmented generation (MAG) in large language models.

arXiv preprint arXiv:2505.22101.

External Links: Link

Cited by: §2.

Liu et al. (2024)

N. F. Liu, K. Lin, J. Hewitt, A. Paranjape, M. Bevilacqua, F. Petroni, and P. Liang

Lost in the middle: how language models use long contexts.

Transactions of the Association for Computational Linguistics 12, pp. 157–173.

External Links: Document,

Link

Cited by: §1.

Maharana et al. (2024)

A. Maharana, D. Lee, S. Tulyakov, M. Bansal, F. Barbieri, and Y. Fang

Evaluating very long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 13851–13870.

External Links: Document,

Link

Cited by: NeurIPS Paper Checklist,

NeurIPS Paper Checklist,

§1,

§4.1.

Packer et al. (2023)

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez

MemGPT: towards LLMs as operating systems.

arXiv preprint arXiv:2310.08560.

External Links: Link

Cited by: §1,

§2.

Reimers and Gurevych (2019)

N. Reimers and I. Gurevych

Sentence-BERT: sentence embeddings using Siamese BERT-networks.

In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP),

pp. 3982–3992.

External Links: Document,

1908.10084,

Link

Cited by: Appendix A,

NeurIPS Paper Checklist,

§4.1.

Robertson and Zaragoza (2009)

S. Robertson and H. Zaragoza

The probabilistic relevance framework: BM25 and beyond.

Foundations and Trends in Information Retrieval 3 (4), pp. 333–389.

External Links: Document

Cited by: §2,

§4.1.

Shen et al. (2026)

Z. Shen, S. Cheng, Z. Guo, W. Wang, Y. Wang, and H. Huang

AnchorMem: anchored facts with associative contexts for building memory in large language models.

In Findings of the Association for Computational Linguistics: ACL 2026,

pp. 34784–34798.

External Links: Document,

2604.17377,

Link

Cited by: Appendix A,

Table 7,

NeurIPS Paper Checklist,

§2,

§4.1,

§4.1.

Wu et al. (2025)

D. Wu, H. Wang, W. Yu, Y. Zhang, K. Chang, and D. Yu

LongMemEval: benchmarking chat assistants on long-term interactive memory.

In The Thirteenth International Conference on Learning Representations,

External Links: Link

Cited by: Table 8,

NeurIPS Paper Checklist,

NeurIPS Paper Checklist,

§1,

§4.1.

Xu et al. (2026)

B. Xu, Y. Chen, J. Fang, R. Zhong, Y. Yao, Y. Zhu, L. Du, and S. Deng

StructMem: structured memory for long-horizon behavior in LLMs.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers),

pp. 122–146.

External Links: Document,

2604.21748,

Link

Cited by: Appendix A,

NeurIPS Paper Checklist,

§4.1.

Xu et al. (2025)

W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang

A-Mem: agentic memory for LLM agents.

In Advances in Neural Information Processing Systems,

Vol. 38, pp. 17577–17604.

External Links: Document,

2502.12110,

Link

Cited by: §1,

§2,

§4.1.

Yue et al. (2026)

J. Yue, C. Hu, J. Sheng, Z. Zhou, W. Zhang, T. Liu, L. Guo, and Y. Deng

HyperMem: hypergraph memory for long-term conversations.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 35237–35254.

External Links: Document,

2604.08256,

Link

Cited by: §2.

Zhong et al. (2024)

W. Zhong, L. Guo, Q. Gao, H. Ye, and Y. Wang

MemoryBank: enhancing large language models with long-term memory.

In Proceedings of the AAAI Conference on Artificial Intelligence,

Vol. 38, pp. 19724–19731.

External Links: Document,

Link

Cited by: §1,

§2.

Zhou and Han (2025)

S. Zhou and J. Han

A simple yet strong baseline for long-term conversational memory of LLM agents.

arXiv preprint arXiv:2511.17208.

External Links: Link

Cited by: §2,

§4.1.

### S28 · Mention identification cascade.

[原文定位](https://arxiv.org/html/2611.33174v1#A1.SS0.SSS0.Px1)

The deterministic progressive cascade in Section 3.3 fires in trust order, and each stage claims only the token spans the earlier stages did not cover. The five stages are: (i) named-entity spans whose label is on a closed proper-noun whitelist (PERSON, GPE, LOC, ORG, WORK_OF_ART, dates); (ii) noun chunks; (iii) verb-headed dependency subtrees containing a content verb; (iv) closed POS patterns over uncovered tokens; (v) leftover content singletons (proper nouns, content nouns, content verbs).

For example, “Calvin found a new puppy at the adoption agency” yields three nodes: calvin (Stage i, named entity), new puppy (Stage ii, noun chunk), adoption agency (Stage ii, noun chunk); the verb found is recovered as a content singleton in Stage v.

### S29 · Conservative dense tie-breaking.

[原文定位](https://arxiv.org/html/2611.33174v1#A1.SS0.SSS0.Px2)

The numerical tolerance in Section 3.5 is 10^{-6} in absolute graph score. Within a tie, episodes are reranked by \max_{u\in e}\cos(\phi_{\mathrm{txt}}(q),\phi_{\mathrm{txt}}(u)) between the query and any utterance of e ; outside ties dense similarity is ignored. This preserves the mention-graph signal in the typical case and uses dense similarity strictly to break draws.

### S30 · Reader context.

[原文定位](https://arxiv.org/html/2611.33174v1#A1.SS0.SSS0.Px3)

The reader receives the original utterances of the selected top- 5 episodes with speaker labels, image captions, and session timestamps; no nodes, normalized keys, or co-occurrence summaries are passed in. Hybrid baselines fuse BM25 and dense rankings via reciprocal-rank fusion (Cormack et al., 2009) ( k{=}60 ). The matched top- 10 /top- 5 retrieval/reader budget follows the matched-protocol convention (Shen et al., 2026; Fang et al., 2026; Xu et al., 2026).

### S31 · Models.

[原文定位](https://arxiv.org/html/2611.33174v1#A1.SS0.SSS0.Px4)

The primary reader is GPT-4o-mini (gpt-4o-mini-2024-07-18) and the judge is Qwen2.5-32B-Instruct in the primary evaluation; the separate graph-guidance ablation uses GPT-4o-mini as judge; the judge uses the LLM-as-a-judge rubric prompt in Appendix L, held fixed across methods. A Qwen2.5-32B-Instruct reader-substitution check is reported in Table 7 (Appendix G). The mention extractor is spaCy (Honnibal et al., 2020) en_core_web_trf (zero-shot, content verbs included), reused on both dialogue and question sides; mention and episode embeddings use all-MiniLM-L6-v2 (Reimers and Gurevych, 2019).

### S32 · Trial provenance.

[原文定位](https://arxiv.org/html/2611.33174v1#A1.SS0.SSS0.Px5)

The implementation stores intermediate artifacts per trial (extracted mention nodes, episode-to-node incidence, bridge candidates, scored episodes, query plans, reader inputs, reader outputs, judge outputs).

Original retrieval/component diagnostics correspond to trial 2026-05-05-024-locomo-spacy-no-meta (full pipeline, source-aligned spaCy parser on the question side, reader prompt without parser-side metadata, ten LoCoMo conversations, 1{,}540 four-category questions). The earlier LLM-parser configuration (trial 2026-05-05-004-locomo-paper-graph) is reported as the w/ LLM query parser ablation row in Table 10; the reader-bottleneck oracle row in Table 4 is taken from trial 2026-05-05-009-locomo-paper-graph-oracle, which reuses the same retrieval cache and swaps only the reader input.

### S33 · Updated run provenance and compute.

[原文定位](https://arxiv.org/html/2611.33174v1#A1.SS0.SSS0.Px6)

The primary QA result is the mean over seeds 42–44 ( 75.89\pm 0.10\% ); seed 42/43 results are 75.78%/75.91%. The original 74.85% result and the separate GPT-4o-mini-judge graph ablation (75.65%) are not interchangeable. Paired comparisons use outputs from the same run and protocol. Peak RSS and persisted index size are 3.332\pm 0.186 GiB and 138.885\pm 0.057 MiB for MGMem, 3.200\pm 0.048 / 61.669\pm 0.181 for AnchorMem, 3.980\pm 0.288 / 361.484\pm 0.601 for EMem, and 1.327\pm 0.141 / 38.874\pm 0.055 for LightMem. Mean MGMem phase times (s) are 16.30 initialization, 37.67 segmentation, 85.66 extraction, 55.57 normalization/backfill/graph/embedding, and 2.40 serialization; independent total wall time includes orchestration.

### S34 · Local retrieval configurations.

[原文定位](https://arxiv.org/html/2611.33174v1#A1.SS0.SSS0.Px7)

BM25 uses BM25Okapi on raw sessions ( k_{1}=1.5 , b=0.75 , \epsilon=0.25 ), with lowercased Unicode regex tokenization and no stemming or stop-word removal. Dense exhaustively ranks L2-normalized MiniLM raw-episode vectors by cosine; Hybrid fuses BM25 sessions and Dense episodes with RRF ( k=60 ). NaiveRAG uses non-overlapping five-turn chunks, retains remainders, speakers, and captions, and scores episodes by maximum overlapping-chunk cosine with chronological tie-breaking. Top-five item budgets do not imply equal token budgets.

### S35 · Appendix B Reader-Context Sensitivity

[原文定位](https://arxiv.org/html/2611.33174v1#A2)

In the original single-run diagnostic, conditional on a fixed reader/judge, how much accuracy is the memory access step itself leaving on the table?

Table 4 sweeps the reader’s input from MGMem’s retrieved episodes to gold evidence (oracle), to the entire originating session, to the entire dialogue history.

Oracle evidence lifts judge accuracy from 0.7485 to 0.895 ( +14.6 pp), the headroom available to a stronger memory selector.

Feeding the full originating session reaches 0.815 , while feeding the entire dialogue history ( 30 – 50 k tokens) collapses the judge to 15.1\% ; 55\% of temporal errors under Full Context are confident refusals (“No mention of X”) even when the gold event is present.

This is a long-context grounding failure, not a context-size limit, and confirms that organizing the index—not enlarging the context—is the right axis. A qualitative breakdown of residual reader errors is in Appendix C.

Reader context

Judge Acc.

F1

Top- k retrieved episodes (MGMem)

0.7485

0.526

Gold evidence episodes (oracle)

0.895

0.646

Full gold sessions

0.815

0.577

Full dialogue history

0.151

0.109

Table 4: Reader-context sweep with reader (GPT-4o-mini) and judge (Qwen2.5-32B-Instruct) held fixed ( 1{,}540 four-cat QA).

### S36 · Appendix C Residual Reader Errors

[原文定位](https://arxiv.org/html/2611.33174v1#A3)

Across conversations, hit@ 5 is only weakly correlated with judge accuracy while hit@ 1 correlates strongly with token-level F1: the reader frequently sees the correct evidence among the top five but still fails to produce the exact benchmark answer.

Manual inspection of hit@ 5 -but-wrong single-hop questions surfaces two recurrent failures—the reader paraphrases too much or adds details not present in the gold, and it conflates multiple retrieved episodes when several discuss the same subject—both supporting the separation of memory access and answer generation as separable research problems.

### S37 · Episode segmentation.

[原文定位](https://arxiv.org/html/2611.33174v1#A4.SS0.SSS0.Px1)

Each session S_{t} is segmented at embedding change points.

For every gap i between two consecutive utterances we compute a cohesion drop

c_{i}\;=\;1-\cos\!\bigl(\bar{\phi}(S_{t}[i{-}w:i]),\,\bar{\phi}(S_{t}[i:i{+}w])\bigr),

(7)

with \bar{\phi}(\cdot) the mean utterance embedding over a w -utterance window ( w=3 ).

A boundary is inserted at every local peak satisfying c_{i}>1.10\,\bar{c} , with a minimum segment length of two utterances; both parameters were chosen on conv-26, also included in the full benchmark and excluded in the nine-conversation analysis.

The resulting episodes are short enough for precise mention-based selection yet long enough to preserve the local context that anchors a recurring reference to its surrounding turns.

### S38 · Closed-world incidence completion.

[原文定位](https://arxiv.org/html/2611.33174v1#A4.SS0.SSS0.Px2)

The mention-extraction cascade can miss literal occurrences of a known mention in some episodes (e.g., adoption agency extracted in e_{a} but not in e_{b} ).

For every (v,e) with v\notin T_{e} we scan the raw text and captions of e with a word-boundary regex against any known surface form of v and add the incidence on a literal match; the step modifies \mathcal{R} and \{T_{e}\} only and never introduces new nodes.

After completion, \mathcal{E}_{G} , document frequencies \mathrm{df}_{v}=|\{e:v\in T_{e}\}| , and node embeddings \phi(v) are recomputed from the final \{T_{e}\} .

### S39 · Appendix E Algorithms

[原文定位](https://arxiv.org/html/2611.33174v1#A5)

We summarize the offline index construction (Algorithm 1) and the online episode selection (Algorithm 2) that, together, instantiate the framework described in Section 3.

Algorithm 1 produces G=(\mathcal{V},\mathcal{E}_{G},\mathcal{R},\phi) from a raw dialogue with zero generative LLM calls during indexing; Algorithm 2 consumes G together with a parsed query plan and emits a query-type-conditioned list of original episodes for the reader.

Algorithm 1 Offline mention-incidence index construction.

1:

Dialogue \mathcal{D}=\{S_{1},\ldots,S_{T}\} , normalizer \nu(\cdot) , mention encoder \phi_{\mathrm{txt}}(\cdot) , change-point parameters (w,\kappa) , similarity floor parameters used downstream

2:

Memory graph G=(\mathcal{V},\mathcal{E}_{G},\mathcal{R},\phi) with statistics \{\mathrm{df}_{v}\}

3:

\mathcal{E}\leftarrow\varnothing,\;\;\mathcal{V}\leftarrow\varnothing,\;\;\mathcal{R}\leftarrow\varnothing,\;\;\mathit{surf}\leftarrow\{\}

4:

for t=1,\ldots,T do

5:

Compute gap scores \{c_{i}\} for S_{t} via Eq. (7); insert boundaries at local peaks with c_{i}>\kappa\bar{c}

6:

\mathcal{E}\leftarrow\mathcal{E}\cup\textsc{Episodes}(S_{t})

7:

end for

8:

for e\in\mathcal{E} do

9:

C_{e}\leftarrow\textsc{ProgressiveCascade}(e)\cup\{\text{speaker}(u):u\in\text{utterances}(e)\}

10:

T_{e}\leftarrow\{\nu(s):s\in C_{e},\;\nu(s)\neq\varepsilon\}

11:

for v\in T_{e} do

12:

\mathcal{V}\leftarrow\mathcal{V}\cup\{v\} ;

\mathcal{R}\leftarrow\mathcal{R}\cup\{(v,e)\} ;

\mathit{surf}[v]\leftarrow\mathit{surf}[v]\cup\{s:\nu(s)=v\}

13:

end for

14:

end for

15:

for (v,e) with v\in\mathcal{V},\,v\notin T_{e} do \triangleright closed-world completion

16:

if any pattern in \mathit{surf}[v]\cup\{v\} matches the raw text or captions of e under a word-boundary regex then

17:

T_{e}\leftarrow T_{e}\cup\{v\} ; \mathcal{R}\leftarrow\mathcal{R}\cup\{(v,e)\}

18:

end if

19:

end for

20:

\mathcal{E}_{G}\leftarrow\{(\{u,v\},w_{uv}):w_{uv}=|\{e:u,v\in T_{e}\}|>0\} \triangleright Eq. (2)

21:

\mathrm{df}_{v}\leftarrow|\{e:v\in T_{e}\}| for every v\in\mathcal{V}

22:

\phi(v)\leftarrow\phi_{\mathrm{txt}}(v) for every v\in\mathcal{V} \triangleright single batch pass

23:

return G=(\mathcal{V},\mathcal{E}_{G},\mathcal{R},\phi) , \{\mathrm{df}_{v}\}

Algorithm 2 Online subject-conditioned episode selection.

1:

Query q , graph G , parser \pi(\cdot) , normalizer \nu(\cdot) , query encoder \phi_{\mathrm{txt}}(\cdot) , similarity floor \theta , ego budget k_{\mathrm{ego}} , total budget k , score-tie tolerance \varepsilon , reader budget k_{r}

2:

Ordered episode list \mathcal{C}_{q}

3:

(M_{q},A_{q})\leftarrow\pi(q) \triangleright deterministic; same extractor as indexing

4:

A_{q}^{\star}\leftarrow\{\nu(a):a\in A_{q}\}\cap\mathcal{V}

5:

N\leftarrow\bigl(\bigcup_{a\in A_{q}^{\star}}\{v:w_{av}>0\}\bigr)\setminus A_{q}^{\star} \triangleright Eq. (3)

6:

\mathcal{Z}_{q}\leftarrow\varnothing ; \textit{resolved}\leftarrow\varnothing

7:

for m\in M_{q} with \nu(m)\in\mathcal{V} do \triangleright Stage 1: exact

8:

\mathcal{Z}_{q}\leftarrow\mathcal{Z}_{q}\cup\{(\nu(m),\,1.0,\,\textsc{exact})\} ; \textit{resolved}\leftarrow\textit{resolved}\cup\{m\}

9:

end for

10:

for m\in M_{q}\setminus\textit{resolved} do

11:

S_{m}\leftarrow\{(v,\cos(\phi_{\mathrm{txt}}(m),\phi(v))):v\in\mathcal{V},\;\cos\geq\theta\}

12:

Take top- k_{\mathrm{ego}} by similarity from S_{m}\cap(N\times\mathbb{R}) as subject_ego_bridge \triangleright Stage 2

13:

Fill remaining quota up to k from S_{m}\setminus(N\times\mathbb{R}) as semantic_bridge \triangleright Stage 3

14:

Add accepted candidates with \omega=\cos to \mathcal{Z}_{q}

15:

end for

16:

Z_{q}^{\mathcal{V}}\leftarrow\{v:(v,\cdot,\cdot)\in\mathcal{Z}_{q}\}

17:

for e\in\mathcal{E} with H(e,q)=T_{e}\cap Z_{q}^{\mathcal{V}}\neq\varnothing do

18:

Compute S(e,q) from Eq. (4) using Eqs. (5) and (6)

19:

end for

20:

Sort episodes by S(e,q) descending; for e,e^{\prime} with |S(e,q)-S(e^{\prime},q)|<\varepsilon , resort by \max_{u\in e}\cos(\phi_{\mathrm{txt}}(q),\phi_{\mathrm{txt}}(u))

21:

return the sorted list capped at the reader budget k_{r}

### S40 · Appendix F Additional Experimental Results

[原文定位](https://arxiv.org/html/2611.33174v1#A6)

Table 5 reports per-category episode recovery hit@ k for k\in\{1,3,5,10\} . Figure 5 plots the same retrieval breakdown against rank for MGMem and the Hybrid retrieval baseline; MGMem leads the Hybrid baseline across the reported ranks and categories.

Category

n

hit@1

hit@3

hit@5

hit@10

Multi-hop

281

0.427

0.683

0.781

0.866

Temporal

320

0.613

0.770

0.820

0.883

Open-domain

89

0.292

0.449

0.539

0.640

Single-hop

841

0.672

0.854

0.893

0.931

Overall

1,531

0.591

0.781

0.837

0.893

Table 5: Per-category episode recovery hit@ k on LoCoMo.

Figure 5: Cumulative episode-level hit rate as a function of retrieval rank, broken down by question category. MGMem (blue, solid) and Hybrid (orange, dashed) under the same reader / judge configuration.

### S41 · Repeated runs and development exclusion.

[原文定位](https://arxiv.org/html/2611.33174v1#A6.SS0.SSS0.Px1)

Method

All ten conversations

conv-26

Excluding conv-26

MGMem

75.89\pm 0.10

77.19\pm 1.90

75.74\pm 0.25

EMem

73.29\pm 0.10

74.78\pm 1.52

73.13\pm 0.22

AnchorMem

71.69\pm 0.36

76.97\pm 1.14

71.11\pm 0.50

LightMem

62.42\pm 0.10

64.47\pm 1.74

62.20\pm 0.15

Table 6: Accuracy (%), mean \pm sample SD over seeds 42–44. Excluding the development conversation leaves 1,388 questions.

For the paired MGMem–EMem interval, 10,000 replicates resample ten conversation IDs with replacement, retain all question pairs within each conversation, and compute question-count-weighted differences. The same sampled conversation list is applied to all seeds before averaging; the percentile 95% interval is [+0.22,+5.15] pp. Only ten clusters are available. F1/BLEU-1 means (sample SD) are 0.3988 (0.0006)/0.3365 (0.0006) for MGMem, 0.3955 (0.0005)/0.3263 (0.0011) for EMem, 0.3588 (0.0026)/0.2920 (0.0030) for AnchorMem, and 0.3434 (0.0028)/0.2713 (0.0015) for LightMem.

### S42 · Human audit and adversarial questions.

[原文定位](https://arxiv.org/html/2611.33174v1#A6.SS0.SSS0.Px2)

Two annotators independently check 50 answers per answerable category and agree on final labels. Human–judge agreement is 46/50 multi-hop, 48/50 temporal, 46/50 open-domain, and 49/50 single-hop (189/200 overall; 94.50%, Wilson 95% CI [90.42%, 96.90%]). Evidence support counts are 46, 48, 45, and 49 (188/200; 94.00%, CI [89.81%, 96.53%]). These are category-balanced sample rates. In matched Run 42 over 446 adversarial questions, correct refusals are 153 for MGMem (34.30%, CI [30.05%, 38.83%]), 144 for Hybrid (32.29%, [28.11%, 36.76%]), and 123 for AnchorMem (27.58%, [23.64%, 31.90%]).

### S43 · Appendix G Reader and Benchmark Generalization

[原文定位](https://arxiv.org/html/2611.33174v1#A7)

This appendix retains the original reader-substitution and LongMemEval-S evaluations. The Qwen reader also serves as judge, so this check is not judge-independent; it is separate from the revised three-run main comparison. LongMemEval-S generated-memory rows are quoted references rather than locally matched comparisons.

Method

Single-Hop

Multi-Hop

Open-Domain

Temporal

Overall

Retrieval baselines

BM25

71.62

37.50

31.91

55.17

59.43

Dense†

66.30

53.41

48.96

49.22

59.26

Hybrid‡

76.57

47.12

43.16

55.06

64.60

NaiveRAG

62.32

42.29

40.00

46.20

53.89

HippoRAG 2

62.66

56.38

42.71

56.07

58.90

Full Context

12.35

15.64

21.05

9.52

12.90

Generated-memory systems

A-Mem

47.56

43.62

28.12

34.58

42.92

Mem0

36.75

29.43

31.25

31.15

33.88

LightMem

64.33

50.71

40.63

61.99

59.87

MemoryOS

55.65

56.74

42.71

23.36

48.31

AnchorMem

78.83

58.51

44.79

62.31

69.54

Ours

84.77

64.64

44.68

67.81

75.07

Table 7: End-to-end QA judge accuracy on LoCoMo (%) with Qwen2.5-32B-Instruct as the reader; the judge is also Qwen2.5-32B-Instruct, unchanged from Table 1. This is the original single-run reader substitution, with the original segmentation and retrieval budgets; it is separate from the revised three-run main table. Generated-memory baselines and HippoRAG 2 numbers are quoted from Shen et al. (2026), which evaluates each system under the same Qwen2.5-32B-Instruct reader+judge protocol. Best in bold, second-best underlined among reported rows. † all-MiniLM-L6-v2 encoder; ‡ BM25 fused with Dense† via reciprocal-rank fusion ( k{=}60 ).

Method

Single-User

( n{=}70 )

Single-Asst.

( n{=}56 )

Single-Pref.

( n{=}30 )

Multi-Session

( n{=}133 )

Temporal

( n{=}133 )

Knowl.-Upd.

( n{=}78 )

Overall

Retrieval baselines

BM25

95.71

98.21

80.00

59.40

67.67

74.36

74.60

Dense†

82.86

98.21

63.33

59.40

56.39

66.67

67.60

Hybrid‡

95.71

96.43

80.00

65.41

60.90

71.79

73.80

NaiveRAG

90.00

98.21

53.33

48.48

39.85

67.95

61.00

Full Context

87.14

89.29

36.67

45.45

31.58

76.92

56.80

Generated-memory systems

A-Mem

92.86

96.43

46.67

48.87

47.36

64.11

62.60

Mem0

81.43

41.07

60.00

46.21

40.15

70.12

53.61

LightMem

87.14

32.14

68.18

71.74

67.18

83.12

68.64

MemoryOS

80.00

64.29

30.00

31.06

32.33

48.72

44.80

Ours

97.14

100.00

80.00

55.64

61.65

75.64

72.60

Table 8: End-to-end QA judge accuracy on LongMemEval-S (Wu et al., 2025) (%), broken down by the six question types. Generated-memory rows are quoted references; highlighting compares local retrieval rows only.

### S44 · Multi-session and temporal coverage.

[原文定位](https://arxiv.org/html/2611.33174v1#A7.SS0.SSS0.Px1)

Type ( n=133 each)

Method

Any gold session

All gold sessions

Conditional accuracy

Multi-session

MGMem

98.50%

65.41%

73.56%

BM25

96.99%

66.17%

82.95%

Hybrid

98.50%

78.20%

79.81%

Temporal

MGMem

91.73%

68.42%

76.92%

BM25

94.74%

77.44%

76.70%

Hybrid

96.24%

77.44%

68.93%

Table 9: Top-five evidence coverage. Conditional accuracy is evaluated on each method’s all-gold-session subset; subsets can differ.

Incomplete all-session coverage is one measured factor, especially for temporal questions, and does not explain the full multi-session gap. Conditional accuracies are not a controlled cross-method comparison. The paired question-bootstrap interval for MGMem minus BM25 overall ( -2.00 pp) is [-5.40,+1.40] pp, which is not evidence of equivalence.

### S45 · Component ablation: full retrieval metrics.

[原文定位](https://arxiv.org/html/2611.33174v1#A8.SS0.SSS0.Px1)

Table 10 reports the per-ablation hit@1, hit@5, MRR, and absolute / relative drops in judge accuracy that underlie the heatmap in Figure 4 (b).

Variant

Hypothesis tested

hit@1

hit@5

MRR

Judge Acc.

\Delta pp

\Delta %

Full MGMem

all mechanisms

0.591

0.837

0.701

0.7485

0.00

—

w/ LLM query parser

query mentions from separate LLM parser

0.574

0.829

0.689

0.723

-2.6

-3.4

Exact match only

flat literal mention-IDF access

0.533

0.790

0.651

0.689

-6.0

-7.9

w/o IDF

remove rare-mention weighting

0.559

0.802

0.669

0.708

-4.1

-5.4

w/o subject-local bridge

remove subject ego expansion

0.534

0.791

0.652

0.688

-6.1

-8.1

w/o graph coherence

remove co-occurrence tie-shaper

0.574

0.830

0.689

0.727

-2.2

-2.9

w/o conservative dense

remove dense tie-break

0.548

0.811

0.664

0.706

-4.3

-5.7

Stage-isolation ablation

Stage 1+2, no Stage 3

disable full-graph bridge stage only

0.589

0.833

0.698

—

—

—

Table 10: Original single-run component ablation on LoCoMo ( 1{,}540 four-cat QA), separate from the revised main table. Each row removes or replaces one mechanism from the full method. \Delta pp is the absolute drop in judge accuracy in percentage points; \Delta % is the same drop as a fraction of Full MGMem’s judge accuracy. The Stage 1+2 row is retrieval-only (judge skipped).

### S46 · Graph guidance, Stage 3, and segmentation.

[原文定位](https://arxiv.org/html/2611.33174v1#A8.SS0.SSS0.Px2)

A separate matched GPT-4o-mini-reader/judge run yields 75.65% for Full and 73.31% for Inverted-Index-Only ( +2.34 pp); hit@1/hit@5/MRR are 0.5911/0.8372/0.7010 versus 0.5651/0.8008/0.6723. The flat variant retains mentions, embeddings, incidence, global bridging, IDF, and coverage, removing subject-local guidance and coherence. This measures graph-guided retrieval within the architecture; no paired CI is available, so the result is descriptive.

A separate 1,536-question retrieval run finds Stage 3 adds 0.26/0.39/0.31 pp in hit@1/hit@5/MRR overall, 1.33/2.00/1.58 pp on 300 queries where it produces candidates, and 2.39/3.35/2.69 pp on 209 queries without a subject anchor.

Segmentation

hit@1

hit@5

MRR

Words@5

Session

0.6335

0.8958

0.7473

3200.3

Topic-fine ( \kappa=0.8 )

0.5534

0.8092

0.6680

735.9

Topic-default ( \kappa=1.1 )

0.5924

0.8379

0.7018

993.0

Topic-coarse ( \kappa=1.4 )

0.6250

0.8763

0.7340

2108.1

Table 11: Separate 1,536-question segmentation analysis: coarser units improve recall while returning more text. Absolute metrics are not pooled with the original 1,531-question retrieval analysis.

### S47 · IDF and combiner.

[原文定位](https://arxiv.org/html/2611.33174v1#A8.SS0.SSS0.Px3)

Tables 12 and 13 report two ablations on development conversation conv-26 (199 questions) along axes complementary to those in Section 5: the IDF variant used in S_{\mathrm{evi}} (Section 3.5), and the dense-fusion strategy applied on top of the mention-graph ranking.

IDF mode

hit@1

hit@5

Cat3 h@1

Cat4 h@1

Standard

0.638

0.878

0.455

0.729

Smoothed

0.633

0.883

0.364

0.743

Sqrt

0.628

0.888

0.455

0.729

No IDF

0.587

0.837

0.273

0.714

Table 12: IDF ablation on a 199-question development conversation. These runs predate the spaCy-parser switch (LLM parser used to keep cross-mode comparison clean). Production uses square-root IDF.

Combiner

hit@1

Cat4 hit@1

Tie-break only

0.638

0.729

RRF + dense

0.480

0.586

Dense access top-10

0.398

0.514

Table 13: Dense-fusion ablation on the same dev conversation. Production uses tie-break only.

### S48 · Appendix I Hyperparameter Sensitivity

[原文定位](https://arxiv.org/html/2611.33174v1#A9)

Production values were fixed on conv-26 beforehand (Section 4.1); this sweep is a post-hoc sensitivity analysis and was not used for selection.

Table 14 and Figure 6 report sensitivity sweeps over the five MGMem hyperparameters: the bridge similarity floor \theta (production: 0.45 ), the per-mention evidence-node budget k (production: 5 ), the evidence-aggregation exponent \alpha (production: 2 ), the cue-coverage weight \beta (production: 0.3 ), and the pair-coherence weight \gamma (production: 0.2 ).

Each sweep varies one parameter and holds the others at their production values; all four retrieval metrics are reported.

Aggregating across all 18 tested settings, hit@1 spans \leq 0.85 pp and hit@5 spans \leq 1.36 pp of the production setting, with the \alpha sweep contributing the largest single-axis variation and \beta,\gamma being effectively flat.

This supports the deterministic, hyperparameter-light design: the production setting is robust within the practical neighborhood, and no axis is fragile.

Sweep axis

Setting

hit@1

hit@5

hit@10

MRR

\theta (prod 0.45)

\theta=0.35

0.5898

0.8379

0.8952

0.7011

\theta=0.45 (prod)

0.5911

0.8372

0.8932

0.7010

\theta=0.55

0.5879

0.8359

0.8926

0.6998

k (prod 5)

k=3

0.5911

0.8372

0.8919

0.7014

k=5 (prod)

0.5911

0.8372

0.8932

0.7010

k=10

0.5885

0.8366

0.8926

0.6995

\alpha (prod 2)

\alpha=1

0.5833

0.8385

0.8945

0.6965

\alpha=2 (prod)

0.5911

0.8372

0.8932

0.7010

\alpha=3

0.5885

0.8294

0.8913

0.6980

\alpha=4

0.5879

0.8249

0.8887

0.6957

\beta (prod 0.3)

\beta=0.0

0.5918

0.8359

0.8926

0.7007

\beta=0.3 (prod)

0.5911

0.8372

0.8932

0.7010

\beta=0.5

0.5905

0.8366

0.8932

0.7007

\beta=0.7

0.5905

0.8359

0.8932

0.7007

\gamma (prod 0.2)

\gamma=0.0

0.5918

0.8372

0.8926

0.7014

\gamma=0.2 (prod)

0.5911

0.8372

0.8932

0.7010

\gamma=0.4

0.5911

0.8366

0.8932

0.7007

\gamma=0.6

0.5911

0.8372

0.8932

0.7007

Table 14: Five-axis sensitivity sweep on LoCoMo ( 1{,}540 four-cat QA, retrieval-only). Each block varies one hyperparameter while holding the others at production (marked prod).

Figure 6: Retrieval-metric sensitivity to all five MGMem hyperparameters: bridge similarity floor \theta , evidence-node budget k , evidence-aggregation exponent \alpha , cue-coverage weight \beta , pair-coherence weight \gamma . Production setting marked with \star .

### S49 · Appendix J Graph Statistics

[原文定位](https://arxiv.org/html/2611.33174v1#A10)

Table 15 reports structural statistics of the mention incidence graph across the ten LoCoMo conversations.

Table 16 reports the share of queries whose evidence is supplied by each of the three resolver stages of Section 3.4.

Statistic

Mean

Std.

Min

Max

episodes per dialogue

120.1

23.1

78

138

mention nodes

1,608.9

260.9

1,039

1,927

incidence links

6,458.4

1,231.9

3,888

7,828

co-occurrence edges

111,762

22,078

65,164

146,295

avg. node degree

138.32

9.78

125.44

155.80

Table 15: Structural statistics of the mention incidence graph across the ten LoCoMo conversations.

Resolution path

Count

Share

Exact match only

663

43.1%

Exact + subject-local bridge

634

41.2%

Full-graph bridge (semantic + whole-q)

221

14.4%

Subject-local bridge only (no exact)

22

1.4%

Table 16: Resolver-stage usage across the 1,540 LoCoMo four-cat queries.

### S50 · Complexity.

[原文定位](https://arxiv.org/html/2611.33174v1#A10.SS0.SSS0.Px1)

With N episodes, M mention nodes, r_{e} mentions in episode e , I=\sum_{e}r_{e} , and embedding dimension d , co-occurrence construction costs O(\sum_{e}r_{e}^{2}) , storage O(I+|\mathcal{E}_{G}|+Md) , full semantic scanning O(|M_{q}|Md) per query, and subject-neighbor inspection O(\sum_{a}\deg(a)) . Literal completion uses up to O(MN) match attempts plus text scanning. Stage 2 has no recursive expansion; five accepted nodes per mention and five reader episodes bound outputs, not graph-size-dependent computation.

### S51 · Appendix K Paradigm Comparison

[原文定位](https://arxiv.org/html/2611.33174v1#A11)

Table 17 contrasts MGMem with the dominant long-term memory paradigms along five dimensions: the unit stored in memory, the structure imposed on those units, whether dialogue history is rewritten during construction, the retrieval signal used at query time, and the provenance of the content fed to the reader.

Paradigm

Memory unit

Structure

Rewrites history?

Retrieval signal

Provenance

Flat RAG

chunks

none / vector index

no

dense or sparse similarity

raw chunks

Rewriting memory

summaries / notes

evolving memory store

yes

generated memory text

often indirect

Fact or semantic graph memory

facts / entities

generated relations

partly

graph traversal and similarity

fact-to-source links vary

Hierarchical memory

topics / episodes / facts

hierarchy or hypergraph

partly

coarse-to-fine retrieval

source context varies

MGMem

raw episodes indexed by mentions

mention incidence graph

no

mention coverage and graph coherence

raw episodes

Table 17: Memory paradigms compared along five dimensions: memory unit, structure, whether history is rewritten, retrieval signal, and reader provenance.

### S52 · Appendix L Prompts

[原文定位](https://arxiv.org/html/2611.33174v1#A12)

This appendix lists the two LLM prompts used at evaluation time.

There is no LLM-side query-parsing prompt in the production configuration: the question is parsed by running the same dialogue spaCy mention extractor on the question text, so (M_{q},A_{q}) are produced deterministically without any generative LLM call.

### S53 · L.1 Reader Prompt

[原文定位](https://arxiv.org/html/2611.33174v1#A12.SS1)

The reader is called with a system message containing general instructions for grounded multi-session QA, followed by a per-question user message that pastes the question, the parsed query type and subject set, and the formatted episode evidence.

The system message is held fixed across all matched-protocol runs.

### S54 · L.2 Judge Prompt

[原文定位](https://arxiv.org/html/2611.33174v1#A12.SS2)

The judge is invoked once per question with the entire rubric, the gold answer, and the model’s predicted answer in a single user message. The model is asked to emit a one-sentence rationale followed by a JSON-wrapped CORRECT/WRONG label, which our parser strips back down to the binary outcome reported in the tables.

The same prompt is used for every method; only {question}, {gold}, and {pred} are filled in per example.

### S55 · NeurIPS Paper Checklist

[原文定位](https://arxiv.org/html/2611.33174v1#Ax1)

1.

Claims

Question: Do the main claims made in the abstract and introduction accurately reflect the paper’s contributions and scope?

Answer: [Yes]

Justification: The abstract and introduction scope the claims to the evaluated memory architecture; Table 1 reports matched reruns and Table 3 complete indexing costs. Benchmark and reader-substitution scope are specified in Appendix G.

Guidelines:

•

The answer [N/A] means that the abstract and introduction do not include the claims made in the paper.

•

The abstract and/or introduction should clearly state the claims made, including the contributions made in the paper and important assumptions and limitations. A [No] or [N/A] answer to this question will not be perceived well by the reviewers.

•

The claims made should match theoretical and experimental results, and reflect how much the results can be expected to generalize to other settings.

•

It is fine to include aspirational goals as motivation as long as it is clear that these goals are not attained by the paper.

2.

Limitations

Question: Does the paper discuss the limitations of the work performed by the authors?

Answer: [Yes]

Justification: The Limitations section discusses English parsing, evidence coverage for multi-session and temporal reasoning, graph-size-dependent computation, and transfer to other interaction streams.

Guidelines:

•

The answer [N/A] means that the paper has no limitation while the answer [No] means that the paper has limitations, but those are not discussed in the paper.

•

The authors are encouraged to create a separate “Limitations” section in their paper.

•

The paper should point out any strong assumptions and how robust the results are to violations of these assumptions (e.g., independence assumptions, noiseless settings, model well-specification, asymptotic approximations only holding locally). The authors should reflect on how these assumptions might be violated in practice and what the implications would be.

•

The authors should reflect on the scope of the claims made, e.g., if the approach was only tested on a few datasets or with a few runs. In general, empirical results often depend on implicit assumptions, which should be articulated.

•

The authors should reflect on the factors that influence the performance of the approach. For example, a facial recognition algorithm may perform poorly when image resolution is low or images are taken in low lighting. Or a speech-to-text system might not be used reliably to provide closed captions for online lectures because it fails to handle technical jargon.

•

The authors should discuss the computational efficiency of the proposed algorithms and how they scale with dataset size.

•

If applicable, the authors should discuss possible limitations of their approach to address problems of privacy and fairness.

•

While the authors might fear that complete honesty about limitations might be used by reviewers as grounds for rejection, a worse outcome might be that reviewers discover limitations that aren’t acknowledged in the paper. The authors should use their best judgment and recognize that individual actions in favor of transparency play an important role in developing norms that preserve the integrity of the community. Reviewers will be specifically instructed to not penalize honesty concerning limitations.

3.

Theory assumptions and proofs

Question: For each theoretical result, does the paper provide the full set of assumptions and a complete (and correct) proof?

Answer: [N/A]

Justification: The paper is an empirical systems contribution; it does not state formal theorems and therefore has no proofs. All algorithmic equations (mention extraction, IDF weighting, scoring) are constructive and stated alongside the components they govern in Section 3.

Guidelines:

•

The answer [N/A] means that the paper does not include theoretical results.

•

All the theorems, formulas, and proofs in the paper should be numbered and cross-referenced.

•

All assumptions should be clearly stated or referenced in the statement of any theorems.

•

The proofs can either appear in the main paper or the supplemental material, but if they appear in the supplemental material, the authors are encouraged to provide a short proof sketch to provide intuition.

•

Inversely, any informal proof provided in the core of the paper should be complemented by formal proofs provided in appendix or supplemental material.

•

Theorems and Lemmas that the proof relies upon should be properly referenced.

4.

Experimental result reproducibility

Question: Does the paper fully disclose all the information needed to reproduce the main experimental results of the paper to the extent that it affects the main claims and/or conclusions of the paper (regardless of whether the code and data are provided or not)?

Answer: [Yes]

Justification: Section 3 fully specifies the indexing pipeline; Section 4 specifies datasets (LoCoMo four-category 1{,}540 -question subset; full LongMemEval-S 500 -question test set), the reader (GPT-4o-mini) and judge (Qwen2.5-32B-Instruct), and the matched-protocol convention; Appendix A lists trial identifiers; Appendix D gives change-point and incidence-completion parameters; Appendix E provides pseudocode for offline indexing and online retrieval; Appendix L gives the verbatim reader and judge prompts.

Guidelines:

•

The answer [N/A] means that the paper does not include experiments.

•

If the paper includes experiments, a [No] answer to this question will not be perceived well by the reviewers: Making the paper reproducible is important, regardless of whether the code and data are provided or not.

•

If the contribution is a dataset and/or model, the authors should describe the steps taken to make their results reproducible or verifiable.

•

Depending on the contribution, reproducibility can be accomplished in various ways. For example, if the contribution is a novel architecture, describing the architecture fully might suffice, or if the contribution is a specific model and empirical evaluation, it may be necessary to either make it possible for others to replicate the model with the same dataset, or provide access to the model. In general. releasing code and data is often one good way to accomplish this, but reproducibility can also be provided via detailed instructions for how to replicate the results, access to a hosted model (e.g., in the case of a large language model), releasing of a model checkpoint, or other means that are appropriate to the research performed.

•

While NeurIPS does not require releasing code, the conference does require all submissions to provide some reasonable avenue for reproducibility, which may depend on the nature of the contribution. For example

(a)

If the contribution is primarily a new algorithm, the paper should make it clear how to reproduce that algorithm.

(b)

If the contribution is primarily a new model architecture, the paper should describe the architecture clearly and fully.

(c)

If the contribution is a new model (e.g., a large language model), then there should either be a way to access this model for reproducing the results or a way to reproduce the model (e.g., with an open-source dataset or instructions for how to construct the dataset).

(d)

We recognize that reproducibility may be tricky in some cases, in which case authors are welcome to describe the particular way they provide for reproducibility. In the case of closed-source models, it may be that access to the model is limited in some way (e.g., to registered users), but it should be possible for other researchers to have some path to reproducing or verifying the results.

5.

Open access to data and code

Question: Does the paper provide open access to the data and code, with sufficient instructions to faithfully reproduce the main experimental results, as described in supplemental material?

Answer: [Yes]

Justification: An anonymous code repository is linked in the title footnote on page 1. The two evaluation datasets (LoCoMo (Maharana et al., 2024), LongMemEval (Wu et al., 2025)) are public; we include preprocessing scripts, the deterministic indexing code, the matched-protocol baselines used here, and the reader/judge prompts in the released repository.

Guidelines:

•

The answer [N/A] means that paper does not include experiments requiring code.

•

Please see the NeurIPS code and data submission guidelines (https://neurips.cc/public/guides/CodeSubmissionPolicy) for more details.

•

While we encourage the release of code and data, we understand that this might not be possible, so [No] is an acceptable answer. Papers cannot be rejected simply for not including code, unless this is central to the contribution (e.g., for a new open-source benchmark).

•

The instructions should contain the exact command and environment needed to run to reproduce the results. See the NeurIPS code and data submission guidelines (https://neurips.cc/public/guides/CodeSubmissionPolicy) for more details.

•

The authors should provide instructions on data access and preparation, including how to access the raw data, preprocessed data, intermediate data, and generated data, etc.

•

The authors should provide scripts to reproduce all experimental results for the new proposed method and baselines. If only a subset of experiments are reproducible, they should state which ones are omitted from the script and why.

•

At submission time, to preserve anonymity, the authors should release anonymized versions (if applicable).

•

Providing as much information as possible in supplemental material (appended to the paper) is recommended, but including URLs to data and code is permitted.

6.

Experimental setting/details

Question: Does the paper specify all the training and test details (e.g., data splits, hyperparameters, how they were chosen, type of optimizer) necessary to understand the results?

Answer: [Yes]

Justification: Section 4 specifies the data split (LoCoMo four-category 1{,}540 -question subset; full LongMemEval-S 500 -question test set), the reader (gpt-4o-mini-2024-07-18), the judge (Qwen2.5-32B-Instruct), the mention extractor (spaCy en_core_web_trf), the embedding model (all-MiniLM-L6-v2), and the production hyperparameters ( \sqrt{} -IDF, \alpha{=}2 , \beta{=}0.3 , \gamma{=}0.2 , \theta{=}0.45 ); the framework has no trainable parameters. Hyperparameter sensitivity is reported in Appendix I.

Guidelines:

•

The answer [N/A] means that the paper does not include experiments.

•

The experimental setting should be presented in the core of the paper to a level of detail that is necessary to appreciate the results and make sense of them.

•

The full details can be provided either with the code, in appendix, or as supplemental material.

7.

Experiment statistical significance

Question: Does the paper report error bars suitably and correctly defined or other appropriate information about the statistical significance of the experiments?

Answer: [Yes]

Justification: The local primary comparisons report mean and sample SD across seeds 42–44; Appendix F specifies the paired conversation bootstrap and its ten-cluster limitation. Original single-run diagnostics are identified separately.

Guidelines:

•

The answer [N/A] means that the paper does not include experiments.

•

The authors should answer [Yes] if the results are accompanied by error bars, confidence intervals, or statistical significance tests, at least for the experiments that support the main claims of the paper.

•

The factors of variability that the error bars are capturing should be clearly stated (for example, train/test split, initialization, random drawing of some parameter, or overall run with given experimental conditions).

•

The method for calculating the error bars should be explained (closed form formula, call to a library function, bootstrap, etc.)

•

The assumptions made should be given (e.g., Normally distributed errors).

•

It should be clear whether the error bar is the standard deviation or the standard error of the mean.

•

It is OK to report 1-sigma error bars, but one should state it. The authors should preferably report a 2-sigma error bar than state that they have a 96% CI, if the hypothesis of Normality of errors is not verified.

•

For asymmetric distributions, the authors should be careful not to show in tables or figures symmetric error bars that would yield results that are out of range (e.g., negative error rates).

•

If error bars are reported in tables or plots, the authors should explain in the text how they were calculated and reference the corresponding figures or tables in the text.

8.

Experiments compute resources

Question: For each experiment, does the paper provide sufficient information on the computer resources (type of compute workers, memory, time of execution) needed to reproduce the experiments?

Answer: [Yes]

Justification: Table 3 reports complete indexing wall time and generative calls/tokens over three fresh-index runs on an Apple M5 Pro. Section 4.3 reports collection-level retrieval/reader wall totals; Appendix A reports footprint and phase timing.

Guidelines:

•

The answer [N/A] means that the paper does not include experiments.

•

The paper should indicate the type of compute workers CPU or GPU, internal cluster, or cloud provider, including relevant memory and storage.

•

The paper should provide the amount of compute required for each of the individual experimental runs as well as estimate the total compute.

•

The paper should disclose whether the full research project required more compute than the experiments reported in the paper (e.g., preliminary or failed experiments that didn’t make it into the paper).

9.

Code of ethics

Question: Does the research conducted in the paper conform, in every respect, with the NeurIPS Code of Ethics https://neurips.cc/public/EthicsGuidelines?

Answer: [Yes]

Justification: We use only public benchmarks (LoCoMo, LongMemEval) under their stated terms; no human-subjects data was collected, no scraping was performed, and the released code does not depend on private or restricted-access assets. Anonymity is preserved throughout.

Guidelines:

•

The answer [N/A] means that the authors have not reviewed the NeurIPS Code of Ethics.

•

If the authors answer [No] , they should explain the special circumstances that require a deviation from the Code of Ethics.

•

The authors should make sure to preserve anonymity (e.g., if there is a special consideration due to laws or regulations in their jurisdiction).

10.

Broader impacts

Question: Does the paper discuss both potential positive societal impacts and negative societal impacts of the work performed?

Answer: [Yes]

Justification: Positive impacts: deterministic, provenance-preserving memory makes long-horizon agent behavior more auditable, reduces the energy cost of repeated index re-construction (zero generative LLM calls), and avoids storing or surfacing LLM-synthesized content that may misrepresent the original interaction. Negative impacts: the framework indexes user-specific recurring references, which are personally identifying by design; deployment should follow the user-data handling and consent norms of the host application. These trade-offs are discussed in the Limitations section.

Guidelines:

•

The answer [N/A] means that there is no societal impact of the work performed.

•

If the authors answer [N/A] or [No] , they should explain why their work has no societal impact or why the paper does not address societal impact.

•

Examples of negative societal impacts include potential malicious or unintended uses (e.g., disinformation, generating fake profiles, surveillance), fairness considerations (e.g., deployment of technologies that could make decisions that unfairly impact specific groups), privacy considerations, and security considerations.

•

The conference expects that many papers will be foundational research and not tied to particular applications, let alone deployments. However, if there is a direct path to any negative applications, the authors should point it out. For example, it is legitimate to point out that an improvement in the quality of generative models could be used to generate Deepfakes for disinformation. On the other hand, it is not needed to point out that a generic algorithm for optimizing neural networks could enable people to train models that generate Deepfakes faster.

•

The authors should consider possible harms that could arise when the technology is being used as intended and functioning correctly, harms that could arise when the technology is being used as intended but gives incorrect results, and harms following from (intentional or unintentional) misuse of the technology.

•

If there are negative societal impacts, the authors could also discuss possible mitigation strategies (e.g., gated release of models, providing defenses in addition to attacks, mechanisms for monitoring misuse, mechanisms to monitor how a system learns from feedback over time, improving the efficiency and accessibility of ML).

11.

Safeguards

Question: Does the paper describe safeguards that have been put in place for responsible release of data or models that have a high risk for misuse (e.g., pre-trained language models, image generators, or scraped datasets)?

Answer: [N/A]

Justification: The paper does not release any pre-trained language model, image generator, or scraped dataset. MGMem is an indexing/retrieval framework whose only released artifact is source code; the language and embedding models it depends on are unmodified third-party models.

Guidelines:

•

The answer [N/A] means that the paper poses no such risks.

•

Released models that have a high risk for misuse or dual-use should be released with necessary safeguards to allow for controlled use of the model, for example by requiring that users adhere to usage guidelines or restrictions to access the model or implementing safety filters.

•

Datasets that have been scraped from the Internet could pose safety risks. The authors should describe how they avoided releasing unsafe images.

•

We recognize that providing effective safeguards is challenging, and many papers do not require this, but we encourage authors to take this into account and make a best faith effort.

12.

Licenses for existing assets

Question: Are the creators or original owners of assets (e.g., code, data, models), used in the paper, properly credited and are the license and terms of use explicitly mentioned and properly respected?

Answer: [Yes]

Justification: We cite the original source of every asset used: LoCoMo (Maharana et al., 2024) and LongMemEval (Wu et al., 2025) for benchmarks; spaCy (Honnibal et al., 2020) (MIT) and the en_core_web_trf pipeline for parsing; Sentence-BERT MiniLM (Reimers and Gurevych, 2019) (Apache 2.0) for embeddings; GPT-4o-mini for the reader and Qwen2.5-32B-Instruct for the primary judge; matched-protocol baseline numbers are attributed to Shen et al. (2026); Fang et al. (2026); Xu et al. (2026).

Guidelines:

•

The answer [N/A] means that the paper does not use existing assets.

•

The authors should cite the original paper that produced the code package or dataset.

•

The authors should state which version of the asset is used and, if possible, include a URL.

•

The name of the license (e.g., CC-BY 4.0) should be included for each asset.

•

For scraped data from a particular source (e.g., website), the copyright and terms of service of that source should be provided.

•

If assets are released, the license, copyright information, and terms of use in the package should be provided. For popular datasets, paperswithcode.com/datasets has curated licenses for some datasets. Their licensing guide can help determine the license of a dataset.

•

For existing datasets that are re-packaged, both the original license and the license of the derived asset (if it has changed) should be provided.

•

If this information is not available online, the authors are encouraged to reach out to the asset’s creators.

13.

New assets

Question: Are new assets introduced in the paper well documented and is the documentation provided alongside the assets?

Answer: [Yes]

Justification: The new asset introduced is the MGMem reference implementation, released through the anonymous repository linked on page 1. The repository ships with a README describing the indexing pipeline, the configuration files for the production hyperparameters, the reader/judge prompts (also reproduced in Appendix L), and scripts that reproduce the LoCoMo and LongMemEval results reported in the paper.

Guidelines:

•

The answer [N/A] means that the paper does not release new assets.

•

Researchers should communicate the details of the dataset/code/model as part of their submissions via structured templates. This includes details about training, license, limitations, etc.

•

The paper should discuss whether and how consent was obtained from people whose asset is used.

•

At submission time, remember to anonymize your assets (if applicable). You can either create an anonymized URL or include an anonymized zip file.

14.

Crowdsourcing and research with human subjects

Question: For crowdsourcing experiments and research with human subjects, does the paper include the full text of instructions given to participants and screenshots, if applicable, as well as details about compensation (if any)?

Answer: [N/A]

Justification: An additional two-annotator audit of 200 benchmark answers checks correctness and evidence support (Appendix F); no crowdsourcing or participant interaction study is conducted.

Guidelines:

•

The answer [N/A] means that the paper does not involve crowdsourcing nor research with human subjects.

•

Including this information in the supplemental material is fine, but if the main contribution of the paper involves human subjects, then as much detail as possible should be included in the main paper.

•

According to the NeurIPS Code of Ethics, workers involved in data collection, curation, or other labor should be paid at least the minimum wage in the country of the data collector.

15.

Institutional review board (IRB) approvals or equivalent for research with human subjects

Question: Does the paper describe potential risks incurred by study participants, whether such risks were disclosed to the subjects, and whether Institutional Review Board (IRB) approvals (or an equivalent approval/review based on the requirements of your country or institution) were obtained?

Answer: [N/A]

Justification: The paper does not involve human subjects, so no IRB approval was required.

Guidelines:

•

The answer [N/A] means that the paper does not involve crowdsourcing nor research with human subjects.

•

Depending on the country in which research is conducted, IRB approval (or equivalent) may be required for any human subjects research. If you obtained IRB approval, you should clearly state this in the paper.

•

We recognize that the procedures for this may vary significantly between institutions and locations, and we expect authors to adhere to the NeurIPS Code of Ethics and the guidelines for their institution.

•

For initial submissions, do not include any information that would break anonymity (if applicable), such as the institution conducting the review.

16.

Declaration of LLM usage

Question: Does the paper describe the usage of LLMs if it is an important, original, or non-standard component of the core methods in this research? Note that if the LLM is used only for writing, editing, or formatting purposes and does not impact the core methodology, scientific rigor, or originality of the research, declaration is not required.

Answer: [Yes]

Justification: The core indexing method of MGMem contains no generative LLM call by design (this is one of the paper’s central claims; see Section 3). Generative LLMs enter the evaluation pipeline only as the downstream reader (gpt-4o-mini-2024-07-18) and the LLM-as-a-judge (Qwen2.5-32B-Instruct); both roles are declared in Section 4 and their full prompts are reproduced verbatim in Appendix L, matching prior matched-protocol work.

Guidelines:

•

The answer [N/A] means that the core method development in this research does not involve LLMs as any important, original, or non-standard components.

•

Please refer to our LLM policy in the NeurIPS handbook for what should or should not be described.
