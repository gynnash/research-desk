---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261207-0900
title: Is trajectory search all you need for agent memory?
source_url: https://www.letta.com/blog/is-search-all-you-need/
source_id: blog-5cb40a02-b9c2-423d-b605-872d5cd9b2ce
collection_original: collection/agent_memory/agent_memory-20261207-0900/items/letta-c22073607e80/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T09:47:14.458098+00:00'
---

# Is trajectory search all you need for agent memory?

作者使用 FrontierMemory 评估智能体能否从过去经验中学习并改善最终任务表现，以比较不同模型与技术的学习效果。

> 原文证据（A1）：We recently introduced FrontierMemory to evaluate how agents learn from past experience to improve on end tasks , enabling comparison of agent learning across models and techniques.

本文比较两种记忆设置：轨迹搜索让智能体搜索本地文件中的历史轨迹；dreaming（睡眠时计算）则向智能体提供从历史轨迹形成的记忆，并移除直接轨迹搜索，以隔离比较两种方式。

> 原文证据（A1）：We use FrontierMemory to compare search versus dreaming \(i.e. sleep-time compute\) : Trajectory search: Agents have access to past trajectories \(in local files\) and are instructed to search them for relevant experience. Dreaming: Agents are given memory formed by dreaming across past trajectories \(with direct trajectory search removed for a clean comparison\).

作者区分了记忆召回与最终任务改善：其称简单的文件式轨迹搜索已使召回基准趋于饱和，但在最终任务改善方面，dreaming 显著优于原始轨迹搜索。

> 原文证据（A1）：While simple file-based trajectory search has saturated recall benchmarks since last year , we find that for end-task improvement, dreaming is a significant improvement over raw trajectory search.

作者报告，使用前沿模型进行 dreaming，相比仅使用轨迹搜索，任务表现最高达到其 1.4 倍，单任务成本最高便宜 1.5 倍；这些是文中报告的最高改善幅度，而非所有设置的统一收益。

> 原文证据（A1）：Dreaming with frontier models is up to 1.4x more performant and up to 1.5x cheaper per task than trajectory search alone.

作者称，在测试时推理投入较低的情况下，搜索相对于既无记忆也无搜索的设置只能带来很小改善，主要原因是智能体在最低推理投入下不知道何时应当搜索；相比之下，使用 dreaming 记忆的智能体即使测试时推理投入很低，也能取得高得多的表现。

> 原文证据（A2）：At lower reasoning levels \(less effort at test time\), search achieves minimal improvement over having no memory or search at all, largely because the agent does not know when to search under minimal reasoning. By contrast, agents with dreamed memory achieve much higher performance even with minimal test-time reasoning.

作者提出，始终驻留上下文的记忆，例如技能描述和顶层 MEMORY.md，不依赖检索就能引导智能体行为，同时还能提示何时检索以及检索什么。

> 原文证据（A2）：Always-in-context memory \(such as skill descriptions and a top-level MEMORY.md \) steers the agent’s behavior without retrieval, and also cues the agent on when to retrieve what.

dreaming 的效果受生成记忆的模型能力制约：作者称较弱模型产生的“坏梦”不如轨迹搜索，并指出 dreaming 仍是未解决的研究问题，当时多数模型在这方面表现不佳。

> 原文证据（A1）：However, since dreaming and self-improvement are still frontier capabilities, trajectory search is better than "bad dreams" produced by weaker models.

> 原文证据（A2）：Dreaming is an unsolved research problem and most models today perform poorly at it.

作者称，Gemini 4 Neon、Fable 5.2 和 Opus 5.5 等前沿模型生成的学习后上下文，即使在任务智能体无法访问历史轨迹时，也能显著改善其成本与表现。

> 原文证据（A2）：Frontier models like Gemini 4 Neon, Fable 5.2, and Opus 5.5, however, generate learned context that substantially improves both cost and performance for the task agent, even with no access to past trajectories.

作者指出，由于有效 dreaming 在学习阶段仍依赖前沿模型，当 dreaming 阶段的计算资源受限时，搜索可能是更实际的选择。

> 原文证据（A2）：Because effective dreaming currently relies on frontier models during learning, search can be more practical today when dream-time compute is constrained.

作者将 dreaming 优于搜索的结论限定为使用合适的智能体运行框架与模型、且将两种机制隔离比较的情形；其同时称，实践中先进的有状态智能体会结合 dreaming 与搜索，以改写自身行为并更有效地搜索过去经验。

> 原文证据（A3）：We compare dreaming and search in isolation, showing that dreaming is more effective for learning and self-improvement when the right harness and model are used. In practice, today’s most advanced stateful agents combine both dreams and search — allowing them to reprogram their behavior and search past experience more effectively.

## 资料来源与阅读范围

- [Is trajectory search all you need for agent memory?](https://www.letta.com/blog/is-search-all-you-need/)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261207-0900/items/letta-c22073607e80/original.md)。
