---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261214-0900
title: What Is This Memory Useful For? Measuring Task-Conditioned Utility in Long-Term
  Agent Memory
source_url: https://arxiv.org/abs/2611.03930v1
source_id: paper-87ba1c47-ce6d-455b-a179-192f3a394e84
collection_original: collection/agent_memory/agent_memory-20261214-0900/items/arxiv-2b1d8043acf5/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-14T15:50:32.977974+00:00'
---

# What Is This Memory Useful For? Measuring Task-Conditioned Utility in Long-Term Agent Memory

本文评测的是单次调用的事实回忆：记忆来自网页智能体轨迹中的页面访问，读取模型不在环境中执行动作；作者明确不将结果推广到程序性记忆、行动型智能体或训练后的保留策略。

> 原文证据（A7）：Our empirical evidence comes from single-call factual-recall evaluation: the memories are page visits from web-agent trajectories, the future evaluation tasks are questions with deterministically scored answers, and a reader answers each question in one call without acting in an environment. We make no claim about procedural memory, acting agents, or a trained retention policy.

作者将记忆效用定义为条件化的配对奖励差：固定填充上下文、插入位置和种子，比较加入该记忆与不加入时的奖励。零差值仅表示未测到奖励变化，不代表回答相同或记忆没有有用信息。

> 原文证据（A15）：For a memory m and a later, distinct future task t , the conditional utility of m for t is the change in reward that adding m causes, given the context filler F , the position p at which m is inserted, and the seed s : \(1\) \\Delta U\(m,t\\mid F,p,s\)=R\(t\\mid F\\cup\_\{p\}m;s\)-R\(t\\mid F;s\). A positive value means the memory helped and a negative value that it hurt; a zero difference indicates no measured change in reward, not identical answers or absence of useful information.

配对实验的无目标记忆分支并非空上下文：两侧共享四个填充记忆单元，每个为1,500—5,000 tokens；记忆库在任务配对前写入、冻结并计算内容哈希，实验期间不写入、更新或删除记忆。

> 原文证据（A17）：Both arms place the same controlled filler in the reader’s context, and the with arm adds m . The filler is 4 memory units of 1\{,\}500 – 5\{,\}000 tokens each, drawn from 50 trajectories disjoint from every trajectory that hosts a bearing memory, so it never contains another unit that bears on the task. The without arm is therefore not an empty-context arm.

> 原文证据（A17）：The memory set is written once, frozen and content-hashed before any pairing exists, and no arm writes, updates or deletes a memory.

记忆写入器只能接收历史片段，不能接收未来任务；作者通过函数输入限制、封闭输出字段、元数据拒绝列表和提示词唯一插值点四道结构约束，并为每道约束配置植入缺陷的负对照。

> 原文证据（A52）：We enforce this with four structural barriers rather than by convention. \(1\) Arity: the writer function takes a segment and nothing else. \(2\) A closed field set: the writer emits only the fields of its schema. \(3\) A metadata denylist: the weakest barrier, present to make a plumbing mistake fail loudly. \(4\) A single interpolation point: the prompt has one placeholder, the segment text. Each barrier carries a negative control that plants the defect and requires the check to fire.

三种表示来自同一记忆单元：Raw直接保留片段且不调用模型；Summary调用一次写入器；Structured调用一次写入器，输出记忆类型、触发条件、动作、结果、经验和适用范围等字段。结构不合格时记录失败而不修复，失败写入仍计入形成成本。

> 原文证据（A21）：Raw is deterministic and uses no model: the memory is the segment itself. Summary is one writer call per segment at pinned decoding and prompt version. Structured is one writer call that emits a validated schema \(memory type, trigger, action, outcome, lesson, scope\). A malformed structure is recorded as a failure and never repaired.

> 原文证据（A21）：Formation cost belongs to the representation. Raw makes zero writer calls; Summary and Structured make one each per segment. Omitting that cost flatters the model-written representations, so we charge each its own, including writes that failed after consuming a call.

主基准为LongMemEval-V2的small层级。作者按连续相同URL的页面访问切分轨迹，得到1,889个记忆单元，中位长度7,261 tokens；这种切分保留了295道确定性评分问题中278道的可回答性，即94.2%。

> 原文证据（A25）：Our primary benchmark is the small tier of LongMemEval-V2 \(Wu et al., 2026\), where each domain has exactly one haystack, so every memory is available to every question in its domain.

> 原文证据（A25）：We segment at the page visit, the maximal run of consecutive states that share one URL, a boundary drawn by the past agent’s own navigation. This yields 1,889 memory units with a median of 7,261 tokens. Removing one unit removes a median 3.33% of its trajectory and 0.058% of the domain haystack, and segmentation preserves answerability for 278 of 295 deterministically scored questions \(94.2%\).

答案承载筛选器读取记忆文本、标准答案和评测规范，不读取问题、奖励或模型输出；只有当基准评分器将记忆文本判为正确，且同一任务在领域池中最多命中八个单元时，才标为答案承载配对。

> 原文证据（A19）：For each pair it reads three inputs: the memory’s text, the task’s gold answer, and the task’s evaluation specification. It never reads the question, a reward, or any model output, so the strata it defines are not selected on the outcome. A pair is answer-bearing \(bearing\) when the benchmark’s own scorer would mark the memory text correct against the gold answer and the test singles this memory out of its domain pool, firing on at most eight of the 865–1,024 units available to that task.

作者强调，答案承载标签只是基于答案包含关系的筛选标签，不等于实测正效用。筛选器使用标准答案，因此不可部署为检索器；检索评测采用的也只是这些筛选标签，而非所有有用记忆的完备真值。

> 原文证据（A19）：Answer-bearing is a screening label based on answer containment, not a measured positive-utility label: paired evaluation measures the effect, and screen-selected pairs can still fail while pairs outside the screen can still help.

> 原文证据（A19）：Because it consumes the gold answer, the screen cannot be deployed, and we do not propose it as a retriever. Its role is to define, with the gold answer, the answer-bearing pairs; these screen-defined labels, not exhaustive ground truth for useful memories, are what we evaluate retrieval against \(Section 5.3\).

筛选后的主实验包含同样的60条记忆，分别与答案承载任务、同任务家族但筛选未命中的匹配对照、以及随机任务配对，总计1,157个单元；比较是在同一记忆内部进行，而非使用另一组对照记忆。

> 原文证据（A26）：Each memory is paired with three strata of future evaluation tasks: answer-bearing task pairs \(bearing\); matched-control task pairs, tasks of the same family as a bearing task \(static environment, dynamic environment or procedure\) on which the screen does not fire for that memory; and the random-task stratum \(random\), unscreened tasks drawn at random, over 218 tasks in all. All three strata contain the identical 60 memories, so contrasts are paired within memory rather than against a different set of control memories. The design has 1\{,\}157 cells \(Table 1\).

主实验中，先对每条记忆计算答案承载任务与匹配对照任务的平均配对奖励增益之差，再对60条记忆取平均，得到+0.33，报告区间为\[+0.21,+0.46\]；按来源episode聚类的区间为\[+0.20,+0.47\]。

> 原文证据（A33）：For each memory, we compare its mean paired reward gain on answer-bearing task pairs with its mean gain on matched-control task pairs. Averaged over the 60 memories, this contrast is +0.33 \[+0.21,+0.46\] \(episode-clustered \[+0.20,+0.47\] ; two-way over memories and tasks \[$+0.1675$,$+0.4683$\] ; Figure 3a\).

即使筛选确认上下文中包含答案，读取模型仍在54%的答案承载配对上失败。作者认为，植入代码测试降低了“完全无法访问长上下文”这一解释的可能性，但仍不能排除定位或利用自然证据的困难。

> 原文证据（A35）：With the answer in context, the reader still fails on 54\\% of bearing cells. The planted-code test makes a simple inability to access the context less likely, while failures to localize or use natural evidence remain possible.

在全部三种表示均完成评测的277个配对上，记忆内的答案承载减对照效应为：Raw +0.3174，Summary +0.0613，Structured −0.0498，只有Raw的95%区间排除零；三者每配对平均暴露长度分别为9,228、323和238 tokens。

> 原文证据（A38）：On the 277 cells evaluated under all three representations, the paired bearing - control effect is +0.3174 for Raw \(95% CI \[$+0.192$,$+0.448$\] \). For Summary it is +0.0613 \( \[$-0.042$,$+0.164$\] \), and for Structured it is -0.0498 \( \[$-0.143$,$+0.038$\] \) \(Figure d in the supplement\). Only Raw excludes zero. Per cell, Summary exposes a mean 323 tokens, Structured 238 and Raw 9\{,\}228 .

作者将压缩后的增益降低解释为与答案承载内容丢失相一致，而不是已经证明内容保留是因果驱动因素：预算扫描同时改变了长度和内容。该结论仅涉及所测试的任务盲写入策略。

> 原文证据（A39）：Under the evaluated task-blind writing strategies, compressed representations often omit answer-bearing text and show smaller reward gains than Raw; because the sweep changes content and length together, it is consistent with, rather than proof of, retention of answer-bearing content driving the gains.

> 原文证据（A40）：The result describes one task-blind writer and prompt, whose structured schema targets procedural lessons; a writer told to keep values and identifiers might keep more bearing content.

在固定总上下文长度的补充实验中，各压缩分支和无记忆分支通过额外的非答案承载填充文本补齐到Raw分支长度，并保持记忆位置。答案承载配对上的增益仍为Raw +0.35、Summary +0.04、Structured +0.01；相对Raw，后两者分别低0.31和0.34。

> 原文证据（A40）：We re-ran the 277 representation cells with every arm of a cell given the same token count: the compressed arms and the no-memory arm were padded with further bearing-disjoint filler \(median 8\{,\}065 tokens\) up to the Raw arm’s total, the memory kept at its original position. On bearing cells Raw gains +0.35 \[+0.23,+0.49\] , while Summary gains +0.04 and Structured +0.01 ; against Raw on the same cells they lose -0.31 \[-0.44,-0.18\] and -0.34 \[-0.47,-0.21\] .

固定总上下文实验存在无记忆分支缓存键缺陷，可能让填充文本不同的请求共享响应；作者从主要数字中剔除了所有63个受影响配对，剩77个答案承载配对，并报告纳入受影响配对不改变结论。

> 原文证据（A111）：Disclosed defect: the no-memory cache key was \(trajectory, task, replicate\), so two memories from one trajectory paired with one task could share a no-memory response although their padding differs. The headline numbers exclude all 63 such cells \( n=77 bearing cells\); including them \( n=135 \) changes no conclusion:

在该领域池检索设置下，SFR-Embedding-Mistral按512-token分块检索的答案承载单元Recall@10为0.40，\[0.31,0.50\]；仅嵌入前2,000 tokens时为0.35，BM25为0.21，随机机会约为0.01。该指标衡量的是筛选标签的召回，不是完整检索系统的回答准确率。

> 原文证据（A37）：Ranking the whole pool of 865 or 1\{,\}024 units by the question, dense retrieval with SFR-Embedding-Mistral ranks, on average, 0.40 \[0.31,0.50\] of a task’s bearing units in its top ten \(recall@10\) when units are split into 512-token chunks, and 0.35 when only a 2,000-token prefix is embedded, against about 0.01 by chance. The lexical ranker BM25 reaches 0.21 , with an area under the ROC curve \(AUROC\) of 0.86 .

> 原文证据（A36）：Recall@10 measures recovery of these units, not of every helpful memory or the accuracy of a complete retrieval system.

作者只主张所测试的嵌入配置不能很好追踪效用，而不主张嵌入相似度普遍无效：96.6%的相似度来自截断前缀，往往未覆盖关键内容；此外，84.8%的配对效用为零，使Spearman相关受到大量并列值影响。

> 原文证据（A72）：First, 96.6% of the similarities are computed from a truncated prefix of the memory, and bearing content sits mostly near the end of a segment: the first N tokens retain it in 0.7% of cells against 28.9% for the last N \(main paper, Section \).

> 原文证据（A72）：Second, Spearman \\rho over an outcome that is exactly zero in 84.8\\% of cells is depressed by ties and is not what a retriever needs, which is to rank the bearing memory first. We therefore claim only that this embedding configuration does not track utility, not that embedding similarity cannot.

主效应方向跨条件保持为正，但单配对标签并不稳定：在新会话中重新随机记忆位置后，答案承载减对照效应为+0.50，\[+0.37,+0.63\]；位置变化使10%的标签发生变化，并解释了效用方差的11%。

> 原文证据（A110）：Bearing minus control, paired within memory: +0.50 \[+0.37,+0.63\] over 60 memories; episode-clustered \[+0.34,+0.67\] \( 35 episodes\); two-way \(memory \\times task\) +0.40 \[+0.26,+0.55\] . Across the three positions of a cell, the label changes in 28 of 284 cells \( 10\\% \), and in 28 of the 81 cells that move at least once \( 35\\% \); position accounts for 11\\% of the variance of \\Delta U .

同会话第二读取模型比较中，275个匹配Raw配对上的记忆内答案承载减对照效应，从第一读取模型的+0.3462变为第二读取模型的+0.6002。作者指出，增益的一部分来自第二模型无记忆表现更弱，而不代表记忆本身更好。

> 原文证据（A83）：Both readers ran in one session. Over 275 matched Raw cells on 123 tasks \( 550 replicate rows; these three counts are different units\), mean \\Delta U is +0.2182 under the first reader and +0.3164 under the second, a paired change of +0.0982 \[+0.0247,+0.1730\] .

> 原文证据（A83）：The within-memory bearing - control contrast is +0.3462 \[+0.2210,+0.4761\] under the first reader and +0.6002 \[+0.4787,+0.7144\] under the second \( 59 memories\). The no-memory arm moves by -0.0688 , so part of the gain is a weaker reader rather than a better memory.

本文没有使用等长无关内容的安慰剂分支，因此单配对标签可能包含单纯插入文本造成的扰动；作者使用分层配对对比来降低此影响，但明确不声称已完全隔离内容无关效应。

> 原文证据（A23）：We ran no placebo arm of length-matched irrelevant content, so per-cell labels include such perturbations.

> 原文证据（A23）：We therefore report effects as paired contrasts between strata, which reduce sensitivity to content-independent perturbation when its mean effect is comparable across the contrasted strata, and never as counts of labeled cells; without a placebo arm we do not claim to isolate every such effect.

作者指出，“同一记忆帮助某任务、伤害另一任务”的符号翻转率不能单独证明记忆与任务存在交互；在不含交互的纯加性模拟中，翻转率也可达53.5%—92.0%，且翻转率会随每条记忆的评测任务数增长。

> 原文证据（A22）：A flip rate is descriptive, not evidence of memory \\times task interaction: under a purely additive model \\Delta U=\\mu+a\_\{m\}+b\_\{t\} , simulated over 20 trials of 200 memories \\times 8 tasks, flip rates range from 53.5% to 92.0% with no interaction present \(Supplement \). A flip rate also grows with the number of cells per memory, so it can only be compared across groups at matched cell counts.

未检测到额外伤害不能解释为不存在伤害：答案承载组只有16个无记忆时答对、因而有机会被伤害的配对；相对随机组14.5%的伤害率，该设计在80%功效下只能检测到44%或更高的答案承载组伤害率。

> 原文证据（A114）：With 16 bearing cells able to show harm, against the random stratum’s rate of 14.5\\% , the screened design detects \(80% power, two-sided \\alpha=0.05 \) only a bearing harm rate of 44\\% or more; the null on harm is therefore weak evidence.

将形成成本计入后，压缩的效率优势取决于每次写入后的复用次数。按点估计，Summary只有在复用次数约超过5.5次时才优于Raw，但其效用区间始终跨零，因此该交点并不精确；部署中应统计每次写入后的实际暴露次数，而非实验配对数。

> 原文证据（A80）：On point estimates Summary overtakes Raw only for r\\gtrsim 5.5 , but its utility interval spans zero at every r , so the crossing point is not estimated with any precision.

> 原文证据（A80）：The relevant factor in deployment is exposures per write, not cells per memory.

作者将结果用于说明保留与暴露决策需要什么测量，而没有实现这两类策略：保留决策还需结合未来任务分布和记忆成本，本文测量的是既定评测任务集上的效用，并非部署智能体的未来回报。

> 原文证据（A45）：Our measurements inform two memory-manager decisions without implementing either: what to keep after an episode and what to show at each later step. Retention would require combining task-conditioned utility profiles with an anticipated future-task distribution and memory costs; our measurements characterize a defined evaluation task set, not a deployed agent’s future return.

单记忆插入实验无法观察记忆单元间的冗余或互补；填充文本也不含竞争性答案证据。作者认为，真实检索会出现竞争证据，因此本文答案承载效应可能大于部署系统中的效应。

> 原文证据（A48）：Single-item insertion cannot see redundancy or complementarity between units, which Shapley-style attribution could \(Yang et al., 2026\). Our filler comes from trajectories that host no bearing memory, so it never contains competing evidence; realistic retrieval would, which likely makes our bearing effect larger than a deployed system would see.

事实回忆上的正结果未延伸到测试的编码基准：Raw在SciCode上的效用为−0.01，区间\[−0.05,+0.02\]，在SWE-bench上的效用为−0.05，区间\[−0.17,+0.07\]。作者认为，当Raw本身没有可测效应时，这些基准不能判断哪种表示更能保留记忆效用。

> 原文证据（A88）：Raw’s own \\Delta U is -0.01 \[-0.05,+0.02\] on SciCode, where 122 of 127 cells are unchanged, and -0.05 \[-0.17,+0.07\] on SWE-bench. With no Raw effect to preserve or lose, a representation contrast there is uninformative about representation; these benchmarks bound where memory matters for this reader, not how it should be written \(Section S6\).

公开的v0.6-length-control快照含16,816条记录，记录配对结果和成本，但不涵盖所有后续分析，尤其不包含固定总上下文实验；公开包提供schema和验证代码，而非完整实验、分析和提示词包。作者明确要求将效用标签视为特定评测条件下的观察，不作为无条件训练目标。

> 原文证据（A49）：The frozen v0.6-length-control snapshot contains 16,816 evaluation records, with paired outcomes, costs and available text, plus schema and validation code.

> 原文证据（A98）：This snapshot was built on 2 October 2026 and does not contain every later manuscript analysis; in particular, its condition inventory does not include the fixed-total-context experiment. The public Hub package contains schema and validation code, not the complete experiment, analysis and prompt bundle.

> 原文证据（A98）：Per-pair utility labels describe the recorded evaluation conditions, rather than unconditional training targets.

## 资料来源与阅读范围

- [What Is This Memory Useful For? Measuring Task-Conditioned Utility in Long-Term Agent Memory](https://arxiv.org/abs/2611.03930v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261214-0900/items/arxiv-2b1d8043acf5/original.md)。
