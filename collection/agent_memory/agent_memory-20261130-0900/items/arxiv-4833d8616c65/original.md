---
schema_version: 1
kind: original_snapshot
title: Adaptive Memory Index Evolution for Agents
source_id: paper-af802955-526f-4cff-82e9-742916d0111d
source: arXiv
authors:
- Hu, Yuntong
- Su, Tongli
- Sun, Yuanfu
- Ma, Shuo
- Tan, Qiaoyu
- Zhao, Liang
published_at: '2026-10-26'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2610.34977v1
captured_at: '2026-11-30T09:44:14.100662+00:00'
content_sha256: 245c868101bd987f3e1545700f99e609a484fcb364060b12c56d95e6825d53ca
coverage: full_text
research_coverage: full_text
---

# Adaptive Memory Index Evolution for Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2610.34977v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2610.34977v1)；响应 SHA-256：`aeeae73e7a479466f70b6854eabdd0ed848a5fa80616b3f8eb1cee14bc66c223`；抓取时间：2026-11-30T09:43:17.370025+00:00。
- [text/html](https://arxiv.org/html/2610.34977v1)；响应 SHA-256：`05fe37b67f94ea9560d910186266fdad12a9f62c9ac23b4c976007a1ba43ba0e`；抓取时间：2026-11-30T09:43:38.444454+00:00。

## 抽取正文

### S1 · Adaptive Memory Index Evolution for Agents

[原文定位](https://arxiv.org/html/2610.34977v1)

Yuntong Hu

Affiliation: Emory University

Email: yuntong.hu@emory.edu

Tongli Su

Affiliation: Emory University

Email: liang.zhao@emory.edu

Yuanfu Sun

Affiliation: New York University

Shuo Ma

Affiliation: Meituan

Qiaoyu Tan

Affiliation: New York University

Liang Zhao

Affiliation: Emory University

### S2 · Abstract

[原文定位](https://arxiv.org/html/2610.34977v1#abstract1)

Long-horizon agents continually accumulate experience, yet retaining a memory

does not guarantee access when it is needed. Existing systems can adapt both

memory content and access; we isolate persistent access updates as a separately

controlled adaptation layer. We formulate this target as Memory Index

Evolution and instantiate it with Adaptive Memory Index Evolution

(AMIE), a lightweight plug-in layer that evolves per-memory access state from

deployment retrievals without modifying stored content or retraining the host

memory system. AMIE distils a semantic teacher’s keep/suppress judgments into

a retrieval-conditioned policy and accumulates its selective actions into

bounded state that reweights subsequent host retrievals. Surprisingly, even

a zero-call policy that simply accumulates retrieval frequency can match or

outperform semantic policies in several settings, revealing retrieval traffic

itself as a strong signal for access adaptation, while learned selectivity

improves robustness when frequently retrieved memories remain useful. Across

five retrieval-based hosts and three benchmarks, trained AMIE improves

downstream F1 or accuracy in all 15 comparisons, by 0.70–3.37 percentage

points (up to 25% relative), and improves retrieval in all 10 comparisons.

Controlled analyses show that persistent competitor suppression can expose previously unseen evidence, while suppressing repeatedly useful memories creates the complementary failure mode. Together, these results establish persistent memory access as a practical

adaptation layer, distinct from the content it serves, in retrieval-based agent memory systems.

Code

Figure 1: Persistent index adaptation improves both memory access and downstream utility across heterogeneous memory systems.

We evaluate three complementary memory settings: LoCoMo for long-horizon conversation, GroupMem for cross-channel group memory, and MemBench for personal memory.

Trained AMIE improves all downstream host–benchmark comparisons and all comparisons with retrieval measurements. (a,b) Absolute LoCoMo F1 and GroupMem accuracy, with relative gains over each matched host shown at the vertices. (c) Relative retrieval gains on LoCoMo and MemBench. (d) All ten pairs measured at both levels improve in both retrieval and downstream utility, showing that the benefits of index evolution extend beyond retrieval metrics to the tasks memory ultimately serves.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2610.34977v1#S1)

Long-horizon agents accumulate observations, decisions, and successful

procedures that they must recover when a later task needs them

(Yao et al., 2023; Shinn et al., 2023; Packer et al., 2023; Maharana et al., 2024; Wang et al., 2024).

Retaining this experience is only part of the problem: stored information

can remain intact while becoming difficult to retrieve. Consider an agent

that retains the episode that solved a software failure, the kind of

recurring task that realistic agent benchmarks now probe

(Jimenez et al., 2024; Zhou et al., 2024; Merrill et al., 2026). As similar stack

traces and configuration notes accumulate, they may rank above that episode

when the failure returns. The useful experience has not been deleted or

rewritten; access to it has changed.

Memory systems address long-term use through extraction, consolidation,

tiers, graphs, and learned memory operations

(Zhong et al., 2024; Chhikara et al., 2025; Xu et al., 2025; Zhang et al., 2025; Yan et al., 2026b; Huo et al., 2026).

Existing systems may adapt both memory content and access, including

recall-dependent strength, access recency, and persistent graph utilities

(Zhong et al., 2024; Park et al., 2023; Feng et al., 2026).

We instead isolate persistent index updates as a separately controlled layer

over the host retrieval interface. This separation asks a specific question:

Memory Index Evolution makes persistent access state an explicit

adaptation target, distinct from stored content. Two agents with identical

stores can encounter different query streams and benefit from different

access states. A finite retrieval context makes selection consequential

(Liu et al., 2024), but the adaptation target is the state carried

between queries, rather than

a new context budget or a replacement query-time ranker.

Adaptive Memory Index Evolution (AMIE) instantiates this layer with

a trained index policy that learns which retrieved memories should accumulate

suppression. We distil a semantic teacher’s judgments into a compact action

model, then carry its decisions forward through bounded per-memory state.

The current answer context is sealed before an update is committed; only

later host retrievals use the new state. We also find that replacing learned

selection with unconditional counting can approach frozen-policy performance

on LoCoMo BM25 and MemoryOS, showing how much access improvement retrieval

traffic alone can supply in those settings. Selective actions address the complementary risk of

penalising memories that remain useful.

Across five retrieval-based hosts and three benchmarks, trained AMIE improves

the reported utility scores; the ten pairs with retrieval measurements also

show retrieval gains

(Figure 1).

Matched host comparisons assess utility; controlled replays isolate the

benefits and risks of suppressing recurrent competitors. State interventions,

deployment swaps, and granularity analyses test the persistent access layer

(Section 4).

Our contributions are:

•

Memory Index Evolution. We isolate persistent access state as an

adaptation target complementary to stored content, with value assessed on

subsequent queries (Section 2).

•

Adaptive Memory Index Evolution. We train a retrieval-conditioned

index policy by balanced mask distillation and couple its selective actions

to bounded, persistent score updates within native host interfaces

(Section 3).

•

Empirical regularities. Controlled analyses reveal how retrieval history, persistent suppression, and policy selectivity govern access adaptation, and identify the structural conditions under which it can expose unseen evidence without suppressing useful memories (Section 4).

### S4 · Retrieval-based Agent Memory.

[原文定位](https://arxiv.org/html/2610.34977v1#S2.SS0.SSS0.Px1)

Let \mathcal{C}_{t}=\{m_{1},\ldots,m_{N_{t}}\} denote the experience retained

by an agent at time t . Given a query q , memory is useful only through

the downstream task it supports. We therefore define the ideal memory

support as

\mathcal{S}^{*}(q)\in\operatorname*{arg\,max}_{\mathcal{S}\subseteq\mathcal{C}_{t}}\mathcal{U}\!\left(q,\mathcal{A}(\cdot\mid q,\mathcal{S})\right),

(1)

where \mathcal{A} is the downstream agent or generator and

\mathcal{U} is task utility. The maximisation permits the full store as a

special case; more exposed content need not improve utility. Retained content

defines the available evidence, while the index determines what the host

surfaces for the agent.

### S5 · Content and Index Evolution.

[原文定位](https://arxiv.org/html/2610.34977v1#S2.SS0.SSS0.Px2)

We therefore distinguish the retained content \mathcal{C}_{t} from the

memory index \mathcal{I}_{t} , the state governing how that content

is surfaced:

\mathcal{M}_{t}=(\mathcal{C}_{t},\mathcal{I}_{t}),\qquad\mathcal{S}_{t}=\mathcal{R}(q_{t};\mathcal{C}_{t},\mathcal{I}_{t})\subseteq\mathcal{C}_{t}.

(2)

Here \mathcal{R} denotes the host retrieval procedure; our formulation

does not assume a particular implementation. The same memory objective

can then be improved along two complementary axes,

\displaystyle\underbrace{\mathcal{C}_{t+1}=G(\mathcal{C}_{t},\mathcal{O}_{t})}_{\text{content evolution}},\qquad\underbrace{\mathcal{I}_{t+1}=F(\mathcal{I}_{t},\mathcal{O}_{t})}_{\text{index evolution}},

(3)

where \mathcal{O}_{t} is information available from the runtime

interaction. G learns what to retain; F learns how

retained experience should remain reachable. We isolate the latter as a

separate update process learned from retrieval observations. Holding content

fixed defines the controlled intervention here; it does not preclude combining

index and content evolution.

### S6 · Memory Index Evolution.

[原文定位](https://arxiv.org/html/2610.34977v1#S2.SS0.SSS0.Px3)

Index evolution seeks an update rule F that improves the same

downstream objective as Equation 1 over a lifelong

query stream:

F^{\star}=\operatorname*{arg\,max}_{F}\mathbb{E}\!\left[\sum_{t=1}^{T}\mathcal{U}\!\left(q_{t},\,\mathcal{A}\!\left(\cdot\mid q_{t},\,\mathcal{R}(q_{t};\mathcal{C}_{t},\mathcal{I}_{t})\right)\right)\right],\qquad\mathcal{I}_{t+1}=F(\mathcal{I}_{t},\mathcal{O}_{t}).

(4)

Because an update to \mathcal{I}_{t} affects subsequent queries, its value

must be assessed prospectively rather than on the interaction that produced

it.

Index evolution poses three design challenges:

•

C1: What signal reveals access interference?

Interference depends on the queries a deployment actually issues and

cannot be determined from memory content alone.

•

C2: Which updates generalize forward?

A persistent index update must benefit unseen queries rather than merely

reinforce the interaction that produced it.

•

C3: How can the index evolve in a running system?

Index adaptation must operate online through the host’s retrieval interface.

### S7 · 3 Adaptive Memory Index Evolution

[原文定位](https://arxiv.org/html/2610.34977v1#S3)

AMIE addresses the three challenges through coupled decisions about

what to update, how the update persists, and where it

acts. A retrieval-conditioned index policy identifies suppression

actions from deployment queries and retrieved memories, supplying the

interaction-grounded signal required by C1

(Section 3.1). Bounded persistent access

dynamics carry these actions across queries, addressing the prospective

update required by C2

(Section 3.2). In-the-flow index evolution

applies this state within the host’s scored candidate interface, addressing

C3 without rewriting stored content

(Section 3.3).

This design factors the update in Equation 4 into

a retrieval-conditioned policy and a persistent state transition:

F_{\theta}(\mathcal{I}_{t},\mathcal{O}_{t})=\mathsf{T}\big(\mathcal{I}_{t},\pi_{\theta}(\mathcal{O}_{t})\big).

(5)

Here \pi_{\theta} selects per-memory actions and \mathsf{T} converts them

into future-access state. Since future utility is unavailable when an action

is taken, teacher-mask distillation supplies a surrogate for fitting

\pi_{\theta} ; subsequent-query utility evaluates the resulting state against

the prospective objective. Figure 2 shows this separation

between offline policy learning and online index evolution.

Figure 2: AMIE applies persistent access state to subsequent retrievals.

Native candidates supply both the answer context, ranked with pre-update

state, and the policy’s feedback. Dashed arrows show state access and the

commit constraint: updates occur after context sealing and affect later queries.

### S8 · Predict selective updates from native retrieval feedback.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS1.SSS0.Px1)

The local decision is whether a surfaced memory deserves a persistent

penalty, which depends on its relation to the query. The policy therefore observes q_{t} and

the host’s ordered native feedback list \mathcal{B}_{t} . This list is distinct

from the answer context \mathcal{S}_{t} , which AMIE re-ranks using existing

state. The observation \mathcal{O}_{t} contains the query and feedback memories’

text; future queries and reference answers are excluded. The action space is

\mathbf{a}_{t}=\pi_{\theta}(\mathcal{O}_{t}),\qquad a_{i,t}\in\{0,1\},\qquad a_{i,t}=0\ \text{for }m_{i}\notin\mathcal{B}_{t}.

(6)

An action of one increments a memory’s suppression state; zero preserves

its current state. A keep action avoids additional suppression; it does not

remove an accumulated penalty or prevent changes in relative rank.

### S9 · A language model predicts the action mask in one forward pass.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS1.SSS0.Px2)

The policy jointly encodes the query and ordered feedback memories to

predict a suppression probability p_{\theta,i}(\mathcal{O}_{t}) for each

surfaced entry. Its binary decisions map back to stable memory IDs, so a

query-conditioned judgment becomes an update to a persistent object.

The complete mask is emitted in one pass, without per-entry textual

judgments; the backbone, prediction head, and fitting configuration are in

Appendix A.5.

### S10 · Teacher masks supply a surrogate for selective state updates.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS1.SSS0.Px3)

A teacher labels feedback memories as keep or suppress,

favouring keep when uncertain about future usefulness

(Figure A.2). On an offline collection \mathcal{D}

of observations and teacher masks, we fit the student with

class-balanced binary cross-entropy:

\mathcal{L}(\theta)=\mathbb{E}_{(\mathcal{O}_{t},\mathbf{y}_{t})\sim\mathcal{D}}\left[\frac{1}{|\mathcal{B}_{t}|}\sum_{i:m_{i}\in\mathcal{B}_{t}}w_{y_{i,t}}\,\ell_{\mathrm{BCE}}\big(p_{\theta,i}(\mathcal{O}_{t}),y_{i,t}\big)\right],

(7)

where y=1 denotes suppress, y=0 denotes keep, and w_{y} balances

the two classes. At deployment,

\theta is fixed: adaptation occurs in the persistent index state.

Fitting details and benchmark exposure are in Appendix A.5;

Appendix A.7 defines the later-query evaluation criterion.

### S11 · The action interface separates selectivity from persistence.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS1.SSS0.Px4)

The frozen selector prompts the same backbone with the mask instruction,

without task-specific fitting. The count selector sets a_{i,t}=1 for every

native feedback entry, using repeated exposure as a proxy for interference

with no model calls. These alternatives share the trained policy’s state

transition and host wrapper, isolating what learned selectivity adds

(Section 4.4).

### S12 · Accumulate selected actions into bounded access state.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS2.SSS0.Px1)

We instantiate the persistent access state with bounded multiplicative

suppression. To realise the cross-query effect in

Equation 4, AMIE accumulates actions by memory

identity: an observation changes a retained access variable that subsequent

queries can reuse. Its access state is

\mathcal{I}_{t}=\mathbf{u}_{t}=(u_{1,t},\ldots,u_{N,t}),\qquad u_{i,t}\in[0,1].

(8)

The underlying counters evolve as

n_{i,t}=\sum_{\tau<t}a_{i,\tau},\qquad n_{i,t+1}=n_{i,t}+a_{i,t},\qquad n_{i,1}=0.

(9)

Counts are converted to bounded suppression state,

u_{i,t}=g(n_{i,t})=\frac{n_{i,t}}{n_{i,t}+\kappa},\qquad\kappa>0,

(10)

where \kappa sets the number of selected events needed for half-saturation.

Repeated decisions strengthen the penalty, while saturation bounds it.

The state summarises accumulated actions, not a probability of irrelevance.

It persists when a memory leaves the feedback list, allowing past competition

to influence its next retrieval without re-observing the original query.

### S13 · Relative access can improve without observing the target.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS2.SSS0.Px2)

After a host-specific monotone affinity mapping and positive query-wise

scaling to \hat{\sigma}(q,i)\in[0,1] , AMIE uses

s_{t}(q,i)=\hat{\sigma}(q,i)\big(1-\lambda_{p}u_{i,t}\big),\qquad\lambda_{p}\in[0,1].

(11)

The strength \lambda_{p} bounds the score reduction. An unchanged memory can

rise in rank when its competitors are suppressed, even if the policy has

never observed that memory. Proposition 1 formalises this

conditional rank property in Appendix H.

Selectivity matters because suppressing useful evidence can instead impair

its later access (Appendix A.9).

### S14 · A shared wrapper makes access state independently controllable.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS3.SSS0.Px1)

AMIE attaches to stable memory IDs and the host’s scored candidate interface,

separating the evolving access layer from content construction and candidate

generation:

\mathcal{H}:q\mapsto[(m_{i},\sigma_{\mathcal{H}}(q,m_{i}))]_{i\in C_{\mathcal{H}}(q)},

(12)

and ranks the host-supplied candidate pool using the pre-update state:

\displaystyle\mathcal{W}_{\mathbf{u}_{t}}(\mathcal{H})(q)

\displaystyle=\operatorname{Top}_{k,\prec}\!\left[(m_{i},\hat{\sigma}_{\mathcal{H}}(q,i)(1-\lambda_{p}u_{i,t}))\right]_{i\in C_{\mathcal{H}}(q)},

(13)

\displaystyle\mathcal{W}_{\mathbf{u}_{t}}(\mathcal{H})(q)\big|_{\lambda_{p}=0}

\displaystyle=\operatorname{Select}_{k,\prec}(\mathcal{H}(q)).

Both operators return ordered memory IDs at depth k , with the host’s tie

order \prec . Setting \lambda_{p}=0 recovers the host’s selection from the

same pool, enabling matched comparisons of the access layer. Monotone score

adaptation preserves the host order before state is applied; host-specific

attachment points are specified in Appendix A.4.

### S15 · Post-sealing updates enforce the prospective adaptation target.

[原文定位](https://arxiv.org/html/2610.34977v1#S3.SS3.SSS0.Px2)

For query t , the wrapper reads \mathbf{u}_{t} and seals the answer context

\mathcal{S}_{t} before committing the mask derived from native feedback

\mathcal{B}_{t} . Only later queries use \mathbf{u}_{t+1} , so an action’s

effect is carried forward rather than credited to the answer that elicited

it. Native feedback also separates the update signal from AMIE’s own

re-ranked context. Candidate-pool depth, feedback depth, and answer depth

therefore control reach, observation, and context respectively; only in-pool

memories can enter the answer context, and acquiring an expanded pool can

incur additional retrieval work. This interface makes the policy and state

replaceable while keeping the host’s stored content and answerer fixed.

### S16 · Benchmarks.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS1.SSS0.Px1)

LoCoMo tests long-horizon conversational memory, GroupMem tests group memory

across channels, and MemBench tests personal memory

(Maharana et al., 2024; Yang et al., 2026b; Tan et al., 2025).

We report F1 on LoCoMo and accuracy otherwise; retrieval units and evidence

mappings are defined in Appendix A.2, and dataset scopes in

Table A.1.

### S17 · Memory Hosts.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS1.SSS0.Px2)

We evaluate BM25 and released Mem0, MemoryOS, A-MEM, and Memory-R2 systems,

covering lexical, dense, tiered, and linked retrieval interfaces.

Table A.2 specifies native interfaces and AMIE attachment points. All hosts share the same generator backbone: Qwen3-32B.

### S18 · Index-Evolution Policies.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS1.SSS0.Px3)

Trained, frozen, and count share the persistent state and host wrapper,

differing in which feedback entries receive updates.

Trained and frozen use the same backbone; the former learns teacher masks and

the latter follows the mask prompt, while count requires no model calls.

Policies were fitted or selected on LoCoMo and fixed before GroupMem and

MemBench evaluation (Appendix A.5).

### S19 · Implementation and Evaluation Protocol.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS1.SSS0.Px4)

On/off comparisons are configured to share content, candidate pools, query

order, context policy, the frozen answerer, and grading; each

AMIE update follows context sealing.

Pool, feedback, and output depths separately determine reach, update signal,

and answer context (Appendix A.4).

Main tables report host-level scores; controlled replays isolate state

effects, and paired intervals apply only to aligned per-question records

(Appendix B, Appendix C).

### S20 · 4.2 Does Index Evolution Improve Memory Access and Downstream Utility?

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS2)

Table 1: Retrieval scores with and without AMIE (%, higher is better).

Subscripts subtract the displayed baseline; green/red intensity encodes

positive/negative magnitude, not significance.

Host-specific retrieval units are defined in Appendix A.2.

+AMIE

Benchmark

Host

Host only

Trained

Frozen

Count

LoCoMo

(Maharana et al., 2024)

BM25 (Robertson and Zaragoza, 2009)

51.94

53.02_{+1.08}

53.21_{+1.27}

53.41_{+1.47}

Mem0 (Chhikara et al., 2025)

42.17

44.42_{+2.25}

44.28_{+2.11}

45.03_{+2.86}

MemoryOS (Kang et al., 2025)

45.29

45.47_{+0.18}

46.20_{+0.91}

45.90_{+0.61}

A-MEM (Xu et al., 2025)

63.27

65.14_{+1.87}

64.73_{+1.46}

66.02_{+2.75}

Memory-R2 (Yan et al., 2026a)

65.92

67.78_{+1.86}

66.57_{+0.65}

65.03_{-0.89}

MemBench

(Tan et al., 2025)

BM25 (Robertson and Zaragoza, 2009)

83.94

85.62_{+1.68}

84.71_{+0.77}

81.82_{-2.12}

Mem0 (Chhikara et al., 2025)

77.41

79.26_{+1.85}

78.53_{+1.12}

79.17_{+1.76}

MemoryOS (Kang et al., 2025)

73.33

75.18_{+1.85}

74.62_{+1.29}

74.01_{+0.68}

A-MEM (Xu et al., 2025)

85.83

87.21_{+1.38}

86.74_{+0.91}

86.86_{+1.03}

Memory-R2 (Yan et al., 2026a)

79.36

81.07_{+1.71}

80.42_{+1.06}

80.13_{+0.77}

Table 2: Downstream utility with and without AMIE (%, higher is better).

F1 is used for LoCoMo and accuracy for GroupMem and MemBench.

Subscripts and green/red shading encode signed percentage-point differences

from the displayed baselines, not significance; dashes mark inapplicable arms.

+AMIE

Benchmark

Host

Host only

Trained

Frozen

Count

LoCoMo (F1)

(Maharana et al., 2024)

No memory

0.00

-

-

-

BM25 (Robertson and Zaragoza, 2009)

17.73

19.04_{+1.31}

18.40_{+0.67}

18.27_{+0.54}

Mem0 (Chhikara et al., 2025)

9.98

12.44_{+2.46}

12.69_{+2.71}

12.85_{+2.87}

MemoryOS (Kang et al., 2025)

20.27

20.97_{+0.70}

20.83_{+0.56}

20.77_{+0.50}

A-MEM (Xu et al., 2025)

16.54

17.43_{+0.89}

17.17_{+0.63}

16.92_{+0.38}

Memory-R2 (Yan et al., 2026a)

23.73

24.96_{+1.23}

24.26_{+0.53}

24.51_{+0.78}

GroupMem (Acc.)

(Yang et al., 2026b)

No memory

18.39

-

-

-

BM25 (Robertson and Zaragoza, 2009)

32.08

33.72_{+1.64}

32.48_{+0.40}

31.01_{-1.07}

Mem0 (Chhikara et al., 2025)

20.79

22.14_{+1.35}

21.64_{+0.85}

20.31_{-0.48}

MemoryOS (Kang et al., 2025)

35.72

38.27_{+2.55}

37.18_{+1.46}

34.66_{-1.06}

A-MEM (Xu et al., 2025)

23.27

25.91_{+2.64}

24.36_{+1.09}

23.84_{+0.57}

Memory-R2 (Yan et al., 2026a)

33.23

34.81_{+1.58}

34.17_{+0.94}

33.62_{+0.39}

MemBench (Acc.)

(Tan et al., 2025)

No memory

48.38

-

-

-

BM25 (Robertson and Zaragoza, 2009)

78.93

80.66_{+1.73}

80.27_{+1.34}

78.29_{-0.64}

Mem0 (Chhikara et al., 2025)

79.17

82.54_{+3.37}

81.83_{+2.66}

81.26_{+2.09}

MemoryOS (Kang et al., 2025)

74.17

75.63_{+1.46}

74.84_{+0.67}

73.91_{-0.26}

A-MEM (Xu et al., 2025)

81.67

82.62_{+0.95}

81.36_{-0.31}

81.48_{-0.19}

Memory-R2 (Yan et al., 2026a)

79.36

81.74_{+2.38}

80.92_{+1.56}

79.83_{+0.47}

### S21 · Index evolution improves downstream utility across heterogeneous hosts.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS2.SSS0.Px1)

Trained AMIE improves all 15{} benchmark–host utility

comparisons, spanning the three memory settings and five retrieval systems

(Table 2, Figure 1).

Aligned LoCoMo Mem0 and MemoryOS records also yield positive paired intervals;

the other host comparisons are point estimates

(Appendix B).

### S22 · Access gains extend to the tasks that memory serves.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS2.SSS0.Px2)

All 10{} pairs with retrieval measurements improve both

retrieval and downstream utility under trained AMIE

(Table 1, Table 2).

The agreement concerns aggregate metrics, not question-level mediation.

### S23 · The depth diagnostic locates larger access gains near the list head.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS2.SSS0.Px3)

The BM25 count replay shows larger recall improvements at shallow retrieval

depths and a smaller estimate when much more of the candidate pool is returned

(Table C.2).

Improved ranking quality corroborates this redistribution within the same

pool; depth-specific intervals and the MemoryOS comparison are in

Appendix C. The sweep measures retrieval, not downstream utility.

### S24 · Observed competitors can expose evidence the policy has never seen.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS3.SSS0.Px1)

Counting improves recall for unexposed gold evidence in the LoCoMo BM25

replay, while label-informed competitor injection independently demonstrates

the relative-access mechanism in Proposition 1

(Figure C.2, Figure D.1a).

The target need not be observed or promoted: previously observed competitors

can be demoted around it, whereas exposure of the target itself introduces

suppression risk (Appendix D.1, Appendix D.3).

### S25 · The gain resides in persistent, item-specific access state.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS3.SSS0.Px2)

Permuting penalties or reversing their direction removes the BM25 count

advantage at matched mean score movement

(Figure 3c).

A state frozen after even a small fraction of past queries improves future

retrieval (Table D.2), and category-matched state

outperforms swapped state over the same store

(Figure D.1b,c).

Reset controls, the non-monotone history-length curve, and the less decisive

interleaved swap qualify these findings in Appendix C,

Appendix D.2, and Appendix D.6.

### S26 · Suppression reallocates access within the host’s candidate pool.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS3.SSS0.Px3)

The gains arise by moving existing candidates into the returned context:

the largest count gains occur where missing evidence remains reachable

inside the pool (Figure 3b).

Candidate coverage therefore bounds this mechanism, and an admitted memory

can displace useful evidence; label-assisted headroom and oracle interventions

quantify these opportunities and trade-offs

(Appendix D.4, Appendix D.5).

Figure 3: Competition and state interventions in the BM25 replay.

Panels compare (a) added-store content, (b) competition and reachable headroom,

and (c) oracle and direction controls.

Recall-point differences cover 1{,}527 questions, with conversation-cluster

95\% intervals where records exist; baselines and controls are defined in

Appendix C and Appendix F.1.

### S27 · Retrieval traffic alone supplies a strong adaptation signal.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS4.SSS0.Px1)

Count approaches frozen-policy F1 on LoCoMo BM25 and MemoryOS without model

calls (Table 2).

In the BM25 observation ablation, suppression rate tracks substantial

variation in retrieval gain ( r=0.79 ), while differences between observation

regimes are smaller than within-regime seed variation

(Table E.1, Appendix E).

The gain retained by a rate-matched random mask further supports accumulation

as a shared mechanism before semantic selection

(Figure C.1a).

### S28 · Selectivity helps preserve repeatedly useful memories.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS4.SSS0.Px2)

MemoryOS exposure strata show that semantic selection trades some

unseen-evidence gain for less damage at high evidence exposure

(Figure C.2); individual strata retain uncertainty

(Appendix D.3).

At host level, trained selection exceeds count by 3.61 points on GroupMem

MemoryOS, where count loses utility (Table 2).

This demonstrates the practical value of selection; GroupMem recurrence was

not measured, so the replay does not identify the cause of that host’s difference.

### S29 · Learned selection has lower recorded latency than prompted selection.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS4.SSS0.Px3)

The student emits one mask per observation, with a median recorded policy

time of about 87 ms in the Mem0 runs (Table G.1).

The frozen API policy takes longer in those logs, while count makes no model

calls; serving setups differ and timings exclude answer generation

(Appendix G).

### S30 · Interference, rather than store volume alone, creates room for adaptation.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS5.SSS0.Px1)

Adding near-domain, far-domain, or duplicated content at matched volumes

produces different host degradation and count-policy effects in the BM25

replay (Figure 3a).

Confusable additions sustain competition, while self-duplication couples

competitors to useful evidence; complete volume and seed sweeps are in

Appendix F.1.

### S31 · Repeated competition and reachable headroom concentrate access gains.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS5.SSS0.Px2)

The largest BM25 count gain occurs when recurring competitors coexist with

missing evidence still inside the candidate pool

(Figure 3b).

The label-assisted strata in Appendix D.4 distinguish

this opportunity from already-satisfied retrieval or out-of-pool evidence;

occupancy alone correlates differently with gain on BM25 and MemoryOS

(Appendix C). These are replay diagnostics, not an unlabelled

online selection rule.

### S32 · Coarse retrieval units can couple suppression to useful evidence.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS5.SSS0.Px3)

Re-indexing the same conversations into progressively coarser units lowers

evidence purity and reduces the count advantage toward zero

(Table D.7).

The session-level interval spans zero, identifying separability as a risk

factor rather than a universal requirement for fine-grained storage

(Appendix D.7).

### S33 · Retaining history and discounting stale actions are complementary.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS5.SSS0.Px4)

In the count replays, gradual decay improves recall over unlimited

accumulation at suitable half-lives on both hosts, while repeated resets

discard useful state (Figure C.1b,c).

These controls suggest preserving a useful history while limiting its

long-term suppression cost; decay is a diagnostic variant, not a component

of the main-table policies (Appendix C).

### S34 · Deployment diagnostics distinguish structural reach from empirical risk.

[原文定位](https://arxiv.org/html/2610.34977v1#S4.SS5.SSS0.Px5)

Future retrieval and candidate coverage delimit reach; recurrence,

granularity, and state lifetime are empirical risk factors

(Table F.1). The strength sweep similarly identifies

beneficial settings and damage from aggressive suppression

(Appendix E), supporting deployment diagnostics rather than

universal conditions (Appendix F).

### S35 · 5.1 Adaptive Agent Memory Systems

[原文定位](https://arxiv.org/html/2610.34977v1#S5.SS1)

Mem0, MemoryOS, and A-MEM extract, organise, and retrieve retained experience

(Chhikara et al., 2025; Kang et al., 2025; Xu et al., 2025); Memory-R1 and AtomMem learn memory

operations (Yan et al., 2026b; Huo et al., 2026). Graph-structured variants

organise memories as linked entities and temporal knowledge graphs

(Edge et al., 2024; Rasmussen et al., 2025; Gutiérrez et al., 2024), and multi-user settings

share memory under dynamic access control (Zhang et al., 2025; Rezazadeh et al., 2025).

Persistent access adaptation also predates AMIE: MemoryBank updates

recall-dependent strength, Generative Agents maintains access recency, and

ExpGraph learns persistent node utilities within an evolving graph

(Zhong et al., 2024; Park et al., 2023; Feng et al., 2026). Protecting

earlier behaviour under later adaptation is also the concern of continual

learning (Kirkpatrick et al., 2017); AMIE’s analogue protects repeatedly

useful memories rather than model weights. Surveys taxonomise this design

space (Zhoubian et al., 2026; Yang et al., 2026a; Guo et al., 2024).

AMIE isolates index updates for separately controlled plug-in evaluation. Appendix I

maps the update targets of the compared systems.

### S36 · 5.2 Adaptive Retrieval and Index Learning

[原文定位](https://arxiv.org/html/2610.34977v1#S5.SS2)

Retrieval-augmented generation couples a parametric reader with a

non-parametric index (Lewis et al., 2020; Borgeaud et al., 2022; Gao et al., 2023).

Dense retrieval, cross-encoder reranking, and adaptive or agentic retrieval

improve which information a query receives

(Karpukhin et al., 2020; Nogueira and Cho, 2019; Asai et al., 2024; Jiang et al., 2023; Li et al., 2026).

Diversity- and fusion-based rerankers reorder a fixed candidate pool without

carrying state across queries (Carbonell and Goldstein, 1998; Cormack et al., 2009), while

index structures and learned indexes accelerate access without changing which

items are relevant (Malkov and Yashunin, 2020; Jégou et al., 2011; Kraska et al., 2018).

AMIE carries per-memory state from one retrieval event to later

queries, through the host’s existing candidate interface. The distinction is

the independently controlled update and its prospective

effect on subsequent queries.

### S37 · 5.3 Learning from Retrieval Feedback

[原文定位](https://arxiv.org/html/2610.34977v1#S5.SS3)

A complementary line optimises memory behaviour from deployment feedback.

Memory-R1 and Memory-R2 train memory operations with reinforcement learning

over task outcomes (Yan et al., 2026b; Yan et al., 2026a); Mem- \alpha

learns memory construction via reinforcement learning (Wang et al., 2025);

indexed experience memory supports long-horizon agents through retrieval over

prior trajectories (Wang et al., 2026); and proactive or unified managers

learn when to write, retrieve, or consolidate

(Yu et al., 2026; Wu et al., 2026; LangChain, 2025). Benchmarks increasingly probe such

behaviour through incremental multi-turn interactions

(Hu et al., 2026). AMIE also learns from deployment feedback, but

at a different target: the index state over content that remains fixed, with

teacher judgments distilled into a policy whose actions persist across

subsequent retrievals.

### S38 · 6 Conclusion

[原文定位](https://arxiv.org/html/2610.34977v1#S6)

AMIE establishes the memory index as a persistent adaptation layer distinct

from stored content, distilling interference judgments into selective actions

whose effects persist across subsequent host retrievals. Across heterogeneous

memory hosts, AMIE consistently improves downstream utility, while controlled

interventions show that suppressing persistent competitors can expose evidence

the policy has never observed. Strikingly, a zero-call count policy is already

competitive with semantic policies in several settings, while learned

selectivity extends the benefit where unconditional suppression harms useful

memories. Together, these results establish how memories are accessed as a

practical adaptation axis alongside what an agent chooses to retain.

### S39 · References

[原文定位](https://arxiv.org/html/2610.34977v1#bib)

Asai et al. (2024)

A. Asai, Z. Wu, Y. Wang, A. Sil, and H. Hajishirzi

Self-RAG: learning to retrieve, generate, and critique through self-reflection.

In The Twelfth International Conference on Learning Representations,

External Links: Link

Cited by: §5.2.

Borgeaud et al. (2022)

S. Borgeaud, A. Mensch, J. Hoffmann, T. Cai, E. Rutherford, K. Millican, G. van den Driessche, J. Lespiau, B. Damoc, A. Clark, D. de Las Casas, A. Guy, J. Menick, R. Ring, T. Hennigan, S. Huang, L. Maggiore, C. Jones, A. Cassirer, A. Brock, M. Paganini, G. Irving, O. Vinyals, S. Osindero, K. Simonyan, J. W. Rae, E. Elsen, and L. Sifre

Improving language models by retrieving from trillions of tokens.

In Proceedings of the 39th International Conference on Machine Learning,

Proceedings of Machine Learning Research, Vol. 162, pp. 2206–2240.

External Links: Link

Cited by: §5.2.

Carbonell and Goldstein (1998)

J. G. Carbonell and J. Goldstein

The use of MMR, diversity-based reranking for reordering documents and producing summaries.

In Proceedings of the 21st Annual International ACM SIGIR Conference on Research and Development in Information Retrieval,

pp. 335–336.

External Links: Document,

Link

Cited by: §5.2.

Chhikara et al. (2025)

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav

Mem0: building production-ready ai agents with scalable long-term memory.

In ECAI 2025 – 28th European Conference on Artificial Intelligence,

Frontiers in Artificial Intelligence and Applications, Vol. 413, pp. 2993–3000.

External Links: Document,

Link

Cited by: 1st item,

§A.4,

Table I.1,

§1,

Table 1,

Table 1,

Table 2,

Table 2,

Table 2,

§5.1.

Cormack et al. (2009)

G. V. Cormack, C. L. A. Clarke, and S. Büttcher

Reciprocal rank fusion outperforms Condorcet and individual rank learning methods.

In Proceedings of the 32nd International ACM SIGIR Conference on Research and Development in Information Retrieval,

pp. 758–759.

External Links: Document,

Link

Cited by: §5.2.

Edge et al. (2024)

D. Edge, H. Trinh, N. Cheng, J. Bradley, A. Chao, A. Mody, S. Truitt, D. Metropolitansky, R. O. Ness, and J. Larson

From local to global: a graph rag approach to query-focused summarization.

arXiv preprint arXiv:2404.16130.

External Links: Link

Cited by: §5.1.

Feng et al. (2026)

T. Feng, C. Ye, T. Luo, J. Xu, X. Xu, H. Zhang, Z. Hua, Y. Xie, S. Yang, G. Liu, and J. You

ExpGraph: model-agnostic experience learning with graph-structured memory for LLM agents.

arXiv preprint arXiv:2605.30712.

Cited by: §1,

§5.1.

Gao et al. (2023)

Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai, J. Sun, M. Wang, and H. Wang

Retrieval-augmented generation for large language models: a survey.

arXiv preprint arXiv:2312.10997.

External Links: Link

Cited by: §5.2.

Guo et al. (2024)

T. Guo, X. Chen, Y. Wang, R. Chang, S. Pei, N. V. Chawla, O. Wiest, and X. Zhang

Large language model based multi-agents: a survey of progress and challenges.

In Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence,

pp. 8048–8057.

External Links: Document,

Link

Cited by: §5.1.

Gutiérrez et al. (2024)

B. J. Gutiérrez, Y. Shu, Y. Gu, M. Yasunaga, and Y. Su

HippoRAG: neurobiologically inspired long-term memory for large language models.

In Advances in Neural Information Processing Systems,

Cited by: §5.1.

Hu et al. (2026)

Y. Hu, Y. Wang, and J. McAuley

Evaluating memory in LLM agents via incremental multi-turn interactions.

In International Conference on Learning Representations,

External Links: Link

Cited by: §5.3.

Huo et al. (2026)

Y. Huo, Y. Lu, Z. Zhang, H. Chen, and Y. Lin

AtomMem: learnable dynamic agentic memory with atomic memory operation.

arXiv preprint arXiv:2601.08323.

External Links: Link

Cited by: §1,

§5.1.

Jégou et al. (2011)

H. Jégou, M. Douze, and C. Schmid

Product quantization for nearest neighbor search.

IEEE Transactions on Pattern Analysis and Machine Intelligence 33 (1), pp. 117–128.

External Links: Document

Cited by: §5.2.

Jiang et al. (2023)

Z. Jiang, F. F. Xu, L. Gao, Z. Sun, Q. Liu, J. Dwivedi-Yu, Y. Yang, J. Callan, and G. Neubig

Active retrieval augmented generation.

In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing,

pp. 7969–7992.

External Links: Document,

Link

Cited by: §5.2.

Jimenez et al. (2024)

C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, and K. R. Narasimhan

SWE-bench: can language models resolve real-world github issues?.

In ICLR,

Cited by: §1.

Kang et al. (2025)

J. Kang, M. Ji, Z. Zhao, and T. Bai

Memory os of ai agent.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,

pp. 25961–25970.

External Links: Document,

Link

Cited by: 2nd item,

§A.4,

Table I.1,

Table 1,

Table 1,

Table 2,

Table 2,

Table 2,

§5.1.

Karpukhin et al. (2020)

V. Karpukhin, B. Oguz, S. Min, P. Lewis, L. Wu, S. Edunov, D. Chen, and W. Yih

Dense passage retrieval for open-domain question answering.

In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP),

pp. 6769–6781.

External Links: Document,

Link

Cited by: §5.2.

Kirkpatrick et al. (2017)

J. Kirkpatrick, R. Pascanu, N. Rabinowitz, J. Veness, G. Desjardins, A. A. Rusu, K. Milan, J. Quan, T. Ramalho, A. Grabska-Barwinska, D. Hassabis, C. Clopath, D. Kumaran, and R. Hadsell

Overcoming catastrophic forgetting in neural networks.

Proceedings of the National Academy of Sciences 114 (13), pp. 3521–3526.

External Links: Document

Cited by: §5.1.

Kraska et al. (2018)

T. Kraska, A. Beutel, E. H. Chi, J. Dean, and N. Polyzotis

The case for learned index structures.

In Proceedings of the 2018 International Conference on Management of Data,

pp. 489–504.

External Links: Document,

Link

Cited by: §5.2.

LangChain (2025)

LangChain

LangMem: long-term memory for llm applications.

Note: Software library

Cited by: §5.3.

Lewis et al. (2020)

P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, and D. Kiela

Retrieval-augmented generation for knowledge-intensive nlp tasks.

In Advances in Neural Information Processing Systems,

Vol. 33, pp. 9459–9474.

Cited by: §5.2.

Li et al. (2026)

Z. Li, H. Zhang, C. Wei, P. Lu, P. Nie, Y. Lu, Y. Bai, S. Feng, H. Zhu, M. Zhong, Y. Zhang, J. Xie, Y. Choi, J. Zou, J. Han, W. Chen, J. Lin, D. Jiang, and Y. Zhang

Beyond semantic similarity: rethinking retrieval for agentic search via direct corpus interaction.

arXiv preprint arXiv:2605.05242.

External Links: Document

Cited by: §5.2.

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

Cited by: §A.1,

§1,

§4.1,

Table 1,

Table 2.

Malkov and Yashunin (2020)

Y. A. Malkov and D. A. Yashunin

Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs.

IEEE Transactions on Pattern Analysis and Machine Intelligence 42 (4), pp. 824–836.

External Links: Document

Cited by: §5.2.

Merrill et al. (2026)

M. A. Merrill, A. G. Shaw, N. Carlini, B. Li, H. Raj, et al.

Terminal-bench: benchmarking agents on hard, realistic tasks in command line interfaces.

External Links: 2601.11868,

Link

Cited by: §1.

Nogueira and Cho (2019)

R. Nogueira and K. Cho

Passage re-ranking with BERT.

arXiv preprint arXiv:1901.04085.

Cited by: §5.2.

Packer et al. (2023)

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez

MemGPT: towards LLMs as operating systems.

arXiv preprint arXiv:2310.08560.

Cited by: §1.

Park et al. (2023)

J. S. Park, J. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein

Generative agents: interactive simulacra of human behavior.

In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology,

pp. 1–22.

Note: Article 2

External Links: Document,

Link

Cited by: §1,

§5.1.

Rasmussen et al. (2025)

P. Rasmussen, P. Paliychuk, T. Beauvais, J. Ryan, and D. Chalef

Zep: a temporal knowledge graph architecture for agent memory.

arXiv preprint arXiv:2501.13956.

External Links: Link

Cited by: §5.1.

Rezazadeh et al. (2025)

A. Rezazadeh, Z. Li, A. Lou, Y. Zhao, W. Wei, and Y. Bao

Collaborative memory: multi-user memory sharing in LLM agents with dynamic access control.

arXiv preprint arXiv:2505.18279.

External Links: Link

Cited by: §5.1.

Robertson and Zaragoza (2009)

S. Robertson and H. Zaragoza

The probabilistic relevance framework: BM25 and beyond.

Foundations and Trends in Information Retrieval 4 (1–2), pp. 1–174.

External Links: Document,

Link

Cited by: Table 1,

Table 1,

Table 2,

Table 2,

Table 2.

Shinn et al. (2023)

N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao

Reflexion: language agents with verbal reinforcement learning.

In Advances in Neural Information Processing Systems,

Cited by: §1.

Tan et al. (2025)

H. Tan, Z. Zhang, C. Ma, X. Chen, Q. Dai, and Z. Dong

MemBench: towards more comprehensive evaluation on the memory of LLM-based agents.

In Findings of the Association for Computational Linguistics: ACL 2025,

pp. 19336–19352.

External Links: Document,

Link

Cited by: §A.1,

§4.1,

Table 1,

Table 2.

Wang et al. (2024)

G. Wang, Y. Xie, Y. Jiang, A. Mandlekar, C. Xiao, Y. Zhu, L. Fan, and A. Anandkumar

Voyager: an open-ended embodied agent with large language models.

Transactions on Machine Learning Research.

External Links: Link

Cited by: §1.

Wang et al. (2025)

Y. Wang, R. Takanobu, Z. Liang, Y. Mao, Y. Hu, J. McAuley, and X. Wu

Mem- \alpha : learning memory construction via reinforcement learning.

arXiv preprint arXiv:2509.25911.

External Links: Link

Cited by: §5.3.

Wang et al. (2026)

Z. Wang, H. Chen, J. Wang, and W. Wei

Memex(RL): scaling long-horizon LLM agents via indexed experience memory.

arXiv preprint arXiv:2603.04257.

External Links: Link

Cited by: §5.3.

Wu et al. (2026)

Y. Wu, L. Zhang, Y. Zhou, M. Wang, B. Peng, S. Li, X. Fan, and Z. Zhao

Remember when it matters: proactive memory agent for long-horizon agents.

arXiv preprint arXiv:2607.08716.

External Links: Link

Cited by: §5.3.

Xu et al. (2025)

W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang

A-MEM: agentic memory for LLM agents.

In Advances in Neural Information Processing Systems,

Vol. 38, pp. 20004–20031.

External Links: Document,

Link

Cited by: 3rd item,

§A.4,

Table I.1,

§1,

Table 1,

Table 1,

Table 2,

Table 2,

Table 2,

§5.1.

Yan et al. (2026a)

S. Yan, A. Bahloul, E. Nie, S. Schwarzmann, R. Trivisonno, V. Tresp, and Y. Ma

Memory-r2: fair credit assignment for long-horizon memory-augmented llm agents.

External Links: 2605.21768,

Link

Cited by: 4th item,

Table I.1,

Table 1,

Table 1,

Table 2,

Table 2,

Table 2,

§5.3.

Yan et al. (2026b)

S. Yan, X. Yang, Z. Huang, E. Nie, Z. Ding, Z. Li, X. Ma, J. Bi, K. Kersting, J. Z. Pan, H. Schuetze, V. Tresp, and Y. Ma

Memory-r1: enhancing large language model agents to manage and utilize memories via reinforcement learning.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 12805–12825.

External Links: Document,

Link

Cited by: §1,

§5.1,

§5.3.

Yang et al. (2025)

A. Yang, A. Li, B. Yang, B. Zhang, B. Hui, et al.

Qwen3 technical report.

arXiv preprint arXiv:2505.09388.

External Links: Link

Cited by: §A.5.

Yang et al. (2026a)

C. Yang, C. Zhou, Y. Xiao, S. Dong, L. Zhuang, Y. Zhang, Z. Wang, Z. Hong, Z. Yuan, Z. Xiang, S. Chen, H. Zhou, Q. Zhang, N. Liu, J. Su, X. Wang, Y. Chang, and X. Huang

Graph-based agent memory: taxonomy, techniques, and applications.

arXiv preprint arXiv:2602.05665.

External Links: Link

Cited by: §5.1.

Yang et al. (2026b)

J. Yang, K. Lai, X. Wang, S. Chang, Y. Harari, and E. Gabrilovich

GroupMemBench: benchmarking llm agent memory in multi-party conversations.

arXiv preprint arXiv:2605.14498.

External Links: Link

Cited by: §A.1,

§4.1,

Table 2.

Yao et al. (2023)

S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao

ReAct: synergizing reasoning and acting in language models.

In International Conference on Learning Representations (ICLR),

Cited by: §1.

Yu et al. (2026)

Y. Yu, L. Yao, Y. Xie, Q. Tan, J. Feng, Y. Li, and L. Wu

Agentic memory: learning unified long-term and short-term memory management for large language model agents.

In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 21457–21483.

External Links: Document,

Link

Cited by: §5.3.

Zhang et al. (2025)

G. Zhang, M. Fu, K. Wang, G. Wan, M. Yu, and S. Yan

G-Memory: tracing hierarchical memory for multi-agent systems.

In Advances in Neural Information Processing Systems,

Vol. 38, pp. 14587–14617.

External Links: Document,

Link

Cited by: §1,

§5.1.

Zhong et al. (2024)

W. Zhong, L. Guo, Q. Gao, H. Ye, and Y. Wang

MemoryBank: enhancing large language models with long-term memory.

Proceedings of the AAAI Conference on Artificial Intelligence 38 (17), pp. 19724–19731.

External Links: Document,

Link

Cited by: §1,

§5.1.

Zhou et al. (2024)

S. Zhou, F. F. Xu, H. Zhu, X. Zhou, R. Lo, A. Sridhar, X. Cheng, T. Ou, Y. Bisk, D. Fried, U. Alon, and G. Neubig

WebArena: a realistic web environment for building autonomous agents.

In The Twelfth International Conference on Learning Representations,

Cited by: §1.

Zhoubian et al. (2026)

S. Zhoubian, D. Zhang, E. Kharlamov, and J. Tang

Memory for large language models.

arXiv preprint arXiv:2607.25380.

External Links: Link

Cited by: §5.1.

### S40 · A.1 Datasets

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS1)

The evaluated benchmarks differ in whether and how a deployment revisits

the same memory store. Table A.1 summarises them.

Table A.1: Benchmark statistics and evaluation scope.

Counts describe the benchmark-level utility and evidence-valid scopes,

not completed sample sizes for every host; retrieval requires resolvable

supporting-evidence identifiers.

Revisiting describes repeated access to a store, not a measured guarantee

of competitor recurrence.

Benchmark

Benchmark scope (util./retr.)

Memory units

Setting

Metric

Revisiting

LoCoMo

1,540 / 1,527

5,882 turns (10 conv.)

conversational

F1

yes

GroupMem

745 / –

120,000 messages (33 channels)

cross-channel workplace

Acc. (GPT-5)

yes

MemBench

23,137 / 23,132

{\sim}1.2 M memories

personal

Acc. (MCQ)

history retrieval

### S41 · LoCoMo ( Maharana et al., 2024 ) .

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS1.SSS0.Px1)

Ten long-horizon conversations between two speakers,

stored as 5{,}882 dialogue turns. We evaluate the 1{,}540 answerable

category 1–4 questions and score retrieval on the 1{,}527 whose nonempty

evidence identifiers resolve to source turns; the adversarial category is

excluded, as in the official protocol. Gold evidence is the set of annotated

supporting turns. Questions are presented in the released order within each

conversation, and the state persists across the whole conversation. Because

many questions share supporting turns, LoCoMo is the benchmark where earlier

traffic informs later queries, and also the one where uncontrolled evaluation

can credit an operator for memorising shared evidence, which is why we

partition by gold exposure throughout (Figure C.2).

### S42 · GroupMem ( Yang et al., 2026b ) .

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS1.SSS0.Px2)

A group-conversation memory benchmark of 120{,}000

workplace and technical messages across 33 channels in four domains

(Finance, Technology, Manufacturing, Healthcare), with 745 questions.

The benchmark releases no supporting-message ground truth and is evaluated

on downstream utility only. Each domain forms one shared store serving

145 – 214 questions. Recurrence was not measured, so the policy-dependent

scores do not identify why counting degrades on some hosts.

### S43 · MemBench ( Tan et al., 2025 ) .

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS1.SSS0.Px3)

Each trace has one terminal

multiple-choice question. In the BM25 chronological adapter, state starts at

zero and resets per trace. Before ingesting an incoming message, the adapter

retrieves up to ten earlier occurrences using the incoming user text

(participation) or message text (observation), then updates their state.

Empty queries and empty prefixes produce no retrieval event. These are

explicit adapter-generated history queries, not retrieval events required

by the benchmark. Memory IDs are trace-scoped; repeated source IDs receive

occurrence suffixes. The terminal context uses only the accumulated history

state and is sealed before any terminal-query update. Of 23{,}137 traces,

23{,}132 have resolvable gold source IDs. This documented adapter should

not be inferred from history ingestion alone or assumed for other hosts

without their event records.

### S44 · Retrieval.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS2.SSS0.Px1)

Source-evidence recall averages

|G_{q}\cap P(S_{q})|/|G_{q}| over evidence-valid questions, where G_{q} contains

distinct annotated source units and P(S_{q}) projects returned entries to

those units. The returned unit and depth are separate from the scoring unit.

BM25 on LoCoMo returns ten turns. MemoryOS returns up to seven pages covering

at most fourteen turns in total; recall counts the union of covered source

turns before section truncation. A-MEM’s root metric scores ten selected

note roots before linked expansion, where their source identities are known.

For BM25 MemBench, ten occurrence slots project to distinct original message

IDs: repeated IDs consume slots but contribute at most once to coverage.

Questions with empty gold or any unresolved gold ID are excluded from recall,

not from the state trajectory or utility evaluation. GroupMem has no

supporting-message gold and is evaluated only for utility.

For generated entries, source-evidence recall requires an explicit

entry-to-source projection, including one-to-many mappings and the treatment

of unmapped entries. The entry-to-source projection for the Mem0 and Memory-R2 scores in

Table 1 remains unspecified here; reproducing these

scores as source-evidence recall requires that mapping. This boundary does not

affect answer-based utility scoring.

### S45 · Downstream utility.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS2.SSS0.Px2)

LoCoMo uses the official category-specific

stemmed token F1; MemBench uses exact equality with the reference choice;

GroupMem accuracy uses its default GPT-5 judge. All answers within a benchmark are

produced by one frozen Qwen3-32B answerer under identical decoding, and the

no-memory control uses the same answerer with no supplied memories.

### S46 · Uncertainty.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS2.SSS0.Px3)

Main-table subscripts subtract the displayed

baseline; colour encodes signed magnitude. Paired intervals use per-question

differences and 10{,}000 bootstrap draws, clustered by conversation for

LoCoMo and by question for MemBench. Question-order studies report 95\%

t intervals over permutations. Main-table cells without aligned

per-question outputs carry no significance claim.

### S47 · Matched replay.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS2.SSS0.Px4)

The mechanism studies reproduce the BM25

LoCoMo count pair in Table 1, 51.94\to 53.41 , over

1{,}527 evidence-valid questions in the released order. They vary state

or retrieval conditions while holding the baseline protocol fixed.

Its mean unrounded difference is +1.48 points, versus +1.47 from

subtracting the displayed scores. MemoryOS exposure analyses use the native

seven-page retrieval pair, 45.29\to 45.90 ; these are recall over source

turns covered by pages, not a ten-turn context.

### S48 · A.3 Memory System Hosts

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS3)

The control category contains answer generation without supplied memory; BM25

is the transparent sparse retriever. For each released host, we preserve its

native store, candidate generator, score semantics, and expansion rules.

•

Mem0 (Chhikara et al., 2025) extracts candidate facts from interactions and

uses memory operations to add, update, delete, or retain stored records before

retrieving them by semantic similarity.

•

MemoryOS (Kang et al., 2025) organizes personalized memory

across short-, mid-, and long-term tiers and manages consolidation, updating,

and retrieval through its conversational interface.

•

A-MEM (Xu et al., 2025) builds Zettelkasten-inspired structured

notes with generated attributes and links, then retrieves note roots with

native linked expansion.

•

Memory-R2 (Yan et al., 2026a) jointly

trains fact extraction and memory management, using local and global

group-relative objectives to assign credit across long interaction horizons.

AMIE changes only persistent access weights over identifiable candidates

returned by these host pipelines. The current comparison includes Mem0,

MemoryOS, A-MEM, and Memory-R2 alongside BM25 on LoCoMo, GroupMem, and MemBench;

GroupMem has utility results only.

### S49 · A.4 Native indexes, and where AMIE attaches to them

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS4)

The documented adapters expose scored candidates with stable memory IDs.

The native feedback list is retained independently of re-ranking. When its

entries carry suppression, the wrapper can extend the ranking pool to at

most 100 candidates, preserving the native list first as a tie anchor.

Mem0 and A-MEM request this larger pool through their search interfaces;

MemoryOS reuses pages from the same segment search without a second stateful

retrieval. Disabled-state checks reproduce native IDs and order, but do not

by themselves establish matched candidate-acquisition cost or a same-expanded-pool

no-op comparison. Table A.2 lists four documented

interfaces; Figure A.1 illustrates these examples.

The index has a different concrete representation in each host. BM25 uses

turn-level term frequencies and lengths to score query-term matches.

Mem0 stores extracted fact vectors with record and user identifiers;

our vector-only configuration retrieves user-filtered facts by squared

L_{2} distance (Chhikara et al., 2025). MemoryOS indexes topic-summary vectors and

page vectors within the selected mid-term segments, then merges retrieved

pages with short-term history and long-term profile/knowledge

context (Kang et al., 2025). Its released search uses normalized

inner products, with segment and page gates of 0.1 ; the 0.6 threshold

belongs to segment merging during construction, not query-time retrieval.

A-MEM embeds enriched notes (content, context, keywords and tags) and stores

links between notes (Xu et al., 2025). Our adapter preserves query

rewriting and cosine root selection, invokes the released linked-context

renderer on the selected roots, and then applies our 1{,}200 -word budget.

AMIE therefore changes access through persistent per-ID weights on these

candidate lists; it does not rebuild any host’s underlying index.

Figure A.1: Four native-index attachment examples.

Grey modules retain host behaviour, blue modules reweight candidates, and red

feedback updates per-memory state for later queries.

The integration settings are specified in Table A.2.

Table A.2: Host interfaces for persistent access updates.

AMIE reweights the scored candidates at the listed attachment point;

subsequent native expansion can propagate a root’s suppression to linked evidence.

Host

Native index / unit

Score adapter

Attachment / depth

Following stage

BM25

Inverted index / turn

Nonnegative BM25

Scored turn list / 10

Turn delivery

Mem0

Fact vectors and user filter / fact

Squared distance d\mapsto 1/(1+d)

Filtered fact list / 10

Fact delivery

MemoryOS

Topic and page vectors / page

Inner product; segment and page gates 0.1

Scored pages / 7

Merge history, profile, knowledge

A-MEM

Enriched-note vectors and links / root

Cosine s\mapsto(1+s)/2

Root list / 10

Link expansion; 1{,}200 -word cap

The attachment unit determines what one action can affect. Suppressing a

Mem0 fact changes access to that record; suppressing an A-MEM root can also

remove linked evidence reached through that root. The host’s native score

calibration likewise sets how strongly a given weight changes its ranking.

These interface properties motivate selective updates without assigning a

common failure mechanism to the host-level scores.

Table A.3: Policies sharing the AMIE action and state interface.

Representative effects follow Table 1 and Table 2;

serving costs follow Table G.1.

Policy

Cost / query

Representative effect

Role in the model

Trained

87 ms

MemoryOS F1 +0.70 ; Mem0 F1 +2.46

Learned selective actions

Frozen

24 s

MemoryOS recall +0.91

Direct semantic mask inference

Count

0 model calls

Mem0 F1 +2.87 ; BM25 R@10 +1.47

Constant all-ones action mask

### S50 · Shared interface.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS5.SSS0.Px1)

After the answer context for query t is

sealed, a policy returns a binary mask over the host’s native feedback list

\mathcal{B}_{t} ; only masked entries increment n_{i} . The count rule is the

all-ones mask. The frozen policy prompts Qwen/Qwen3-8B with the query and

feedback memories’ text at temperature zero, without task-specific fine-tuning

(Figure A.2). The trained policy uses the same student

backbone with LoRA adapters and a ten-slot head, fitted by class-balanced

binary cross-entropy to masks generated by GPT-5.6-Sol under the same prompt. Every arm

shares the host, candidate-generation interface and pool cap, suppression form of

Equation 11, and the answerer.

The student’s fitting loss does not directly optimise the prospective

utility criterion in Equation 15.

### S51 · Model and fitting details.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS5.SSS0.Px2)

The teacher is GPT-5.6-Sol with fixed parameters; the student and frozen

selector use Qwen/Qwen3-8B (Yang et al., 2025). The student trains LoRA

adapters and a linear head while freezing the backbone’s original weights.

For feedback slot j containing memory m_{i} , the final-token representation

h_{\phi}(\mathcal{O}_{t}) gives

p_{\theta,i}(\mathcal{O}_{t})=\operatorname{sigmoid}\big(\mathbf{w}_{j}^{\top}h_{\phi}(\mathcal{O}_{t})+b_{j}\big),\qquad a_{i,t}=\mathbf{1}\{p_{\theta,i}(\mathcal{O}_{t})\geq 0.5\}.

(14)

The trainable parameters are the adapters \phi and head (\mathbf{W},\mathbf{b}) .

The observation numbers memories in native retrieval order and clips the

query to 300 characters and each memory to 200 characters before applying

the chat template. The ten-slot linear head reads the final-token decoder

state; only the first b_{t} logits are used for 0\leq b_{t}\leq 10 .

Unused slots are excluded from the loss and actions; feedback longer than ten

is rejected rather than truncated or grouped. Overlength token sequences

are also rejected after the stated text clipping. LoRA uses rank

8 , scale 16 , and zero dropout on the attention query and value projections.

AdamW fits the adapters and head at learning rate 10^{-5} , batch size 1 ,

zero weight decay, and gradient clipping at 1 , for two shuffled epochs.

The context limit is 4096 tokens and the action threshold is 0.5 .

Class weights are w_{c}=N_{\mathrm{fit}}/(2N_{c}) , where N_{c} counts fitting

slots with label c and N_{\mathrm{fit}}=N_{0}+N_{1} .

The binary loss is \ell_{\mathrm{BCE}}(p,y)=-y\log p-(1-y)\log(1-p) ;

empty feedback contributes neither loss nor updates. The fitting set contains

3676 keep and 5344 suppress slots, giving

weights 1.2269 and 0.8439 in Equation 7.

We use each seed’s final checkpoint, with no validation-based early stopping.

### S52 · Selection.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS5.SSS0.Px3)

The frozen Qwen/Qwen3-8B policy and the

class-balanced Qwen/Qwen3-8B student were selected on a 638 -question LoCoMo

scope and then fixed across hosts and benchmarks. Student fitting used

902 observations from six conversations; trained results average the

three prespecified seeds. The teacher-mask objective fits the action

interface, while later-query utility evaluates the resulting access state.

### S53 · Exposure status.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS5.SSS0.Px4)

LoCoMo supplied fitting and selection data.

Selected policies and suppression strengths were fixed before the reported

MemBench and GroupMem evaluations. These benchmarks supplied no fitting

traces; their deployment retrievals update state, and their evaluation labels

score outputs without entering runtime observations. This is transfer of the

fixed policy, not of memory-ID state between stores. Paired intervals describe variation within the evaluated scope;

LoCoMo results therefore do not constitute independent generalisation evidence.

### S54 · A.6 Policy and Teacher Prompts

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS6)

The frozen Qwen/Qwen3-8B policy and the GPT-5.6-Sol teacher

share one mask prompt (Figure A.2). The system message fixes

the decision criterion; the user message carries the current query and the

native feedback list, with the query clipped to 300 characters and each

memory to 200 ; a reply that does not parse is retried with a format

reminder. The teacher generates masks offline at temperature zero using

this prompt. These input–mask pairs fine-tune the Qwen/Qwen3-8B student;

the frozen comparator uses the prompt directly at temperature zero without

this fine-tuning.

⬇

User: QUERY: {query}

RETRIEVED:

0. {feedback memory 0}

1. {feedback memory 1}

…

Format reminder appended after an unparseable reply: Return only JSON verdicts with unique integer IDs in {0, …, k-1} and actions suppress/noop. Empty verdicts are valid.

Figure A.2: Mask prompt shared by frozen Qwen/Qwen3-8B and the

GPT-5.6-Sol teacher that supplies student training targets. Runtime verdicts update the persistent counts in Equation 9; they

do not reorder the current list.

### S55 · Prospective criterion.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS7.SSS0.Px1)

An update made at step t produces \mathcal{I}_{t+1} , and its value is what

\mathcal{I}_{t+1} does for the queries that follow, relative to leaving the

index alone. For a fixed index, write

V(q;\mathcal{I})=\mathcal{U}(q,\mathcal{A}(\cdot\mid q,\mathcal{R}(q;\mathcal{C},\mathcal{I}))) for downstream task utility.

\mathrm{Val}(\Delta\mathcal{I}_{t})\;=\;\mathbb{E}_{t}\Big[\textstyle\sum_{\tau=t+1}^{t+H}\big(V(q_{\tau};\mathcal{I}_{t+1})-V(q_{\tau};\mathcal{I}_{t})\big)\Big],\qquad\mathcal{I}_{t+1}=F(\mathcal{I}_{t},\mathcal{O}_{t}),

(15)

Here the expectation is over future queries conditional on information

available at step t . Both branches keep their index states fixed,

so this criterion isolates the prospective value of one update; it is not a

full trajectory objective with subsequent policy actions. This criterion

defines what makes an update useful; it supplies no future information to

the runtime policy. Teacher-mask imitation supplies a tractable learning

objective, but does not directly optimise this prospective criterion.

### S56 · A.8 Store, Retriever, and Score Normalisation

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS8)

AMIE does not modify stored content; its policy can read the retrieved

memory text. Host construction uses each system’s native content procedure.

The adapters in Appendix A.4 first map native scores to

nonnegative affinities (for example, inverse squared distance for Mem0 and

shifted cosine for A-MEM), then apply positive query-wise scaling. The

mapping preserves native preference; it is not itself necessarily a

proportional normalisation. The selection identity in

Equation 13 concerns IDs and tie order under the same pool.

Granularity interventions group turns within the BM25 replay

(Appendix D.7).

### S57 · State-maintenance complexity.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS8.SSS0.Px1)

After sealing the answer context, the wrapper updates the state of the

native feedback memories, \mathcal{A}_{t}=\{i:m_{i}\in\mathcal{B}_{t}\} ,

with b_{t}=|\mathcal{B}_{t}| . Thus

T_{\mathrm{update}}=O(b_{t}),\qquad M_{\mathrm{state}}=O(|\mathcal{C}|)\ \text{dense, or }O\Big(\big|\textstyle\bigcup_{\tau<t}\mathcal{B}_{\tau}\big|\Big)\ \text{sparse}.

(16)

These bounds cover count-state maintenance. The bound on u_{i} is per-memory

suppression magnitude, not a bound on accumulated counts or total storage.

Candidate acquisition and re-ranking have separate costs, and trained/frozen

policies add inference cost.

### S58 · Why retrieval traffic grounds the policy.

[原文定位](https://arxiv.org/html/2610.34977v1#A1.SS9.SSS0.Px1)

The native retrieval event identifies memories that compete for limited

slots. Its empirical frequency is

\rho_{i,t}=\frac{1}{t-1}\sum_{\tau<t}\mathbf{1}[m_{i}\in\mathcal{B}_{\tau}],\qquad t>1.

(17)

This measures exposure, not harm: retrieving a frequently useful memory

need not be an intrusion. Let Z_{i}(q)=1 indicate that a retrieved memory

does not answer q . Under a deployment query distribution, interference

risk decomposes as

\displaystyle\mathrm{Risk}(m_{i})

\displaystyle:=\Pr[m_{i}\in\mathcal{R}(q)\ \wedge\ Z_{i}(q)=1]

(18)

\displaystyle=\underbrace{\Pr[m_{i}\in\mathcal{R}(q)]}_{\text{exposure}}\,\underbrace{\Pr[Z_{i}(q)=1\mid m_{i}\in\mathcal{R}(q)]}_{\text{conditional interference}}.

The count special case uses exposure alone, with n_{i,t}=(t-1)\rho_{i,t} .

Frozen and trained policies condition on observed retrieval context for

selective suppression. Their masks remain

proxies for harmful competition; neither imitation nor exposure alone

guarantees improved utility.

### S59 · Appendix B Detailed Results

[原文定位](https://arxiv.org/html/2610.34977v1#A2)

Table 1 and Table 2 are the sole source

for host-comparison scores. Table B.1 adds uncertainty only

for selected pairs whose stored predictions reproduce those displayed scores;

the matched replay studies address the mechanism of persistent access.

Table B.1: Reproducible LoCoMo utility pairs. Scores and displayed

\Delta follow Table 2; intervals use the unrounded

per-question differences and conversation-cluster 95\% bootstrap.

Host

Policy

w/o AMIE

+AMIE

\Delta

95% CI

Mem0

trained

9.98

12.44

+2.46

[+1.60,+3.24]

frozen

9.98

12.69

+2.71

[+1.73,+3.53]

count

9.98

12.85

+2.87

[+1.95,+3.80]

MemoryOS

trained

20.27

20.97

+0.70

[+0.29,+1.14]

frozen

20.27

20.83

+0.56

[+0.10,+1.01]

count

20.27

20.77

+0.50

[-0.13,+1.05]

### S60 · Control-figure protocols.

[原文定位](https://arxiv.org/html/2610.34977v1#A3.SS0.SSS0.Px1)

Figure C.1 uses the 1{,}527 -question BM25 replay;

per-question effects use conversation-cluster 95\% intervals, while the

fifty-order comparisons use paired t intervals over permutations.

Missing per-question records are shown as points without intervals.

Figure C.2 has BM25 bucket counts 542/587/354/44 and

MemoryOS counts 541/470/416/100 ; exposure counts earlier appearances of

the question’s gold among native candidates. Both protocols retain the

same question order within a comparison.

The recurrence intervention injects counts on 1{,}504 adjacent question

pairs within this replay. These label-informed interventions do not

supply oracle information to the online policy.

### S61 · Control definitions.

[原文定位](https://arxiv.org/html/2610.34977v1#A3.SS0.SSS0.Px2)

Hindsight \eta (h- \eta ) sets each memory’s state to the fraction of its

native-feedback appearances that are non-gold, using the full conversation.

Hindsight \rho\eta counts those non-gold appearances; online variants use

only preceding observations. Hindsight count uses full-stream exposure

counts, while permuted state shuffles memory-specific weights.

Traffic promotion (tr-p) reverses the sign of count-based score changes;

label suppression (lb-s) and label promotion (lb-p) instead target entries

labelled as gold in preceding feedback. The direction controls scale their

strength to match the count rule’s mean absolute score change on returned

items, subject to the recorded strength cap. They are diagnostic

interventions, not deployable policies. Windows retain only the preceding

W feedback events; decay discounts counts with half-life h . Their gains

are relative to the unmodified host. Reset effects compare clearing the

state at the stated stream fractions with uninterrupted accumulation under

the same question order.

Table C.1: Fresh and reinforced evidence in the LoCoMo replay.

A question is reinforced when its gold overlaps an earlier question’s gold.

Values are recall-point differences from the same host.

Host

Arm

fresh

reinforced

( n{=}788 )

( n{=}739 )

BM25

count

\mathbf{+2.06}

+0.86

frozen

+1.14

\mathbf{+1.41}

trained

+0.86

\mathbf{+1.31}

MemoryOS

count

+0.76

+0.44

frozen

\mathbf{+0.97}

+0.85

trained

-0.00

+0.37

Bold: conversation-cluster 95\% interval excludes zero

(count fresh [+0.89,+3.23] ; frozen reinforced [+0.21,+2.55] ; trained

reinforced [+0.42,+2.10] ; frozen fresh on MemoryOS [+0.12,+1.80] ).

Table C.2: Count effects across retrieval depths on BM25 and MemoryOS.

Depth k counts turns for BM25 and pages for MemoryOS; recall scores source

turns. Intervals are conversation-cluster 95\% : the first BM25 interval

including zero is at k=50 , while all MemoryOS intervals include zero.

k

BM25

MemoryOS

3

+2.1 [+0.8,+3.2]

+1.2 [-0.4,+2.6]

5

+2.7 [+1.6,+3.9]

+0.6 [-1.1,+2.2]

7

-

+0.6 [-0.5,+1.9]

10

+1.5 [+0.7,+2.2]

capped at 7

20

+1.7 [+0.7,+2.8]

-

50

+0.4 [-0.0,+0.9]

-

nDCG@10

0.384\to 0.409

-

+2.5 [+1.7,+3.2]

Figure C.1: Controlled state interventions on BM25 and MemoryOS.

(a) BM25 oracle and direction controls; (b) windows and decay; (c) resets

and order comparisons. Recall-point differences use conversation-cluster

95\% intervals for per-question comparisons and paired t intervals

for fifty-order comparisons; missing intervals are omitted.

Appendix C defines the controls and their baselines.

Figure C.2: Policy effects depend on evidence exposure in the LoCoMo replay.

Panels (a,b) stratify BM25 and MemoryOS by prior gold exposure; (c) stratifies

count effects by candidate exposure.

Whiskers show conversation-cluster 95\% intervals for recall-point differences.

### S62 · Where the two hosts differ

[原文定位](https://arxiv.org/html/2610.34977v1#A3.SS0.SSS0.Px3)

(Figure C.2). The

frozen mask trades rather than dominates: it gives up part of the never-seen gain (paired count minus frozen

+1.8 [+0.6,+3.1] on BM25 and +3.0 [+1.5,+4.8] on MemoryOS) and

recovers it at high exposure ( -4.1 [-7.3,-1.0] and -7.9 [-11.8,-2.8]

on the two highest MemoryOS buckets), netting +0.2 for counting on BM25 and

+0.3 for the mask on MemoryOS. A conditional-harm signal moves the cost of

suppression; it does not remove it.

### S63 · Depth, ranking quality, and reachable headroom

[原文定位](https://arxiv.org/html/2610.34977v1#A3.SS0.SSS0.Px4)

(Table C.2). The same replay

scored at depths k\in\{3,5,10,20,50\} gives +2.1 [+0.8,+3.2] , +2.7

[+1.6,+3.9] , +1.5 [+0.7,+2.2] , +1.7 [+0.7,+2.8] and +0.4

[-0.0,+0.9] : a head-of-list intervention whose interval first touches zero

as the returned context includes more of the candidate pool. Ranking quality improves

throughout (nDCG@10 0.384\to 0.409 , +2.5 [+1.7,+3.2] ). Reachable

headroom (gold outside the top ten but inside the top hundred) is 27.5\%

on BM25 and 22.8\% on MemoryOS and correlates with the per-conversation gain

(Spearman 0.41 and 0.32 ) while being nearly independent of repeat

occupancy (Spearman -0.18 and -0.06 ).

### S64 · Repeat occupancy tracks different trade-offs within each host.

[原文定位](https://arxiv.org/html/2610.34977v1#A3.SS0.SSS0.Px5)

The share of BM25’s top ten already retrieved by earlier questions spans

0.67 – 0.79 across conversations and correlates with per-conversation gain

at Pearson +0.70 (leave-one-out 0.61 – 0.79 ). The MemoryOS correlation

is negative and unstable. Occupancy therefore describes retrieved traffic;

evidence headroom is needed to interpret the opportunities it creates.

### S65 · Controlled recurrence.

[原文定位](https://arxiv.org/html/2610.34977v1#A3.SS0.SSS0.Px6)

Intervening

directly on 1{,}504 adjacent question pairs isolates the trade the state

makes. Suppressing a question’s

competitors helps that question ( +2.00 to +5.29 points as intensity

grows) and costs the next one ( -0.19 to -1.03 ), while suppressing its

useful memories is far more damaging ( -6.27 to -29.85 ). This asymmetry is consistent with the benefit of decay relative to

unbounded accumulation and of persistence relative to per-query resets (Figure C.1).

### S66 · Appendix D Replay Studies of the Index State

[原文定位](https://arxiv.org/html/2610.34977v1#A4)

The studies in this section share one matched replay: the main-table BM25

protocol on the 1{,}527 evidence-valid LoCoMo questions, released order,

\kappa{=}3 , \lambda_{p}{=}0.5 , a 100 -candidate pool, and the all-ones

mask. Every script reproduces the published arms ( 51.94\to 53.41 ) before it

scores a variant, every plan is sealed before scoring, and every interval is

a conversation-cluster bootstrap ( 10{,}000 draws). No model is called.

{subcaptiongroup}

Figure D.1: Persistent state interventions in the BM25 replay.

Panels show (a) label-informed count injection on 1{,}527 questions,

(b) frozen-state evaluation on 386 future questions, and (c) matched-minus-swapped

state on 381 category-split and 387 interleaved future questions.

Bands and whiskers are conversation-cluster 95\% intervals on recall-point

differences; injection is a diagnostic intervention, not a runtime policy.

### S67 · D.1 Access history alone changes what is retrievable

[原文定位](https://arxiv.org/html/2610.34977v1#A4.SS1)

The query, host scores, and gold labels are matched, and only the

access history of one target set is changed: the operator starts from an

empty state and the count of every entry in the target set is set to n

before the question is scored. Table D.1 and Figure D.1 report the

four target sets. Setting the competitors’ history alone raises evidence

Recall@10 monotonically from 51.94 to 57.29 , with 118 questions

improving and none worsening at n{=}32 ; setting the same history on the

gold entries costs up to 29.9 points; setting it on entries that already sit

below the cut, or on random pool entries of the same score mass, changes

nothing at any level. The same content therefore admits a 35 -point range of

recall depending only on which memories the past retrieved, which is the

separation in Section 2: identical content supports different

retrieval outcomes under different access states.

The natural online state sits between the two curves. Under the released

order the competitors of a question carry a median count of 2 ( 36.5\%

reach 4 ), but so do the gold entries themselves (median 1 , 16\% reach

4 ), and the online gain of +1.48 is the net of the two: the rule earns

where it demotes competitors and pays where the traffic has also counted

the evidence, consistent with the exposure-stratified results of Section 4.3.

Table D.1: Causal traffic injection ( \Delta Recall@10 against the

same question with an empty state, conversation-cluster 95\% intervals,

n{=}1{,}527 ). Only the count of the target set is changed; query,

host scores, gold and store are identical across columns. Under the online

rule the competitors’ natural median count is 2 and the gold entries’ is

1 .

n

competitors (non-gold top ten)

gold entries of the top ten

ranks 11–20

random pool

1

+2.10 [+1.57,+2.68]

-6.17 [-7.12,-5.43]

0.00

0.00

2

+2.93 [+2.20,+3.80]

-10.49 [-11.94,-9.28]

0.00

0.00

4

+4.29 [+3.40,+5.19]

-15.40 [-16.53,-14.19]

0.00

0.00

8

+4.97 [+4.13,+5.87]

-21.69 [-22.94,-20.26]

0.00

0.00

16

+5.14 [+4.28,+6.05]

-26.51 [-28.13,-24.69]

0.00

0.00

32

+5.35 [+4.45,+6.28]

-29.86 [-31.45,-28.16]

0.00

0.00

online count rule on the same questions: +1.48 [+0.70,+2.21]

### S68 · D.2 How much traffic the state needs

[原文定位](https://arxiv.org/html/2610.34977v1#A4.SS2)

Each conversation’s stream is split into an accumulation segment (the first

75\% of questions) and a fixed future set (the last 25\% , 386

evidence-valid questions, off recall 65.67 ). The state accumulates over

the first fraction f of the accumulation segment, is frozen, and every arm

is scored on the identical future set (Table D.2,

Figure D.1). Ten

observed questions yield a zero point estimate; 59 in total give +1.30 [+0.28,+2.38] ,

288 give +2.72 [+1.34,+3.95] , and the full segment gives +3.24

[+1.11,+5.20] , the same value the fully online arm reaches on that future

set. The 59 observations are pooled across ten conversations ( 3 – 7 per

conversation), not 59 per conversation. The point estimates suggest early

benefits but are not monotone in observed traffic.

The online arm and the frozen full-history arm agree to three decimals

although their top-ten lists differ on 306 of the 386 future questions:

the traffic that arrives inside the future set reorders entries below the

gold but changes gold recall on only four questions, and those changes

cancel. On this stream the state built before the future set already

contains the competitors that future set contests, which is what the

persistence results of Section 4.3 would predict.

Table D.2: Traffic sufficiency on the fixed future set ( 386

questions; \Delta Recall@10 against the unmodified host, conversation-cluster

95\% intervals). The state is frozen after observing the first fraction

f of each conversation’s accumulation segment; the online row keeps

updating inside the future set.

f

questions observed (total)

Recall@10

\Delta [95% CI]

0

0

65.67

0.00

0.01

10

65.67

0.00

0.05

59

66.97

+1.30 [+0.28,+2.38]

0.10

114

67.62

+1.94 [+0.53,+3.22]

0.25

288

68.39

+2.72 [+1.34,+3.95]

0.50

576

68.01

+2.33 [+0.12,+4.20]

1.00

1{,}154

68.91

+3.24 [+1.11,+5.20]

online

all

68.91

+3.24 [+1.01,+5.33]

### S69 · D.3 Policy selectivity across competitor and gold exposure

[原文定位](https://arxiv.org/html/2610.34977v1#A4.SS3)

The saved per-question deltas of the three replay policies are binned by two

exposure indices recomputed in released order: E_{k} , the number of native

top-ten candidates previously retrieved, and the gold exposure of

Figure C.2. Table D.3 and Figure D.2 report

the high-competition row, which holds 1{,}389/1{,}527 ( 91.0\% ) of the questions, and the pooled

low-competition cells. Where competition has been observed and the evidence

has not, counting beats the semantic mask by +2.22 [+0.79,+3.90] ; as

soon as the evidence itself has been retrieved the sign turns, with the mask

ahead by 0.89 at one or two exposures (interval touching zero) and less

harmful at ten or more. Where competition has not been observed, the intervals for all three arms include zero; this does not establish

equivalence to the host or absence of an effect.

These label-assisted analyses diagnose when suppression helps or harms.

Counting gives the larger point estimate on unexposed evidence, whereas

selectivity can reduce damage to evidence that earlier traffic retrieved.

Turning the diagnosis into an online decision rule requires observable

proxies for gold exposure and reachable headroom; neither quantity is

available from unlabelled retrieval traffic alone.

Table D.3: Count against the semantic arms across competitor and gold

exposure (BM25 replay, \Delta Recall@10 against the host, conversation-cluster

95\% intervals on the paired count-minus-frozen difference). E_{k} is the

number of the host’s ten candidates earlier traffic had already retrieved;

gold exposure is the number of earlier appearances of the question’s own

gold turns.

E_{k}

gold exposure

n

count

frozen

trained

count - frozen [95% CI]

\geq 4

0

439

+5.33

+3.11

+3.65

+2.22 [+0.79,+3.90]

\geq 4

1 – 2

559

+2.00

+2.90

+1.71

-0.89 [-1.82,+0.00]

\geq 4

3 – 9

345

-2.89

-2.73

-1.96

-0.16 [-1.67,+1.05]

\geq 4

\geq 10

46

-4.16

-2.96

-4.96

-1.20 [-4.35,+0.27]

\leq 3

any

138

-0.07

+0.24

+0.05

intervals include zero

### S70 · D.4 An evolvability map: competition and headroom

[原文定位](https://arxiv.org/html/2610.34977v1#A4.SS4)

Repeat occupancy and gold headroom describe different aspects of the BM25

replay (Table D.4). The largest count point estimate,

+15.99 [+12.73,+19.00] , occurs on the 230 high-occupancy questions with

missing gold inside the pool. Corresponding mid- and low-occupancy estimates

are +3.36 and +0.61 ; questions with all gold already in the top ten tend

to lose. This stratification uses labels and does not establish necessary

conditions for every policy or host.

A separate intervention starts with an empty state and increments only

non-gold entries in the original top ten. It rescues gold at ranks

11 – 20 ( +24.7 at one increment and +62.9 at 32 , n=130 ) but not

at deeper ranks. Because at most ten entries are intervened on, a target can

pass at most those entries. The factor-of-two score bound at \lambda_{p}=0.5

does not imply a rank-distance bound for AMIE’s full state space: states that

penalise other pool entries were not searched by this intervention.

Table D.4: Index evolvability map (online count rule, BM25 replay,

\Delta Recall@10 against the host, conversation-cluster 95\% intervals).

Rows are repeat-occupancy bins of the host’s top ten ( <0.4 , 0.4 – 0.8 ,

\geq 0.8 ); columns class the question’s missing gold as already in the top

ten, inside the pool at ranks 11 – 100 , or beyond the pool.

Repeat occupancy

no gold missing

gold reachable (11–100)

gold beyond the pool

low ( n{=}138 )

0.00 ( n{=}34 )

+0.61 [+0.00,+1.82] ( n{=}55 )

-1.02 [-3.26,+0.00] ( n{=}49 )

mid ( n{=}454 )

-1.93 [-3.78,+0.00] ( n{=}207 )

+3.36 [+0.79,+6.09] ( n{=}135 )

-0.74 [-1.53,+0.00] ( n{=}112 )

high ( n{=}935 )

-2.78 [-3.59,-1.86] ( n{=}485 )

+15.99 [+12.73,+19.00] ( n{=}230 )

-0.11 [-0.38,+0.00] ( n{=}220 )

### S71 · D.5 How much of the reachable headroom the rule captures

[原文定位](https://arxiv.org/html/2610.34977v1#A4.SS5)

Table D.5 compares the online rule with three oracle

references, not an exhaustive optimisation over index states. Suppressing

only non-gold original top-ten entries with saturated counts gives +5.54

[+4.61,+6.46] points; the online gain is 27\% of this particular

intervention. Ideal selection of gold from the fixed 100 -candidate pool

gives +20.43 [+18.44,+22.61] , while perfect recall gives +48.06 .

The latter two are recall upper bounds for their stated candidate access,

not guarantees attainable by AMIE or improvements in generation utility.

The oracle-count intervention does not optimise every feasible state or

identify a functional-form ceiling. Its gap from online counting combines

oracle label access with different choices of memories to suppress; it is

not an isolated estimate of the cost of unconditional counting. The saved

hindsight references use future labels and are diagnostic only.

Table D.5: Oracle references for index-side recall gains.

The top-ten intervention suppresses only original non-gold top-ten entries;

pool and perfect-recall references have broader oracle access.

Values are BM25 replay differences with conversation-cluster 95\% intervals,

not an optimised functional-form bound.

Arm

\Delta [95% CI]

online gain / reference gain

online count rule

+1.48 [+0.70,+2.21]

—

hindsight \rho\eta oracle (saved)

+2.24

66\%

hindsight \eta -only oracle (saved)

+3.13

47\%

oracle top-ten suppression

+5.54 [+4.61,+6.46]

27\%

ideal pool recall

+20.43 [+18.44,+22.61]

7\%

perfect-recall reference

+48.06 [+46.34,+49.81]

3\%

{subcaptiongroup}

Figure D.2: Selectivity, oracle references, and decay.

Panels (a,b) show BM25 replay recall differences with conversation-cluster

95\% intervals; (c) compares decay to unbounded counting across fifty orders

with 95\% t intervals.

Oracle top-ten suppression is a restricted intervention, not a state-space optimum.

### S72 · D.6 Deployment-specific index states over the same store

[原文定位](https://arxiv.org/html/2610.34977v1#A4.SS6)

Two deployments share a store when two question streams run over the same

conversation. The LoCoMo categories are different information needs over

one store, so each category’s questions form a deployment; as a control, the

even and odd questions of the released order form two deployments with the

same distribution. For every deployment the state accumulates over the

first 75\% of its stream and is frozen, and its last 25\% is scored under

its own state, under every other deployment’s state, and under the union of

the others (Figure D.1; Table D.6). Across the category deployments the

matched state beats the swapped state by +2.16 [+0.54,+3.90] on 381

paired future questions, while across the interleaved control the same

comparison is +0.52 [-1.16,+2.54] . The category result supports

useful deployment-specific information in the index; the interleaved result

is inconclusive, rather than evidence of equivalence. Neither comparison

optimises the index state or proves that the matched state is optimal.

The control also answers the transfer question for the evolved state. Within

one store the state transfers to new questions of the same deployment (the

matched arms are positive on three of the four categories that have enough

questions), while the transfer cost between interleaved streams is inconclusive; a per-memory state cannot transfer to a new store at all, because its

entries name memories that do not exist there, so cross-store transfer is a

property of policies rather than of states, and the policy result of

Section 4.4 (students fitted on one host, deployed unchanged

to the others) is the answer to that question.

Table D.6: Content–index swap (BM25 replay, frozen states,

\Delta Recall@10 against the unmodified host on each deployment’s future

set, conversation-cluster 95\% intervals). The paired rows pool every

future question of a split and compare its own state with a state evolved on

another deployment of the same store.

Split

Arm

n

\Delta [95% CI]

categories (different deployments)

category 1, own state

71

+1.76 [+0.01,+3.65]

category 2, own state

77

+5.20 [+0.00,+11.77]

category 4, own state

213

+3.05 [+0.50,+5.48]

paired: own - other deployment’s state

381

\mathbf{+2.16} [+0.54,+3.90]

paired: own - union of the others

381

+1.12 [-1.16,+4.10]

even / odd (same distribution)

even, own state

194

+2.58 [+0.00,+5.20]

odd, own state

193

+3.11 [-0.50,+6.92]

paired: own - other deployment’s state

387

+0.52 [-1.16,+2.54]

### S73 · D.7 Memory granularity sets index evolvability

[原文定位](https://arxiv.org/html/2610.34977v1#A4.SS7)

The same conversations are re-indexed at unit sizes of one, two, four and

eight consecutive turns of a session, and at whole sessions; a unit is gold

for a question when it contains any gold turn, and the online count rule is

scored against the static index at each rung with the fixed replay settings,

with the retrieval depth fixed (Table D.7). Evidence

purity, the share of a retrieved gold unit’s turns that are gold for the

question, falls from 1.00 at turn level to 0.51 , 0.27 , 0.14 and

0.05 , and the count gain falls with it, from +1.48 [+0.70,+2.21] to

+0.48 , +0.09 , +0.07 and +0.04 , with the numbers of questions improved

and worsened becoming similar from two turns per unit on. Static recall rises

across the ladder because the unit-level task becomes easier, while the measured count advantage approaches zero. When a unit mixes

evidence with its surroundings, demoting the unit demotes the evidence, and suppression has no

clear separation between competitor and evidence. This result identifies a

risk in the evaluated count replay, not a requirement that every host use the

finest unit or a guarantee that coarser units cannot benefit.

Table D.7: Granularity ladder (BM25 replay, online count rule,

Recall@10 over gold units, conversation-cluster 95\% intervals; recall

levels are not comparable across rungs). Purity is the mean share of gold

turns in a retrieved gold unit.

Unit

units

off

+count

purity

\Delta [95% CI]

improved

worsened

1 turn

5{,}882

51.94

53.41

1.00

+1.48 [+0.70,+2.21]

57

30

2 turns

3{,}011

64.22

64.70

0.51

+0.48 [-0.11,+1.05]

47

45

4 turns

1{,}571

74.23

74.32

0.27

+0.09 [-0.31,+0.54]

41

40

8 turns

848

81.23

81.31

0.14

+0.07 [-0.58,+0.62]

31

31

session

272

88.91

88.95

0.05

+0.04 [-0.28,+0.29]

19

15

### S74 · Observation regime and suppression rate.

[原文定位](https://arxiv.org/html/2610.34977v1#A5.SS0.SSS0.Px1)

The nine student variants use the same BM25 retrieval replay as

Table 1; each regime changes the information supplied

to the action policy. Table E.1 reports all cells and

preserves their paired intervals. Suppression rate correlates with gain

( r=0.79 ), while average differences between observation regimes are

smaller than the within-regime seed variation. A random mask matched to the

frozen policy’s suppression rate also recovers much of counting’s gain in

this replay, supporting accumulation as a shared source of access changes.

Table E.1: Observation ablation in the matched BM25 replay.

Values are recall-point differences with conversation-cluster 95\% intervals;

rate is the fraction of feedback entries suppressed.

Observation

Seed

Rate (%)

\Delta Recall [95% CI]

traffic stats

1

52.4

+1.05 [+0.40,+1.64]

2

58.6

+1.08 [+0.17,+1.88]

3

71.6

+1.58 [+0.88,+2.22]

stats + text

1

46.7

+1.13 [+0.49,+1.69]

2

49.3

+1.33 [+0.77,+1.92]

3

63.3

+1.50 [+0.79,+2.23]

text only

1

41.8

+1.11 [+0.28,+1.92]

2

49.7

+1.13 [+0.28,+2.15]

3

67.2

+1.66 [+0.94,+2.34]

### S75 · Free parameters.

[原文定位](https://arxiv.org/html/2610.34977v1#A5.SS0.SSS0.Px2)

A \kappa\times\lambda scan over fifteen cells

on the matched replay is positive across a wide plateau and collapses only

where a small saturation constant meets a large strength

( \kappa{=}0.5,\lambda{=}0.9 : -19.95 ). At \kappa{=}10 and \kappa{=}30

every strength is positive, and the selected cell ( \kappa{=}3 ,

\lambda{=}0.5 , +1.48 ) sits inside the plateau; the scan was not used for

selection. The plateau motivates evaluating both the update rule and its operating

strength within the same host score space.

### S76 · Appendix F Boundary Analyses

[原文定位](https://arxiv.org/html/2610.34977v1#A6)

Table F.1: Deployment diagnostics for persistent index adaptation.

Rows combine native-host results with explicitly marked BM25 replay

interventions on granularity and store content.

Dashes denote unmeasured or undefined quantities.

Deployment

Host

q / store

RO

Separable unit

Headroom

Outcome

LoCoMo

BM25

154

0.74

yes (turns)

27.5\%

helps

LoCoMo

Mem0

154

–

yes (facts)

–

helps

LoCoMo

MemoryOS

154

0.81

pages ( \leq 14 turns)

22.8\%

helps

LoCoMo

A-MEM

154

–

roots expand into links

–

all policies improve F1

MemBench, history adapter

BM25

1 final

–

yes

–

count loses; others gain

GroupMem (4 domain stores)

BM25

145–214

–

yes

–

count loses; others gain

LoCoMo, 21\times self-duplicated

BM25

154

–

no (copies of evidence)

–

count loses in this replay

### S77 · F.1 Why volume is not the variable

[原文定位](https://arxiv.org/html/2610.34977v1#A6.SS1)

The dilution model predicts that a larger store is a less accessible one. The BM25 replay

shows that size alone is insufficient, because added text is not independent of the

query: under BM25 far-domain documents raise the document frequency of their

own vocabulary and leave the query’s terms rare, so the inverse document

frequency of the terms that matter rises. Dilution and sharpening act in

opposite directions, and which dominates depends on the relation between the

added text and the query rather than on its quantity

(Figure 3a).

A 36 -cell BM25 grid on the matched replay (three distractor families

\times four volumes \times three seeds, every

cell n{=}1{,}527 with clustered intervals) makes the separation

quantitative for the rule itself. Under BM25, near-domain decay deepens

monotonically with volume ( -3.1 , -4.9 , -6.7 , -7.7 points at

1\times , 3\times , 10\times , 21\times ) while the count gain stays flat

at +1.3 to +1.7 , and far-domain decay never exceeds 2.0 points at any

volume: the rule buys back a roughly constant share of a cost that grows with

confusability, not with size. Two regimes locate its limits. Duplicating each

conversation’s own content grows the decay from -2.0 to -6.3 points and

turns the count gain from +1.2 at 1\times into -1.2 at 10\times and

beyond, because the persistent competitors are then copies of the evidence

itself. These controlled additions separate store size from the competition induced

by the added content (Figure 3a).

### S78 · F.2 Structural limits and empirical deployment diagnostics

[原文定位](https://arxiv.org/html/2610.34977v1#A6.SS2)

Table F.1 separates structural limits from empirical

properties. Future retrieval and pool membership constrain what an update

can affect; occupancy, granularity, and calibration are measured risk factors.

Return to the store is the number of questions evaluated against one

persistent state: ten conversation stores and 1{,}540 questions on LoCoMo,

one terminal question per MemBench history, preceded by the adapter’s history

retrieval events (Appendix A.1). With zero initial state and

no such prior events, a post-sealing update cannot change the only answer. Contested slots refers to repeated occupancy of the native feedback

list. Separable units concerns the coupling between a selected unit

and the useful evidence it carries or expands into. Reachable headroom

is the share of gold outside the returned context but inside the candidate

pool. Together these quantities describe the room for access adaptation;

headroom additionally requires gold labels.

### S79 · Appendix G Policy Inference and State Cost

[原文定位](https://arxiv.org/html/2610.34977v1#A7)

Table G.1: Recorded policy cost on native Mem0, 1{,}540 queries per

arm. “Counters” is the number of memories the state ever touches, and

“state bytes” the serialised size of the persistent index state.

Policy

Seed

Model evaluations

Median (ms)

P95 (ms)

Counters

State bytes

off

–

0

-

-

0

2

count

–

0

-

-

235

9,669

frozen

–

1,540

23,997

25,400

152

6,255

trained

20260908

1,540

87.3

88.9

190

7,818

20260909

1,540

86.9

88.2

187

7,712

20260910

1,540

86.6

88.3

216

8,890

Frozen-policy times include API pacing, retries, and network time. Student

times cover the local probabilities() call, including device-to-CPU

transfer; historical GPU identity was not recorded. Both exclude fitting,

model loading, retrieval, and answer generation. The answerer used Qwen3-32B,

BF16, deterministic decoding, batch size one, and at most 128 output tokens.

State bytes measure compact UTF-8 JSON with memory-ID keys after updates,

reset per conversation; they are not resident RAM. The serving conditions

therefore support a recorded latency comparison, not a hardware-normalised

speedup or an end-to-end agent cost estimate.

### S80 · Appendix H Proof of Relative Access Monotonicity

[原文定位](https://arxiv.org/html/2610.34977v1#A8)

\Delta s_{t}(q,i)\;=\;-\,\lambda_{p}\,\hat{\sigma}(q,i)\,\Delta u_{i,t},\qquad\Delta u_{i,t}\geq 0\ \Longrightarrow\ \Delta s_{t}(q,i)\leq 0.

(19)

### S81 · Proposition 1 (Relative access monotonicity) .

[原文定位](https://arxiv.org/html/2610.34977v1#Thmproposition1)

Fix a query q , a finite candidate pool, its nonnegative normalised base

scores, a strength \lambda_{p}\in[0,1] , and a total order on candidate IDs

for breaking ties. Let m^{\star} be a target in that pool, and let one update satisfy

\Delta u_{\star,t}=0 and \Delta u_{j,t}\geq 0 for all j\neq\star . Then

under Equation 11 no competitor’s score increases, so the rank of

m^{\star} cannot worsen; and, if \lambda_{p}>0 , for every competitor m_{j} with

\hat{\sigma}(q,j)>0 and \Delta u_{j,t}>0 , the pairwise margin

\Delta_{\star j,t}(q)=s_{t}(q,m^{\star})-s_{t}(q,m_{j}) strictly increases.

We prove Proposition 1 for the same query and candidate

pool before and after one state update. Scores are sorted in descending

order; numerical rank starts at one, so a smaller rank is better.

The base scores, suppression strength, and ID order used to break ties

are held fixed throughout this comparison.

### S82 · Proof of Proposition 1 .

[原文定位](https://arxiv.org/html/2610.34977v1#A8.2)

Write b_{i}=\hat{\sigma}(q,i)\geq 0 and

\delta_{i}=u_{i,t+1}-u_{i,t} . By assumption, \delta_{\star}=0 and

\delta_{j}\geq 0 for every competitor j . From Equation 11,

s_{t+1}(q,i)-s_{t}(q,i)=-\lambda_{p}b_{i}\delta_{i}.

(20)

Thus the target’s score is unchanged and every competitor’s score is

nonincreasing. Subtracting the competitor’s score from the target’s gives

\Delta_{\star j,t+1}(q)-\Delta_{\star j,t}(q)=\lambda_{p}b_{j}\delta_{j}\geq 0.

(21)

This inequality is strict whenever \lambda_{p}>0 , b_{j}>0 , and

\delta_{j}>0 , proving the pairwise-margin statement.

To establish the ranking statement, let P_{t} be the set of candidates

that precede m^{\star} at step t : their scores are higher, or equal

with their IDs preceding the target under the fixed tie order. Take any

j\notin P_{t} , j\neq\star . If its score is strictly lower than the

target’s, it remains lower because it cannot increase and the target’s

score stays fixed. If the scores are equal, j already loses the tie;

after the update it either has a lower score or still loses the same tie.

Hence no such candidate can enter P_{t+1} , and

P_{t+1}\subseteq P_{t},\qquad r_{t+1}(m^{\star})=1+|P_{t+1}|\leq 1+|P_{t}|=r_{t}(m^{\star}).

(22)

The target’s numerical rank therefore cannot increase, completing the proof.

∎

### S83 · Top- k consequence and scope.

[原文定位](https://arxiv.org/html/2610.34977v1#A8.SS0.SSS0.Px1)

For a fixed budget k , a target already in the top k remains there.

A previously excluded target enters exactly when

|P_{t+1}|<k\leq|P_{t}| . Strict pairwise-margin improvement alone does not

ensure this crossing: competitors may still remain ahead. If

\lambda_{p}=0 , all scores and ranks are unchanged. The result compares two

states on the same query; it does not assert monotonic ranks across

different queries. It also does not cover a changing candidate pool,

base scores, strength, tie order, or an update that suppresses the target

itself. Even under the stated conditions, preserving one target’s access

does not guarantee higher aggregate recall or downstream utility, since

displaced memories may also be useful.

### S84 · Appendix I Prior Systems by What Adapts

[原文定位](https://arxiv.org/html/2610.34977v1#A9)

Table I.1 distinguishes native adaptation from an independently

controlled index intervention in the systems we evaluate as hosts. Persistent access adaptation includes

changes to links, access metadata, or retrieval controls that affect later

queries; it is not exclusive to AMIE. Separate index-only policy means

that learned actions explicitly update persistent access state through

the host’s retrieval interface. “NR” means that this separate

control is not reported in the cited design, not that the system has no index

adaptation. Our contribution is the isolation and plug-in evaluation of this

axis, not its first occurrence.

Table I.1: Native memory and index adaptation mechanisms in the evaluated hosts.

NR: separate index-only policy not reported.

System

Native adaptation target

Persistent access adaptation

Separate index-only policy

BM25

Static sparse retrieval

None

NR

Mem0 (Chhikara et al., 2025)

Fact consolidation

Updated memory records

NR

MemoryOS (Kang et al., 2025)

Tiered memory management

Heat and placement

NR

A-MEM (Xu et al., 2025)

Notes and linked metadata

Links coupled to note evolution

NR

Memory-R2 (Yan et al., 2026a)

Learned memory management

Reasoned insert, update, and delete operations

NR

AMIE

Persistent access weights

Count and semantic suppression

Explicitly isolated
