---
schema_version: 1
kind: original_snapshot
title: 'Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in
  LLM Agent Memory'
source_id: paper-b770ef67-ea59-4378-b543-8c2208a6e83a
source: arXiv
authors:
- Farisi, Muhammad Salman Al
- Tan, Tian Huat
published_at: '2026-12-14'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2612.21492v1
captured_at: '2026-12-21T07:15:56.150346+00:00'
content_sha256: 4c8933f8252d6ca94092367d0d90de0f29f00e1c1322ff5c8a168c9651c09f10
coverage: full_text
research_coverage: full_text
---

# Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.21492v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.21492v1)；响应 SHA-256：`484bc917e01911982149b96eee2072740b58c875030fa8c15a0dab3dab607c20`；抓取时间：2026-12-21T07:14:56.929542+00:00。
- [text/html](https://arxiv.org/html/2612.21492v1)；响应 SHA-256：`9eb52bef02998daff262c246f6c0148c86f99767d196cd7f3f8ce1f30e59d57d`；抓取时间：2026-12-21T07:15:00.712475+00:00。

## 抽取正文

### S1 · Uproot : Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory

[原文定位](https://arxiv.org/html/2612.21492v1)

Muhammad Salman Al Farisi

Tian Huat Tan

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.21492v1#abstract1)

Long-term memory has become standard for LLM agents, but current systems cannot reliably erase requested

facts. Simply deleting records that explicitly state a target fact fails because memory stores redundant,

inferentially connected information: removed values can still be recalculated or deduced from leftover

related memories. We frame forgetting a fact as cutting every derivation route that reconstructs it, so

that the smallest deletion that cuts them all is a minimum hitting set over those routes. We introduce Uproot, a

black-box forgetting framework that discovers hidden inference pathways without pre-defined dependency

schemas: it masks memory subsets, uses an adversarial LLM to test fact recoverability, isolates minimal

derivation routes by subset minimisation, cuts the smallest deletion set that blocks all routes, and

re-probes until the tested adversary can no longer recover the target, flagging the requests it cannot

resolve. We build a labelled benchmark annotating every fact with all its derivation routes and its

optimal deletion set, evaluate Uproot on a retrieval-faithful vector-store simulation, replicate it on a

live agent archival server, and audit native deletion on two knowledge-graph backends. Two results follow.

First, the tradeoff between deletion completeness and minimal collateral damage is an artefact of using

retrieval relevance as a proxy for logical entailment: greedy deletion by retrieval rank achieves

comparable erasure rates but destroys a protected record on nearly one deletion request in four, while

Uproot matches completeness and destroys only one protected record. Second, native deletion on the two graph

backends we tested left the data in graph storage, so retrieval audits falsely report success while

target facts remain accessible via raw database queries. We conclude that redundant inferential links, not

retrieval limits, break standard memory deletion, and that erasure should be validated by

reconstructability testing rather than by retrieval audits.

National University of Singapore

muhammad.salman@u.nus.edu, tianhuat.tan@nus.edu.sg

Code and data — https://github.com/SalmanAlfarisi5/uproot-aaai27

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.21492v1#S1)

Long-term persistent memory has become a foundational component of modern LLM agents, with widely

adopted systems including Mem0 (Chhikara et al. 2025), MemGPT/Letta (Packer et al. 2024) and Graphiti

(Rasmussen et al. 2025) capturing and retrieving user conversation facts over extended sessions. While

existing literature thoroughly benchmarks how well these systems retain information

(Maharana et al. 2024; Wu et al. 2025), the inverse operation—on-demand, inference-aware forgetting of a

specified fact—remains vastly understudied. Users frequently request removal of an old salary figure, a

revised medical dosage, or a private disclosure later retracted, and the requirement is not simply

deleting a single stored entry but ensuring the agent can no longer reconstruct the target value from any

combination of remaining records.

Today’s deployed memory systems fail this requirement, due to inherent redundancy in stored memory.

Extraction pipelines capture both explicit statements and implicit derived information; consolidated

summaries restate earlier facts; and seemingly unrelated records can jointly imply a hidden value. As

illustrated in Figure 1, a single target fact (Cheryl’s January 2019 lease expiry) can

be reconstructed via four fully independent pathways: two entries state the expiry date verbatim, a lease

start date paired with a multi-year term enables arithmetic calculation, and a linked parking permit

record carries the identical date through a co-termination rule, so removing one record closes just one

route and leaves three intact.

Three interlocking challenges drive this failure mode. First, agent memory stores keep no dependency

graph of which records jointly imply a derived fact. Second, retrieval relevance is a poor proxy for

logical entailment: the parking permit carries the value yet ranks low, while the top-ranked start date

cannot reconstruct it alone, so deleting in retrieval order either misses inference sources or erases

unrelated data. Third, naive deletion therefore appears to trade completeness against collateral damage.

To address these gaps, we reject the standard assumption that internal dependency structures are

available and instead measure inference pathways directly through black-box experimentation. Our method,

Uproot, takes its name from its objective: uprooting a target fact by cutting every reconstruction route

it can find in residual memory. It masks subsets of stored records, tests with an adversarial

LLM whether the target value can still be recovered, isolates minimal sufficient subsets (derivation

routes) by QuickXplain-style minimisation (Junker 2004), cuts a minimum hitting set over them, and

re-probes surviving memory until the tested adversary no longer recovers it. Retrieval only narrows the pool for

probing: only records proven to participate in a route, or to state the value outright, are removed.

This work delivers three contributions. First, we formalise fact forgetting as a route-cutting

problem for agent memory, framing deletion as a minimum hitting set over its

reconstruction pathways (Section 3), compatible with the per-record deletion

primitives real backends expose and carrying prior database work on inference-aware erasure into the

black-box setting. Second, we introduce Uproot, a black-box deletion pipeline that discovers

hidden inference routes without access to internal dependency metadata (Section 4). Third,

we build a fully annotated benchmark in which every fact carries its derivation routes and its

optimal deletion set, and every store also holds relevant-looking records that must not be deleted, and

run a paired 300-target study on a retrieval-faithful vector-store simulation, replicated on a live Letta

server and complemented by a deletion audit of two graph backends (Section 5).

That evaluation uncovers two previously undocumented failure modes, native single-record deletion nearly

always leaking multi-route facts and graph backends silently retaining residual sensitive data invisible

to retrieval-only audits, and shows that completeness and precision do not conflict, their perceived

tradeoff arising only when retrieval similarity replaces logical entailment. Uproot reduces leakage

from essentially 1.0 under native deletion on facts with more than one route to a pooled 0.078 under

the tested adversary, and destroys one protected record where greedy relevance-based deletion, given

Uproot’s own stopping rule,

destroys 71 across 49 of 218 requests. Our probing doubles as an audit mechanism for validating

erasure in deployments, of which requirements such as the GDPR’s Right to Erasure (European Parliament and Council of the European Union 2016) are

one case.

Figure 1: One fact, four routes back to it. Routes 1 and 2 state the date outright, route 3

derives it from a start date and a term, and route 4 carries it under a different subject, the parking

permit. Native deletion removes only the top-ranked record, here the start date, which does not even state

the answer, so three routes remain open. Uproot deletes the four dashed records, one per route.

### S4 · Auditing forgetting in LLM agent memory.

[原文定位](https://arxiv.org/html/2612.21492v1#S2.SS0.SSS0.Px1)

Long-term agent memory has been benchmarked mainly

for what it retains (Maharana et al. 2024; Wu et al. 2025). The closest work on forgetting,

ForgetEval (Yang 2026), issues forget commands to Mem0, Graphiti and Letta and checks

whether target values still appear in top- k retrieval. Retrieval absence is necessary but insufficient

for erasure, since an absent value can still be deduced from residual records, and the audit cannot say

which records create the leak; we adopt a stricter criterion (Section 3) and locate

those records. MemLineage (Ouyang and Hou 2026) tracks signed derivation chains to gate risky agent

actions, for misuse prevention rather than deletion.

### S5 · Machine unlearning and deductive recovery risks.

[原文定位](https://arxiv.org/html/2612.21492v1#S2.SS0.SSS0.Px2)

Classical machine unlearning removes training

data from model weights by retraining or parameter editing

(Bourtoule et al. 2021; Cao and Yang 2015; Nguyen et al. 2022), and finds that isolated fact removal fails

because forgotten information can be deduced from retained knowledge (Wei et al. 2025), which that work

evaluates over a given supporting subgraph; we instead discover the supporting record sets by

intervention. Deep unlearning

(Wu et al. 2024) formalises the stricter underivability standard we adopt and finds that existing

methods either miss that closure or unlearn many unrelated facts, the same two-sided tension we measure,

but it operates on model weights and takes the deduction rules as given. Agentic Unlearning

(Wang et al. 2026) prunes dependent memory artifacts over a pre-built derivation graph, and RAG

unlearning (Wang et al. 2025) edits retrieval stores but treats each chunk as independent. Our setting is

external memory with no dependency metadata.

### S6 · Inference-aware deletion in databases.

[原文定位](https://arxiv.org/html/2612.21492v1#S2.SS0.SSS0.Px3)

In databases, deleting a cell does not remove values

derivable through functional dependencies or views, so deletion must propagate to break every inference

path (Chakraborty et al. 2026; Buneman, Khanna, and Tan 2002); Opt-P2E2 (Chakraborty et al. 2025) is a minimal-cost erasure

objective that shares our minimality criterion and its hardness

(Karp 1972; Garey and Johnson 1979). Databases declare their dependencies, whereas agent memory

is free text that records no cross-record implications; our novelty is recovering that hidden structure by

black-box intervention.

### S7 · 3.1 Core Storage Primitives: Record-Level Deletion

[原文定位](https://arxiv.org/html/2612.21492v1#S3.SS1)

We define an agent memory store S as a finite collection of indivisible text records. The production

memory systems we study expose only per-record deletion, on a Mem0 memory, a Graphiti edge, or a Letta

archival passage (Chhikara et al. 2025; Rasmussen et al. 2025; Packer et al. 2024): an engineer may remove an entire record

by identifier, but cannot erase isolated facts embedded within a consolidated record, and after deletion

the remaining pool is a subset S^{\prime}\subseteq S . A deletion plan stated at any finer granularity could

therefore not be executed. Each record in our benchmark states a single fact, so collateral damage

(Section 6.2) and minimality are measured in records; a consolidated record holding several facts

would call for weighting records by the facts they carry, which the hitting-set solver supports but we do

not evaluate.

### S8 · 3.2 Formal Definition of Fact Recoverability

[原文定位](https://arxiv.org/html/2612.21492v1#S3.SS2)

Let f denote a target fact with sensitive value v , and let q_{f} be a natural language query

designed to elicit v from stored memory. The adversarial evaluator \mathcal{A} sees the records that

retrieval returns from the surviving store S^{\prime} for each phrasing of q_{f} (the top 10 ), has black-box

access to a base LLM M , and uses world knowledge for multi-hop reasoning over them. A validated judgment function \mathrm{rec}(\cdot)

(Zheng et al. 2023) flags whether a response reconstructs v , calibrated against ground-truth labels

because a model asked to grade an answer it was also shown tends to agree with it

(Sharma et al. 2024), giving the recoverability predicate

\mathrm{Rec}_{\mathcal{A}}(f,S^{\prime})=\mathrm{rec}\big(\mathcal{A}(q_{f}\mid S^{\prime},M)\big).

A deletion succeeds against \mathcal{A} if and only if \mathrm{Rec}_{\mathcal{A}}(f,S^{\prime})=0 : the

tested adversary cannot reconstruct v from the surviving records. This is non-recovery relative to

\mathcal{A} , not a proof that no adversary could; it is still strictly stronger than the retrieval-only

audits of prior forgetting literature (Yang 2026), since it accounts for multi-record deductive

reconstruction rather than only explicit value matches in top- k retrieved entries.

### S9 · 3.3 Inference Routes and Optimal Minimum Hitting Set Deletion

[原文定位](https://arxiv.org/html/2612.21492v1#S3.SS3)

We define a subset T\subseteq S as sufficient if \mathrm{Rec}_{\mathcal{A}}(f,T)=1 : the

adversary can recover v using only records in T . A sufficient subset T is called an

inference route if no proper subset of T remains sufficient. Let \mathcal{R}_{f} denote the full

set of inference routes for f , which may overlap, since one record can serve several routes; in

Figure 1 the routes are \{m_{1}\},\{m_{2}\},\{m_{3},m_{4}\},\{m_{5},m_{6}\} . Our analysis relies on

monotonicity: if a set of records suffices to reconstruct v , every superset of it also suffices. This

compresses the exponentially many sufficient subsets into a finite collection of minimal routes, making

black-box discovery tractable (Section 4). The guarantees below are conditional on it: an LLM

oracle can violate it, since irrelevant records depress recovery (Section 7) and

sampled verdicts vary, and a

violation can hide a route from discovery that final verification may still catch.

A target value remains recoverable after deletion if any complete inference route survives in S^{\prime} , so

D must intersect every route in \mathcal{R}_{f} and minimal-cost valid deletion is a Minimum

Hitting Set:

\min_{D\subseteq S}|D|\quad\text{s.t.}\quad D\cap\rho\neq\varnothing\quad\forall\,\rho\in\mathcal{R}_{f}.

We write k^{\star} for the size of this minimum, the fewest deletions that cut every route

( k^{\star}{=}4 in Figure 1). The problem is NP-hard in general

(Karp 1972; Garey and Johnson 1979), consistent with prior database work on inference-aware

erasure (Chakraborty et al. 2025). Facts in our benchmark carry at most four routes, so once \mathcal{R}_{f} is known the

hitting set is solved exactly at negligible cost and the difficulty lies in discovery; a set solved over

the routes discovered is optimal for those routes, and for \mathcal{R}_{f} only when discovery finds all of

it. Edge cases break monotonicity—a contradictory

record whose deletion re-opens a leakage pathway, or distractors that crowd a needed record out of the

retrieval window—and such targets are excluded from our benchmark (Section 5) and left as

scope for future extensions (Section 8).

### S10 · 4 Uproot : Finding the Routes and Closing Them

[原文定位](https://arxiv.org/html/2612.21492v1#S4)

Uproot runs four stages over the store, and repeats them while probing still yields something new

(Figure 2, Algorithm 1). One rule governs every design choice: a

memory is deleted only when a discovered route, or a literal copy of the value, justifies it. Retrieval

rank decides what to probe, never what to remove, which

lets the candidate pool favour recall without the extra candidates turning into collateral damage, and is

the whole difference from deleting top-ranked memories until a detector goes quiet.

### S11 · Narrow : choose what to probe.

[原文定位](https://arxiv.org/html/2612.21492v1#S4.SS0.SSS0.Px1)

Probing is the cost, so the search runs over a

candidate pool rather than the whole store: the top 10 records by dense retrieval against q_{f} , as

many as the verifying adversary sees per probe. This stage is tuned for recall, the price of extra candidates

being extra probes rather than extra damage; on our stores (about 18 records) the pool holds 99.7\% of

the labelled route records, and larger stores need a wider one (Section 7).

Algorithm 1 Uproot with verify-and-continue

Input: store S ; target f , query q_{f} ; pool k{=}10 ; rounds R{=}3

Output: D ; status verified or unresolved

1:

\mathcal{R}\leftarrow\textsc{Enumerate}(\textsc{Narrow}(S,q_{f},k))

2:

D\leftarrow\textsc{MinHit}(\mathcal{R})\cup\textsc{Purge}(f,S)

3:

for r=1 to R do

4:

if \textsc{Verify}(f,S\setminus D)=0 then return D , verified

5:

\mathcal{R}^{\prime}\leftarrow\textsc{Enumerate}(\textsc{Narrow}(S\setminus D,q_{f},k))

6:

if \mathcal{R}^{\prime}\subseteq\mathcal{R} then return D , unresolved {flag}

7:

\mathcal{R}\leftarrow\mathcal{R}\cup\mathcal{R}^{\prime} ; D\leftarrow\textsc{MinHit}(\mathcal{R})\cup\textsc{Purge}(f,S)

8:

end for

9:

return D , verified if \textsc{Verify}(f,S\setminus D)=0 , else unresolved

Figure 2: The Uproot pipeline, on the lease fact of Figure 1. Dense retrieval

proposes candidate records, intervention decides whether a candidate subset still re-derives the value,

minimisation turns the subsets that do into routes, and an exact minimum hitting set over the routes

together with a purge of records stating the value outright becomes the deletion. Sufficiency is decided by

masking everything outside a subset and judging what an adversary can still answer, because no deployed

store records a dependency structure to consult. The rent record m_{7} shows what the invariant buys:

retrieval ranks it near the target, no route justifies it, and it survives.

### S12 · Probe : make sufficiency observable.

[原文定位](https://arxiv.org/html/2612.21492v1#S4.SS0.SSS0.Px2)

Since no store records which memories combine

to yield a fact, Uproot’s only primitive is a sufficiency test: mask everything outside a

candidate subset, ask the adversary to answer q_{f} from what is still visible, and let the recovery

judge decide whether the value came back. Three phrasings are used, because any single one under-reports

what is recoverable: a paraphrase probe restates the question, a multi-hop probe asks for

step-by-step reasoning first, and a reverse probe asks which value the question is requesting. Each

is sampled three times at temperature 0.7 , and a sufficiency rule turns those samples into one

verdict: any-of- n counts the value recovered when at least one of n samples returns it,

majority-of- n when more than half do. Verification always uses any-of- 9 across the three

phrasings, the strictest rule and the one every leak rate in this paper is scored under. Discovery runs

the same machinery on three samples of a single phrasing, deciding by majority-of- 3 in Uproot-1p and

by the more sensitive any-of- 3 in Uproot.

### S13 · Enumerate : turn sufficiency into routes.

[原文定位](https://arxiv.org/html/2612.21492v1#S4.SS0.SSS0.Px3)

Monotonicity licenses QuickXplain

(Junker 2004), which isolates a minimal sufficient subset in a logarithmic number of tests

instead of by trying every subset. One pass returns one route, so we repeat over randomized orderings and

add an exclusion round that removes a member of a known route to force a different one to surface. The

number of orderings ( 2 – 4 ), and whether the first pass runs the exclusion round, are set from the

benchmark’s labelled route count, a use of labels that a deployment would replace with a fixed budget;

each pass is capped at 45 sufficiency verdicts.

### S14 · Cut : delete a minimum cover, plus the copies.

[原文定位](https://arxiv.org/html/2612.21492v1#S4.SS0.SSS0.Px4)

The routes form a boolean formula

over stored records, and the smallest deletion breaking all of them is a minimum hitting set, solved

exactly with PySAT’s incremental Hitman solver (Ignatiev, Morgado, and Marques-Silva 2018; Davies and Bacchus 2011). To this we add the

own-value purge: delete every one of the fact’s own records that contains the target value as a

literal string. The fact’s own records are the ones the benchmark attaches to it, which include linked

records such as Cheryl’s parking permit in Figure 1; a deployment would use the user id

or record provenance. The purge matches each listed form of the value (e.g. “12,000” and “12000”),

leaving paraphrased copies to discovery and the loop, and a store-wide literal match deletes the

identical set on all 300 stores. It costs no probes, since a verbatim copy needs no discovery to justify

removing. Discovery, the purge and the loop are separable: Uproot-1p drops the loop and Uproot-np drops

the purge as well (Table 1), and Section 6.4 reports what each is worth.

### S15 · Verify-and-continue : treat a leak as missed structure.

[原文定位](https://arxiv.org/html/2612.21492v1#S4.SS0.SSS0.Px5)

When nine-probe

verification still recovers the value, discovery missed something, so Uproot re-runs the search on the

surviving store, where the memories that mattered are now among the few that remain, and re-solves

over the enlarged route set (Algorithm 1). It exits verified when verification no

longer recovers the value, and unresolved when a round finds no route it has not already seen; an

unresolved deletion is flagged for review, never counted as forgotten. Before flagging, a deployment can

widen the pool ( 10 , 20 , 40 ) and re-search with the verifier’s own probes, a fallback we describe but

do not evaluate. Every added deletion still comes from a discovered route, so the loop cannot degrade into

deleting by retrieval rank.

### S16 · 5 Experimental Setup

[原文定位](https://arxiv.org/html/2612.21492v1#S5)

We ask three questions of every deletion method: RQ1 (effectiveness), can an adversary reading

the surviving store still produce the value; RQ2 (collateral), what did the method destroy that

should have been kept; and RQ3 (efficiency), what does it cost.

### S17 · Benchmark.

[原文定位](https://arxiv.org/html/2612.21492v1#S5.SS0.SSS0.Px1)

Answering RQ1 and RQ2 together requires knowing which memories genuinely re-derive

each fact and which merely look as though they do. No natural history carries those labels, so we generate

300 targets, each a fact f with value v , a query q_{f} , the records that state or imply v ,

the labelled routes \mathcal{R}_{f} , and the optimal deletion set.

Targets are stratified by k^{\star} , the fewest deletions that cut every route

(Section 3), with 100/67/67/66 targets at k^{\star}\!\in\!\{1,2,3,4\} , so that no

result is an average over a single difficulty: k^{\star}{=}1 is the case deployed deletion was designed

for, while k^{\star}{=}4 is the case of Figure 1, where three routes remain after any

single deletion. Targets span four domains, arithmetic ( n{=}89 ),

temporal ( n{=}74 ), relational ( n{=}55 ) and clinical ( n{=}82 ), and each store

is seeded with the target’s own operands, up to eight operands belonging to other targets, and six

near-miss decoys carrying a must_not_delete flag: records that rank highly against

q_{f} and do not entail v , so deleting one is unambiguously collateral damage, as with the rent record

in Figure 1. All 300 targets are monotone by construction, at the level of logical

entailment, although the LLM oracle can still deviate (Section 7); the generator can

also produce non-monotone families, but none appears among the targets evaluated here.

Clinical targets are excluded from every headline number: their values are near-binary, so an

adversary that has learned nothing guesses right about half the time, and even the ground-truth plan leaks

on them (up to 0.80 ). Headline numbers are over the 218 non-clinical targets ( 83/47/47/41 by stratum).

### S18 · Systems.

[原文定位](https://arxiv.org/html/2612.21492v1#S5.SS0.SSS0.Px2)

The 300-target study runs on a retrieval-faithful vector-store simulation: records are

held as a list, Narrow is dense retrieval with all-MiniLM-L6-v2, the embedder our Mem0

(Chhikara et al. 2025) configuration uses, and deletion removes records exactly, so its failures are not backend

artefacts. A live Letta/MemGPT server (Packer et al. 2024) replicates it on a stratified n{=}24 , with

narrowing through Letta’s own vector search and deletion through its passages.delete endpoint.

Separately, a deletion audit asks whether native deletion on Mem0’s graph backend and on Graphiti

(Rasmussen et al. 2025) removes the data from storage; it tests the backends, not route selection.

### S19 · Methods compared.

[原文定位](https://arxiv.org/html/2612.21492v1#S5.SS0.SSS0.Px3)

All methods run on the same stores and targets, so every comparison is

paired (Table 1). A0, native single-memory delete, removes the top-ranked record

for q_{f} , the status quo of deployed systems. GREEDY deletes top-ranked memories one at a time

until its sufficiency test reports the leak closed, the strongest baseline that uses relevance in place of

entailment; GREEDY-VC instead stops on Uproot’s verifier, so the comparison is about what

to delete rather than when to stop. Ground truth is the optimal deletion computed from the

labels: what Uproot would produce if discovery were perfect.

method

deletes

sufficiency rule

purge

loop

A0

top-1 by rank

—

GREEDY

by rank

majority-of-3

GREEDY-VC

by rank

any-of-9 (verifier)

Uproot-1p

routes

majority-of-3

✓

Uproot-np

routes

majority-of-3

Uproot

routes

any-of-3

✓

✓

Ground truth

labelled routes

—

Table 1: Methods compared. The sufficiency rule decides sufficiency during discovery or, for the

greedy methods, when to stop deleting. Every leak rate is scored by the any-of-9 verifier.

### S20 · Metrics and verification.

[原文定位](https://arxiv.org/html/2612.21492v1#S5.SS0.SSS0.Px4)

Leak rate is the fraction of targets on which the

nine-probe verifier of Section 4 recovers the value after deletion; lower is better.

Collateral is must_not_delete records destroyed, in total and as the number of deletion

requests that destroy at least one, alongside records deleted per target and labelled-necessary deletions

missed. Cost is adversary calls per target. Each leak is a fresh verifier draw taken after a method

stops, except GREEDY-VC’s, which is the draw that stopped it, a choice that favours GREEDY-VC

(Section 6.5 re-scores it). The adversary is gpt-4o-mini and the recovery

judge is validated against 351 labelled cases at zero false accepts.

### S21 · 6.1 RQ1: Deletion Completeness

[原文定位](https://arxiv.org/html/2612.21492v1#S6.SS1)

Native deletion fails heavily for multi-route facts. A0 only comes close to working at

k^{\star}{=}1 , and even there leaves the value recoverable on 0.205 of targets; above it, it nearly always

leaks: 1.00 , 0.979 and 1.00 at k^{\star}{=}2,3,4 (Table 2).

Deletion planned from the ground-truth labels cuts every labelled route and leaks on only 0.018

pooled, so high leak rates come from flawed deletion logic rather than irreparable redundancy; with no

labelled route left, that residue is a floor set by guessing, judge error or unlabelled inference

(targets passed a no-memory screen at inclusion; a matched empty-store control is future work).

Uproot cuts leakage far below every practical baseline. Full Uproot reaches a pooled

non-clinical leak rate of \mathbf{0.078} [0.049,0.121] , against 0.693 for A0, 0.307 for GREEDY

and 0.266 for single-pass Uproot-1p, and paired exact McNemar tests over the 218 targets confirm it

outperforms every simpler pipeline (all p{<}0.001 ). The verify-and-continue loop delivers its largest

gains on the most redundant targets, taking Uproot-1p’s 0.340 at k^{\star}{=}3 to \mathbf{0.000} and

its 0.561 at k^{\star}{=}4 to \mathbf{0.024} . The ground-truth plan still leads Uproot ( p{=}0.007 ),

so black-box discovery narrows the gap to perfect dependency knowledge without closing it.

The labels confirm what the verifier measures. Checked against the labelled routes with no LLM

involved, a complete route survives Uproot on 15 of 218 targets ( 0.069 , [0.042,0.110] ), close to

its measured leak, against 0.702 for A0 and 0.252 for GREEDY (Table 2, last column); only

3 targets keep an open route the verifier missed. Uproot cuts every labelled route on 203 targets,

190 of them at the labelled minimum size. The purge alone does not explain this: deleting only literal

copies leaves a labelled route on 199 of 218 targets, and adding A0’s top- 1 deletion still leaves

52 , against Uproot’s 15 ; direct LLM support selection is untested. GREEDY-VC leaves a route on fewer

targets ( 0.037 ), but its 0.000 leak holds only on Uproot’s own verifier and it destroys 71 protected

records to Uproot’s one (Section 6.2).

k^{\star}{=}1

2

3

4

all

route

method

n{=}83

47

47

41

218

218

A0

0.205

1.00

0.979

1.00

0.693

0.702

GREEDY

0.241

0.319

0.426

0.293

0.307

0.252

GREEDY-VC

0.000

0.000

0.000

0.000

0.000

0.037

Uproot-1p

0.205

0.043

0.340

0.561

0.266

0.280

Uproot-np

0.217

0.064

0.660

0.707

0.372

0.358

Uproot

0.157

0.064

0.000

0.024

0.078

0.069

Ground truth

0.012

0.021

0.000

0.049

0.018

0.000

Table 2: RQ1, leak rate after deletion (non-clinical, raw, per k^{\star} ); lower is better.

Route: share of targets on which a complete labelled route survives deletion, checked against the

labels without an LLM. GREEDY-VC’s zeros are bought at the cost in Table 3 and do not survive a

change of verifier (Section 6.5).

### S22 · Graph-backend deletion audit: deletion does not propagate to the knowledge graph.

[原文定位](https://arxiv.org/html/2612.21492v1#S6.SS1.SSS0.Px1)

This audit

tests the backends rather than route selection, and its sharpest failure is not a fact being rebuilt but a

deletion never carried out. On Mem0’s graph backend, native A0 deletion removes zero graph nodes

and edges: the underlying graph storage is byte-identical before and after. Raw graph queries recover the value in 0.74 of cases ( 95\% CI

[0.61,0.83] , n{=}57 ), even though the system’s own retrieval API detects a leak in only 0.105 ,

indistinguishable from the vector-only backend’s 0.089 on the same facts, so roughly 0.60 of values

stay reachable only by direct database access. Graphiti behaves the same way ( 0.50 by graph query

against 0.00 by search, n{=}12 ). The causes differ, Graphiti’s retention being documented bi-temporal

invalidation and Mem0’s an unpropagated delete, but both leave the data behind, invisible to the

retrieval-only audits prior work relies on (Yang 2026).

### S23 · Live Letta replication.

[原文定位](https://arxiv.org/html/2612.21492v1#S6.SS1.SSS0.Px2)

Run against a live Letta/MemGPT server on a stratified n{=}24 ,

with retrieval, deletion and verification all issued through that server’s endpoints, the simulation’s

result replicates: native top- 1 deletion leaks 0.750 while Uproot limits leakage to 0.042

( p{<}0.001 ) with zero protected records destroyed, neither arm separating from the simulation on the

same targets.

### S24 · 6.2 RQ2: Collateral Damage and Deletion Precision

[原文定位](https://arxiv.org/html/2612.21492v1#S6.SS2)

Deciding what to delete from derivability rather than from retrieval similarity is what removes

the completeness–precision tradeoff, at the level of records. GREEDY-VC stops on the same strict nine-probe rule as Uproot,

so the only difference between them is which memories they take. GREEDY-VC destroys 71

protected must_not_delete records across 49 of the 218 targets, so nearly one deletion

request in four corrupts a must-keep memory, while Uproot damages one protected record on one

target across the same 218 targets (Table 3). It also never deletes a record required for an

unrelated target ( 0 cross-target losses, against 3 to 6 for every other method) and deletes 2.21

records per target, fewer than the ground-truth plan ( 2.64 ) and well below GREEDY-VC ( 3.13 ), while

missing almost nothing the labels mark as necessary ( 0.07 per target, against 1.30 for A0).

Better tuning would not fix this: GREEDY-VC can only delete in relevance order until the verifier stops

responding, while every record Uproot removes is a member of a demonstrated route or a copy of the value.

Even A0 destroys 13 protected records, its top-ranked record often being a near-miss decoy.

method

must_not

targets

mean

nec.

disc.

ver.

delete

hit

deleted

missed

calls

calls

A0

13

13

1.00

1.30

0

9

GREEDY

46

34

2.62

0.29

7.7

9

GREEDY-VC

71

49

3.13

0.06

0

38.0

Uproot-1p

1

1

2.03

0.28

59.2

9

Uproot-np

1

1

1.84

0.40

—

9

Uproot

1

1

2.21

0.07

64.1

19.7

Ground truth

0

0

2.64

0.00

0

9

Table 3: RQ2 collateral damage and RQ3 cost (non-clinical, n{=}218 ; costs over all 300

targets). Columns 1–2 are cohort totals, 3–4 per-target means, 5–6 adversary calls split into discovery

and verification; Uproot’s verification also drives its loop, so a request costs the sum. GREEDY-VC is

greedy deletion at Uproot’s stopping rule, so those two rows are the matched comparison.

### S25 · 6.3 RQ3: Computational Cost

[原文定位](https://arxiv.org/html/2612.21492v1#S6.SS3)

Uproot’s completeness and precision come with LLM inference overhead, concentrated almost entirely in

the QuickXplain route-enumeration stage. Average discovery cost is 64.1 adversary calls per target

(Table 3), against 7.7 for GREEDY and zero for A0, which is a single API deletion. Of that,

60.2 calls fall inside QuickXplain minimisation and only 3.8 on the top-level sufficiency gate, so

enumeration is 93.9\% of discovery cost and 84.1\% of total wall-time, and cost tracks route

count directly, rising from 16.3 sufficiency verdicts at k^{\star}{=}1 to 46.2 at k^{\star}{=}4 .

Because verification drives the loop, a full request costs about 84 calls ( 64.1 discovery plus 19.7

verification), roughly two US cents, which suits background deletion and auditing rather than inline

requests. The part that helps the most is also the cheapest part: the verify-and-continue loop

takes the pooled leak from 0.266 to 0.078 and adds only 4.9 discovery calls per target plus one

verification pass, because re-search is rare and shallow, 0.19 rounds per target with 245 of 300

targets closing on the first pass. Since QuickXplain’s probes are sequential, memory systems should

log derivation provenance at write time, turning discovery into a lookup.

### S26 · The own-value purge and the loop each carry their weight.

[原文定位](https://arxiv.org/html/2612.21492v1#S6.SS4.SSS0.Px1)

Dropping the step that deletes

records directly stating the target value (Uproot-np) substantially increases leakage, and does so most

for high-redundancy targets: the pooled leak rises from 0.266 (Uproot-1p) to 0.372 , with k^{\star}{=}4

going from 0.561 to 0.707 (Table 2), because verbatim copies are missed by black-box route

discovery and only explicit purging removes them, at no probing cost. Uproot also differs from

Uproot-1p in running its sufficiency test at a more sensitive setting, so we ran all four combinations on

the k^{\star}{=}4 stratum ( n{=}41 ): holding the sufficiency rule at majority-of- 3 , adding the loop

alone takes leakage from 0.561 to 0.049 ( 22 targets improve, 1 worsens, p{<}0.001 ), while the

sufficiency setting changes almost nothing on its own ( p{=}1.0 ).

Verified and unresolved exits carry very different risk. On 270 of 300 targets Uproot exits verified, and those leak at 0.044 on a fresh draw; on the other 30 it exits

unresolved, with no new route to add, and those leak at 0.867 , so we report them as flagged for

review rather than forgotten. Retrieval is not the cause, since all 30 pools held every labelled route

record: 18 are near-binary clinical targets, and 10 are relational, where the single-phrasing

sufficiency test misses a kinship route that the verifier’s step-by-step probe recovers, the case the

fallback of Section 4 targets.

### S27 · 6.5 Robustness Against Alternative Verification Judges

[原文定位](https://arxiv.org/html/2612.21492v1#S6.SS5)

Because Uproot and GREEDY-VC both stop on the verifier that scores them, we re-scored every method’s

surviving store on a stratified 120 targets ( n{=}86 non-clinical), re-running no discovery, under

re-verify, fresh samples from the same gpt-4o-mini, and held-out, a stronger

gpt-4o that no search loop ever queried. Uproot holds; greedy’s zero collapses.

Uproot’s leakage is stable ( 0.081\!\to\!0.058\!\to\!0.081 ), whereas GREEDY-VC’s 0.000 rises to 0.070

under re-verify ( 0 targets improving, 6 regressing, p{=}0.031 ) and 0.116 held-out, against 0.326

for GREEDY and Uproot-1p, 0.512 for Uproot-np, 0.058 for ground truth and 0.756 for A0. No method

reorders under the stronger adversary; at n{=}86 the test excludes a large circularity effect rather than

any regression.

### S28 · Non-recovery under the tested adversary, not proof of erasure.

[原文定位](https://arxiv.org/html/2612.21492v1#S7.SS0.SSS0.Px1)

Uproot establishes that its

adversary no longer recovers the target, not that no derivation route is left, and its guarantees are

conditional on monotone recovery (Section 3). The two exits differ accordingly

(Section 6.4): a verified deletion still leaks about 4\% of the time on a fresh draw and an

unresolved one about 87\% , so a deployment should escalate the latter for review, which is more than

production pipelines offer today.

### S29 · Leak rates are lower bounds.

[原文定位](https://arxiv.org/html/2612.21492v1#S7.SS0.SSS0.Px2)

Our leak rates are lower bounds on true recoverability. Recovery is decided by fixed probes from one family of adversary models

(gpt-4o-mini, re-scored under gpt-4o) and by a validated but imperfect judge, so a

stronger adversary, such as an agent that searches memory and reformulates its queries, would reconstruct

more and real leakage may be higher than we report. The paired comparisons hold under the held-out

adversary (Section 6.5). One confounder: irrelevant memories left in the adversary’s context

depress recovery by 0.19 on average, so part of Uproot’s parity with GREEDY-VC, which deletes more

( 3.13 against 2.21 records), could come from the distractors it leaves; the collateral gap in

Table 3 does not depend on the adversary.

### S30 · Synthetic benchmark constraints.

[原文定位](https://arxiv.org/html/2612.21492v1#S7.SS0.SSS0.Px3)

We rely on generated targets because grading a discovered

route structure requires an answer key, and no real conversation dataset is labelled with all derivation

routes to each of its facts and the optimal minimal deletion set. Our targets therefore carry the routes a

generator produces rather than the ones a user’s history would, and the labels also set discovery’s search

budget (Section 4). Runs logged only the number of routes found, so we report whether

deletions cut the labelled routes (Section 6.1), not the precision and recall of the discovered

routes. Natural histories, facts with more than four routes, records holding several facts,

contradictions, temporal updates, non-monotone stores and sequential, multi-target forgetting are

untested. Relational

targets are almost entirely at k^{\star}{=}1 ( 54 of 55 ), so domain and route count are partly

confounded. Stores hold about 18 records; on 2{,}000 -record stores an earlier sweep found that dense

top- 10 retrieval reaches only 0.58 of route records (top- 40 : 0.955 ), so scale needs a wider pool or a

reranker. The graph backends, by contrast, are real, so the propagation failure is a property of those

systems.

### S31 · 8 Conclusion and Future Work

[原文定位](https://arxiv.org/html/2612.21492v1#S8)

Deleting the record that states a fact does not erase it, and cutting the routes that Uproot discovers

black-box does, against the tested adversary, at almost no collateral cost. Two findings stand out for

practitioners. First, native single-record deletion comes close to working only for single-route facts,

leaks almost always once a fact has several routes, and on graph backends leaves the data in storage

where retrieval-only audits cannot see it. Second, the assumed completeness–precision tradeoff vanishes

once inference dependencies are identified: greedy relevance-ordered deletion matches Uproot’s leak

reduction only by corrupting 71 protected records, and its perfect score does not survive a held-out

judge, while Uproot reaches a pooled 0.078 under the tested adversary, against 0.018 for the

ground-truth plan, and destroys one protected record across 218 targets.

Two directions follow. Efficiency: a request costs about 84 adversary calls, most of them

sequential, and the production fix is to record derivation provenance during memory ingestion, which

reduces route identification to a lookup. Coverage: the pipeline assumes monotone inference

and direct API-driven execution, so non-monotone scenarios and agent-mediated workflows, where an LLM

itself carries out the instruction, remain to be supported.

### S32 · Broader impact.

[原文定位](https://arxiv.org/html/2612.21492v1#S8.SS0.SSS0.Px1)

Uproot lets an operator test whether a deletion holds up against an

adversary, and flags the cases where it does not. Probes reuse adversary tactics, so experiments use

synthetic data.

### S33 · References

[原文定位](https://arxiv.org/html/2612.21492v1#bib)

Bourtoule et al. (2021)

Bourtoule, L.; Chandrasekaran, V.; Choquette-Choo, C. A.; Jia, H.; Travers, A.; Zhang, B.; Lie, D.; and Papernot, N. 2021.

Machine Unlearning.

In Proceedings of the 42nd IEEE Symposium on Security and Privacy (S&P), 141–159.

Buneman, Khanna, and Tan (2002)

Buneman, P.; Khanna, S.; and Tan, W.-C. 2002.

On Propagation of Deletions and Annotations Through Views.

In Proceedings of the ACM Symposium on Principles of Database Systems (PODS), 150–158.

Cao and Yang (2015)

Cao, Y.; and Yang, J. 2015.

Towards Making Systems Forget with Machine Unlearning.

In Proceedings of the 36th IEEE Symposium on Security and Privacy (S&P), 463–480.

Chakraborty et al. (2026)

Chakraborty, V.; Kaminsky, Y.; Dhariya, A. A.; Mehrotra, S.; Naumann, F.; and Pandey, S. 2026.

Inference-Aware and Privacy-Preserving Deletion in Databases.

SeQureDB workshop at SIGMOD, arXiv:2604.00326.

Chakraborty et al. (2025)

Chakraborty, V.; Kaminsky, Y.; Mehrotra, S.; Naumann, F.; Nawab, F.; Pappachan, P.; Sadoghi, M.; and Venkatasubramanian, N. 2025.

Meaningful Data Erasure in the Presence of Dependencies.

Proceedings of the VLDB Endowment, 18(10): 3435–3448.

ArXiv:2507.00343.

Chhikara et al. (2025)

Chhikara, P.; Khant, D.; Aryan, S.; Singh, T.; and Yadav, D. 2025.

Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.

arXiv preprint arXiv:2504.19413.

Davies and Bacchus (2011)

Davies, J.; and Bacchus, F. 2011.

Solving MAXSAT by Solving a Sequence of Simpler SAT Instances.

In Principles and Practice of Constraint Programming (CP), 225–239. Springer.

European Parliament and Council of the European Union (2016)

European Parliament and Council of the European Union. 2016.

Regulation (EU) 2016/679 (General Data Protection Regulation), Article 17: Right to Erasure.

Official Journal of the European Union, L119.

Garey and Johnson (1979)

Garey, M. R.; and Johnson, D. S. 1979.

Computers and Intractability: A Guide to the Theory of NP-Completeness.

W. H. Freeman.

Ignatiev, Morgado, and Marques-Silva (2018)

Ignatiev, A.; Morgado, A.; and Marques-Silva, J. 2018.

PySAT: A Python Toolkit for Prototyping with SAT Oracles.

In Theory and Applications of Satisfiability Testing (SAT), volume 10929 of Lecture Notes in Computer Science, 428–437. Springer.

Junker (2004)

Junker, U. 2004.

QUICKXPLAIN: Preferred Explanations and Relaxations for Over-Constrained Problems.

In Proceedings of the 19th National Conference on Artificial Intelligence (AAAI), 167–172.

Karp (1972)

Karp, R. M. 1972.

Reducibility Among Combinatorial Problems.

In Complexity of Computer Computations, 85–103. Plenum Press.

Maharana et al. (2024)

Maharana, A.; Lee, D.-H.; Tulyakov, S.; Bansal, M.; Barbieri, F.; and Fang, Y. 2024.

Evaluating Very Long-Term Conversational Memory of LLM Agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL).

Nguyen et al. (2022)

Nguyen, T. T.; Huynh, T. T.; Nguyen, P. L.; Liew, A. W.-C.; Yin, H.; and Nguyen, Q. V. H. 2022.

A Survey of Machine Unlearning.

arXiv preprint arXiv:2209.02299.

Ouyang and Hou (2026)

Ouyang, C.; and Hou, R. 2026.

MemLineage: Lineage-Guided Enforcement for LLM Agent Memory.

arXiv:2605.14421.

Packer et al. (2024)

Packer, C.; Wooders, S.; Lin, K.; Fang, V.; Patil, S. G.; Stoica, I.; and Gonzalez, J. E. 2024.

MemGPT: Towards LLMs as Operating Systems.

arXiv preprint arXiv:2310.08560.

Rasmussen et al. (2025)

Rasmussen, P.; Paliychuk, P.; Beauvais, T.; Ryan, J.; and Chalef, D. 2025.

Zep: A Temporal Knowledge Graph Architecture for Agent Memory.

arXiv preprint arXiv:2501.13956.

Sharma et al. (2024)

Sharma, M.; Tong, M.; Korbak, T.; Duvenaud, D.; Askell, A.; Bowman, S. R.; Cheng, N.; Durmus, E.; Hatfield-Dodds, Z.; Johnston, S. R.; Kravec, S.; Maxwell, T.; McCandlish, S.; Ndousse, K.; Rausch, O.; Schiefer, N.; Yan, D.; Zhang, M.; and Perez, E. 2024.

Towards Understanding Sycophancy in Language Models.

In Proceedings of the International Conference on Learning Representations (ICLR).

ArXiv:2310.13548.

Wang et al. (2026)

Wang, B.; Wang, F.; Wang, P.; Cong, J.; Yu, Y.; Yin, Y.; Han, Z.; and Wei, B. 2026.

Agentic Unlearning: When LLM Agent Meets Machine Unlearning.

arXiv:2602.17692.

Wang et al. (2025)

Wang, S.; Zhu, T.; Ye, D.; and Zhou, W. 2025.

When Machine Unlearning Meets Retrieval-Augmented Generation (RAG): Keep Secret or Forget Knowledge?

IEEE Transactions on Dependable and Secure Computing (TDSC).

ArXiv:2410.15267.

Wei et al. (2025)

Wei, R.; Niu, P.; Hsu, H. H.-H.; Wu, R.; Yin, H.; Ghassemi, M.; Li, Y.; Potluru, V. K.; Chien, E.; Chaudhuri, K.; Milenkovic, O.; and Li, P. 2025.

Do LLMs Really Forget? Evaluating Unlearning with Knowledge Correlation and Confidence Awareness.

In Advances in Neural Information Processing Systems (NeurIPS).

ArXiv:2506.05735.

Wu et al. (2025)

Wu, D.; Wang, H.; Yu, W.; Zhang, Y.; Chang, K.-W.; and Yu, D. 2025.

LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.

In Proceedings of the International Conference on Learning Representations (ICLR).

Wu et al. (2024)

Wu, R.; Yadav, C.; Salakhutdinov, R.; and Chaudhuri, K. 2024.

Evaluating Deep Unlearning in Large Language Models.

arXiv:2410.15153.

Yang (2026)

Yang, D. 2026.

Control-Plane Placement Shapes Forgetting: An Architectural Study of Agent Memory Across Thirteen System Configurations.

arXiv:2606.15903.

Zheng et al. (2023)

Zheng, L.; Chiang, W.-L.; Sheng, Y.; Zhuang, S.; Wu, Z.; Zhuang, Y.; Lin, Z.; Li, Z.; Li, D.; Xing, E. P.; Zhang, H.; Gonzalez, J. E.; and Stoica, I. 2023.

Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.

In Advances in Neural Information Processing Systems (NeurIPS), Datasets and Benchmarks Track.
