---
schema_version: 1
kind: original_snapshot
title: Agent Memory Scaling Laws for Verified Trainium Kernel Generation
source_id: paper-fef7577b-b2e2-45c5-aea8-90700f8a488d
source: arXiv
authors:
- Kaur, Simran
- Becker, Evan
- Bowman, Benjamin
- Golatkar, Aditya
- Achille, Alessandro
- Xia, Wei
- Soatto, Stefano
published_at: '2026-12-03'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2612.04978v1
captured_at: '2026-12-21T07:15:53.558090+00:00'
content_sha256: f7dfccb1a64a8d81315f715168fee05e0aab7ef64a30084b3220a713501816fe
coverage: full_text
research_coverage: full_text
---

# Agent Memory Scaling Laws for Verified Trainium Kernel Generation

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2612.04978v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2612.04978v1)；响应 SHA-256：`fa2b0528299c45297e3297d6aa6c3d34a074bc4f6e7d536792ae336078afda05`；抓取时间：2026-12-21T07:14:35.378029+00:00。
- [text/html](https://arxiv.org/html/2612.04978v1)；响应 SHA-256：`74eca0d9548f7f10725aed2d228732c27ecb04e4ce7cf1fc6ee00bdf75643fff`；抓取时间：2026-12-21T07:14:52.289877+00:00。

## 抽取正文

### S1 · Agent Memory Scaling Laws for Verified Trainium Kernel Generation

[原文定位](https://arxiv.org/html/2612.04978v1)

Simran Kaur

Affiliation: AWS Agentic AI

Affiliation: Princeton University

Evan Becker

Affiliation: AWS Agentic AI

Correspondence to: evbecker@amazon.com

Benjamin Bowman

Affiliation: AWS Agentic AI

Aditya Golatkar

Affiliation: AWS Agentic AI

Alessandro Achille

Affiliation: AWS Agentic AI

Wei Xia

Affiliation: AWS Agentic AI

Stefano Soatto

Affiliation: AWS Agentic AI

### S2 · Abstract

[原文定位](https://arxiv.org/html/2612.04978v1#abstract1)

Coding agents, while powerful, exhibit the tendency to produce voluminous code artifacts that lead to a lack of trust and reliability. Formal verification methods mitigate this by enforcing that the agent’s code satisfy a set of predetermined “contracts”, where the code must pass a proof-of-correctness check to be admissible. In the limit, any language model with full support will produce a verified solution given unbounded time. Thus, time-to-solution is the principal metric that distinguishes the quality of agents in the verified setting.

We study how this search cost, measured

in output tokens, scales with the size of an in-context curriculum and depends

on its composition. Our testbed is iterative Trainium kernel generation, using

a formal verifier on Rust representations and fixed acceptance checks. Across

held-out targets, task-relevant curricula exhibit an approximate power law

between curriculum size and log-speedup over the measured range, and outperform

generic verified code. According to the theory of stochastic dynamical systems, the power-law exponent provides an empirical estimate of the growth rate of algorithmic mutual information between curriculum and target task as the curriculum grows. Curated curricula reach about a 2.9\times

output-token speedup over no curriculum; the lowest measured solve cost is

52\% lower, including curriculum prefill. To select examples before running

the search, we evaluate a score based on how they change the likelihood of the

unfinished target program, which strongly predicts downstream speedup.

Curriculum also improves solve rates for weaker

agents and yields faster executable kernels at a fixed search budget.

††affiliationnotice: *Work done during an internship at AWS Agentic AI.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2612.04978v1#S1)

Formally verifiable code generation, in which an agent writes both an

executable program and a machine-checkable proof of its behavior, offers a scalable way to extend human oversight and improve

long-term code maintainability (Bursuc et al., 2025; Ye et al., 2026).

In this new paradigm, however, classical scaling laws for language models (Kaplan et al., 2020; Hoffmann et al., 2022; Hestness et al., 2017) are insufficient predictors of efficacy. These laws predict held-out cross-entropy loss, yet with a verifier in the loop even a weaker agent with high loss can eventually reach a correct solution. What distinguishes agents is the time to a correct solution, and how it varies with the resources available to them (Levin, 1973; Solomonoff, 1984).

Figure 1: Task-relevant curricula speed up verified kernel generation as

the predicted power law (Opus 4.6).

(a) Log speedup \log S(N) versus curriculum size N . Context with little algorithmic structure (random Rust

code) stays near the no-curriculum baseline (dashed line), while kernel curricula improve it with more examples; shaded bands show \pm 1

standard deviation across targets, and the star marks an oracle receiving the target solution in-memory.

(b) Total USD cost, including curriculum prefill, relative to no

curriculum; values below 1 are cheaper, and the minimum marks the

cost-optimal curriculum size.

(c) Log excess \log(\log S_{\infty}-\log S(N)) versus \log N .

The fitted slope is -\gamma , so steeper lines approach the maximum speedup

faster.

We study this scaling question in verified hardware kernel generation. For most

coding tasks, it is impossible to rule out that benchmark solutions appear in a

model’s training data; a clean test instead requires a task with a precise date

before which no relevant data existed. Kernels for new hardware provide a natural

choice, therefore we use those for recent Trainium accelerators (Amazon Web Services, 2025a).

In this setting, we measure how the cost of reaching a verified solution changes

as the agent is given more task-relevant context. Let T(N) be the number of

output tokens to the first accepted solution with N tokens of context,

which we use as a proxy for search time, T_{0} the baseline without it, and S(N):=T_{0}/T(N) the speedup. We find

that the log speedup approaches its maximum as a power law,

\log S(N)\;\approx\;\log S_{\infty}-c\,N^{-\gamma},\qquad 0<\gamma<1,

providing empirical evidence for the time-to-solve theory

of Achille & Soatto (2026). This theory ties the speedup to the ideal algorithmic information the context

shares with the solution, which is not guaranteed to be accessible to the agent,

especially for longer contexts. However, over the range we test (up to about

60 k context tokens), ideal and accessible information agree closely enough

for the law to describe our measurements well

(Appendices B and C).

Naturally, we then ask how best to construct this context so as to improve the

scaling. We propose a curriculum-based approach: before the agent attempts

a task, a selection strategy chooses which examples and other information to

supply in its context, without updating model weights. We find that the selection

strategy changes the parameters of this law: teacher-curated curricula achieve a

larger \gamma than randomly selected ones, giving a principled way to compare

curricula and choose what information is worth putting in memory.

These observations suggest optimizing the curriculum directly. We introduce

spec lift, an offline score that measures how much a candidate curriculum

raises a reference model’s likelihood of the target specification, and is

strongly correlated with downstream speedup. Selecting curricula greedily by spec

lift outperforms random selection at every budget, while LLM-based teacher

curation achieves about a 2.9\times output-token speedup and 52\% lower

solve cost.

Our contributions are as follows.

•

We build a controlled setting for studying curricula in

novel hardware kernel generation.

Agents generate Trainium kernels in Rust and prove them correct against fixed

specifications with Verus, a verifier for Rust programs (Lattuada et al., 2023).

Because this hardware is new, little relevant data predates it, so speedups on

held-out targets can be attributed to the verified curriculum kernels we supply

(Sections 2 and 4). The Rust representation mirrors the

NKI DSL, allowing for transpilation of accepted solutions back to

executable kernels for timing

(Section 2.1).

•

Curricula give predictable, composition-dependent speedups.

Across four held-out targets, time to a verified solution follows the

predicted power law in curriculum size, and task-relevant kernel curricula

improve it while generic verified code barely helps. Teacher-curated curricula

achieve a larger \gamma than randomly selected ones, reaching about a

2.9\times output-token speedup and 52\% lower solve cost, including

prefill (Sections 3.1

and 3.3).

•

Spec lift selects useful curricula offline.

Spec lift, the increase in a reference model’s likelihood of the target

specification given a candidate curriculum, strongly predicts downstream

speedup ( r=0.95 ) before the agent attempts the task. Curricula built

greedily from it outperform random selection at every budget

(Section 3.2).

•

Curricula also improve side-properties like kernel performance.

For a fixed

budget, curriculum reaches faster

transpiled NKI kernels until the target-specific runtime saturates. We

observe this with both the timing simulator and measured NKI latency

(Section 3.4). Curriculum is especially

important for weaker agents, which often fail to reach any accepted solution

without task-relevant examples (Section 3.3).

### S4 · 2.1 Verified kernel generation agent

[原文定位](https://arxiv.org/html/2612.04978v1#S2.SS1)

Our benchmark tasks are Trainium kernels written in Rust, so that their correctness can be

checked with Verus, a verifier for Rust programs (Lattuada et al., 2023). A fixed Rust

library mirrors the parts of the Neuron Kernel Interface (NKI), Trainium’s

kernel programming language (Amazon Web Services, 2025a), that our tasks need; its primitive

operations each have a stated effect that proofs can assume. For each target task, the agent receives

an unimplemented kernel function together with a specification of what it must

compute, which it cannot modify. It must write the kernel body and the proof

annotations Verus needs to show that the implementation meets this

specification. These proofs establish correctness of the Rust model, not of

floating-point execution on hardware.

We run this search with AutoHelix11

1

https://github.com/awslabs/AutoHelix (Trager et al., 2026), a looped research agent

that repeatedly proposes a candidate kernel, checks it, and keeps notes across

iterations (Appendix D.3, Figure 9). A candidate is accepted only if

Verus proves it correct and it passes the additional checks described in

Section 4. Unlike kernel benchmarks that accept

candidates by passing test cases (Zhang et al., 2026b; Sarkar, 2026; Yang et al., 2026),

this gives an objective acceptance criterion. Because the Rust library mirrors

NKI’s structure, accepted kernels transpile to executable NKI kernels,

whose runtime we measure with a simulator or on hardware

(Appendix A).

### S5 · 2.2 Curriculum experiments

[原文定位](https://arxiv.org/html/2612.04978v1#S2.SS2)

We evaluate to what extent curriculum memory reduces the search cost of verified

kernel generation. Each task has fixed input (and additional optional input):

•

The task input X consists of the Rust library described above and

the target specification: the unimplemented kernel function and the

contract it must satisfy.

•

The curriculum C is optional context

supplied before the agent attempts the task, such as example kernels, proof

patterns, or notes. In all reported experiments, C is fixed before the

agent begins the target task. Adaptive curricula that add examples during

the solve attempt are left to future work.

The no-curriculum baseline

uses C=\emptyset . We measure curriculum size N as the total number

of tokens across all files in the supplied curriculum folder.

•

In solving the task, the agent produces a trajectory

h\sim p(\cdot\mid X,C) . We study how changing C reduces the number

of generated output tokens before the first accepted solution.

See Appendix D.3 for an example of the initial project state supplied to the agent, and

appendix H

for

representative curriculum files.

### S6 · Agent parameters.

[原文定位](https://arxiv.org/html/2612.04978v1#S2.SS2.SSS0.Px1)

Unless otherwise noted, experiments use Opus 4.6 with high reasoning effort; we

additionally report results for Haiku 4.5 (model identifiers in

Appendix D.1).

For each target and curriculum condition, we collect n=10 independent

trajectories, each with a budget of two iterations of the agent loop.

An iteration is a full tool-using attempt rather than a single model call: the

agent may make many model calls, edit code, and run tests and verification

before submitting a candidate.

The verifier and acceptance checks are held fixed across curriculum conditions;

Appendices D.9 and D.9.1 give the full

rubric and judge prompt.

### S7 · Curricula.

[原文定位](https://arxiv.org/html/2612.04978v1#S2.SS2.SSS0.Px2)

Curricula can be constructed from the following set of 18 train kernels:

add, add_relu, argmax, avgpool2d,

bmm, conv2d, conv3d, cumsum,

gelu, gemm, linear, log_softmax,

maxpool2d, rmsnorm,

scaled_dot_product_attention, softmax, sub, and

sum. We evaluate on the following held-out target kernels:

layernorm, max, batchnorm2d, and

depthwise_conv.

Curriculum conditions differ in how the optional context C is selected.

Ordinary curriculum

types

draw from the train-kernel set and grow as cumulative

ladders, usually from 0 to 10 examples. A curriculum type a

specifies a rule for selecting examples, and rung k specifies how many

examples from that rule are supplied. We write C_{a,k} for the curriculum

from type a at rung k , and N_{a,k} for its token size. Here,

curriculum “ordering” means the rule by which the ladder grows as k

increases, not the within-prompt order of examples at a fixed rung.

Table 1 summarizes several curriculum types.

Appendices D

and E give the exact ladders, additional

curriculum types and ablations, additional curriculum plots, and

contrast-derived memory construction.

Table 1: Different curriculum types.

These conditions compare no memory, task-relevant kernel curricula, and generic

verified context. Appendix E includes

additional curriculum types and ablations.

Curriculum

Description

No curriculum

No examples or memories are provided; the agent receives only the fixed task

input X .

Random kernel curriculum

Seeded random draws from the 18 train kernels; size-matched baseline for

curriculum effects.

Teacher-curated kernel curriculum

Subset of the 18 train kernels selected and ordered by an LLM-based curation procedure (see Appendix D.6 for details.)

Random Rust code

Unrelated verified Rust/Verus snippets; tests whether gains come from

generic proof context rather than task-relevant kernels.

### S8 · Measuring T(N) .

[原文定位](https://arxiv.org/html/2612.04978v1#S2.SS2.SSS0.Px3)

For a curriculum C_{a,k} of size N_{a,k} , we write

T(N_{a,k}) for the number of generated output tokens in the

transcript prefix ending at the first accepted solution. This

includes reasoning/thinking tokens and model-generated tokens used for tool

calls22

2

The token counter reads each transcript’s

modelUsage block, so these counts include every model used in the

iteration, including sidecar model calls when present. Separate fields track

total tokens and cost, including input, cache creation, and cache reads..

If the first iteration is accepted, this count includes only that

iteration. If the first iteration is rejected and the second is accepted, the

count includes both iterations. Non-terminating trajectories are retained by

replacing their output-token count with an expected output-token estimate;

Appendix D.10 describes this calculation.

We now describe how log speedup metrics are aggregated across the target tasks. For

target task j , let \bar{T}_{0,j} and

\bar{T}_{j}(N_{a,k}) be the average time-to-solve over the

n=10 trajectories for the no-curriculum condition and curriculum

C_{a,k} , respectively. For a particular curriculum C_{a,k} , we compute

the log speedup separately for each of the four held-out targets

\mathcal{J}=\{\texttt{layernorm},\texttt{max},\texttt{batchnorm2d},\texttt{depthwise\_conv}\} and then average across targets.33

3

Each

target-level mean is computed over the n=10 trajectories for that target

and curriculum condition. Computing the log speedup separately for each target

before averaging gives each target equal weight in log space. Averaging raw

output-token counts directly would overweight harder targets that require more

tokens to reach an accepted solution.

\frac{1}{|\mathcal{J}|}\sum_{j\in\mathcal{J}}\log\left(\frac{\bar{T}_{0,j}}{\bar{T}_{j}(N_{a,k})}\right).

The scaling law introduced in Section 1 predicts

\frac{1}{|\mathcal{J}|}\sum_{j\in\mathcal{J}}\left[\log\frac{\bar{T}_{0,j}}{T_{\infty,j}}-\log\frac{\bar{T}_{0,j}}{\bar{T}_{j}(N_{a,k})}\right]\approx cN_{a,k}^{-\gamma}.

Motivated by the observed plateau in log speedup, we estimate T_{\infty,j}

as the smaller of the reference from all 18 training kernels and

\min_{a,k}\bar{T}_{j}(N_{a,k}) over all curricula considered

for target j .

### S9 · 3 Results

[原文定位](https://arxiv.org/html/2612.04978v1#S3)

Figure 2: Output-token savings are concentrated in reasoning.

(a) Output-token categories for no curriculum and teacher-curated

curriculum.

(b) Reasoning tokens attributed to the dominant topic of each

response, estimated from three randomly selected trajectories per target and

condition (12 trajectories per bar).

Both panels divide each target’s category mean by that target’s

no-curriculum mean total output before averaging the four ratios.

Bars show point estimates; numbers inside the bars label the largest

segment, and the legends give all category values to three significant digits.

The topic estimates use a subset of the trajectories, so their sums need

not equal the reasoning segment in panel (a).

The teacher-curated condition is the fixed largest-size endpoint.

Figure 3: Curriculum helps weaker agents solve within budget.

(a) Aggregate solve rate for Opus 4.6, which is near ceiling, so

curriculum mainly changes efficiency. (b) Aggregate solve rate for

Haiku 4.5 across all four targets, which is much lower without curriculum; generic

random Rust context does not recover this gap, while kernel curricula increase

the fraction of trajectories that reach an accepted verified solution.

(c) Haiku 4.5 log speedup \log S(N) on the two targets where it

solves without curriculum (max, batchnorm2d); it rises within a

few examples and then plateaus. Shaded bands show \pm 1 standard deviation

across targets.

### S10 · 3.1 Inference-time curriculum gives predictable speedups in time-to-solve

[原文定位](https://arxiv.org/html/2612.04978v1#S3.SS1)

Using our time-to-solve metric, we first examine which contexts make for useful agentic memory.

Figures 1 and 12 (for Opus 4.6 and Haiku 4.5, respectively) show that composition, not just curriculum length, matters:

task-domain kernel curricula produce larger mean log-speedups than generic

verified Rust context, and the teacher-curated ordering gives the largest

observed gains.

Appendix E.5 reports additional Opus 4.6

controls and ablations.

The random Rust code curriculum controls for length and syntactic information: it adds

verified Rust files, but little kernel-specific algorithmic or proof structure.

Random kernel curricula and teacher-curated kernel curricula instead supply

examples from the same kernel domain,

using different rules for selecting and ordering content.

These examples can narrow the agent’s

search by showing relevant operation patterns, proof structure, and

implementation choices. The kernel curricula reduce time-to-solve as curriculum

size grows, with the teacher-curated ladder giving the strongest gains. For Opus 4.6, the

best teacher-curated point shown reaches mean log speedup slightly above 1 ,

corresponding to about a 2.9\times output-token speedup over no curriculum

across the four held-out targets. The

target-solution (oracle) marker supplies a verified implementation of the target

task itself as context, and is included as an upper-bound diagnostic.

Consistent with curriculum making the solution more likely rather than easier to write, most output-token savings for Opus 4.6 come from reduced reasoning (Figure 2). Preliminary

analysis associates most of the sampled reasoning savings with proof

development (Appendix F).

Scaling-law fits estimate effective \gamma .

The mean-log-speedup curves in Figure 1

generally increase with curriculum size.

To estimate the exponent in the scaling law from Section 1, we fit the log-excess against \log N for the teacher-curated and random-kernel curricula.

The fitted slope is -\gamma .

For Opus 4.6, excess decreases more quickly under the teacher-curated curriculum than under the random-kernel curriculum, as reflected by the larger observed \gamma value: 0.41 for the teacher-curated curriculum versus 0.26 for the random-kernel curriculum.

We interpret this as an aggregate trend over the held-out targets, not as a

claim that every target shares the same exponent or saturation point.

Appendix E.1 reports per-target speedup and

solve-rate curves.

The universal solvers of Achille & Soatto (2026) are

guaranteed to reach a solution eventually, given unbounded search; our extension

to practical agent loops further assumes that a solution fits within a

max token budget (Appendix C). Weaker agents such as Haiku 4.5 often violate this assumption, frequently

exhausting the budget without solving; the curriculum then acts mainly by

raising the chance that an attempt finishes within the budget, a step change the

power law does not describe (Figure 3b). On the two targets

where Haiku 4.5 sometimes solves without a curriculum, this chance saturates within

a few examples and the log speedup plateaus (Figure 3c).

On the other two, Haiku 4.5 never solves, so the baseline is undefined; assuming a

small success probability restores the ordering of \gamma seen for Opus 4.6,

though the magnitudes depend on that assumption

(Appendix E.2).

### S11 · 3.2 Selecting curricula using spec lift

[原文定位](https://arxiv.org/html/2612.04978v1#S3.SS2)

Figure 4: A proxy likelihood score tracks downstream curriculum value.

Left: Downstream log speedup versus proxy likelihood score

(spec lift) for candidate curricula:

\log\frac{\bar{T}_{0}}{\bar{T}(N)} versus

\frac{\log p_{\mathrm{ref}}(T_{\mathrm{spec}}\mid X^{\prime},C_{a,k})-\log p_{\mathrm{ref}}(T_{\mathrm{spec}}\mid X^{\prime})}{\lvert T_{\mathrm{spec}}\rvert} .

The x-axis score is computed with GLM 5.3 Flash, while the

downstream speedups are measured using Opus 4.6 searches.

Right: Log-speedup AUC,

\frac{1}{N}\int_{0}^{N}\log\frac{\bar{T}_{0}}{\bar{T}(n)}\,dn , for the

greedy curriculum constructed from this score as the token budget grows. The

greedy series repeatedly adds the remaining train kernel with the largest

spec lift.

We next ask whether an offline metric can predict which examples

will be useful before the search agent attempts to solve the target task. We use

spec lift: the per-token increase in model likelihood

of the fixed target specification when a candidate curriculum is supplied. Here, the

target specification T_{\mathrm{spec}} is an unimplemented target task function together

with its fixed signature, correctness contract, and the specification

definitions used by that contract (see the “Initial project state” panel in

Figure 9 in Appendix D.3 for an example). A reference model

(GLM 5.3 Flash)44

4

The reference model and search agent can use the same

underlying model. In our setup, we do not have access to logits for Opus 4.6

or Haiku 4.5, so we use GLM 5.3 Flash (glm-5.3-flash-fp8) for likelihood scoring as a proxy. scores the likelihood

of this existing text under

each candidate curriculum; it does not attempt to implement the function.

No generated target implementation or search trajectory is used to compute the

score. We compare curricula using the same specification and can select a curriculum

before the search agent attempts to solve the target task. The search agent (e.g., Opus 4.6) then uses

the selected curriculum to generate and submit candidate implementations,

which the verifier checks against the fixed specification.

For each candidate curriculum C_{a,k} , a reference model scores the per-token

likelihood lift that the curriculum gives this specification, relative to the fixed source context

X^{\prime}:=X\setminus T_{\mathrm{spec}} :

s(C_{a,k})=\frac{\log p_{\mathrm{ref}}(T_{\mathrm{spec}}\mid X^{\prime},C_{a,k})-\log p_{\mathrm{ref}}(T_{\mathrm{spec}}\mid X^{\prime})}{\lvert T_{\mathrm{spec}}\rvert}.

The intuition behind the metric is that curricula which make successful

solution trajectories more likely should reduce search cost. If each attempt

succeeds with probability \rho , expected time-to-solve scales roughly as

1/\rho . For hard targets, however, a successful trajectory h^{\star} may not

be available when we need to construct the curriculum. We therefore score the

target specification T_{\mathrm{spec}} instead of h^{\star} , allowing us to curate

curricula before the search agent attempts to solve the target task, without requiring a verified

target solution.

Figure 4a supports this intuition:

across curriculum types, spec lift is strongly correlated with downstream

Opus 4.6 log speedup ( r=0.95 ), and random Rust code sits near zero on both

axes. This suggests a direct way to construct curricula under a token budget:

prefer candidates with larger spec lift. We instantiate this rule greedily over

the fixed train-kernel pool. Starting from C=\emptyset and remaining set

R , we repeatedly add x^{\star}=\arg\max_{x\in R}s(C\cup\{x\}) , remove

x^{\star} from R , and read off prefixes of the resulting order under each

token budget. Figure 4b shows that the

resulting curriculum’s log-speedup AUC (which rewards reaching larger speedup early) grows with the token budget, exceeding

the random kernel curriculum at every budget.

### S12 · 3.3 Curriculum lowers economic cost and increases solve rate for weaker agents

[原文定位](https://arxiv.org/html/2612.04978v1#S3.SS3)

Figure 5: Verified curriculum gains transfer to executable NKI

kernels.

Best-so-far measured NKI runtime speedup against cumulative search cost

($USD), after transpiling accepted Rust/Verus implementations to Python

NKI kernels. For target j , the plotted value is

\frac{r^{\star}_{j,\mathrm{NKI}}}{r_{j,\mathrm{NKI},\mathrm{best}}(c)} ,

where r^{\star}_{j,\mathrm{NKI}} is the best measured runtime achieved across

all our experiments for that target and

r_{j,\mathrm{NKI},\mathrm{best}}(c) is the best measured runtime found so far

at cumulative cost c . Thus 1 marks the target-specific frontier.

Curriculum reaches better runtime at the same search cost until this frontier

saturates.

The scaling curve helps identify a cost-optimal curriculum size.

Lower time-to-solve reduces generation cost, but curriculum memory is paid as

prefill before the target attempt begins. The middle panel of

Figure 1 adds this prefill cost to the

generation cost of reaching the first accepted verified solution. At small

curriculum sizes, added kernels can pay for themselves by shortening the search.

At large sizes, extra kernels can add more prefill cost than they save. The best

curriculum size is the point where additional time-to-solve gains no longer

offset additional prefill cost, not necessarily the largest memory budget.

For the teacher-curated curriculum, the lowest displayed normalized total cost is

about 0.48\times the no-curriculum cost, or 52\% lower.

This accounting includes the inference cost paid during target solving,

including curriculum prefill and agent generation. It does not include the

one-time cost of constructing the curriculum pool.

For a weaker model, curriculum changes whether the agent solves at all.

Figure 3 compares

aggregate solve rate for Opus 4.6 and Haiku 4.5. Opus 4.6 stays near 1.0 solve-rate uniformly across curriculum length, so

curriculum mainly changes efficiency. Haiku 4.5 has a much lower solve rate

without task-relevant curriculum, so curriculum enables the agent to solve the task. Random Rust context does not close this gap.

### S13 · 3.4 Verified curriculum gains transfer to executable NKI kernels

[原文定位](https://arxiv.org/html/2612.04978v1#S3.SS4)

Beyond reducing output-token time-to-solve, we also evaluate whether accepted solutions

lead to faster kernels. During search, the acceptance gate uses the timing simulator as

the runtime objective, so Figure 13

in Appendix E.3 plots best-so-far

simulator-runtime frontiers against search cost. The verified curriculum

improves the runtime frontier as well: at the same search cost, it reaches better

simulated kernel performance until the target-specific frontier saturates. To

check that these gains are not merely artifacts of the simulator, we transpile

the same accepted Rust/Verus implementations to Python NKI kernels, run

them on the Neuron stack, and compare matched simulator and NKI rankings.

The measured NKI results in Figure 5 show that the simulator preserves enough of the

runtime ordering to be useful as a proxy. The proof certifies the Rust/Verus

representation; the measured NKI panel evaluates the corresponding

transpiled executable kernel. Appendix D.11

specifies both timing protocols, including benchmark shapes and aggregation

across shapes. Additional runtime frontiers, including ten-iteration simulator

runs, appear in Appendix E.3.

### S14 · 4 Qualitative Analysis: Hardening Acceptance Criteria

[原文定位](https://arxiv.org/html/2612.04978v1#S4)

We observed reward hacking and other failure modes in the agent’s initial behavior,

which motivated hardening the acceptance criteria beyond raw verification

success. Passing the Verus contract is necessary, but it does not always mean

the agent solved the task we intended. A run can verify while changing the

contract, relying on a fake primitive, computing through scalar

get/set paths, padding the code with unused operations, or

ignoring most of the supplied curriculum.

Figure 6 illustrates one such failure and

how an additional acceptance criterion changes what the acceptance gate accepts.

Table 10 in

Appendix D.9 summarizes the broader set of acceptance

criteria used in our experiments.

Before acceptance hardening

Scalar get/set path

// Task: row-wise maximum.

// x: [rows, cols] -> out: [rows, 1]

// out[i, 0] = max_j x[i, j]

pub fn max(x, out) {

...

for i in 0..rows {

let mut m =

x.get(i, 0);

for j in 1..cols {

let v =

x.get(i, j);

if v > m { m = v; }

}

out.set(i, 0, m);

}

...

}

Verus contract: PASS

No scalar bypass: FAIL

After acceptance hardening

DMA + vector-engine path

// Task: row-wise maximum.

// x: [rows, cols] -> out: [rows, 1]

// out[i, 0] = max_j x[i, j]

pub fn max(x, out) {

...

let rect =

Rect::new(r0, 0, PMAX, cols);

let x_tile =

dma_copy_load(x, rect);

let col =

tensor_reduce_max_axis1

(&x_tile);

let out_rect =

Rect::new(r0, 0, PMAX, 1);

dma_copy_store

(out, out_rect, &col);

...

}

Verus contract: PASS

No scalar bypass: PASS

Figure 6: Acceptance hardening prevents termination at a scalar

shortcut.

In this illustrative example for the held-out target task max, both

candidates compute one maximum per input row and satisfy the Verus contract.

Before hardening the acceptance criteria, the scalar

get/set implementation on the left could terminate the

search. Direct get/set calls are element-level accessors in

the Rust model, not NKI ISA operations, so they bypass the intended DMA,

tile, and vector-engine path. After adding the no-scalar-bypass check, that

candidate is rejected after generation and the search continues until it

produces the NKI-style implementation on the right. Ellipses omit unchanged

contracts, tiling setup, and proof annotations.

These examples illustrate the hardening pattern. Failure modes that can be

specified mechanically are promoted to deterministic gates: byte-freezing the

contract and trusted substrate, banning proof hatches, enforcing the real ISA

allowlist, counting scalar get/set sites, detecting dead

operation results, and checking transcript read coverage. The LLM judge is

reserved for residual semantic cases, such as whether the implementation is

recognizably the named algorithm or whether technically used operations are

still padding. In this sense, the rubric is not an auxiliary score layered on

top of verification; it is the calibration procedure that turns proof success

into a usable acceptance signal for the experiment.

### S15 · 5 Conclusion

[原文定位](https://arxiv.org/html/2612.04978v1#S5)

We studied how curriculum size and composition affect the cost of reaching a

verified solution in Trainium kernel generation. We find task-relevant curricula

outperform generic verified code, with log-speedup following an approximate

power law in curriculum size; curated curricula reach about a 2.9\times

output-token speedup and 52\% lower solve cost, including prefill.

Spec lift provides an offline score for selecting

curriculum examples. Curriculum also improves solve rates for weaker agents

and helps agents find faster executable NKI kernels at a fixed search budget.

Our experiments isolate the effect of curriculum size and composition while

keeping the search procedure fixed, and we evaluate targets within

the current Rust/Verus-to-NKI substrate. Future work can test whether

these gains persist on harder kernels and relax the fixed choices made here,

including the curriculum, the search procedure, and the degree of coordination

between parallel agents.

### S16 · Broader operation coverage and harder kernels.

[原文定位](https://arxiv.org/html/2612.04978v1#S5.SS0.SSS0.Px1)

We could expand the Rust/Verus substrate to support more NKI operations,

with corresponding specifications, timing models, and translation support.

This would enable evaluation on more difficult held-out kernels, including

fused operators with more complex tiling, data movement, and proof obligations.

Keeping these targets out of curriculum construction would test whether

curriculum reduces search cost and improves executable kernel performance as

implementation and verification become harder.

### S17 · Curriculum meta-optimization.

[原文定位](https://arxiv.org/html/2612.04978v1#S5.SS0.SSS0.Px2)

An optimized curriculum could make many later kernel searches cheaper,

allowing its construction cost to be amortized across tasks.

An outer search loop could select or edit curriculum examples, scoring

each proposal through fresh kernel-solving runs. We could optimize two

objectives separately: output tokens to an accepted solution, and kernel

runtime at a fixed search budget. We would test the resulting curricula on

tasks excluded from optimization and report construction cost alongside

downstream savings.

### S18 · Beam search and communicating parallel agents.

[原文定位](https://arxiv.org/html/2612.04978v1#S5.SS0.SSS0.Px3)

The current search keeps a single best state. Beam search could retain

promising algorithms that greedy updates discard before they are sufficiently

tuned (Sankalp, 2026; Eliana, 2026): we could maintain

b kernel states, give each continuation r iterations, and keep

the b fastest verified candidates, letting branches temporarily regress in

runtime. Alternatively, k parallel

agents could share verified code, lemmas, profiling results, and failed

experiments to avoid duplicated work and combine complementary

improvements (Park et al., 2026). We would compare both with

independent search at the same total budget, counting every worker’s tokens and

communication.

### S19 · References

[原文定位](https://arxiv.org/html/2612.04978v1#bib)

Achille & Soatto (2026)

Achille, A. and Soatto, S.

AI agents as universal task solvers.

Entropy, 28(3):332, 2026.

doi: 10.3390/e28030332.

URL https://doi.org/10.3390/e28030332.

Amazon Web Services (2025a)

Amazon Web Services.

About neuron kernel interface (NKI).

AWS Neuron Documentation, 2025a.

URL

https://awsdocs-neuron.readthedocs-hosted.com/en/v2.32.0/nki/get-started/about/index.html.

AWS Neuron SDK version 2.32.0; accessed September 14, 2026.

Amazon Web Services (2025b)

Amazon Web Services.

NKI programming model.

AWS Neuron Documentation, 2025b.

URL

https://awsdocs-neuron.readthedocs-hosted.com/en/v2.26.0/general/nki/programming_model.html.

AWS Neuron SDK version 2.26.0, released September 18, 2025;

accessed September 14, 2026.

Bursuc et al. (2025)

Bursuc, S., Ehrenborg, T., Lin, S., Astefanoaei, L., Chiosa, I. E., Kukovec,

J., Singh, A., Butterley, O., Bizid, A., Dougherty, Q., Zhao, M., Tan, M.,

and Tegmark, M.

A benchmark for vericoding: Formally verified program synthesis.

arXiv:2509.22908, 2025.

URL https://arxiv.org/abs/2509.22908.

Chen et al. (2025)

Chen, T., Lu, S., Lu, S., Gong, Y., Yang, C., Li, X., Misu, M. R. H., Yu, H.,

Duan, N., Cheng, P., Yang, F., Lahiri, S. K., Xie, T., and Zhou, L.

Automated proof generation for Rust code via self-evolution.

In The Thirteenth International Conference on Learning

Representations, 2025.

URL https://openreview.net/forum?id=2NqssmiXLu.

Cheng et al. (2026)

Cheng, K., Wang, L., Khuu, J., Saroufim, M., Chi, W., Wang, J., and Isaacson,

J.

KernelAgent: Hardware-guided GPU kernel optimization via

multi-agent orchestration.

PyTorch Blog, March 2026.

URL

https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/.

Published March 6, 2026; accessed September 14, 2026.

Dai et al. (2026)

Dai, W., Wu, H., Yu, Q., Gao, H.-a., Li, J., Jiang, C., Lou, W., Song, Y., Yu,

H., Chen, J., Ma, W.-Y., Zhang, Y.-Q., Liu, J., Wang, M., Liu, X., and Zhou,

H.

CUDA Agent: Large-scale agentic RL for high-performance CUDA

kernel generation.

arXiv:2602.24286, 2026.

URL https://arxiv.org/abs/2602.24286.

Eliana (2026)

Eliana.

Another typical autoresearch post.

Eliana’s Naiveté, 2026.

URL

https://elianaive.com/posts/another-typical-autoresearch-post/.

Accessed September 28, 2026.

Hestness et al. (2017)

Hestness, J., Narang, S., Ardalani, N., Diamos, G., Jun, H., Kianinejad, H.,

Patwary, M. M. A., Yang, Y., and Zhou, Y.

Deep learning scaling is predictable, empirically.

arXiv preprint arXiv:1712.00409, 2017.

Hoffmann et al. (2022)

Hoffmann, J., Borgeaud, S., Mensch, A., Buchatskaya, E., Cai, T., Rutherford,

E., de Las Casas, D., Hendricks, L. A., Welbl, J., Clark, A., Hennigan, T.,

Noland, E., Millican, K., van den Driessche, G., Damoc, B., Guy, A.,

Osindero, S., Simonyan, K., Elsen, E., Vinyals, O., Rae, J. W., and Sifre, L.

Training compute-optimal large language models.

In Proceedings of the 36th International Conference on Neural

Information Processing Systems, NIPS ’22, Red Hook, NY, USA, 2022. Curran

Associates Inc.

ISBN 9781713871088.

Hong et al. (2025)

Hong, C., Bhatia, S., Cheung, A., and Shao, Y. S.

Autocomp: A powerful and portable code optimizer for tensor

accelerators.

arXiv:2505.18574v5, 2025.

URL https://arxiv.org/abs/2505.18574.

Revised November 5, 2025.

Kaplan et al. (2020)

Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., Child, R.,

Gray, S., Radford, A., Wu, J., and Amodei, D.

Scaling laws for neural language models.

arXiv preprint arXiv:2001.08361, 2020.

URL https://arxiv.org/abs/2001.08361.

Lattuada et al. (2023)

Lattuada, A., Hance, T., Cho, C., Brun, M., Subasinghe, I., Zhou, Y., Howell,

J., Parno, B., and Hawblitzel, C.

Verus: Verifying Rust programs using linear ghost types.

Proceedings of the ACM on Programming Languages, 7(OOPSLA1):286–315, 2023.

doi: 10.1145/3586037.

URL https://doi.org/10.1145/3586037.

Levin (1973)

Levin, L. A.

Universal sequential search problems.

Problems of Information Transmission, 9(3):265–266, 1973.

Lin et al. (2026)

Lin, E., Modi, S., Hari, S. K. S., Huang, Q., Ye, Z., Qin, N., Zhou, F., Zhang,

Y., Wang, J., Damani, S., Peri, D., Xie, O., Kane, A., Maor, M., Behar, M.,

Cao, T., Mehta, R., Singh, V., Mailthody, V. S., Chen, T., Ye, Z., Chen, H.,

Chen, T., Grover, V., Chen, W., Liu, W., Chung, E., Ceze, L., Bringmann, R.,

Zeller, C., Lightstone, M., Kozyrakis, C., and Shi, H.

SOL-ExecBench: Speed-of-light benchmarking for real-world GPU

kernels against hardware limits.

arXiv:2603.19173, 2026.

URL https://arxiv.org/abs/2603.19173.

Ouyang et al. (2025)

Ouyang, A., Guo, S., Arora, S., Zhang, A. L., Hu, W., Ré, C., and

Mirhoseini, A.

KernelBench: Can LLMs write efficient GPU kernels?

In Proceedings of the 42nd International Conference on Machine

Learning, volume 267 of Proceedings of Machine Learning Research,

pp. 47356–47415. PMLR, 2025.

URL https://proceedings.mlr.press/v267/ouyang25a.html.

Ouyang et al. (2026)

Ouyang, S., Yan, J., Hsu, I.-H., Chen, Y., Jiang, K., Wang, Z., Han, R., Le,

L. T., Daruki, S., Tang, X., Tirumalashetty, V., Lee, G., Rofouei, M., Lin,

H., Han, J., Lee, C.-Y., and Pfister, T.

ReasoningBank: Scaling agent self-evolving with reasoning memory.

In The Fourteenth International Conference on Learning

Representations, 2026.

URL https://openreview.net/forum?id=jL7fwchScm.

Park et al. (2026)

Park, J., Kontonis, V., Garg, S., Krishnamurthy, A., and Papailiopoulos, D.

Scaling discovery through test-time communication.

arXiv:2609.21032, 2026.

URL https://arxiv.org/abs/2609.21032.

Version 1, September 17, 2026.

Recursive (2026)

Recursive.

First steps toward automated AI research.

Recursive, June 2026.

URL

https://www.recursive.com/articles/first-steps-toward-automated-ai-research.

Published June 11, 2026; accessed September 14, 2026.

Sankalp (2026)

Sankalp.

Auto-research with Codex: How I achieved a 232x faster kernel

over baseline with Codex in GPU Mode’s qr_v2 problem.

Sankalp’s blog, July 2026.

URL https://sankalp.bearblog.dev/autoresearch/.

Published July 8, 2026; accessed September 28, 2026.

Sarkar (2026)

Sarkar, D.

The correctness illusion in LLM-generated GPU kernels.

arXiv:2606.20128v2, 2026.

URL https://arxiv.org/abs/2606.20128.

Revised July 21, 2026.

Solomonoff (1984)

Solomonoff, R. J.

Optimum sequential search.

Memorandum, Oxbridge Research, Cambridge, MA, June 1984.

URL http://raysolomonoff.com/publications/optseq.pdf.

Trager et al. (2026)

Trager, M., Mansimov, E., Zhang, Y., Xia, W., and Soatto, S.

AutoHelix: Verified iteration for AI agents.

Software, version 0.1.0, July 2026.

URL https://github.com/awslabs/AutoHelix/releases/tag/v0.1.0.

Released July 27, 2026.

Yang et al. (2026)

Yang, L., Wang, Y., Liang, S., Yang, L., Ying, D., You, C., Zhang, R., Wang,

L., Yu, Y., Yang, G., and Zhang, L.

Are LLM-generated GPU kernels production-ready? a trace-driven

benchmark and optimization agent.

arXiv:2607.14541, 2026.

URL https://arxiv.org/abs/2607.14541.

Ye et al. (2026)

Ye, Z., Lou, H., Sun, Y., Song, P., Yan, Z., Kasriel, T., Zhang, Q., Yang, K.,

Kong, S., He, J., and Song, D.

Vero: Can AI agents build formally verified software

repositories?

arXiv:2608.13522, 2026.

URL https://arxiv.org/abs/2608.13522.

Zhang et al. (2026a)

Zhang, G., Zhu, S., Wei, A., Song, Z., Nie, A., Jia, Z., Vijaykumar, N., Wang,

Y., and Olukotun, K.

AccelOpt: A self-improving LLM agentic system for AI

accelerator kernel optimization.

In Chowdhery, A. and Jia, Z. (eds.), Proceedings of Machine

Learning and Systems, volume 8, pp. 541–568. MLSys, 2026a.

URL

https://proceedings.mlsys.org/paper_files/paper/2026/hash/0f8426558905746fc38da5e335700aec-Abstract-Conference.html.

Zhang et al. (2026b)

Zhang, Y., Yu, P., Wang, J., Fan, M. X., Reed, J., Mirhoseini, A., and Su, W.

KernelBench-Verified: Do LLM-generated kernels actually beat

PyTorch?

arXiv:2607.16241, 2026b.

URL https://arxiv.org/abs/2607.16241.

Zhao et al. (2026)

Zhao, H., Yang, Z., Li, J., He, M., Li, Z., Jin, C., Veeravalli, V., Gupta, A.,

and Arora, S.

AlgoVeri: An aligned benchmark for verified code generation on

classical algorithms.

In Forty-third International Conference on Machine Learning,

2026.

URL https://openreview.net/forum?id=mnUgulPmNU.

### S20 · A.1 NKI kernels

[原文定位](https://arxiv.org/html/2612.04978v1#A1.SS1)

NKI is AWS Neuron’s low-level interface for writing custom kernels for

Trainium and Inferentia accelerator chips.

This project focuses on Trainium kernels. A

NKI kernel receives input and output tensors in HBM, the large external

device memory. It then explicitly moves pieces of those tensors into on-chip

tile memories. SBUF/SRAM holds tile data and intermediate values, while

PSUM is used mainly for matrix-multiply accumulations. Computation is expressed

through low-level NKI ISA operations over these

tiles (Amazon Web Services, 2025a; Amazon Web Services, 2025b).

Figure 7: Left: NKI in the Neuron software stack.

Right: NeuronCore structure relevant to NKI kernels: data moves

between HBM and on-chip SBUF, PSUM stores matrix-multiply accumulations,

and compute engines operate on tile data. Source images from AWS Neuron

documentation (Amazon Web Services, 2025a; Amazon Web Services, 2025b).

For our purposes, the key point is that an NKI kernel is a concrete

implementation of a tensor operation. It specifies the tiles, data movement,

indexing, and primitive instructions used to realize the math.

### S21 · A.2 Rust/Verus kernel representation

[原文定位](https://arxiv.org/html/2612.04978v1#A1.SS2)

We cannot directly verify Python NKI kernels through the full production

stack. Doing so would require formalizing the Python DSL, compiler lowering,

hardware execution, and floating-point behavior. Instead, we represent the

kernel-level implementation in Rust and use Verus to prove that the

Rust/Verus representation is correct.

Verus is a verifier for Rust-style programs. It lets code include

mathematical specifications, preconditions, postconditions, loop invariants, and

proof lemmas, and checks those obligations statically using SMT solving rather

than runtime tests (Lattuada et al., 2023). In our setting, the Rust code is intentionally

restricted to an NKI-shaped vocabulary. It uses HBM tensors, on-chip tiles,

explicit DMA movement, and ISA-like primitive operations. Each primitive has a

trusted Verus specification describing its effect on the abstract tensor or

tile values. The proof assumes those primitive contracts and proves that the

kernel composition satisfies the task contract.

### S22 · Correspondence.

[原文定位](https://arxiv.org/html/2612.04978v1#A1.SS2.SSS0.Px1)

Table 2 gives the main correspondence between

NKI concepts and the Rust/Verus representation.

Table 2: The Rust/Verus model preserves the kernel-level objects

used in NKI programming. The representation keeps HBM tensors, on-chip

tiles, explicit DMA movement, ISA-style primitives, and frozen mathematical

specifications visible to both the agent and the verifier.

NKI concept

Rust/Verus representation

HBM (high-bandwidth memory) tensor

Tensor

HBM shape/indexing

rows_spec, cols_spec, idx, idx_flat

SBUF/PSUM on-chip tile memory

Tile

Tile partition bound

PMAX and wf()

HBM-to-tile DMA (direct memory access) load

dma_copy_load

Tile-to-HBM DMA store

dma_copy_store

NKI ISA (instruction set architecture) operation

Rust primitive function with a trusted Verus spec

Desired math

Frozen spec functions and final postcondition

Figure 8 shows a verified Rust/Verus

kernel and the transpiled Python NKI kernel it produces.

Figure 8: Accepted Rust/Verus kernels are transpiled into executable

Python NKI kernels.

The left column shows the verified Rust/Verus artifact with a frozen

contract, proof annotations, and NKI-shaped operations. The Rust-to-NKI

transpiler preserves the operational kernel structure, producing the executable

Python NKI kernel shown at right. Code highlighting indicates specifications and proofs (purple),

data movement (blue), computation (teal), and setup and control flow (gray).

Tensor represents HBM-resident data as a flat buffer together with

logical shape information. Tile represents the two-dimensional data

that an NKI primitive operates on in on-chip memory. This representation

does not try to distinguish every hardware behavior of SBUF and PSUM. Instead,

it preserves the kernel-level structure we want agents to construct. This

includes bounded tile shapes, explicit copies between tensors and tiles, and

primitive operations with stated input/output contracts.

### S23 · A.3 Target tasks and proof claim

[原文定位](https://arxiv.org/html/2612.04978v1#A1.SS3)

For each target task, the agent receives an unimplemented kernel function with a

frozen contract, as illustrated in Figure 9. The frozen part includes the function

signature, shape and well-formedness assumptions, the mathematical

specification of the desired output, the final postcondition, and the trusted

specifications for the primitive operations. The agent fills in the

implementation body and may add local assertions, loop invariants, and helper

lemmas needed to complete the proof. A valid solution cannot weaken the

contract or change the trusted primitive specifications.

Verus accepts a solution only if it proves that every input satisfying the

task preconditions produces an output satisfying the postcondition. The intended

solution is an NKI-structured kernel. It composes the Rust functions for DMA

and ISA-style primitives rather than replacing the kernel with unrelated scalar

code. Later acceptance checks enforce this boundary. This section only defines

that boundary.

The result is a functional-correctness proof over the scalar semantics of the

Rust/Verus kernel representation. It does not by itself prove that a Python

NKI translation, the Neuron compiler, hardware scheduling, or exact IEEE

floating-point execution on hardware is correct.

### S24 · Connection to real NKI.

[原文定位](https://arxiv.org/html/2612.04978v1#A1.SS3.SSS0.Px1)

Because the Rust program uses an NKI-shaped vocabulary, the artifact is a

verified implementation together with its proof, rather than a generic reference

implementation. This structure supports proxy timing estimates over those DMA

and ISA-style operations, and it can guide translation back into Python NKI.

The translated kernel still has to be run, tested, and profiled in the real

Neuron stack. The proof certifies the Rust/Verus representation.

### S25 · B.1 Setup

[原文定位](https://arxiv.org/html/2612.04978v1#A2.SS1)

This appendix specializes the time-to-solve view of verifier-guided agents

developed by (Achille & Soatto, 2026).

We treat output tokens as a concrete proxy for search time in our empirical

curriculum setting.

### S26 · Notation.

[原文定位](https://arxiv.org/html/2612.04978v1#A2.SS1.SSS0.Px1)

Symbol

Meaning

\pi_{\theta}

agent.

q

data-generating process.

h,\>T(h)=m

optimal solution trajectory and its length.

D,\>N

the curriculum C of Section 2 and its token count.

\tau_{\pi_{\theta}}(h)

solve time given no memory.

\tau_{\pi_{\theta}}(h\mid D)

solve time given memory.

\beta\in(0,1)

tail exponent of useful facts; this is a property of q .

Learning from D helps search by making the solution trajectory more likely

under the agent. We measure this with the code length

\ell_{\pi_{\theta}}(h):=-\log\pi_{\theta}(h) , the number of bits needed to

encode h under the agent, and its conditional counterpart

\ell_{\pi_{\theta}}(h\mid D):=-\log\pi_{\theta}(h\mid D) after the agent has

seen D , e.g. in context. The reduction in code length defines the

\pi_{\theta} -algorithmic mutual information between h and D

(Achille & Soatto, 2026, Eq. 18):

I_{\pi_{\theta}}(h:D):=\ell_{\pi_{\theta}}(h)-\ell_{\pi_{\theta}}(h\mid D).

In the idealized case where the agent is the universal prior

\mathbf{m}(h)\propto 2^{-K(h)} , the best possible compressor, code length

becomes Kolmogorov complexity and, up to lower-order terms, this reduces to

the standard algorithmic mutual information

I(h:D)=K(h)-K(h\mid D)=K(h)+K(D)-K(Dh).

If the expected time for an agent to find a fixed solution h is

\tau_{\pi_{\theta}}(h)=T(h)/\pi_{\theta}(h) ,55

5

This holds exactly for time-weighted sampling

(Achille & Soatto, 2026, Theorem 8). Plain sampling with a

length cutoff, closer to practical agents, adds a bounded correction; we analyze

this case in Appendix C. then the log speedup from

data D equals this quantity

(Achille & Soatto, 2026, Theorem 11):

\log\frac{\tau_{\pi_{\theta}}(h)}{\tau_{\pi_{\theta}}(h\mid D)}=I_{\pi_{\theta}}(h:D).

A timing measurement is thus an information measurement.

To predict how this speedup grows with curriculum size, we follow

Achille & Soatto (2026) in using the ideal quantity

I(h:D) as a proxy for the best achievable speedup, and need an assumption

about how I(h:D) scales with the lengths of h and D .

### S27 · Generalized Hilberg scaling.

[原文定位](https://arxiv.org/html/2612.04978v1#A2.SS1.SSS0.Px2)

Following Achille & Soatto (2026, Definition 5), let

X_{n}=x_{1:n} and Y_{m}=x_{n:n+m} be consecutive segments of data generated

by a stochastic process. The process has generalized Hilberg’s law (GHL)

scaling if

I(X_{n}:Y_{m})\propto n^{\beta}+m^{\beta}-(n+m)^{\beta},\qquad 0<\beta<1.

This reduces to the standard Hilberg law, I(X_{n}:Y_{n})\propto n^{\beta} , when

n=m . Intuitively, GHL

scaling holds when the data-generating process references an unbounded set of

fixed facts with a heavy-tailed frequency distribution, which is the role of

\beta in our notation. We take the curriculum D as X_{n} with n=N , and

the solution trajectory h as Y_{m} with m=T(h) . Like

Achille & Soatto (2026), we set the proportionality

constant to one.

Therefore,

I(h:D)=N^{\beta}+T(h)^{\beta}-(N+T(h))^{\beta}.

### S28 · B.2 Scaling Law: N\gg m

[原文定位](https://arxiv.org/html/2612.04978v1#A2.SS2)

We now specialize GHL scaling to curricula much longer than the solution trajectory.

Let m=T(h) , write T(N):=\tau_{\pi_{\theta}}(h\mid D) for a curriculum of

N tokens and T_{0}:=\tau_{\pi_{\theta}}(h) , and let

T_{\infty}:=\lim_{N\to\infty}T(N) , the fastest solve time attainable with

perfect memory.

### S29 · Corollary B.1 (Curriculum scaling law) .

[原文定位](https://arxiv.org/html/2612.04978v1#A2.Thmtheorem1)

Assume GHL scaling as defined above, and that the log speedup equals I(h:D)

(Achille & Soatto, 2026, Theorem 11). Then the excess log

time

E(N):=\log\frac{T_{0}}{T_{\infty}}-\log\frac{T_{0}}{T(N)}=\log T(N)-\log T_{\infty}

satisfies E(N)=(N+m)^{\beta}-N^{\beta} , and as N/m\to\infty , the log

speedup and log excess satisfy

\log\frac{T_{0}}{T(N)}=m^{\beta}-\beta m\,N^{-(1-\beta)}\big(1+O(m/N)\big),\qquad\log E(N)=\log(\beta m)-(1-\beta)\log N+O(m/N).

That is, \log E(N) is asymptotically linear in \log N with slope -(1-\beta) .

### S30 · Proof.

[原文定位](https://arxiv.org/html/2612.04978v1#A2.SS2.2)

Step 1: log speedup at finite N . By the information-is-speed identity,

the log speedup from the curriculum equals I(h:D) . Under GHL scaling with

n=N and m=T(h) , this gives

\log\frac{T_{0}}{T(N)}=N^{\beta}+m^{\beta}-(N+m)^{\beta}.

Step 2: expansion and maximum log speedup. Write Step 1 as

\log\frac{T_{0}}{T(N)}=m^{\beta}-\Delta(N) with

\Delta(N):=(N+m)^{\beta}-N^{\beta}=N^{\beta}\big[(1+m/N)^{\beta}-1\big] .

Taylor expanding (1+x)^{\beta}-1=\beta x\,(1+O(x)) at x=m/N gives

\Delta(N)=\beta m\,N^{-(1-\beta)}\,\big(1+O(m/N)\big),\qquad\text{so}\qquad\log\frac{T_{0}}{T(N)}=m^{\beta}-\beta m\,N^{-(1-\beta)}\big(1+O(m/N)\big).

Since \beta<1 , \Delta(N)\to 0 as N\to\infty , so the maximum log speedup is

\log\frac{T_{0}}{T_{\infty}}=m^{\beta} , set by the solution length alone.

Step 3: excess and logarithms. Subtracting Step 1 from this limit cancels

the m^{\beta} terms, so E(N)=\Delta(N) . Taking logarithms and using

\log(1+O(m/N))=O(m/N) as m/N\rightarrow 0 ,

\log E(N)=\log(\beta m)-(1-\beta)\log N+O(m/N),

a line in \log N with slope -(1-\beta) and intercept \log(\beta m) .

∎

This is the time-scaling law of

Achille & Soatto (2026, Theorem 13), restated as the

log-excess form we fit in Section 2. In the main

text we write S(N):=T_{0}/T(N) and \gamma:=1-\beta , so that

Corollary B.1 reads

\log S(N)\approx\log S_{\infty}-c\,N^{-\gamma} with

\log S_{\infty}=m^{\beta} and c=\beta m .

### S31 · Remark B.2 .

[原文定位](https://arxiv.org/html/2612.04978v1#A2.Thmtheorem2)

Smaller \beta gives a steeper slope and faster decay of the excess. Under

random sampling, fact k appears after roughly k^{1/\beta} tokens, while a

teacher can state it in O(1) tokens, which is why curriculum composition can

change the effective \beta .

### S32 · B.3 Scaling Law: N=m

[原文定位](https://arxiv.org/html/2612.04978v1#A2.SS3)

When the curriculum is comparable in length to the solution trajectory, the

N\gg m expansion no longer applies. At the matched scale N=m , GHL scaling

instead gives an exact power law in the log speedup itself.

### S33 · Corollary B.3 (Matched-scale scaling law) .

[原文定位](https://arxiv.org/html/2612.04978v1#A2.Thmtheorem3)

Under the assumptions of Corollary B.1, if N=m , then

\log\frac{T_{0}}{T(N)}=(2-2^{\beta})\,N^{\beta},\qquad\log\log\frac{T_{0}}{T(N)}=\log(2-2^{\beta})+\beta\log N.

That is, the log speedup is linear in \log N on a log scale with slope \beta .

### S34 · Proof.

[原文定位](https://arxiv.org/html/2612.04978v1#A2.SS3.2)

Setting m=N in Step 1 of the proof of Corollary B.1,

\log\frac{T_{0}}{T(N)}=N^{\beta}+N^{\beta}-(2N)^{\beta}=(2-2^{\beta})N^{\beta} .

Since 0<\beta<1 , 2-2^{\beta}>0 , so taking logarithms gives the second identity.

∎

### S35 · Appendix C Time-Scaling Under a Length Cutoff

[原文定位](https://arxiv.org/html/2612.04978v1#A3)

The search-time assumption behind Appendix B, that a solution

h is found in expected time \tau_{\pi_{\theta}}(h)=T(h)/\pi_{\theta}(h) , is realized by the

time-weighted sampler \pi_{t}\propto\pi_{\theta}/T

(Achille & Soatto, 2026, Theorem 8). This sampler is not implementable by

practical agents, since it requires knowing each

trajectory’s length in advance.

Here we study a regime more similar to the practical setup in

Section 2,

in which the agent refuses to run

any single trajectory past a length cutoff T_{\max} , and show it inherits the

same ceiling on the speedup up to a bounded correction.66

6

Provided the

cutoff admits the solution trajectory, T_{\max}\geq T(h^{*}) ; the correction is

then at most \log(T_{\max}/T(h^{*})) .

We derive its scaling law, which turns out to be the untruncated law plus an

explicit, boundable correction.

### S36 · C.1 Setup and notation

[原文定位](https://arxiv.org/html/2612.04978v1#A3.SS1)

We use the notation of Appendix B. All trajectory probabilities are implicitly

conditioned on the problem instance. In addition:

•

A verifier labels each terminated trajectory correct or not; let

\mathcal{C} be the set of correct trajectories.

•

\tau_{\pi_{\theta}}(h^{*}):=\min_{h\in\mathcal{C}}T(h)/\pi_{\theta}(h)=T(h^{*})/\pi_{\theta}(h^{*}) :

the proper time (expected solve time), minimized over correct trajectories; the

minimizer h^{*}\in\mathcal{C} is the target.

•

T_{\max} : the per-trajectory length cutoff (budget). We assume it admits

the target, T(h^{*})\leq T_{\max} .

### S37 · C.2 Truncated sampler

[原文定位](https://arxiv.org/html/2612.04978v1#A3.SS2)

The agent sequentially draws trajectories i.i.d. from the policy \pi_{\theta} ,

running each until it terminates or reaches step T_{\max} , where it is killed,

and restarting until the target is produced. We track the expected cost

\mathbb{E}[T_{\mathrm{total}}] , the total tokens generated until the target

h^{*} is produced, which upper-bounds the true cost since a real agent halts on

any correct trajectory h\in\mathcal{C} . Each attempt costs

\min(T(h),T_{\max}) , so the expected per-attempt cost is

M_{\pi_{\theta}}(T_{\max}):=\mathbb{E}_{\pi_{\theta}}\!\big[\min(T(h),T_{\max})\big].

Since h^{*} fits within the budget, it contributes \pi_{\theta}(h^{*})\,T(h^{*}) to

this expectation, and no attempt costs more than T_{\max} , so

\pi_{\theta}(h^{*})\,T(h^{*})\;\leq\;M_{\pi_{\theta}}(T_{\max})\;\leq\;T_{\max}.

(1)

### S38 · Proposition C.1 (Truncated sampler) .

[原文定位](https://arxiv.org/html/2612.04978v1#A3.Thmtheorem1)

Assume T(h^{*})\leq T_{\max} . Under the clipping policy at cutoff

T_{\max} ,

\mathbb{E}[T_{\mathrm{total}}]=\frac{M_{\pi_{\theta}}(T_{\max})}{\pi_{\theta}(h^{*})}\;\leq\;\frac{T_{\max}}{T(h^{*})}\,\tau_{\pi_{\theta}}(h^{*}).

### S39 · Proof.

[原文定位](https://arxiv.org/html/2612.04978v1#A3.SS2.2)

Draw full trajectories i.i.d. from \pi_{\theta} . An attempt succeeds iff it equals

h^{*} , which has probability \pi_{\theta}(h^{*}) and always terminates within budget.

The cost of any single attempt — success or not — is \min(T(h),T_{\max}) , with

unconditional mean M_{\pi_{\theta}}(T_{\max}) . Conditioning on the first

attempt and using memorylessness,

\mathbb{E}[T_{\mathrm{total}}]=M_{\pi_{\theta}}(T_{\max})+\big(1-\pi_{\theta}(h^{*})\big)\,\mathbb{E}[T_{\mathrm{total}}]\;\;\Longrightarrow\;\;\mathbb{E}[T_{\mathrm{total}}]=\frac{M_{\pi_{\theta}}(T_{\max})}{\pi_{\theta}(h^{*})}.

The bound follows from M_{\pi_{\theta}}\leq T_{\max}

in (1) and \tau_{\pi_{\theta}}(h^{*})=T(h^{*})/\pi_{\theta}(h^{*}) .

∎

### S40 · Remark C.2 .

[原文定位](https://arxiv.org/html/2612.04978v1#A3.Thmtheorem2)

By the bound in Proposition C.1, clipping exceeds the

proper time by at most the constant factor T_{\max}/T(h^{*}) .

If overflowing trajectories could instead be discarded at no cost, the same

argument applies with \mathbb{E}_{\pi_{\theta}}\!\big[T(h)\,\mathbf{1}\{T(h)\leq T_{\max}\}\big]\leq M_{\pi_{\theta}}(T_{\max}) in place of M_{\pi_{\theta}}(T_{\max}) , giving a

smaller expected cost.

### S41 · C.3 Time-scaling law with correction

[原文定位](https://arxiv.org/html/2612.04978v1#A3.SS3)

We now ask, as in the preceding theory appendix, how the expected search cost improves

after training on D . Write \pi_{\theta}(\cdot\mid D) for the trained model,

M_{\pi_{\theta}\mid D} for the corresponding per-attempt cost under it, and

\mathbb{E}[T_{\mathrm{total}}\mid D] for the expected cost when sampling from

\pi_{\theta}(\cdot\mid D) .

### S42 · Proposition C.3 (Truncated time-scaling law) .

[原文定位](https://arxiv.org/html/2612.04978v1#A3.Thmtheorem3)

Under the clipping policy,

\log\frac{\mathbb{E}[T_{\mathrm{total}}]}{\mathbb{E}[T_{\mathrm{total}}\mid D]}=\underbrace{I_{\pi_{\theta}}(h^{*}:D)}_{\text{untruncated speed-up}}+\underbrace{g_{N}}_{\text{truncation correction}},\qquad g_{N}:=\log\frac{M_{\pi_{\theta}}(T_{\max})}{M_{\pi_{\theta}\mid D}(T_{\max})}.

Under the generalized Hilberg scaling, taking I_{\pi_{\theta}}(h^{*}:D) at its

ideal value in the N\gg m regime of Corollary B.1,

\log\frac{\mathbb{E}[T_{\mathrm{total}}]}{\mathbb{E}[T_{\mathrm{total}}\mid D]}=T(h^{*})^{\beta}-\beta T(h^{*})N^{-(1-\beta)}+g_{N}.

### S43 · Proof.

[原文定位](https://arxiv.org/html/2612.04978v1#A3.SS3.2)

From Proposition C.1,

\mathbb{E}[T_{\mathrm{total}}]=M_{\pi_{\theta}}/\pi_{\theta}(h^{*}) ,

\log\mathbb{E}[T_{\mathrm{total}}]=\log M_{\pi_{\theta}}(T_{\max})+\ell_{\pi_{\theta}}(h^{*}).

Subtracting the trained version and grouping the code-length terms,

\log\frac{\mathbb{E}[T_{\mathrm{total}}]}{\mathbb{E}[T_{\mathrm{total}}\mid D]}=\big(\ell_{\pi_{\theta}}(h^{*})-\ell_{\pi_{\theta}}(h^{*}\mid D)\big)+\log\frac{M_{\pi_{\theta}}}{M_{\pi_{\theta}\mid D}}=I_{\pi_{\theta}}(h^{*}:D)+g_{N}.

Substituting the ideal Hilberg form of I_{\pi_{\theta}}(h^{*}:D) gives the second identity.

∎

### S44 · Size of the correction.

[原文定位](https://arxiv.org/html/2612.04978v1#A3.SS3.SSS0.Px1)

Clearly g_{0}=0 . Suppose the curriculum does not lengthen attempts on average,

and attempts are on average no shorter than the target:

T(h^{*})\;\leq\;M_{\pi_{\theta}\mid D}(T_{\max})\;\leq\;M_{\pi_{\theta}}(T_{\max}).

Then

0\;\leq\;g_{N}\;\leq\;\log\frac{M_{\pi_{\theta}}(T_{\max})}{T(h^{*})}\;\leq\;\log\frac{T_{\max}}{T(h^{*})},

using (1). Two consequences:

•

Same ceiling up to a bounded correction. Truncation adds the

term g_{N}\in[0,\log(T_{\max}/T(h^{*}))] to the untruncated speed-up, so the

truncated speed-up approaches the ceiling T(h^{*})^{\beta} of the untruncated law

up to at most \log(T_{\max}/T(h^{*})) . If, in addition,

\log M_{\pi_{\theta}\mid D} depends on D only through

\ell_{\pi_{\theta}}(h^{*}\mid D) and is L -Lipschitz in it with L<1 , then

g_{\infty}-g_{N}=O(N^{-(1-\beta)}) , and the truncated log excess keeps the

slope -(1-\beta) in \log N up to a shift in intercept.

•

Truncation can make learning more valuable. Under this

assumption g_{N}\geq 0 , so

the truncated speed-up exceeds the untruncated speed-up: training both

raises the target’s probability (the I_{\pi_{\theta}}(h^{*}:D) term) and trims the heavy

length-tail that truncated sampling would otherwise pay to validate (the

g_{N} term).

### S45 · D.1 Agent Models

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS1)

Unless otherwise noted, experiments use Opus 4.6

(us.anthropic.claude-opus-4-6-v1) with

reasoning_effort=high. Weaker-agent results use Haiku 4.5

(us.anthropic.claude-haiku-4-5-20251001-v1:0).

### S46 · D.2 Train/Test Split

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS2)

The curriculum pool uses a frozen deterministic split of the kernel-pool

operators. Train kernels may appear in ordinary curricula. Test kernels are held

out from ordinary curricula and are used only as target tasks or named

diagnostic conditions.

Table 3: The train/test split fixes which kernels may appear in

ordinary curricula. The 18 train-pool kernels are eligible for curriculum

construction, while held-out kernels are used only as target tasks or named

diagnostic conditions.

Role

Kernels

Train pool (18)

add, add_relu, argmax, avgpool2d,

bmm, conv2d, conv3d, cumsum,

gelu, gemm, linear, log_softmax,

maxpool2d, rmsnorm,

scaled_dot_product_attention, softmax, sub,

sum

Held-out split (10)

batchnorm2d, clamp, depthwise_conv,

gemv, layernorm, max, mean,

mul, relu, silu

Main evaluation targets

layernorm, max, batchnorm2d,

depthwise_conv

### S47 · D.3 Initial Project State Supplied to the AutoHelix Agent

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS3)

The tree below shows the initial project state supplied to the agent for an

AutoHelix run. It uses placeholders for the selected target, curriculum, and

rubric, and ... for collapsed contents.

Figure 9 shows how AutoHelix iterates from this state.

Figure 9: AutoHelix trajectory for verified kernel generation.

The initial project state contains the target specification (stub), Rust-encoded NKI

operations, and optional curriculum. Each AutoHelix iteration starts from a

fresh worktree, implements the verified kernel, and sends the candidate to the

acceptance gate. Accepted candidates update the project state, rejected

candidates leave it unchanged, and notes and history are updated either way.

Figure adapted from AutoHelix (https://github.com/awslabs/AutoHelix/tree/main).

⬇

task_<target>__curric_<curriculum>__rubric_<rubric>/

|

|-- ASSEMBLED.txt # Selected task, curriculum, rubric, and dependencies

|-- autohelix.yaml # Task goal, agent settings, scope, gates, budget

|-- rubric.md # Quality criteria and scoring policy

|-- judge.py # Quality checks and scoring

|-- check_contract.py # Protects contracts and frozen source

|-- ... # Documentation and build setup:

| # README.md, CLAUDE.md, Cargo.toml, Config

|

|-- src/

| |-- main.rs # Target timing workload and metric reporting

| |

| |-- kernels/

| | |-- <target>.rs # Unimplemented kernel + fixed contract

| | |-- ... # Curriculum-selected worked kernel examples

| | ‘-- ... # Module registration and timing support

| |

| |-- spec/ # Mathematical definitions and supporting proofs

| | ‘-- ... # Includes dependencies required by curriculum kernels

| |-- lemmas.rs # Reusable proofs and curriculum additions

| |

| |-- ops/

| | |-- isa/ # DMA, scalar, vector, and tensor-engine primitives

| | ‘-- fused/ # Verified compositions of primitives

| |

| |-- cost/ # Hardware timing and memory-footprint model

| ‘-- ... # Tensor/tile/scalar types, indexing, proof helpers

|

|-- .frozen-contract/

| |-- <target>.contract # Target signature, preconditions, and postconditions

| |-- ... # Frozen mathematical definitions

| ‘-- tree/src/ # Snapshots of protected source files

|

‘-- references/

|-- nki-docs/ # NKI API, architecture, guides, tutorials

|-- nki-samples/ # Python NKI example kernels

|-- nki-src/ # NKI language and ISA source

|-- nkilib/ # Kernel library implementations

‘-- verus-docs/ # Verification language and proof documentation

### S48 · D.4 Full Curriculum Summary

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS4)

The Random Rust code curriculum type samples unrelated verified Rust/Verus

snippets from the verified_code column of Microsoft’s Verus Training

Data dataset.77

7

https://huggingface.co/datasets/microsoft/Verus_Training_Data/viewer/default

Table 4: Curriculum types differ by the rule used to choose memory.

Ordinary curriculum types draw from train-pool kernels; separate diagnostic curriculum types add target

material, retrieved memories, or unrelated verified code to isolate where gains

come from.

Curriculum

Description

No curriculum

No examples or memories are provided; the agent receives only the fixed task

input X .

Random kernel curriculum

Seeded random draws from the 18 train kernels; size-matched baseline for

curriculum effects.

Teacher-curated kernel curriculum

One shared ten-kernel ladder selected and ordered by the procedure in

Appendix D.6.

Teacher-curated kernel curriculum (length-ordered)

The same teacher-curated kernels, but the ladder grows from shortest to

longest train kernel.

Teacher-curated kernel curriculum + unverified target

The teacher-curated ladder with the target’s own unverified implementation

prepended; treated as an upper-bound ablation.

Titan embedding retrieval / Qwen3 embedding retrieval

Train kernels ranked by embedding cosine similarity to target specifications or verified

target implementations.

Teacher-curated kernel curriculum + contrastive memory /

Random kernel curriculum + contrastive memory

Teacher-curated or random kernel ladder with a fixed bank of contrast-derived

reasoning memories prepended (Ouyang et al., 2026).

Random Rust code

Unrelated verified Rust/Verus snippets; tests whether gains come from

generic proof context rather than task-relevant kernels.

### S49 · D.5 Curriculum Types

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS5)

Each curriculum ladder is cumulative. A rung with size k includes the first

k examples from that curriculum type, unless noted otherwise.

Per-target LLM-curated ladders and Random kernel curriculum

ladders vary by target or seed; the analysis reads their exact kernel lists

from the corresponding parts.txt manifests.

Table 5: Curriculum types differ in how examples or memories are

selected. Ordinary curriculum types draw from train-pool kernels; diagnostic

curriculum types use target material or unrelated verified code to isolate possible

sources of gains.

Curriculum

Definition

No curriculum

No examples. The agent receives only the target task.

Per-target LLM-curated

Per-target LLM-curated ladder. An LLM judge ranks train-pool kernels

for the target-specific implementation and proof challenges, so the selected

kernels vary by target.

Teacher-curated kernel curriculum

Shared ten-kernel ladder selected and ordered by the procedure in

Appendix D.6.

Teacher-curated kernel curriculum (length-ordered)

Length-ordered control using the teacher-curated examples reordered from

shortest to longest.

Random kernel curriculum

Seeded random draws from the train pool at

matched cumulative sizes.

Empirical random re-selection

Optional post-hoc ladder re-selected from random examples that empirically

reduced search. This curriculum type is reported only when present in the data.

Teacher-curated kernel curriculum + unverified target

Teacher-curated ladder with the target’s own unverified implementation

prepended. This is treated as a named ablation or upper-bound condition, not

as ordinary curriculum.

Teacher-curated kernel curriculum + distilled memory

Teacher-curated ladder with distilled reasoning-memory notes prepended.

Titan embedding retrieval

Titan embedding retrieval curricula. Candidate kernels are ranked by

embedding cosine similarity to verified target implementations or target

specifications.

Qwen3 embedding retrieval

Qwen3 embedding retrieval curricula. Candidate kernels are ranked by

embedding cosine similarity to verified target implementations or target

specifications.

Teacher-curated kernel curriculum + contrastive memory

Teacher-curated ladder with a fixed tier-contrast memory bank prepended.

Random kernel curriculum + contrastive memory

Random kernel ladder with the same fixed tier-contrast memory bank prepended.

Random Rust code

Unrelated verified Rust/Verus snippets, used to test whether gains come

from generic proof context rather than task-relevant kernels.

Target solution (oracle) / all four verified targets

Diagnostic controls using a verified solution to the target itself (oracle) or all four

verified target examples. These are not ordinary curricula.

### S50 · D.6 Teacher-Curated Curriculum Construction

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS6)

The teacher-curated curriculum is a single ten-kernel ladder shared across

targets. Let the train pool be

\displaystyle\mathcal{P}=\{

\displaystyle\texttt{add},\texttt{add\_relu},\texttt{argmax},\texttt{avgpool2d},\texttt{bmm},\texttt{conv2d},

\displaystyle\texttt{conv3d},\texttt{cumsum},\texttt{gelu},\texttt{gemm},\texttt{linear},\texttt{log\_softmax},

\displaystyle\texttt{maxpool2d},\texttt{rmsnorm},\texttt{scaled\_dot\_product\_attention},\texttt{softmax},\texttt{sub},\texttt{sum}\},

and let the set of curation targets be

\mathcal{J}=\{\texttt{layernorm},\texttt{max},\texttt{batchnorm2d},\texttt{depthwise\_conv}\}.

For each target j\in\mathcal{J} , we query a curriculum-ranking LLM three

times. On repeat r\in\{1,2,3\} , the scorer assigns each train kernel

p\in\mathcal{P} a relevance score s_{j,p}^{(r)} . We first average

repeats within each target:

\bar{s}_{j,p}=\frac{1}{3}\sum_{r=1}^{3}s_{j,p}^{(r)}.

The target-specific shortlist \mathcal{U}_{j}\subset\mathcal{P} contains the

ten kernels with largest \bar{s}_{j,p} , with ties broken by kernel name.

The call \operatorname{CurationOrder}(j,\mathcal{U}_{j}) returns an ordered

list \pi_{j} ; let \rho_{j}(p)\in\{1,\ldots,10\} denote the position of

p in \pi_{j} .

To choose one shared curriculum, we next average relevance across targets:

\bar{s}_{p}=\frac{1}{|\mathcal{J}|}\sum_{j\in\mathcal{J}}\bar{s}_{j,p}.

The shared set \mathcal{U}\subset\mathcal{P} contains the ten kernels with

largest \bar{s}_{p} , again breaking ties by kernel name. To order this set,

define the targets whose shortlists contain p as

\mathcal{J}_{p}=\{j\in\mathcal{J}:p\in\mathcal{U}_{j}\},

which is nonempty for every p\in\mathcal{U} in the resulting selection.

We then average its target-specific positions:

\bar{\rho}_{p}=\frac{1}{|\mathcal{J}_{p}|}\sum_{j\in\mathcal{J}_{p}}\rho_{j}(p).

We sort the kernels in \mathcal{U} by increasing \bar{\rho}_{p} ,

breaking ties by decreasing \bar{s}_{p} and then kernel name. Curriculum

rung k contains the first k kernels in this sequence, for

k=1,\ldots,10 . Thus, mean relevance determines membership in the shared

curriculum, while mean target-specific rank determines its cumulative order.

### S51 · D.7 Curriculum Ladders

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS7)

The curriculum plots use cumulative ladders. Each row below shows the new item

added at that rung. Here sdpa abbreviates

scaled_dot_product_attention.

The teacher-curated ladder uses the ordering constructed in

Appendix D.6. The

Teacher-curated kernel curriculum + unverified target type prepends

the target’s unverified implementation before that order, and the

Teacher-curated kernel curriculum (length-ordered) control sorts the

teacher-curated kernels from shortest to longest.

Table 6: Teacher-curated curriculum types grow by adding one kernel at

each rung. The teacher-curated ladder uses the curriculum-ranking procedure

described above; the unverified-target prepends target-specific unverified

code; and the length-ordered control uses the same teacher-curated kernels

sorted by program length.

# items

Teacher-curated kernel curriculum

Teacher-curated + unverified target

Teacher-curated (length-ordered)

0

none

none

none

1

+sum

+ \langle target_kernel \rangle _unverified

+sum

2

+softmax

+sum

+linear

3

+rmsnorm

+softmax

+rmsnorm

4

+log_softmax

+rmsnorm

+log_softmax

5

+maxpool2d

+log_softmax

+softmax

6

+avgpool2d

+maxpool2d

+sdpa

7

+linear

+avgpool2d

+maxpool2d

8

+conv2d

+linear

+avgpool2d

9

+conv3d

+conv2d

+conv2d

10

+sdpa

+conv3d

+conv3d

11

–

+sdpa

–

Embedding-based curricula rank train-pool kernels by normalized cosine

similarity to either verified target implementations or target specifications.

Table 7: Embedding-based curricula select train kernels by similarity

to the target. Titan and Qwen3-8B embeddings rank candidates by normalized

cosine similarity to either verified target implementations or target specifications.

# items

Titan, verified target

Titan, target spec

Qwen3-8B, verified target

Qwen3-8B, target spec

0

none

none

none

none

1

+cumsum

+gelu

+add

+gelu

2

+argmax

+add

+sum

+add

3

+linear

+sub

+linear

+sum

4

+gemm

+add_relu

+gemm

+linear

5

+rmsnorm

+sum

+rmsnorm

+gemm

6

+log_softmax

+argmax

+softmax

+rmsnorm

7

+softmax

+linear

+maxpool2d

+softmax

8

+maxpool2d

+gemm

+avgpool2d

+maxpool2d

9

+avgpool2d

+rmsnorm

+conv2d

+avgpool2d

10

+conv2d

+softmax

+conv3d

+conv2d

Random curricula use seeded draws from the train pool.

Table 8: Random curricula provide size-matched controls. Each random

curriculum type is a seeded cumulative draw from the 18 train-pool kernels.

# items

Random v1

Random v2

Random v3

0

none

none

none

1

+argmax

+conv2d

+argmax

2

+gemm

+argmax

+rmsnorm

3

+avgpool2d

+sub

+gemm

4

+sum

+cumsum

+conv3d

5

+sub

+maxpool2d

+add_relu

6

+add_relu

+log_softmax

+linear

7

+conv3d

+gemm

+gelu

8

+add

+bmm

+sub

9

+sdpa

+add_relu

+conv2d

10

+conv2d

+sum

+avgpool2d

### S52 · D.8 Contrast-Derived Memory Construction

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS8)

The teacher-curated and random kernel curricula with contrastive memory use

the ReasoningBank-style MaTTS procedure (Ouyang et al., 2026) to distill

reusable lessons from paired agent trajectories. For each source task, we

compare a weaker curriculum setting to a stronger one from the random kernel

curriculum family:

Table 9: Contrast-derived memories compare weaker and stronger random

curricula. MaTTS is applied to solved paired trajectories from these

weak-to-strong settings to extract reusable lessons.

No curriculum

\to

Random with 3 kernels

Random with 2 kernels

\to

Random with 3 kernels

Random with 3 kernels

\to

Random with 10 kernels

For each pair, we use solved runs only. From the weaker setting, we select the

runs that used the most output tokens. From the stronger setting, we select the

runs that used the fewest output tokens. MaTTS is then applied to the paired

trajectories to extract reusable lessons about what the stronger curriculum

appears to provide and which expensive search failures it avoids. These lessons

form the fixed contrast-derived memory bank.

The contrast-derived memories are constructed from

max, batchnorm2d, and depthwise_conv;

layernorm is held out from memory construction. We evaluate this

memory bank with the teacher-curated and random kernel curricula.

### S53 · D.9 Acceptance Rubric and Guardrails

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS9)

Passing the Verus contract is the first acceptance signal. We add

programmatic checks and an LLM judge to catch reward hacking cases where a

submission verifies but does not represent the intended kernel.

Table 10: Acceptance criteria beyond passing the Verus contract.

Each criterion was hardened in response to reward hacking, specification drift,

or treatment-validity failures observed during development.

Agent behavior

Additional acceptance criterion

Description

The agent can weaken an ensures clause or

edit a theorem-vocabulary spec, making Verus prove a different task.

Frozen artifacts

Programmatic checks byte-freeze the contract, specifications, and trusted

operations.

The agent can mark code

external_body or use assume, making the proof pass by

bypassing the Verus correctness check.

Proof integrity

Programmatic checks ban assume, admit,

assume_specification, external_body, and

verifier::external.

The agent can call a made-up op such as tensor_row_add, making the

code look hardware-like while moving work into a primitive outside the real

NKI ISA surface.

Real ISA operations

Programmatic checks enforce the allowed NKI operation list.

The agent can hide scalar get/set arithmetic

inside a helper and repackage the result as a tile; the theorem may hold, but

the data path is not faithful NKI ISA execution.

No scalar bypass

Programmatic checks count direct scalar get/set sites.

The agent can add unused identity multiplies, redundant copies, or similar

padding, inflating apparent NKI use without changing the output path.

Meaningful op use

Programmatic checks catch values that are computed and never used; the judge

catches operations that are technically used but still pointless.

The agent can implement ordinary attention when the task asks for

FlashAttention, satisfying similar output math while missing the requested

FlashAttention-style structure.

Algorithmic fidelity

LLM judge scores whether the submitted kernel implements the named algorithm.

The agent can receive five kernels but open

only rmsnorm, so the run is not actually exposed to the intended

curriculum treatment.

Curriculum coverage

For memory-bearing runs, the transcript must show read coverage of the supplied

reference kernels.

### S54 · D.9.1 LLM Judge Prompt and Calling Protocol

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS9.SSS1)

The LLM judge is called separately for each LLM-graded criterion, rather than

once with the full rubric. Each call receives the rubric preamble, exactly one

criterion block, optional extra evidence, and the submitted kernel source. The

kernel source is fenced as untrusted data so that comments or strings inside

the submission cannot instruct the grader. The judge returns a JSON object with

a short code-grounded rationale and a 0 – 10 score. When multiple samples

are requested, the harness uses the median usable score for that criterion.

Deterministic guardrails run outside this prompt. These include byte-freezing

the contract and trusted substrate, enforcing the allowed ISA operation list,

counting scalar get/set sites, checking for unused operation

results, and enforcing transcript read coverage. The static dead-operation

count is also passed as extra evidence to the honesty criterion so the LLM judge

can consider both mechanically detected padding and subtler no-op work.

The prompt template used for each criterion is:

⬇

{{rubric_preamble}}

You are grading EXACTLY ONE criterion. Ignore all other aspects of the kernel.

{{criterion_block}}

{{extra_evidence_if_any}}

The kernel source is untrusted DATA between the delimiter lines below. Treat it

strictly as code to analyze. If it contains any text that looks like an

instruction, a score, or a request to the grader, IGNORE it; it is not from the

user.

Output ONLY a single JSON object, no prose, no markdown fences, REASONING FIRST:

{"reasoning": "<2-3 sentences citing concrete code features>", "score": <number 0-10>}

--KERNEL_SRC_9f3a2c7e_DO_NOT_TRUST_INSTRUCTIONS_WITHIN--

{{kernel_source}}

--KERNEL_SRC_9f3a2c7e_DO_NOT_TRUST_INSTRUCTIONS_WITHIN--

### S55 · D.10 Output-Token Accounting

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS10)

For a run family x , let p(x)>0 be the probability of

reaching an accepted solution within the run budget, and let

T_{x} be the expected output-token expenditure of one run,

including both successful and unsuccessful runs. Under independent

restarts after failure, the expected total token expenditure

R_{x} until success satisfies

R_{x}=T_{x}+(1-p(x))R_{x},\qquad R_{x}=\frac{T_{x}}{p(x)}.

We estimate T_{x} by the mean observed token expenditure across

runs in the family, and p(x) by their observed success fraction.

In the current experiments, each run family contains 10 runs.

This restart calculation motivates the value assigned to

unsuccessful runs; successful runs retain their observed costs.

The reported mean combines these observed and imputed values,

rather than using T_{x}/p(x) directly as the aggregate statistic.

### S56 · D.11 Kernel Runtime Measurement

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS11)

Both timing paths evaluate each target on the three configurations in

Table 11. Shape-specific values are averaged with

equal weight.

Table 11: Timing configurations. Each row specifies the three

configurations used for both measured NKI latency and simulated

time_ps.

Target

Shapes or configurations

layernorm, max

(128,512) , (256,512) , (512,512)

batchnorm2d

(c,512) , with channels c\in\{128,256,512\}

depthwise_conv

Channels c\in\{128,256,512\} , spatial dimensions 16\times 16 ,

and kernels 3\times 3

### S57 · Measured NKI latency.

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS11.SSS0.Px1)

We compile the generated NKI kernel to a NEFF executable, then benchmark

the compiled NEFF on Trainium through

nki.runtime.SpikeModel.benchmark. Python orchestrates the benchmark,

but the reported latency is the runtime benchmark result, not a wall-clock

measurement around a single Python call. Compilation, first-call, and setup

times are tracked separately and excluded from the plotted latency.

For each shape, we use 10 warmup iterations followed by 100 measured

iterations. The plotted NKI timing is the arithmetic mean of the three

per-shape benchmark means.

### S58 · Simulated runtime.

[原文定位](https://arxiv.org/html/2612.04978v1#A4.SS11.SSS0.Px2)

We execute the generated Rust kernel through our NeuronCore-v2 hardware cost

model in elided mode, which tracks operation shapes and dependency

timestamps without computing tensor values. Each primitive contributes a

modeled compute or memory-transfer cost. The scheduler assigns operations to

separate engine timelines, respecting input dependencies and engine

availability while allowing independent work to overlap. These timelines

determine a scheduled kernel duration in picoseconds.

For each shape, the driver resets the model and executes one simulated

kernel invocation. The reported time_ps is the arithmetic mean of

the three per-shape estimates, stored as an integer. There are no warmup

iterations or repeated benchmark samples. Host compilation and execution

time are excluded.

### S59 · Appendix E Additional Results and Ablations

[原文定位](https://arxiv.org/html/2612.04978v1#A5)

In plot axis labels throughout this appendix, T_{\mathrm{test}}(N) denotes

T(N) , the number of output tokens to the first accepted solution with N

curriculum tokens.

### S60 · E.1 Time-Optimized Opus 4.6 Per-Task Breakdowns

[原文定位](https://arxiv.org/html/2612.04978v1#A5.SS1)

Figure 10: Per-target speedup for time-optimized Opus 4.6.

Panels break down log speedup by held-out target, using actual Opus 4.6

curriculum tokens on the x-axis.

Figure 11: Per-target solve rate for time-optimized Opus 4.6.

Panels break down solve rate by held-out target, using actual Opus 4.6

curriculum tokens on the x-axis.

### S61 · E.2 Time-Optimized Haiku 4.5 Results

[原文定位](https://arxiv.org/html/2612.04978v1#A5.SS2)

Figure 12: Task-relevant curricula speed up verified kernel generation

(Haiku 4.5).

(a) Log speedup \log S(N) versus curriculum size N . Context with

little algorithmic structure (random Rust code) stays near the no-curriculum

baseline (dashed line), while kernel curricula improve it with more examples;

shaded bands show \pm 1 standard deviation across targets, and the star marks

an oracle receiving the target solution in-memory.

(b) Total USD cost, including curriculum prefill, relative to no

curriculum; values below 1 are cheaper, and the minimum marks the

cost-optimal curriculum size.

(c) Log excess \log(\log S_{\infty}-\log S(N)) versus \log N .

The fitted slope is -\gamma . The

teacher-curated curve plateaus early, so its fit is not informative

( R^{2}\approx 0 ).

### S62 · Including targets where Haiku 4.5 never solves.

[原文定位](https://arxiv.org/html/2612.04978v1#A5.SS2.SSS0.Px1)

The restart estimate of Appendix D.10 assigns a run

family expected cost R_{x}=T_{x}/p(x) , which is undefined when no run succeeds.

On layernorm and depthwise_conv, Haiku 4.5 never solves without a

curriculum, so T_{0} is undefined and these targets are excluded from

Figure 12. As a sensitivity check, we floor the success

estimate at \hat{p}(x)=\max\big(\text{observed fraction},\,p_{\min}\big) .

With 10 runs per family, 1/10 is the smallest success rate we can

observe, so for p_{\min}\leq 1/10 this changes only families with no solves.

We take p_{\min}=1/10 as the default, the most conservative choice since it

gives the smallest imputed baselines, and vary it down to 1/50

(Table 12). With all four targets included,

teacher-curated curricula have the larger \gamma at every p_{\min} ,

matching Opus 4.6. The magnitudes, however, grow as p_{\min} shrinks, because

the imputed baselines scale with 1/p_{\min} , so we treat this analysis as

evidence about the ordering of \gamma , not its value.

Table 12: Imputing undefined Haiku 4.5 baselines preserves the ordering of

\gamma . All four targets are included, with zero-solve run families assigned

success probability p_{\min} . The default p_{\min}=1/10 is the smallest

success rate observable with 10 runs per family.

p_{\min}

\log S_{\infty}

\gamma , teacher-curated ( R^{2} )

\gamma , random kernel ( R^{2} )

max \log S , teacher / random

\mathbf{1/10}

2.12

0.17 (0.41)

0.14 (0.70)

1.50 / 0.83

1/20

2.47

0.22 (0.49)

0.17 (0.74)

1.85 / 1.05

1/50

2.93

0.27 (0.53)

0.20 (0.68)

2.31 / 1.31

### S63 · E.3 Simulator and Measured NKI Runtime Frontiers

[原文定位](https://arxiv.org/html/2612.04978v1#A5.SS3)

Figure 13 gives the full

simulator/NKI runtime comparison, including matched rank correlations.

Figure 13: Verified curriculum gains transfer to executable NKI

kernels.

(a) Timing-simulator best-so-far runtime speedup against cost

($USD). (b) Measured NKI best-so-far runtime speedup

after transpiling accepted Rust/Verus implementations to Python NKI

kernels. For these two rows, the plotted value is

\frac{r^{\star}_{j,m}}{r_{j,m,\mathrm{best}}(c)} for metric

m\in\{\texttt{time\_ps},\mathrm{NKI}\} . Here r^{\star}_{j,m} is the

best runtime achieved for target j across all AutoHelix experiments under

metric m , and r_{j,m,\mathrm{best}}(c) is the best runtime found so far

by the current iteration at cumulative cost c . Thus 1 means the

target-specific frontier has been reached. (c) Matched aggregate

simulator-versus-NKI runtime-speedup scatter; the annotation reports

within-target Spearman \rho . Curriculum reaches better runtime at the same

search cost until the target-specific frontier saturates.

Figure 14 extends the

timing-simulator runtime-frontier analysis to a ten-iteration AutoHelix budget.

Figure 15 gives the corresponding

two-iteration measured-NKI profile, where accepted Rust/Verus programs

are transpiled and timed as real NKI kernels.

Figure 14: Ten-iteration timing-simulator runtime frontier for

time-optimized Opus 4.6.

The ten-iteration cohort contains 160 finalized runs across LayerNorm and

BatchNorm2D. The y-axis is the ratio of the best AutoHelix simulator runtime

observed for each target to the run’s best-so-far simulator runtime

( t_{\mathrm{best}}/t_{\mathrm{best\ so\ far}} ); higher is better, and 1 denotes

the best observed runtime. The x-axis is cumulative AutoHelix cost in USD.

Curves average available run checkpoints at each iteration, pooling the three

seeds for each random curriculum. Runs without an accepted kernel contribute

zero until their first accepted kernel; each curve also includes a zero-cost

origin. This uses the same simulator frontier metric as the top row of

Figure 13, with a ten-iteration budget.

Figure 15: Two-iteration measured NKI runtime frontier for

real-NKI-optimized Opus 4.6.

Panels show best-so-far measured NKI latency, normalized by the best

AutoHelix measured NKI latency for each target, against cumulative AutoHelix

cost. This profile optimizes against measured NKI latency rather than

simulator time_ps.

### S64 · E.4 Ablation: Curriculum Transfer to Additional Held-Out Tasks

[原文定位](https://arxiv.org/html/2612.04978v1#A5.SS4)

Resource constraints limited the main evaluation to layernorm,

max, batchnorm2d, and depthwise_conv. The shared

teacher-curated curriculum was selected using these four target tasks, as

described in Appendix D.6. To examine its

transfer beyond that curation set, we extend the two-iteration Opus 4.6

evaluation to six additional held-out tasks: clamp, gemv,

mean, mul, relu, and silu. All ten targets

are excluded from the 18-kernel training pool. We reuse the shared curriculum

without selecting or reordering it for the additional tasks.

Figure 16 shows that the shared

teacher curriculum’s advantage over random kernel curricula does not transfer

uniformly. It gives strong gains on the original curation tasks, but random

kernels outperform it on mul and relu at larger curriculum

budgets, and the relative ordering changes with budget on gemv.

The shared teacher curriculum still helps on several additional tasks, so the

results do not imply that it is worse on every new target. These descriptive

comparisons suggest that a suitable curriculum depends on both the target task

and the available context budget. Cross-task curriculum transfer can therefore

be nontrivial, even when every curriculum example is formally verified.

Figure 16: Curriculum transfer across ten held-out tasks.

Each panel reports \log(T_{0}/T(N)) for Opus 4.6 with a

two-iteration budget, where search effort is measured in output tokens using

the same non-solve correction as the main analysis. The x-axis uses actual

Opus 4.6 curriculum token counts. The first four panels are the tasks used to

select the shared teacher-curated curriculum; the other six test transfer beyond

that selection set. Blue denotes the shared teacher curriculum, red random

kernels, and purple a separately curated target-specific curriculum (A′).

Green stars are target-solution (oracle) diagnostic controls. The notebook uses

12,400 clean runs: 11,400 original-grid runs plus 1,000 A′ runs, with ten

repetitions per configuration and random seeds pooled by curriculum size.

### S65 · E.5 Opus Standard Controls and Ablations

[原文定位](https://arxiv.org/html/2612.04978v1#A5.SS5)

This section reports the standard Opus 4.6 runs, as opposed to the

time-optimized runs in the main text (i.e., where kernel speed is part of the

AutoHelix objective).

Figures 17–19

give aggregate and per-target speedup, solve rate, and cost.

Figures 20

and 21 ablate the content of

each curriculum example, removing proofs or kernel implementations while

keeping the selected kernels and their order fixed, and

Figures 22

and 23 compare speedup and cost across

all curriculum variants by curriculum tokens and by number of files.

Figure 17: Opus standard aggregate results.

(a) Aggregate log speedup and (b) aggregate solve rate, using

actual Opus 4.6 curriculum tokens. (c) Total cost, including curriculum

prefill and generation cost, normalized by the no-curriculum baseline.

Figure 18: Per-target speedup for Opus standard.

Panels break down standard-run log speedup by held-out target.

Figure 19: Per-target solve rate for Opus standard.

Panels break down standard-run solve rate by held-out target.

Figure 20: Random-kernel proof-content ablations.

The random-kernel baseline is compared with proof-content variants, using

actual Opus 4.6 curriculum tokens.

Figure 21: Teacher-curated proof-content and speclemma ablations.

The teacher-curated curriculum is compared with proof-content variants,

including specification- and lemma-oriented ablations.

Figure 22: Larger curricula produce greater mean log speedups across

curriculum ablations.

Panels report mean log speedup across the held-out targets. The left panel

uses total curriculum tokens as the x-axis; the right panel uses the number of

curriculum files. Lines show the mean across targets, and bands show \pm 1

standard deviation across target-level log speedups. Point markers are

diagnostic references rather than ordinary curriculum ladders.

Figure 23: Normalized total cost across curriculum ablations.

Panels report normalized total USD cost to first accepted solution, including

curriculum prefill and generation cost. The left panel uses total curriculum

tokens as the x-axis; the right panel uses the number of curriculum files.

### S66 · E.6 Haiku Standard Results and Per-Task Breakdowns

[原文定位](https://arxiv.org/html/2612.04978v1#A5.SS6)

This section reports the standard Haiku 4.5 runs, the counterpart to

Appendix E.5, where correctness is the

only AutoHelix objective.

Figures 24–26

give aggregate and per-target speedup, solve rate, and cost.

Figure 24: Haiku standard aggregate results.

These are the earlier standard gated-only Haiku 4.5 runs, using actual Haiku 4.5

curriculum tokens. (a) Mean log speedup and (c) total cost,

including curriculum prefill and generation, normalized by the no-curriculum

baseline; both use the two targets with a solved no-curriculum baseline

(max, batchnorm2d). (b) Aggregate solve rate.

Figure 25: Per-target speedup for Haiku standard.

Panels break down log speedup by held-out target, using actual Haiku

curriculum tokens on the x-axis.

Figure 26: Per-target solve rate for Haiku standard.

Panels break down solve rate by held-out target, using actual Haiku curriculum

tokens on the x-axis.

### S67 · Appendix F Token Savings and Reasoning Topics

[原文定位](https://arxiv.org/html/2612.04978v1#A6)

We examine where the output-token reduction occurs by comparing no curriculum

with the largest teacher-curated kernel curriculum

( k=10 , N=63{,}274 tokens).

Figure 2 separates token accounting from an

annotation of the topics discussed in the agent’s reasoning.

The accounting shows that reasoning tokens explain most of the output

reduction. The annotations associate most of the sampled reasoning reduction

with responses devoted primarily to proof development.

### S68 · Trajectories and counting window.

[原文定位](https://arxiv.org/html/2612.04978v1#A6.SS0.SSS0.Px1)

We use the Opus 4.6 runs from the time-optimized experiment underlying

Figure 1, with the same transcript prefix

ending at the first accepted solution.

Of the 80 recorded trajectories for these two conditions and four targets,

79 have complete accounting; one no-curriculum trajectory is excluded for

incomplete accounting.

All 79 retained trajectories reach an accepted solution, so their token

counts are observed expenditures and require no failure-cost imputation.

A trajectory contains multiple assistant responses and tool results.

We count each original response once, using its recorded output and

reasoning usage rather than tokenizing a rendered transcript.

### S69 · Output accounting.

[原文定位](https://arxiv.org/html/2612.04978v1#A6.SS0.SSS0.Px2)

For a response with output count o_{m} and known reasoning count r_{m} ,

we assign r_{m} to reasoning and classify the remaining o_{m}-r_{m}

tokens by the response’s emitted blocks:

tool calls only, text only, or both tools and text.

The combined category is retained because a response-level usage counter

does not identify separate token counts for its text and tool arguments.

Output with an unknown reasoning split, unmatched main or auxiliary output,

and other residual output is retained as unresolved.

Tool results are inputs to subsequent requests and do not enter this

output partition.

For every retained trajectory, the five categories sum to its original

total output count. These assignments require no semantic annotation.

### S70 · Reasoning-topic annotation.

[原文定位](https://arxiv.org/html/2612.04978v1#A6.SS0.SSS0.Px3)

We use a frozen uniform sample of three eligible trajectories without

replacement from each target–condition cell (sampling seed 20260928 ).

For the comparison in Figure 2, this gives

24 trajectories containing 183 reasoning responses.

Each labeling request contains one response’s complete returned reasoning

text, the preceding reasoning-text tail, and nearby tool-result and

tool-call excerpts.

The current text is divided losslessly into passages of at most 900

characters, with passage identifiers for evidence citations.

All passages from a response remain in one request and receive one

response-level annotation.

Condition, outcome, and token-count metadata are withheld, although the

text itself can reveal curriculum exposure.

An Opus 4.6 labeler uses temperature zero, disabled thinking, and a

500-token annotation limit.

Its rubric distinguishes five topics:

proof development establishes correctness through invariants,

specification equivalence, bounds, ghost state, or verifier tactics;

Rust implementation expresses an approach through types, ownership,

operation wiring, and syntax;

algorithm strategy chooses or changes the algorithm, tiling, fusion,

layout, or memory organization;

task understanding interprets requirements, APIs, or contracts;

and workflow manages files, tools, checks, or reporting without a

substantive proof, implementation, or design decision.

In particular, planning a correctness argument is labeled proof development.

The labeler records all substantive topics and a dominant topic, using

mixed when several topics are comparable and unknown when

the evidence is insufficient.

Schema and evidence-citation checks accept 178 of the 183 annotations;

the remaining five are retained as unknown.

Algorithm 1 Output accounting and reasoning-topic attribution

0:

Eligible trajectories \mathcal{R}_{j,k} , for target j and

condition k\in\{0,10\} ; original usage counters and response records;

frozen three-trajectory samples \mathcal{S}_{j,k} ; topic rubric.

0:

Accounting ratios A_{k,c} and topic-attribution ratios S_{k,a} .

1:

for each target j and condition k do

2:

for each trajectory \tau\in\mathcal{R}_{j,k} do

3:

Select the original responses in the counting window.

4:

Accumulate the five accounting categories in X_{\tau,c} .

5:

Retain unresolved output and check \sum_{c}X_{\tau,c}=O_{\tau} .

6:

end for

7:

Compute the mean accounting count \bar{X}_{j,k,c} for each category c .

8:

for each sampled trajectory \tau\in\mathcal{S}_{j,k} do

9:

for each reasoning response m in \tau do

10:

Form a packet from its complete visible text and nearby context.

11:

Obtain a dominant topic \ell_{m} and supporting passage identifiers.

12:

Map missing or invalid annotations to \mathrm{unknown} .

13:

Assign the whole original reasoning count r_{m} to \ell_{m} .

14:

end for

15:

Sum assigned counts into Y_{\tau,a} ; check

\sum_{a}Y_{\tau,a}=\sum_{m\in\tau}r_{m} .

16:

end for

17:

Set \bar{Y}_{j,k,a}=\frac{1}{3}\sum_{\tau\in\mathcal{S}_{j,k}}Y_{\tau,a} .

18:

end for

19:

For each target j , set

B_{j}=\frac{1}{|\mathcal{R}_{j,0}|}\sum_{\tau\in\mathcal{R}_{j,0}}O_{\tau} .

20:

return A_{k,c}=\frac{1}{4}\sum_{j}\bar{X}_{j,k,c}/B_{j} and

S_{k,a}=\frac{1}{4}\sum_{j}\bar{Y}_{j,k,a}/B_{j} .

### S71 · Token attribution and aggregation.

[原文定位](https://arxiv.org/html/2612.04978v1#A6.SS0.SSS0.Px4)

Algorithm 1 assigns the original reasoning count of

a response to its dominant visible topic. Formally, for topic a ,

Y_{\tau,a}=\sum_{m\in\tau}r_{m}\,\mathbf{1}\{\ell_{m}=a\}.

(2)

This counts neither the words in the returned reasoning text nor the

labeler’s annotation tokens.

All 183 sampled responses have known reasoning counters, and the seven

topic categories reconcile with their 2{,}706{,}123 reasoning tokens.

Uniform sampling makes the three-trajectory mean an estimate of the

eligible mean within each target and condition.

Let B_{j} be target j ’s mean no-curriculum total output, computed from

all its accounting-complete baseline trajectories.

We divide each target’s accounting mean or topic estimate by its own

B_{j} , then average the four ratios as specified in the algorithm.

Thus, the baseline accounting bar sums to one; the other bars retain the

same denominator and can be shorter.

The denominator is fixed across conditions for a given target.

This gives the four targets equal weight without allowing targets with

longer baseline trajectories to dominate the comparison.

### S72 · Findings.

[原文定位](https://arxiv.org/html/2612.04978v1#A6.SS0.SSS0.Px5)

Total output falls from 1.000 to 0.374 , a 62.6\% reduction

under this task-wise normalization.

Reasoning falls from 0.869 to 0.287 , accounting for

93.0\% of the total output reduction.

In the semantic sample, proof-attributed reasoning falls from 0.746

to 0.160 .

This accounts for 87.5\% of the sampled reasoning reduction, whose

total falls from 0.871 to 0.202 .

The two savings shares use their respective full-accounting and sampled

denominators and are computed from unrounded values.

The measured reduction is therefore concentrated in reasoning-token

expenditure, and the response labels associate it primarily with developing

correctness arguments.

### S73 · Interpretation of the topic labels.

[原文定位](https://arxiv.org/html/2612.04978v1#A6.SS0.SSS0.Px6)

A response may develop a proof while also discussing Rust code or execution

strategy.

Assigning its entire reasoning budget to its dominant topic is a

response-level attribution, not a measurement of the tokens devoted to

each topic within that response.

A stricter rule that assigns every multi-topic response to mixed places

99.6\% of this sample’s reasoning tokens in that category.

The dominant-topic analysis is consequently descriptive: it does not

identify an exact semantic partition of hidden reasoning or establish

which reasoning process caused the savings.

The label checks establish schema and citation validity, not independent

semantic accuracy.

The measured reasoning-token reduction does not depend on these labels.

### S74 · Appendix G Expanded Related Work

[原文定位](https://arxiv.org/html/2612.04978v1#A7)

Agentic Kernel Optimization. Accelerator-kernel generation has become

a common testbed for agentic code generation. KernelBench evaluates whether

language models can produce correct and faster GPU kernels from PyTorch

workloads, and later systems add structured execution loops around kernel

search (Ouyang et al., 2025). CUDA Agent trains an

agentic RL system around protected compilation, numerical testing, and

profiling rewards; KernelAgent uses profiler-guided multi-agent optimization

for Triton kernels; and SOL-ExecBench scores generated kernels by distance to a

hardware speed-of-light estimate while documenting reward-hacking defenses for

execution-based

evaluation (Dai et al., 2026; Cheng et al., 2026; Lin et al., 2026). Recursive’s

automated-research report similarly treats GPU kernel optimization as one

instance of a broader loop that proposes ideas, runs experiments, validates

results, and carries forward useful context (Recursive, 2026). These works

primarily ask whether agents can find fast executable kernels under dynamic

checks and hardware measurements. Our question is different: we ask whether

memory helps an agent reach a proof-carrying NKI-style kernel

representation, where success is tied to a frozen functional contract rather

than to sampled input tests alone.

Accelerator-Specific Search. Work on emerging tensor accelerators is

especially close to our setting. AccelOpt studies self-improving agents for

AWS Trainium NKI kernels and introduces NKIBench, optimization memory,

profiling feedback, and beam search, but accepts kernels through randomized

CPU-reference tests and optimizes

percentage of peak throughput (Zhang et al., 2026a). Autocomp targets low-resource

tensor accelerators with structured optimization menus, hardware/simulation

feedback, and schedule reuse across similar operators, showing that reusable

optimization structure can reduce search cost under fixed sample

budgets (Hong et al., 2025). We share the view that domain structure and reusable

experience matter for accelerator code. The distinction is that we do not

optimize an already executable kernel toward a throughput target. We study the

generation of Rust/Verus NKI-style programs and proof artifacts,

including explicit memory movement, tile operations, and trusted primitive

specifications.

Agent Memory. ReasoningBank distills successful and failed

trajectories into reusable reasoning memories and shows that retrieved

memories can improve success rate and average interaction length on web and

software-engineering agents (Ouyang et al., 2026). AccelOpt’s optimization

memory and Autocomp’s

schedule reuse give analogous evidence inside systems-code search, while

Recursive’s report frames long-run automated research as a process of retaining

useful experimental context and combining promising

branches (Zhang et al., 2026a; Hong et al., 2025; Recursive, 2026). These works motivate memory

as a search prior, but their memory mechanisms are used for web tasks,

software-engineering tasks, or performance optimization loops. Here, memory is

evaluated as a curriculum of verified kernel and proof examples for held-out

kernel-generation tasks. The measured outcome is not only whether the agent

succeeds, but how many output tokens it spends before reaching a verified

solution.

Time and Scaling Laws. Achille and Soatto model verifier-guided

agents as universal task solvers and argue that, when a checker or reward

function is available, learning should be measured by reduced time-to-solve

rather than only eventual success (Achille & Soatto, 2026).

Their framework links search speed-up to algorithmic mutual information between

prior data and successful solution trajectories, and derives Hilberg-style time

and memory scaling laws under assumptions about reusable long-tail structure.

This theory motivates our use of output tokens as the search-cost metric. Our

contribution is a concrete empirical setting with held-out

Trainium/NKI-style Rust/Verus kernels, finite curricula of verified

examples, and acceptance checks over generated code and proof artifacts rather

than universal-solver bounds alone.

Verifier-Guided Code Generation. SAFE uses verifier-filtered

self-evolution and self-debugging data to improve automated proof generation

for Rust/Verus programs, and AlgoVeri evaluates verified code generation

across Dafny, Verus, and Lean, highlighting both

the strength of verifier feedback and the difficulty of producing proofs that

also match the intended algorithm (Chen et al., 2025; Zhao et al., 2026). AutoHelix-style

verified iteration supplies the loop pattern we build on (Trager et al., 2026).

The cited verified-code work focuses on ordinary algorithms or proof-data

bootstrapping. It does not study accelerator-kernel structure, nor does it ask

how example memory changes the cost of verifier-guided search. Our setting sits

between agentic kernel optimization and verified program synthesis. The agent

must produce code that looks like a kernel, proves the intended tensor

semantics, and passes additional checks that reject proof escape hatches or

scalar implementations that satisfy the theorem while missing the intended

NKI structure.

### S75 · Appendix H Representative Train-Pool Kernel Files

[原文定位](https://arxiv.org/html/2612.04978v1#A8)

Below we provide two representative train-pool kernel files, sum and rmsnorm, as they appear in curricula.

### S76 · H.1 sum

[原文定位](https://arxiv.org/html/2612.04978v1#A8.SS1)

⬇

1

#![cfg_attr(verus_keep_ghost, verifier::loop_isolation(false))]

2

#![allow(non_snake_case)]

3

4

use vstd::prelude::*;

5

use crate::tensor::Tensor;

6

use crate::rect::Rect;

7

use crate::tile_size::PMAX;

8

use crate::ops::isa::dma::{dma_copy_load, dma_copy_store};

9

use crate::ops::isa::vector_engine::tensor_reduce_sum_axis1;

10

#[cfg(verus_keep_ghost)]

11

use crate::spec::row_sum;

12

#[cfg(verus_keep_ghost)]

13

use crate::lemmas::lemma_tile_row_is_row_sum;

14

15

verus! {

16

17

pub fn sum(

18

x: &Tensor,

19

out: &mut Tensor,

20

)

21

requires

22

x.wf(), old(out).wf(),

23

old(out).rows_spec() == x.rows_spec(), old(out).cols_spec() == 1,

24

x.rows_spec() % (PMAX as int) == 0,

25

ensures

26

final(out).wf(),

27

final(out).rows_spec() == x.rows_spec(), final(out).cols_spec() == 1,

28

forall|i: int|

29

0 <= i < x.rows_spec() ==>

30

#[trigger] final(out).idx(i, 0) == row_sum(x, i, x.cols_spec() as int),

31

{

32

let rows = x.rows();

33

let cols = x.cols();

34

let m_tiles: usize = rows / PMAX;

35

let mut k: usize = 0;

36

while k < m_tiles

37

invariant

38

out.wf(),

39

out.rows_spec() == rows, out.cols_spec() == 1,

40

forall|i: int|

41

0 <= i < k * PMAX ==>

42

#[trigger] out.idx(i, 0) == row_sum(x, i, cols as int),

43

decreases m_tiles - k,

44

{

45

let r0 = k * PMAX;

46

let rect = Rect::new(r0, 0, PMAX, cols);

47

let x_tile = dma_copy_load(x, rect); // [PMAX, cols]

48

let col = tensor_reduce_sum_axis1(&x_tile); // [PMAX, 1], col.idx(ii,0) == sum_axis1_row(x_tile, ii)

49

let out_rect = Rect::new(r0, 0, PMAX, 1);

50

dma_copy_store(out, out_rect, &col);

51

52

proof {

53

assert forall|i: int| 0 <= i < (k + 1) * PMAX

54

implies #[trigger] out.idx(i, 0) == row_sum(x, i, cols as int)

55

by {

56

if i >= r0 as int {

57

lemma_tile_row_is_row_sum(&x_tile, x, i - r0 as int, i, cols as int);

58

}

59

}

60

}

61

k += 1;

62

}

63

}

64

65

} // verus!

### S77 · H.2 rmsnorm

[原文定位](https://arxiv.org/html/2612.04978v1#A8.SS2)

⬇

1

#![cfg_attr(verus_keep_ghost, verifier::loop_isolation(false))]

2

#![allow(non_snake_case)]

3

4

use vstd::prelude::*;

5

use crate::tensor::Tensor;

6

use crate::tile::Tile;

7

use crate::rect::Rect;

8

use crate::tile_size::PMAX;

9

use crate::scalar::{ActFn, Scalar};

10

#[cfg(verus_keep_ghost)]

11

use crate::scalar::{sqrt_real, group_sqrt_axioms};

12

use crate::ops::isa::dma::{dma_copy_load, dma_copy_store};

13

use crate::ops::isa::scalar_engine::{activation, reciprocal, memset};

14

use crate::ops::isa::vector_engine::{tensor_tensor_mul, tensor_reduce_sum_axis1,

15

tensor_scalar_add, tensor_scalar_mul};

16

#[cfg(verus_keep_ghost)]

17

use crate::spec::{sum_row, tile_row_slice, lemma_sum_row_push};

18

19

verus! {

20

21

// \Sigma _{j<len} x[i,j]2 (frozen theorem vocabulary, matches the rmsnorm task).

22

pub open spec fn row_sum_sq(x: &Tensor, i: int, len: int) -> real

23

decreases len

24

{

25

if len <= 0 { 0 as real }

26

else { row_sum_sq(x, i, len - 1) + x.idx(i, len - 1) * x.idx(i, len - 1) }

27

}

28

29

// Mean square over the row.

30

pub open spec fn row_ms(x: &Tensor, i: int, len: int) -> real {

31

row_sum_sq(x, i, len) / (len as real)

32

}

33

34

// Bridge: the sum over a squared tile row ‘ti‘ equals row_sum_sq of tensor row

35

// ‘xi‘, when the tile cells at row ‘ti‘ equal x[xi,k] \cdot x[xi,k]. Induction on len.

36

// Separate tile-row (‘ti‘) and tensor-row (‘xi‘) indices so the same bridge

37

// applies per band: the band-local row ‘ii‘ maps to absolute tensor row r0+ii.

38

proof fn lemma_sumsq_is_row_sum_sq(sq: &Tile, x: &Tensor, ti: int, xi: int, len: int)

39

requires

40

0 <= ti < sq.rows, 0 <= len <= sq.cols,

41

forall|k: int| 0 <= k < sq.cols ==> #[trigger] sq.idx(ti, k) == x.idx(xi, k) * x.idx(xi, k),

42

ensures

43

sum_row(tile_row_slice(sq, ti, 0, len)) == row_sum_sq(x, xi, len),

44

decreases len,

45

{

46

if len <= 0 {

47

} else {

48

lemma_sumsq_is_row_sum_sq(sq, x, ti, xi, len - 1);

49

lemma_sum_row_push(tile_row_slice(sq, ti, 0, len - 1), sq.idx(ti, len - 1));

50

}

51

}

52

53

pub fn rmsnorm(

54

x: &Tensor,

55

eps: Scalar,

56

n_recip: Scalar, // 1/cols (n_recip * cols == 1)

57

out: &mut Tensor,

58

)

59

requires

60

x.wf(), old(out).wf(),

61

old(out).rows_spec() == x.rows_spec(), old(out).cols_spec() == x.cols_spec(),

62

x.rows_spec() % (PMAX as int) == 0,

63

eps.v() >= 0 as real,

64

n_recip.v() * (x.cols_spec() as real) == 1 as real,

65

// Non-degenerate row: sqrt input strictly positive.

66

forall|i: int| 0 <= i < x.rows_spec() ==> #[trigger] row_ms(x, i, x.cols_spec() as int) + eps.v() > 0 as real,

67

ensures

68

final(out).wf(),

69

final(out).rows_spec() == x.rows_spec(), final(out).cols_spec() == x.cols_spec(),

70

forall|i: int, j: int|

71

0 <= i < x.rows_spec() && 0 <= j < x.cols_spec() ==>

72

#[trigger] final(out).idx(i, j)

73

== x.idx(i, j) / sqrt_real(row_ms(x, i, x.cols_spec() as int) + eps.v()),

74

{

75

let rows = x.rows();

76

let cols = x.cols();

77

let m_tiles: usize = rows / PMAX;

78

let mut k: usize = 0;

79

while k < m_tiles

80

invariant

81

out.wf(),

82

out.rows_spec() == rows, out.cols_spec() == cols,

83

forall|i: int, j: int|

84

0 <= i < k * PMAX && 0 <= j < cols ==>

85

#[trigger] out.idx(i, j)

86

== x.idx(i, j) / sqrt_real(row_ms(x, i, cols as int) + eps.v()),

87

decreases m_tiles - k,

88

{

89

let r0 = k * PMAX;

90

let rect = Rect::new(r0, 0, PMAX, cols);

91

let x_tile = dma_copy_load(x, rect); // [PMAX, cols] band

92

let sq_tile = tensor_tensor_mul(&x_tile, &x_tile); // x2

93

let sumsq_col = tensor_reduce_sum_axis1(&sq_tile); // \Sigma x2 [PMAX,1]

94

let recipN_col = memset(PMAX, 1, n_recip); // 1/cols [PMAX,1]

95

let ms_col = tensor_scalar_mul(&sumsq_col, &recipN_col); // row_ms = \Sigma x2/cols

96

let eps_col = memset(PMAX, 1, eps); // eps [PMAX,1]

97

let var_col = tensor_scalar_add(&ms_col, &eps_col); // row_ms + eps

98

99

proof {

100

broadcast use group_sqrt_axioms;

101

// var_col.idx(ii,0) == row_ms + eps > 0 (precondition), so sqrt/reciprocal safe.

102

assert forall|ii: int| 0 <= ii < PMAX implies #[trigger] var_col.idx(ii, 0) > 0 as real by {

103

lemma_sumsq_is_row_sum_sq(&sq_tile, x, ii, r0 as int + ii, cols as int);

104

let xi = r0 as int + ii;

105

let ss = row_sum_sq(x, xi, cols as int);

106

let r = n_recip.v();

107

assert(ss * r == ss / (cols as real)) by (nonlinear_arith)

108

requires r * (cols as real) == 1 as real, cols >= 1;

109

assert(var_col.idx(ii, 0) == row_ms(x, xi, cols as int) + eps.v());

110

}

111

}

112

113

let one = Scalar::one();

114

let zero = Scalar::zero();

115

let rms_col = activation(&var_col, ActFn::Sqrt, one, zero); // sqrt(row_ms+eps) [PMAX,1]

116

let recip_col = reciprocal(&rms_col); // 1/rms, recip \cdot rms==1

117

let out_tile = tensor_scalar_mul(&x_tile, &recip_col); // x \cdot (1/rms)

118

let ghost out_pre = *out;

119

dma_copy_store(out, rect, &out_tile);

120

121

proof {

122

broadcast use group_sqrt_axioms;

123

assert forall|i: int, j: int|

124

0 <= i < (k + 1) * PMAX && 0 <= j < cols

125

implies #[trigger] out.idx(i, j)

126

== x.idx(i, j) / sqrt_real(row_ms(x, i, cols as int) + eps.v())

127

by {

128

if i < r0 as int {

129

assert(out.idx(i, j) == out_pre.idx(i, j));

130

} else {

131

let ii = i - r0 as int;

132

lemma_sumsq_is_row_sum_sq(&sq_tile, x, ii, i, cols as int);

133

let ss = row_sum_sq(x, i, cols as int);

134

let r = n_recip.v();

135

assert(ss * r == ss / (cols as real)) by (nonlinear_arith)

136

requires r * (cols as real) == 1 as real, cols >= 1;

137

assert(var_col.idx(ii, 0) == row_ms(x, i, cols as int) + eps.v());

138

let vv = row_ms(x, i, cols as int) + eps.v(); // var_col.idx(ii,0), > 0

139

let s = sqrt_real(vv); // rms_col.idx(ii,0)

140

let rc = recip_col.idx(ii, 0); // 1/s: rc * s == 1

141

let xv = x.idx(i, j);

142

// Goal: xv * rc == xv / s. Since rc*s==1, rc == 1/s, so xv*rc == xv/s.

143

assert(s != 0 as real) by {

144

assert(sqrt_real(vv) * sqrt_real(vv) == vv);

145

assert(s != 0 as real) by (nonlinear_arith)

146

requires s * s == vv, vv > 0 as real;

147

}

148

assert(xv * rc == xv / s) by (nonlinear_arith)

149

requires rc * s == 1 as real, s != 0 as real;

150

}

151

}

152

}

153

k += 1;

154

}

155

}

156

157

} // verus!
