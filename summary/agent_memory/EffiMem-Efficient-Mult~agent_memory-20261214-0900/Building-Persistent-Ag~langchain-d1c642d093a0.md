---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261214-0900
title: Building Persistent Agents
source_url: https://www.langchain.com/blog/building-persistent-agents
source_id: blog-1e7e2436-55d4-4a29-b353-e06ff9a01258
collection_original: collection/agent_memory/agent_memory-20261214-0900/items/langchain-d1c642d093a0/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-14T15:39:34.132990+00:00'
---

# Building Persistent Agents

作者把智能体记忆定义为随时间获得的信息，其核心作用是将一个会话中学到的内容保存下来，在后续会话中使用。

> 原文证据（A11）：Memory for agents actually works a lot like memory for humans: it's just information learned over time. In the same way that people learn from experience and draw on it the next time something similar comes up, an agent can save what it learns in one session and use it in the next.

作者认为，记忆管理的难点不在于存储，而在于随着记忆增长，决定保留什么，并清理过时或相互矛盾的条目；文件被推荐为一种便于模型读写、人类审阅与审计的载体。

> 原文证据（A13）：Storing memory is the easy part, since the data structure is usually as simple as a file. Files are great because models are very effective at reading and editing files, and the format is easy for humans to review and audit. The hard part is keeping memory useful as it grows, which means deciding what's worth keeping and cleaning up entries that go stale or contradict each other.

作者将 dreaming 描述为一种定时后台维护机制：读取智能体近期执行轨迹，在下一次运行前更新记忆。文中的 GTM Agent 每周运行一次作业，压缩每位销售代表的写作风格笔记。

> 原文证据（A13）：One way to manage this is dreaming , a scheduled background run that reads the agent's recent traces and updates its memory before the next run. GTM Agent's version of this is a weekly job that compacts each rep's style notes.

据作者描述，Deep Agents 将记忆保存为虚拟文件系统中的文件，智能体在工作过程中读取和编辑这些文件。

> 原文证据（A19）：In Deep Agents, memory is stored as files in a virtual filesystem that the agent reads and edits as it works.

Deep Agents 的记忆按作用域区分：用户级记忆保存个人偏好并与其他用户隔离；智能体级记忆跨用户共享；组织级记忆可在智能体之间共享，且通常只读。

> 原文证据（A19）：User-scoped memory holds an individual's preferences, like how they want a report formatted, and stays isolated to them. Agent-scoped memory is shared across every user, so the agent builds up knowledge about its own work with each conversation. Organization-scoped memory , such as company policies, is typically read-only and can be shared across agents.

据作者描述，Deep Agents 支持两种记忆加载路径：预先放入系统提示，或通过虚拟文件系统按需渐进加载。

> 原文证据（A20）：Deep Agents treats memory as first-class and supports loading memory up front in the system prompt, or via progressive disclosure through the virtual filesystem .

在上下文管理方面，Deep Agents 在线程接近上下文上限时进行摘要，并把大型工具输入、输出卸载到文件系统，供智能体按需读回。

> 原文证据（A18）：Deep Agents manages this with two strategies : Summarization when a thread approaches the context limit Context offloading of large tool inputs/outputs to the filesystem, which the agent can read back on demand

我们的区分是：本文的线程摘要与工具结果卸载主要解决当前上下文的容量问题，而记忆解决跨会话复用已学信息的问题；二者可以共同使用文件系统，但不应仅因存储载体相同就视为同一机制。

> 原文证据（A18）：Deep Agents manages this with two strategies : Summarization when a thread approaches the context limit Context offloading of large tool inputs/outputs to the filesystem, which the agent can read back on demand

> 原文证据（A11）：In the same way that people learn from experience and draw on it the next time something similar comes up, an agent can save what it learns in one session and use it in the next.

> 原文证据（A19）：In Deep Agents, memory is stored as files in a virtual filesystem that the agent reads and edits as it works.

作者描述的渐进披露并非启动时装入所有资源：技能先暴露名称和描述，任务匹配后才读取完整流程；工具则先隐藏完整 schema，待模型搜索所需工具后再提供。文件系统支持按需列举、搜索和读取技能及卸载的工具结果。

> 原文证据（A18）：The agent reads each skill's name and description at startup, then reads the full workflow only when a task matches it. Tool search does the same for tools, holding back tool schemas until the model searches for the one it needs. The filesystem scales this approach, since skills and offloaded tool results live as files the agent can list, search, and read on demand.

据作者描述，Managed Agents 根据每次运行的调用者身份，提供由 Context Hub 支撑的持久记忆，并将团队共享的智能体记忆与个人用户记忆分成两个独立层。

> 原文证据（A26）：Because the runtime knows who is calling on every run, Managed Agents lets you opt into durable, Context Hub -backed memory across two independent layers: Agent memory for team-wide conventions everyone benefits from User memory scoped to each user so personal preferences never bleed across teammates

作者提出，可把用户记忆与每晚定时任务结合，针对每个人近期的执行轨迹运行 dreaming，从既往交互中学习；这里描述的是一种可配置的维护方式。

> 原文证据（A26）：Pair user memory with a nightly schedule and your agent can run dreaming over each person's recent traces to learn from previous interactions.

跨界面的连续工作依赖于界面之外的持久状态：作者要求状态与客户端独立，使活动能够在一个界面开始、在另一个界面继续。

> 原文证据（A15）：So the agent's state needs to live outside all of these surfaces to enable an activity to begin in one place and continue in another. This presents architectural challenges \(keeping the persistent state completely independent from the client\), which we address in the infrastructure section below.

据作者描述，Agent Server 将运行进度与待审批事项保存到进程之外；机器故障后可从最后保存的步骤恢复，而不是从头执行，并为持续失败的运行限制重试次数。

> 原文证据（A22）：It saves the agent's progress and any pending approvals outside the running process, so work survives crashes and redeploys. If the machine running the agent goes down, another one picks up the work from the last saved step instead of starting over, and retries are capped so a run that keeps failing does not loop forever.

作者指出，持久智能体的评测不能只检查最终回复：看似合格的答案可能掩盖多余工具调用或高风险捷径，因此需要评估中间步骤与多轮执行路径；此外，记忆和技能的更新会使同一请求在代码未变时也产生不同行为。

> 原文证据（A31）：First, checking only the final reply misses most of what an agent does: an agent can still produce an acceptable answer after burning through unnecessary tool calls or taking a risky shortcut, so you need to evaluate the path it took across intermediate steps and multiple turns. Second, because a persistent agent updates its memory and skills over time, the same request can produce different behavior even without new code changes.

作者建议结合离线回归与在线评估：将生产轨迹、尤其失败轨迹保存为可复用测试集，在提示、技能或代码变化后重跑；在线则持续评价实际轨迹和多轮对话，并按用户、界面或环境分析质量、成本与漂移。

> 原文证据（A31）：Offline evals \(before you ship\). Save production traces, especially failures, as reusable test cases in a dataset . Whenever you change prompts, skills, or code, run the agent against that dataset to verify the fix works and did not break anything that used to pass. Online evals \(in production\). Automated evaluators continuously score live traces and multi-turn conversations as they happen, with metadata tags letting you slice quality and cost by user, surface, or environment so you catch drift as soon as it starts.

作者将延迟结果关联到执行轨迹作为观察闭环的一部分：用户反馈、编辑后的邮件草稿、合并的拉取请求即使数日后才出现，也可以附加到相关轨迹上。

> 原文证据（A29）：LangSmith traces every run across the agent and its subagents, and lets you attach delayed outcomes, like user feedback, an edited email draft, or a merged pull request, even when they arrive days later.

## 资料来源与阅读范围

- [Building Persistent Agents](https://www.langchain.com/blog/building-persistent-agents)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261214-0900/items/langchain-d1c642d093a0/original.md)。
