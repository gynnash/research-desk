---
schema_version: 1
kind: original_snapshot
title: Better Agent Memory Starts Before Retrieval
source_id: blog-fdbdc802-8e2f-47d6-9a8c-291be85b10ad
source: Hugging Face Blog
authors: []
published_at: '2026-12-17'
source_version: null
topics:
- agent_memory
source_url: https://huggingface.co/blog/adaptionlabs/better-agent-memory-starts-before-retrieval
captured_at: '2026-12-21T07:16:08.936092+00:00'
content_sha256: 90239ae1b9ec5cfcebe81b4f98ca07c344c50f161666510454f27c5c6e271222
coverage: full_text
research_coverage: full_text
---

# Better Agent Memory Starts Before Retrieval

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://huggingface.co/blog/adaptionlabs/better-agent-memory-starts-before-retrieval)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。

## 获取记录

- [text/html](https://huggingface.co/blog/adaptionlabs/better-agent-memory-starts-before-retrieval)；响应 SHA-256：`39b910a95c94998def09100e3202e3e1f4a6b426e64227a47cabe95aa75a31df`；抓取时间：2026-12-21T07:07:50.716572+00:00。

## 抽取正文

> 以下仅按句子整理阅读段落；精确原文与内容散列保留在不可变归档检查点。

Back to Articles Better Agent Memory Starts Before Retrieval Community Article Published December 17, 2026 Upvote 9 +3 Bargav Jagatha bargav025 Follow adaptionlabs Sudip Roy sudip-adaption Follow adaptionlabs Brittnee Anderson brittnee Follow adaptionlabs A useful agent remembers across conversations, not just within them. What a user explained last week should still shape the answer it gives today, and that continuity is worth more the longer the relationship runs. It is also where the cost hides. The simplest way to carry the past forward is to keep resending it, feeding prior turns and prior sessions back to the model so nothing is forgotten.

But that history only grows. The tokens spent on a single turn come to track how long the agent has known the user rather than how hard the current question is. Latency and inference cost climb with the length of the relationship, so the users who engage the most, the ones a product most wants to keep, become the most expensive and the slowest to serve. The tokens also buy less than they appear to. Most of what an agent has seen has nothing to do with the next question, so each turn asks the model to find a shrinking fraction of signal in a growing volume of text. Past a certain length, more context stops improving the answer. You continue paying for every token even as the marginal value of that context falls.

Why agent memory fails at write time, not retrieval The standard response is memory. Distill what matters from each conversation so it carries forward without carrying every token forward. Retrieval is often treated as the central optimization problem: given a large collection of memories, how do you find the right ones at inference time? We started from a different hypothesis. Perhaps retrieval isn't the primary bottleneck. The bottleneck is what gets written into memory in the first place. Retrieval can only search memories that exist. If important information is never extracted, no retrieval strategy can recover it later. Conversely, if memory captures the right information up front, retrieval becomes a much simpler problem.

The highest-leverage optimization happens at write time, when information is extracted into memory rather than searched for. Narrative vs atomic memory: how to structure agent memory Not all knowledge should be stored the same way. Some of it is narrative. An account switched from monthly to annual billing after a new VP consolidated its vendors, and the value is in the reasoning, not the switch itself. Some of it is atomic. A renewal date of March 31, a contract worth $240,000, a hard requirement that customer data stay in the EU. Forcing both into a single representation always cost us something: rich summaries lost the precise figures, and bare facts lost the context that made them matter.

So we stopped choosing. Our memory system writes in two forms. Narrative memories preserve causal context, the reasoning behind a decision or a change. Atomic memories preserve exact facts, the kind that has to survive verbatim. Retrieval draws on whichever the question needs. Memory also has to change without losing its past. Deleting or overwriting an old value discards the context that often explains a later decision, so we default to appending. When something genuinely evolves, a renewal date that slips, the primary contact on an account, a security requirement that tightens, we add the new state and mark what it superseded, so retrieval can favor what is true now while the earlier version stays on record.

We expected to need more structure than that, knowledge graphs included, and found we didn't. With the two representations in place, improving what we wrote mattered more than improving how we searched it. Agent memory benchmarks: LongMemEval, LoCoMo, and BEAM We evaluated on LongMemEval, LoCoMo, and BEAM, all multi-session benchmarks, against two baselines. The first is full-history inference: put the whole conversation in the prompt and let the model find what matters. It is the brute-force alternative to memory, and it only runs while the history fits, so we use it as a reference on LongMemEval but not on long conversations like BEAM. The second is our own evaluation of Mem0 OSS , run under the same per-benchmark answering model and evaluation harness as our system.

Extraction and judging use the same model throughout, with judge prompts matching Mem0’s. Holding these fixed makes the comparison more attributable to the memory system itself. Even where it fits, full history is not the ceiling you might expect. On LongMemEval it scored 60.6% against our 90.6% with the same model, while we processed a fraction of the context. Having every fact in the prompt is not the same as using it, and a focused memory beat the whole conversation. Across benchmarks, the answering model processed far less: 97% fewer tokens on long conversations, 57% fewer on standard ones, with mean latency down 45% and p95 down 67% on long conversations.

Memory breaks the link between history length and answer cost Cost of answering relative to full-history inference (=100), same answering model. Long conversations are ~ BEAM (100K) haystacks; standard conversations are LongMemEval (~5K) Against our Mem0 OSS baseline, the gains were in accuracy. On LongMemEval we scored 90.6 against 71.6, on LoCoMo 88.2 against 82.2, and on BEAM 61.3 against 39.7. Accuracy on three multi-session memory benchmarks: our system versus our own reproduction of Mem0 OSS, run under the same evaluation harness. The largest gains appeared in knowledge updates and preference retention, categories that depend heavily on what the system chooses to preserve and how it represents the current state.

Knowledge-update accuracy improved from 75.6% to 94.9%, and preference retention from 76.7% to 96.7%. These results pointed us toward a problem upstream of retrieval. The information had been shared, but it still needed to be represented precisely enough to remain useful sessions later. Memory should reduce context Long context is a brute-force way to preserve experience. Adaptive memory offers a different trade-off: spend a small amount once to shape what was learned, then reuse it without repeatedly processing the full history. Our results suggest that matching full-history performance does not require full-history inference. The largest gains came not from retrieving more, but from writing better representations of what mattered.

An agent should become more useful the longer it knows you, not slower and more expensive. Source: https://adaptionlabs.ai/blog/agent-memory-write-time By Bargav Jagatha , Member of Technical Staff, & Sudip Roy , Co-founder & CTO
