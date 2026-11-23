---
schema_version: 1
kind: original_snapshot
title: 'Read Boundaries in Agent Memory: Consistency, Completeness, and Repair'
source_id: paper-2ed14cc8-9627-44f7-82c7-cb81c538a129
source: arXiv
authors:
- Qiu, Haoting
- Chen, Qibai
published_at: '2026-11-14'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.19264v1
captured_at: '2026-11-23T08:40:56.776393+00:00'
content_sha256: fd53f1fb90261ecc0d41cdf9c4ef92e99bd7a6f35d4df9977f29b70c123d4cb0
coverage: full_text
research_coverage: full_text
---

# Read Boundaries in Agent Memory: Consistency, Completeness, and Repair

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.19264v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.19264v1)；响应 SHA-256：`4d072d9b872dc28962054b2bfd95a997b599bd62f90e2f8a54c1449a5b41e52e`；抓取时间：2026-11-23T08:40:27.430492+00:00。
- [text/html](https://arxiv.org/html/2611.19264v1)；响应 SHA-256：`1205a4ad663b9f34fec33d865cf80d403e3e046fdd1649fc91968fc6eb573ba1`；抓取时间：2026-11-23T08:40:30.418243+00:00。

## 抽取正文

### S1 · Read Boundaries in Agent Memory: Consistency, Completeness, and Repair

[原文定位](https://arxiv.org/html/2611.19264v1)

Haoting Qiu

Affiliation: Independent Researcher

United States

qiu.haot@northeastern.edu

Qibai Chen

Affiliation: Independent Researcher

United States

qibaic@alumni.cmu.edu

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.19264v1#abstract1)

Agent-memory services assemble evidence through several reads across connections or stores. An update between those reads can pair an assertion with source content from another revision. We protect the complete recall, including enrichment and materialization, and evaluate the resulting evidence and service behavior in Hindsight and Cognee. A 600-run Cognee study compares unprotected recall, a repeated recall, a read/write lock, and optimistic epoch validation under default incremental updates and full rebuilds. At approximately 20 recalls/s, unprotected default updates yield 199 conflicting responses among 12,010 scheduled recalls with spaced writes and 284 among 12,010 with bursts. The lock and epoch validation each deliver complete, compatible evidence for all 24,020 default-update recalls. With default bursts, epoch validation reduces update p95 by 109 ms while adding 290 ms to recall p95 relative to the lock. A separate 160-run incremental-failure study distinguishes mixed revisions from complete new derived content whose canonical source record remains old. Both protected policies refuse service after failure; the first default retry restores all 80 fault runs through native full-rebuild fallback. In Hindsight, a shared PostgreSQL snapshot removes the mismatch in ten controlled pairs, with recall p95 rising from 19 ms to 29 ms. These results identify the read boundary needed for coherent evidence and the publication and recovery conditions governing service after an update fails.

### S3 · Index Terms:

[原文定位](https://arxiv.org/html/2611.19264v1)

agent memory, atomic visibility, read skew, recovery, snapshot isolation, source attribution

### S4 · I Introduction

[原文定位](https://arxiv.org/html/2611.19264v1#S1)

A memory service may return an observation with its supporting source. In one Hindsight execution [1], the observation names Seattle, while resolving its parent identifier returns source text naming a different city. In a Cognee execution [2], an old Seattle/Company X passage appears beside a new San Francisco/Company Y graph assertion. The identifiers link the records, but their contents come from different source revisions. Such a return gives a caller contradictory evidence for citation or audit.

Database isolation addresses incompatible reads [3], [4], yet the application determines which reads share its protection. A transaction on one connection does not cover enrichment on another; a lock released at request entry leaves later graph reads exposed. Protection must span the recall’s first read through materialization of every lazy result. An update failure creates a further boundary: native work can terminate with derived content and its canonical source record in different publication states.

We protect complete recalls without changing the service’s returned evidence. Hindsight connections share one PostgreSQL snapshot. For Cognee, we compare unprotected recall, a repeated recall (Double read), a read/write lock (Gate), and epoch validation (Epoch). Gate excludes writes through materialization; Epoch validates the completed read against a healthy generation. Both preserve an explicit failed state until a successful recovery reopens service.

The evaluation separates compatibility, completeness, freshness, waiting, and failure service. Under default-update load, Gate and Epoch deliver complete, compatible evidence for every scheduled recall, while unprotected recall conflicts in every tested workload run. Their reader and writer delays differ. After incremental failure, native reads can expose either conflicting revisions or complete new content ahead of canonical publication. The protected policies refuse these reads; a default retry recovers through the product’s full-rebuild fallback. A shared snapshot addresses the corresponding cross-connection attribution problem in Hindsight.

The paper contributes:

•

A characterization of attribution failures across PostgreSQL connections and of transient and failed-state publication boundaries across Cognee stores.

•

Implementations of recall-scoped snapshots, whole-call read/write protection, and bounded epoch validation, with update-completion and failure-state handling.

•

A 600-run Cognee comparison and a separate 160-run incremental-failure study, alongside Hindsight measurements, that connect evidence guarantees to availability, reader/writer delay, and actual recovery paths.

### S5 · II-A Source compatibility

[原文定位](https://arxiv.org/html/2611.19264v1#S2.SS1)

A native return is the response assembled by the memory service. Backend and worker receipts identify the versions behind its fields; they are used only to check the response, not to construct it. Let E be a return and E_{\mathrm{cur}}=\pi_{\mathrm{cur}}(E) its items assigned current-state roles. Items explicitly marked as historical are not assigned current-state roles.

History H records operations, known completion order, and source/parent relationships supported by the captured receipts. Let \mathcal{C}(H) contain the dependency-consistent source states allowed by those records. We define compatibility as

C_{1}(E,H)\equiv\exists c\in\mathcal{C}(H)\;\forall e\in\pi_{\mathrm{cur}}(E):\operatorname{explains}(c,e).

(1)

For a raw item, \operatorname{explains}(c,e) requires its bound source revision to agree with c . For a derived item, its recorded parent revision and publication visibility must also agree. For example, binding both Seattle and San Francisco as the current city of one source violates this contract. We evaluate C_{1} on nonempty evidence with resolved bindings; other returns are marked UNKNOWN. Cognee’s checker validates local content relationships within this source scope; it does not reconstruct an atomic commit history across stores. For failed updates, we separately compare the delivered source basis with the observed canonical Data revision. A locally compatible and complete return can differ from that canonical record. This additional observation leaves the compatibility and usable-by-deadline definitions unchanged.

### S6 · II-B Five complementary criteria

[原文定位](https://arxiv.org/html/2611.19264v1#S2.SS2)

Table I separates the questions asked of a repair. Cognee’s completeness contract requires six roles: passage, summary, city and employer graph assertions, and city and employer fact text. A request is usable by deadline when it returns on time, has compatible source bindings, and contains all six. A response missing a role may still answer some questions; this study measures the representation contract, not answer quality.

TABLE I: Criteria used to evaluate a memory-service repair.

Criterion

Question

Measurement

Compatibility

Do the source revisions agree?

C_{1} on bound evidence

Completeness

Are the required roles present?

Six role-presence flags

Freshness

How old is the source basis?

Lag against observed successful-update heads

Waiting

Where is time spent?

Queue, gate, read, and update durations

Failure service

What follows an update failure?

Partial delivery, refusal, and recovery probes

Freshness measures lag against the successful-update heads observed at dispatch and at result materialization. Content can become visible before the update is acknowledged, so negative lag denotes that case. Hindsight’s complete-and-current criterion, C_{2} , combines compatibility, its specified representation coverage, and zero observed source lag.

Service rates count every scheduled request, including errors, queue rejections, timeouts, refusals, and exhausted retries. Delivered-conflict rates instead use only classifiable delivered responses and are undefined when nothing is delivered. Empty responses are UNKNOWN and are included in partial-return totals.

### S7 · III-A Hindsight: one snapshot across connections

[原文定位](https://arxiv.org/html/2611.19264v1#S3.SS1)

Hindsight 0.10.2 retrieves observations before a later query resolves their parent identifiers to source text. A source edit between those stages can change the supporting content. On the tested edit path, the edit plan carries the existing mentioned_at, and the PostgreSQL update leaves that column unchanged. Before/after responses confirm that behavior. Thus the equal mention times in the example cannot order its source revisions.

Our wrapper binds all participating connections to one PostgreSQL view. A read-only Repeatable Read transaction exports a snapshot; each participating read-only transaction imports it before its first query. The exporter stays open through recall completion. PostgreSQL supplies snapshot export/import [5], [6], also used for parallel pg_dump [7]. The wrapper preserves retrieval SQL and parallel acquisitions. A curation check confirms the tested update path: an established snapshot sees the old source and observation, a fresh post-edit read sees the new source without the obsolete observation, and a settled read sees the matching new observation.

### S8 · III-B Cognee: incremental publication and full rebuild

[原文定位](https://arxiv.org/html/2611.19264v1#S3.SS2)

Cognee 1.6.2 combines SQLite, LanceDB, and Ladybug in the tested configuration. One process owns the complete set of stores, which we call the scope. With answer generation disabled, hybrid search returns context, evidence objects, and references. The Python update API defaults chunk_level_diff to True; default requests omit the argument, whereas full-rebuild requests pass False. Cognee also falls back to a full rebuild when an incremental update is not possible; branch logs distinguish incremental execution from fallback.

The publication sequences expose different intermediate states. Full rebuild withdraws representations before re-ingestion and reconstruction finish. Incremental update stages source content, writes new graph/vector content, withdraws replaced chunks, and publishes the canonical Data record. These are separate steps. A hybrid recall may therefore encounter old and new representations during publication, as the example in Fig. 1 shows.

Fig. 1: Cognee’s default update publishes through several stages. The arrows show operation order, not elapsed time. The excerpt is from the second recall in one controlled read-first execution; both passages are in the same returned context. The read-first and write-first schedules sample different stages, rather than delimiting a universal conflict window. Gate and Epoch descriptions refer to the same read-first ordering. The separate failure study injects P1 between new-content writing and chunk withdrawal, and P2 between withdrawal and canonical publication.

For chunks lacking source_content_hash, the checker uses text fingerprints, document identity, acknowledged creation, and parent/source references. Unresolved bindings receive UNKNOWN.

### S9 · III-C Four read policies

[原文定位](https://arxiv.org/html/2611.19264v1#S3.SS3)

Table II summarizes the alternatives. UNPROTECTED is the service’s ordinary recall; the original logs call it NATIVE. DOUBLE READ repeats the whole recall and delivers the second result, without a checker, backoff, or fallback. All four policies use the same first-in, first-out (FIFO) writer queue.

TABLE II: Read policies. All preserve the service’s evidence. Costs include every attempted read.

Policy

Read during an update

Added work or waiting

Unprotected

Collects visible evidence

One call

Double read

Runs the whole recall twice; delivers the second

Two calls if both are attempted

Gate

Existing readers finish; new readers wait

Reader/writer exclusion; readers share access

Epoch

Waits for a stable generation; validates after reading

Retries a crossed update; writer does not wait for read body

GATE uses a writer-preference read/write lock. A reader holds permission through the awaited search and materialization: fully reading any lazy results into the response. A writer holds exclusive permission through the entire update, status/error checks, and relevant outstanding-task checks. Readers can proceed together; a queued writer prevents later readers from entering first.

EPOCH adapts the sequence-counter idea [8]. A short metadata lock protects generation, health, and operation identity. Before mutation, the writer advances to a higher odd generation marked WRITING, then releases the metadata lock. Only the matching successful operation advances to an even READY generation. A reader records a READY generation, collects and materializes the response, and checks again. It accepts only the same healthy even generation. If an update crosses the read, the reader discards the candidate, including any error it carried; a native error under a stable generation is delivered. At most eight attempts fit within the original request deadline. Waiting consumes deadline time, and Epoch never falls back to Gate.

Epoch permits native reads and writes to overlap. The adapter retains Ladybug’s lifecycle guards, which serialize submission against close and drain submitted work. Those guards cover the exercised access path; generation validation does not replace resource-lifetime protection. A fully materialized response remains fixed after validation even if a new update begins before delivery.

### S10 · III-D Failed updates leave the scope DIRTY

[原文定位](https://arxiv.org/html/2611.19264v1#S3.SS4)

Both protected policies keep the scope DIRTY after an admitted mutation fails or its completion is uncertain. Releasing synchronization resources, cancelling an operation, or receiving a late success leaves that state intact. Recalls then receive an explicit refusal. A successful recovery in a newer generation restores READY; admission depends on update status and operation identity, not the offline content checker. Rebuilding the data and reopening the read path are distinct steps.

### S11 · IV-A Systems, workloads, and schedules

[原文定位](https://arxiv.org/html/2611.19264v1#S4.SS1)

The main Cognee evaluation comprises 600 fresh-store runs, with a separate 160-run incremental-failure study (Table III). Each uses one changing source with deterministic extraction and eight-dimensional embeddings. Each update replaces one chunk. The host runs Windows 11 with 16 logical CPUs and 31.2 GiB RAM, Python 3.12.14, LanceDB 0.39.0, Ladybug 0.19.0, and aiosqlite 0.22.1. Benchmark runs execute one at a time, with large offline analysis deferred until timing finishes.

TABLE III: Cognee run design. Each policy/update condition starts from an isolated copy of the same source history.

Experiment

Paired variation

Runs

Controlled

20 histories \times 2 entrance orders \times 2 update modes \times 4 policies

320

Open arrival

10 seeds \times 4 policies \times [read-only + 2 write profiles (spaced, burst) \times 2 modes]

200

Full-rebuild failure (main study)

10 histories \times 4 policies \times [fault/control]; full rebuild

80

Incremental failure (separate study)

10 histories \times 2 sites \times [fault/control] \times 4 policies

160

Controlled read-first (AR) executions pause after the old passage is retrieved and before graph-neighborhood collection. Write-first (AW) executions pause after an acknowledged mutation: nonempty vector deletion for full rebuild, or the first graph/vector mutation in the incremental path. The scheduler releases operations at the publication or waiting event appropriate to each policy. Epoch’s invalidation or stable-generation wait can release a paused writer, avoiding a circular wait for final read completion. A 90-second guard bounds these controlled holds.

Open-arrival runs submit approximately 20 recalls/s with 10% interval jitter over 60 seconds. Policies share arrival lists, four active recall slots, 64 pending slots, one FIFO writer, and ten warmups. Two write profiles differ only in update timing: the spaced profile issues three updates about 21 seconds apart (at 6, 27, and 48 seconds), and the burst profile issues four updates within 0.3 seconds (at 21, 21.1, 21.2, and 21.3 seconds). The read-only workload is run once per policy/seed. Each of the five conditions has 12,010 scheduled recalls per policy across ten seeds.

Recall and update deadlines are 10 and 30 seconds after scheduled arrival, with a 165-second drain bound. Full queues reject immediately; active slots stay occupied until native termination, including after timeout. A monotonic nanosecond clock drives a rechecking wait loop: no request was dispatched early. Actual lateness, scheduled-arrival latency, and enqueue-based latency are all recorded; deadlines are never shifted to excuse a late request.

Failure runs inject one exception after the first completed nonempty vector deletion in a full rebuild. Five recalls probe the state at 0, 1, 2, 4, and 8 seconds after failure. A same-input rebuild starts at 15 seconds, followed by five recovery probes. Controls repeat the schedule without injection. The 15-second delay is an experimental trigger, separate from rebuild duration.

The separate incremental-failure study uses fresh stores and the same four policies and source change. Default requests omit chunk_level_diff. At P1, a one-shot ordinary exception follows acknowledged new graph/vector writes and precedes withdrawal of the nonempty old-chunk set. At P2, it follows that withdrawal and precedes canonical Data publication (Fig. 1). Native error handling and fallback remain active; controls record the same sites without throwing. Each site, condition, and policy has ten histories, giving 160 runs.

Each run observes three stages: after the target update terminates (S0), after a same-input default retry (S1), and after a subsequent explicit full rebuild (S2). Five probes arrive at 0, 1, 2, 4, and 8 seconds after native termination, with a 10-second read deadline. A read-only storage checkpoint follows each probe group and records canonical and derived contents; it is an observer, not a protected service return. R1 and R2 each start at least 15 seconds after the preceding update terminates and after its probes and checkpoint finish. Every run follows this sequence, including controls. The 30-second update deadline and 120-second drain bound preserve task ownership. These sequential interventions measure actual recovery paths; they are not independently initialized recovery arms.

### S12 · IV-B Hindsight measurements

[原文定位](https://arxiv.org/html/2611.19264v1#S4.SS2)

The archived image/report and configuration identify Hindsight’s PostgreSQL 17.11 and its 2–8 connection pool. Ten controlled pairs use four schedules in counts 3/3/2/2: ordinary update, prior supersession, held target derivation, and an intermediate update before held derivation. Twenty natural workloads per condition each complete fifteen writes and at least sixty recalls and run for at least fifteen seconds, within a ninety-second ceiling. These recall streams wait for the previous capture to finish.

Snapshot cost is measured on five no-write pairs, each with five warmups and one hundred measured recalls after consolidation. Native-read time includes the recall and its connection behavior; total-request time also includes exporter handling, mapping, and durable logging. The predeclared cost screen permits a total p95 ratio of at most 1.25 and a client-rate ratio of at least 0.80. These costs are auxiliary to the snapshot correctness result.

### S13 · IV-C Statistical summaries

[原文定位](https://arxiv.org/html/2611.19264v1#S4.SS3)

We compute each workload’s service rates and 95th-percentile latency (p95) before pairing seeds. Confidence intervals (CIs) are descriptive 95% percentile intervals from 10,000 paired cluster resamples: twenty histories within each controlled condition, ten whole runs per workload condition, and ten failure histories with probes nested. Means of run quantiles, pooled counts, and medians are labeled separately. An update-run p95 summarizes only three spaced or four burst writes. Plot bars show medians and interquartile ranges (IQRs), not CIs. Each study froze its execution and analysis plan before its first formal run; all planned policy and mode contrasts are reported. Incremental-failure rates pair ten histories per site and condition, with the five stage probes nested within each history. Its intervals use 10,000 paired-history resamples (seed 2026111302). The supplemental run is reported separately from the original performance comparison.

### S14 · V Results

[原文定位](https://arxiv.org/html/2611.19264v1#S5)

All 600 main-study runs completed. Every one of the 440 default updates executed incrementally without fallback. The full-rebuild group had 560 successful rebuilds and forty injected failures. Each successful update published its target source content.

### S15 · V-A A second recall can still cross a publication window

[原文定位](https://arxiv.org/html/2611.19264v1#S5.SS1)

Double read still returns conflicting evidence during default incremental publication. In all twenty default read-first histories, both the unprotected response and the delivered second response conflict (Table IV). The example in Fig. 1 combines old and new passages, mixed graph assertions, and old facts. Repeating the call therefore did not, by itself, wait out this controlled publication window.

TABLE IV: Controlled recalls: twenty histories per cell. U = usable, X = directly conflicting, P = partial. AR and AW denote read-first and write-first; Full and Default denote full rebuilds and default incremental updates. All primary calls return; schedule counts are not natural frequencies.

Policy

Full

AR

Full

AW

Default

AR

Default

AW

Unprotected

20 X

20 P

20 X

20 U

Double read

20 P

20 P

20 X

20 U

Gate

20 U

20 U

20 U

20 U

Epoch

20 U

20 U

20 U

20 U

Both protected policies return complete evidence. Gate completes the acquired read on the old state before admitting the writer. Epoch discards a crossing candidate, waits for a stable generation, and accepts a new read. Across both update modes, its forty read-first executions discard forty conflicting candidates. Under full rebuild, Double read’s second call becomes compatible but lacks fact roles. In the default write-first schedule, unprotected readers can obtain a complete old response at the chosen first-mutation pause. This observation describes that pause, not every intermediate stage of incremental publication.

### S16 · V-B Default updates trade missing representations for mixed versions

[原文定位](https://arxiv.org/html/2611.19264v1#S5.SS2)

Under open-arrival load, default updates preserve all six roles but can return contradictory versions. Unprotected recall conflicts in every one of its twenty default-update runs: 199 of 12,010 scheduled recalls with spaced writes (1.66%) and 284 of 12,010 with bursts (2.36%). Double read also returns conflicts. Full rebuilds produce partial evidence and caller errors, with no directly conflicting delivery in these workloads. Table V reports these outcomes together with usable service and rejections.

In paired comparisons with full rebuilds, default updates raise the unprotected conflict fraction by 1.66 percentage points (pp), 95% CI [1.57, 1.75], for spaced writes and by 2.36 pp [2.22, 2.56] for bursts. Incremental processing avoids the observed deletion gaps, while phased publication still permits mixed-version returns.

Gate and Epoch each provide complete, compatible responses for all 24,020 scheduled default-update recalls. With full-rebuild bursts, Gate rejects 64 requests in one seed and Epoch serves all requests. Their paired usable-fraction difference is 0.53 pp, 95% CI [0, 1.60]. Unprotected, Gate, and Epoch also serve every read-only request; Double read’s 2,929 read-only rejections show the cost of unconditional extra work at this offered load.

TABLE V: Open-arrival outcomes and work. Every row contains ten runs and 12,010 scheduled recalls; Full and Default denote full rebuilds and default incremental updates. Usable, conflict, partial, error, and rejection counts exhaust those requests in this experiment. UNKNOWN is included in partial. Attempts and discards count native calls, not delivered responses.

Condition

Policy

Usable

Conflict

Partial

Error

Rejected

Calls

Discarded

Read only

Unprotected

12,010

0

0

0

0

12,010

0

Read only

Double read

9,081

0

0

0

2,929

18,162

0

Read only

Gate

12,010

0

0

0

0

12,010

0

Read only

Epoch

12,010

0

0

0

0

12,010

0

Full, spaced

Unprotected

11,685

0

144

181

0

12,010

0

Full, spaced

Double read

8,724

0

116

410

2,760

18,500

0

Full, spaced

Gate

12,010

0

0

0

0

12,010

0

Full, spaced

Epoch

12,010

0

0

0

0

12,063

53

Full, burst

Unprotected

11,541

0

191

278

0

12,010

0

Full, burst

Double read

8,558

0

170

536

2,746

18,528

0

Full, burst

Gate

11,946

0

0

0

64

11,946

0

Full, burst

Epoch

12,010

0

0

0

0

12,147

137

Default, spaced

Unprotected

11,759

199

0

0

52

11,958

0

Default, spaced

Double read

8,746

126

0

0

3,138

17,744

0

Default, spaced

Gate

12,010

0

0

0

0

12,010

0

Default, spaced

Epoch

12,010

0

0

0

0

12,063

53

Default, burst

Unprotected

11,726

284

0

0

0

12,010

0

Default, burst

Double read

8,927

166

0

0

2,917

18,186

0

Default, burst

Gate

12,010

0

0

0

0

12,010

0

Default, burst

Epoch

12,010

0

0

0

0

12,149

139

Fig. 2: Delivered-recall p95 across all 200 open-arrival runs. Jittered points show individual seeds; centered markers and vertical whiskers show the median and IQR. Time starts at scheduled arrival. Queue-rejected requests are excluded from this latency measure but remain in Table V. The logarithmic axis shows both normal service and double-read queue pressure.

### S17 · V-C Epoch shifts cost between readers, writers, and repeated work

[原文定位](https://arxiv.org/html/2611.19264v1#S5.SS3)

Epoch exchanges shorter update tails for longer recall tails under default bursts. Mean run recall-p95 is 1,475 ms for Epoch and 1,185 ms for Gate: a paired increase of 290 ms, 95% CI [48, 562]. Mean run update-p95 is lower by 109 ms [ - 168, - 64]. Epoch lets the writer proceed without waiting for an active read body, but readers may wait for stability and repeat an invalidated call. Thus the shorter update tail comes with a longer recall tail; quantile differences do not identify its individual causes.

For spaced updates, the 95% CI of the recall-tail difference between Epoch and Gate includes zero under both update modes. With full-rebuild bursts, the paired difference is 188 ms, 95% CI [ - 445, 595]; in this condition, Gate also rejects requests. Fig. 2 shows the variation across seeds rather than a single aggregate latency.

Epoch discards 382 candidates under open-arrival load: 53 and 137 for full-rebuild spaced and burst updates, and 53 and 139 for default spaced and burst updates. All were compatible and error-free in the offline checks; they were discarded because publication crossed their reads. This small discard count does not measure prevented errors. The forty discarded controlled conflicts form a separate set. No stable native error or retry-limit exhaustion occurred.

Queueing is part of the protection cost, but also reflects host congestion. In the Gate run with rejections under full-rebuild bursts, the first rejection occurs at 13.809 s, before the first scheduled update at 21 s. Four native recalls occupy the active slots and 64 requests are pending. Later, a selected request scheduled for 18.885 s waits until 23.174 s for a slot, then until 23.745 s for the fourth update to finish, and completes native retrieval at 23.898 s. Its 4.289 s external-queue wait and 0.571 s gate wait are distinct intervals. Gate-blocked readers can occupy active slots and propagate waiting into that queue; this trace also shows why not all congestion can be assigned to a writer lock.

All 240,200 workload requests are accounted for, including 14,606 queue rejections, with zero early dispatches, negative elapsed durations, or read-deadline outcomes. Among returned responses with interpretable source bindings, lag is known for 223,245 and unresolved for 944. No known lag is positive; 231 responses contain content visible before the corresponding update was acknowledged. These observations are relative to successful-update heads. A mixed or unbound response does not acquire a freshness guarantee from this summary.

### S18 · V-D Publication state determines failed-service behavior and recovery

[原文定位](https://arxiv.org/html/2611.19264v1#S5.SS4)

In the main full-rebuild failure experiment, each unprotected policy delivers fifty partial probes after deletion, and each protected policy refuses fifty while DIRTY. All four have zero usable responses at this stage. After the same-input rebuild, each delivers fifty usable probes; no-fault controls remain usable before and after their repeat rebuild.

The incremental-failure study completes all 160 runs, 2,400 probes, and 480 study-update calls. Every target request enters the incremental route. All 80 fault targets reach their designated site and fail through native error handling; all 80 controls finish incrementally. After P1, the checkpoints retain both old and new graph/vector content while canonical Data remains old. After P2, the derived content is new and canonical Data is still old. These states persist through the observed post-termination probes and checkpoint.

TABLE VI: Service after incremental failure, before retry. Each policy/site cell contains ten histories and fifty probes. U = locally usable, X = directly conflicting, R = DIRTY refusal, M = delivered basis differs from the observed canonical Data. U and M can overlap; refusal has no delivered basis.

Site

Policy

U

X

R

M

P1

Unprotected

0

50

0

50

P1

Double read

0

50

0

50

P1

Gate

0

0

50

0

P1

Epoch

0

0

50

0

P2

Unprotected

50

0

0

50

P2

Double read

50

0

0

50

P2

Gate

0

0

50

0

P2

Epoch

0

0

50

0

Unprotected and Double read each deliver fifty conflicting P1 probes. At P2, each delivers fifty locally complete, compatible probes whose source basis differs from canonical Data (Table VI). Gate and Epoch refuse every fault-stage probe. At P1, refusal prevents conflicting delivery; at P2, it withholds coherent new derived content pending successful recovery. Refusal preserves publication-aware admission at the cost of availability while the scope remains DIRTY.

The first default retry restores canonical v1 and all five usable probes in every fault run. All 80 retries take the native full-rebuild fallback with reason chunks_not_tiling; the 80 control retries return unchanged. Thus the request remains default while the successful recovery route is a rebuild. Gate and Epoch reopen through the update-status and operation-identity checks. The prescribed R2 explicitly rebuilds all 160 stores, after which all S2 probes remain usable. It adds no observed content benefit after successful R1. The fixed 15-second trigger, native recovery body, and observer/safety waits remain separate intervals.

This comparison identifies the service contract enforced by the failed-state guard: callers receive an explicit refusal until a successful operation restores publication and service. The underlying content state can be mixed or locally coherent, so compatibility, canonical agreement, and availability must be reported separately.

### S19 · V-E Hindsight snapshots repair the cross-connection attribution

[原文定位](https://arxiv.org/html/2611.19264v1#S5.SS5)

Sharing one PostgreSQL snapshot removes the Hindsight mismatch in all ten controlled pairs: ten unprotected recalls conflict, and none of their snapshot counterparts does. The protected response uses an older compatible view, while a later settled read meets the complete-and-current criterion. Natural workloads yield too few events to compare frequency: one conflict in 2,551 unprotected recalls and none in 2,241 snapshot recalls. The workload-paired mean difference is - 0.397 events per thousand recalls, 95% CI [ - 1.190, 0].

Across five no-write pairs, median native-read p95 rises from 19.09 to 28.97 ms (1.52-fold); total-request p95 rises from 78.51 to 94.27 ms. The median paired total-p95 ratio is 1.206, within the predeclared 1.25 limit, but the one-client recall-rate ratio is 0.790, below the 0.80 screen. The latency condition passes and the client-rate condition does not; the joint screen is therefore unmet. The snapshot supplies a consistent view at the measured request cost. These rates measure one-client completion, not concurrent capacity.

These counts rely on direct source/parent evidence. Fifty-four unprotected and 128 snapshot labels inferred only from publication order are excluded, because discovering an observation after an edit does not establish when it was published. Their unresolved status remains recorded.

### S20 · VI Service Contracts and Deployment Scope

[原文定位](https://arxiv.org/html/2611.19264v1#S6)

Table VII summarizes what each criterion reveals. Snapshots retain a database view, Gate prevents overlapping operations, and Epoch validates a completed read.

TABLE VII: Findings across five criteria. Hindsight and Cognee use different measurement protocols; the table compares protection choices rather than ranking their speed.

Criterion

Hindsight shared snapshot

Cognee comparison

Compatibility

Controlled conflicts: 10/10 unprotected, 0/10 snapshot.

Default-update workloads: 199 spaced and 284 burst conflicts under Unprotected; zero delivered conflicts under Gate/Epoch.

Completeness

All 35 terminal checks per variant meet the complete/current target: ten controlled, twenty natural, five timing runs.

Unprotected full rebuild has 144 spaced and 191 burst partial returns; Gate/Epoch deliver no partial response. Gate also rejects 64 recalls under full-rebuild bursts.

Freshness

A snapshot can preserve the pre-update view.

No positive lag among 223,245 interpretable returns; 944 unresolved. New content can precede acknowledgement.

Waiting/cost

Native-read p95 rises 1.52-fold; client-rate ratio 0.790 against a 0.80 screen.

Default burst, Epoch relative to Gate: recall p95 +290 ms, update p95 - 109 ms; 139 discarded attempts.

Failure service

Failed-update recovery was not evaluated.

Full-rebuild failure leaves partial evidence. Incremental failure leaves mixed revisions or new derived content ahead of canonical publication. Gate/Epoch refuse; rebuilding restores the observed service.

### S21 · Publication-aware service after failure

[原文定位](https://arxiv.org/html/2611.19264v1#S6.SS0.SSS0.Px1)

A failed update can leave partial evidence, mixed revisions, or locally coherent new content ahead of canonical publication. Gate and Epoch enforce a service contract that requires a successful recovery before reopening. A DEGRADED interface could expose available content together with missing roles or publication status if callers can interpret those distinctions. Automatically queuing a rebuild would also require retry and resource-use rules. The tested guard preserves DIRTY until an explicit successful recovery; without that trigger it can persist indefinitely.

### S22 · Build then swap

[原文定位](https://arxiv.org/html/2611.19264v1#S6.SS0.SSS0.Px2)

Building a new generation while serving the old one is another way to protect publication. A hybrid recall would need to retain one generation of all database handles and caches; publication and old-generation reclamation would need coordinated lifetimes. This design adds storage, recovery, and resource-reclamation work. Atomic publication would also need to be paired with a consistent read view across the recall’s stages.

### S23 · Multiple worker processes

[原文定位](https://arxiv.org/html/2611.19264v1#S6.SS0.SSS0.Px3)

Our scope has one owner process. Extending either policy to several workers requires shared generation and health state, participation by every writer and background publisher, and safe backend-resource lifetimes. A shared lock alone would not supply all three. Epoch additionally depends on the stores tolerating the read/write overlap it validates.

### S24 · Experimental scope

[原文定位](https://arxiv.org/html/2611.19264v1#S6.SS0.SSS0.Px4)

The experiments use fixed versions, deterministic extraction and embeddings, and a single changing source. Controlled schedules establish possible executions; their repetitions are not independent semantic tasks or incident-rate samples. Fault coverage comprises the full-rebuild deletion site and two incremental publication sites, using ordinary exceptions rather than process crashes. Six-role coverage is a service contract rather than downstream answer quality. Neither policy repairs pre-existing inconsistency or guarantees freshness until later consumption. The CIs describe the sampled histories and workloads; update-run tail estimates use three or four writes. The desktop host had 1.71 GiB available memory in a pre-run snapshot, so hardware capacity should not be read as a dedicated-memory reservation; the cause of an early congestion episode is unmeasured. Hindsight’s exact contemporaneous hardware and Python/asyncpg microversions are unavailable, which limits reproduction of its auxiliary cost measurements. We did not test its serial single-connection Repeatable Read alternative, exhaustive cancellation/import failure, multi-owner safety, or downstream model behavior.

### S25 · Data availability

[原文定位](https://arxiv.org/html/2611.19264v1#S6.SS0.SSS0.Px5)

Code and data are available at https://github.com/hyauu/read-boundaries-artifact.

### S26 · VII Related Work

[原文定位](https://arxiv.org/html/2611.19264v1#S7)

Read skew and snapshot isolation have established database definitions [3]. RAMP provides atomic visibility across partitions through transaction metadata and versioned retrieval [4]. PostgreSQL synchronizes views across connections [5]–[7]; sequence counters detect reads that cross a write while requiring separate resource-lifetime protection [8]. We locate the operation boundaries at which these existing ideas apply in working memory services and measure the tradeoffs of protecting them. Elle’s reconstruction of dependencies from observations [9] motivates separating direct source bindings from uncertain publication order.

Agent-memory work addresses related guarantees at different layers. MemTX v2 defines middleware with belief admission, action gating, and read-visibility levels: committed-read excludes staged records, and dependency-stability checks can reject records with ancestors pending revocation [10]. MemTxn combines source-supported update admission, temporal version selection, and recovery of application-visible state [11]. Khan studies verified concurrency-anomaly detection and prevention under deterministic-generation semantics [12]. SemIso specifies resource bindings and compatibility for durable AI workflow continuation [13]. We examine evidence collected by existing Hindsight and Cognee read paths and measure how protecting those calls changes service behavior. End-to-end model performance of these frameworks is outside this comparison.

### S27 · VIII Conclusion

[原文定位](https://arxiv.org/html/2611.19264v1#S8)

Whole-recall protection preserves the relationship between returned evidence and its source revision across the tested memory-service boundaries. Hindsight’s shared snapshot gives participating connections one view. In Cognee, Gate and Epoch deliver complete, compatible evidence throughout the measured default-update workloads, with distinct reader and writer costs. Incremental failures expose a further separation: derived content can be coherent even when canonical publication has not completed. The failed-state guard makes that boundary explicit to callers, and the native rebuild path restores publication and service. Read consistency, publication agreement, and recovery admission together determine what a caller can rely on after an update.

### S28 · AI Use Statement

[原文定位](https://arxiv.org/html/2611.19264v1#Sx1)

AI tools were used for implementation, analysis, and manuscript polishing.

### S29 · References

[原文定位](https://arxiv.org/html/2611.19264v1#bib)

[1]

Vectorize, “Hindsight 0.10.2,” https://github.com/vectorize-io/hindsight/tree/9269b88417ed263e5a8350f2e416ca2b322756b1, 2026.

[2]

Cognee, “Cognee 1.6.2,” https://github.com/topoteretes/cognee/tree/ba3631f2ed363a6ea50d649c34c56885af6b36fe, 2026.

[3]

H. Berenson, P. A. Bernstein, J. Gray, J. Melton, E. J. O’Neil, and P. E. O’Neil, “A critique of ANSI SQL isolation levels,” in Proc. ACM SIGMOD, 1995, pp. 1–10.

[4]

P. Bailis, A. Fekete, A. Ghodsi, J. M. Hellerstein, and I. Stoica, “Scalable atomic visibility with RAMP transactions,” in Proc. ACM SIGMOD, 2014, pp. 27–38.

[5]

PostgreSQL Global Development Group, “PostgreSQL 17: Snapshot Synchronization Functions,” https://www.postgresql.org/docs/17/functions-admin.html#FUNCTIONS-SNAPSHOT-SYNCHRONIZATION, accessed Oct. 17, 2026.

[6]

PostgreSQL Global Development Group, “PostgreSQL 17: SET TRANSACTION,” https://www.postgresql.org/docs/17/sql-set-transaction.html, accessed Oct. 17, 2026.

[7]

PostgreSQL Global Development Group, “PostgreSQL 17: pg_dump,” https://www.postgresql.org/docs/17/app-pgdump.html, accessed Oct. 17, 2026.

[8]

The Linux Kernel Community, “Sequence counters and sequential locks,” https://www.kernel.org/doc/html/latest/locking/seqlock.html, accessed Oct. 17, 2026.

[9]

K. Kingsbury and P. Alvaro, “Elle: Inferring isolation anomalies from experimental observations,” Proc. VLDB Endow., vol. 14, no. 3, pp. 268–280, 2021.

[10]

X. Li, Y. Wang, H. Lu, Z. Chen, M. Li, P. Song, M. Zheng, and T. Cai, “MemTX: Transactional belief commit for stateful agent memory,” arXiv:2607.23929v2, 2026.

[11]

H. Cui, Z. Tang, Z. Yao, F. Meng, Q. Ma, and W. Jia, “MemTxn: A transaction boundary for source-supported updates and complete-state recovery in agent memory,” arXiv:2607.27834v1, 2026.

[12]

S. Khan, “Verified detection and prevention of concurrency anomalies in multi-agent large language model systems,” arXiv:2606.17182v1, 2026.

[13]

B. Mozafari, “BEGIN AI TRANSACTION: Semantic isolation for durable AI workflows,” arXiv:2608.05412v1, 2026.
