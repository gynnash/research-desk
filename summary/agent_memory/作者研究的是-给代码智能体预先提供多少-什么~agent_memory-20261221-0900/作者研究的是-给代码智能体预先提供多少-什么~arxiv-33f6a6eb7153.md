---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261221-0900
title: Agent Memory Scaling Laws for Verified Trainium Kernel Generation
source_url: https://arxiv.org/abs/2612.04978v1
source_id: paper-fef7577b-b2e2-45c5-aea8-90700f8a488d
collection_original: collection/agent_memory/agent_memory-20261221-0900/items/arxiv-33f6a6eb7153/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-22T16:11:55.016923+00:00'
---

# Agent Memory Scaling Laws for Verified Trainium Kernel Generation

作者研究的是：给代码智能体预先提供多少、什么样的示例，才能降低生成可验证硬件内核的搜索成本。这里的内核是面向 Trainium 加速器的计算程序，“课程记忆”则是任务开始前放入上下文的示例代码、证明模式和笔记。作者报告，在四个留出目标上，任务相关课程优于无课程和通用已验证代码；教师筛选课程最高带来约 2.9 倍输出 token 加速，最低求解费用下降 52%。这些结果来自固定搜索流程和特定 Rust/Verus 到 NKI 的实现体系，不是任意智能体记忆系统的普遍规律。

## 论文要解决什么问题

作者认为，在有验证器的代码生成中，关键不只是模型能否生成正确答案，而是找到首个合格答案需要多少搜索。常见语言模型缩放规律预测的是未见文本上的预测损失，不能直接回答这个问题：理论上，只要搜索时间无限且模型具有足够的生成支持，较弱模型也可能最终找到正确程序。因此，本文要检验的是上下文规模与内容怎样改变求解成本。作者选择新硬件内核，也是为了减少训练数据已包含目标解的混淆，但这不等于证明训练污染完全不存在。

## 方法如何运作

实验将实现与证明放进同一个迭代循环。输入包含固定的 Rust 操作库、尚未实现的内核函数，以及不可修改的正确性契约；操作库对应 NKI，即 Trainium 的内核编程接口。AutoHelix 智能体反复编写函数体与证明注解、调用工具检查，并跨迭代保留笔记。候选程序只有通过 Verus 证明和额外验收检查才被接受，随后可转译为 NKI 内核进行计时。证明保证的是 Rust 模型满足契约，不是硬件浮点执行本身的正确性。

课程记忆通过任务开始前准备好的文件夹提供，而不是在求解过程中动态检索或更新。文件可以包含示例内核、证明模式和笔记，大小按文件夹内全部 token 计量；无课程基线只获得固定任务输入。所有报告实验都在启动目标任务前固定课程，运行中追加示例留待未来研究。因此，本文操纵的是预置上下文的内容与规模，迭代笔记虽然存在，却不是主要实验变量。正文没有进一步展开笔记如何写入、压缩、检索或解决冲突。

对照设计区分了“多给代码”和“给相关知识”。课程池包含 18 种训练内核，留出测试目标是 layernorm、max、batchnorm2d 和 depthwise\_conv；普通课程通常由零到十个示例逐级累积。比较条件包括无课程、随机抽取训练内核、由语言模型教师筛选训练内核，以及无关但通过验证的 Rust/Verus 代码。这里的课程“顺序”指增加预算时按什么规则加入示例，不是固定预算下在提示中调换示例位置；教师筛选的详细流程主要指向未提供的附录。

作者还提出 spec lift，即“规格似然提升”，用来在求解前挑选课程。方法让参考模型分别在有、无候选课程时，为同一份目标规格计算对数似然，再将差值按规格 token 数归一化；规格包含函数签名、正确性契约及其定义，不含已完成的目标实现。实验使用 GLM 5.3 Flash 打分，因为无法取得搜索模型的 logits。贪心选择从空课程开始，每轮加入使当前组合得分最高的剩余训练内核，再按预算取前缀；它无需先生成目标解或观察目标搜索轨迹。

## 结果与证据

主要实验使用高推理强度的 Opus 4.6，并补充 Haiku 4.5。每个目标、每种课程条件采集十条独立轨迹，每条最多运行两轮智能体循环；一轮可以包含多次模型调用、编辑和验证。核心指标 T\(N\) 是到首个被接受解为止生成的输出 token，包括推理及工具调用 token，因此它是搜索时间的代理，不是实际耗时。未成功轨迹以预期输出 token 估计保留，具体算法位于未提供的附录。聚合时先对每个目标计算平均成本之比的对数，再跨四个目标等权平均，避免困难目标凭更大的 token 数主导结果。

作者报告，课程内容而非长度本身决定收益：相关内核课程随着规模增大降低搜索成本，教师筛选课程表现最好，而通用已验证 Rust 代码帮助有限。Opus 4.6 的最佳教师课程点约达到 2.9 倍输出 token 加速。作者用“对数加速逐渐接近上限、剩余差距按课程规模的负幂下降”描述曲线；教师课程的拟合指数为 0.41，随机内核课程为 0.26，前者在测量区间内更快接近平台。该规律最多测到约六万上下文 token，上限又依据已测最好结果及全部训练内核参考估计，因此不应把它理解为已知的理论极限。

spec lift 的结果支持它作为候选课程筛选信号，但不能证明它解释了全部加速机制。作者报告，不同课程的该分数与 Opus 4.6 下游对数加速的相关系数为 r=0.95；按分数贪心构造课程后，其对数加速曲线下面积在每个所测预算上都超过随机内核课程，这个指标奖励较早获得较大收益。另一个分析发现，输出节省主要来自推理 token，初步主题分析将大量节省归于证明开发；主题分析每个目标、每种条件仅抽取三条轨迹，不能视为完整因果解释。

经济收益存在最优课程规模，而不是记忆越大越便宜。作者报告，教师课程最低展示成本约为无课程的 0.48 倍，即下降 52%；费用包含目标求解时的课程预填充和生成，但不包含一次性构建课程池的成本。小课程可用搜索节省抵消输入费用，继续扩张则可能得不偿失。模型强弱也改变收益性质：Opus 4.6 的成功率始终接近 1，主要获益是效率；Haiku 4.5 更依赖相关课程才能在预算内成功，无关 Rust 上下文不能弥补这一差距。

课程的收益还延伸到生成内核的运行性能，但正文没有给出可独立核验的具体延迟数值。作者先以计时模拟器作为搜索中的运行时间目标，再把同一批已接受实现转译成 Python NKI 内核，在 Neuron 栈上测量。报告称，在相同搜索费用下，课程能更早找到运行更快的内核，直到各目标在本实验中达到的平台；实测排序也支持模拟器作为有用代理。这是搜索费用与内核运行性能之间的比较，不能与输出 token 加速混为一个指标。

作者发现，证明通过并不保证智能体完成了实验真正想要的硬件任务，因此验收规则是结果解释的重要组成部分。例如，逐元素 get/set 的行最大值实现能满足 Verus 契约，却绕过预期的数据搬运、分块和向量引擎路径。强化后的规则拒绝这种实现，并通过冻结契约与可信基础、禁止证明逃逸和假指令、检查无效操作与读取覆盖等机械门槛筛选候选；剩余语义问题才交给语言模型裁判。因此，本文的“成功”依赖证明器与额外验收共同定义，而非单纯证明通过。

## 适用边界与注意事项

作者明确指出，幂律不能完整描述弱模型从失败到成功的变化。Haiku 4.5 在无课程时只对 max 和 batchnorm2d 偶尔求解成功，另两个目标没有成功记录，因而这些目标的基线加速没有定义；假设一个很小的成功概率虽可继续分析，指数大小却依赖该假设。实验也仅覆盖现有操作库和四个留出目标，固定课程与搜索流程。更复杂的融合内核、动态追加课程、课程构建成本摊销、多分支搜索和多智能体共享，都仍属于待验证方向。

从智能体记忆研究的角度，更稳妥的结论是：本文提供了“如何选择预置任务经验以降低搜索成本”的证据，而没有验证完整的长期记忆生命周期。课程在任务前固定，实验也未专门操纵跨会话状态、遗忘、冲突处理或个性化，因此不宜将结果外推到这些能力。当前材料覆盖抽取正文，但未包含附录，也未独立核验图表和公式呈现；教师筛选细节、失败轨迹估计、具体计时形状和完整消融仍需原始附录支持，以上数值应理解为作者报告而非独立复现。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A31（该引文获审阅确认）：We studied how curriculum size and composition affect the cost of reaching a verified solution in Trainium kernel generation.

> A7（该引文获审阅确认）：2.9\\times output-token speedup and 52\\% lower solve cost, including prefill

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A4（该引文获审阅确认）：What distinguishes agents is the time to a correct solution, and how it varies with the resources available to them

> A5（该引文获审阅确认）：Kernels for new hardware provide a natural choice

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A9（该引文获审阅确认）：These proofs establish correctness of the Rust model, not of floating-point execution on hardware.

> A9（该引文获审阅确认）：that repeatedly proposes a candidate kernel, checks it, and keeps notes across iterations

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A11（该引文获审阅确认）：In all reported experiments, C is fixed before the agent begins the target task.

> A11（该引文获审阅确认）：We measure curriculum size N as the total number of tokens across all files in the supplied curriculum folder.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A13（该引文获审阅确认）：We evaluate on the following held-out target kernels: layernorm, max, batchnorm2d, and depthwise\_conv.

> A14（该引文获审阅确认）：Unrelated verified Rust/Verus snippets; tests whether gains come from generic proof context rather than task-relevant kernels.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A23（该引文获审阅确认）：No generated target implementation or search trajectory is used to compute the score.

> A24（该引文获审阅确认）：we repeatedly add x^\{\\star\}=\\arg\\max\_\{x\\in R\}s\(C\\cup\\\{x\\\}\)

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A12（该引文获审阅确认）：For each target and curriculum condition, we collect n=10 independent trajectories, each with a budget of two iterations of the agent loop.

> A15（该引文获审阅确认）：Non-terminating trajectories are retained by replacing their output-token count with an expected output-token estimate;

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A20（该引文获审阅确认）：0.41 for the teacher-curated curriculum versus 0.26 for the random-kernel curriculum.

> A16（该引文获审阅确认）：we estimate T\_\{\\infty,j\} as the smaller of the reference from all 18 training kernels

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A24（该引文获审阅确认）：spec lift is strongly correlated with downstream Opus 4.6 log speedup \( r=0.95 \)

> A24（该引文获审阅确认）：exceeding the random kernel curriculum at every budget.

> A17（该引文获审阅确认）：estimated from three randomly selected trajectories per target and condition

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A26（该引文获审阅确认）：about 0.48\\times the no-curriculum cost, or 52\\% lower.

> A26（该引文获审阅确认）：It does not include the one-time cost of constructing the curriculum pool.

> A26（该引文获审阅确认）：Opus 4.6 stays near 1.0 solve-rate uniformly across curriculum length

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A27（该引文获审阅确认）：at the same search cost, it reaches better simulated kernel performance until the target-specific frontier saturates.

> A27（该引文获审阅确认）：The measured NKI results in Figure 5 show that the simulator preserves enough of the runtime ordering to be useful as a proxy.

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A28（该引文获审阅确认）：Passing the Verus contract is necessary, but it does not always mean the agent solved the task we intended.

> A29（该引文获审阅确认）：The LLM judge is reserved for residual semantic cases

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A21（该引文获审阅确认）：On the other two, Haiku 4.5 never solves, so the baseline is undefined;

> A31（该引文获审阅确认）：Future work can test whether these gains persist on harder kernels

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A11（该引文获审阅确认）：Adaptive curricula that add examples during the solve attempt are left to future work.

> A31（该引文获审阅确认）：Our experiments isolate the effect of curriculum size and composition while keeping the search procedure fixed

</details>

## 资料来源与阅读范围

- [Agent Memory Scaling Laws for Verified Trainium Kernel Generation](https://arxiv.org/abs/2612.04978v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261221-0900/items/arxiv-33f6a6eb7153/original.md)。
