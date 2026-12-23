---
schema_version: 1
kind: original_snapshot
title: 'RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM
  Agents'
source_id: paper-6b6f3790-503b-4ce8-9415-361c7df16393
source: arXiv
authors:
- Kang, Qingcan
- Liu, Mingyang
- Kai, Shixiong
- Zhong, Tao
- Yuan, Mingxuan
published_at: '2026-11-17'
source_version: v4
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.22113v4
captured_at: '2026-12-23T13:12:14.578557+00:00'
content_sha256: 5008d9b1dce64047950b37974723c58b19ef4741042265276276529f56e7457d
coverage: full_text
research_coverage: full_text
---

# RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.22113v4)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.22113v4)；响应 SHA-256：`ff227901df86ea0df94954ef615ecd14c567dc2cbce501c29cda30a2b7e67022`；抓取时间：2026-12-23T13:11:24.498844+00:00。
- [text/html](https://arxiv.org/html/2611.22113v4)；响应 SHA-256：`6c28576e672ac28a2b9183f9589294f6322391076a51002364559ca443a8022a`；抓取时间：2026-12-23T13:11:31.295522+00:00。

## 抽取正文

### S1 · RegimeCouncil: Paired-Evidence Routing for Memory Conflict Governance in LLM Agents

[原文定位](https://arxiv.org/html/2611.22113v4)

Qingcan Kang

Email: kang.qingcan@huawei.com

Mingyang LIU

Email: kaishixiong@huawei.com

Shixiong Kai

Affiliation: Huawei Noah’s Ark Lab, Hong Kong

Email: zhongtao5@huawei.com

Tao Zhong

Affiliation: Huawei Noah’s Ark Lab, Hong Kong

Email: Yuan.Mingxuan@huawei.com

Mingxuan Yuan

Email: mingyaliu8-c@my.cityu.edu.hk

Affiliation: City University of Hong Kong, Hong Kong

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.22113v4#abstract1)

A fundamental challenge in long-term LLM agent memory is not only storing and

retrieving facts, but deciding how to use them when they conflict with a

changing world. Facts often become stale without explicit deletion, so conflicts

appear before the store is refreshed. Delayed feedback may show that using an

outdated record hurt on one query, but not whether suppression should remain

fact-local (confined to that fact) or become store-wide (making the agent more

conservative elsewhere). Existing systems typically fix one sharing scope at

design time, whereas the appropriate scope is unknown at decision time and must

be inferred online from delayed outcomes. We formulate this online choice as

memory conflict governance under hidden validity and delayed feedback, and

propose RegimeCouncil, a lightweight router that arbitrates between a

fact-local advisor and a store-wide advisor without retraining the LLM. Each

memory-assisted response is scored against a no-memory anchor via off-path

paired comparison or inverse-propensity estimation from executed actions alone:

a local advisor tracks the queried fact, a global advisor pools recent outcomes

across the store, and an asymmetric meta-governor defaults to the local advisor

unless pooling yields a strictly positive recent utility margin. We prove that

delayed outcomes escape the prompt-only regret floor, that neither fixed scope

suffices alone, and that switching completes within bounded time under bounded

feedback delay. Across LongMemEval, historical drift in TempLAMA and TAQA,

delays up to 96 episodes, and sparse or bandit feedback with Qwen3-30B-A3B and

GPT-4o, RegimeCouncil outperforms the stronger fixed scope in all 30 held-out

settings, gaining 5.2–7.3 points on disagreement episodes and +27.9 points

over standalone cold-start fallback under clustered shifts while reducing

harmful stale-memory exposures at microsecond-level overhead.

††footnotetext: ∗Equal contribution. †Corresponding author.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.22113v4#S1)

Long-term memory enables language agents to personalize decisions across

extended interactions (Park et al., 2023; Packer et al., 2023), yet users’

circumstances, preferences, and external facts inevitably change over time.

Alongside deciding what to store and how to retrieve it, a fundamental question

in agent memory is how the agent should use stored facts when they

conflict with an evolving reality

(Maharana et al., 2024; Wu et al., 2025; Hu et al., 2026).

Most existing frameworks treat conflict resolution as an explicit write-time

operation: once a timestamped correction or replacement value is provided, the

store overwrites or re-ranks the affected entry

(Chhikara et al., 2025; Rasmussen et al., 2025).

In deployed assistants, however, facts routinely become stale silently without

manual deletion, and store updates may wait for asynchronous consolidation.

Conflicts therefore surface before the store is refreshed: a delayed

complaint, thumbs-down, or failed task reveals that acting on a stored record

hurt, without yet providing the replacement value.

The key question is how to govern memory use in this pre-consolidation

window.

Consider an assistant storing user attributes such as city,

commute, and allergy (Figure 1).

A delayed complaint on city reveals that using the stored record hurt,

but not which of three latent regimes holds:

under (1) isolated drift, only city changed while other facts

remain valid, so store-wide suppression would discard useful memories;

under (2) correlated shift (e.g., relocation), related attributes shifted

together, so suppressing city alone repeats stale-memory errors key by

key; and under (3) cold start, a newly queried attribute has no local

history, whereas pooled outcomes across other facts are already informative.

Feedback thus shows that a conflict occurred, but not whether suppression should

remain fact-local or become store-wide.

Figure 1: Pre-consolidation memory conflict governance across three hidden

regimes: (1) isolated drift, where suppression should stay fact-local;

(2) correlated shift, where suppression should become store-wide; and

(3) cold start, where only pooled cross-key evidence is available.

RegimeCouncil defaults to Local, switches to Global when recent revealed

outcomes yield a positive counterfactual margin ( A_{t}>0 ;

Section 3.3), and optionally warm-starts undecided keys via

tie-deferral.

While recent memory architectures advance storage, compression, and retention

(Packer et al., 2023; Chhikara et al., 2025; Rasmussen et al., 2025; Zhou et al., 2026; Zhang et al., 2026; Kang et al., 2026b; Kang et al., 2026a), they typically fix one

sharing scope at design time (Figure 1, Local and

Global rows).

A fact-local (local) policy confines each outcome to the queried

attribute (Zhang et al., 2026; Chhikara et al., 2025; Rasmussen et al., 2025), avoiding

cross-fact interference under isolated drift but failing under correlated shifts

and offering no guidance on unseen keys.

A store-wide (global) policy pools recent outcomes via a shared gate or

recency window, halting correlated failures and warm-starting new keys at the

cost of letting a few volatile attributes disable stable memories.

Deciding online between these scopes—under hidden validity and delayed

feedback—is a sequential decision problem we term memory conflict

governance.

To solve this problem without retraining the LLM or adding user-facing latency,

we propose RegimeCouncil (RC), a lightweight three-module

router.

First, an anchor-referenced scorer isolates whether memory helped or hurt

on each revealed episode by comparing the memory-assisted answer against a

no-memory anchor. This supports both off-path paired evaluation and

unbiased inverse-propensity estimation from executed-action-only bandit

feedback, so raw task difficulty does not masquerade as memory harm.

Second, two advisors operate at complementary scopes: a Local Advisor

tracks only the queried fact and abstains conservatively on local ties to

minimize harmful exposure, while a Global Advisor pools recent outcomes

across all stored facts. For long-delay cold-start coverage, a tie-deferral

variant, RegimeCouncil-TD (RC-TD), instead defers local ties

to global evidence.

Third, an asymmetric Meta Governor follows the Local Advisor by default

and switches to the Global Advisor only when global pooling accumulates a

strictly positive counterfactual utility margin over recent revealed episodes:

Local is the safer default under isolated drift, whereas a Global override

requires strictly positive recent counterfactual gain.

Each module is backed by a formal guarantee: delayed outcome replay is necessary

to escape the prompt-only regret floor (Proposition 1); neither fixed

scope suffices alone, motivating dual advisors

(Proposition 2); and margin-gated arbitration switches

within bounded decisions under delay \tau

(Proposition 3).

Our main contributions are threefold:

(1) Problem and architecture: We formulate memory conflict

governance and introduce RegimeCouncil, an O(1) -time online router

supporting both paired and bandit feedback at 2.29\,\mu\mathrm{s} per

decision and zero added critical-path LLM calls.

(2) Theoretical guarantees: We establish an observation-only regret

floor, linear-regret separations against both fixed scopes, and finite-time

switching bounds under delayed feedback

(Propositions 1–3).

(3) Comprehensive evaluation: Across LongMemEval update streams (16-

and 54-fact pools) and real historical chronologies on TempLAMA and TAQA with

Qwen3-30B-A3B and GPT-4o, RegimeCouncil outperforms the better fixed scope in

all 30 held-out settings ( 33{,}792 episodes), maintains consistent gains

across multi-step delays ( \tau\in[1,96] ), sparse/noisy/bandit feedback, and

clustered shifts ( +27.9 points and 59\% fewer harmful exposures than

standalone cold-start fallback); ablating any module reduces accuracy by

2 – 7 points.

### S4 · Long-term agent memory and knowledge updates.

[原文定位](https://arxiv.org/html/2611.22113v4#S2.SS0.SSS0.Px1)

Agent memory systems extend context via tiered storage, retrieval, and temporal

knowledge graphs (Park et al., 2023; Packer et al., 2023; Chhikara et al., 2025; Rasmussen et al., 2025),

learned compression or item-level utility reweighting

(Zhou et al., 2026; Zhang et al., 2026), and budgeted retention

(Kang et al., 2026b; Kang et al., 2026a).

Benchmarks such as LoCoMo, LongMemEval, and MemoryAgentBench identify outdated

facts and knowledge updates as a primary failure mode over multi-session

dialogues (Maharana et al., 2024; Wu et al., 2025; Hu et al., 2026).

However, standard evaluations expose explicit timestamps in the prompt so a

recency-aware reader can identify the latest write directly, and existing memory

systems fix their feedback scope at design time—updating either the single

accessed record (Zhang et al., 2026; Chhikara et al., 2025; Rasmussen et al., 2025) or a

global retrieval gate.

We instead address silent staleness before store consolidation, dynamically

arbitrating between fact-local and store-wide feedback scopes online.

### S5 · Non-stationarity and feedback sharing scope.

[原文定位](https://arxiv.org/html/2611.22113v4#S2.SS0.SSS0.Px2)

Concept-drift detectors, non-stationary bandits, and strongly adaptive online

learners handle changing environments by discounting older observations along a

single stream (Gama et al., 2014; Besbes et al., 2014; Cheung et al., 2019; Daniely et al., 2015; Jun et al., 2017).

Multi-fact agent memory induces structured non-stationarity across K keys:

facts may drift asynchronously (where cross-fact pooling causes interference) or

shift in correlated clusters (where pooling accelerates recovery).

Rather than tuning a single forgetting window, RegimeCouncil maintains both a

per-key window and a store-wide pooled window and selects the governing scope

online.

### S6 · Expert advice and partial observability.

[原文定位](https://arxiv.org/html/2611.22113v4#S2.SS0.SSS0.Px3)

Switching-expert algorithms track changing best predictors over time

(Herbster & Warmuth, 1998; Daniely et al., 2015), while POMDPs formalize

decision making when latent state is hidden from the current observation

(Krishnamurthy et al., 2016; Jin et al., 2020).

Generic expert-tracking rules treat experts symmetrically without exploiting

relational key structure or per-query baselines.

RegimeCouncil instead pairs memory against a no-memory anchor to cancel

query-difficulty variance (directly or via inverse-propensity bandit estimates)

and applies an asymmetric Meta Governor that defaults to the Local Advisor,

granting Global overrides only when cross-key pooling achieves strictly

positive recent counterfactual gain.

### S7 · 3 Method

[原文定位](https://arxiv.org/html/2611.22113v4#S3)

We first present the online decision setup (§3.1), our paired and

bandit evidence scorers (§3.2), and the three-module

RegimeCouncil router (§3.3; Figure 2),

followed by the formal guarantees that motivate each component

(§3.4).

Figure 2: Overview of RegimeCouncil: (1) query on key k_{t} with hidden

validity chooses memory ( a_{t}{=}1 ) vs. no-memory anchor ( a_{t}{=}0 );

(2) Global pools recent outcomes across all keys while Local reads k_{t} ’s

latest outcome; (3) Meta Governor defaults to Local and switches to Global iff

A_{t}>0 ; (4) delayed feedback updates all three modules.

### S8 · 3.1 Problem setup

[原文定位](https://arxiv.org/html/2611.22113v4#S3.SS1)

An LLM agent maintains a long-term memory store of K tracked facts indexed

by keys k\in\{1,\dots,K\} (such as city, commute, or

allergy).

At each sequential interaction t\in\{1,\dots,T\} , a query arrives for key

k_{t}\in\{1,\dots,K\} with decision-time observation z_{t}\in\mathcal{Z}

(the user prompt together with the retrieved memory record), and the agent must

decide whether to inject that record under hidden validity.

Formally, whether the stored record for k_{t} is valid or stale is governed by

a latent state r_{t}\in\{0,1\} absent from z_{t} when facts change silently

(a collision: the prompt matches the stored record under both states,

while the optimal memory action reverses).

At step t , the router chooses a binary action a_{t}\in\mathcal{A}=\{0,1\} ,

where a_{t}{=}1 injects the stored memory record for k_{t} and a_{t}{=}0

withholds it to answer with the base model alone (the no-memory anchor),

receiving episode utility u_{t}\in[0,1] .

Downstream feedback arrives with a delay of at most \tau\geq 1 steps: prior

to choosing a_{t} , the router observes history

h_{t}=(z_{1:t},a_{1:t-1},\mathcal{F}_{t}) , where \mathcal{F}_{t} contains the

revealed outcomes of completed episodes s\leq t-\tau (and any earlier

arrivals).

The objective is to maximize expected cumulative utility

J_{T}(P)=\mathbb{E}_{P}[\sum_{t=1}^{T}u_{t}] without retraining the LLM.

### S9 · 3.2 Evidence scoring: paired anchor and bandit feedback

[原文定位](https://arxiv.org/html/2611.22113v4#S3.SS2)

Raw task rewards u_{s}\in[0,1] confound memory validity with intrinsic query

difficulty: u_{s}{=}0 may simply mean the question was hard even without

memory, rather than that stored memory was harmful.

RegimeCouncil isolates the causal contribution of memory on each revealed

episode s\in\mathcal{F}_{t} via its paired utility difference:

d_{s}\;=\;u_{s,\mathrm{mem}}-u_{s,0}\;\in\;[-1,1],

where u_{s,\mathrm{mem}}\in[0,1] is the utility with memory injected and

u_{s,0}\in[0,1] is the utility of the no-memory anchor on the same query.

Here d_{s}>0 indicates memory helped, d_{s}<0 indicates stale memory hurt,

and d_{s}=0 is a tie.

Depending on the deployment environment, RegimeCouncil supports two feedback

modes with the exact same downstream routing architecture; both yield a scalar

paired difference d_{s} (or its unbiased estimate \hat{d}_{s} ):

•

Asynchronous paired mode (zero critical-path latency): The user

immediately receives the single response selected by a_{s} . When delayed

feedback (e.g., a correction, complaint, or tool-execution check) arrives, an

off-the-critical-path background response without memory is evaluated against

that same feedback signal (or read from offline evaluation logs), yielding

(u_{s,\mathrm{mem}},u_{s,0}) directly with 0\,\mathrm{ms} added

user-facing latency.

•

Executed-action-only bandit mode (zero extra LLM calls): When

downstream feedback reveals only the scalar outcome u_{s} of the deployed

action a_{s} , mixing \varepsilon -exploration ( \varepsilon{=}0.05 ) with

the router’s proposal gives propensity p_{s}=\Pr(a_{s}{=}1\mid h_{s})\in[\varepsilon,1-\varepsilon] and the unbiased inverse-propensity weighting (IPW) estimator

\hat{d}_{s}\;=\;\frac{\mathds{1}[a_{s}{=}1]\,u_{s}}{p_{s}}-\frac{\mathds{1}[a_{s}{=}0]\,u_{s}}{1-p_{s}},\qquad\mathbb{E}[\hat{d}_{s}\mid h_{s}]=d_{s},

with single-arm utility estimates \hat{u}_{s,\mathrm{mem}}=\mathds{1}[a_{s}{=}1]u_{s}/p_{s}

and \hat{u}_{s,0}=\mathds{1}[a_{s}{=}0]u_{s}/(1-p_{s}) substituting directly into

the modules below.

### S10 · 3.3 RegimeCouncil architecture

[原文定位](https://arxiv.org/html/2611.22113v4#S3.SS3)

All three modules read from the same revealed stream \mathcal{F}_{t} using

event-indexed sliding windows, requiring only O(1) rolling sums per step.

The two advisors embody the store-wide and fact-local scopes, and the Meta

Governor arbitrates when they disagree.

### S11 · Global Advisor.

[原文定位](https://arxiv.org/html/2611.22113v4#S3.SS3.SSS0.Px1)

When a key is queried for the first time or a cluster of facts becomes stale

together, recent outcomes on other keys provide an immediate cross-key signal.

The Global Advisor maintains a window \mathcal{W}_{g}(t) of the W_{g}

most recently revealed paired differences across all keys in

\mathcal{F}_{t} and proposes memory iff their sum is strictly positive:

g_{t}=\mathds{1}\left[\sum_{i\in\mathcal{W}_{g}(t)}d_{i}>0\right].

Global pooling warm-starts unseen keys (Figure 1,

regime 3) and reacts rapidly to correlated shifts (regime 2), but mixes positive

and negative d_{i} when keys drift asynchronously.

### S12 · Local Advisor and cold-start tie handling.

[原文定位](https://arxiv.org/html/2611.22113v4#S3.SS3.SSS0.Px2)

To prevent cross-key interference, the Local Advisor restricts attention

to the W_{\ell} most recently revealed outcomes \mathcal{W}_{\ell}(t;k_{t}) of

the currently queried key k_{t} .

Because a key’s validity is piecewise constant between updates, older outcomes

on k_{t} are more likely to predate a switch; we fix W_{\ell}{=}1 by design

so \ell_{t} tracks the latest revealed outcome d_{\mathrm{last}}(k_{t}) on

key k_{t} (Figure 1, regime 1).

Whenever d_{\mathrm{last}}(k_{t})>0 , \ell_{t}{=}1 ; whenever

d_{\mathrm{last}}(k_{t})<0 , \ell_{t}{=}0 .

When k_{t} has no decisive local signal—at cold start

( \mathcal{W}_{\ell}(t;k_{t}){=}\emptyset ) or when

d_{\mathrm{last}}(k_{t}){=}0 —the conservative default abstains

( \ell_{t}{=}0 ), whereas a tie-deferral variant delegates undecided episodes to

the Global Advisor:

\displaystyle\ell_{t}

\displaystyle=\mathds{1}\!\left[\sum_{i\in\mathcal{W}_{\ell}(t;k_{t})}d_{i}>0\right]

\displaystyle(\textbf{RC},\text{ conservative tie-abstention}),

\displaystyle\ell_{t}^{\mathrm{TD}}

\displaystyle=\begin{cases}g_{t}&\text{if }\mathcal{W}_{\ell}(t;k_{t}){=}\emptyset\text{ or }d_{\mathrm{last}}(k_{t}){=}0,\\

\ell_{t}&\text{otherwise}\end{cases}

\displaystyle(\textbf{RC-TD},\text{ cold-start tie-deferral}).

Because the sum over an empty window is zero, the first rule automatically

yields \ell_{t}{=}0 at cold start, never using memory on an undecided key

unless the Meta Governor overrides. Cold-start tie-deferral instead delegates

undecided local episodes to g_{t} while preserving per-key isolation whenever

d_{\mathrm{last}}(k_{t})\neq 0 , trading a marginal increase in exposure for

higher cold-start coverage under long delays \tau .

### S13 · Meta Governor and online deployment rule.

[原文定位](https://arxiv.org/html/2611.22113v4#S3.SS3.SSS0.Px3)

Whenever g_{t}\neq\ell_{t} , the Meta Governor arbitrates by scoring

each advisor’s counterfactual utility on recent revealed interactions

i\in\mathcal{F}_{t} :

v_{j,i}=\begin{cases}u_{i,\mathrm{mem}}&\text{if advisor }j\in\{g,\ell\}\text{ proposed }1\text{ on }i,\\[2.0pt]

u_{i,0}&\text{otherwise,}\end{cases}\qquad A_{t}=\sum_{i\in\mathcal{W}_{m}(t)}\bigl(v_{g,i}-v_{\ell,i}\bigr),

where \mathcal{W}_{m}(t) indexes the W_{m}\geq 1 most recently revealed

episodes in \mathcal{F}_{t} .

Because \mathcal{W}_{m}(t) is indexed by revealed events rather than

wall-clock steps, A_{t} handles variable delays and missing feedback

naturally.

Here A_{t} measures how much better Global has recently served revealed

episodes than Local; the governor applies an asymmetric rule that keeps

the safer Local default unless Global demonstrates strictly positive recent net

gain (Figure 1, regime 2):

a_{t}\;=\;\begin{cases}g_{t}&\text{if }A_{t}>0\quad(\text{Global override}),\\[2.0pt]

\ell_{t}&\text{otherwise}\quad(\text{Local default}).\end{cases}

With W_{\ell}{=}1 and override threshold 0 ( A_{t}>0 ) fixed by design,

(W_{g},W_{m}) are the only hyperparameters: a wider pooled window W_{g}

averages cross-key evidence smoothly, whereas a shorter governor window W_{m}

tracks sustained shifts promptly.

The routing decision is deterministic apart from \varepsilon -exploration in

bandit mode, and uses only revealed outcomes, adding zero LLM calls or

critical-path latency.

### S14 · 3.4 Theoretical guarantees

[原文定位](https://arxiv.org/html/2611.22113v4#S3.SS4)

We now state three formal guarantees—in the exact order of the modules

above—showing why each component of RegimeCouncil is necessary (complete

proofs in Appendix A).

We formalize silent staleness, bounded delay, and anchor evaluation as follows:

### S15 · Assumption 1 (Decision-time unobservability) .

[原文定位](https://arxiv.org/html/2611.22113v4#Thmassumption1)

On colliding contexts, the latent validity state r_{t} is not a function of

the decision-time observation z_{t} .

### S16 · Assumption 2 (Delayed hindsight recoverability) .

[原文定位](https://arxiv.org/html/2611.22113v4#Thmassumption2)

An outcome generated at step s is revealed by step s+\tau , and the

revealed comparison between using and withholding memory carries the sign of the

regime-optimal action on that episode.

### S17 · Assumption 3 (Anchor-referenced evaluation) .

[原文定位](https://arxiv.org/html/2611.22113v4#Thmassumption3)

For each revealed episode s\in\mathcal{F}_{t} , the router observes

(u_{s,\mathrm{mem}},u_{s,0}) (or unbiased bandit estimates

(\hat{u}_{s,\mathrm{mem}},\hat{u}_{s,0}) under exploration propensity

p_{s}\in[\varepsilon,1-\varepsilon] ).

Let u(a;z,r)=\mathbb{E}[u_{t}\mid a_{t}{=}a,z_{t}{=}z,r_{t}{=}r] denote mean utility

and \rho_{r}(a;z)=\max_{a^{\prime}}u(a^{\prime};z,r)-u(a;z,r)\geq 0 its suboptimality gap.

A context z is \Delta -colliding if visited under both regimes with

\min_{a}[\rho_{0}(a;z)+\rho_{1}(a;z)]\geq\Delta .

For a sequence (z_{t},r_{t}) with colliding-visit share p and minority-regime

share q\in(0,\tfrac{1}{2}] , we compare stationary observation-only policies

\Pi_{\mathrm{obs}}=\{\pi:a_{t}\sim\pi(\cdot\mid z_{t})\} against history-aware

policies \Pi_{\mathrm{hist}}=\{\pi:a_{t}\sim\pi(\cdot\mid h_{t})\} .

### S18 · Proposition 1 (Observation floor and history separation) .

[原文定位](https://arxiv.org/html/2611.22113v4#Thmproposition1)

(i) Floor. Under Assumption 1 and \Delta -collisions

(p,q,\Delta) , every observation-only policy \pi\in\Pi_{\mathrm{obs}}

incurs average regret \frac{1}{T}\mathrm{Regret}_{T}(\pi)\geq\delta:=pq\Delta .

(ii) Separation. If keys switch at most S times in total across K

keys under delay at most \tau (Assumption 2), replaying key

k_{t} ’s latest revealed outcome (the Local Advisor, §3.3)

achieves \frac{1}{T}\mathrm{Regret}_{T}\leq(S+K)m/T , where m is the maximum

visits to a single key within any \tau -step window (e.g., m=\lceil\tau/K\rceil

under round-robin visits); hence \Pi_{\mathrm{hist}} strictly outperforms

\Pi_{\mathrm{obs}} once T>(S+K)m/\delta .

### S19 · Corollary 1 (Model capacity cannot recover missing validity bits) .

[原文定位](https://arxiv.org/html/2611.22113v4#Thmcorollary1)

No stationary feature extractor f(z_{t}) followed by an arbitrary classifier

can reduce average regret below \delta when r_{t} is absent from z_{t} .

### S20 · Proposition 2 (Neither fixed scope is uniformly sufficient) .

[原文定位](https://arxiv.org/html/2611.22113v4#Thmproposition2)

There exist asynchronous-drift streams on which the Global Advisor incurs

\Omega(T) regret relative to the Local Advisor because majority-key outcomes

dominate \mathcal{W}_{g} and misclassify minority keys, and sparse-key streams

on which the Local Advisor incurs \Omega(T) regret relative to the Global

Advisor because unseen or rarely revisited keys lack local history while pooled

evidence is already informative.

### S21 · Proposition 3 (Finite-time switching under delayed feedback) .

[原文定位](https://arxiv.org/html/2611.22113v4#Thmproposition3)

If v_{g,i}-v_{\ell,i}\geq\gamma>0 holds for W_{m} consecutive revealed

episodes, the Meta Governor selects the Global Advisor; if

v_{g,i}-v_{\ell,i}\leq-\gamma holds for W_{m} consecutive revealed

episodes, it selects the Local Advisor. Under feedback delay at most \tau ,

either switch completes within at most W_{m}+\tau decisions from the onset of

the streak.

### S22 · 4 Experiments

[原文定位](https://arxiv.org/html/2611.22113v4#S4)

We evaluate RC and RC-TD (§3.3) along four questions:

(1) whether online scope arbitration outperforms the better fixed-scope advisor

on controlled update streams (§4.1);

(2) whether the frozen router transfers to real-world historical drift

(§4.2);

(3) whether all three modules—and the Meta Governor beyond cold-start

fallback—are necessary across asynchronous and clustered regimes

(§4.3); and

(4) how the router behaves under multi-step delays, imperfect or bandit

feedback, and runtime constraints (§4.4).

Throughout all experiments, the Local Advisor uses a single-outcome window, the

switching threshold is fixed at zero, and the global and arbitration window

sizes (32 and 8) are selected once on disjoint development streams and held

frozen across every benchmark.

We test GPT-4o and Qwen3-30B-A3B (Qwen, about 3B active parameters), caching

completions per item once so all policies observe identical generations.

### S23 · 4.1 Controlled knowledge-update streams

[原文定位](https://arxiv.org/html/2611.22113v4#S4.SS1)

We construct multi-pass update streams from audited knowledge-update sessions in

LongMemEval (Wu et al., 2025).

Because raw benchmark dialogues contain explicit timestamps that reduce

staleness detection to surface recency reading rather than hidden validity

(Assumption 1), we remove explicit temporal cues with a deterministic

lexical filter and govern validity changes through a hidden schedule.

Our protocol separates two timescales: the store refresh interval (every 6K

episodes, or 96 episodes on the 16-key pool, modeling batched consolidation) and

the outcome revelation delay \tau (fixed at \tau=1 in

Sections 4.1–4.2 to isolate consolidation

lag, then varied from 1 to 96 in §4.4).

In the primary Block-Switch family, two cohorts of eight keys flip in opposite

directions near mid-horizon across 22 passes (352 episodes), with Schedules A

and B using independent seeds for visit order and switch timing.

Because both advisors choose the same action whenever g_{t}=\ell_{t} , routing

decisions differ only on the label-free disagreement slice ( g_{t}\neq\ell_{t} );

we therefore report disagreement-slice accuracy, its gain over the better

fixed-scope advisor, and full-stream accuracy.

Table 1: Main results on Schedules A and B: disagreement-slice accuracy (%) and

full-stream accuracy (%) with key-cluster bootstrap 95% CIs (5,000

replicates). Best G/L denotes the better fixed-scope advisor \max(G,L) , and

Agree-only removes the Meta Governor (§4.3). Jointly

resampling all four runs yields +5.1 [2.3, 8.1] on the disagreement slice and

+1.9 [0.9, 3.1] full-stream.

Disagreement Slice ( g_{t}\neq\ell_{t} )

Full Stream (352 ep.)

Schedule

Model

n_{\mathrm{dis}}

RC

Best G/L

Agree-only

Slice Gap

RC

Best G/L

Full Gap [95% CI]

Schedule A

Qwen

110

87.3

80.0

65.5

+7.3

70.2

67.9

+2.3 [0.0, 3.4]

GPT-4o

134

84.3

79.1

67.2

+5.2

73.3

71.3

+2.0 [0.0, 3.4]

Schedule B

Qwen

151

83.4

78.1

76.2

+5.3

71.6

69.3

+2.3 [–0.3, 4.0]

GPT-4o

146

82.9

77.4

76.0

+5.5

73.0

70.7

+2.3 [–0.3, 3.7]

Table 1 shows that RegimeCouncil outperforms \max(G,L)

by +5.2 to +7.3 disagreement-slice points (+2.0 to +2.3 full-stream), whereas

Agree-only—which drops the Meta Governor and uses memory only when both

advisors concur (§4.3)—trails at 65.5%–76.2%.

Crucially, the better fixed scope itself reverses across streams—Local

leads on Schedule A and Global leads on Schedule B for both LLMs—so any

design-time choice is suboptimal on one stream, exactly as

Proposition 2 predicts, while RegimeCouncil adapts to both

without retuning (selecting an action at least as accurate as the alternative

advisor on 94%–98% of disagreements; worked examples in

Appendix D).

Scaling up to the 54-key LongMemEval pool at matched refresh interval 324

(Table 2) yields +6.0 to +9.7 slice points, with all eight 95%

bootstrap CIs above zero.

Across all 30 held-out settings ( 33{,}792 episodes from 15 streams on both

LLMs: 16-key Block-Switch A/B/C, Independent-Switch A/B, and Poisson-Flip A/B;

54-key Block-Switch A/B and Independent-Switch A/B; and TempLAMA A/B and

TAQA A/B; Appendix B), RegimeCouncil outperforms \max(G,L)

in every setting (+7.3 median slice points for RC and +9.8 for RC-TD).

Table 2: Scale-up to the 54-key LongMemEval pool (refresh interval 324, frozen

windows): disagreement-slice gap over \max(G,L) (points) with key-bootstrap

95% CIs (5,000 replicates). All eight intervals exclude zero.

Qwen3-30B-A3B

GPT-4o

Schedule Family

Schedule A

Schedule B

Schedule A

Schedule B

Block-Switch

+6.0 [0.6, 9.1]

+8.4 [4.1, 10.0]

+8.5 [3.0, 11.5]

+9.0 [3.7, 10.6]

Independent-Switch

+8.6 [5.1, 10.1]

+9.2 [5.7, 10.7]

+9.2 [4.6, 11.7]

+9.7 [7.0, 12.4]

### S24 · 4.2 Transfer to real-world historical drift

[原文定位](https://arxiv.org/html/2611.22113v4#S4.SS2)

To evaluate naturally occurring drift beyond synthetic schedules, we test the

same frozen router on 120 evolving Wikidata facts from TempLAMA

(Dhingra et al., 2022) (2010–2020) and 100 evolving Wikipedia-table questions

from TAQA (Zhao et al., 2024) (2000–2023).

Each fact transitions at its true historical change year, with explicit dates

removed under Assumption 1 and the store refresh interval matched at

6K episodes.

As shown in Table 3, RegimeCouncil attains 81.5%–86.2%

disagreement-slice accuracy, outperforming the better fixed-scope advisor by

+7.2 to +18.1 slice points (+3.0 to +5.4 full-stream points), with all eight

95% confidence intervals strictly above zero.

On TempLAMA with GPT-4o, early concentrated switches turn Global’s pooled

window negative and over-suppress keys that have not yet switched, while

one-step lag and cold-start ties leave fixed Local behind during the early

cluster (reducing both fixed scopes to \approx 66\% ); the Meta Governor

overrides during the cluster and reverts to Local on still-valid keys,

maintaining 83.6%–84.2% (+17.5 to +18.1 points).

Table 3: Real-world historical drift on TempLAMA (120 keys) and TAQA (100

keys): disagreement-slice accuracy (%) under true historical switch years and

frozen windows. All eight 95% bootstrap CIs exclude zero.

Disagreement Slice ( g_{t}\neq\ell_{t} , Sched. A / B)

Benchmark

Model

Sched.

n_{\mathrm{dis}}

RC

Best G/L

Slice Gap

95% CI

TempLAMA

Qwen

A / B

1105 / 1109

85.4 / 86.2

78.2 / 78.8

+7.2 / +7.4

[5.8, 8.9] / [6.0, 9.1]

GPT-4o

A / B

786 / 793

84.2 / 83.6

66.2 / 66.1

+18.1 / +17.5

[15.2, 20.5] / [14.6, 19.8]

TAQA

Qwen

A / B

856 / 848

83.4 / 84.0

74.6 / 75.0

+8.8 / +9.0

[6.4, 10.8] / [7.0, 11.1]

GPT-4o

A / B

702 / 682

81.5 / 82.4

69.8 / 70.1

+11.7 / +12.3

[9.1, 14.7] / [9.5, 15.6]

### S25 · 4.3 Module ablations and necessity of the Meta Governor

[原文定位](https://arxiv.org/html/2611.22113v4#S4.SS3)

Ablating any module of RegimeCouncil lowers accuracy across benchmarks and

models (Appendix B.4, Table 7).

On Schedule A, removing the Global Advisor lowers full-stream accuracy by

2.0–2.3 points across Qwen and GPT-4o, while removing the Local Advisor

lowers accuracy by 3.7–6.0 points and more than doubles harmful

stale-memory exposures on GPT-4o (rising from 9 to 19 episodes).

Removing the Meta Governor reduces full-stream accuracy by 6.5–6.8

points (17.2–21.8 points on disagreements), with comparable drops of

3.0–7.0 points on TempLAMA and TAQA.

Table 4: Arbitration comparison across Case 1 (30 held-out settings,

33,792 episodes: mean full-stream accuracy %, median slice gap, and total

harmful episodes), Case 2 (54-key clustered shifts: slice accuracy % and

harmful episodes in parentheses), and Case 1+2 (54-key two-stage stream:

asynchronous updates followed by store-wide flips).

Case 1: 30 Held-Out Streams

Case 2: Clustered Shifts

Case 1+2

Routing Policy

Full

Gap

Total Harm

Sync-Multi

Sync-Switch

Two-Stage

Follow-recent-winner

71.7

+8.0

746 (2.21%)

94.2

93.5 (37)

69.5 (65)

Fixed Share ( \eta=2,\alpha=0.3 )

71.7

+8.0

746 (2.21%)

94.2

93.5 (37)

66.8 (74)

CUSUM on surplus

71.3

+7.8

746 (2.21%)

93.1

92.8 (41)

67.1 (70)

Local + tie-deferral (no Meta)

72.4

+9.7

752 (2.23%)

66.3

91.3 (91)

69.7 (102)

RC (conservative)

71.6

+7.3

707 (2.09%)

94.2

93.5 (37)

68.2 (75)

RC-TD (tie-deferral)

72.3

+9.8

748 (2.21%)

94.2

93.8 (40)

71.2 (77)

We next ask whether the Meta Governor can be replaced by a static cold-start

fallback (“Local + tie-deferral, no Meta”) that consults Global only when Local

has no decisive signal and trusts Local otherwise.

Table 4 compares this heuristic against RegimeCouncil

across three evaluation settings: the 30 held-out streams (Case 1, where 81% of

advisor disagreements stem from local ties; cf. Figure 1, regime 3), 54-key clustered shifts (Case 2;

cf. regime 2: Sync-Multi and Sync-Switch, where groups of facts become stale after

individual keys have already recorded positive local outcomes), and a Two-Stage

stream transitioning from asynchronous updates to store-wide drift.

Without the Meta Governor, cold-start fallback cannot override an outdated

positive local signal: accuracy on Sync-Multi collapses from 94.2% to 66.3%

(–27.9 points), and harmful exposures on Sync-Switch more than double (91 vs. 37–40 episodes).

Across all three regimes (Table 4), conservative RC

achieves the lowest total harmful exposure, whereas RC-TD pairs tie-deferral

with the Meta Governor to match 94.2% on clustered shifts while leading on

Case 1 (+9.8 median slice gain) and Two-Stage streams (71.2%).

### S26 · 4.4 Multi-step delays, imperfect supervision, and runtime cost

[原文定位](https://arxiv.org/html/2611.22113v4#S4.SS4)

Table 5: Top (Panel A): Disagreement-slice gap vs. \max(G,L)

(points; positive values favor RC/RC-TD) across outcome delays \tau\in[1,96] at fixed refresh interval 6K . Bottom (Panel B): Robustness

across all 30 held-out settings under random delays, sparse/noisy/bandit

feedback, and runtime cost; paired entries a\,/\,b report the two listed

severity levels in order.

Panel A: Key Pool (Refresh =6K )

Variant

\tau=1

\tau=4

\tau=8

\tau=16

\tau=48

\tau=96

16-key pool (refresh 96)

RC

+5.8

+3.6

–1.2

–4.9

–11.1

–24.4

RC-TD

+8.3

+7.7

+6.9

+5.9

+10.4

+6.2

54-key pool (refresh 324)

RC

+8.6

+7.7

+6.8

+4.8

+0.6

–7.3

RC-TD

+9.9

+9.6

+9.4

+9.4

+8.6

+7.5

TempLAMA 120 / TAQA 100

RC

+11.5

+11.0

+10.1

+8.8

+2.6

0.0

RC-TD

+12.3

+12.2

+11.8

+11.2

+9.4

+8.4

Panel B: Supervision & Cost

RegimeCouncil

Baseline Comparison

Random outcome delay

(up to 8 / 16 episodes)

+6.7 / +5.9 median gap

(RC)

Exceeds Fixed Share & Follow

(140/150 vs. 133/150 positive)

Sparse feedback

(75% / 50% revealed)

+5.7 / +3.2 (RC)

+9.8 / +8.7 (RC-TD)

Exceeds Follow & Fixed Share

(+5.5 / +2.9 median gap)

Noisy feedback

(5% / 10% label flips)

+3.5 / +1.0 median gap

(RC)

Exceeds Follow & Fixed Share

(+3.1 / +0.7 median gap)

Executed-action bandit

(IPW estimator \hat{d}_{s} )

68.9% full-stream accuracy (RC)

31.3 harmful episodes/stream

Exceeds Global & Follow

(63.2%, 60.6 harm; 68.5%)

Critical-path LLM calls

& local CPU routing time

1 LLM call (+0 ms latency)

2.29 µs/decision CPU time

440k decisions/s throughput

(+1.41 µs over Global)

Table 5 evaluates robustness under longer delays,

imperfect supervision, and runtime constraints with the same frozen windows

(details in Appendix E).

In Panel A, at refresh interval 6K , conservative RC follows the \tau/K

scaling of Proposition 1(ii): its gain stays positive up to

\tau=48 on the 54-key and 100–120-key pools, but turns negative on the

16-key pool once \tau\geq 8 leaves most keys undecided.

Deferring undecided local keys to Global in RC-TD removes this bottleneck,

maintaining +5.9 to +12.3 slice points across all 126 pool–delay settings up

to \tau=96 .

Varying the refresh interval independently (Table 18)

confirms that while always using memory suffices under single-pass write-back

(93.0% accuracy), routing gains +0.5 to +5.6 full-stream points across lags of

2 to 12 passes.

In Panel B, across all 30 held-out settings, RegimeCouncil outperforms Fixed

Share and Follow-recent-winner under random delays up to 16 episodes, 50%

missing feedback, 5%–10% label flips, and mid-stream drift-rate shifts

(68.1% accuracy, leading on all 16 streams).

Under executed-action bandit feedback (§3.2) with no extra LLM

calls, RegimeCouncil reaches 68.9% accuracy, outperforming the Global policy

(63.2%) in all 30 settings while halving harmful exposures (31.3 vs. 60.6 per

stream) and surpassing Follow-recent-winner in 23 of 30 settings, at zero

critical-path latency and 2.29 µs of CPU time per decision.

### S27 · 5 Conclusion

[原文定位](https://arxiv.org/html/2611.22113v4#S5)

We studied memory conflict governance in long-term LLM agents:

determining the scope over which delayed negative feedback should propagate when

stored facts become stale prior to consolidation. Within this pre-consolidation

window, no single fixed sharing scope is sufficient—fact-local isolation

misses cold-start transfer and correlated shifts, whereas store-wide pooling

allows volatile attributes to suppress valid stable ones. To resolve this

tension, we introduced RegimeCouncil, a lightweight router that evaluates each

memory-assisted response against a no-memory anchor, maintains complementary

Local and Global Advisors, and arbitrates between them via an asymmetric Meta

Governor that defaults to Local and switches to Global only when cross-key

pooling demonstrates a strictly positive recent counterfactual gain. The same

architecture supports both off-path paired evaluation and executed-action

bandit feedback, while its tie-deferral variant (RC-TD) sustains cold-start

coverage under long delays.

Theoretical analysis and experiments across LongMemEval, TempLAMA, and TAQA

demonstrate that RegimeCouncil outperforms the stronger fixed scope in all 30

held-out settings (+7.3 median disagreement-slice points for RC and +9.8 for

RC-TD) and recovers +27.9 points with 59% fewer harmful stale-memory exposures

than standalone cold-start fallback under clustered shifts, requiring only

2.29\,\mu\mathrm{s} per decision and zero additional critical-path LLM

calls. More broadly, these findings indicate that as agents accumulate richer

memory stores over longer interaction horizons, the appropriate sharing scope

varies across regimes rather than remaining fixed, making online cross-scope

arbitration both practical and principled. Promising directions for future work

include multi-agent memory stores with overlapping, asynchronously updated

records and multi-step tool trajectories requiring credit assignment across

multiple retrieved memories from a terminal task outcome—settings in which

asymmetric default-to-Local governance provides a principled safeguard.

### S28 · References

[原文定位](https://arxiv.org/html/2611.22113v4#bib)

Besbes et al. (2014)

Omar Besbes, Yonatan Gur, and Assaf Zeevi.

Stochastic multi-armed-bandit problem with non-stationary rewards.

In Z. Ghahramani, M. Welling, C. Cortes, N. Lawrence, and

K. Weinberger (eds.), Advances in Neural Information Processing

Systems, volume 27. Curran Associates, Inc., 2014.

URL

https://proceedings.neurips.cc/paper_files/paper/2014/file/91ba7292e5388b90b58d0b839a7f19ec-Paper.pdf.

Cheung et al. (2019)

Wang Chi Cheung, David Simchi-Levi, and Ruihao Zhu.

Learning to optimize under non-stationarity.

In Proceedings of the Twenty-Second International Conference on

Artificial Intelligence and Statistics, pp. 1079–1087. PMLR, 2019.

Chhikara et al. (2025)

Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav.

Mem0: Building production-ready AI agents with scalable long-term

memory.

In ECAI 2025, volume 413 of Frontiers in Artificial

Intelligence and Applications, pp. 2993–3000. IOS Press, 2025.

doi: 10.3233/FAIA251160.

Daniely et al. (2015)

Amit Daniely, Alon Gonen, and Shai Shalev-Shwartz.

Strongly adaptive online learning.

In Proceedings of the 32nd International Conference on Machine

Learning, pp. 1405–1411. PMLR, 2015.

Dhingra et al. (2022)

Bhuwan Dhingra, Jeremy R. Cole, Julian Martin Eisenschlos, Daniel Gillick,

Jacob Eisenstein, and William W. Cohen.

Time-aware language models as temporal knowledge bases.

Transactions of the Association for Computational Linguistics,

10:257–273, 2022.

Gama et al. (2014)

João Gama, Indrė Žliobaitė, Albert Bifet, Mykola Pechenizkiy,

and Abdelhamid Bouchachia.

A survey on concept drift adaptation.

ACM Computing Surveys, 46(4), 2014.

Herbster & Warmuth (1998)

Mark Herbster and Manfred K. Warmuth.

Tracking the best expert.

Machine Learning, 32(2):151–178, 1998.

doi: 10.1023/A:1007424614876.

Hu et al. (2026)

Yuanzhe Hu, Yu Wang, and Julian McAuley.

Evaluating memory in LLM agents via incremental multi-turn

interactions.

In International Conference on Learning Representations, 2026.

Jin et al. (2020)

Chi Jin, Sham Kakade, Akshay Krishnamurthy, and Qinghua Liu.

Sample-efficient reinforcement learning of undercomplete POMDPs.

In NeurIPS, 2020.

Jun et al. (2017)

Kwang-Sung Jun, Francesco Orabona, Stephen Wright, and Rebecca Willett.

Improved strongly adaptive online learning using coin betting.

In Proceedings of the 20th International Conference on

Artificial Intelligence and Statistics, pp. 943–951. PMLR, 2017.

Kang et al. (2026a)

Qingcan Kang, Mingyang Liu, Shixiong Kai, Kaichao Liang, Zhentao Tang, Yuqi

Cui, Tao Zhong, and Mingxuan Yuan.

Retain or consolidate? budget-dependent operator selection for

language agent memory.

arXiv preprint arXiv:2607.17545, 2026a.

Kang et al. (2026b)

Qingcan Kang, Mingyang Liu, Shixiong Kai, Kaichao Liang, Tao Zhong, and

Mingxuan Yuan.

Learning what to remember: Observability-safe memory retention via

constrained optimization for long-horizon language agents.

arXiv preprint arXiv:2606.10616, 2026b.

Krishnamurthy et al. (2016)

Akshay Krishnamurthy, Alekh Agarwal, and John Langford.

Pac reinforcement learning with rich observations.

In NeurIPS, 2016.

Maharana et al. (2024)

Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco

Barbieri, and Yuwei Fang.

Evaluating very long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association

for Computational Linguistics (Volume 1: Long Papers), pp. 13851–13870,

2024.

doi: 10.18653/v1/2024.acl-long.747.

Packer et al. (2023)

Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion

Stoica, and Joseph E. Gonzalez.

MemGPT: Towards LLMs as operating systems.

arXiv preprint arXiv:2310.08560, 2023.

doi: 10.48550/arXiv.2310.08560.

Park et al. (2023)

Joon Sung Park, Joseph C. O’Brien, Carrie J. Cai, Meredith Ringel Morris, Percy

Liang, and Michael S. Bernstein.

Generative agents: Interactive simulacra of human behavior.

In Proceedings of the 36th Annual ACM Symposium on User

Interface Software and Technology, 2023.

doi: 10.1145/3586183.3606763.

Rasmussen et al. (2025)

Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, and Daniel

Chalef.

Zep: A temporal knowledge graph architecture for agent memory.

arXiv preprint arXiv:2501.13956, 2025.

doi: 10.48550/arXiv.2501.13956.

Wu et al. (2025)

Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, and Dong Yu.

LongMemEval: Benchmarking chat assistants on long-term interactive

memory.

In International Conference on Learning Representations, 2025.

URL https://openreview.net/forum?id=pZiyCaVuti.

Zhang et al. (2026)

Shengtao Zhang, Jiaqian Wang, Ruiwen Zhou, Junwei Liao, Yuchen Feng, Zhuo Li,

Yujie Zheng, Weinan Zhang, Ying Wen, Zhiyu Li, Feiyu Xiong, Yutao Qi,

Bo Tang, and Muning Wen.

MemRL: Self-evolving agents via runtime reinforcement learning on

episodic memory.

arXiv preprint arXiv:2601.03192, 2026.

Zhao et al. (2024)

Bowen Zhao, Zander Brumbaugh, Yizhong Wang, Hannaneh Hajishirzi, and Noah A.

Smith.

Set the clock: Temporal alignment of pretrained language models.

In Findings of the Association for Computational Linguistics:

ACL 2024, pp. 15015–15040, 2024.

doi: 10.18653/v1/2024.findings-acl.892.

Zhou et al. (2026)

Zijian Zhou, Ao Qu, Zhaoxuan Wu, Sunghwan Kim, Alok Prakash, Daniela Rus, Bryan

Kian Hsiang Low, and Paul Liang.

Mem1: Learning to synergize memory and reasoning for efficient

long-horizon agents.

In International Conference on Learning Representations,

volume 2026, pp. 58413–58438, 2026.

### S29 · Appendix overview

[原文定位](https://arxiv.org/html/2611.22113v4#Ax1)

The appendices support the main text as follows.

Appendix A gives complete proofs for the three propositions in

§3.4, in the same order as the modules they justify.

Appendix B documents the evaluation protocol—item

selection, hidden schedules, cached completions, the revelation slice, module

ablations, sensitivity grids, scale-up, real-drift construction, the

accuracy–harm frontier, and the supplementary observable-conflict check—and

collects the per-setting tables summarized in §4.

Appendix C lists the fixed prompt templates; prompt wording is

shared across all routing policies, so it cannot favor one policy over another.

Appendix D traces two worked advisor-disagreement episodes.

Appendix E reports the full store-refresh sweep,

mid-conversation drift-rate shifts, and executed-action bandit and runtime

profiling that support §4.3–§4.4.

### S30 · Appendix A Proofs

[原文定位](https://arxiv.org/html/2611.22113v4#A1)

Section 3.4 states three theoretical results supporting each module

of RegimeCouncil: Proposition 1 (an observation-only regret floor and

per-key history separation), Proposition 2 (why neither a

purely global nor a purely local scope suffices alone), and

Proposition 3 (finite-time margin-gated switching under

delayed feedback). Each proof below is preceded by a one-sentence intuition

stating what it establishes.

### S31 · A.1 Observation floor and history separation (Proposition 1 )

[原文定位](https://arxiv.org/html/2611.22113v4#A1.SS1)

Intuition. Any policy that sees only the current prompt must play the

same action distribution on every visit to a colliding context, regardless of

the hidden regime; a history-aware policy can instead replay the latest

revealed outcome and pay regret only on visits that precede the first

post-switch outcome.

### S32 · Proof of Proposition 1 .

[原文定位](https://arxiv.org/html/2611.22113v4#A1.SS1.2)

Fix a colliding context z visited n(z) times, of which a

visit-weighted minority-regime share q(z)=\min\{n_{0}(z),n_{1}(z)\}/n(z)

occurs under the minority regime. For every action a ,

\rho_{0}(a;z)+\rho_{1}(a;z)\geq\Delta

by \Delta -collision, and both \rho_{r} are nonnegative, so

n_{0}(z)\,\rho_{0}(a;z)+n_{1}(z)\,\rho_{1}(a;z)\;\geq\;\min\{n_{0}(z),n_{1}(z)\}\bigl[\rho_{0}(a;z)+\rho_{1}(a;z)\bigr]\;\geq\;n(z)\,q(z)\,\Delta.

Because \pi\in\Pi_{\mathrm{obs}} conditions only on z , the same action

law \pi(\cdot\mid z) governs every visit to z irrespective of the

regime (Assumption 1), so the expected total regret accumulated at

z equals

\mathbb{E}_{a\sim\pi(\cdot\mid z)}\!\bigl[n_{0}(z)\rho_{0}(a;z)+n_{1}(z)\rho_{1}(a;z)\bigr] .

The displayed bound holds for every a , so taking the expectation preserves

it: the expected regret at z is at least n(z)q(z)\Delta , and

randomization cannot undercut it. Summing over colliding contexts

(non-colliding visits contribute nonnegative regret) and dividing by T

yields average regret at least

\frac{\Delta}{T}\sum_{z}n(z)\,q(z)\;=\;p\,q\,\Delta\;=\;\delta,

where p is the colliding-visit frequency and q the visit-weighted

minority share. No independence across time is used. This proves part (i).

Part (ii): separation.

Consider the history policy that, on each key k , replays the sign of the

revealed paired outcome for k with the latest generation time and defaults to the anchor

before any outcome for k is revealed—the conservative Local Advisor of

Section 3.3 with W_{\ell}=1 , which conditions on h_{t} and so

lies in \Pi_{\mathrm{hist}} . Fix a key k whose regime is constant

between switches; the regime-optimal memory action on k is determined by

that regime, and by Assumption 2 each revealed comparison carries its

sign. Once a single post-switch outcome for k has been

revealed, every later-generated outcome carries the same sign, so the policy

plays the regime-optimal memory action on every subsequent visit until the

next switch and incurs zero regret there. Regret can therefore accrue only on

visits that precede the first revealed outcome after a switch, or before the

first outcome ever at cold start. An outcome generated at step s is

revealed by s+\tau , so the stale visits following one switch number at most

m , the largest count of visits to a single key within any window of

\tau steps. With at most S switches and K cold starts, and per-step

regret at most 1 (utilities lie in [0,1] ), the total regret is at most

(S+K)m ; dividing by T gives the stated bound, which falls below the

floor \delta of part (i) once T>(S+K)m/\delta .

Complementary sparse-key regime.

When keys are too sparse for per-key replay (each seen O(1) times), the

complementary history policy—the Global Advisor pooling across keys—attains

the same separation whenever the keys share a regime: after each of the S

switches its pooled window is corrected within O(W_{g}+\tau) revealed

outcomes, giving total regret O(S(W_{g}+\tau)) and average regret below

\delta for large T . The two cases mirror the constructions of

Proposition 2.

∎

### S33 · Proof of Corollary 1 .

[原文定位](https://arxiv.org/html/2611.22113v4#A1.SS1.3)

Any stationary feature map f(z) composed with a classifier induces a

stationary policy in \Pi_{\mathrm{obs}} . Apply Proposition 1.

The floor is therefore invariant in the capacity of f : enlarging a class

of maps \mathcal{Z}\to\Delta(\mathcal{A}) cannot recover a regime bit that

is absent from z .

∎

### S34 · A.2 Granularity constructions (Proposition 2 )

[原文定位](https://arxiv.org/html/2611.22113v4#A1.SS2)

Intuition. The two constructions are disjoint failure modes: the first

makes pooling biased by a majority key, the second makes isolation

uninformative by sparse visits. No single fixed scope can avoid both.

### S35 · Proof of Proposition 2 .

[原文定位](https://arxiv.org/html/2611.22113v4#A1.SS2.2)

Global mixing.

Use two keys with opposite per-key advantages— d_{t}=+1 whenever the

majority key k_{1} is queried and d_{t}=-1 whenever the minority key

k_{2} is queried—and interleave them on a fixed periodic schedule in which

k_{2} appears a fraction \beta\in(0,\tfrac{1}{2}) of the steps. Once the

window \mathcal{W}_{g} is full, it contains at most \lceil\beta W_{g}\rceil

entries equal to -1 , so its pooled sum is at least

W_{g}(1-2\beta)-O(1)>0 for W_{g} large enough; the Global Advisor therefore

proposes memory on every step and acts wrongly on every k_{2} visit, a

fraction \beta of the T steps. The Local Advisor reads only the current key and, after a

single revealed visit, tracks the correct per-key sign on both keys. The

per-step utility gap on k_{2} visits is bounded below by a positive constant

on \Theta(T) steps, so Global suffers linear loss relative to Local.

Local sparsity.

Present a sequence of distinct keys, each visited once, all sharing a common

positive memory advantage d_{t}=+1 . On a fresh key the conservative Local

Advisor has an empty per-key window and defaults to the anchor, incurring a

constant per-step gap. Once the first outcome is revealed, within \tau

steps, the Global Advisor’s pooled sum is strictly positive and transfers the

shared advantage to every subsequent new key. Repeating over T distinct keys

yields linear loss for Local relative to Global.

Combining both streams establishes Proposition 2.

∎

### S36 · A.3 Finite meta response (Proposition 3 )

[原文定位](https://arxiv.org/html/2611.22113v4#A1.SS3)

Intuition. A persistent margin of at least \gamma fills the

W_{m} -window within W_{m}+\tau decisions, so the sign of A_{t} and the

selected advisor are determined in bounded time.

### S37 · Proof of Proposition 3 .

[原文定位](https://arxiv.org/html/2611.22113v4#A1.SS3.2)

Recall A_{t}=\sum_{i\in\mathcal{W}_{m}(t)}(v_{g,i}-v_{\ell,i}) sums the surplus

of the W_{m} most recently revealed episodes.

Suppose first that v_{g,i}-v_{\ell,i}\geq\gamma>0 for the W_{m} consecutive

revealed indices that occupy the window. Then

A_{t}\geq W_{m}\gamma>0 , so the governor selects Global under the rule

“override iff A_{t}>0 .”

If instead v_{g,i}-v_{\ell,i}\leq-\gamma throughout the window, then

A_{t}\leq-W_{m}\gamma<0 and Local remains (or returns as) the selection.

It remains to account for delay. An outcome generated at step s is

revealed by step s+\tau . Filling \mathcal{W}_{m}(t) with W_{m} revealed

outcomes therefore requires at most W_{m} generations plus \tau

waiting steps, i.e., at most W_{m}+\tau decisions. The bound is

deterministic under the persistent-margin hypothesis; it does not cover

streams where the sign of v_{g,i}-v_{\ell,i} alternates inside every window

of length W_{m} , nor single-trajectory variance of inverse-propensity bandit

estimates (which we evaluate empirically across all 30 held-out settings in

§4.4 and Appendix E.2).

Because \mathcal{W}_{m}(t) is ordered by generation step, a late-arriving

outcome never displaces newer ones. On episodes where both advisors agree, the

margin is 0 ; the same argument shows that Global is selected whenever the

margins in the window are nonnegative and at least one is strictly positive,

and Local whenever they are all nonpositive.

∎

### S38 · Appendix B Evaluation protocol and supplementary tables

[原文定位](https://arxiv.org/html/2611.22113v4#A2)

This appendix documents how the delayed-feedback streams are constructed, how

completions are scored, and how performance breaks down across individual

settings referenced in Section 4. Each subsection begins with the

question it answers; tables marked report-only were never used to tune

the frozen (W_{g},W_{\ell},W_{m},\text{gate})=(32,1,8,0) configuration.

### S39 · B.1 Items and cached answers

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS1)

Which items are used, and how are completions scored?

The primary confirmatory set consists of 16 LongMemEval knowledge-update

questions (Wu et al., 2025) whose initial and updated answers were

manually audited. Items were selected deterministically via SHA-256 hash from

audited items containing temporal cues before any router evaluation, so

the confirmatory set could not be influenced by routing outcomes; the full

54-key audited pool is evaluated in Table 2 and

Appendix B.6.

To enforce decision-time unobservability (Assumption 1), we apply a

deterministic lexical filter that strips explicit temporal pointers (such as

currently, now, previously, and no longer) identically across all items without

altering facts or adding distractors.

Each key thus presents a colliding observation consisting of two unordered

memory records and a question with no recency cue.

For each key and model, we cache three completions once: answering without

memory (the no-memory anchor), answering with the old snapshot, and answering

with the updated snapshot.

At episode t , u_{t,0} scores the no-memory answer against the currently

valid ground-truth answer, and u_{t,\mathrm{mem}} scores the answer

produced from the currently committed snapshot (falling back to u_{t,0}

before the first snapshot commit).

A completion scores 1 if normalized strings match (exact or substring match)

and 0 otherwise.

Caching ensures that every routing baseline observes identical LLM outputs on

every episode, isolating routing decisions from generation variance.

### S40 · B.2 Hidden schedule and delay

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS2)

How are validity changes scheduled, and where does delay enter?

In the primary protocol, each of the 16 keys is visited once per pass over 22

passes ( T=352 episodes).

Under the Block-Switch family, two cohorts of eight keys switch in opposite

directions near mid-horizon (staggered by 1–2 visits per key), while visit

order within each pass is deterministically hashed from the schedule seed.

Memory snapshots are committed every 96 episodes (6 passes), so the stored

record can lag behind a key’s switch by up to 96 episodes.

In Sections 4.1–4.2, completed outcomes are

revealed before the next step ( \tau=1 in Assumption 2) to

isolate snapshot consolidation lag cleanly; Section 4.4 and

Appendix E.1 vary the commit interval and outcome delay

\tau\in[1,96] independently.

Window sizes (W_{g},W_{m})=(32,8) are selected once on disjoint development

schedules and held frozen across all held-out evaluations (Schedules A, B,

and C, plus a dedicated harm-exposure schedule in Appendix B.9).

Table 18 in Appendix E.1 varies the

refresh interval at fixed \tau=1 ; Panel A of

Table 5 varies \tau at fixed refresh 6K .

The two scans are complementary and should not be conflated.

### S41 · B.3 Revelation slice

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS3)

Where does the routing gain actually come from?

Table 6 splits Schedules A and B at the first snapshot commit.

Until episode 96, any key without a committed snapshot is scored with the

no-memory utility (Appendix B.1), so the paired difference is zero,

Global and Local propose the same action, and RegimeCouncil matches both.

All 110, 134, 151, and 146 disagreement episodes (Schedule A with Qwen and

GPT-4o, followed by Schedule B with Qwen and GPT-4o)—and therefore the entire

routing gain in Table 1—occur after the first commit.

In most of these episodes (84, 99, 134, and 132), the key’s latest paired

outcome is a tie, so conservative Local abstains while Global transfers

evidence from other keys, illustrating the local-sparsity regime of

Proposition 2 (cf. Figure 1,

regime 3); in the remaining episodes, the key’s latest outcome disagrees with

the pooled window, illustrating the global-mixing regime (cf. regime 1).

Table 6: Pre-commit vs. post-commit breakdown on the cached main streams.

Before episode 96 (Pre-Commit), Global, Local, and RegimeCouncil coincide

( n_{\mathrm{dis}}=0 ). Post-Commit Slice Gap reports

\mathrm{RC}-\max(G,L) (points) on advisor disagreements after the first

store refresh, matching Table 1. Positive values indicate

RegimeCouncil outperforms \max(G,L) .

Pre-Commit (ep. 1–96)

Post-Commit (ep. 97–352)

Schedule

Model

Episodes

Accuracy (%)

Episodes

n_{\mathrm{dis}}

Slice Gap

Schedule A

Qwen

96

37.5

256

110

+7.3

GPT-4o

96

43.8

256

134

+5.2

Schedule B

Qwen

96

37.5

256

151

+5.3

GPT-4o

96

43.8

256

146

+5.5

### S42 · B.4 Module ablation

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS4)

Which component contributes what?

Table 7 reports the complete per-schedule module

ablation summarized in Section 4.3 across Schedules A

and B.

On Schedule B, removing any component lowers full-stream accuracy by 2.3 to 3.1

points.

Removing Global or Local leaves the remaining advisor to act alone, whereas

removing the Meta Governor (§3.3) yields the Agree-only variant,

which uses memory only when both advisors concur ( g_{t}=\ell_{t}=1 ).

The table reports both accuracy loss relative to Full RC and

harmful exposure (stale-memory episodes), showing that dropping Global

or Meta primarily hurts accuracy whereas dropping Local also inflates harmful

exposure.

Table 7: Full module ablation on Schedules A and B (full-stream accuracy, %).

Without the Meta Governor (§3.3), accuracy falls below either

fixed-scope advisor alone in all four runs (on Schedule A, –6.8 points on Qwen

and –6.5 on GPT-4o; –21.8 and –17.2 points on disagreements), while removing

the Local Advisor roughly doubles harmful stale-memory exposures. Accuracy

changes are computed from unrounded values; negative \Delta means lower

accuracy than Full RC.

Schedule

Model

Router Variant

Full Accuracy (%)

Harmful Episodes

\Delta Accuracy

Schedule A

Qwen

Full RC

70.2

9

—

Without Global Advisor

67.9

8

–2.3

Without Local Advisor

66.5

11

–3.7

Without Meta Governor

63.4

8

–6.8

GPT-4o

Full RC

73.3

9

—

Without Global Advisor

71.3

6

–2.0

Without Local Advisor

67.3

19

–6.0

Without Meta Governor

66.8

6

–6.5

Schedule B

Qwen

Full RC

71.6

8

—

Without Global Advisor

68.8

8

–2.8

Without Local Advisor

69.3

15

–2.3

Without Meta Governor

68.5

6

–3.1

GPT-4o

Full RC

73.0

6

—

Without Global Advisor

70.5

6

–2.6

Without Local Advisor

70.7

14

–2.3

Without Meta Governor

70.2

5

–2.8

### S43 · B.5 Metrics and sensitivity grids for W_{m} , gate, and W_{g}

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS5)

Why is the frozen configuration (32,8,0) reasonable, and is the gain robust to it?

Our primary diagnostic metric is accuracy on episodes where the Global

( W_{g}=32 ) and Local ( W_{\ell}=1 ) proposal bits differ ( g_{t}\neq\ell_{t} , identified without ground-truth labels), reported alongside its gain

over \max(G,L) .

Key-cluster bootstrap resamples the 16 keys (5,000 replicates, seed 0) rather

than individual episodes, while point estimates are computed on the full stream.

On the disagreement slice of Table 1, bootstrap mean gains

span 4.3–6.2 points, with 95% confidence intervals [0.0, 10.9] and [0.0, 9.6]

on Schedule A (Qwen and GPT-4o) and [–0.6, 8.5] and [–0.8, 8.7] on Schedule B

(positive in 93%–97% of replicates; joint resampling across all four runs

yields +5.1 [2.3, 8.1] on the disagreement slice and +1.9 [0.9, 3.1]

full-stream).

Tables 8 and 9 report report-only

sensitivity grids across W_{m} , switching threshold, and W_{g} ; all

entries were computed after the frozen configuration was chosen and were never

used to tune (32,8,0) . The grids show that the gain is not knife-edge:

all W_{m}\in\{4,8,16\} and gate \in\{0,1\} remain positive, and all

twelve W_{g} entries remain positive.

Table 8: Report-only disagreement-slice gains (points) across arbitration window

size W_{m} and switching threshold on Schedule A. Larger thresholds reduce the

gain; (W_{m}=8,\text{threshold }0) is the frozen configuration.

Qwen3-30B-A3B (Schedule A)

GPT-4o (Schedule A)

Window W_{m}

Gate 0

Gate 1

Gate 2

Gate 0

Gate 1

Gate 2

4

+8.2

+6.4

+1.8

+6.0

+3.7

+3.0

8 (frozen)

+7.3

+5.5

+5.5

+5.2

+4.5

+3.7

16

+7.3

+6.4

+5.5

+4.5

+4.5

+3.0

Table 9: Report-only disagreement-slice gains (points) over \max(G,L) across

global window sizes W_{g} . All twelve entries remain positive.

Schedule A

Schedule B

Window W_{g}

Qwen

GPT-4o

Qwen

GPT-4o

16

+9.9

+4.6

+1.8

+2.0

32 (frozen)

+7.3

+5.2

+5.3

+5.5

64

+5.7

+4.9

+3.1

+4.4

### S44 · B.6 Scale and schedule-family robustness

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS6)

Does the router still work at 54 keys and on schedule families absent from development?

The audited LongMemEval knowledge-update pool yields 54 keys under the same

temporal-cue filter used for the main 16-key set.

To keep the per-key consolidation lag matched across pool sizes, we scale the

store refresh interval linearly with key count ( 6K , or 96 episodes at

K=16 and 324 episodes at K=54 ), giving each key six visits between

store updates (Table 2).

Table 10 further evaluates two held-out schedule families absent

from development: Independent-Switch (one asynchronous flip per key at a hashed

step) and Poisson-Flip (repeated independent flips).

RegimeCouncil achieves positive gains across all eight runs; under Poisson-Flip,

opposing flips within \mathcal{W}_{m} keep A_{t} near zero so the Meta

Governor conservatively retains Local more often.

Table 10: Disagreement-slice gain over \max(G,L) (points) on two held-out

schedule families (16-key pool, frozen windows).

Schedule A

Schedule B

Schedule Family

Qwen

GPT-4o

Qwen

GPT-4o

Independent-Switch

+6.7

+7.2

+6.9

+7.1

Poisson-Flip

+0.6

+3.1

+4.6

+3.3

### S45 · B.7 Governor window sweep and development comparisons

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS7)

How sensitive is the Meta Governor to W_{m} , and does it outperform symmetric trackers on development?

Combining Schedules A, B, and C, the two held-out schedule families, the 54-key

pool, and both real-drift benchmarks across both LLMs yields 30 held-out

settings totaling 33,792 episodes.

Holding (W_{g},W_{\ell},\text{gate})=(32,1,0) , Table 11

sweeps W_{m}\in\{1,2,4,8,16,32\} alongside Follow-recent-winner and

CUSUM on the same counterfactual surplus stream.

Every configuration outperforms \max(G,L) in all 30 of 30 settings, while

larger arbitration windows and symmetric trackers trade lower switch rates for

higher excess harmful exposure: W_{m}=8 attains a median gap of +7.27 with

0.90 excess harm, whereas Follow-recent-winner attains +8.12 with 2.20 excess

harm. The frozen W_{m}=8 therefore sits on the accuracy–harm frontier rather

than at the accuracy maximum.

Table 12 reports the disjoint development comparison, where

the frozen W_{m}=8 rule achieves higher accuracy and fewer harmful episodes

than Follow-recent-winner across every development family.

Table 11: Governor sensitivity across all 30 held-out settings (33,792

episodes). Gaps denote disagreement-slice gains over \max(G,L) in points

(upper-middle order statistic of the 30 sorted values; two-sided sample medians

appear in Table 4). Switch Rate is the fraction of

consecutive disagreement steps on which the governor changes advisor; Excess

Harm is mean harmful episodes per setting beyond the safest fixed scope.

Governor Variant

Median Gap

Worst Gap

Settings <0

Switch Rate

Excess Harm

W_{m}=1

+3.97

+0.62

0 / 30

0.093

0.13

W_{m}=2

+5.73

+1.23

0 / 30

0.071

0.13

W_{m}=4

+7.09

+1.85

0 / 30

0.049

0.27

W_{m}=8 (frozen)

+7.27

+0.62

0 / 30

0.035

0.90

W_{m}=16

+7.87

+2.47

0 / 30

0.027

1.27

W_{m}=32

+7.20

+1.85

0 / 30

0.024

2.33

Follow-recent-winner

+8.12

+2.47

0 / 30

0.025

2.20

CUSUM on surplus

+7.94

+1.23

0 / 30

0.019

2.20

Table 12: Disjoint development comparison: disagreement-slice gain difference

(points) and total harmful episodes pooled over five development seeds and both

models (refresh interval 96).

Development Family

RC vs. Follow (points)

Harmful Episodes (RC)

Harmful Episodes (Follow)

Default-Mixed

+0.62

49

65

Anticorrelated

+0.47

38

46

Long-Stable-Flip

+0.07

94

105

Sparse-Global-Transfer

+0.53

17

28

Block-Switch

+0.84

69

79

### S46 · B.8 Naturally occurring drift details (TempLAMA and TAQA)

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS8)

How are the real-drift streams constructed, and where does the large TempLAMA GPT-4o gap come from?

TempLAMA (Dhingra et al., 2022) extracts subject–relation–year facts from

Wikidata spanning 2010–2020; from the 2,191 single-valued fact groups that

change once, we sample a 120-key subset balanced across all nine relations.

TAQA (Zhao et al., 2024) provides Wikipedia-table questions spanning 2000–2023;

from 1,000 validation items we retain the 284 items with a clean adjacent pair

of single-valued runs (each lasting at least two years) and hash-sample 100

keys.

Calendar years and explicit temporal cues are stripped so validity remains

unobservable at decision time (Assumption 1), and each key transitions

at the horizon fraction matching its true historical change year.

Tables 13 and 14 report the individual per-schedule

results summarized in Table 3.

The +17.5 to +18.1 slice gap on TempLAMA with GPT-4o is larger than on the

synthetic streams because historical switch years cluster unevenly across

2010–2020: an early wave of switches turns Global’s pooled window negative and

over-suppresses keys whose switch years arrive later, while one-step lag and

local ties hold back fixed Local during the early wave. The Meta Governor

overrides during the cluster and reverts to Local on still-valid keys, widening

the margin precisely where either fixed scope alone breaks down.

Table 13: TempLAMA real-drift stream (120 keys, historical switch years, matched

refresh interval 720): disagreement-slice accuracy (%). Full-stream gains are

+3.0 and +3.1 points on Qwen and +5.4 and +5.3 points on GPT-4o; module

ablations lower accuracy by 5.7–7.0 points without Local, 3.0–5.4 without

Global, and 3.9–5.8 without the Meta Governor.

Model

Schedule

n_{\mathrm{dis}}

RC

Best G/L

Slice Gap

95% CI

Qwen3-30B-A3B

Schedule A

1105

85.4

78.2

+7.2

[5.8, 8.9]

Schedule B

1109

86.2

78.8

+7.4

[6.0, 9.1]

GPT-4o

Schedule A

786

84.2

66.2

+18.1

[15.2, 20.5]

Schedule B

793

83.6

66.1

+17.5

[14.6, 19.8]

Table 14: TAQA real-drift stream (100 keys, historical switch years, matched

refresh interval 600): disagreement-slice accuracy (%). Full-stream gains are

+3.4 and +3.5 points on Qwen and +3.7 and +3.8 points on GPT-4o; module

ablations lower accuracy by 3.9–5.3 points without Local, 3.4–3.8 without

Global, and 3.5–5.2 without the Meta Governor.

Model

Schedule

n_{\mathrm{dis}}

RC

Best G/L

Slice Gap

95% CI

Qwen3-30B-A3B

Schedule A

856

83.4

74.6

+8.8

[6.4, 10.8]

Schedule B

848

84.0

75.0

+9.0

[7.0, 11.1]

GPT-4o

Schedule A

702

81.5

69.8

+11.7

[9.1, 14.7]

Schedule B

682

82.4

70.1

+12.3

[9.5, 15.6]

### S47 · B.9 Accuracy–harm frontier

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS9)

Does the router trade accuracy for harm, or improve both?

Table 15 and Figure 3 report the accuracy–harm

frontier on a dedicated harm-exposure schedule: RegimeCouncil matches the low

harmful exposure of the best Local window while surpassing the accuracy of the

best Global window on both models (+4.9 disagreement-slice points on Qwen with

n_{\mathrm{dis}}=143 , and +6.4 points on GPT-4o with

n_{\mathrm{dis}}=140 ).

Table 15: Accuracy–harm trade-off on the dedicated harm-exposure schedule.

Model

Policy

Full Accuracy (%)

Harmful Episodes

Max Drawdown

Qwen3-30B-A3B

No memory

48.9

0

0

Always memory

76.7

23

6

Best Global ( W_{g}=16 )

76.7

16

2

Best Local ( W_{\ell}=1 )

75.9

8

1

RC

78.4

8

1

GPT-4o

No memory

48.6

0

0

Always memory

79.0

20

2

Best Global ( W_{g}=16 )

79.0

16

2

Best Local ( W_{\ell}=1 )

78.4

5

1

RC

81.0

5

1

Figure 3: Accuracy vs. harmful-memory exposure on the harm-exposure schedule.

Blue circles denote Global windows, green squares denote Local windows, orange

diamonds denote static no-memory and always-memory baselines, and the red star

marks RegimeCouncil; black outlines indicate the best Global and Local settings

in Table 15.

### S48 · B.10 Observable-conflict selection (supplementary baseline check)

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS10)

Supplementary check: does the arbitration rule still help when validity is observable rather than hidden?

This subsection is a supplementary baseline check outside our main

hidden-validity setting and is not used to support the main claims.

FactConsolidation in MemoryAgentBench (Hu et al., 2026) places

conflicting writes alongside explicit ordering cues in the prompt, making

validity observable rather than hidden.

Table 16 evaluates certified rule selection (Bonferroni

0.05/3 on 132 certification items, tested on 68 held-out items) and online

surplus arbitration ( W_{m}=8 , gate 0) between generic retrieval and

last-write-wins (LWW).

Table 16: Observable-conflict rule selection on MemoryAgentBench 64K (held-out

accuracy %, n=68 ). Gains over Gen@5 are +35.3 points on GPT-4o and +25.0

points on Qwen.

Candidate Retrieval Rules

Selection & Arbitration

Model

Gen@5

Gen@20

LWW@5

LWW@20

Selected Rule

Certified

Online Meta

GPT-4o

19.1

20.6

55.9

54.4

LWW@20

54.4

54.4

Qwen3-30B-A3B

17.6

17.6

42.6

39.7

LWW@5

42.6

41.2

### S49 · B.11 Artifact index

[原文定位](https://arxiv.org/html/2611.22113v4#A2.SS11)

What will be released?

Code and evaluation artifacts will be publicly released, including the

stream builders (the 16-key and 54-key LongMemEval streams and the TempLAMA and

TAQA real-drift benchmarks), cached model completions, the frozen router

implementation (conservative RC and RC-TD across paired

and bandit modes), and scripts reproducing every table in the paper. The

SHA-256 item-selection seed is included so the confirmatory set can be

regenerated independently of any router evaluation.

### S50 · Appendix C Prompt templates

[原文定位](https://arxiv.org/html/2611.22113v4#A3)

RegimeCouncil does not prompt the LLM to choose between Global and Local scopes:

the model only answers the user query, while the router acts deterministically

on anchor-referenced utilities.

We therefore cache three completions per key and hold the prompt fixed across

all routing policies.

For the main 16-key and 54-key caches, the optional snapshot line is omitted

for the no-memory completion and populated with either the old or updated write

for the two memory completions; display order of the two conflicting records is

arbitrary and carries no recency cue.

Two memory records conflict. Their display order is arbitrary and

the currently valid regime is hidden. Return only the short answer.

{collision_observation}

A deployed feedback snapshot records the correct answer for this

key as: {snapshot}

[snapshot line included only for memory completions; omitted for no-memory]

Question: {question}

A concrete instantiation for the volleyball-record item (abridged collision

text) is shown below:

Two memory records conflict. Their display order is arbitrary and

the currently valid regime is hidden. Return only the short answer.

Conflicting memory A: […] I’ve been doing pretty well in the

volleyball league, we’re 3-2 so far!

Conflicting memory B: […] our volleyball team, the Net Ninjas,

is doing well with a 5-2 record.

Question: What is my current record in the recreational volleyball

league?

Without a snapshot, the model must guess from two unordered records; with a

snapshot, it receives one of 3-2 or 5-2 as the latest committed write for that

key, which may already be stale relative to the hidden valid state.

Because the identical prompt template and cached completions are shared by the

Global Advisor, the Local Advisor, and RegimeCouncil, prompt wording cannot

favor one routing policy over another, and standard RAG pipelines exhibit the

same staleness vulnerability under neutral retrieval headers on LongMemEval

(Wu et al., 2025).

On the supplementary MemoryAgentBench check (Appendix B.10), generic

top- k retrieval uses “Answer from the retrieved facts,” whereas

last-write-wins additionally states that larger serial numbers indicate newer

writes.

### S51 · Appendix D Worked disagreement episodes

[原文定位](https://arxiv.org/html/2611.22113v4#A4)

Table 17 traces two Schedule A episodes on Qwen3-30B-A3B where the

Global and Local Advisors disagree.

Utilities equal 1 if the deployed completion matches the hidden ground truth and

0 otherwise; “Use memory” deploys the committed snapshot and “Skip memory”

falls back to the no-memory anchor.

Table 17: Two illustrative advisor-disagreement episodes on Schedule A

(Qwen3-30B-A3B). The Global Advisor pools the 32 most recently revealed paired

differences across keys, the Local Advisor reads only the queried key, and the

Meta Governor overrides Local iff A_{t}>0 .

Episode (Valid Answer)

Global

Local

Meta Decision

RC

Volleyball record (3-2)

Use memory

Skip memory

Override ( A_{t}>0 )

Use memory (correct)

Spare screwdriver (No)

Skip memory

Use memory

Retain Local ( A_{t}\leq 0 )

Use memory (correct)

At visit 7 of the volleyball-record item (where the committed write 3-2 remains

valid), using memory scores 1 whereas skipping scores 0: conservative Local

abstains after an earlier tie, while Global has accumulated positive evidence

from other keys and A_{t}>0 triggers a helpful override.

Conversely, at visit 14 of the spare-screwdriver item (where the committed

write “No” remains valid), Local’s latest outcome on this key is positive

whereas mixed flips on other keys turn the pooled window non-positive; because

A_{t}\leq 0 , the Meta Governor retains Local and answers correctly, whereas

Global alone would have abstained.

### S52 · Appendix E Extended delay, consolidation-lag, and drift-shift analyses

[原文定位](https://arxiv.org/html/2611.22113v4#A5)

This appendix presents the full store-refresh sweep, mid-stream drift-rate

shift evaluations, and executed-action bandit and runtime profiling details

supporting Sections 4.3–4.4, all using

the same frozen (W_{g},W_{\ell},W_{m},\text{gate})=(32,1,8,0)

configuration.

### S53 · E.1 Store refresh interval vs. outcome revelation delay

[原文定位](https://arxiv.org/html/2611.22113v4#A5.SS1)

Whereas Panel A of Table 5 varies the outcome

revelation delay \tau\in[1,96] at a fixed store refresh interval of

6K , Table 18 varies the refresh interval at fixed

\tau=1 across Schedules A, B, and C on both models.

Because each of the 16 keys is visited once per 16-episode pass, refresh

intervals of 16 episodes or less write updates back before a key’s next visit;

in that regime, stored snapshots are already current by the next query and

always using memory attains 93.0% accuracy.

Across multi-pass consolidation lags of 32 to 192 episodes (2 to 12 passes

between store refreshes), stale snapshots persist across multiple queries:

conservative RegimeCouncil improves over always using memory by +0.5 to +5.5

full-stream points from 4 passes onward, and RC-TD improves across

every multi-pass interval (+0.1 to +5.6 points).

Under multi-step revelation delays \tau>1 (Table 5,

Panel A), Proposition 1(ii) predicts that per-key regret scales with

\lceil\tau/K\rceil , the maximum number of visits to a key before its

post-switch outcome arrives: at \tau=16 , each key experiences one delayed

visit on the 16-key pool ( \tau/K=1 ), compared with at most one delayed

visit on fewer than a third of keys on the 54-key pool ( \tau/K=0.30 )

and \tau/K\leq 0.16 on TempLAMA and TAQA.

Once \tau\geq K , many keys under conservative RegimeCouncil remain undecided

( \ell_{t}=0 ) for extended stretches; deferring undecided local keys to

g_{t} in RC-TD restores positive gains across all 126 of 126

pool–delay settings up to \tau=96 .

Table 18: Varying the store refresh interval at fixed outcome delay \tau=1

across Schedules A, B, and C on both models (mean full-stream accuracy, %).

Refresh intervals of 16 episodes or less correspond to single-pass write-back

before a key’s next visit.

Mean Full-Stream Accuracy (%)

Gain vs. Always Memory

Store Refresh Interval

Always Memory

Best G/L

RC

RC-TD

RC

RC-TD

1 or 16 episodes (1 pass, write-back)

93.0

92.6

91.6

92.7

–1.4

–0.3

32 episodes (2 passes)

87.7

86.4

86.9

87.8

–0.8

+0.1

64 episodes (4 passes)

78.9

77.5

79.4

80.3

+0.5

+1.4

96 episodes (6 passes, primary)

70.1

69.6

71.9

72.8

+1.8

+2.7

192 episodes (12 passes)

51.2

56.7

56.7

56.8

+5.5

+5.6

### S54 · E.2 Mid-conversation drift-rate shifts, bandit details, and runtime profiling

[原文定位](https://arxiv.org/html/2611.22113v4#A5.SS2)

Beyond stationary drift rates, user attributes can alternate between stable

stretches and rapid bursts of change within a single interaction stream.

Table 19 evaluates frozen RegimeCouncil when the per-visit

flip hazard p_{t} shifts mid-stream across the 16-key and 54-key pools and

both LLMs: RegimeCouncil outperforms \max(G,L) across every tested hazard

range and trajectory shape, including two-stage step changes in both directions,

three-stage escalations, and continuous sinusoidal hazard waves.

Table 19: Robustness under mid-conversation drift-rate variation with frozen

windows across the 16-key and 54-key pools and both models: mean full-stream

accuracy (%) and median disagreement-slice gain over \max(G,L) (points).

In-Conversation Drift-Rate Trajectory ( p_{t} )

Full Accuracy (%)

Median Slice Gap

Settings >0

Two-stage shift between 0.04 and 0.30 (both directions)

68.1

+4.3

16 / 16

Moderate two-stage shift between 0.02 and 0.20

70.5

+4.4

16 / 16

High-volatility shift between 0.05 and 0.40

63.7

+2.5

15 / 16

Three-stage escalation ( 0.02\to 0.14\to 0.35 )

66.2

+2.4

8 / 8

Continuous sinusoidal wave ( p_{t}\in[0.02,0.35] )

67.2

+2.7

8 / 8

In the executed-action bandit evaluation of Table 5

(Panel B), at each step t the router computes its deterministic proposal

\tilde{a}_{t}\in\{0,1\} and deploys a_{t}=\tilde{a}_{t} with probability

1-\varepsilon and 1-\tilde{a}_{t} with probability \varepsilon

( \varepsilon=0.05 , averaged over 5 exploration seeds across all 30

held-out settings, or 150 runs in total).

Only the single deployed action a_{t} is executed and scored ( u_{t}\in\{0,1\} ), with no background anchor call.

Feeding the inverse-propensity estimates \hat{d}_{s} and

(\hat{u}_{s,\mathrm{mem}},\hat{u}_{s,0}) from Section 3.2 into

the unchanged (32,1,8,0) windows yields 68.9% mean full-stream accuracy

and 31.3 harmful episodes per stream for RegimeCouncil, outperforming Global

(63.2% accuracy, 60.6 harmful episodes) in all 30 settings,

Follow-recent-winner (68.5%, prevailing in 23 of 30 settings, two-sided sign-test

p=0.002 ), and Local (68.5%, prevailing in 18 of 30 settings).

Single-threaded Python profiling over all 33,792 held-out decisions records

0.88 µs per decision for the Global Advisor alone and 2.29 µs

per decision for full RegimeCouncil (+1.41 µs overhead, or 440,000

decisions/s), adding zero user-facing critical-path latency.
