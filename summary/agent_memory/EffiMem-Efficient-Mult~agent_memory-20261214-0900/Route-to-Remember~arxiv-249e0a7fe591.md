---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261214-0900
title: 'Route to Remember: Adaptive Memory Selection for LLM Agents'
source_url: https://arxiv.org/abs/2611.05636v1
source_id: paper-1edbdfd7-44e3-4301-bbe3-b9e45e9a1454
collection_original: collection/agent_memory/agent_memory-20261214-0900/items/arxiv-249e0a7fe591/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-14T15:53:47.660501+00:00'
---

# Route to Remember: Adaptive Memory Selection for LLM Agents

本文把记忆写入与读取按会话划分：每个完整会话结束后写入一次记忆，并在每个会话后通过问答评测。

> 原文证据（A14）：We call one assistant response a turn, and a session a sequence of turns spanning one period of interaction. A user’s history is then a sequence of sessions S\_\{1\},\\dots,S\_\{T\} , and the evaluation is conducted after each complete session through question answering, so memory is written once per session and read after every session.

文本记忆与权重记忆共享同一中间表示：基础模型从会话中提取带时间戳的叙述句式记忆点；文本系统直接存储并检索这些句子，权重系统则将其转成训练监督。

> 原文证据（A14）：Both memory systems we study consume the same intermediate representation for adding a session into memory: a base language model reads each session’s dialog and extracts its key memory points, each written as one narrative sentence carrying its timestamp. A text memory system stores and retrieves those sentences directly; we instead convert them into training supervision, using the same base model for the augmentation that produced the extraction.

作者认为训练数据的问答形式比单纯增加数据量更重要：直接对原始记忆点或对话做继续预训练，向问答任务的迁移较差；其采用与评测一致的问答模板，并仅对答案部分计算损失。

> 原文证据（A14）：How that supervision is shaped matters more than how much of it there is. Continued pretraining on memory points or dialogue as raw text transfers poorly to question answering; what works is generating question-answer pairs in the same prompt template used at evaluation, and training with the loss masked to the answer.

OPSD 为每位用户训练独立的 LoRA 适配器，学生在推理时不读取记忆上下文；教师使用同一基础模型，但可读取记忆窗口。教师窗口始终包含当前会话记忆点，再按从近到远的顺序加入预算容许的历史会话，而非读取全部累计记忆。

> 原文证据（A16）：We train a per-user LoRA adapter to answer without context, using the same base model conditioned on the context window as the teacher. Denoting \\pi\_\{\\theta\} for the student and \\pi\_\{\\mathrm\{base\}\} for the base model, the teacher is \\pi\_\{\\mathrm\{base\}\}\(\\cdot\\mid q,M\_\{t\}\) and the student is \\pi\_\{\\theta\}\(\\cdot\\mid q\) with no memory in the prompt. Here M\_\{t\} is not the entire accumulated memory, which eventually exceeds any context budget, but a recency-bounded window over it: the current session’s memory points, always kept, plus as many of the most recent prior sessions as fit a fixed budget, usually the context limit of the model.

OPSD 的 on-policy 机制是在学生自己采样的答案轨迹上，由教师评估相同 token，并最小化两者的分布差异；不是直接把教师生成的答案当作监督文本。

> 原文证据（A16）：Training proceeds on-policy: for a question q drawn from the pool, the student samples its own answer y\\sim\\pi\_\{\\theta\}\(\\cdot\\mid q\) , the teacher scores exactly those tokens, and we minimize the divergence between them on the sampled trajectory,

> 原文证据（A17）：Sampling from the student rather than the teacher is what keeps the objective on-policy, and it matters for both a mundane reason and a theoretical one: an off-policy variant, like supervised learning over the teacher’s answers, suffers from exposure bias and degenerates into repetition loops, scoring well below the on-policy version.

作者报告，跨会话训练时不能简单用上一会话积累后的学生充当教师，否则错误会逐步累积，导致后期遗忘曲线崩塌；用对抗式提问器扩展问题池虽有利于单会话实验，却会在多会话中因偏题而损害原生事实的保留。

> 原文证据（A17）：The first is that the teacher should not be replaced by the student: Using the accumulating student snapshot from the previous session as a teacher, the natural self-distillation choice lets errors compound across sessions, and the forgetting curve collapses late in the horizon. The second is that the question pool should stay fixed or grow only within a reasonable range. Expanding it with an adversarially trained questioner helps in a single-session probe but hurts across many sessions, where the generated questions can drift onto unrelated topics and dilute the native facts the model needs to retain.

VtR 不是在回答前仅凭问题选择记忆系统，而是先让权重记忆回答，再分别以问题和生成答案检索文本库、各取 top-k。验证器依据答案锚定的证据将回答分成支持、冲突或无支持三类；只有“支持”直接保留，否则由不加载适配器的基础模型依据两组带时间戳证据的并集重新回答。

> 原文证据（A18）：Given the student’s answer \\hat\{y\} to question q at session t , we retrieve from the text store twice, once with q as the query and once with \\hat\{y\} , taking the top k of each. A verifier then judges \\hat\{y\} against the answer-anchored evidence as supported, conflicting, or unsupported. Because it only has to emit one of three labels, the verifier is a cheap classifier rather than a second LLM agent. If the verdict is supported, the weight memory’s answer stands. Otherwise, the base model, with no adapter, re-answers from the union of both retrieved evidence sets, each memory point annotated with a timestamp, under an instruction to reply properly with the retrieved evidence.

VtR 实验中的文本库会合并或替换已失效的值，而不是简单堆积全部历史版本。作者报告，不合并时约三分之一的验证结果为冲突，合并后降至约 1%，说明文本库的更新管理是该路由机制的重要条件。

> 原文证据（A19）：More specifically, in this experiment, we retrieve against a merged store, in which superseded values have been integrated into the previous related statements or totally replaced them; without merging, a third of all verdicts come back as conflicts, while merging reduces that to about one percent.

作者对双检索键的解释是：验证需要检索“答案实际声称了什么”，再生成需要检索“问题能够回答什么”；两组证据仅部分重叠，答案锚定检索能补充单独以问题检索时未浮现的证据。

> 原文证据（A19）：The two keys are also deliberately kept distinct since verification and regeneration need different evidence: the audit should see what was actually claimed, while the regenerator should see what the question makes answerable. The two sets overlap only partially, and the answer-anchored half contributes evidence that the question alone does not surface.

论文区分原生问答评测与保留能力评测：主要结果使用 HaluMem 在问题首次可回答的会话提出问题的原生分布；保留能力则额外在 20、40 至 80 个会话后重问，并按问题年龄分别报告。

> 原文证据（A21）：HaluMem originally asks each question only in the session that first makes it answerable, and that native distribution is what all our headline numbers report. To study retention, we add a supplementary protocol that re-asks every question 20,40,\\dots,80 sessions later, which we report the results per each age to trace each memory system’s forgetting curve \(§4.3\).

主实验使用 Qwen3.5-9B 完成提取、文本库管理、训练数据准备与问答，以控制不同系统的读取模型差异；Claude Sonnet 4.6 将答案判为正确、幻觉或遗漏，指标为不给部分分的 Correct%。论文还报告配对 McNemar 检验、按用户聚类的 bootstrap 95% 置信区间和逐用户差异。

> 原文证据（A24）：One language model performs every text operation in the pipeline, including memory-point extraction, text-store management, training-data preparation, and question answering, so differences between systems are attributable to the memory rather than to the reader. We use Qwen3.5-9B for the main comparison and repeat it at a smaller scale to check that the effect is not scale-specific \(Appendix A.2\). Claude Sonnet 4.6 serves as the judge, labelling each response correct, hallucinated, or omitted, with no partial credit; we report Correct% throughout, and the absence of partial credit is worth keeping in mind for questions whose ground-truth answer is a terse label. We report paired McNemar tests over matched questions, 95\\% confidence intervals from a bootstrap clustered on users, and per-user differences, so that no claim rests on a single user’s behaviour.

作者在八位 HaluMem-Long 用户的题集上报告：OPSD 正确率为 59.9%，高于 MemOS 式检索的 47.8%、提取记忆上下文的 51.9% 和原始对话上下文的 51.3%；相对检索的优势在八位用户上均为正。该结论应限定于这一题集，而不是整个 HaluMem 用户集合。

> 原文证据（A8）：On the question set for eight HaluMem-Long users, OPSD reaches 59.9\\% , compared with 47.8\\% for MemOS-style retrieval, 51.9\\% for extracted context, and 51.3\\% for raw dialogue. The advantage over retrieval is positive for all eight users, and the comparison with extracted context and retrieval holds at 4B, 9B, and 27B.

相同增强数据上的 SFT 仅达到 36.9%，低于所有受测文本基线。作者据此把 OPSD 的优势主要归因于训练目标，而非仅仅采用参数存储；这一判断来自本文的受测训练配方比较。

> 原文证据（A28）：That this accuracy is a property of the training recipe rather than of parametric storage is shown by the weakest row in Table 1: supervised fine-tuning on the identical augmented data reaches only 36.9\\% , below every text baseline, even though its stored representation and training data match OPSD’s and only the objective differs.

权重记忆的优势集中在较新事实，并非长期保留始终占优：作者报告其正确率随问题年龄从 59.9% 平滑降至第 80 个会话后的 32.4%，而检索从 47.8% 降至 40.1%，约超过 20 个会话后检索反超。

> 原文证据（A32）：Weight memory decays smoothly instead, from 59.9 to 32.4 by age 80 . Retrieval is nearly flat, from 47.8 to 40.1 , because a top- 5 fetch is indifferent to how old a fact is. This is the precise scope condition on §4.2: weight memory’s advantage is concentrated on recent material, and retrieval overtakes it beyond roughly twenty sessions.

作者观察到内容记忆与拒答习惯具有不同的遗忘行为：从问题年龄 0 到 100，记忆边界类别正确率由 81.7% 变为 88.1%，而各内容类别明显衰退；因此，保留“应当谨慎”的行为不等于保留具体事实。

> 原文证据（A32）：Within weight memory, forgetting is strikingly non-uniform. Between age 0 and age 100 the memory-boundary category is flat, drifting from 81.7 to 88.1 , while every content category collapses. The model does not forget that it should be careful; it forgets what it knew, and keeps answering anyway.

作者将权重记忆对未记录属性的编造解释为“缺失不可检查”：文本系统能检查检索列表中是否存在字段，参数却可能给出貌似合理的值。实验中出现了数据从未包含的具体薪资和体重，而且同一问题在不同年龄下的编造不一致。

> 原文证据（A35）：The mechanism is not knowledge but inspectability: a text system reads a retrieved list, finds no such field, and reports its absence, whereas parameters offer nothing to inspect and instead supply a plausible value. The inventions are specific enough to be diagnostic, with concrete salaries and body weights produced for attributes the dataset never contained, inconsistently across ages for the same question.

拒答能力强烈依赖未知答案增强样本。在作者的消融实验中，移除这类样本使记忆边界正确率从约 88% 降至 1%，整体下降 14—16 个百分点，幻觉率升至 60%；增加未知答案或反事实样本预算、加入组合问答增强则至多持平。

> 原文证据（A36）：\(3\) Training data matters more than capacity: unknown-answer augmentation is solely responsible for the abstention ability. Removing it collapses the memory boundary from 88\\% to 1\\% and costs 14 – 16 points overall, with hallucination rising to 60\\% —while doubling the unknown/counterfactual budget or adding composite-QA augmentation is at best neutral \(Appendix A.4\).

仅凭查询特征难以判断权重记忆回答是否正确：作者报告正确与错误回答的 top-1 检索相似度几乎不可区分，而结合查询嵌入、相似度特征和提示词的分类器至多带来 0.9 个百分点提升。

> 原文证据（A38）：Query-memory similarity carries no signal at all: correct and incorrect answers have indistinguishable top- 1 similarity distributions \( 0.735 against 0.741 for weight memory, 0.737 against 0.737 for retrieval\), so every threshold degenerates into always choosing the better system. A classifier over query embeddings, similarity features and cue tokens gains at most 0.9 points, and raw query embeddings actively hurt: whether the weights happen to have memorized a fact is not legible in the question.

置信度探针需要区分“问题是否可回答”和“模型答案是否正确”：作者在固定拒答字符串长度的探针中得到可回答性 AUC 0.918，但检测模型答错的 AUC 仅为 0.516，接近随机。

> 原文证据（A38）：Controlling for that with a length-constant probe, which

> 原文证据（A39）：teacher-forces a fixed refusal string of identical token length for every question, gives a genuinely clean detector, with an area under the curve of 0.918 for answerability and negligible correlation with answer length. But it detects answerability rather than correctness: against the event that the model is wrong, the same probe is at chance \( 0.516 \).

VtR 在 HaluMem 原生问题上达到 66.1%，较 OPSD 提升 6.2 个百分点；作者报告该增益的 p 值为 2×10⁻⁶，按用户聚类的区间为 \[3.6, 8.6\]。路由并非全面改善：六类问题中五类提高，但记忆冲突类准确率下降。

> 原文证据（A39）：VtR reaches 66.1\\% , an improvement of 6.2 points over OPSD \( p=2\\times 10^\{-6\} , user-clustered interval \[3.6,8.6\] \)

> 原文证据（A8）：Answer verification with text-based regeneration adds 6.2 points over OPSD on native HaluMem questions, improving five of six categories while reducing memory-conflict accuracy.

VtR 保留原权重答案的比例为 37.9%，其余均重新生成；作者报告所有记忆边界问题都会因缺乏文本支持被标记，再生成拒答，使该类别正确率达到 99.4%。因此，这不是只对少量异常回答调用文本回退的方案。

> 原文证据（A40）：The gate keeps 37.9\\% of answers and regenerates the rest. Its behaviour is category-dependent in a way that matches the per-category picture \(Table 8, Appendix A.7\): it improves five of six categories, and every memory-boundary question is flagged, correctly, since nothing in the store supports an unanswerable question, and the regenerated answer is a refusal, which lifts that category to 99.4\\% .

LoCoMo 实验将全部会话合并成一份记忆，并在完整对话结束后统一问答，因此这一实验不能提供随问题年龄变化的保留曲线。

> 原文证据（A33）：LoCoMo asks all questions once after the full conversation, so there is no notion of question age; we therefore pool every session into a single memory and report end-of-conversation accuracy per LoCoMo category \(single-hop, temporal, multi-hop, open-domain, and adversarial, the last being unanswerable-from-context questions that should be refused\).

LoCoMo 上 OPSD 与提取文本记忆的总体差距很小：46.9% 对 46.4%，两者均高于 SFT 的 16.9%；不能把 HaluMem 上较大的领先幅度直接外推到该基准。

> 原文证据（A33）：OPSD matches extracted text memory on the content categories \(single-hop 70.2 vs 69.3 , temporal 61.3 vs 61.7 , multi-hop 33.5 vs 33.3 \) and edges it overall \( 46.9 vs 46.4 \), while both crush SFT \( 16.9 \); raw full-context again loses on temporal questions \( 7.2 \), where a whole conversation in the window obscures when each fact was held.

权重记忆把成本前置到写入：除提取和问答增强外，还需蒸馏训练，而训练开销并未计入 token 账单。作者报告其读取输入 token 约为全文上下文的万分之一、检索的五分之一；这属于查询 token 节省，不能等同于完整部署成本下降。

> 原文证据（A29）：weight memory front-loads the cost into writing — extraction, QA augmentation, and a distillation pass not billed in tokens — and then reads only the query tokens, four orders of magnitude fewer than full context and a factor of five below retrieval.

作者按表中 token 账估算，OPSD 相对全文上下文约需每份记忆被查询 600 次才能抵消额外写入 token；相对已很便宜的检索，平衡点约为 10⁵ 次查询。这支持高复用或共享记忆的成本论证，而不是低频个人历史必然更便宜的结论。

> 原文证据（A29）：Against full context, OPSD’s roughly 150 M extra write tokens are repaid after about 600 queries per stored memory, since each query saves about 2.4\\times 10^\{5\} input tokens. Against retrieval the break-even is far higher, on the order of 10^\{5\} queries, because retrieval is already cheap to read \(about 310 input tokens saved per query against a 57 M-token extra write\): weight memory dominates full context almost immediately but only overtakes retrieval on cost under very heavy, highly shared query load.

评测裁判存在拒答判定不一致：作者检查发现，约五分之一被标为记忆边界“幻觉”的权重回答其实是有效拒答，而几乎相同的文本系统拒答却被判正确；据此作者估计真实编造率约为所报告值的 80%。

> 原文证据（A35）：About a fifth of the boundary “hallucination” verdicts are in fact valid abstentions scored wrong while a near-identical text refusal was scored correct, so the true fabrication rate is roughly 80\\% of the stated one; this is one instance of the rubric artifacts catalogued in Appendix A.11.

## 资料来源与阅读范围

- [Route to Remember: Adaptive Memory Selection for LLM Agents](https://arxiv.org/abs/2611.05636v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261214-0900/items/arxiv-249e0a7fe591/original.md)。
