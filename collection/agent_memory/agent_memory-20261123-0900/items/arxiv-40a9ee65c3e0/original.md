---
schema_version: 1
kind: original_snapshot
title: 'Let Them Sleep: Recursive Self-Pruning Memory for Long-Horizon LLM Agents'
source_id: paper-3e31bcb9-1548-40f1-a19f-d13854cca1ba
source: arXiv
authors:
- Chauhan, Kargi
- Nur, Sadiba Nusrat
- Revankar, Pratibha
- Montgomery, Kyle
- Wang, Chenguang
published_at: '2026-10-18'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2610.25561v1
captured_at: '2026-11-23T08:40:59.072214+00:00'
content_sha256: f71d9ce5ef5c36dd37175eedfaef557751fac30d4f9a00af02156e75092fac76
coverage: full_text
research_coverage: full_text
---

# Let Them Sleep: Recursive Self-Pruning Memory for Long-Horizon LLM Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2610.25561v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2610.25561v1)；响应 SHA-256：`a7b84558d9600b9006bba1ffc476565606b9276562d20c947e1612a428e84453`；抓取时间：2026-11-23T08:40:39.466836+00:00。
- [text/html](https://arxiv.org/html/2610.25561v1)；响应 SHA-256：`4a2f0f18608d984775765ff478750ffb64e04d39ae7ab7831290d4123f143c98`；抓取时间：2026-11-23T08:40:42.615337+00:00。

## 抽取正文

### S1 · Let Them Sleep: Recursive Self-Pruning Memory for Long-Horizon LLM Agents

[原文定位](https://arxiv.org/html/2610.25561v1)

Kargi Chauhan

Affiliation: Pratibha Revankar

Affiliation: Sadiba Nusrat Nur

Affiliation: Kyle Montgomery

Affiliation: Chenguang Wang

Affiliation: University of California, Santa Cruz

### S2 · Abstract

[原文定位](https://arxiv.org/html/2610.25561v1#abstract1)

Agents that run for a long time have a memory problem, and it is not the one

most systems optimize for. Storing every trace and retrieving the nearest

neighbors works early and quietly stops working later: the store fills up with

failures the agent then repeats, and with facts that were true fifty turns ago.

RSPM (Recursive Self-Pruning Memory) borrows the fix biology already found. At

intervals the agent sleeps. It clusters its recent failures, distills each

cluster into a short rule, and deletes the raw episodes it just learned from.

Rules decay unless something reinforces them, and rules that recur across many

contexts get promoted into general ones. We tested this on three settings with

little in common: 19,008 SWE-bench issues, temporal consistency across 12

conversational benchmarks, and long-horizon QA on LoCoMo. Performance rose by

7.6 to 11.9 points in each. More interestingly, three separately tuned

experiments landed on nearly the same equilibrium, roughly 93% fewer retry

loops and roughly 30% less stored memory, which suggests that knowing what to

forget is a general property of agent memory rather than a benchmark-specific

trick.

### S3 · 1 Memory debt

[原文定位](https://arxiv.org/html/2610.25561v1#S1)

Long-running agents are now common. One works through GitHub issues at

SWE-bench scale (Jimenez et al., 2024), another holds a conversation across

thirty sessions, another answers questions pointing back to an arbitrary turn

in dialogues of several hundred turns (Maharana et al., 2024). The usual design

assumption is that memory should only grow: keep every trace, retrieve the

closest matches (Lewis et al., 2020). Closest cousins either page memory across

tiers (Packer et al., 2023), decay unused traces (Zhong et al., 2024),

or store lessons alongside experience rather than in place of

it (Shinn et al., 2023; Wang et al., 2024)—none consolidate then delete.

In our experiments, the grow-only assumption broke down the same way in every

domain.

The store bloats first, since entries accumulate linearly while the useful

capacity of top- k retrieval does not, so a naive conversational baseline ends

up holding 675 entries and surfacing five. Then the agent starts repeating

itself: a failed approach is stored verbatim, looks relevant later, and gets

tried again. We measure these retry loops at 5.9% to 6.7% of all attempts, in

software engineering and in QA alike. Finally, the store goes stale. A note

about a deprecated API, or a preference the user changed forty turns ago, still

carries full weight, and baseline accuracy slides from about 70% to about 58%

as a conversation runs past 100 turns. Biology settled this long ago: during

slow-wave sleep the hippocampus replays recent episodes while the neocortex

extracts the pattern, so the episode goes and the lesson

stays (Stickgold, 2005; McClelland et al., 1995), and whatever is

not consolidated decays on the Ebbinghaus

curve (Ebbinghaus, 1885). RSPM writes those two observations down

as an algorithm.

### S4 · 2 How RSPM works

[原文定位](https://arxiv.org/html/2610.25561v1#S2)

RSPM wraps an ordinary retrieval-augmented agent with three mechanisms

(Figure 1). Sleep cycles fire every S tasks ( S{=}10 )

and whenever the recent failure rate spikes. A cycle groups the recent

failures, turns each group into one compact constraint, then deletes the

episodes that produced it, so consolidation is paid for by pruning rather than

added on top of it. Temporal decay gives each unit of knowledge a

half-life, P_{\text{eff}}(t)=P_{0}\cdot\delta^{\lfloor(t-t_{0})/W\rfloor} ,

and retires it below a threshold, so old lessons have to be re-earned.

Promotion lifts a constraint from instance level to category level

once it holds in three contexts, and to universal once it holds in five.

Figure 1: One sleep cycle. Raw episodes are clustered, compressed into a single

rule, and then deleted (dashed arrow back to the store). Surviving rules are

promoted upward when they generalize and decay away when nothing reinforces

them.

### S5 · 3 What happened in three domains

[原文定位](https://arxiv.org/html/2610.25561v1#S3)

We instantiated RSPM three times, each with its own notion of what makes an

entry prunable: failure clustering, temporal supersession, and failure

association.

Software engineering. On a difficulty-calibrated simulation over the

SWE-bench splits (Jimenez et al., 2024), the solve rate on Full moves from

40.0% to 49.1%, a gain of 9.1 points ( p{=}0.0003 over 10 seeds). The gain

is not uniform. It grows with difficulty, from 5.4 points on issues rated under

15 minutes to 13.2 on issues rated over four hours, which is what we would

expect if consolidation matters most under pressure. At 19,008 issues the

hierarchy yields 3,438 repo-specific constraints, 24 error-class rules and 18

universal ones, on 30.6% fewer stored entries than the baseline.

Temporal consistency. Across 12 benchmarks and 1,363 items, RSPM

with an LLM conflict detector reaches 92.5% temporal consistency. It beats

naive RAG at 80.6%, which we expected, and it also beats an oracle given

ground-truth conflict labels at 88.4%, which we did not. The oracle throws out

any document containing a superseded value, including the one announcing the

update, while the LLM detector reads the query first. The other surprise is

negative: keyword detection scores 79.5%, slightly worse than doing nothing.

Long-horizon QA. On LoCoMo-10 (Maharana et al., 2024) (154 QA pairs per

conversation, 3,850 evaluations) RSPM reaches 72.8% accuracy, 7.6 points

over baseline RAG ( p{=}0.0042 ). The aggregate understates it: every baseline

decays as the conversation lengthens while RSPM does not, and its memory curve

flattens near 472 entries against 675. Ablating the sleep cycle costs more than

ablating anything else.

### S6 · 4 What we take from this

[原文定位](https://arxiv.org/html/2610.25561v1#S4)

Pruning turned out to matter as much as retrieval. In all three settings, a

smaller curated memory beat a larger uncurated one, and the sleep cycle was the

mechanism we could least afford to lose. The convergence in the results is the part we find hardest to explain away: the

three studies were built at different times, on different data, with separately

tuned hyperparameters, none aimed at matching the others, yet they land on the

same two numbers. We read that as an equilibrium of the mechanism rather than

an artifact of tuning, and would like to be argued with on the point.

Forgetting also has a failure mode, and it is instructive. On one LoCoMo

conversation with a 35% natural error rate, RSPM triggered 21 sleep cycles,

pruned 43% of the store, and finished 19.5 points below baseline. Study 2

shows the same shape, with proactive archival hurting on datasets whose

questions ask about historical states. Both share an assumption we made too

casually, that a memory involved in a failure caused it. That holds when the

memory is stale and breaks when the task is simply hard.

### S7 · References

[原文定位](https://arxiv.org/html/2610.25561v1#bib)

Ebbinghaus (1885)

H. Ebbinghaus

Über das gedächtnis: untersuchungen zur experimentellen psychologie.

Duncker & Humblot, Leipzig.

Cited by: §1.

Jimenez et al. (2024)

C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, and K. Narasimhan

SWE-bench: can language models resolve real-world GitHub issues?.

In International Conference on Learning Representations (ICLR),

Cited by: §1,

§3.

Lewis et al. (2020)

P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, and D. Kiela

Retrieval-augmented generation for knowledge-intensive NLP tasks.

In Advances in Neural Information Processing Systems (NeurIPS),

Cited by: §1.

Maharana et al. (2024)

A. Maharana, D. Lee, S. Tulyakov, M. Bansal, F. Barbieri, and Y. Fang

Evaluating very long-term conversational memory of LLM agents.

In Proceedings of the 62nd Annual Meeting of the Association for

Computational Linguistics (Volume 1: Long Papers),

pp. 13851–13870.

External Links: Document

Cited by: §1,

§3.

McClelland et al. (1995)

J. L. McClelland, B. L. McNaughton, and R. C. O’Reilly

Why there are complementary learning systems in the hippocampus and neocortex: insights from the successes and failures of connectionist models of learning and memory.

Psychological Review 102 (3), pp. 419–457.

External Links: Document

Cited by: §1.

Packer et al. (2023)

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez

MemGPT: towards LLMs as operating systems.

arXiv preprint arXiv:2310.08560.

External Links: 2310.08560

Cited by: §1.

Shinn et al. (2023)

N. Shinn, F. Cassano, E. Berman, A. Gopinath, K. Narasimhan, and S. Yao

Reflexion: language agents with verbal reinforcement learning.

In Advances in Neural Information Processing Systems (NeurIPS),

Cited by: §1.

Stickgold (2005)

R. Stickgold

Sleep-dependent memory consolidation.

Nature 437 (7063), pp. 1272–1278.

External Links: Document

Cited by: §1.

Wang et al. (2024)

G. Wang, Y. Xie, Y. Jiang, A. Mandlekar, C. Xiao, Y. Zhu, L. Fan, and A. Anandkumar

Voyager: an open-ended embodied agent with large language models.

Transactions on Machine Learning Research (TMLR).

Cited by: §1.

Zhong et al. (2024)

W. Zhong, L. Guo, Q. Gao, H. Ye, and Y. Wang

MemoryBank: enhancing large language models with long-term memory.

In Proceedings of the AAAI Conference on Artificial Intelligence (AAAI),

pp. 19724–19731.

Cited by: §1.
