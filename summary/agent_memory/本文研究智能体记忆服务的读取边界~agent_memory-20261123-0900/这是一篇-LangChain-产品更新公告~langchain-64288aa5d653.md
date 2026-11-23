---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261123-0900
title: 'New in LangSmith: Engine v2, Managed Deep Agents, Fine-Tuning, and More'
source_url: https://www.langchain.com/blog/langsmith-engine-agents-fine-tuning-trajectories
source_id: blog-9843c7ed-c2b0-4924-b5ca-3f4d3e676690
collection_original: collection/agent_memory/agent_memory-20261123-0900/items/langchain-64288aa5d653/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-23T08:44:46.840331+00:00'
---

# New in LangSmith: Engine v2, Managed Deep Agents, Fine-Tuning, and More

这是一篇 LangChain 产品更新公告，而非智能体记忆研究论文。与 Agent Memory 直接相关的内容是 Managed Deep Agents v0.8 的身份作用域记忆：在已有持久化智能体记忆之外，新增按已认证用户隔离的记忆层，与共享的智能体级记忆分开，并支持分层访问策略。文章提供了有限但明确的产品机制说明，未给出记忆写入、检索、更新、遗忘的实现或实验结果。适合作为身份隔离与个性化记忆的产品设计线索，不宜作为记忆效果或安全性已获验证的研究证据。

Managed Deep Agents 原先已支持持久化智能体记忆；v0.8 新增用户级记忆，用于存储按每个已认证用户划定作用域的上下文。

用户级记忆与共享的智能体级记忆分开存放，运行时不会在这两个层级之间复制内容。这是文中最具体的记忆隔离机制说明。

各记忆层级可分别定义访问策略；作者将其描述为防止用户级信息泄漏到对话中的措施，但未提供策略示例、安全测试或泄漏率数据。

该设计可理解为按身份与共享范围组织的两层记忆，而非已被证明具有不同认知功能的情景记忆与语义记忆。原文未说明两层各自存储何种记忆类型，也未说明记忆是否经过抽取或压缩。

运行时不跨层复制内容可减少自动传播用户信息的一条路径，但不能据此认定端到端隐私隔离已经成立；文章未交代智能体工具、生成输出及其他数据流是否受到同等约束。

同一版本还支持智能体所有和用户所有的外部连接凭据，例如 GitHub 与 Notion 连接。原文将身份作用域记忆和凭据管理并列介绍，但未说明凭据权限如何映射到记忆读写权限。

文章介绍的 Trajectories 是会话可观测性视图：聚合主智能体和子智能体中的人类、AI 与工具消息，并按时间排序；支持人工评分、标记、注释和在线评估器评分。

不能将 Trajectories 的会话记录直接视为智能体可检索的长期记忆。本文明确描述的是调试、评审和评估用途，没有说明运行中的智能体会从这些轨迹检索上下文。

文中还介绍了将轨迹转为训练数据并执行监督微调的流程，包括数据准备、训练、评估与部署；这与 A3 描述的运行时记忆存储是分别介绍的功能。

本文未提供记忆专项实验：没有记忆任务、数据集、基线、检索准确率、个性化收益、跨用户泄漏测试或失败案例。文中提及的内部基准针对微调工作流，具体结果被放在外部链接中，不能用来支持记忆功能的有效性。

## 适用条件与仍需验证的问题

阅读范围为所提供文章正文的完整可读文本 A1–A7；未验证图片、视频、交互内容或外链中的实现文档与基准报告。

全文阅读不等于独立复现。功能可用性、持久性、访问控制效果和不跨层复制的实际行为均仅有厂商陈述。

原文未交代记忆存储后端、数据结构、写入触发条件、检索与排序、上下文注入、压缩、更新、冲突处理、删除或遗忘机制。

持久化记忆和按身份划分的上下文与跨会话个性化相关，但文章没有展示跨会话运行案例或测量其收益，也未解释其与 RAG、上下文管理的具体集成方式。

按研究选材标准，本文属于具有有限机制细节的产品公告，可保留为工程设计线索，不宜列为记忆方法或性能结论的核心研究证据。

## 独立审阅意见（供参考）

- claims[1].text “分开存放”可能被理解为独立数据库、物理隔离或不同存储后端，而 A3 只说明上下文层级分离与运行时不跨层复制。 改为“用户级上下文与共享智能体级记忆在逻辑层级上分离；原文未说明物理存储是否隔离”。
- claims[9].evidence_ids “本文未提供”是针对全文的缺失性判断，现有 A3、A5 引用只标出最相关段落，而非完整核对范围。 补充注明该判断基于 A1–A7 全文核对；内部基准的性质仍具体引用 A5。
- claims[0–6]、claims[8] 的证据边界 原文足以核对公告如何描述功能，但无法核验产品实际可用性、持久化行为、隔离效果或实现细节。候选 limitations 已正确说明这一限制。 保留厂商陈述与独立验证之间的区分；后续若要提出性能或安全性结论，需补充实现文档、测试设置及结果。

## 资料来源与阅读范围

- [New in LangSmith: Engine v2, Managed Deep Agents, Fine-Tuning, and More](https://www.langchain.com/blog/langsmith-engine-agents-fine-tuning-trajectories)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261123-0900/items/langchain-64288aa5d653/original.md)。
