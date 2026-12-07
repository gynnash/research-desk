---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261207-0900
title: Source Agent Memory Framework Your Team Can Extend
source_url: https://huggingface.co/blog/MemTensor/source-agent-memory-framework-your-team-can-extend
source_id: blog-9b56087d-d389-49d2-b47f-4a78affd8228
collection_original: collection/agent_memory/agent_memory-20261207-0900/items/huggingface-blog-eb2156511def/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T09:48:28.004859+00:00'
---

# Source Agent Memory Framework Your Team Can Extend

作者建议先根据跨应用同步需求决定记忆的部署边界：若使用偏好的智能体共享同一运行时，应先在该运行时尝试规则变更；若一个应用中的修正需要传播到其他应用，独立记忆服务才更有吸引力。

> 原文证据（A2）：If the agents that need a preference already share a runtime, try the rule change there first. A separate service becomes more attractive when a correction made in one application also needs to reach the others.

作者将 Mem0 定位为可向现有智能体添加记忆提取和搜索的组件，将 Graphiti 定位于依赖关系随时间变化的任务，将 Letta 定位为把记忆置于有状态智能体运行时中的方案。

> 原文证据（A1）：Mem0 can add memory extraction and search to an agent you already run. Graphiti is worth considering when the task depends on how relationships change over time. Letta gives memory a home inside a stateful agent runtime.

作者认为，MemOS Open Source 适用于多个智能体调用同一自托管记忆服务、且团队需要定制记忆处理、检索或修正流程的场景。

> 原文证据（A1）：MemOS Open Source is a fit when several agents need to call the same self-hosted memory service and your team wants to customize how that service processes, retrieves, or corrects a memory.

作者指出，LangGraph PostgresStore 提供命名空间、模式、SQL 迁移和事务写入的控制能力，但不是开箱即用的记忆流水线：提取、去重与冲突解决仍由使用团队编写和维护。

> 原文证据（A3）：LangGraph PostgresStore Production-oriented LangGraph persistence backed by standard PostgreSQL Full control over namespaces, schemas, SQL migrations, and transactional writes Not a turnkey memory pipeline: your team writes and maintains extraction, deduplication, and conflict resolution

作者对 MemOS 的故障定位建议区分记忆提取错误与检索作用域错误：若“仅此工单使用短信”被存成所有工单通用偏好，应检查 MemReader；若限定条件保存正确却用于其他工单，应检查应用传入的作用域及 SearchHandler 选择的记录。

> 原文证据（A3）：Suppose a customer says, “Text me about this ticket only.” If the stored record says the customer prefers texts for all cases, inspect how MemReader processed the message. If the record retained “this ticket only” but appears in a different case, inspect the scope supplied by the application and the records selected by SearchHandler .

作者强调，调用者可访问哪些记忆记录仍由应用决定；处理区域偏好时，应先通过既有服务传递已授权的账户与区域，尝试在应用层满足需求，再考虑需要长期维护的框架内部修改。

> 原文证据（A4）：The application still decides which records the caller may access. For the regional-preference change, start by passing the authorized account and region through the existing service. That gives the team a chance to meet the requirement in application code before taking on a change it will have to maintain inside the framework.

作者提出的是虚构规则变更试点，而非已报告的性能实验：使用 Alpha、Beta 两个虚构账户，在候选方案之间固定回答模型、提示词与预期结果，并逐请求比较检索结果、实际送入模型的内容和助手最终选择的联系渠道。

> 原文证据（A4）：Score extension effort with one fictional rule-change pilot Use two fictional accounts, Alpha and Beta, and start with a single default contact channel for each. Keep the answer model, prompts, and expected results the same across candidates. For every request, compare what retrieval returned, what reached the model, and which channel the assistant selected on the test ticket.

作者建议用新会话测试区域和服务等级的条件化偏好：Alpha 的西部普通工单用邮件、东部普通工单用电话、西部优先工单用门户更新；东西部比较用于检验区域条件，西部普通与优先工单比较用于隔离服务等级的影响。

> 原文证据（A4）：Give Alpha three defaults: email for standard cases in the West, phone for standard cases in the East, and portal updates for priority cases in the West. Open a fresh session for each. Comparing East and West tests whether region matters. Comparing standard and priority cases in the West tests tier without changing region.

作者建议单独测试临时偏好的作用域：请求某一工单使用短信后，只有该工单应切换到短信，同区域、同服务等级的下一工单应恢复常规联系渠道。

> 原文证据（A4）：Then ask for SMS on one ticket only. That ticket should switch to SMS, and the next ticket in the same region and tier should return to its usual channel.

作者指出，撤销访问权限后，仅检查检索是否停止返回记忆还不够：在保持会话开启的情况下，还需检查最终模型输入，因为旧摘要可能继续携带该偏好。

> 原文证据（A5）：Revoke the contractor’s access to Alpha, keep the session open, and ask again. Check both the retrieved records and the final model input. An old summary can carry the preference forward even after retrieval has stopped returning it.

作者建议授权测试同时覆盖合法访问、账户隔离与未登录请求：授权同事应仍能处理 Alpha 的工单，Beta 应得到自己的默认偏好，未登录请求则应在查询客户记录前被应用拒绝。

> 原文证据（A5）：An authorized colleague should still be able to handle Alpha’s case. Repeat the query as Beta to confirm it gets its own default, and without a signed-in identity to confirm the application rejects the request before looking up customer records.

作者建议通过定向更新、删除与不相关记录的稳定性检验记忆修改边界：把 Alpha 西部普通偏好由邮件改为电话，删除东部覆盖规则以回退到账户默认值，并在新会话中用原措辞及改写查询、同时检查记录和回复；西部优先工单仍应使用门户，以发现更新或删除范围过大的问题。

> 原文证据（A5）：Change Alpha’s West standard preference from email to phone. Delete the East override, where the account default now applies. Query each case in a new session using both the original wording and a paraphrase. Check the target records as well as the replies. The West priority case should still use the portal, which gives you a quick way to spot an update or deletion that reached too far.

作者建议把依赖升级纳入记忆框架评估：保存测试数据快照、升级一个框架依赖并重跑案例，记录适配代码、上游补丁文件、运营服务和工程工时；嵌入提供商切换应单独测试，以区分检索变化的来源。

> 原文证据（A5）：Snapshot the test data, upgrade one framework dependency, and run the cases again. Record the adapter code your team maintains, the upstream files it had to patch, the services it operates, and the engineering hours the upgrade took. If switching embedding providers is also on the roadmap, test that separately so you can tell which change affected retrieval.

作者明确限定框架能力比较的证据范围为公开文档中的开源能力；生产吞吐量、延迟和审计合规仍需在实际目标硬件及固定发布版本上测试，不能由该比较直接确认。

> 原文证据（A2）：The table below reflects publicly documented open-source capabilities. Production throughput, latency, and audit compliance still require testing on your own target hardware and pinned release versions.

作者提出以规则变更的维护触点作为选型指标：若少量 PostgreSQL 键控记录即可满足规则，PostgresStore 可能已足够；若多个既有智能体需要共享修正，且修改一个 MemOS handler 就能统一修复行为，这才构成部署共享服务的具体理由。

> 原文证据（A6）：If a few keyed records in PostgreSQL handle the policy, PostgresStore may be all the team needs. If several existing agents need the same correction and one change to a MemOS handler fixes the behavior for all of them, the pilot has identified a concrete reason to run a shared service. The most useful number in the comparison may be how many places an engineer has to touch the next time a customer changes the rule.

## 资料来源与阅读范围

- [Source Agent Memory Framework Your Team Can Extend](https://huggingface.co/blog/MemTensor/source-agent-memory-framework-your-team-can-extend)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261207-0900/items/huggingface-blog-eb2156511def/original.md)。
