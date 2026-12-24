---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261224-2231-51605248584
title: Resolution as Attention for Efficient Agent Memory Perception
source_url: https://arxiv.org/abs/2611.24422v1
source_id: paper-36f571ac-e043-43eb-a5c0-7dc017691c7c
collection_original: collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-24T14:46:40.810177+00:00'
---

# Resolution as Attention for Efficient Agent Memory Perception

作者研究的是长任务中“怎样读取记忆”，而不只是“保存或找回哪些记忆”。他们提出 Resolution as Attention（RAA，以分辨率分配注意力）：将过去交互渲染成图片，每次决策前，把重要交互显示得更清楚，把次要交互缩小，以减少视觉 token，即模型读取图片时消耗的输入单位。作者报告，在 ClawGym-Bench 的三个视觉智能体上，每任务历史 token 减少超过一半，平均任务得分接近完整文本历史基线。这一结论目前主要适用于文中测试的长任务、视觉模型和训练配置。

## 论文要解决什么问题

作者指出，现有方法的困难在于：压缩成本时，往往同时限制了以后能读到的细节。检索把历史放在外部存储中，未检索到的交互对智能体不可见；摘要和剪枝会永久丢失部分信息；把文字转成图片的光学压缩虽然节省输入，却常按统一比例或新旧顺序缩放。RAA 要回答的是：能否随着任务推进，重新判断每段历史对下一步的重要性，再分别决定读取精度，而不是始终用同一种压缩强度。

## 方法如何运作

作者的方法保留原始交互，改变的是读取时呈现的副本。一次交互包括推理内容、动作和环境观察；新交互追加到历史，每段历史生成一张规范图片并保留。读取时只缩放副本，下一步仍从规范图片重新生成，因此之前缩小过的内容可以再次放大，不会累积缩放损失。在文中的图像切块近似下，宽高同时缩为原来的某个比例，视觉 token 数约缩为该比例的平方，但文字也更难辨认。实际推理中，最新一次交互保留为文本。

作者用独立的小模型决定每段历史该看多清楚，无须训练主智能体。相关性估计器从 Qwen3-Reranker-0.6B 初始化，将任务说明和最新交互组成查询，逐段判断历史对下一步决策的相关性，以“是”和“否”的输出概率形成分数。随后，一个可学习、保持分数排序的归一化 S 形函数把分数变成缩放比例，所有缩放后的图片共同交给冻结的视觉智能体。每一步查询都会更新，旧交互也会重新评分；各段独立缩放，不要求总 token 数满足固定预算。

作者第一阶段训练的是“决策依赖”，而不是一般的语义相似度：主题相近的旧内容未必影响当前动作，措辞不同的内容也可能关键。教师模型查看高分轨迹中的任务与完整历史，预判下一动作，再给每段交互的重要性打分；估计器用按评分密度加权的均方误差拟合这些标签。训练使用来自 1,853 个 ClawGym 训练任务的 12,000 份决策历史，教师和冻结主智能体均为 Qwen-3.8-27B。

作者第二阶段联合校准估计器和缩放函数，让分辨率适应主智能体的读图能力。每次只改变一段交互的比例，采样多个候选，其余历史保持不变，再用冻结智能体评估原动作的平均 token 对数似然。奖励同时鼓励接近完整文本历史下的动作概率，以及按缩放比例平方估计的视觉 token 节省；成本权重控制两者取舍，采用组相对策略优化更新，共训练 150 次。这里的训练目标是维持原决策，不是直接奖励最终任务成功。

## 结果与证据

作者主要在 ClawGym-Bench 的六类、200 个长任务上评价方法。任务质量采用代码验证与评分规则评估结合的混合平均分；成本指标分别是每任务累计历史 token，以及单次调用历史 token 峰值的任务间平均值。对照包括完整历史 Vanilla、仅留最近五轮的 FIFO、任务条件文本剪枝 LongLLMLingua、旧交互降分辨率的 OCR-Memory，以及由智能体选择全局压缩比例的 AgentOCR。所有方法运行于 OpenClaw；三个评测主模型均冻结，温度设为零。

作者报告，RAA 在三个主模型上都取得最低的每任务累计历史 token，同时平均分接近完整历史。Qwen-3.8-27B 的平均分从 78.23 变为 78.69，累计历史 token 从 89,733 降至 38,169，减少 57.5%；Qwen-3.6-27B 从 67.98 变为 68.31，token 从 64,456 降至 31,230，减少 51.5%；Kimi-K3 从 79.93 变为 79.95，token 从 73,183 降至 32,258，减少 55.9%。后两个模型未参与训练，也未额外微调，因此结果支持在这两个已测模型上的迁移，而非任意模型上的普遍保证。

作者的比较也显示，单次输入最小不等于整项任务最省。OCR-Memory 在 Qwen-3.6-27B 和 Kimi-K3 上的峰值分别为 3,987 和 5,051 个 token，低于 RAA 的 4,512 和 5,400；但其累计历史 token 比 RAA 多 14.4% 和 10.7%，步骤数多 7.0% 和 14.0%。作者将其解释为旧交互细节被遮蔽后需要更多步骤。另外，作者报告相关性估计与渲染仅占端到端延迟的 2.51%；这一时间开销不应与 token 节省率混为一谈。

组件消融支持“按相关性分配精度”，而非仅靠文字转图片。作者报告，在 Qwen-3.8-27B 上，统一缩放比例从 1.00 降至 0.70 时，每任务 token 从约 47,800 降至 36,200，但平均分从 77.22 降至 75.81；RAA 则以约 38,200 个 token 得到 78.69 分。若改成按相关性只保留前三至五段完整文本，平均分可从 77.63 升至 78.98，但成本也从约 42,600 升至 61,100 个 token。保留五段文本略胜 RAA，作者将差异归因于读图文字识别错误。

训练消融显示，两阶段解决的问题不同。作者报告，未训练模块得到 76.16 分、约 49,000 个 token，预测比例中位数为 0.98，几乎不缩图；仅做相关性监督降至约 34,000 个 token、77.12 分，但比例中位数低于 0.5，许多图片过小；仅做强化校准得到 77.92 分，却超过 44,000 个 token。两阶段结合得到 78.69 分、约 38,000 个 token。作者据此认为，既要识别影响动作的历史，也要学会将重要性转换成可读精度。

作者还报告，RAA 可以叠加在已有记忆管理之后，而不必替代它们。在 Qwen-3.8-27B 上，为摘要方法 ACON、检索方法 A-MEM 和观察遮蔽方法加入 RAA 后，每任务历史 token 分别再减少 22.5%、44.7% 和 54.1%，平均分分别提高 1.32、0.26 和 0.06 分。这里的节省率各自相对于对应方法，不是相对于完整历史。结果支持作者的分工：原方法决定什么内容仍可用，RAA 决定读取这些内容的精度。

## 适用边界与注意事项

作者的参数分析表明，追求更强压缩可能适得其反。将成本权重从 0.0005 提高到 0.004 后，平均分持续下降、步骤增加；虽然峰值 token 继续降低，累计 token 却先降至约 33,000，再回升到约 40,000。作者解释，分辨率过低遮蔽决策所需细节，额外步骤抵消了单步节省。因此，RAA 的有效性依赖读图能力和节省权重的平衡，不能把缩图越多理解为总体成本越低。

从所给正文能支持的范围看，这更像单项长任务中的历史呈现层，而不是完整的长期记忆系统：它没有展示跨会话个性化、事实冲突更新或主动遗忘机制，保留规范图片也不等于消除了存储增长。平均分接近基线不能保证每类任务都不退化，正文也未报告置信区间。本文虽有完整抽取的正文，但附录内容未提供；AppWorld 仅有进一步评测的指向，延迟细节也指向附录，因此无法核验这些扩展实验、完整实现配置或全部图形细节。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：RAA renders past interactions as images and dynamically adjusts their resolution at every step according to their relevance to the agent’s upcoming decision, preserving fine-grained information for critical interactions while reducing visual-token consumption for less relevant ones.

> A32（该引文获审阅确认）：Across all backbones, Resolution as Attention consistently achieves the lowest tokens per task while maintaining task performance comparable to Vanilla, reducing the history tokens per task by 57.5%, 51.5%, and 55.9% on Qwen-3.8-27B, Qwen-3.6-27B, and Kimi-K3, respectively.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A10（该引文获审阅确认）：Their effectiveness, however, hinges on the retrieval quality, as episodes that are unrecalled remain invisible to the agent

> A5（该引文获审阅确认）：Such uniformity leads to a waste of visual tokens on irrelevant interactions, or insufficient detail for critical ones, which hinders the agent’s performance.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A20（该引文获审阅确认）：Each resizing starts from the canonical image rather than its last rendering, so that every interaction is perceived at a resolution commensurate with its current relevance.

> A14（该引文获审阅确认）：The number of visual tokens for an interaction therefore decreases quadratically with its scale, while its detail becomes harder to perceive at lower scales.

> A29（该引文获审阅确认）：At inference time, each past interaction is resized to its predicted scale, except for the latest one, which forms the query and is kept as text.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A6（该引文获审阅确认）：We instantiate Resolution as Attention with a lightweight relevance estimator fine-tuned from Qwen3-Reranker-0.6B

> A18（该引文获审阅确认）：Each interaction is scored in isolation, so that its relevance is not diluted by the presence of other interactions in long-horizon tasks.

> A17（该引文获审阅确认）：We therefore scale each interaction independently according to its relevance score, allowing the total visual tokens to vary with the demand of each decision.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A22（该引文获审阅确认）：These two notions of relevance are related yet distinct, as a past interaction may be semantically related to the query but exert little influence on the decision, and vice versa.

> A29（该引文获审阅确认）：For relevance supervision, we use 12,000 decision histories collected from 1,853 ClawGym training tasks, with interaction-level relevance ratings generated by Qwen-3.8-27B.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A24（该引文获审阅确认）：Such sampling is repeated K times while all other interactions keep their predicted scales

> A25（该引文获审阅确认）：The cost weight \\lambda governs the trade-off between decision fidelity and token saving, with larger values favoring fewer tokens.

> A29（该引文获审阅确认）：Resolution reinforcement then jointly optimizes the estimator and the resolution mapping for 150 updates.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A27（该引文获审阅确认）：We primarily evaluate Resolution as Attention on ClawGym-Bench \[1\], a long-horizon benchmark comprising 200 agentic tasks across six categories.

> A27（该引文获审阅确认）：we score each task by combining code-based verification with rubric-based assessment and report the hybrid average score.

> A29（该引文获审阅确认）：All evaluation backbones remain frozen and use a temperature of 0.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A32（该引文获审阅确认）：Across all backbones, Resolution as Attention consistently achieves the lowest tokens per task while maintaining task performance comparable to Vanilla, reducing the history tokens per task by 57.5%, 51.5%, and 55.9% on Qwen-3.8-27B, Qwen-3.6-27B, and Kimi-K3, respectively.

> A29（该引文获审阅确认）：To assess cross-agent transfer, we additionally deploy the trained module on Qwen-3.6-27B \[19\] and Kimi-K3 \[26\] without further fine-tuning.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A32（该引文获审阅确认）：However, this can obscure critical details, causing OCR-Memory to take 7.0% and 14.0% more steps and consume 14.4% and 10.7% more tokens per task than Resolution as Attention on these two backbones.

> A32（该引文获审阅确认）：relevance estimation and rendering account for only 2.51% of the end-to-end latency

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A33（该引文获审阅确认）：Decreasing s from 1.00 to 0.70 reduces the tokens per task from 47.8K to 36.2K at the cost of a drop in average score from 77.22 to 75.81

> A33（该引文获审阅确认）：Increasing k from 3 to 5 raises the average score from 77.63 to 78.98 but inflates the tokens per task from 42.6K to 61.1K

> A34（该引文获审阅确认）：The slight performance advantage at k=5 stems from recognition errors introduced when reading text from rendered images.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A35（该引文获审阅确认）：without training, Resolution as Attention scores 76.16 using about 49K tokens per task.

> A35（该引文获审阅确认）：Stage I trains the relevance estimator with relevance supervision, reducing the tokens to about 34K but reaching a score of only 77.12.

> A36（该引文获审阅确认）：Combining both stages achieves the highest score of 78.69 with about 38K tokens.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A38（该引文获审阅确认）：Score gains and token reductions are measured relative to each method without Resolution as Attention.

> A38（该引文获审阅确认）：As shown in Tab. 3, Resolution as Attention reduces their tokens per task by 22.5% to 54.1% without compromising task performance.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A37（该引文获审阅确认）：a larger \\lambda progressively reduces the average score and increases the number of steps.

> A37（该引文获审阅确认）：the tokens per task first drop to about 33K and then rise to about 40K

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A13（该引文获审阅确认）：Since every interaction is appended to \\mathcal\{H\}\_\{t\} , the context inflates as the task proceeds.

> A20（该引文获审阅确认）：The canonical images are thus preserved throughout the task, while their perception adapts at every step.

> A27（该引文获审阅确认）：We further evaluate Resolution as Attention on AppWorld \[28\] in Sec. C.1.

</details>

## 资料来源与阅读范围

- [Resolution as Attention for Efficient Agent Memory Perception](https://arxiv.org/abs/2611.24422v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261224-2231-51605248584/items/arxiv-bfad962f2641/original.md)。
