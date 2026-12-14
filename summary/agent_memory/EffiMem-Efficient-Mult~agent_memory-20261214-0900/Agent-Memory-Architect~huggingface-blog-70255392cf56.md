---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261214-0900
title: 'Agent Memory Architecture: Building Cross-Session Memory with MemOS'
source_url: https://huggingface.co/blog/MemTensor/agent-memory-architecture-building-cross-session-m
source_id: blog-32a2b322-c7f1-4c92-b4e9-a8f6dd3e6f69
collection_original: collection/agent_memory/agent_memory-20261214-0900/items/huggingface-blog-70255392cf56/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-14T15:46:49.091166+00:00'
---

# Agent Memory Architecture: Building Cross-Session Memory with MemOS

作者将持久偏好与单次任务指令分开处理：应用把检索出的偏好与当前请求结合，并自行执行默认值与例外规则；单次邮件发送请求应留在当前任务上下文中，不应保存为新的默认偏好。

> 原文证据（A2）：Your application can combine a retrieved preference with the current request and apply its own rules for defaults and exceptions.

> 原文证据（A4）：Keep the one-report email request in the current task context, and make sure it is not saved as a new default.

作者介绍的 MemOS v2.0 开源架构将记忆处理拆分为多个组件：MemReader 将输入处理为可存储的记忆项，MemCube 承载记忆模块，MemScheduler 协调后台存储和索引，MemChat 协调检索、生成与新记忆存储，MemFeedback 处理自然语言修正、添加和替换。文章明确区分了这些开源组件与后续示例使用的 Cloud API。

> 原文证据（A2）：The MemOS v2.0 open-source architecture separates memory processing into components coordinated by handlers: Component Role in the open-source architecture MemReader Processes inputs into memory items that can be stored. MemCube Holds memory modules for users and application scenarios. MemScheduler Coordinates background processing, including storage and indexing. MemChat Coordinates memory retrieval, response generation, and storage of new memories. MemFeedback Processes natural-language corrections, additions, and replacements.

> 原文证据（A2）：The components above belong to the open-source framework; the reporting workflow below uses Cloud APIs.

作者描述的写入流程通过 Add Message API 提交消息，典型请求包含 user\_id、conversation\_id，以及带角色和内容的 messages 数组；系统从中提取事实、偏好等记忆，并检查新信息与已有记忆的重复或冲突。

> 原文证据（A3）：Send the user’s messages to the Add Message API . A typical request includes a user\_id , a conversation\_id , and a messages array containing each message’s role and content. MemOS extracts memories, including facts and preferences, and checks new information for duplication or conflicts with existing memories.

作者描述的跨会话读取流程是在新会话中使用相同 user\_id，按任务查询 Search Memory API，再将相关记忆与当前请求一起传给模型；检索结合语义、关键词、排序和过滤，默认包含事实与偏好记忆。

> 原文证据（A3）：When the user starts another conversation, call the Search Memory API with the same user\_id and a query about the task. For a weekly report, the application can search for the user’s current delivery preference and pass the relevant result to the model alongside the current request. Search combines semantic and keyword retrieval with ranking and filters. Fact and preference memories are included by default, so the assistant can retrieve a delivery preference without reconstructing it from earlier conversations.

作者要求跨会话保持用户 ID 稳定，同时为每次交互使用独立的会话 ID；搜索中提供 conversation\_id 会提高该会话记忆的权重，但不会排除用户历史记忆。

> 原文证据（A3）：Keep the user ID stable across conversations, with a separate conversation ID for each interaction. When you include conversation\_id in a search, MemOS gives memories from that conversation greater weight while still allowing the user’s historical memories to be retrieved.

作者将多用户记忆隔离的一部分责任放在应用后端：用户和智能体的记忆边界帮助确定检索范围，而后端应从已认证账户确定 user\_id，并执行应用所需的权限控制。

> 原文证据（A3）：For applications serving multiple users, user and agent memory boundaries help determine whose information is retrieved. Your backend should select the user ID from the authenticated account and enforce the permissions appropriate to your application.

作者称，新增消息可以触发对冲突记忆的更新；当应用已知目标记录时，也可以通过 Update Memory 和 memory\_id 直接修改已有记忆的内容或标题。

> 原文证据（A4）：When the user says, “Use Slack for future weekly reports,” MemOS can process the new information as messages are added and update conflicting memories.

> 原文证据（A4）：If your application knows which record needs editing, use Update Memory with its memory\_id . You can change the content or title of an existing memory, including a preference.

对于会话中的修正，作者描述了无需用户查找记忆 ID 的反馈路径：提交 user\_id、conversation\_id 和 feedback\_content，由 MemOS 结合反馈与会话上下文定位相关记忆并应用修正。

> 原文证据（A4）：For a correction made in conversation, submit natural-language feedback with user\_id , conversation\_id , and feedback\_content . MemOS uses the feedback and conversation context to locate relevant memories and apply the correction, so the user does not need to find a memory ID.

作者称 MemOS Cloud 的时间感知机制会保留变化信息的历史版本，并在检索时使用时间线索，以区分当前偏好与过去的默认值；导入历史会话时可提供 chat\_time 保留原始时间。

> 原文证据（A4）：MemOS Cloud’s time awareness keeps historical versions of information that changes and uses time clues during retrieval. “Where should this week’s report go?” calls for the current preference; “What was my previous default?” calls for an earlier one.

> 原文证据（A5）：When importing historical conversations, you can provide chat\_time to preserve the original timing.

作者说明 MemOS Cloud 默认异步处理新增消息：初始阶段让近期消息可检索，后续细化在后台继续，并可通过 task\_id 查询处理状态。因此，如果用户改完偏好立即开始下一任务，应用应在处理期间把最新指令保留在当前上下文；需要等待处理结束的工作流也可采用同步写入模式。

> 原文证据（A5）：MemOS Cloud processes added messages asynchronously by default . An initial processing stage makes recent messages available for retrieval, while further refinement continues in the background. You can use the returned task\_id with the task-status API to follow processing through completion. If a user changes a preference and starts another task right away, keep the latest instruction in the current context while memory processing continues. For workflows that need to wait for message processing to finish, you can also use synchronous mode when adding messages.

作者区分了删除指定记忆和清空用户记忆：Delete Memory 接收 memory\_ids 时删除选定记录，接收 user\_id 时清空当前项目内该用户的记忆；仅遗忘报告投递偏好应定位并删除相关记录，随后再次搜索检查结果。

> 原文证据（A5）：Use Delete Memory with memory\_ids to remove selected memories, or with user\_id to clear a user’s memories within the current project. To forget only the report-delivery preference, identify and delete the relevant memories. Clearing all memories for the user is a separate operation. After deletion, search again to check the result.

作者指出，遗忘操作还需覆盖应用保留的摘要或源会话，并按用户请求的范围处理这些记录，否则后续导入可能重新创建已删除的偏好。

> 原文证据（A5）：If your application also retains summaries or source conversations, handle those records according to the request’s scope so a later import does not recreate the deleted preference.

作者的研究框架区分三类记忆：模型外、可检索和更新的明文记忆；KV cache 等运行时状态构成的激活记忆；模型权重中的参数记忆。对于用户可能修改或删除的偏好，作者建议以外部记忆作为起点，因为修改保存的信息不需要重新训练模型。

> 原文证据（A6）：Our research framework describes three forms of memory: Plaintext memory stores information outside the model, where it can be retrieved and updated. Activation memory holds runtime states, such as KV caches. Parametric memory holds knowledge in model weights.

> 原文证据（A6）：For a preference that users may change or delete, external memory is a practical starting point: your application can update the saved information without retraining the model.

作者还描述了不同于偏好记录检索的缓存复用能力：MemCube 将记忆内容与元数据组织在一起，而开源 KV-cache 模块支持在推理期间复用缓存上下文。

> 原文证据（A6）：MemCube brings memory content and metadata together so memory can be organized and managed. The open-source KV-cache module supports reuse of cached context during inference.

作者提出的端到端检查覆盖跨会话保存与读取、默认偏好更新、单次例外不污染后续默认值、跨用户隐私隔离，以及删除后不再检索到记录；这些在原文中是建议执行的测试步骤，而非已报告的实验结果。

> 原文证据（A6）：You can try the reporting scenario across several conversations with the same user: Save email as the default, then retrieve it in a new conversation. Change the default to Slack and check the retrieved preference and assistant response. Request email for one report, then check that a later report still uses Slack. Search as a different user and confirm the first user’s private preference is not returned. Delete the preference, start a new conversation, and check that it is no longer retrieved.

作者建议按处理链路定位失败：保存的偏好错误时检查输入处理，偏好正确但助手遗漏时检查检索结果和模型上下文；具体调查时对照原始指令、处理状态、检索到的记忆和实际发送给模型的上下文。

> 原文证据（A2）：If a saved preference is wrong, you can inspect how the input was processed. If the preference is correct but the assistant misses it, check retrieval and the context passed to the model.

> 原文证据（A6）：When a result needs investigation, compare the original instruction with the processing status, retrieved memory, and context sent to the model.

## 资料来源与阅读范围

- [Agent Memory Architecture: Building Cross-Session Memory with MemOS](https://huggingface.co/blog/MemTensor/agent-memory-architecture-building-cross-session-m)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261214-0900/items/huggingface-blog-70255392cf56/original.md)。
