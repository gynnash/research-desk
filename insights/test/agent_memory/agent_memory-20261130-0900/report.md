---
schema_version: 1
topic: agent_memory
cycle_id: agent_memory-20261130-0900
backend: codex
review_policy: advisory_review
review_status: advisory
simulation: false
production_accepted: false
kind: codex_insight_report
title: 综合研究报告
outcome: ready
---

> TEST：审阅意见随结果保留，尚未正式入库。

# 综合研究报告

AMIE 的抑制动作可能损害之后仍有用的证据，因此反复被检索不能直接等同于应被遗忘。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-4833d8616c65/original.md)：Controlled analyses show that persistent competitor suppression can expose previously unseen evidence, while suppressing repeatedly useful memories creates the complementary failure mode\.

MGMem 不调用生成式模型构建索引，而是以确定性的判别式解析组织跨会话提及，并将原始对话片段返回给回答模型。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-0b77705f52de/original.md)：We propose MGMem, a framework with no generative indexing calls that replaces this step with a deterministic discriminative\-parser pipeline: recurring mentions across sessions are organized into an incidence graph, question mentions are resolved by a subject\-conditioned three\-stage resolver, and raw dialogue episodes are returned to the reader\.

MGMem 的验证范围是英语对话问答，其固定检索预算仍可能漏掉跨会话及时间推理所需证据。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-0b77705f52de/original.md)：Evaluation is on English conversational QA with en\_core\_web\_trf; non\-English and code\-switched settings need dedicated evaluation\. Fixed retrieval budgets can omit evidence for multi\-session and temporal reasoning, and graph operations depend on history size\.

记忆退化研究的预注册主分析中，没有结构统计量在多重检验校正后显著早于准确率下降，但可配对检测较少，不能据此排除所有结构效应。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-068b635c0b31/original.md)：Under the primary PELT analysis, none of the registered structural statistics precedes accuracy decline at the threshold of q&lt;0\.05 \.

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-068b635c0b31/original.md)：However, the small number of paired detections limits statistical power and does not establish that all structural effects are absent\.

PropWorld 实验确认的整库提示失败发生在输入容量边界；该结果不能证明无限增长的记忆普遍造成语义退化。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-068b635c0b31/original.md)：In the GPT run, token accounting anticipates the input\-capacity failure\. This does not show that unbounded memory generally causes semantic degradation\.

SciValidityBench 在四个模型家族上的结果表明，编译科学决策状态相较通用事件图提高了有效动作选择率，增幅为9.2至18.8个百分点。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-14125afdd07c/original.md)：Across four model families, compiled state improves valid\-action selection over Event Graph by 9\.2–18\.8 points\.

## 研究洞察 1

我们推断，保留原文溯源与判断信息能否用于当前决策应分别验证：前者保证能追查证据来源，不能替代对使用条件的判断。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-0b77705f52de/original.md)：Provenance\-preserving: raw episodes are the source of truth; the memory locates them and never substitutes a generated artifact, so every retrieved episode has an audit trail back to specific dialogue turns; this does not guarantee faithful reader generation\.

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-14125afdd07c/original.md)：Scientific memory must recover a true record and determine whether it is licensed for the current decision\.

## 研究洞察 2

我们推断，压缩最终上下文不足以证明记忆系统更快；在需要扩展候选池的设计中，应单独测量检索成本。

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-4833d8616c65/original.md)：Candidate\-pool depth, feedback depth, and answer depth therefore control reach, observation, and context respectively; only in\-pool memories can enter the answer context, and acquiring an expanded pool can incur additional retrieval work\.

- [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-1c7fb07f76b5/original.md)：Compared with SimpleMem, TrawMem\( H=3 \) uses less context under both backbone models and achieves a higher J , but its total time increases because of greater retrieval overhead\.

## 参考资料

- [Adaptive Memory Index Evolution for Agents](https://arxiv.org/abs/2610.34977v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-4833d8616c65/original.md)
- [MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory](https://arxiv.org/abs/2611.33174v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-0b77705f52de/original.md)
- [Semantic Density Does Not Predict Agent-Memory Collapse](https://arxiv.org/abs/2611.33184v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-068b635c0b31/original.md)
- [The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent Memory](https://arxiv.org/abs/2610.34767v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-14125afdd07c/original.md)
- [TrawMem: Reframing Agent Memory as Task-Oriented Role-Adaptive Workspaces](https://arxiv.org/abs/2610.36918v1) · [已采集原文](../../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-1c7fb07f76b5/original.md)
