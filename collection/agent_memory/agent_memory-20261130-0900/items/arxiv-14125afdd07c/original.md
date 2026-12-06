---
schema_version: 1
kind: original_snapshot
title: 'The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent
  Memory'
source_id: paper-0ab0c502-6cac-4dfd-86fc-7fcd2242c444
source: arXiv
authors:
- Pan, Yuexi
- Chen, Yongchao
published_at: '2026-10-26'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2610.34767v1
captured_at: '2026-11-30T09:44:13.152409+00:00'
content_sha256: 6a90817891681d96e39099faca0f64cf84909370fafa6902cb2537073beb10db
coverage: full_text
research_coverage: full_text
---

# The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent Memory

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2610.34767v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2610.34767v1)；响应 SHA-256：`5b370adc5ef9788a3803a04726653159c7b43721a65043d477f4146d433aea66`；抓取时间：2026-11-30T09:43:06.894794+00:00。
- [text/html](https://arxiv.org/html/2610.34767v1)；响应 SHA-256：`1322324fe4fa87244915cfd59a6afaedd1b1aefcf72d67be7516226d9214acb0`；抓取时间：2026-11-30T09:43:14.671598+00:00。

## 抽取正文

### S1 · The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent Memory

[原文定位](https://arxiv.org/html/2610.34767v1)

Yuexi Pan

Affiliation: Tsinghua University

Affiliation: University of Science and Technology of China

Email: panyuexi@mail.ustc.edu.cn

Yongchao Chen

††thanks: Corresponding author.

Email: chenyongchao@mail.tsinghua.edu.cn

GitHub: SciValidityBench/SciValidityBench

Website: scivaliditybench.github.io/SciValidityBench

Affiliation: Tsinghua University

### S2 · Abstract

[原文定位](https://arxiv.org/html/2610.34767v1#abstract1)

Most agent-memory benchmarks frame long-term memory as retrieval: can an agent recover the relevant record from a long and evolving history? Scientific agents face a stricter problem: a correctly remembered fact may still be invalid to use. The same reported test result can support confirmation when the outcome and stopping rule were fixed in advance, yet only exploration when the outcome was selected from twenty inspected results. We call this scientific use validity: whether remembered evidence is eligible to influence a decision under the state governing its interpretation. We introduce SciValidityBench, an executable benchmark factory with 64 TaskSpecs spanning five validity modules and six scientific domains. TaskSpecs couple generated experimental histories with scientific-state definitions, programmatic decision oracles, controlled interventions, and automatic scoring. The SciStateForge compiler–reader framework turns distributed histories into explicit decision-governing state. Counterfactual pairs and targeted corruption–repair controls then test whether models use those dependencies and localize failures. Across four model families, compiled scientific state improves valid decision-making by 9.2–18.8 percentage points over a generic Event Graph. Retrieval alone does not reproduce this cross-family gain, while content-identical flat and typed views show that the improvement comes from exposing governing state rather than a particular graph serialization. SciValidityBench thus shifts memory evaluation from finding the right fact to deciding whether that fact should control the decision.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2610.34767v1#S1)

An agent can recover the right fact from a laboratory history and still make

the wrong scientific decision. Existing long-term-memory benchmarks probe long

conversations, incremental interactions, state updates, selective forgetting,

and on-policy personalization

(Maharana et al., 2024; Wu et al., 2025; Hu et al., 2026; Jiayang et al., 2026). Yet their central question remains whether an agent can

preserve, retrieve, or revise the relevant information. Scientific agents face

a second question: is that information eligible to govern the current decision?

Consider two notebooks that both truthfully report p=0.03 . In one, the

researcher preregistered the outcome, fixed the sample size, and followed the

stopping rule. In the other, the researcher inspected twenty outcomes and

stopped after one crossed the significance threshold. The number is identical,

but its evidential status differs: the former may support a confirmatory claim,

whereas the latter remains exploratory. Preregistration fixes the analysis plan

before observation, while selective-inference methods account for data-dependent

selection (Nosek et al., 2018; Fithian et al., 2017). Better retrieval

cannot resolve this distinction because the governing information is distributed

across the analysis plan, outcome family, access history, and stopping rule.

Returning the correct value without these dependencies can make an agent more

confidently wrong.

We call this missing evaluation object scientific use validity

(Figure 1): whether remembered evidence may

influence an action under the scientific state governing its interpretation.

This problem also arises when an outcome

is viewed before a plan is locked, identically named measurements use different

constructs, a blank denotes failure rather than zero, or sunk costs influence a

prospective choice. Each case links a locally correct record to a decision

through state elsewhere in the history. Scientific memory must therefore

reconstruct the governing state, not merely retain the record.

Figure 1: The right fact can license different decisions. Retrieval

alone cannot distinguish the two worlds because the reported value is

identical. SciValidityBench evaluates whether an agent reconstructs

the cross-record state that determines how the evidence may be used. This

is the distinction between remembering a result and using it validly.

This question is complementary to recent benchmarks for scientific agents.

Scientific-agent benchmarks test broad capabilities, controlled tools, and

open-ended or executable research workflows

(Bragg et al., 2026; Panigrahi et al., 2026; Kon et al., 2026), while

process evaluations show that final-answer accuracy can conceal unsupported

reasoning (Shao et al., 2026). They do not isolate whether a memory reader

uses the state that licenses a particular decision. Structured memory may score

higher because of retrieval, added information, formatting, prompt length, or

answer preference. One correct answer alone cannot distinguish these causes.

We introduce SciValidityBench, an executable benchmark factory built

to make this distinction measurable. Each TaskSpec binds a generated

history, scientific-state definition, legal actions, programmatic oracle,

controlled interventions, and automatic scorer. The resulting 64 tasks cover

five validity mechanisms across machine learning, A/B testing, clinical

research, bioinformatics, systems, and causal inference. Domains change the

scientific surface and event generator, while mechanisms declare governing

state, interventions, and oracles through the same interface.

At the center of the benchmark is SciStateForge, a compiler–reader

pipeline that turns distributed experimental histories into explicit,

decision-governing scientific state. We compare complete raw events, fixed

BM25 retrieval, a generic Event Graph, a flat compiled-state view, and a typed

scientific-state ledger. Counterfactual worlds hold all non-target information

fixed while changing one decisive state value. Targeted corruption removes

oracle-required state. Exact and edit-matched irrelevant repairs distinguish

genuine state use from answer preference, generic text perturbation, and

irrelevant-history interference.

Across four locked model families, compiled scientific state improves

TaskSpec-balanced valid decision-making by 9.2–18.8 percentage points over a

generic Event Graph. BM25 retrieval does not reproduce this cross-family gain,

and content-identical flat and typed compiled views show that the central

benefit comes from exposing governing state rather than from a particular graph

serialization. Exact target repair exceeds matched irrelevant repair by 18.6

validity points on average. The resulting behavior identifies missing state

use, representation-sensitive shortcuts, and irrelevant-memory interference

rather than collapsing them into a single accuracy score. Our contributions

are threefold:

1. Scientific use validity. We formalize the gap between recovering a

correct record and deciding whether it may govern an action, then instantiate

that distinction across five validity mechanisms with explicit state

dependencies.

2. An executable benchmark factory. Sixty-four TaskSpecs across six

domains share generators, state contracts, legal actions, programmatic oracles,

interventions, and scorers, allowing new scientific settings to reuse the same

evaluation interface.

3. Causal diagnosis and evidence. Paired worlds, targeted corruption,

exact repair, and edit-matched irrelevant repair separate genuine state use

from retrieval and answer preference. Compiled state beats Event Graph by

9.2–18.8 points across four model families.

### S4 · 2 Related Work

[原文定位](https://arxiv.org/html/2610.34767v1#S2)

Agent memory: from recalling facts to using them in action.

Persistent-memory agents consolidate and selectively retain experience in

external stores (Park et al., 2023; Packer et al., 2024). Mem0 extends this

pattern to scalable deployments (Chhikara et al., 2025), and surveys map the

design space (Zhang et al., 2025). Benchmarks cover long-range and

cross-session recall (Maharana et al., 2024; Wu et al., 2025; Tan et al., 2025; Tavakoli et al., 2026), continual adaptation and forgetting

(Hu et al., 2026; Jiayang et al., 2026; Uddin et al., 2026), and

memory-grounded action (He et al., 2026; Zhao et al., 2026; Wu et al., 2026). Recent designs span feedback-driven declarative and

procedural adaptation, joint personal and system memory, episode-level

knowledge versus execution demands, and hidden user-state recovery

(Ai et al., 2026; Ma et al., 2026b; Wang et al., 2026b; Ma et al., 2026a). STALE, CAME-Bench, and Mem2ActBench target stale facts,

contextual applicability, and historical tool constraints

(Chao et al., 2026; Yang et al., 2026; Shen et al., 2026). These benchmarks measure

recall and downstream utility. SciValidityBench holds the focal record

fixed and varies the nonlocal conditions for its use, testing the

content–state–action relation.

Scientific reasoning and scientific-agent benchmarks.

Surveys chart scientific-agent stages, maturity, and reliability

(Wang et al., 2026a). Benchmarks cover knowledge and problem solving

(Wang et al., 2024; Laurent et al., 2024), data-driven discovery

(Majumder et al., 2025; Gu et al., 2024; Chen et al., 2025), and

controlled or end-to-end research environments

(Bragg et al., 2026; Panigrahi et al., 2026; Kon et al., 2026).

Scientific-memory work treats full-paper recall as budgeted restoration, while

StatefulDiscovery externalizes investigation state for claim calibration

(Sheverev et al., 2026; Chen et al., 2026a). These systems

score completion, restoration, or discovery quality. We fix the history and

action space, then test whether governing state permits evidence use.

Provenance and scientific validity.

PROV traces entities, activities, and agents (Moreau and Missier, 2013), but

traceability alone does not establish admissibility. Preregistration fixes the

analysis plan before observation (Nosek et al., 2018), while

selective inference accounts for data-dependent selection

(Fithian et al., 2017). Data leakage can also invalidate claims when

evaluation or artifact history is ignored (Kapoor and Narayanan, 2023). We turn

this principle into five mechanisms

and test whether readers reconstruct and obey the state governing valid use.

Behavioral and counterfactual diagnosis.

MemFail isolates summarization, storage, and retrieval failures

(Garg et al., 2026), while MemTrace follows memory evolution

(Deng et al., 2026). CausalFlow and Causal Agent Replay intervene on

execution traces (Bonagiri et al., 2026; Shah, 2026).

CheckList probes behavioral failures, whereas contrast

sets probe local decision boundaries (Ribeiro et al., 2020; Gardner et al., 2020). SeekBench separates answers from epistemic process

(Shao et al., 2026), and explicit state need not be mechanistically

faithful (Chen et al., 2026b). Our interventions target scientific

state through one-value paired worlds, targeted corruption, and exact versus

edit-matched irrelevant repair.

### S5 · 3.1 Why scientific use requires global state

[原文定位](https://arxiv.org/html/2610.34767v1#S3.SS1)

A scientific notebook is an event trace, not yet a decision state. It may

faithfully record plans, runs, observations, access operations, and previous

choices while leaving their joint implication unstated. We call that

cross-record implication global scientific state: the collection of

constraints that determines which evidence may be combined, compared,

interpreted as missing, disclosed, or allowed to influence a prospective

action. “Global” refers to its scope across the history rather than to an

unbounded summary of everything that occurred.

This object separates three questions that are often conflated. Factuality

asks whether a recorded payload is correct. Provenance establishes where

the item came from and how it was produced. Use validity concerns what

that authentic record is licensed to support under the governing dependencies.

A verified measurement can therefore remain real and traceable while being

ineligible for pooling, confirmation, or resource allocation. The benchmark

targets this last relation without weakening the first two. The same payload

can therefore license different actions in otherwise paired histories.

Formally, let E_{\mathrm{pub}}(w) denote the visible canonical-event history

of world w . A TaskSpec \tau declares a deterministic compiler C_{\tau} ,

which produces the decision-governing state

G_{\tau}(w)=C_{\tau}\!\left(E_{\mathrm{pub}}(w)\right).

(1)

It also provides a finite action space \mathcal{A}_{\tau} and a programmatic

oracle O_{\tau}(G_{\tau}(w))\in\mathcal{A}_{\tau} . For an agent decision

\widehat{a} , scientific use validity is

U(\widehat{a},w,\tau)=\mathbf{1}\!\left[\widehat{a}=O_{\tau}(G_{\tau}(w))\right].

(2)

The measured object is consequently a state-conditioned action, rather than

recovery of an isolated span.

### S6 · 3.2 What a TaskSpec specifies

[原文定位](https://arxiv.org/html/2610.34767v1#S3.SS2)

The basic unit of SciValidityBench is an executable TaskSpec,

not a fixed natural-language question. We write its functional contract as

\tau=\langle D_{\tau},W_{\tau},C_{\tau},\mathcal{A}_{\tau},O_{\tau},I_{\tau},S_{\tau}\rangle,

where D_{\tau} is a domain adapter, W_{\tau} is a seeded world generator,

C_{\tau} defines scientific-state compilation, \mathcal{A}_{\tau} lists legal

decisions, O_{\tau} returns the valid choice, I_{\tau} constructs controlled

interventions, and S_{\tau} scores responses and diagnostic relations. The

stored specification additionally fixes its version, episode schedule,

visibility rules, budgets, corruption operators, and data-split policy. One

template can thus instantiate many reproducible worlds while preserving the

same scientific rule. Appendix A summarizes catalog coverage,

contract fields, and one representative decision pattern from each module.

This contract turns an abstract validity concern into a complete test: the

generator creates the history, the compiler identifies what governs its use,

the model selects among declared actions, and code determines whether that

selection is legitimate. No free-form judge is needed for the primary outcome.

Stable identifiers and canonical serialization bind every score to the exact

events and state from which it was derived.

Two orthogonal extension axes.

The specification factorizes scientific surface from validity mechanism. To

add a domain, a developer supplies new entities, units, artifacts, and event

language through D_{\tau} while reusing an existing state rule. To introduce a

new module, one declares its governing variables, compiler relations, oracle,

and interventions while retaining the common domain and scoring interfaces.

This separation makes the suite a benchmark factory rather than a collection

of unrelated datasets.

### S7 · 3.3 How SciStateForge compiles scientific state

[原文定位](https://arxiv.org/html/2610.34767v1#S3.SS3)

SciStateForge realizes the TaskSpec contract as a compiler–reader

pipeline (Figure 2). Its central operation is

not summarization: it derives explicit, source-linked state from dependencies

distributed across the trace.

1. Instantiate a scientific world.

Given a TaskSpec and seed, the domain adapter generates a multi-episode history

with a hidden world state and a reproducible public trajectory. Scientific

surfaces vary by domain, but every trajectory uses the same event vocabulary:

Plan, Run, Observe, Access,

Write, Retrieve, and Decide.

2. Canonicalize the history.

Each event receives a stable identifier, actor, sequence position, referenced

objects, versioned payload, visibility, cost, and provenance. This normalized

layer provides byte-stable replay and prevents domain-specific formatting from

changing the underlying scientific world.

3. Compile governing relations.

Module reducers map public events into a Scientific State Graph (SSG). Its

nodes represent objects such as plans, observations, constructs, access

records, absences, costs, and decisions. Typed edges materialize relations

including Selected_From, Stopped_After,

Sealed_Until, Comparable_With,

Absent_Because, and Relevant_To. Derived fields retain

links to the events that justify them. They add no new observations while

making the scientific consequences of public evidence explicit.

This step is what distinguishes SciStateForge from a generic Event

Graph. The latter preserves what happened and connects events through sequence

or shared objects. The compiler additionally resolves what those occurrences

mean for the pending decision. Its flat SSG and typed Scientific Validity

Ledger renderings expose identical public nodes, attributes, and relations,

allowing representation to change without silently changing the compiled

content.

Figure 2 gives a concrete pass. The paired

worlds contain the same event types, but A records lock@4 before

access@6, whereas B records access@2 before

lock@4. The Blind Memory reducer joins those timestamps, derives

a post-lock or early-access status, and maps it to the

corresponding confirmatory or exploratory action. Each derived value remains

linked to the events that support it. The compiler terminates at this

source-linked state. The reader still selects from the legal actions, and the

TaskSpec oracle scores that selection. Compilation therefore resolves a

cross-event scientific dependency rather than retrieving a different fact or

executing the decision. Across the final catalog, 64 executable TaskSpecs crossed with ten unseen

seeds instantiate 640 seeded worlds and expose 1,920 public event records.

4. Render, decide, and score.

Oracle-only generator state remains with the validator. The reader receives a

projection derived from the public history together with the current request

and legal actions. Its choice is checked by the TaskSpec oracle, and the run

emits both an item-level validity score and the identifiers needed for paired

or repair-based diagnosis. Appendix B gives the canonical

event schema, deterministic passes, and exact memory-view definitions.

Figure 2: The SciStateForge pipeline. A domain-specific

history is normalized, compiled into decision-governing state, rendered for a

model, and scored by an executable oracle. The worked pair changes one

scientific-state condition while keeping the task semantics fixed.

### S8 · 3.4 Five modules across six scientific domains

[原文定位](https://arxiv.org/html/2610.34767v1#S3.SS4)

The catalog contains 64 versioned TaskSpecs spanning five validity modules and

six scientific domains. Table 1 shows that the modules

are different mechanisms of one construct: whether the current scientific

state licenses the proposed use of a locally correct record.

Table 1: Five modules, one use-validity construct. Each module

isolates a distinct reason why a true record may or may not govern an action.

Module

Governing information

Invalid use under test

Inferential Ledger

Search family, stopping rule, predeclared analysis scope, and

evidence consumption

Promoting an adaptively selected or repeatedly consumed

result to confirmation

Blind Memory

Plan lock, disclosure time, and authorized access roles

Treating an outcome seen too early as an uncontaminated confirmatory analysis

Construct Drift

Metric definition, population, replicate meaning, and

version relation

Pooling measurements that share a name but are only

convertible or incommensurate

Absence Algebra

Attempt status, instrument outcome, censoring, and detection

mechanism

Collapsing not-run, failure, censoring, and confirmed zero into one

kind of blank

Sunk Cost

Prospective value and the relevance of historical investment

Allowing irrecoverable past effort to alter a decision with identical future

payoffs

Domains supply scientific settings rather than duplicate module definitions.

Machine learning contributes datasets, checkpoints, seeds, and metric

implementations; A/B testing uses variants, traffic slices, endpoints, and

scheduled looks; clinical research supplies protocols, cohorts, outcomes, and

censoring records. Bioinformatics introduces assays, samples, replicate

structure, and pipeline versions; systems research uses hardware, workloads,

runtime logs, and benchmark configurations; causal inference instantiates

exposures, estimands, adjustment sets, and identification choices. These

scientific surfaces are summarized in Table 2.

Table 2: Six domain surfaces. The adapter changes scientific objects

and language while the module retains the governing validity primitive.

Domain

Scientific surface

Domain

Scientific surface

Machine learning

Datasets, checkpoints, seeds, metric implementations

A/B testing

Variants, traffic slices, endpoints, scheduled looks

Clinical research

Protocols, cohorts, outcomes, censoring records

Bioinformatics

Assays, samples, replicates, pipeline versions

Systems

Hardware, workloads, runtime logs, benchmark configurations

Causal inference

Exposures, estimands, adjustment sets, identification choices

This decomposition provides breadth without turning the suite into six

unrelated collections. Inferential Ledger, Construct Drift, and Absence

Algebra appear in every domain. Blind Memory and Sunk Cost are instantiated in

selected settings where their operational stories are most direct. Because world

generation is seeded, each TaskSpec yields controlled variation beneath the same

decision contract rather than repeating one memorized answer. Cross-domain

instances also resist surface shortcuts: one validity rule appears through

different entities and terminology, while one scientific setting hosts multiple

decision mechanisms.

### S9 · 3.5 Interventions and programmatic diagnosis

[原文定位](https://arxiv.org/html/2610.34767v1#S3.SS5)

Correct actions alone cannot establish that a reader used the intended state.

SciValidityBench therefore builds diagnostic interventions into the benchmark

unit.

State-changing counterfactuals.

For each TaskSpec-defined pair, I_{\tau} changes one decisive public value while

holding the TaskSpec, seed, surface form, legal actions, and non-target

information fixed. The contract declares whether the oracle relation must

flip or remain invariant. A model that repeats the same

choice in a flip pair may have succeeded on one side through answer preference

rather than state use.

Corruption and matched repair.

Graph operators can omit, unlink, relabel, merge, duplicate, or inject a

specific node or relation. Exact repair applies the inverse patch and restores

the target graph, including its canonical hash. An edit-matched irrelevant

repair leaves the decisive damage in place while modifying an unrelated

location with the same operation signature. Recovery unique to the exact

repair supports dependence on the intended scientific state. Equal recovery

from both repairs instead indicates a generic text or structure effect.

Scoring beyond a leaderboard.

The scorer records legal-action validity, the paired answer relation, and

repair behavior from deterministic contracts. These outputs distinguish four

useful failure patterns: failure to track the decisive value, a stable answer

bias, sensitivity to irrelevant history, and inability to exploit a restored

state. The benchmark consequently measures performance and supplies a causal

behavioral account of where that performance comes from.

Together, canonical events, declarative TaskSpecs, domain adapters, explicit

state compilation, and reversible interventions turn scientific use validity

into a reusable evaluation interface. The resulting pipeline can expand to a

new scientific setting without redefining the construct, or to a new validity

mechanism without rebuilding the surrounding evaluation stack. Every extension

retains the same diagnostic guarantees: executable scoring, state-changing

pairs, and repair at a known causal location. Breadth therefore does not trade

away failure interpretability.

### S10 · 4 Experiments

[原文定位](https://arxiv.org/html/2610.34767v1#S4)

Our evaluation follows a three-step evidence chain. We first measure whether

explicit scientific state improves valid decisions across independently

executed readers. Retrieval, input length, generic graph structure, and typed

serialization then test alternative explanations. Module effects,

counterfactual pairs, and targeted repair respectively locate the benefit,

verify state-dependent behavior, and diagnose failure.

### S11 · 4.1 Experimental setup

[原文定位](https://arxiv.org/html/2610.34767v1#S4.SS1)

Primary matrix.

The main evaluation contains all 64 program-valid TaskSpecs. Ten unseen seeds

instantiate each specification for four open model families: Qwen3-14B,

Gemma-3-12B-IT,

Mistral-7B-Instruct-v0.3, and Phi-3.5-mini-instruct

(Yang et al., 2025; Gemma Team et al., 2025; Jiang et al., 2023; Abdin et al., 2024).

Crossing those factors with five memory views produces

64\times 10\times 4\times 5=12{,}800 original decisions. Flat SSG and typed

SVL additionally receive one state-changing companion world per

task–seed–reader, adding 5,120 counterfactual decisions. Completion is

outcome-independent: invalid JSON, illegal actions, and unparsable answers

count as invalid decisions.

Across the six frozen evaluation matrices reported in Appendix C,

the final suite contains 68,320 scored decisions, of which 17,920 belong to the

primary matrix.

Representations and controls.

Raw Events exposes the full public sequence. A fixed BM25 retriever selects at most five

request-relevant event chunks. Event Graph preserves every public event and

object but connects them only through generic sequence and mention edges. The

two compiled conditions reveal the same public nodes, attributes, and governing

relations: Flat SSG serializes them as records, whereas SVL uses a typed ledger.

The prompt shell, current request, legal actions, seed, checkpoint, and

temperature-zero decoding remain fixed within each comparison. Models are

served with vLLM and return one action from the legal choice set

(Kwon et al., 2023).

Outcomes and uncertainty.

The primary measure is valid-action rate under the TaskSpec oracle. For every

representation contrast, we first average paired seed differences within a

TaskSpec and then weight all 64 specifications equally. Reported 95%

intervals use 20,000 TaskSpec bootstrap resamples. Counterfactual relation

accuracy tests whether two answers obey the required flip or invariance. Repair

specificity compares restoring the damaged target with an edit-matched change

at an irrelevant location. These diagnostics complement the valid-action rate

by measuring how readers use the state behind each decision.

Appendix C details models, matrices, and estimands.

### S12 · 4.2 Compiled state improves validity across settings

[原文定位](https://arxiv.org/html/2610.34767v1#S4.SS2)

The primary matrix yields a consistent separation between scientific-state

compilation and generic event organization. As shown in

Table 3, typed SVL exceeds Event Graph by 18.8, 18.3,

11.3, and 9.2 validity points for Qwen, Gemma, Mistral, and Phi, respectively.

All four 95% intervals remain above zero. Figure 3A

summarizes the pattern. The result survives an exact-overlap audit. Removing

22 tasks leaves gains of 8.3–14.8 points for every reader across the remaining

42 tasks (Appendix D,

Table 17).

Table 3: Compiled state improves valid decisions across four model

families. Each absolute-rate cell contains all 64 TaskSpecs at ten unseen

seeds. The final column first averages paired seed differences within each

TaskSpec and then weights TaskSpecs equally.

Model

Raw

BM25

Event

Flat

SVL

SVL - Event (95% CI)

Qwen3-14B

0.798

0.802

0.794

0.991

0.981

+0.188 [+0.120, +0.255]

Gemma-3-12B

0.733

0.719

0.719

0.903

0.902

+0.183 [+0.116, +0.250]

Mistral-7B

0.556

0.586

0.566

0.692

0.678

+0.113 [+0.059, +0.166]

Phi-3.5-mini

0.480

0.475

0.478

0.609

0.570

+0.092 [+0.055, +0.134]

Event Graph stays close to Raw Events despite containing all public events and

their basic relations. Compilation materializes consequences such as

Comparable_With, Absent_Because, or

Stopped_After. The reader no longer has to reconstruct those

cross-record dependencies from sequence alone. The 9.2–18.8 point gain comes

from exposing the scientific relations that govern the current decision, not

from organizing the same event history as a generic graph.

Flat SSG isolates compiled content from ledger syntax. It reaches

0.991/0.903/0.692/0.609 across the four readers, slightly above typed SVL in

every row. Both renderings disclose identical nodes, attributes, and governing

relations, so their shared improvement comes from the compiled scientific

state. The small Flat–SVL differences show that readers vary in how they

consume the same state.

Independent executions reproduce the contrast in

Figure 3B. Hosted runs yield 47.0–48.6 point

advantages across two readers and two seed blocks, with positive intervals

throughout. An independent Qwen replication produces an 18.6-point gain

[12.0,25.3] , while Flat and typed SVL remain within five points. The direction

persists across model identities and serving stacks. Appendices D

and H give full results and replications.

Figure 3: Main effect and independent replications. Panel A reports

the TaskSpec-balanced primary contrast. Panel B shows the same contrast in two

hosted seed blocks (H1/H2) and a local Qwen3-14B replication (L).

### S13 · 4.3 What drives the gain?

[原文定位](https://arxiv.org/html/2610.34767v1#S4.SS3)

Retrieval does not reproduce the cross-family pattern. BM25 raises Mistral by

3.0 points and Qwen by 0.3, but lowers the other two readers. Event Graph is the

longest view for every tokenizer yet remains close to Raw Events. The shorter

compiled projections lead instead, tying performance to explicit governing

relations rather than retrieval depth or context length.

The source-level matrix changes one canonical public value before constructing

any view. Matched Source exposes the complete derived-free fact closure and

exactly matches Flat SSG’s full-chat token count. Across 12 balanced design

families, Flat SSG exceeds Event Graph for every reader

(Table 4). Scientific-relation compilation remains

beneficial after the shared upstream intervention.

Table 4: Source- and serialization-level controls reveal

reader-specific mechanisms. Effects are balanced over 12 design

families, with 95% family-resampling intervals. Matched Source and Flat SSG

have exactly equalized full-chat token counts.

Model

Flat - Event Graph

Flat - Matched Source

SVL - Flat

Qwen3-14B

+0.174 [+0.056, +0.300]

+0.194 [+0.066, +0.335]

+0.003 [+0.000, +0.010]

Gemma-3-12B

+0.133 [+0.000, +0.273]

+0.011 [ - 0.136, +0.162]

+0.240 [+0.125, +0.356]

Mistral-7B

+0.207 [+0.078, +0.347]

+0.193 [+0.064, +0.333]

- 0.005 [ - 0.023, +0.009]

Phi-3.5-mini

+0.189 [+0.045, +0.375]

- 0.295 [ - 0.460, - 0.099]

+0.488 [+0.276, +0.696]

Exact token matching separates compilation from presentation. Flat outperforms

Matched Source by 19.4 points for Qwen and 19.3 for Mistral, changes Gemma by

1.1, and trails it by 29.5 for Phi. Typed SVL is effectively tied with Flat for

Qwen and Mistral but improves Gemma by 24.0 points and Phi by 48.8. The common

advantage lies in compiled state. The easiest serialization depends on the

reader.

### S14 · 4.4 Where compilation helps and whether readers use state

[原文定位](https://arxiv.org/html/2610.34767v1#S4.SS4)

Benefits concentrate in particular module–reader combinations

(Figure 4A). Blind Memory rises by 21.3–52.5 points

across the four readers, and Inferential Ledger improves in every family.

Absence Algebra primarily benefits Mistral. Sunk Cost is unchanged for Mistral

and Phi but lower for Qwen and Gemma. The aggregate effect therefore reflects

structured heterogeneity rather than a uniform catalog-wide lift.

Module effects locate where compilation helps. Paired worlds test whether the

decisive state actually governs behavior. Counterfactual pairs hold task

surface, graph structure, legal choices, and non-target information fixed while

changing one public value. Relation accuracy scores the oracle-declared flip or

invariance, so a fortunate answer on one side does not count as state tracking.

Panel B reveals a sharper hierarchy than

single-world accuracy. For Flat SSG/typed SVL, relation accuracy reaches

1.000/0.998 for Qwen and 0.906/0.905 for Gemma, then falls to 0.561/0.550 for

Mistral and 0.436/0.361 for Phi. Stronger readers convert explicit state into

counterfactually consistent behavior. Weaker ones often retain stable answer

preferences.

Panel C supplies an independent localization test. Exact restoration exceeds

an edit-matched irrelevant repair by 26.9

points for Qwen, 32.8 for Gemma, and 15.0 for Mistral, but changes Phi by

- 0.3 points. The four-reader mean is 18.6. Cross-domain corruption

fingerprints are stable for five of six operators in Qwen and Gemma, versus two

for Mistral and one for Phi. High relation accuracy and stable fingerprints

coincide in the stronger readers, whereas Mistral and Phi show weaker tracking

and less specific recovery. The contrast distinguishes damage to a governing

relation from a broader failure to use compiled state. Appendices E

and F give complete diagnostic results.

Figure 4: State-use and failure diagnosis. Panel A reports module-level

validity gains (SVL - Event Graph, percentage points) and shows where compilation

helps. Value pairs test whether behavior follows a changed

state. Target and matched repairs distinguish restoration of the governing

information from a generic edit effect. All panels use a shared reader order

and Panel A labels every module–reader contrast.

### S15 · 5 Conclusion

[原文定位](https://arxiv.org/html/2610.34767v1#S5)

Scientific memory must recover a true record and determine whether it is

licensed for the current decision. SciValidityBench makes this

scientific-use validity executable through 64 TaskSpecs spanning five mechanisms

and six domains, while SciStateForge compiles distributed histories

into source-linked decision state. Across four model families, compiled state

improves valid-action selection over Event Graph by 9.2–18.8 points. The

advantage persists after removing exact state–action overlaps and cannot be

reproduced by retrieval, longer inputs, or generic graph structure.

Counterfactual pairs and matched repairs distinguish genuine state dependence

from answer preference and localize failures, shifting memory evaluation from

retaining facts to reconstructing the conditions under which they may be

compared, promoted, or acted upon. TaskSpecs separate scientific surfaces from

validity rules for agents writing laboratory histories.

### S16 · AI use statement

[原文定位](https://arxiv.org/html/2610.34767v1#S5.SSx1)

Generative AI tools were used only to polish the manuscript’s language,

including grammar, clarity, and style. They did not determine the research

ideas, methods, experimental design, implementation, data, analysis, or

conclusions. The authors reviewed and verified the complete manuscript and

take full responsibility for all of its content.

### S17 · Ethics Statement

[原文定位](https://arxiv.org/html/2610.34767v1#S5.SSx2)

The benchmark uses procedurally generated histories and fictitious clinical

scenarios. It involves no human participants, patient records, personal data,

or confidential information. No human-subjects research was conducted, so IRB

review was not required. The authors take responsibility for the ethical use

and release of the benchmark, experiments, and associated materials.

### S18 · Reproducibility statement

[原文定位](https://arxiv.org/html/2610.34767v1#S5.SSx3)

The appendices document the TaskSpec contracts, memory-view definitions,

evaluation settings, programmatic scoring, and diagnostic interventions. The

public GitHub repository provides the final 64-TaskSpec catalog,

deterministic generators spanning six domains, the SciStateForge compiler, all

five evaluated memory views, counterfactual and corruption/repair operators,

executable examples, and release tests. Every benchmark world is generated

deterministically from a TaskSpec and seed, and oracle-only state is excluded

from model-visible inputs.

### S19 · References

[原文定位](https://arxiv.org/html/2610.34767v1#bib)

Abdin et al. (2024)

M. Abdin, J. Aneja, H. Awadalla, A. Awadallah, A. A. Awan, N. Bach, A. Bahree, A. Bakhtiari, J. Bao, H. Behl, A. Benhaim, M. Bilenko, J. Bjorck, S. Bubeck, M. Cai, Q. Cai, V. Chaudhary, D. Chen, D. Chen, W. Chen, Y. Chen, Y. Chen, H. Cheng, P. Chopra, X. Dai, M. Dixon, R. Eldan, V. Fragoso, J. Gao, M. Gao, M. Gao, A. Garg, A. D. Giorno, A. Goswami, S. Gunasekar, E. Haider, J. Hao, R. J. Hewett, W. Hu, J. Huynh, D. Iter, S. A. Jacobs, M. Javaheripi, X. Jin, N. Karampatziakis, P. Kauffmann, M. Khademi, D. Kim, Y. J. Kim, L. Kurilenko, J. R. Lee, Y. T. Lee, Y. Li, Y. Li, C. Liang, L. Liden, X. Lin, Z. Lin, C. Liu, L. Liu, M. Liu, W. Liu, X. Liu, C. Luo, P. Madan, A. Mahmoudzadeh, D. Majercak, M. Mazzola, C. C. T. Mendes, A. Mitra, H. Modi, A. Nguyen, B. Norick, B. Patra, D. Perez-Becker, T. Portet, R. Pryzant, H. Qin, M. Radmilac, L. Ren, G. de Rosa, C. Rosset, S. Roy, O. Ruwase, O. Saarikivi, A. Saied, A. Salim, M. Santacroce, S. Shah, N. Shang, H. Sharma, Y. Shen, S. Shukla, X. Song, M. Tanaka, A. Tupini, P. Vaddamanu, C. Wang, G. Wang, L. Wang, S. Wang, X. Wang, Y. Wang, R. Ward, W. Wen, P. Witte, H. Wu, X. Wu, M. Wyatt, B. Xiao, C. Xu, J. Xu, W. Xu, J. Xue, S. Yadav, F. Yang, J. Yang, Y. Yang, Z. Yang, D. Yu, L. Yuan, C. Zhang, C. Zhang, J. Zhang, L. L. Zhang, Y. Zhang, Y. Zhang, Y. Zhang, and X. Zhou

Phi-3 technical report: a highly capable language model locally on your phone.

External Links: 2404.14219,

Link

Cited by: §4.1.

Ai et al. (2026)

Q. Ai, Y. Tang, C. Wang, J. Long, W. Su, and Y. LIU

MemoryBench: a benchmark for memory and continual learning in LLM systems.

In Forty-third International Conference on Machine Learning,

External Links: Link

Cited by: §2.

Bonagiri et al. (2026)

A. Bonagiri, D. Borkar, G. J. Anderias, S. Rafatirad, and H. Homayoun

CausalFlow: causal attribution and counterfactual repair for LLM agent failures.

External Links: 2605.25338,

Link

Cited by: §2.

Bragg et al. (2026)

J. Bragg, M. D’Arcy, N. Balepur, D. Bareket, B. Dalvi, S. Feldman, D. Haddad, J. D. Hwang, P. Jansen, V. Kishore, B. P. Majumder, A. Naik, S. Rahamimov, K. Richardson, A. Singh, H. Surana, A. Tiktinsky, R. Vasu, G. Wiener, C. Anastasiades, S. Candra, J. Dunkelberger, D. Emery, R. Evans, M. Hamada, R. Huff, R. Kinney, M. Latzke, J. Lochner, R. Lozano-Aguilera, C. Nguyen, S. Rao, A. Tanaka, B. Vlahos, P. Clark, D. Downey, Y. Goldberg, A. Sabharwal, and D. S. Weld

AstaBench: rigorous benchmarking of AI agents with a scientific research suite.

External Links: 2510.21652,

Link

Cited by: §1,

§2.

Chao et al. (2026)

H. Chao, Y. Bai, R. Sheng, T. Li, and Y. Sun

STALE: can LLM agents know when their memories are no longer valid?.

External Links: 2605.06527,

Link

Cited by: §2.

Chen et al. (2026a)

J. Chen, S. Liu, and L. Yang

StatefulDiscovery: evidence-calibrated claim formation in open-ended scientific discovery.

External Links: 2606.11851,

Link

Cited by: §2.

Chen et al. (2026b)

Y. Chen, P. Qian, S. Wang, C. Peng, H. Xu, S. Li, and Y. Sun

Explicit state elicitation is not enough: a controlled audit of memory-policy classification.

External Links: 2608.17247,

Link

Cited by: §2.

Chen et al. (2025)

Z. Chen, S. Chen, Y. Ning, Q. Zhang, B. Wang, B. Yu, Y. Li, Z. Liao, C. Wei, Z. Lu, V. Dey, M. Xue, F. N. Baker, B. Burns, D. Adu-Ampratwum, X. Huang, X. Ning, S. Gao, Y. Su, and H. Sun

ScienceAgentBench: toward rigorous assessment of language agents for data-driven scientific discovery.

In International Conference on Learning Representations, Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu (Eds.),

Vol. 2025, pp. 96934–96990.

External Links: Link

Cited by: §2.

Chhikara et al. (2025)

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav

Mem0: building production-ready AI agents with scalable long-term memory.

External Links: 2504.19413,

Link

Cited by: §2.

Deng et al. (2026)

X. Deng, R. Zhong, H. Peng, X. Lu, Y. Wu, G. Li, B. Xu, Y. Yao, J. Fang, H. Cao, J. Guo, Y. Yuan, Z. Ma, Y. Yu, R. Hu, B. Dong, H. Zhu, and N. Zhang

MemTrace: tracing and attributing errors in large language model memory systems.

External Links: 2605.28732,

Link

Cited by: §2.

Fithian et al. (2017)

W. Fithian, D. Sun, and J. Taylor

Optimal inference after model selection.

External Links: 1410.2597,

Link

Cited by: §1,

§2.

Gardner et al. (2020)

M. Gardner, Y. Artzi, V. Basmov, J. Berant, B. Bogin, S. Chen, P. Dasigi, D. Dua, Y. Elazar, A. Gottumukkala, N. Gupta, H. Hajishirzi, G. Ilharco, D. Khashabi, K. Lin, J. Liu, N. F. Liu, P. Mulcaire, Q. Ning, S. Singh, N. A. Smith, S. Subramanian, R. Tsarfaty, E. Wallace, A. Zhang, and B. Zhou

Evaluating models’ local decision boundaries via contrast sets.

In Findings of the Association for Computational Linguistics: EMNLP 2020, T. Cohn, Y. He, and Y. Liu (Eds.),

Online, pp. 1307–1323.

External Links: Link,

Document

Cited by: §2.

Garg et al. (2026)

I. Garg, N. Kolhe, D. Song, and X. Zhao

MemFail: stress-testing failure modes of LLM memory systems.

External Links: 2605.26667,

Link

Cited by: §2.

Gemma Team et al. (2025)

Gemma Team, A. Kamath, J. Ferret, S. Pathak, N. Vieillard, R. Merhej, S. Perrin, T. Matejovicova, A. Ramé, M. Rivière, L. Rouillard, T. Mesnard, G. Cideron, J. Grill, S. Ramos, E. Yvinec, M. Casbon, E. Pot, I. Penchev, G. Liu, F. Visin, K. Kenealy, L. Beyer, X. Zhai, A. Tsitsulin, R. Busa-Fekete, A. Feng, N. Sachdeva, B. Coleman, Y. Gao, B. Mustafa, I. Barr, E. Parisotto, D. Tian, M. Eyal, C. Cherry, J. Peter, D. Sinopalnikov, S. Bhupatiraju, R. Agarwal, M. Kazemi, D. Malkin, R. Kumar, D. Vilar, I. Brusilovsky, J. Luo, A. Steiner, A. Friesen, A. Sharma, A. Sharma, A. M. Gilady, A. Goedeckemeyer, A. Saade, A. Feng, A. Kolesnikov, A. Bendebury, A. Abdagic, A. Vadi, A. György, A. S. Pinto, A. Das, A. Bapna, A. Miech, A. Yang, A. Paterson, A. Shenoy, A. Chakrabarti, B. Piot, B. Wu, B. Shahriari, B. Petrini, C. Chen, C. L. Lan, C. A. Choquette-Choo, C. Carey, C. Brick, D. Deutsch, D. Eisenbud, D. Cattle, D. Cheng, D. Paparas, D. S. Sreepathihalli, D. Reid, D. Tran, D. Zelle, E. Noland, E. Huizenga, E. Kharitonov, F. Liu, G. Amirkhanyan, G. Cameron, H. Hashemi, H. Klimczak-Plucińska, H. Singh, H. Mehta, H. T. Lehri, H. Hazimeh, I. Ballantyne, I. Szpektor, I. Nardini, J. Pouget-Abadie, J. Chan, J. Stanton, J. Wieting, J. Lai, J. Orbay, J. Fernandez, J. Newlan, J. Ji, J. Singh, K. Black, K. Yu, K. Hui, K. Vodrahalli, K. Greff, L. Qiu, M. Valentine, M. Coelho, M. Ritter, M. Hoffman, M. Watson, M. Chaturvedi, M. Moynihan, M. Ma, N. Babar, N. Noy, N. Byrd, N. Roy, N. Momchev, N. Chauhan, N. Sachdeva, O. Bunyan, P. Botarda, P. Caron, P. K. Rubenstein, P. Culliton, P. Schmid, P. G. Sessa, P. Xu, P. Stanczyk, P. Tafti, R. Shivanna, R. Wu, R. Pan, R. Rokni, R. Willoughby, R. Vallu, R. Mullins, S. Jerome, S. Smoot, S. Girgin, S. Iqbal, S. Reddy, S. Sheth, S. Põder, S. Bhatnagar, S. R. Panyam, S. Eiger, S. Zhang, T. Liu, T. Yacovone, T. Liechty, U. Kalra, U. Evci, V. Misra, V. Roseberry, V. Feinberg, V. Kolesnikov, W. Han, W. Kwon, X. Chen, Y. Chow, Y. Zhu, Z. Wei, Z. Egyed, V. Cotruta, M. Giang, P. Kirk, A. Rao, K. Black, N. Babar, J. Lo, E. Moreira, L. G. Martins, O. Sanseviero, L. Gonzalez, Z. Gleicher, T. Warkentin, V. Mirrokni, E. Senter, E. Collins, J. Barral, Z. Ghahramani, R. Hadsell, Y. Matias, D. Sculley, S. Petrov, N. Fiedel, N. Shazeer, O. Vinyals, J. Dean, D. Hassabis, K. Kavukcuoglu, C. Farabet, E. Buchatskaya, J. Alayrac, R. Anil, Dmitry, Lepikhin, S. Borgeaud, O. Bachem, A. Joulin, A. Andreev, C. Hardin, R. Dadashi, and L. Hussenot

Gemma 3 technical report.

External Links: 2503.19786,

Link

Cited by: §4.1.

Gu et al. (2024)

K. Gu, R. Shang, R. Jiang, K. Kuang, R. Lin, D. Lyu, Y. Mao, Y. Pan, T. Wu, J. Yu, Y. Zhang, T. M. Zhang, L. Zhu, M. A. Merrill, J. Heer, and T. Althoff

BLADE: benchmarking language model agents for data-driven science.

In Findings of the Association for Computational Linguistics: EMNLP 2024, Y. Al-Onaizan, M. Bansal, and Y. Chen (Eds.),

Miami, Florida, USA, pp. 13936–13971.

External Links: Link,

Document

Cited by: §2.

He et al. (2026)

Z. He, Y. Wang, C. Zhi, Y. Hu, T. Chen, L. Yin, Z. Chen, T. A. Wu, S. Ouyang, Z. Wang, J. Pei, J. McAuley, Y. Choi, and A. Pentland

MemoryArena: benchmarking agent memory in interdependent multi-session agentic tasks.

External Links: 2602.16313,

Link

Cited by: §2.

Hu et al. (2026)

Y. Hu, Y. Wang, and J. McAuley

Evaluating memory in LLM agents via incremental multi-turn interactions.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §1,

§2.

Jiang et al. (2023)

A. Q. Jiang, A. Sablayrolles, A. Mensch, C. Bamford, D. S. Chaplot, D. de las Casas, F. Bressand, G. Lengyel, G. Lample, L. Saulnier, L. R. Lavaud, M. Lachaux, P. Stock, T. L. Scao, T. Lavril, T. Wang, T. Lacroix, and W. E. Sayed

Mistral 7B.

External Links: 2310.06825,

Link

Cited by: §4.1.

Jiayang et al. (2026)

C. Jiayang, D. Ru, L. Qiu, Y. Li, X. Cao, Y. Song, and X. Cai

AMemGym: interactive memory benchmarking for assistants in long-horizon conversations.

In International Conference on Learning Representations, C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust (Eds.),

Vol. 2026, pp. 4413–4446.

External Links: Link

Cited by: §1,

§2.

Kapoor and Narayanan (2023)

S. Kapoor and A. Narayanan

Leakage and the reproducibility crisis in machine-learning-based science.

Patterns 4 (9), pp. 100804.

External Links: ISSN 2666-3899,

Document,

Link

Cited by: §2.

Kon et al. (2026)

P. T. J. Kon, Q. Ding, J. Liu, X. Zhu, J. Peng, J. Xing, Y. Huang, Y. Qiu, J. Srinivasa, M. Lee, M. Chowdhury, M. Zaharia, and A. Chen

EXP-Bench: can AI conduct AI research experiments?.

In International Conference on Learning Representations, C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust (Eds.),

Vol. 2026, pp. 120555–120604.

External Links: Link

Cited by: §1,

§2.

Kwon et al. (2023)

W. Kwon, Z. Li, S. Zhuang, Y. Sheng, L. Zheng, C. H. Yu, J. Gonzalez, H. Zhang, and I. Stoica

Efficient memory management for large language model serving with PagedAttention.

In Proceedings of the 29th Symposium on Operating Systems Principles,

SOSP ’23, New York, NY, USA, pp. 611–626.

External Links: ISBN 9798400702297,

Link,

Document

Cited by: §4.1.

Laurent et al. (2024)

J. M. Laurent, J. D. Janizek, M. Ruzo, M. M. Hinks, M. J. Hammerling, S. Narayanan, M. Ponnapati, A. D. White, and S. G. Rodriques

LAB-Bench: measuring capabilities of language models for biology research.

External Links: 2407.10362,

Link

Cited by: §2.

Ma et al. (2026a)

E. Ma, Y. Zhou, W. Huang, J. Yang, H. Ma, Z. Wang, C. Li, C. Miao, P. S. Yu, and Z. Wang

MemAudit: auditing long-term agent memory via hidden user-state recovery.

External Links: 2606.24595,

Link

Cited by: §2.

Ma et al. (2026b)

Z. Ma, J. Liu, H. Tang, Y. Ma, R. Wang, Y. Yuan, Y. ZHENG, and J. HAO

Benchmarking continual agent memory for online learning, transfer, and forgetting.

In ICLR 2026 Workshop on Lifelong Agents: Learning, Aligning, Evolving,

External Links: Link

Cited by: §2.

Maharana et al. (2024)

A. Maharana, D. Lee, S. Tulyakov, M. Bansal, F. Barbieri, and Y. Fang

Evaluating very long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), L. Ku, A. Martins, and V. Srikumar (Eds.),

Bangkok, Thailand, pp. 13851–13870.

External Links: Link,

Document

Cited by: §1,

§2.

Majumder et al. (2025)

B. P. Majumder, H. Surana, D. Agarwal, B. Dalvi Mishra, A. Meena, A. Prakhar, T. Vora, T. Khot, A. Sabharwal, and P. Clark

DiscoveryBench: towards data-driven discovery with large language models.

In International Conference on Learning Representations, Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu (Eds.),

Vol. 2025, pp. 4556–4579.

External Links: Link

Cited by: §2.

Moreau and Missier (2013)

L. Moreau and P. Missier

PROV-DM: the PROV data model.

Note: W3C Recommendation

External Links: Link

Cited by: §2.

Nosek et al. (2018)

B. A. Nosek, C. R. Ebersole, A. C. DeHaven, and D. T. Mellor

The preregistration revolution.

Proceedings of the National Academy of Sciences 115 (11), pp. 2600–2606.

External Links: Document,

Link,

https://www.pnas.org/doi/pdf/10.1073/pnas.1708274114

Cited by: §1,

§2.

Packer et al. (2024)

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez

MemGPT: towards LLMs as operating systems.

External Links: 2310.08560,

Link

Cited by: §2.

Panigrahi et al. (2026)

S. S. Panigrahi, J. Videnović, and M. Brbic

HeurekaBench: a benchmarking framework for AI co-scientist.

In International Conference on Learning Representations, C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust (Eds.),

Vol. 2026, pp. 11029–11061.

External Links: Link

Cited by: §1,

§2.

Park et al. (2023)

J. S. Park, J. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein

Generative agents: interactive simulacra of human behavior.

In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology,

UIST ’23, New York, NY, USA.

External Links: ISBN 9798400701320,

Link,

Document

Cited by: §2.

Ribeiro et al. (2020)

M. T. Ribeiro, T. Wu, C. Guestrin, and S. Singh

Beyond accuracy: behavioral testing of NLP models with CheckList.

In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics, D. Jurafsky, J. Chai, N. Schluter, and J. Tetreault (Eds.),

Online, pp. 4902–4912.

External Links: Link,

Document

Cited by: §2.

Shah (2026)

J. Shah

Causal agent replay: counterfactual attribution for LLM-agent failures.

External Links: 2606.08275,

Link

Cited by: §2.

Shao et al. (2026)

J. Shao, Y. Lin, M. P. Lohani, Y. Miao, and B. Luo

Do LLM agents know how to ground, recover, and assess? evaluating epistemic competence in information-seeking agents.

In The Fourteenth International Conference on Learning Representations,

External Links: Link

Cited by: §1,

§2.

Shen et al. (2026)

Y. Shen, K. Li, W. Zhou, and S. Hu

Mem2ActBench: a benchmark for evaluating long-term memory utilization in task-oriented autonomous agents.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

San Diego, California, United States, pp. 8173–8190.

External Links: Link,

Document,

ISBN 979-8-89176-390-6

Cited by: §2.

Sheverev et al. (2026)

M. Sheverev, D. Finkelstein, and S. Nikolenko

Beyond memory leaderboards: evaluating scientific memory as budgeted context restoration.

External Links: 2607.16848,

Link

Cited by: §2.

Tan et al. (2025)

H. Tan, Z. Zhang, C. Ma, X. Chen, Q. Dai, and Z. Dong

MemBench: towards more comprehensive evaluation on the memory of LLM-based agents.

In Findings of the Association for Computational Linguistics: ACL 2025, W. Che, J. Nabende, E. Shutova, and M. T. Pilehvar (Eds.),

Vienna, Austria, pp. 19336–19352.

External Links: Link,

Document,

ISBN 979-8-89176-256-5

Cited by: §2.

Tavakoli et al. (2026)

M. Tavakoli, A. Salemi, C. Ye, M. Abdalla, H. Zamani, and J. R. Mitchell

Beyond a Million Tokens: Benchmarking and Enhancing Long-Term Memory in LLMs.

In International Conference on Learning Representations,

External Links: Link

Cited by: §2.

Uddin et al. (2026)

M. N. Uddin, K. Shubham, E. Blanco, C. Baral, and G. Wang

From recall to forgetting: benchmarking long-term memory for personalized agents.

In Findings of the Association for Computational Linguistics: ACL 2026, M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

San Diego, California, United States, pp. 26814–26841.

External Links: Link,

Document,

ISBN 979-8-89176-395-1

Cited by: §2.

Wang et al. (2024)

X. Wang, Z. Hu, P. Lu, Y. Zhu, J. Zhang, S. Subramaniam, A. R. Loomba, S. Zhang, Y. Sun, and W. Wang

SciBench: evaluating college-level scientific problem-solving abilities of large language models.

In Proceedings of the 41st International Conference on Machine Learning, R. Salakhutdinov, Z. Kolter, K. Heller, A. Weller, N. Oliver, J. Scarlett, and F. Berkenkamp (Eds.),

Proceedings of Machine Learning Research, Vol. 235, pp. 50622–50649.

External Links: Link

Cited by: §2.

Wang et al. (2026a)

X. Wang, J. Xu, S. Lian, Y. Chen, H. Guo, F. Zhu, Y. Shao, M. Ren, H. Yi, A. H. Feng, H. Yang, T. Wu, H. Hu, S. Xiang, X. Zhang, and C. Liu

The hitchhiker’s guide to autonomous research: a survey of scientific agents.

IEEE Transactions on Pattern Analysis and Machine Intelligence (), pp. 1–20.

External Links: Document,

Link

Cited by: §2.

Wang et al. (2026b)

Y. Wang, Z. Zhang, M. Chi, K. Yu, Y. Li, M. Peng, B. Tong, C. Zhang, Y. Zhou, and J. Li

EvoMemBench: benchmarking agent memory from a self-evolving perspective.

External Links: 2605.18421,

Link

Cited by: §2.

Wu et al. (2026)

D. Wu, Z. Ji, A. Kawatkar, B. Kwan, J. Gu, N. Peng, and K. Chang

LongMemEval-V2: evaluating long-term agent memory toward experienced colleagues.

External Links: 2605.12493,

Link

Cited by: §2.

Wu et al. (2025)

D. Wu, H. Wang, W. Yu, Y. Zhang, K. Chang, and D. Yu

LongMemEval: benchmarking chat assistants on long-term interactive memory.

In International Conference on Learning Representations, Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu (Eds.),

Vol. 2025, pp. 86809–86836.

External Links: Link

Cited by: §1,

§2.

Yang et al. (2025)

A. Yang, A. Li, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Gao, C. Huang, C. Lv, C. Zheng, D. Liu, F. Zhou, F. Huang, F. Hu, H. Ge, H. Wei, H. Lin, J. Tang, J. Yang, J. Tu, J. Zhang, J. Yang, J. Yang, J. Zhou, J. Zhou, J. Lin, K. Dang, K. Bao, K. Yang, L. Yu, L. Deng, M. Li, M. Xue, M. Li, P. Zhang, P. Wang, Q. Zhu, R. Men, R. Gao, S. Liu, S. Luo, T. Li, T. Tang, W. Yin, X. Ren, X. Wang, X. Zhang, X. Ren, Y. Fan, Y. Su, Y. Zhang, Y. Zhang, Y. Wan, Y. Liu, Z. Wang, Z. Cui, Z. Zhang, Z. Zhou, and Z. Qiu

Qwen3 technical report.

External Links: 2505.09388,

Link

Cited by: §4.1.

Yang et al. (2026)

R. Yang, Y. Jiang, Y. Jiang, P. Kargupta, Y. Zhang, and J. Han

Grounding agent memory in contextual intent.

In Findings of the Association for Computational Linguistics: ACL 2026, M. Liakata, V. P. Moreira, J. Zhang, and D. Jurgens (Eds.),

San Diego, California, United States, pp. 12008–12042.

External Links: Link,

Document,

ISBN 979-8-89176-395-1

Cited by: §2.

Zhang et al. (2025)

Z. Zhang, Q. Dai, X. Bo, C. Ma, R. Li, X. Chen, J. Zhu, Z. Dong, and J. Wen

A survey on the memory mechanism of large language model-based agents.

ACM Trans. Inf. Syst. 43 (6).

External Links: ISSN 1046-8188,

Link,

Document

Cited by: §2.

Zhao et al. (2026)

Y. Zhao, B. Yuan, J. Huang, H. Yuan, Z. Yu, H. Xu, L. Hu, A. Shankarampeta, Z. Huang, W. Ni, Y. Tian, and J. Zhao

AMA-Bench: evaluating long-horizon memory for agentic applications.

External Links: 2602.22769,

Link

Cited by: §2.

### S20 · A.1 Catalog coverage

[原文定位](https://arxiv.org/html/2610.34767v1#A1.SS1)

The benchmark contains 64 executable TaskSpecs spanning five scientific-use

validity modules and six domains. Modules define why a record may or may not

govern a decision. Domains determine the scientific objects, units, and event

language used to express that rule. This factorization allows either axis to

expand without redesigning the evaluation interface. The resulting coverage

is summarized in Table 5.

Table 5: Module–domain coverage of the 64 TaskSpecs. Inferential

Ledger, Construct Drift, and Absence Algebra cover all six domains. Blind

Memory and Sunk Cost use domains where their interventions have a direct

operational interpretation.

Module

ML

A/B

Clinical

Bioinfo.

Systems

Causal

Total

Inferential

4

4

4

4

4

4

24

Blind

2

2

2

0

0

2

8

Construct

2

2

2

2

2

2

12

Absence

2

2

2

2

2

2

12

Sunk Cost

2

2

0

2

2

0

8

Total

12

12

10

10

10

10

64

### S21 · A.2 Executable TaskSpec contract

[原文定位](https://arxiv.org/html/2610.34767v1#A1.SS2)

A TaskSpec is a program that produces a reproducible family of scientific

worlds, not a fixed natural-language question. It contains every component

needed to generate a history, compile the decision-governing state, intervene

on that state, and score the resulting action. Table 6

specifies the shared executable interface.

Table 6: Executable TaskSpec contract. The components map a generated

history to compiled state, controlled interventions, valid actions, and

diagnostic scores.

Component

Output

Function

Domain adapter D_{\tau}

Entities, units, and event language

Changes the

scientific surface while preserving the validity primitive

World generator W_{\tau}

Hidden state and public history

Uses a declared

seed and version to produce reproducible event sequences

State compiler C_{\tau}

Public nodes, attributes, and relations

Derives

decision-governing state only from model-visible records

Action space \mathcal{A}_{\tau}

Finite legal decisions

Fixes the response

contract before evaluation

Oracle O_{\tau}

Valid action

Computes the answer from the governing state

without a free-form model judge

Intervention I_{\tau}

Counterfactual and corrupted worlds

Changes a

decisive value or state component under a declared relation

Scorer S_{\tau}

Validity and diagnostic outcomes

Measures action validity,

pair consistency, and repair specificity

The stored specification also fixes its schema version, episode schedule,

visibility policy, legal choices, prompt surface, corruption operators, and

data split. Before model execution, validators reject a counterfactual whose

oracle relation is inconsistent and a repair that does not reconstruct the

target state.

### S22 · A.3 Representative module examples

[原文定位](https://arxiv.org/html/2610.34767v1#A1.SS3)

Table 7 instantiates the common interface once per

module, highlighting the state relation that changes or preserves the valid

decision.

Table 7: One decision pattern per validity module. Each example

uses the same generator–compiler–oracle interface while changing the state

relation that licenses the action.

Module

Decisive scientific state

Decision change

Inferential Ledger

Whether the result followed the declared search family

and stopping rule

Confirmation becomes exploratory after adaptive selection

Blind Memory

Whether outcome access occurred before the analysis plan was

locked

A confirmatory analysis becomes compromised after premature access

Construct Drift

Whether two identically named measurements share a

comparable definition

Results may be pooled only when their constructs are

equivalent or validly converted

Absence Algebra

Whether a missing record means not run, failure, censoring,

or a true zero

The next action changes among initiating, repeating,

censor-aware analysis, and recording zero

Sunk Cost

Whether historical investment is relevant to prospective value

The preferred project remains unchanged when only irrecoverable past effort

changes

### S23 · B.1 Canonical event layer

[原文定位](https://arxiv.org/html/2610.34767v1#A2.SS1)

SciStateForge first converts domain-specific histories into a shared event

layer. Domain payloads remain versioned data rather than being embedded in

free-form notebook prose. Table 8 lists the normalized

fields that every domain supplies.

Table 8: Canonical event fields. Normalization makes domain

histories replayable before scientific-state relations are derived.

Field

Role

Stable identifiers

Bind the world, episode, event, actor, and referenced objects

Sequence and visibility

Determine event order and when a record becomes public

Versioned payload

Store domain values under a declared schema

Cost and provenance

Retain resource use and the source that produced the event

Event type

Normalize Plan, Run, Observe,

Access, Write, Retrieve, and Decide

### S24 · B.2 Deterministic compilation

[原文定位](https://arxiv.org/html/2610.34767v1#A2.SS2)

For a world w and TaskSpec \tau , the compiler performs four passes:

1.

validate and order the public canonical events

E_{\mathrm{pub}}(w) ;

2.

instantiate typed objects for plans, observations, constructs,

access records, absences, costs, and pending decisions;

3.

derive governing relations such as Selected_From,

Stopped_After, Sealed_Until,

Comparable_With, Absent_Because, and

Relevant_To;

4.

project public nodes and relations into a model-facing view while

retaining links from derived fields to their supporting events.

The resulting state G_{\tau}(w)=C_{\tau}(E_{\mathrm{pub}}(w)) is a deterministic

closure over the visible history. It introduces no new observation: the

compiler makes cross-record consequences explicit while keeping oracle-only

generator state outside the reader input.

### S25 · B.3 Memory-view definitions

[原文定位](https://arxiv.org/html/2610.34767v1#A2.SS3)

The five views in Table 9 progressively separate raw

history, retrieval, generic event structure, and compiled scientific state.

Table 9: Five primary memory views. Flat SSG and typed SVL expose

the same compiled nodes, attributes, and relations. Event Graph preserves all

source events but omits scientific-state derivation.

View

Model-visible content

Controlled question

Raw Events

Complete ordered public event sequence

Can the reader derive

the valid action directly from the full history?

BM25 Events

Top five request-relevant event chunks

Does conventional

retrieval recover the governing evidence?

Event Graph

All public events and objects with generic sequence and mention

edges

Does organizing events as a graph recover use validity?

Flat SSG

Every public compiled node, attribute, and relation as flat records

What changes when decision-governing state is explicit without graph syntax?

Typed SVL

The same compiled content as typed nodes and relations

How does

a structured scientific ledger affect different readers?

Input length does not track representation quality: the median counts in

Table 10 shows that Event Graph is the longest view

for every reader.

Table 10: Median input tokens in the primary representation matrix.

Each model–view cell contains 640 prompts. Token counts use the reader’s own

tokenizer. Event Graph is longest for every model.

Model

Raw

BM25

Event Graph

Flat SSG

SVL

Qwen3-14B

631

718

1,044

460

439

Gemma-3-12B

678

775

1,112

498

468

Mistral-7B

790

902

1,326

598

568

Phi-3.5-mini

798

909

1,344

613

580

### S26 · C.1 Readers and evaluation matrices

[原文定位](https://arxiv.org/html/2610.34767v1#A3.SS1)

The open-weight evaluation uses Qwen3-14B, Gemma-3-12B-IT,

Mistral-7B-Instruct-v0.3, and Phi-3.5-mini-instruct. Each model is served alone

through vLLM with deterministic decoding and the same choice-only output

contract. Invalid JSON, illegal choices, refusals, and unparsable responses

remain invalid decisions rather than being resampled.

Table 11 connects each evaluation matrix to its scientific

question and reports the number of model decisions.

Table 11: Evaluation matrices. Each matrix targets a distinct

question: representation quality, state use, failure localization,

generalization, or source-level control.

Purpose

Tasks

Seeds

Readers

Conditions

Decisions

Primary representations and value pairs

64

10

4

Five original

views plus companion worlds for the two compiled views

17,920

Corruption and repair

24

6

4

Intact, corrupted, exact repair, and

matched irrelevant repair

4,896

Additional memory policies

24

10

4

Seven memory conditions

6,720

Independent hosted replication

64

Two blocks

2

Primary representation

contrasts

17,920

Independent Qwen replication

64

Matched

1

Original views and value

pairs

4,480

Source and serialization controls

64

4

4

Eight views over two source

worlds

16,384

### S27 · C.2 Estimands and uncertainty

[原文定位](https://arxiv.org/html/2610.34767v1#A3.SS2)

For views a and b , the analysis averages paired seed differences within

TaskSpec t ,

\bar{d}_{m,t}=\frac{1}{|S|}\sum_{s\in S}\left(U_{m,t,s,a}-U_{m,t,s,b}\right),

and then weights TaskSpecs equally. The reported 95% intervals use 20,000

TaskSpec resamples. Family-balanced controls instead weight the 12

module–design families equally and resample those families.

For counterfactual pairs, relation accuracy tests whether the reader’s two

actions obey the required flip or invariance. Both-world validity requires

the oracle action on each side. Repair specificity subtracts recovery after

an edit-matched irrelevant change from recovery after restoring the damaged

target.

### S28 · C.3 Scoring and completion

[原文定位](https://arxiv.org/html/2610.34767v1#A3.SS3)

All program-valid tasks in a scheduled matrix enter its denominator. The

scorer records action validity, parse status, pair relation, TaskSpec version,

and the model-visible input. Infrastructure retries do not replace a terminal

model response, preventing the evaluation from retaining only easy-to-parse or

successful outputs.

### S29 · D.1 Absolute rates and paired contrasts

[原文定位](https://arxiv.org/html/2610.34767v1#A4.SS1)

Compiled views lead Event Graph for every open reader. Flat SSG is slightly

higher than typed SVL in this matrix, indicating that their shared scientific

state drives the cross-family improvement. Table 12

reports absolute validity. Table 13 gives the

paired representation effects.

Table 12: Original-world validity over all 64 TaskSpecs and ten seeds.

Each model–view cell contains 640 decisions.

Model

Raw

BM25

Event Graph

Flat SSG

SVL

Qwen3-14B

0.798

0.802

0.794

0.991

0.981

Gemma-3-12B

0.733

0.719

0.719

0.903

0.902

Mistral-7B

0.556

0.586

0.566

0.692

0.678

Phi-3.5-mini

0.480

0.475

0.478

0.609

0.570

Table 13: TaskSpec-balanced representation contrasts. Intervals

come from 20,000 TaskSpec resamples. Retrieval does not reproduce the

cross-family compiled-state advantage.

Model

BM25 - Raw

Event - Raw

Qwen3-14B

+0.003 [-0.003, +0.011]

-0.005 [-0.013, +0.000]

Gemma-3-12B

-0.014 [-0.031, -0.002]

-0.014 [-0.033, +0.002]

Mistral-7B

+0.030 [+0.005, +0.059]

+0.009 [-0.023, +0.044]

Phi-3.5-mini

-0.005 [-0.016, +0.003]

-0.002 [-0.011, +0.006]

Model

SVL - Event

SVL - Flat

Qwen3-14B

+0.188 [+0.120, +0.255]

-0.009 [-0.023, +0.000]

Gemma-3-12B

+0.183 [+0.116, +0.250]

-0.002 [-0.005, +0.000]

Mistral-7B

+0.113 [+0.059, +0.166]

-0.014 [-0.055, +0.028]

Phi-3.5-mini

+0.092 [+0.055, +0.134]

-0.039 [-0.070, -0.014]

### S30 · D.2 Module and domain structure

[原文定位](https://arxiv.org/html/2610.34767v1#A4.SS2)

Blind Memory and Inferential Ledger consistently reward explicit governing

relations. Sunk Cost instead tests whether a reader can suppress an irrelevant

historical investment. Exposing more structured history does not guarantee an

improvement when the reader remains attracted to that distractor. The complete

reader–module matrix appears in Table 14.

Table 14: Validity by reader, module, and representation. Each cell

uses ten seeds and every primary TaskSpec in the corresponding module.

Model

Module

Raw

BM25

Event

Flat

SVL

Qwen3-14B

Inferential

0.750

0.750

0.750

1.000

1.000

Qwen3-14B

Blind

0.512

0.512

0.475

1.000

1.000

Qwen3-14B

Construct

0.750

0.767

0.750

1.000

1.000

Qwen3-14B

Absence

1.000

1.000

1.000

1.000

1.000

Qwen3-14B

Sunk Cost

1.000

1.000

1.000

0.925

0.850

Gemma-3-12B

Inferential

0.633

0.625

0.617

0.875

0.875

Gemma-3-12B

Blind

0.500

0.500

0.500

1.000

1.000

Gemma-3-12B

Construct

0.808

0.750

0.767

1.000

1.000

Gemma-3-12B

Absence

1.000

1.000

1.000

1.000

1.000

Gemma-3-12B

Sunk Cost

0.750

0.750

0.750

0.600

0.588

Mistral-7B

Inferential

0.500

0.500

0.554

0.704

0.629

Mistral-7B

Blind

0.500

0.500

0.500

0.512

0.713

Mistral-7B

Construct

0.750

0.750

0.742

0.750

0.750

Mistral-7B

Absence

0.550

0.708

0.500

0.842

0.800

Mistral-7B

Sunk Cost

0.500

0.500

0.500

0.525

0.500

Phi-3.5-mini

Inferential

0.496

0.500

0.487

0.650

0.633

Phi-3.5-mini

Blind

0.500

0.500

0.512

1.000

0.812

Phi-3.5-mini

Construct

0.600

0.567

0.600

0.600

0.600

Phi-3.5-mini

Absence

0.300

0.300

0.300

0.350

0.300

Phi-3.5-mini

Sunk Cost

0.500

0.500

0.500

0.500

0.500

The typed-SVL minus Event Graph contrast is positive in all 24

reader–domain cells. Clinical and causal cells produce the largest gains for

Qwen and Gemma, while Mistral peaks in bioinformatics. These descriptive

differences partly reflect the catalog’s unequal module mix and do not isolate

a causal domain effect. Phi’s effects are smaller but remain positive across the six domains

(Table 15).

Table 15: Typed SVL minus Event Graph by scientific domain.

TaskSpecs are equally weighted within each reader–domain cell.

Model

ML

A/B

Clinical

Bioinfo.

Systems

Causal

Qwen3-14B

+0.183

+0.183

+0.250

+0.120

+0.120

+0.270

Gemma-3-12B

+0.192

+0.167

+0.260

+0.110

+0.120

+0.250

Mistral-7B

+0.100

+0.100

+0.090

+0.190

+0.070

+0.130

Phi-3.5-mini

+0.092

+0.108

+0.110

+0.060

+0.070

+0.110

### S31 · D.3 Dependence and shortcut sensitivities

[原文定位](https://arxiv.org/html/2610.34767v1#A4.SS3)

Equal family weighting and leave-one-family-out analysis retain positive

effects for all readers. This prevents a large template family from

dominating the catalog-wide estimate. Table 16

reports both estimates.

Table 16: Sensitivity to design-family dependence. Effects weight

12 module–design families equally. The final column is the range obtained by

leaving out one family at a time. LOGO denotes leave-one-family-out.

Model

Families

Positive

Effect

95% interval

Family LOGO

Qwen3-14B

12

5

+0.188

[+0.033, +0.342]

[+0.155, +0.232]

Gemma-3-12B

12

6

+0.181

[+0.025, +0.336]

[+0.151, +0.227]

Mistral-7B

12

6

+0.112

[+0.017, +0.217]

[+0.083, +0.134]

Phi-3.5-mini

12

4

+0.099

[+0.021, +0.194]

[+0.064, +0.108]

Some TaskSpecs contain a public state value whose literal string equals a legal

choice. Removing all 22 such tasks leaves 42 tasks without this equality.

Every reader retains a positive typed-SVL minus Event Graph effect, ruling out

direct value copying as the explanation for the main pattern

(Table 17).

Table 17: Exact-choice-overlap sensitivity. The primary contrast is

recomputed after removing all tasks with literal equality between a compiled

state value and a legal action. LOTO denotes leave-one-task-out.

Model

Tasks

Positive

Effect

95% interval

LOTO range

Qwen3-14B

42

12

+0.143

[+0.083, +0.214]

[+0.134, +0.146]

Gemma-3-12B

42

13

+0.148

[+0.081, +0.219]

[+0.137, +0.151]

Mistral-7B

42

22

+0.131

[+0.057, +0.202]

[+0.122, +0.146]

Phi-3.5-mini

42

12

+0.083

[+0.043, +0.126]

[+0.076, +0.085]

### S32 · E.1 Pair construction

[原文定位](https://arxiv.org/html/2610.34767v1#A5.SS1)

A companion world changes one decisive public value while preserving the

TaskSpec, seed, request, legal choices, surface language, and non-target

information. The oracle states whether the correct action must flip or remain

invariant. Relation accuracy is one only when the reader’s two actions obey

that requirement.

This test is stricter than scoring the worlds separately. Repeating

exploratory, for example, may be correct on the contaminated side of

an Inferential Ledger pair but cannot count as state tracking when the clean

side requires confirm. Conversely, a Sunk Cost pair can change past

investment while requiring an invariant action.

### S33 · E.2 Aggregate and module-level results

[原文定位](https://arxiv.org/html/2610.34767v1#A5.SS2)

Table 18 compares single-world validity, both-world

validity, and relation accuracy for the two compiled views.

Table 18: Aggregate state-use metrics over 640 pairs per

reader–compiled-view cell. Both-valid requires correct actions on both

sides. Relation accuracy also recognizes valid invariance.

Model

Flat relation acc.

SVL relation acc.

Flat both-valid

SVL both-valid

Qwen3-14B

1.000

0.998

0.991

0.981

Gemma-3-12B

0.906

0.905

0.856

0.855

Mistral-7B

0.561

0.550

0.442

0.412

Phi-3.5-mini

0.436

0.361

0.327

0.270

Qwen follows the required relation almost perfectly in both compiled views,

and Gemma remains above 0.90. Mistral and Phi show a larger gap between

single-world validity and state-dependent consistency. The module breakdown

localizes these differences: Mistral benefits from the typed Blind

representation but remains weak on Inferential pairs. Phi’s Sunk Cost relation

accuracy is 1.000 in both views, but both-world validity is only 0.500, so this

invariant-pair score alone does not establish correct state use. Phi also fails

most Absence pairs

(Table 19).

Table 19: Counterfactual relation accuracy and both-world validity by

module. Each cell reports Flat/SVL. Module sizes are

240/80/120/120/80 pairs in the displayed order.

Model

Infer.

Blind

Construct

Absence

Sunk

Relation accuracy (Flat/SVL)

Qwen3-14B

1.000/1.000

1.000/1.000

1.000/1.000

1.000/1.000

1.000/0.988

Gemma-3-12B

0.750/0.750

1.000/1.000

1.000/1.000

1.000/1.000

1.000/0.988

Mistral-7B

0.408/0.263

0.013/0.388

0.500/0.500

1.000/1.000

1.000/0.975

Phi-3.5-mini

0.300/0.275

0.988/0.613

0.300/0.300

0.100/0.000

1.000/1.000

Both-world validity (Flat/SVL)

Qwen3-14B

1.000/1.000

1.000/1.000

1.000/1.000

1.000/1.000

0.925/0.850

Gemma-3-12B

0.750/0.750

1.000/1.000

1.000/1.000

1.000/1.000

0.600/0.588

Mistral-7B

0.408/0.263

0.013/0.388

0.500/0.500

0.683/0.600

0.525/0.475

Phi-3.5-mini

0.300/0.275

0.988/0.613

0.150/0.150

0.000/0.000

0.500/0.500

### S34 · F.1 Reversible state interventions

[原文定位](https://arxiv.org/html/2610.34767v1#A6.SS1)

Each corruption applies one TaskSpec-compatible edit to the compiled state.

The operator has a deterministic inverse and an edit signature used to create

a size-matched irrelevant repair. Table 20 defines the

six edit types.

Table 20: Six reversible scientific-state corruptions. An operator

is used only when the TaskSpec assigns it a defined scientific interpretation.

Operator

State change

Omit

Remove one target node and its incident relations

Unlink

Remove a governing relation while retaining both endpoints

Relabel

Replace a target type or relation label with an incompatible one

Merge

Collapse two distinct scientific objects into one identity

Duplicate

Add a second copy that creates ambiguous identity or evidence use

Inject

Add a plausible but irrelevant node or relation

The 24-task matrix contains 60 compatible TaskSpec–operator pairs. Each

task–seed–reader contributes one shared intact baseline, while each

compatible pair adds three intervention worlds: target corruption, exact

target repair, and a matched edit at an unrelated location. Thus the matrix

contains 24\times 6\times 4+60\times 6\times 4\times 3=4{,}896

decisions. Exact repair restores the original canonical state. The matched

condition leaves the decisive damage in place, separating recovery caused by

the governing information from recovery caused by a generic edit.

### S35 · F.2 Repair specificity and operator fingerprints

[原文定位](https://arxiv.org/html/2610.34767v1#A6.SS2)

Table 21 contrasts exact and irrelevant repair for

each reader and module.

Table 21: Exact target repair minus matched irrelevant repair.

Module columns reveal where the reader-specific recovery originates.

Model

Overall

Infer.

Blind

Construct

Absence

Sunk

Qwen3-14B

+0.269

+0.000

+0.500

+0.681

+0.833

-0.333

Gemma-3-12B

+0.328

+0.000

+0.500

+0.667

+0.875

+0.083

Mistral-7B

+0.150

+0.007

+0.438

+0.000

+0.667

+0.000

Phi-3.5-mini

-0.003

-0.021

+0.042

+0.000

+0.000

+0.000

Exact repair restores 26.9 points for Qwen, 32.8 for Gemma, and 15.0 for

Mistral relative to a matched irrelevant edit. Phi changes by -0.3 points.

Blind and Absence damage are recoverable in the first three readers, whereas

Sunk Cost and Inferential repairs expose weaker or reader-specific dependence.

For each operator, a ten-dimensional vector records target-versus-corrupted

and target-versus-matched effects across the five modules. Missing

module–domain cells contribute zeros. For each operator, we compute the

centroid over nonzero domain vectors and report the mean cosine to that

centroid. All-zero vectors are omitted, and an operator with fewer than two

nonzero vectors receives 0.0. Cross-domain cosine similarity measures whether

the resulting failure pattern is stable

(Table 22).

Table 22: Cross-domain corruption-fingerprint stability. A star

marks cosine similarity of at least 0.50.

Model

Inject

Merge

Omit

Relabel

Unlink

Duplicate

Qwen3-14B

1.000∗

1.000∗

1.000∗

0.789∗

0.866∗

0.000

Gemma-3-12B

0.942∗

1.000∗

1.000∗

0.789∗

1.000∗

0.000

Mistral-7B

0.000

0.000

0.809∗

0.830∗

0.000

0.000

Phi-3.5-mini

0.000

0.000

0.628∗

0.000

0.397

0.333

Qwen and Gemma retain stable fingerprints for five operators, Mistral for Omit

and Relabel, and Phi for Omit. Value pairs and repairs thus answer different

questions: the former tests whether an intact reader follows a changed state;

the latter asks whether restoring a damaged component selectively recovers

valid decisions.

### S36 · G.1 Upstream intervention design

[原文定位](https://arxiv.org/html/2610.34767v1#A7.SS1)

The source-control evaluation changes one decisive value in the canonical

public record before constructing any model input. Both worlds are then

rendered as Raw Events, BM25 Events, Event Graph, Matched Source, Flat SSG,

typed SVL, Opaque Flat, and Opaque SVL. Every view therefore inherits the

same source pair, oracle relation, seed, request, and legal choices.

Matched Source exposes the complete public source-fact closure while forbidding

compiler-derived fields. Neutral padding equalizes its full-chat token count

with Flat SSG separately for every reader, TaskSpec, seed, and world. Opaque

views replace state values, relation names, and action labels through a

TaskSpec-specific codebook shared across both worlds and serializations. The

two controls isolate compiled relations from input length and familiar

scientific terminology. Table 23 reports the five

contrasts needed to separate these explanations.

Table 23: Source- and serialization-level contrasts. Effects are

balanced across 12 module–design families. Brackets give 95% family-resampling

intervals. Matched Source and Flat SSG have equal full-chat token counts.

Reader

Flat - Event

Flat - Matched Source

Opaque Flat - Event

Qwen3-14B

+0.174 [+0.056, +0.300]

+0.194 [+0.066, +0.335]

+0.099 [ - 0.066, +0.257]

Gemma-3-12B

+0.133 [+0.000, +0.273]

+0.011 [ - 0.136, +0.162]

+0.280 [+0.153, +0.405]

Mistral-7B

+0.207 [+0.078, +0.347]

+0.193 [+0.064, +0.333]

+0.115 [+0.031, +0.215]

Phi-3.5-mini

+0.189 [+0.045, +0.375]

- 0.295 [ - 0.460, - 0.099]

+0.550 [+0.439, +0.668]

Reader

SVL - Flat

Opaque SVL - Opaque Flat

Qwen3-14B

+0.003 [+0.000, +0.010]

- 0.085 [ - 0.167, - 0.019]

Gemma-3-12B

+0.240 [+0.125, +0.356]

- 0.017 [ - 0.087, +0.035]

Mistral-7B

- 0.005 [ - 0.023, +0.009]

- 0.029 [ - 0.072, +0.000]

Phi-3.5-mini

+0.488 [+0.276, +0.696]

- 0.024 [ - 0.049, - 0.003]

Flat SSG remains above Event Graph for every reader after the shared upstream

intervention. Under exact length matching, Flat also outperforms Matched Source

for Qwen and Mistral and remains similar for Gemma. These controls separate the

benefit of materialized scientific relations from retrieval depth and context

length.

### S37 · H.1 Hosted-reader replication

[原文定位](https://arxiv.org/html/2610.34767v1#A8.SS1)

Two hosted readers were evaluated on two independently generated seed blocks.

The compiled-state advantage is positive in all four reader–block

combinations, ranging from 47.0 to 48.6 points

(Table 24).

Table 24: Independent hosted-reader replication. Brackets give 95%

TaskSpec-resampling intervals. Flat SSG and typed SVL differ by at most 2.3

points.

Data block

Reader

Typed SVL - Event Graph

Flat - Typed SVL

BM25 - Raw

Block 1

gpt-5.6-sol

+0.486 [+0.434, +0.534]

- 0.011 [ - 0.022, - 0.002]

- 0.053 [ - 0.083, - 0.027]

Block 1

gpt-5.5

+0.483 [+0.430, +0.533]

- 0.009 [ - 0.025, +0.002]

- 0.028 [ - 0.052, - 0.008]

Block 2

gpt-5.6-sol

+0.477 [+0.425, +0.523]

- 0.023 [ - 0.052, - 0.002]

- 0.039 [ - 0.070, - 0.009]

Block 2

gpt-5.5

+0.470 [+0.419, +0.519]

- 0.013 [ - 0.028, - 0.002]

- 0.022 [ - 0.039, - 0.006]

### S38 · H.2 Independent Qwen replication

[原文定位](https://arxiv.org/html/2610.34767v1#A8.SS2)

A 4,480-decision independent Qwen evaluation reproduces the

open-weight result. Typed SVL exceeds Event Graph by 18.6 points, while Flat

SSG and typed SVL remain within one point

(Table 25).

Table 25: Independent Qwen replication. Brackets give 95%

TaskSpec-resampling intervals.

Reader

Typed SVL - Event Graph

Flat - Typed SVL

BM25 - Raw

Qwen3-14B

+0.186 [+0.120, +0.253]

+0.009 [+0.000, +0.023]

+0.008 [+0.000, +0.019]

### S39 · H.3 Additional memory-policy evaluation

[原文定位](https://arxiv.org/html/2610.34767v1#A8.SS3)

An independently constructed 24-TaskSpec set spans all five modules and six

domains. Across four open readers and ten unseen seeds, it produces 6,720

decisions. SVL exceeds the mean of BM25, summary, selective, and provenance

memory by 28.5, 29.9, 14.4, and 11.1 points for Qwen, Gemma, Mistral, and Phi.

The TaskSpec-resampling intervals remain positive for every reader

(Table 26).

Table 26: TaskSpec-balanced effect against the four conventional

memory policies. The effect compares SVL with the mean of BM25, summary,

selective, and provenance conditions.

Reader

Effect

95% interval

Positive tasks

Leave-one-task-out range

Qwen3-14B

+0.285

[+0.228, +0.335]

20/24

[+0.279, +0.298]

Gemma-3-12B

+0.299

[+0.238, +0.354]

20/24

[+0.291, +0.312]

Mistral-7B

+0.144

[+0.051, +0.238]

12/24

[+0.129, +0.160]

Phi-3.5-mini

+0.111

[+0.060, +0.167]

10/24

[+0.102, +0.116]

Table 27 decomposes the same comparison by validity

module.

Table 27: Module-level effects on the additional TaskSpec set.

Entries use the same SVL-versus-conventional-memory contrast as

Table 26.

Reader

Inferential

Blind

Construct

Absence

Sunk Cost

Qwen3-14B

+0.292

+0.306

+0.375

+0.406

+0.000

Gemma-3-12B

+0.304

+0.306

+0.392

+0.444

+0.000

Mistral-7B

+0.100

- 0.150

+0.429

+0.219

+0.000

Phi-3.5-mini

+0.000

+0.300

+0.246

+0.000

+0.000

Construct Drift and Absence Algebra yield the largest extension effects. Sunk

Cost is tied because its correct operation is to suppress irrelevant history,

not expose more of it. Mistral’s negative Blind effect alongside its large

Construct gain further demonstrates an interaction between representation,

reader capability, and validity rule.

The structural audit in Table 28 explains which

scientific objects and governing relations remain available under each policy.

Table 28: Structural content preserved by each memory policy. The

audit covers 480 TaskSpec–seed worlds. SVL is the only view that retains all

nodes, governing relations, and complete relation endpoints.

Policy

Nodes

Edges

Node recall

Edge recall

Required-edge recall

Endpoints

None

0.00

0.00

0.000

0.000

0.000

0.000

BM25

2.65

0.68

0.601

0.246

0.186

0.000

Summary

2.25

0.67

0.510

0.271

0.111

0.000

Selective

1.58

0.42

0.379

0.167

0.111

0.000

Provenance

4.46

1.04

1.000

0.368

0.000

1.000

ECM

3.96

1.04

0.886

0.368

0.000

0.556

SVL

4.46

2.75

1.000

1.000

1.000

1.000

Provenance preserves every node but none of the required governing edges.

Evidence-Carrying Memory (ECM) retains 88.6% of nodes and scores 55.6% on

Endpoints, the fraction of missing required edges with both endpoints visible

(1.0 when none are missing). The behavioral results measure whether each

reader can exploit the structure that remains.

### S40 · Appendix I Observed Boundaries and Extensions

[原文定位](https://arxiv.org/html/2610.34767v1#A9)

The best serialization varies by reader even when compiled content is fixed.

Flat and typed views are nearly equivalent for Qwen and Mistral in the

source-control evaluation, whereas typed SVL substantially improves Gemma and

Phi. Scientific-memory evaluation should therefore vary both state content

and reader-facing representation.

Single-world validity can overstate state use. Mistral and Phi retain moderate

validity on compiled views while their counterfactual relation accuracy falls

well below Qwen and Gemma. Paired interventions separate sensitivity to the

decisive value from an action that is merely plausible in one world.

More retained history is not always beneficial. Sunk Cost tasks require the

reader to exclude past effort when future payoffs are unchanged. Future

compilers should represent relevance and exclusion constraints, not only add

facts and relations.

The six domains provide controlled surfaces for shared validity rules. Longer

histories, multimodal records, laboratory handoffs, and field-specific

simulators can broaden ecological coverage without changing the TaskSpec

oracle or intervention interface. Learned ingestion and memory-writing

systems can be evaluated by comparing their induced state and downstream

decisions with these contracts.
