---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261221-0900
title: 'AtMem 2.3.10: Bounded Evidence Discovery for Persistent Agent Memory'
source_url: https://huggingface.co/blog/javadtaghia/atmem-2310-bounded-evidence-discovery-for-persiste
source_id: blog-e6b0d81a-ee6f-44ec-8598-47f629d7ff52
collection_original: collection/agent_memory/agent_memory-20261221-0900/items/huggingface-blog-52ef2894f4d1/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-22T16:27:11.163086+00:00'
---

# AtMem 2.3.10: Bounded Evidence Discovery for Persistent Agent Memory

这篇技术博客介绍 AtMem 2.3.10 如何让智能体主动查找持久记忆中的原始证据，而不只接收系统预先选好的上下文。作者新增一条可选、只读且有预算限制的发现路径，让模型继续调查不完整证据，同时保留记忆服务的权限控制。测试版本 2.3.10b1 配合 Hermes，在 DolphinBench 的 600 个任务中通过 390 个，成功率为 65.0%。这证明该配置完成了哪些任务，但不能证明新版优于旧版，也不能证明发现机制带来了多少收益。

## 文章要解决什么问题

作者要解决的不是单纯的“检索是否相似”，而是找到的内容能否用于当前任务。旧流程可能已失效，新段落可能只是草案，短句也可能丢失说话者、条件或事件背景。因此，相关性表示内容可能有帮助，适用性涉及时间、条件和权威，充分性则要求证据能回答任务所需问题。相似度分数不能替代后两项判断；允许模型继续查看来源，也不意味着允许它修改记忆或执行外部操作。

## 方法如何运作

新版改变的是发现路径与上下文注入之间的依赖关系。2.3.9 已有规范记录、生命周期控制、确定性选择和覆盖检查；原有语义补充原型只能在确定性选择已充分后运行，不能挽救“不充分”的结果。独立发现路径允许词法检索和可选语义检索先提供证据线索，再由模型决定检查什么，并明确返回“充分性尚未评估”，不把线索冒充完整答案。安装仍默认采用确定性行为，发现功能必须由宿主或 SDK 显式配置。

发现会话把“提名候选”与“批准返回”分开。宿主先确定授权范围、状态代次和共享预算；检索模块只返回证据标识，不生成替代性的记忆事实。AtMem 随后重新加载规范证据，拒绝授权清单外的候选，并复查范围、代次和有效生命周期，再返回有长度限制的原文区间。多通道候选通过倒数排名融合合并，并按标识打破并列。原文区间保留来源标识和摘要，偏移按字节计算；摘要只能绑定来源表示，不能证明内容真实。

模型通过 memory\_search 输入查询，再用 memory\_inspect 检查返回单元，并在同一会话额度内继续调查。可选的同源组装按来源顺序组合片段；原子呈现则让选中的同源组整体保留或省略，减少标题与限定条件被拆开的风险，但无法补回不可访问的缺口。模型不能选择租户或数据库，也不能借这两个接口写入状态。因此，本次新增机制主要管理读取和呈现，并未替代记忆写入流程；“没有报告遗漏”也只表示装包没有遗漏，不表示找全了数据库中的相关内容。

预算和生命周期约束也属于接口机制。Hermes 默认会话最多允许 8 次操作、累计返回 96,000 字节、单次 16,000 字节，有效期 15 分钟，字节数包含标识和来源信息。这些是上限，不是每个任务的实际用量。系统在操作前持久化额度预留，重启后不确定或失败的预留可能继续占用额度，而不会刷新预算。同源缓存作为派生物登记，绑定规范状态和配置；删除来源、删除代次或重置主体时应清除它们，但实现不声称能发现任意旧缓存目录。

## 结果与证据

评测对象是完整发布的 DolphinBench：三个模拟人物各 200 个任务。每项任务开启新的读取会话，应用状态隔离，人物记忆冻结；来源事件此前已按时间顺序导入，并非用 2.3.10 重新入库。配置采用原文证据、同源词法与语义检索及模型主动发现，没有学习型存储决策模型，也未使用付费存储分类器或来源状态评估器。因此，分数不能用于证明这些未启用模块有效。

该成绩属于整套系统配置，而非独立的记忆检索器。读取端是 Hermes 配合 openai/gpt-5.6-luna，采用高推理设置，最多 60 轮；上下文上限配置为 1,050,000 token，但没有独立验证有效上下文容量。裁判是 gpt-5.6-sol，采用中等推理设置和最多 8,000 token 输出。宿主还提供应用完成指导与严格根参数检查，它们可能独立影响成功率，不能将所有效果归于记忆模块。

任务成功要求该任务所有必需检查都通过，失败和超时均保留在分母中。Morgan 通过 135/200，成功率 67.5%；Alex 为 123/200、61.5%；Riley 为 132/200、66.0%。合计通过 390/600。单项检查通过 1,328/1,920，即 69.17%，但不能拿它替代任务成功率：210 个失败任务中，43 个至少通过一项检查，167 个一项也未通过。这区分了局部正确与完整完成任务。

时间与资源记录反映完整任务轨迹，而非单次搜索性能。全部任务耗时中位数为 85.78 秒，均值 94.79 秒，P95 为 175.47 秒；成功与失败任务的中位数分别为 80.20 和 98.25 秒。失败任务占 35%，却消耗约 45.2% 的输入 token，但这不能证明失败导致额外计算。读取端记录约 1.111 亿输入 token，各用量类别不能简单相加。订阅容量没有新增 API 现金支出，不等于没有经济成本；裁判已完成费用约 3.35 美元，另有超时预留和用量不明的失败请求，因此成本记录并不完整。

外部成绩只能作参考，不能视为受控排名。博客列出的已发布结果为：Mem0 424/600、70.7%，Hindsight 417/600、69.5%，Honcho 411/600、68.5%，内置记忆 394/600、65.7%，Supermemory 355/600、59.2%；本次 AtMem 为 65.0%。这些配置没有在本轮重跑，传输、入库、宿主控制和实际运行条件未确认一致，也没有建立统计显著性。AtMem 成绩来自作者自测并提交维护者审阅，不能假定已经获接纳。

## 适用边界与注意事项

最主要的证据缺口是没有同条件的旧版对照和完整消融，无法拆分发现机制、语义提名、同源组合及宿主指导各自的贡献。开发期间使用过公开任务子集，因此完整跑完测试集也不等于完全未见测试。三个模拟人物不足以证明生产泛化、代码记忆质量或对抗安全性；任务失败本身也不能定位问题出在保留、提名、交付、理解还是工具使用。作者建议固定记忆、模型、提示、传输、应用状态和评分后，再逐项改变组件。

留存记录增强了可核查性，但不等于独立复现。公开材料保留失败交互，重放已保存的裁判回复只能核对打包和汇总，不能重新验证裁判正确性。Morgan/129 曾因重启发生后台日志截断，后来恢复原生对话并走正式评分路径，但缺少独立后台证明。准备回执也只能说明服务提供了什么，不能证明模型实际使用了它，或外部动作已经成功；权限和生命周期检查仍依赖规范存储、回调、提供方及宿主正确执行。

本次解读覆盖博客可读正文，没有独立核验外链论文、数据集或代码。正文提到的分析脚本可不调用模型 API 而重算表格，但脚本准确位置与调用方式仍留有待办，不能称为一键复现。稳定版 2.3.10 从已测的测试版晋升，并未另跑 600 个任务；发布核验比较了 370 个产品文件，审核差异限于安装器和服务器版本常量，但完整安装包并非逐字节相同。因此，应把任务成绩对应到测试候选配置，而不是把稳定版视为另一轮独立验证。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A1（该引文获审阅确认）：AtMem 2.3.10 adds an opt-in, read-only discovery path alongside its existing governed context injection.

> A1（该引文获审阅确认）：The tested candidate, 2.3.10b1, passed 390 of 600 DolphinBench tasks with a Hermes reader, or 65.0%.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A1（该引文获审阅确认）：A similarity score does not prove applicability or sufficiency.

> A2（该引文获审阅确认）：An authorised quotation can support reasoning. It does not, by itself, authorise a memory mutation or an external action.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A2（该引文获审阅确认）：Discovery therefore returns sufficiency: not\_assessed .

> A2（该引文获审阅确认）：Discovery removes the requirement that a lexical result first be sufficient before optional semantic nomination can contribute.

> A3（该引文获审阅确认）：The installation remains deterministic by default.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A3（该引文获审阅确认）：Nomination providers return identities, rather than replacement memory facts.

> A3（该引文获审阅确认）：AtMem reloads the corresponding canonical evidence, rejects nominations outside the authorised manifest, and rechecks scope, generation and active lifecycle.

> A3（该引文获审阅确认）：The released discovery session uses reciprocal-rank fusion across channels, with identity-based tie breaking before bounded selection.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A4（该引文获审阅确认）：The model-facing operations are memory\_search , taking query text, and memory\_inspect , taking a returned unit identity.

> A4（该引文获审阅确认）：The model cannot select a tenant or database, supply an authorisation callback, or write through these operations.

> A4（该引文获审阅确认）：Zero reported omissions describes packing, rather than a guarantee that all relevant database evidence was found.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A4（该引文获审阅确认）：The default Hermes discovery lease permits up to eight operations, 96,000 cumulative response bytes, 16,000 bytes per response and 15 minutes of lease lifetime.

> A4（该引文获审阅确认）：Hermes persists reservations before an operation.

> A5（该引文获审阅确认）：Source deletion, generation deletion or subject reset must purge registered derivatives.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A5（该引文获审阅确认）：The evaluation used the complete published suite: three personas with 200 tasks each.

> A5（该引文获审阅确认）：Each task started a new reader conversation with isolated application state and frozen persona memory.

> A6（该引文获审阅确认）：All task interactions were run afresh for this condition, but this was not a fresh 2.3.10 ingestion pass.

> A5（该引文获审阅确认）：The reported benchmark did not employ the paid storage classifier or source-state assessor, so its score provides no evidence of a boost from those modules.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A6（该引文获审阅确认）：Reader Hermes with openai/gpt-5.6-luna , high reasoning, maximum 60 turns, OAuth/subscription bridge.

> A6（该引文获审阅确认）：Context configuration 1,050,000-token ceiling; a configuration field, without an independently verified effective-context guarantee.

> A6（该引文获审阅确认）：They can influence task success independently of memory.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A6（该引文获审阅确认）：A task passes only when all its required recorded checks pass. No failed or timed-out task is removed from the denominator.

> A7（该引文获审阅确认）：Morgan 135/200 67.5% 80.34 Alex 123/200 61.5% 89.48 Riley 132/200 66.0% 86.84 All 390/600 65.0% 85.78

> A7（该引文获审阅确认）：Of the 210 failed tasks, 43 passed at least one required check and 167 passed none.

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A7（该引文获审阅确认）：All 85.78 94.79 148.49 175.47

> A7（该引文获审阅确认）：These are recorded end-to-end task durations, including reader and tool overhead, rather than memory-search latency.

> A7（该引文获审阅确认）：Failed trajectories had a longer recorded median and accounted for approximately 45.2% of input tokens despite representing 35% of tasks.

> A8（该引文获审阅确认）：Completed judge charges were USD 3.346938, with a separate uncertain timeout reserve bounded to USD 0.276770.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A8（该引文获审阅确认）：Mem0 424/600 70.7% Hindsight 417/600 69.5% Honcho 411/600 68.5% Built-in memory 394/600 65.7% AtMem, this run 390/600 65.0% Supermemory 355/600 59.2%

> A8（该引文获审阅确认）：These reference configurations were not rerun in this campaign.

> A8（该引文获审阅确认）：The AtMem result was self-tested and submitted for maintainer review; acceptance is not assumed.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A8（该引文获审阅确认）：There is no matched 2.3.9 versus 2.3.10 task rerun or full component ablation.

> A8（该引文获审阅确认）：Public task subsets were used during development.

> A9（该引文获审阅确认）：Three simulated personas do not establish production generalisation, coding-memory quality or adversarial security resistance.

> A9（该引文获审阅确认）：Task outcomes also do not identify whether a failure arose in retention, nomination, delivery, interpretation or tool use.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A9（该引文获审阅确认）：Replaying saved judge responses verifies packaging and aggregation, rather than independently re-evaluating judge correctness.

> A9（该引文获审阅确认）：Independent backend attestation is absent for that task.

> A9（该引文获审阅确认）：A preparation receipt shows what the service supplied, not necessarily what the model consumed or whether an external action succeeded.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A10（该引文获审阅确认）：The paper does not provide an exact invocation for this script:

> A10（该引文获审阅确认）：Stable 2.3.10 was promoted from the tested 2.3.10b1, rather than evaluated in another 600-task campaign.

> A10（该引文获审阅确认）：The qualification compared 370 released AtMem product files with the beta wheel; reviewed product differences were limited to explicit OpenClaw installer/MCP-server version constants.

</details>

## 资料来源与阅读范围

- [AtMem 2.3.10: Bounded Evidence Discovery for Persistent Agent Memory](https://huggingface.co/blog/javadtaghia/atmem-2310-bounded-evidence-discovery-for-persiste)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261221-0900/items/huggingface-blog-52ef2894f4d1/original.md)。
