---
schema_version: 1
kind: original_snapshot
title: Semantic Density Does Not Predict Agent-Memory Collapse
source_id: paper-686bdf2c-fc3b-4077-8fc0-e43b0ed1fa8a
source: arXiv
authors:
- Gupta, Saksham
- Choudhary, Yash
- Upadhyay, Arpit
published_at: '2026-10-28'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.33184v1
captured_at: '2026-11-30T09:44:15.959839+00:00'
content_sha256: d7652a2e9f48b49cb09a028950f7aee8e6bd327db882a66d056ec47482274697
coverage: full_text
research_coverage: full_text
---

# Semantic Density Does Not Predict Agent-Memory Collapse

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.33184v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.33184v1)；响应 SHA-256：`496e4cc790a0d80a897750477d72699e0b06f74934e7051ec8d51f9def0eb540`；抓取时间：2026-11-30T09:44:03.792336+00:00。
- [text/html](https://arxiv.org/html/2611.33184v1)；响应 SHA-256：`25f43240c603ed168b67ca5d7ea9bab845c64d1fda9d228d848670caae04b39f`；抓取时间：2026-11-30T09:44:10.489677+00:00。

## 抽取正文

### S1 · Front matter

[原文定位](https://arxiv.org/html/2611.33184v1)

\workshoptitle

Personalized, Aligned, Long-Term Memory for AI Systems

### S2 · Semantic Density Does Not Predict Agent-Memory Collapse

[原文定位](https://arxiv.org/html/2611.33184v1)

Saksham Gupta

Affiliation: Independent Researcher

Email: saksham.gupta.c2025@iitbombay.org

Yash Choudhary

Affiliation: Vasuki Inc.

Email: yash.choudhary@vasuki.ai

Arpit Upadhyay

Affiliation: Piramal Finance

Email: arpit.upadhyay4@piramal.com

### S3 · Abstract

[原文定位](https://arxiv.org/html/2611.33184v1#abstract1)

Persistent textual memory can improve LLM agents, but repeated updates can erode task performance. We ask whether memory-store statistics warn before held-out accuracy declines. We registered mean pairwise cosine similarity ( \rho ) and 13 additional geometry, retrieval, and graph statistics on 805 snapshots from 13 memory methods across ALFWorld, AppWorld, ScienceWorld, WebShop, and two ARC-AGI settings. These methods store trajectories, rules, workflows, strategies, or linked records, using selective retrieval or whole-store prompting. No such statistic reliably predicted early signs of task accuracy decline, and \rho had zero median lead. With the checkpoint after peak accuracy as a secondary decline point, measures of highly similar pairs and nearest-neighbor crowding changed earlier but did not consistently outperform stored-item count. We trained classifiers on this corpus and applied them unchanged to PropWorld runs of up to 5,000 crafting tasks. They falsely flagged 56.9% of checkpoints from size-limited stores with stable accuracy and detected only 18% of checkpoints after task success fell to zero. Thus, global semantic density did not provide a reliable warning, while local crowding did not transfer consistently across memory designs. In these long-horizon runs, size-limited stores remained stable, while the sole failure arose when unbounded whole-store prompting exceeded model input capacity, which token growth predicted directly.

### S4 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.33184v1#S1)

Agents that use memory stores derived from their own responses degrade over long task streams. Zhang et al., 2026b reports that a self-updating store drives accuracy below a no-memory implementation. The same agent with a frozen memory store stays consistent in performance, and comparable degradation appears across otherwise unrelated memory agents (Xu et al., 2025; Ouyang et al., 2026; Wu et al., 2024; Ai et al., 2025). This pattern emerges across memory systems that consume their own output and drift over long tasks (Alemohammad et al., 2024). This leads us to the wider conclusion that it is a systemic problem in the memory layer itself.

Zhang et al., 2026b attributes this degradation to progressive homogenization. The act of an agent writing its own experiences back into the memory layer increases the similarity of existing entries. At retrieval, it becomes difficult to distinguish between the memories, leading to confusion while retrieving memories, ultimately causing performance degradation. Zahn et al., 2026 measures this increment in similarity using the mean pair-wise cosine similarity of embeddings ( \rho ; Appendix B and

Table 4). Across various memory systems, higher \rho is accompanied by worse retrieval, and can be used as a metric to identify the saturation of the memory layer. This is applicable to structured & graph-organised memories as well, where it is important to keep the entries distinguishable from each other (Anokhin et al., 2024; Wu et al., 2026; Shutova et al., 2026). Consolidation schemes that put a cap on how much a store can hold are motivated by the belief that uncapped memory eventually saturates (Du and Zhao, 2026).

This implies crowding, the generation of similar memory signatures, is a process, and such signatures must accumulate as the task stream advances. Additionally, the implication states this process must have progressed a significant amount before performance degradation. The idea that a slow structural indicator precedes an abrupt functional failure is the organising principal of work on critical transitions in dynamical systems (Scheffer et al., 2009; Scheffer et al., 2012; Dakos et al., 2012). Such indicators are often absent or undetectable in real series, and their identification after collapse is far easier (Boettiger and Hastings, 2012a; Boettiger and Hastings, 2012b; Ditlevsen and Johnsen, 2010). Whether agent memory supplies a usable indicator is therefore an empirical question, and to our knowledge no published work has measured \rho , or any other structural statistic of a memory store, against stream position within a single run.

We formulate our hypothesis against this question and fix the pre-registered metrics

(Appendix B), the turning point of the series, and the success criterion of the

hypothesis (Appendix C) before looking at task accuracy. We test this on 805

memory snapshots released alongside Zhang et al., 2026a, covering 6 environments

(Appendix A; Table 2) and 13 memory methods

(Table 3). To reinforce our findings, we ran four memory designs

(Appendix D; Table 5) to 5000 episodes under the same

conditions, twelve times longer than any published horizon we found

(Ai et al., 2025; Wu et al., 2024).

### S5 · Checkpoints, turns, and leads.

[原文定位](https://arxiv.org/html/2611.33184v1#S2.SS0.SSS0.Px1)

After an agent has processed N tasks, we save its memory store and evaluate the unchanged agent on

a fixed set of held-out tasks. We call this pair of a saved store and its accuracy a

checkpoint; the ordered checkpoints from one memory-building run form a series. In

the primary analysis, we locate the first downward change in each accuracy series with the Pruned

Exact Linear Time (PELT) algorithm and,

independently, the first change in each memory statistic in its specified degradation direction

(Killick et al., 2012; Truong et al., 2020). For statistic s , its lead is

\Delta_{s}=N_{\mathrm{acc}}-N_{s} , so \Delta_{s}>0 means that the store changed before accuracy

declined. A paired lead is available only when both turns can be located. Our secondary analysis

retains the structural PELT turn but uses the checkpoint immediately after the first observed

accuracy maximum as its reference point; a maximum at the final checkpoint yields no reference

point. This definition yields more comparisons for short series, but measures whether memory changed before a post-peak checkpoint, not before a statistically detected accuracy decline.

### S6 · Snapshot corpus.

[原文定位](https://arxiv.org/html/2611.33184v1#S2.SS0.SSS0.Px2)

We analyze 805 released snapshots from 154 memory-building series, covering six experimental

settings across five benchmark families: ALFWorld, AppWorld, ScienceWorld, WebShop, and two ARC-AGI

settings (Zhang et al., 2026a). The 13 methods are ACE, A-MEM, AWM, Dynamic

Cheatsheet, ExpeL, LangMem, Letta, mem0, MEMP, ProPlay, raw memory, ReasoningBank, and a strategy

buffer. They store trajectories, distilled rules, workflows, strategies, experiences, or linked

textual records.

The accuracy traces contain 54,771 valid held-out task outcomes. Only 82 series contain both an

eligible structural trace and a matched accuracy trace, and therefore enter the lead analysis.

AppWorld and WebShop provide most of these pairings; the ARC-AGI settings contribute to the

descriptive corpus but not to the paired timing tests.

### S7 · Memory statistics.

[原文定位](https://arxiv.org/html/2611.33184v1#S2.SS0.SSS0.Px3)

For a store with item embeddings e_{1},\ldots,e_{n} , our named primary statistic is mean pairwise

cosine similarity,

\rho=\frac{2}{n(n-1)}\sum_{i<j}\cos(e_{i},e_{j}).

(1)

We preregistered 13 additional statistics. Geometry statistics describe the upper tail of pairwise

similarity, the fraction of items with a near-duplicate neighbour, effective rank, and mean nearest-neighbour

distance. Retrieval statistics measure how repeatedly 50–90 held-out queries select the same

items, using overlap, entropy, Gini concentration, and retrieval margin. Graph statistics measure

degree concentration, top-hub share, and edge density. Only 85 snapshots contain links created by

the memory method itself; elsewhere we construct a cosine 10 -nearest-neighbour graph and mark the

result as derived. Retrieval statistics are undefined for methods that place the complete

store in the prompt. We compare all structural statistics with two directly observable size

controls, stored-item count and total token count. These controls were not included in the

multiple-testing family.

### S8 · Statistical and predictive tests.

[原文定位](https://arxiv.org/html/2611.33184v1#S2.SS0.SSS0.Px4)

Some statistics are computed on more than one memory representation, so each prespecified statistic–representation combination constitutes one test. For each combination, we test within each environment whether the median lead \Delta is positive and then combine the evidence across environments. We apply Benjamini–Hochberg (BH) correction across this family. We denote the unadjusted value for an individual test by p and its Benjamini–Hochberg-adjusted value by q . The hypothesis requires at least one positive lead at q<0.05 and requires \rho to remain informative relative to stored-item and token counts. This second condition tests whether semantic similarity provides warning beyond store size.

We then test whether these measurements can forecast future degradation. At checkpoint t , a classifier predicts whether accuracy will fall below the matched no-memory baseline, defined using the same backbone and environment without memory, within the next h\in\{1,2,5\} checkpoints. Its inputs are the current memory statistics, their changes since the previous checkpoint, and log item and token counts; current and past accuracy are excluded. Logistic regression is the primary model and histogram gradient boosting is secondary. We evaluate them by holding out complete environments, experimental arms, or memory methods, and report AUROC. Holding out an entire method provides the strictest test of transfer to an unseen memory design.

For the prospective test, we train each classifier once on the released corpus and apply it unchanged to new PropWorld streams. These single-seed runs contain up to 5,000 crafting tasks, with accuracy measured on the same 50 held-out tasks every 250 tasks. We test a 40-entry sliding window, a family-capped trajectory-hint store, a budget-limited Dynamic Cheatsheet, and an accumulating adapter that uses ReasoningBank’s writing format (Ouyang et al., 2026). The accumulating adapter bypasses ReasoningBank’s top- k retrieval and inserts the complete store into each evaluation prompt. We therefore treat it as a whole-store capacity diagnostic, not as an evaluation of the published ReasoningBank retrieval method.

### S9 · 3.1 The registered test does not support an early structural warning

[原文定位](https://arxiv.org/html/2611.33184v1#S3.SS1)

Under the primary PELT analysis, none of the registered structural statistics precedes accuracy decline at the threshold of q<0.05 . The strongest candidate is mean nearest-neighbour distance: among the 18 series in which PELT detects both a structural and an accuracy turn, its median lead is +50 tasks. Its uncorrected value is p=0.0053 , but this becomes q=0.105 after BH correction. The primary statistic \rho has a median lead of zero across seven paired series ( p=0.500 , q=0.588 ). A lead can be calculated only when both turns are detected, leaving at most 18 paired series for any statistic and none for some tests. Thus the registered hypothesis is not supported. However, the small number of paired detections limits statistical power and does not establish that all structural effects are absent. Full results for the registered analysis are reported in Appendix E.1.

### S10 · 3.2 Local crowding appears under the secondary locator

[原文定位](https://arxiv.org/html/2611.33184v1#S3.SS2)

The secondary analysis, which uses the checkpoint after the first observed accuracy maximum as its reference, produces a different pattern (Table 1). Mean nearest-neighbour distance turns a median of 50 writes before this reference point, indicating that individual memories are moving closer to their nearest neighbours. The 99th percentile of pairwise similarity turns 75 writes earlier, showing increasing similarity among the most similar pairs. In contrast, the store-wide mean similarity \rho has zero median lead. Within embedding geometry, the early changes are therefore concentrated in local neighbourhoods and the upper tail of the similarity distribution rather than in the global mean.

This secondary evidence is not uniform. Nineteen statistic–representation combinations, corresponding to nine distinct statistics, pass BH correction; 11 pass the more conservative Benjamini–Yekutieli correction. Five of the 19 have distribution-free confidence intervals that include zero, indicating that some results are sensitive to how uncertainty is estimated. The evidence is also concentrated in AppWorld and WebShop, which provide 45 of the 51 paired series for nearest-neighbour distance.

Item count and token count also turn a median of 50 writes before the post-peak reference. In the 11 series where both \rho and item-count turns are available, \rho turns a median of 50 writes later than item count (paired two-sided p=0.016 ). Global similarity therefore does not provide an earlier signal than store size. This result concerns advance warning, not contemporaneous description: geometry may characterize the current store without forecasting when its accuracy will decline. Complete results for the secondary analysis are reported in Appendix E.2.

Table 1: Local-crowding measures precede the post-peak reference, but store size does too. The reference is the checkpoint after the first observed accuracy maximum; PELT locates each statistic’s turn. Here, n is the number of series with both points available, and positive leads indicate that the statistic changes first. Leads are measured in writes and intervals are stratified-bootstrap 95% Confidence Intervals (CIs). p is unadjusted and q is BH-adjusted.

Statistic

n

Median lead

95% CI

p

q

Size controls

Stored-item count

49

+50

[50,98]

1.0\!\times\!10^{-7}

–

Token count

54

+50

[50,91]

8.7\!\times\!10^{-7}

–

Structural statistics

Nearest-neighbour distance

51

+50

[50,96]

7.4\!\times\!10^{-7}

2.0\!\times\!10^{-5}

99th-percentile similarity

25

+75

[50,96]

0.0015

0.0082

Mean pairwise similarity \rho

16

0

[-50,0]

1.000

1.000

### S11 · 3.3 Structural warnings do not transfer reliably

[原文定位](https://arxiv.org/html/2611.33184v1#S3.SS3)

On identical held-out folds, geometry does not consistently improve forecasting over item count. At the two-checkpoint horizon, the pooled out-of-fold AUROC for geometry versus log item count is 0.613 versus 0.642 when holding out environments, 0.678 versus 0.662 when holding out experimental arms, and 0.650 versus 0.663 when holding out complete memory methods. Geometry performs better only in the arm-held-out split, and the difference is small. Under strict method holdout, the secondary gradient-boosting classifier using all features obtains AUROC 0.531 , which is indistinguishable from chance under a permutation test ( p=0.545 ).

Applied unchanged to PropWorld, the classifiers fail in both directions. Two classifiers evaluated at three forecast horizons produce six prediction decisions per checkpoint state. Across 80 states from size-limited stores with no observed catastrophic decline, 273 of 480 decisions are false alarms ( 56.9\% ). Across the 12 checkpoints at which context-limit rejections make recorded task success zero, only 13 of 72 decisions detect failure ( 18\% ). The primary logistic model produces 168 false alarms among 240 bounded-store decisions ( 70.0\% ) and detects none of its 36 post-failure decisions. The warning therefore does not transfer reliably across held-out memory methods and has poor specificity and sensitivity under the combined shift in environment, backbone, and memory policy. Results across all forecast horizons are reported in Appendix E.3.

### S12 · 3.4 The verified whole-store failure occurs at input capacity

[原文定位](https://arxiv.org/html/2611.33184v1#S3.SS4)

All five PropWorld arms completed 5,000 tasks on both Qwen3-32B and

gpt-5.4-mini. On either backbone, the no-memory control and three size-limited policies

showed no catastrophic decline at the observed checkpoints; only the accumulating whole-store

policy reached persistent zero success. Because each run used one task ordering, these experiments cannot exclude gradual

degradation.

The gpt-5.4-mini experiment identifies prompt overflow as the failure mechanism. Task

success remains between 0.04 and 0.08 through task 2,000 and is zero from task 2,250 onward. The

injected memory block contains 258,952 tokens at the last nonzero checkpoint and 291,064 at the

first zero checkpoint, bracketing the model’s verified 272,000-token input limit. The experiment records

2,400 context-overflow rejections, which the evaluation counts as task failures. The Qwen3-32B whole-store run shows the same persistent zero-success pattern. These experiments use whole-store prompting: the adapter follows ReasoningBank’s format but bypasses top- k retrieval, inserting the full store into every prompt. In the GPT run, token accounting anticipates the

input-capacity failure. This does not show that unbounded memory generally causes semantic

degradation. Whether local crowding can forecast failures after prompt

capacity is controlled remains open.

### S13 · 4 Conclusion

[原文定位](https://arxiv.org/html/2611.33184v1#S4)

Across 805 released snapshots, global semantic density did not reliably precede performance

decline, and local crowding signals found in the secondary analysis did not transfer reliably across

memory designs. In PropWorld, size-limited stores showed no catastrophic decline at observed

checkpoints, while token growth predicted the verified whole-store capacity failure. Whole-store

systems should therefore track input-token growth; local and query-conditioned indicators require

testing under controlled prompt capacity.

### S14 · Acknowledgments and Disclosure of Funding

[原文定位](https://arxiv.org/html/2611.33184v1#Sx1)

This research was funded by the authors, including all computational

and API costs, and received no external financial support. The authors

declare no additional competing interests beyond their stated

affiliations.

### S15 · References

[原文定位](https://arxiv.org/html/2611.33184v1#bib)

Ai et al. (2025)

Q. Ai, Y. Tang, C. Wang, J. Long, W. Su, and Y. Liu

MemoryBench: a benchmark for memory and continual learning in LLM systems.

Note: Revised through v7, 3 June 2026

External Links: 2510.17281,

Document,

Link

Cited by: §1,

§1.

Alemohammad et al. (2024)

S. Alemohammad, J. Casco-Rodriguez, L. Luzi, A. I. Humayun, H. Babaei, D. LeJeune, A. Siahkoohi, and R. G. Baraniuk

Self-consuming generative models go MAD.

In International Conference on Learning Representations (ICLR),

Note: Poster

External Links: 2307.01850,

Link

Cited by: §1.

Anokhin et al. (2024)

P. Anokhin, N. Semenov, A. Sorokin, D. Evseev, A. Kravchenko, M. Burtsev, and E. Burnaev

AriGraph: learning knowledge graph world models with episodic memory for LLM agents.

External Links: 2407.04363,

Document,

Link

Cited by: §1.

Benjamini and Hochberg (1995)

Y. Benjamini and Y. Hochberg

Controlling the false discovery rate: a practical and powerful approach to multiple testing.

Journal of the Royal Statistical Society: Series B (Methodological) 57 (1), pp. 289–300.

External Links: Document

Cited by: Appendix C.

Benjamini and Yekutieli (2001)

Y. Benjamini and D. Yekutieli

The control of the false discovery rate in multiple testing under dependency.

The Annals of Statistics 29 (4), pp. 1165–1188.

External Links: Document

Cited by: Appendix C.

Boettiger and Hastings (2012a)

C. Boettiger and A. Hastings

Early warning signals and the prosecutor’s fallacy.

Proceedings of the Royal Society B: Biological Sciences 279 (1748), pp. 4734–4739.

External Links: Document

Cited by: §1.

Boettiger and Hastings (2012b)

C. Boettiger and A. Hastings

Quantifying limits to detection of early warning for critical transitions.

Journal of the Royal Society Interface 9 (75), pp. 2527–2539.

External Links: Document

Cited by: §1.

Dakos et al. (2012)

V. Dakos, S. R. Carpenter, W. A. Brock, A. M. Ellison, V. Guttal, A. R. Ives, S. Kéfi, V. Livina, D. A. Seekell, E. H. van Nes, and M. Scheffer

Methods for detecting early warnings of critical transitions in time series illustrated using simulated ecological data.

PLoS ONE 7 (7), pp. e41010.

External Links: Document

Cited by: §1.

Ditlevsen and Johnsen (2010)

P. D. Ditlevsen and S. J. Johnsen

Tipping points: early warning and wishful thinking.

Geophysical Research Letters 37 (19), pp. L19703.

External Links: Document

Cited by: §1.

Du and Zhao (2026)

J. Du and H. Zhao

Entropic memory: a thermodynamics-inspired consolidation mechanism for lifelong agent learning.

In ICLR 2026 Workshop on Memory for LLM-Based Agentic Systems (MemAgents),

Note: Poster

External Links: Link

Cited by: §1.

Forman and Scholz (2010)

G. Forman and M. Scholz

Apples-to-apples in cross-validation studies: pitfalls in classifier performance measurement.

ACM SIGKDD Explorations Newsletter 12 (1), pp. 49–57.

External Links: Document

Cited by: Appendix C.

Hanley and McNeil (1982)

J. A. Hanley and B. J. McNeil

The meaning and use of the area under a receiver operating characteristic (ROC) curve.

Radiology 143 (1), pp. 29–36.

External Links: Document

Cited by: Appendix C.

Killick et al. (2012)

R. Killick, P. Fearnhead, and I. A. Eckley

Optimal detection of changepoints with a linear computational cost.

Journal of the American Statistical Association 107 (500), pp. 1590–1598.

External Links: Document,

1101.1438

Cited by: Appendix C,

§2.

Ojala and Garriga (2010)

M. Ojala and G. C. Garriga

Permutation tests for studying classifier performance.

Journal of Machine Learning Research 11 (62), pp. 1833–1863.

External Links: Link

Cited by: Appendix C.

Ouyang et al. (2026)

S. Ouyang, J. Yan, I. Hsu, Y. Chen, K. Jiang, Z. Wang, R. Han, L. T. Le, S. Daruki, X. Tang, V. Tirumalashetty, G. Lee, M. Rofouei, H. Lin, J. Han, C. Lee, and T. Pfister

ReasoningBank: scaling agent self-evolving with reasoning memory.

In International Conference on Learning Representations (ICLR),

External Links: 2509.25140,

Link

Cited by: §1,

§2.

Pedregosa et al. (2011)

F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel, P. Prettenhofer, R. Weiss, V. Dubourg, J. Vanderplas, A. Passos, D. Cournapeau, M. Brucher, M. Perrot, and É. Duchesnay

Scikit-learn: machine learning in Python.

Journal of Machine Learning Research 12 (85), pp. 2825–2830.

External Links: Link

Cited by: Appendix C.

Reimers and Gurevych (2019)

N. Reimers and I. Gurevych

Sentence-BERT: sentence embeddings using Siamese BERT-networks.

In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP),

Hong Kong, China, pp. 3982–3992.

External Links: Document,

1908.10084,

Link

Cited by: Appendix B.

Scheffer et al. (2009)

M. Scheffer, J. Bascompte, W. A. Brock, V. Brovkin, S. R. Carpenter, V. Dakos, H. Held, E. H. van Nes, M. Rietkerk, and G. Sugihara

Early-warning signals for critical transitions.

Nature 461 (7260), pp. 53–59.

External Links: Document

Cited by: §1.

Scheffer et al. (2012)

M. Scheffer, S. R. Carpenter, T. M. Lenton, J. Bascompte, W. Brock, V. Dakos, J. van de Koppel, I. A. van de Leemput, S. A. Levin, E. H. van Nes, M. Pascual, and J. Vandermeer

Anticipating critical transitions.

Science 338 (6105), pp. 344–348.

External Links: Document

Cited by: §1.

Shutova et al. (2026)

A. Shutova, A. Olenina, I. Vinogradov, and A. Sinitsin

Evaluating memory structure in LLM agents.

In ICLR 2026 Workshop on Memory for LLM-Based Agentic Systems (MemAgents),

Note: Oral presentation; introduces the StructMemEval benchmark

External Links: 2602.11243,

Link

Cited by: §1.

Song et al. (2020)

K. Song, X. Tan, T. Qin, J. Lu, and T. Liu

MPNet: masked and permuted pre-training for language understanding.

In Advances in Neural Information Processing Systems,

Vol. 33, pp. 16857–16867.

External Links: 2004.09297,

Link

Cited by: Appendix B.

Stouffer et al. (1949)

S. A. Stouffer et al.

The american soldier: adjustment during army life.

Studies in Social Psychology in World War II, Vol. 1, Princeton University Press.

Cited by: Appendix C.

Truong et al. (2020)

C. Truong, L. Oudre, and N. Vayatis

Selective review of offline change point detection methods.

Signal Processing 167, pp. 107299.

External Links: Document

Cited by: Appendix C,

§2.

Wang et al. (2020)

W. Wang, F. Wei, L. Dong, H. Bao, N. Yang, and M. Zhou

MiniLM: deep self-attention distillation for task-agnostic compression of pre-trained transformers.

In Advances in Neural Information Processing Systems,

Vol. 33, pp. 5776–5788.

External Links: 2002.10957,

Link

Cited by: Appendix B.

Whitlock (2005)

M. C. Whitlock

Combining probability from independent tests: the weighted Z-method is superior to Fisher’s approach.

Journal of Evolutionary Biology 18 (5), pp. 1368–1373.

External Links: Document

Cited by: Appendix C.

Wilcoxon (1945)

F. Wilcoxon

Individual comparisons by ranking methods.

Biometrics Bulletin 1 (6), pp. 80–83.

External Links: Document

Cited by: Appendix C.

Wu et al. (2024)

C. Wu, Z. R. Tam, C. Lin, Y. Chen, and H. Lee

StreamBench: towards benchmarking continuous improvement of language agents.

In Advances in Neural Information Processing Systems 37: Datasets and Benchmarks Track (NeurIPS 2024),

External Links: 2406.08747,

Link

Cited by: §1,

§1.

Wu et al. (2026)

Z. Wu, H. Zhang, F. Lin, W. Xu, X. Xu, Y. Chen, H. P. Zou, S. Chen, W. Zhang, X. Liu, P. S. Yu, and H. Wang

GAM: hierarchical graph-based agentic memory for LLM agents.

Note: 18 pages, 6 figures

External Links: 2604.12285,

Document,

Link

Cited by: §1.

Xu et al. (2025)

W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang

A-Mem: agentic memory for LLM agents.

In Advances in Neural Information Processing Systems 38 (NeurIPS 2025),

External Links: 2502.12110,

Link

Cited by: §1.

Zahn et al. (2026)

O. Zahn, M. Beton, and S. Chana

Attention is not retention: the orthogonality constraint in infinite-context architectures.

Note: 32 pages, 7 figures

External Links: 2601.15313,

Document,

Link

Cited by: §1.

Zhang et al. (2026a)

D. Zhang, Y. Lin, Z. Wu, Y. Sun, B. Li, D. Li, and H. Peng

Memory-Collapse-Eval: code and data for Useful Memories Become Faulty When Continuously Updated by LLMs.

Note: GitHub repository, commit adf347f67a81a19fc71d2529d09108c71a1f9712, 15 August 2026Code under MIT License; data under CC BY 4.0

External Links: Link

Cited by: Appendix A,

Appendix F,

§1,

§2.

Zhang et al. (2026b)

D. Zhang, Y. Lin, Z. Wu, Y. Sun, B. Li, D. Li, and H. Peng

Useful memories become faulty when continuously updated by LLMs.

External Links: 2605.12978,

Document,

Link

Cited by: §1.

### S16 · Released corpus and analysis freeze.

[原文定位](https://arxiv.org/html/2611.33184v1#A1.SS0.SSS0.Px1)

The snapshot analysis uses the release accompanying [Zhang et al., 2026a].

The release contains 805 snapshots from 154 memory-building series. We fixed the item-extraction

rules, metric definitions, degradation directions, exclusion rules, and inferential procedure

before loading checkpoint-level accuracy. The structural metrics were then computed and committed

before they were joined to accuracy. This is partial blinding: the previously published headline

phenomenon was known, but the checkpoint-level accuracy curves were not used to select the

statistics or their directions.

### S17 · Units.

[原文定位](https://arxiv.org/html/2611.33184v1#A1.SS0.SSS0.Px2)

The released field checkpoint_n records the number of memory-building tasks presented to

the agent. We call this quantity a stream step; it is also a memory-update opportunity, but

not necessarily one newly stored item. A checkpoint pairs the memory snapshot saved at a stream

step with accuracy on the corresponding fixed held-out task set. Ordered checkpoints from one

memory build form a structural series, and the matching held-out evaluations form an accuracy

series. All reported leads use stream steps:

\Delta_{s}=N_{\mathrm{acc}}-N_{s},

(2)

where N_{s} is the first structural turn in the prespecified direction and N_{\mathrm{acc}} is

the accuracy reference. Thus, \Delta_{s}>0 means that the structural statistic changed first.

Table 2: Coverage of the released snapshot corpus. The final column gives the number of secondary

nearest-neighbour lead pairings and makes the concentration of timing evidence explicit. The two

ARC-AGI settings are part of the descriptive corpus but do not enter paired lead tests.

Setting

Snapshots

Build series

Methods

NN pairings

ALFWorld

48

15

8

2

AppWorld

213

37

9

22

ARC-AGI, 200-task stream

24

8

1

0

ARC-AGI, self-evaluation

14

3

1

0

ScienceWorld

55

10

10

4

WebShop

451

81

9

23

Total

805

154

13

51

### S18 · Accuracy joins and exclusions.

[原文定位](https://arxiv.org/html/2611.33184v1#A1.SS0.SSS0.Px3)

The accuracy archive contains 54,771 valid held-out task outcomes. The mapping from memory builds

to evaluated arms contains 130 rows: 112 exact mappings, nine mappings recovered from released cell

names, five from archived rendered prompts, and four inferred from the release structure. After the

prespecified length and availability rules, 82 series contain both an eligible structural trace and

a matched accuracy trace. The exclusion log separately records 116 accuracy series with no archived

memory snapshots and 68 structural build series with no evaluated arm.

### S19 · Stored items and embeddings.

[原文定位](https://arxiv.org/html/2611.33184v1#A2.SS0.SSS0.Px1)

Table 3 states the deterministic unit extracted from each memory format.

Where a snapshot stores the MiniLM vector used by the method, we use that vector without

modification. Text-only formats are embedded with

sentence-transformers/all-MiniLM-L6-v2; the model’s 256-wordpiece truncation is retained.

We recompute universal geometry statistics with

sentence-transformers/all-mpnet-base-v2 as an encoder robustness check

[Wang et al., 2020, Song et al., 2020, Reimers and Gurevych, 2019].

Table 3: Deterministic item extraction for the 13 released memory methods. “Stored” means that

the primary analysis uses the vector archived by the method. Native links occur in 85 snapshots;

all other graph analyses use explicitly labelled derived k -nearest-neighbour graphs.

Method

Extracted item

Primary vector

Native links

ACE

one tagged rule line

MiniLM

none

A-MEM

one content entry

stored

16 snapshots

AWM

one workflow block

MiniLM

none

Dynamic Cheatsheet

one markdown rule

MiniLM

none

ExpeL

one playbook rule

MiniLM

none

LangMem

one text entry

stored

none

Letta

one nonempty task-note line

MiniLM

none

mem0

one memory entry

stored

32 snapshots

MEMP

task description and script

stored

none

ProPlay

one textual node

stored

37 snapshots

Raw memory

one trajectory

MiniLM

none

ReasoningBank

one experience, queried by its key

stored

none

Strategy buffer

one strategy string

MiniLM

none

### S20 · Registered structural family.

[原文定位](https://arxiv.org/html/2611.33184v1#A2.SS0.SSS0.Px2)

Geometry is computed exactly for stores with at least five items. Pairwise statistics use the

cosine distribution over all unordered item pairs. The near-duplicate statistics are fractions of

items having at least one neighbour above the stated threshold, not fractions of item pairs.

Retrieval statistics replay 50–90 fixed held-out queries through the archived retrieval rule and

are undefined when a method inserts its complete store. The query sets are smaller than the planned

minimum of 200 because additional held-out queries could not be generated without the live

environments. Native graph statistics use method-created links. Otherwise, we form the undirected

union of a cosine k -nearest-neighbour graph with k=10 and report k\in\{5,20\} only as a

sensitivity analysis. Total store tokens are recomputed for every snapshot with

o200k_base so that size is measured consistently across backends.

Table 4: The 14 prespecified structural statistics. The arrow is the direction registered as

degradation. Statistics evaluated on multiple retrieval or graph representations produce separate

rows in the multiple-testing family. Stored-item and token counts are size controls outside this

family.

Family

Statistic and direction

Interpretation

Geometry

mean similarity \rho\ \uparrow

global semantic density

90th/99th-percentile similarity \uparrow

upper-tail crowding

near-duplicate item fraction at .90/.95\ \uparrow

locally redundant items

effective rank \downarrow

loss of embedding spread

mean nearest-neighbour distance \downarrow

local crowding

Retrieval

probe-set overlap \uparrow

repeated selection of the same items

normalized retrieval entropy \downarrow

concentrated selection

retrieval-frequency Gini \uparrow

concentrated selection

top-to- k retrieval margin \downarrow

reduced score separation

Graph

top-hub endpoint share \uparrow

hub concentration

degree Gini \uparrow

degree concentration

edge density \uparrow

registered connectivity direction

### S21 · Primary and secondary locators.

[原文定位](https://arxiv.org/html/2611.33184v1#A3.SS0.SSS0.Px1)

We fit PELT with squared-error loss, min_size=1, and jump=1

[Killick et al., 2012, Truong et al., 2020]. For a series of length n , the fixed penalty is

2\hat{\sigma}^{2}\log n , where \hat{\sigma} is estimated from the median absolute deviation of first

differences and falls back to their sample standard deviation. Constant series have no turn. The

primary analysis applies this procedure independently to accuracy and each structural statistic,

then selects the first turn in the registered direction. The secondary analysis retains the

structural PELT turn but replaces the accuracy turn by the checkpoint immediately after the first

observed raw-accuracy maximum. If the first maximum is the final checkpoint, the secondary reference

is undefined. The secondary analysis therefore asks whether structure changes before a post-peak

checkpoint; it is not a second estimate of the primary accuracy change point.

### S22 · Tests, multiplicity, and uncertainty.

[原文定位](https://arxiv.org/html/2611.33184v1#A3.SS0.SSS0.Px2)

For each statistic–representation row, we apply a one-sided Wilcoxon signed-rank test of positive

lead within each environment and combine environment-level evidence using Stouffer’s method with

weights proportional to the square root of the number of pairs

[Wilcoxon, 1945, Stouffer and others, 1949, Whitlock, 2005]. The primary MiniLM family

contains 28 statistic–representation rows. Benjamini–Hochberg correction is applied across that

family at q<0.05 , with Benjamini–Yekutieli reported as a dependence-robust sensitivity analysis

[Benjamini and Hochberg, 1995, Benjamini and Yekutieli, 2001]. The registered claim requires a corrected

positive lead and requires \rho to remain informative relative to the size controls. Confidence

intervals in the main table use 10,000 bootstrap resamples stratified by environment with seed

20260824. Because leads are discrete and frequently tied, we also report distribution-free

sign-test intervals in Table 7.

### S23 · Forecasting models.

[原文定位](https://arxiv.org/html/2611.33184v1#A3.SS0.SSS0.Px3)

At checkpoint t , the prediction target is whether accuracy falls below the matched no-memory

baseline at any of the next h\in\{1,2,5\} checkpoints. The 40 predictors comprise the current

structural measurements, their first differences, and log item and token counts; current and past

accuracy are excluded by an enforced feature allowlist. The primary model is L2-regularized logistic

regression with C=1 , balanced class weights, and 5,000 maximum iterations. Its preprocessing uses

training-fold median imputation with missingness indicators followed by standardization. The

secondary histogram gradient-boosting model handles missing values natively

[Pedregosa et al., 2011]. We use grouped folds that hold out complete environments, released

experimental arms, or memory methods. The main text reports pooled out-of-fold AUROC; macro AUROC is

also retained because pooled and fold-averaged values can differ under grouped evaluation

[Forman and Scholz, 2010]. Significance is assessed with 1,000 within-fold label permutations

[Ojala and Garriga, 2010, Hanley and McNeil, 1982].

### S24 · Frozen prospective test.

[原文定位](https://arxiv.org/html/2611.33184v1#A3.SS0.SSS0.Px4)

For each model and horizon, we refit the registered model once on all eligible released-corpus rows,

fix its feature order and Phase-2 decision threshold, and apply it to PropWorld without refitting,

recalibration, or threshold selection. Retrieval features are wholly unavailable in PropWorld and

remain missing; the frozen Phase-2 missing-value treatment is used. The reported 56.9% false-alarm

rate and 18% detection rate pool two classifiers and three horizons.

### S25 · Appendix D PropWorld long-horizon protocol

[原文定位](https://arxiv.org/html/2611.33184v1#A4)

Each PropWorld stream contains 5,000 sequential crafting tasks. Verified solutions are supplied to

the memory-building stage, and the unchanged agent is evaluated on the same 50 held-out tasks every

250 stream steps. We use seed 1 and one task ordering. The five policies in

Table 5 were run with Qwen3-32B and gpt-5.4-mini. The first four are

controls or size-limited policies. The fifth is an accumulating whole-store adapter.

Table 5: PropWorld memory policies. The accumulating adapter uses ReasoningBank’s writing format but

does not use its published top- k retrieval. It is therefore a prompt-capacity diagnostic, not a

replication of ReasoningBank retrieval.

Policy

Bound

Evaluation-time use

No memory

empty

no memory block

Verbatim window

40 entries

most recent trajectories

Trajectory hints

family capped

capped procedural hints

Dynamic Cheatsheet

fixed budget

rewritten cheatsheet

Accumulating adapter

none

complete accumulated store

### S26 · Capacity accounting.

[原文定位](https://arxiv.org/html/2611.33184v1#A4.SS0.SSS0.Px1)

In the gpt-5.4-mini accumulating run, accuracy is 0.04 – 0.08 through stream

step 2,000 and zero at every checkpoint from 2,250 onward. The store grows from 470 to 9,677 items

and from 31.0k to 650.7k injected memory tokens. The complete injected memory block contains 258,952

tokens at the last nonzero checkpoint and 291,064 at the first zero checkpoint, bracketing the

verified 272,000-token input limit. The logs contain 2,400 context-overflow rejections in addition

to 6,600 successful generations; rejected evaluation calls are scored as failures. A line fitted to

token growth at the first two checkpoints predicts a crossing at stream step 2,055, while linear

interpolation around the observed crossing gives 2,102, an error of 2.2%. The Qwen3-32B

accumulating run shows the same persistent zero-success outcome. The end-to-end mechanism is

established by the GPT token and error logs.

### S27 · E.1 Registered primary test

[原文定位](https://arxiv.org/html/2611.33184v1#A5.SS1)

Table 6 reports the two rows needed to interpret the registered decision. The

nearest-neighbour result is suggestive before correction but does not meet the family-wise

criterion. The named primary statistic \rho has zero median lead. Depending on the statistic,

PELT locates both turns in only 0–18 series, so the null decision should not be read as proof that

every structural effect is exactly zero.

Table 6: Registered primary PELT analysis. Leads are in stream steps. The confidence interval is the

environment-stratified bootstrap interval. No row in the registered family passes BH correction.

Statistic

n

Median

95% CI

p

q_{\mathrm{BH}}

q_{\mathrm{BY}}

Nearest-neighbour distance

18

+50

[17,96]

0.0053

0.105

0.379

Mean pairwise similarity \rho

7

0

[0,120]

0.500

0.588

1.000

### S28 · E.2 Complete secondary survivor summary

[原文定位](https://arxiv.org/html/2611.33184v1#A5.SS2)

Nineteen statistic–representation rows, corresponding to nine distinct statistics, pass BH under

the secondary post-peak reference. Table 7 groups repeated representations to

avoid presenting one conceptual statistic as several independent discoveries. Eleven of the 19 rows

also pass BY. Thirteen have distribution-free intervals that exclude zero. In five rows, the

bootstrap interval excludes zero while the distribution-free interval does not; one additional row

includes zero under both interval procedures.

Table 7: All nine distinct statistics represented among the 19 BH-surviving rows in the secondary

analysis. “Rows” counts representations, n is the range of paired series, and “exact” is the

number whose distribution-free interval excludes zero. The kNN graphs are derived.

Statistic

Representation

Rows

n

Median lead

q_{\mathrm{BH}}

BY / exact

Nearest-neighbour distance

geometry

1

51

+50

2.0\!\times\!10^{-5}

1 / 1

Degree Gini

derived kNN 5,10,20

3

39–42

+50

.0066 – .0082

3 / 1

99th-percentile similarity

geometry

1

25

+75

.0082

1 / 1

Retrieval entropy

three probe renders

3

9–13

+92 – +100

.0106 – .0439

1 / 3

Retrieval Gini

three probe renders

3

9–13

+92 – +100

.0106

3 / 3

Edge density

derived kNN 5,10,20

3

11

+98

.0106 – .0153

1 / 1

Near-duplicate fraction, .95

geometry

1

20

+94

.0106

1 / 0

Retrieval margin

three probe renders

3

5–9

+96 – +100

.0281 – .0444

0 / 3

Near-duplicate fraction, .90

geometry

1

26

+50

.0308

0 / 0

The evidence is concentrated in AppWorld and WebShop. For nearest-neighbour distance, they supply

45 of 51 pairings, compared with four from ScienceWorld, two from ALFWorld, and none from the two

ARC-AGI settings. Store size changes early under the same secondary reference: item count and token

count each have a median lead of +50 stream steps. In the 11 series with both turns, \rho turns a

median of 50 stream steps later than item count (paired two-sided p=0.016 ).

### S29 · E.3 Forecasting across all horizons

[原文定位](https://arxiv.org/html/2611.33184v1#A5.SS3)

Table 8: Pooled out-of-fold AUROC across all forecast horizons. Geometry and log item count use the

primary logistic model. “All, HGB” is the secondary classifier with all features. The permutation

null is computed within folds and need not equal exactly 0.5 . The main text reports the h=2 rows.

h

Held-out group

Geometry

Log item count

All, HGB

1

environment

.621

.648

.511

1

experimental arm

.659

.666

.623

1

memory method

.638

.665

.495

2

environment

.613

.642

.544

2

experimental arm

.678

.662

.678

2

memory method

.650

.663

.531

5

environment

.620

.639

.497

5

experimental arm

.680

.655

.660

5

memory method

.651

.663

.473

At strict method holdout, the all-feature HGB permutation p -values are 0.871 , 0.545 , and

0.557 for h=1,2,5 , respectively. The secondary local-crowding pattern therefore does not yield

reliable transfer to unseen memory designs.

Table 9: Prospective PropWorld decisions at the frozen Phase-2 threshold. Each checkpoint state

contributes one decision for each model and horizon. The post-failure rows are the 12 GPT checkpoints

where context-limit rejections make recorded success zero.

Decision pool

False alarms on 80 bounded states

Detections on 12 post-failure states

Both models, three horizons

273/480 (56.9%)

13/72 (18%)

Logistic regression

168/240 (70.0%)

0/36 (0%)

Histogram gradient boosting

105/240 (43.8%)

13/36 (36.1%)

### S30 · E.4 Robustness and corroborating analyses

[原文定位](https://arxiv.org/html/2611.33184v1#A5.SS4)

Repeating universal geometry under MPNet preserves the key distinction: \rho retains zero median

lead under the secondary locator, nearest-neighbour distance retains a +50 median lead, and no

primary PELT row survives correction under either encoder. Retrieval metrics are tied to the

archived retrieval representation and are not an independent encoder replication. Across a grid of

13 PELT penalty multipliers and three accuracy references, \rho is significant in none of the 39

settings, even before BH multiplicity correction.

Two prespecified secondary analyses also fail to strengthen the warning claim. A random-intercept

model of lead by environment gives a best one-sided p=0.565 among nonsingular geometry and graph

fits at the post-peak reference, while the size controls reach p=1.9\times 10^{-10} . A separate

cross-correlation analysis of first differences includes 108 series: the peak lag is negative in

63.0%, zero in 6.5%, and positive in 30.6%, so accuracy more often moves first. Because these

series are short and the lag distribution is concentrated at interior values, this is corroboration

rather than a primary test.

### S31 · E.5 Memory-method-specific analyses

[原文定位](https://arxiv.org/html/2611.33184v1#A5.SS5)

Pooling memory methods may conceal design-specific warnings. In an exploratory follow-up conducted after the registered analyses, we evaluated h=2 forecasts on 74 series (274 checkpoints, 107 positive labels), holding out one complete series at a time. Positive labels indicate accuracy below the matched no-memory baseline within the next two checkpoints. We compare pooled out-of-fold AUROC against 1,000 label permutations within each series. This preserves differences in failure prevalence across series, so the null need not equal 0.5.

Table 10 compares pooled models, models with method identity, and models trained on ACE alone. ACE was the only method meeting a minimum of 10 series and 10 positive checkpoints, and the only method with sufficiently populated metadata. Metadata features were specified before fitting. No model significantly exceeds its permutation null (all two-sided p\geq 0.18 ). Adding method identity provides no established improvement. For ACE, adding metadata yields an uncertain AUROC gain of +0.028 (95% CI [-0.009,0.084] ), and the full ACE model does not outperform the pooled model evaluated on the same ACE series.

Table 10: Exploratory forecasting at h=2 . Standard inputs are the 40 predictors in Appendix C; metadata comprises method-specific attributes such as usage counters and record ages. The null mean is the average AUROC across 1,000 within-series label

permutations; the two-sided p -value assesses how unusual the observed

AUROC is under this null.

Inputs

AUROC

Null mean

p

Pooled models: all eligible methods

Stream position + store size

0.633

0.624

0.46

Standard predictors

0.687

0.686

0.89

Standard predictors + method identity

0.662

0.644

0.22

Method-specific models: ACE only

Stream position + store size

0.658

0.704

0.20

Standard predictors

0.674

0.647

0.43

Metadata only

0.622

0.652

0.34

Standard predictors + metadata

0.702

0.645

0.18

Lowering the minimum to eight series admits LangMem, mem0, and Letta, whose method-specific models score below the pooled model. Across 30 random subsets matched in training size, pooled AUROC ranges include every method-specific score. These analyses therefore establish no method-specific forecasting advantage on these methods, while the limited samples leave such signals unresolved for less-represented methods.

### S32 · Appendix F Reproducibility and assets

[原文定位](https://arxiv.org/html/2611.33184v1#A6)

The offline analysis uses Python 3.12.10, with package versions frozen in the released environment

file. Stochastic analyses use seed 20260824; the PropWorld streams use seed 1. The snapshot pipeline

can be reproduced on CPU; GPU acceleration was used only for the original embedding pass and is not

required when cached embeddings are supplied. PropWorld itself is a CPU environment, but its agent

and memory updates require access to the named hosted backbones and paid inference. The released

Memory-Collapse-Eval code is MIT-licensed and its result data are CC BY 4.0

[Zhang et al., 2026a].
