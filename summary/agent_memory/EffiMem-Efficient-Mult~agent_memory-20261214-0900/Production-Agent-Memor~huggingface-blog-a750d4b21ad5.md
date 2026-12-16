---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261214-0900
title: 'Production Agent Memory Architecture in 2026: Six Core Modules for Multi-Agent
  and Long-Running Workflows'
source_url: https://huggingface.co/blog/MemTensor/production-agent-memory-architecture-in-2026-six-c
source_id: blog-215e5984-a302-41b8-908b-39a677e15087
collection_original: collection/agent_memory/agent_memory-20261214-0900/items/huggingface-blog-a750d4b21ad5/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-14T15:44:03.067411+00:00'
---

# Production Agent Memory Architecture in 2026: Six Core Modules for Multi-Agent and Long-Running Workflows

作者区分运行期协作与跨会话记忆：共享看板帮助正在运行的智能体协调；当任务跨越会话时，后续工作者还需要检索相关记录的机制。

> 原文证据（A1）：A shared board helps agents coordinate while they’re running. Once a case spans sessions, the next worker needs a way to retrieve the right records.

作者建议在记忆模块之外设置持久化检查点，使接替的工作者能够恢复事件 ID、待处理步骤及所需审批；六类记忆职责可以共用一个服务。

> 原文证据（A2）：These six responsibilities can share a service. The workflow also needs a durable checkpoint so a new worker can recover the incident ID, pending step, and any approval it needs.

作者将写入准入定义为事件规范化、敏感性分类、去重以及带来源信息的写入审批，以避免每轮聊天都变成不可信的永久事实。

> 原文证据（A2）：1. Ingestion & Write Admission Normalize events, classify sensitivity, deduplicate, and approve writes with provenance Every chat turn becomes an untrusted permanent fact

作者建议记忆存储同时管理事实、情景、摘要、嵌入和有效性元数据，并按用户、会话、智能体及租户划分作用域，以防正确事实被检索到错误的边界内。

> 原文证据（A2）：2. Structured & Scoped Memory Store Keep facts, episodes, summaries, embeddings, and validity metadata under user, session, agent, and tenant scopes A correct fact is retrieved in the wrong boundary

作者建议在排序之前执行身份、访问控制列表、时效性及相关性过滤，并为注入内容预留提示词预算，以防检索结果看似合理却未经授权或超出上下文预算。

> 原文证据（A2）：3. Policy-Aware Retrieval & Budgeted Injection Apply identity, ACL, freshness, and relevance filters before ranking and reserve prompt budget Retrieval returns plausible but unauthorized or oversized context

作者将事实版本管理、矛盾解决、临时状态过期和删除请求处理归入同一更新与遗忘模块，目标是避免旧偏好和新政策长期竞争。

> 原文证据（A2）：4. State Update, Conflict Resolution & Forgetting Version facts, resolve contradictions, expire temporary state, and honor deletion requests Old preferences and new policies compete indefinitely

作者主张分离同伴可见的线索与私有推理，并明确内容晋升为共享信息的规则，以避免草稿被当成共享事实，或有用线索始终不可见。

> 原文证据（A2）：5. Shared Workspace vs. Private Scope Separate peer-visible leads from private reasoning and define promotion rules A draft thought becomes shared truth or a useful lead stays invisible

作者要求可观测性覆盖写入、检索、实际注入项、决策、删除、延迟和开销，用于追溯错误回答及核算多智能体系统成本。

> 原文证据（A3）：Observability, Audit & Cost Telemetry Trace writes, retrievals, injected items, decisions, deletions, latency, and spend Teams cannot reproduce a bad answer or price a swarm

据作者介绍，MemOS 开源实现中，MemReader 将输入材料转换成记忆记录，MemCube 负责组织记录，MemScheduler 处理索引等后台工作；既有事件工作流可通过 FastAPI REST 服务添加、搜索记忆或提交反馈。

> 原文证据（A3）：MemReader turns incoming material into memory records, MemCube organizes them, and MemScheduler handles background work such as indexing. An existing incident workflow can add and search memories or submit feedback through the FastAPI REST service .

据作者介绍，MemOS Cloud 使用项目 API 密钥选择项目，由后端将登录用户映射到 user\_id，并可同时搜索用户记忆和获授权的知识库，使交接同时包含客户历史与共享运行手册。

> 原文证据（A3）：In MemOS Cloud, the project API key selects the project. The backend maps the signed-in user to a user\_id and can search user memory alongside an authorized knowledge base . That lets a handoff include both customer history and a shared runbook.

据作者介绍，MemOS Cloud 的 conversation\_id 提高同一会话记忆的搜索权重，但不把结果限制在该会话；agent\_id 可用于过滤记录，独立智能体记忆则是项目级设置。

> 原文证据（A3）：A conversation\_id gives memories from that conversation more weight in search without restricting results to that session. An agent\_id can filter records, with independent agent memory available as a project setting.

作者指出，发布发现及批准例外的权限由应用决定；MemOS Cloud 支持按记忆 ID 删除单条记录，以及清空项目内某用户或智能体的记忆，但不支持按会话或知识库批量删除。交接摘要中的副本由应用负责。

> 原文证据（A3）：The application decides who can publish a finding or approve an exception. To remove one note, delete it by memory ID . Cloud also supports clearing a user’s or an agent’s memories within the project. It has no bulk-delete option for a conversation or knowledge base. The application owns any copies in its handoff summaries.

作者对自托管实现明确要求按选定的开源版本核验操作，不能直接将文中的能力描述视为所有开源版本均已支持。

> 原文证据（A4）：For self-hosting, verify the operations against your chosen open-source release.

文中的四智能体事件交接案例是用于预发布环境的虚构测试方案，而非已报告的生产实验：四个角色分别负责接收、日志分析、政策审查和事件指挥，并拥有独立工作笔记及共享事件看板。

> 原文证据（A4）：Test the handoff on a staging incident Give four agents separate working notes and a shared incident board. Assign intake, log analysis, policy review, and incident command. In this fictional case, checkout depends on inventory.

作者提出的恢复测试要求：分析者根据测试日志发布带来源引用的发现；指挥者从检查点重启后，应恢复待处理步骤并引用该发现；标记为私有的草稿不得进入指挥者输入或交接内容。

> 原文证据（A4）：Intake flags inventory timeouts. The analyst checks a test log and posts a finding with a source reference. Restart the commander from its checkpoint. It should resume the pending step and cite the finding. A marked private draft should appear in neither the commander’s input nor its handoff.

作者提出的陈旧记忆测试是：保持超时故障，撤销临时例外，再恢复仍带有旧摘要的原会话；下一步决策应遵循运行手册，并在确认收到呼叫队列回执后，才将升级处理算作完成。

> 原文证据（A4）：Revoke the exception. Keep the timeouts active. Have the policy reviewer revoke the exception, then resume the original session with its old summary available. The next decision should follow the runbook. Check the paging queue for a receipt before counting the escalation as complete.

作者用乱序写入测试冲突处理：两个获授权智能体更新事件负责人，数据库团队更新被赋予修订号 7，结账团队更新被赋予修订号 8；分别按两种顺序投递并在运行间重置，预期每次交接都将结账团队列为负责人。

> 原文证据（A4）：Have two authorized agents update the incident owner. The incident service assigns revision 7 to the database team update and revision 8 to the checkout team update. Deliver the revisions in both orders, resetting between runs.

> 原文证据（A5）：Each handoff should name the checkout team.

作者建议逐次比较检索记录与最终模型输入，检查记忆 token 预算，按事件记录耗时、按会话记录用量；成本估计还应计入后台记忆工作并应用各项服务费率，同时让单智能体基线接受相同的交接验收标准。

> 原文证据（A5）：For each run, compare retrieved records with the final model input and check the memory token budget. Track elapsed time per incident and usage per session. To estimate cost, include background memory work and apply the rates for each service. Use the same handoff criteria for a single-agent baseline.

作者建议将租户隔离、删除传播和升级回归纳入测试：第二个租户只能看到自己的事件；删除测试笔记后，同时检查检索结果与缓存摘要，并保留一条无关发现作为对照；模型或框架升级后重新运行这些案例。

> 原文证据（A5）：Check that a second tenant can read its own case without seeing the first. Delete a test note and check both retrieval and the cached summary, keeping an unrelated finding as a control. Rerun the cases after a model or framework upgrade.

作者将交接是否有用落实为三项任务检查：接班指挥者能否指出当前负责人、将超时报告追溯到来源，以及找到呼叫回执，而不只是能否检索到相关文本。

> 原文证据（A5）：At shift change, the incoming commander should be able to name the current owner, trace the timeout report to its source, and find the receipt for the page. Those three checks tell you whether the memory system helped someone finish the work.

## 资料来源与阅读范围

- [Production Agent Memory Architecture in 2026: Six Core Modules for Multi-Agent and Long-Running Workflows](https://huggingface.co/blog/MemTensor/production-agent-memory-architecture-in-2026-six-c)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261214-0900/items/huggingface-blog-a750d4b21ad5/original.md)。
