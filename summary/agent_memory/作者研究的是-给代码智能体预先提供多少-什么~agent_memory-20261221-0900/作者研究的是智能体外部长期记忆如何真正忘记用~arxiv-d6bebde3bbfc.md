---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261221-0900
title: 'Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure
  for LLM-Agent Memory'
source_url: https://arxiv.org/abs/2611.18133v1
source_id: paper-3eb66507-5264-41b5-bee1-e6db9b801a34
collection_original: collection/agent_memory/agent_memory-20261221-0900/items/arxiv-d6bebde3bbfc/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-22T16:23:12.922711+00:00'
---

# Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory

作者研究的是智能体外部长期记忆如何真正“忘记”用户输入：删除原消息之后，模型写出的摘要、事实和向量仍可能保留信息。作者提出 LinEra，让记忆的解密能力沿来源依赖关系绑定，使一次遗忘同时阻断原输入及其衍生记忆。实验报告表明，这能消除所测渠道中的泄漏，但可能连带删除大量有用记忆；缩小写入上下文并重新生成受影响记忆可以缓解代价。这一结论以完整记录写入上下文、保护遗忘前的秘密状态为条件，不等于清除模型权重中的知识。

## 论文要解决什么问题

作者指出，长期记忆的难点是信息会在对象之间继续传播，而不只是留在原消息里。典型流程先检索旧记忆，再把旧记忆与新消息交给模型生成事实或摘要，之后又将这些产物用于新一轮写入。因此，原消息、衍生文本、向量索引和备份需要共同考虑。逻辑删除依赖存储层后续行为；逐对象或逐时期销毁密钥虽能保护被删对象，却不会自动处理模型已经生成的副本。这里研究的是外部记忆擦除，而不是修改模型权重的机器遗忘。

## 方法如何运作

作者首先用“来源图”描述记忆依赖：用户消息、工具结果和文档片段是源对象，摘要、抽取事实和向量是衍生对象，父节点表示生成时使用的先前对象。其完整记录规则把写入提示中出现的所有对象都列为父节点，包括检索结果和近期消息，而不判断模型究竟引用了哪一条。相比之下，实验中的归因规则只选与产物向量最相近的三个上下文对象。完整规则更保守：即使某条输入只是被模型看见、未明显出现在输出里，也会建立依赖。

作者把来源依赖进一步变成密钥依赖，而不是仅将来源图用于事后寻找并删除副本。源对象使用可穿孔伪随机函数生成密钥；这里的“穿孔”指更新秘密状态，使指定对象的密钥不能再由当前状态计算出来。衍生对象的密钥同时依赖全部父对象密钥及自身的独立输入，文本经认证加密后保存，标签和父列表保持公开。读取时沿图计算所需密钥；遗忘一个对象后，其后代也失去解密条件。这个对象自身的独立输入还允许单独遗忘一条衍生事实及其后代。

作者将同样的保护扩展到向量索引和运行状态，避免只加密文本。向量按分片保存，每片密钥依赖所有成员；遗忘前先解开相关分片，更新秘密状态后移除受影响成员并重建，旧分片副本也随之无法解密。搜索则在内存中解密、缓存并扫描分片。秘密状态通过临时文件、同步落盘和重命名提交，遗忘同时清除相关内存密钥缓存，后台轮换可压缩不断增长的状态。因此，“一次穿孔”是密码擦除的核心，但完整系统仍需遍历影响范围、清缓存和重建索引，并非整项操作恒定成本。

作者在 mem0 2.2.1 中用约 140 行适配代码捕获来源：先将输入消息写为源对象，再收集调用期间检索或读取的记忆，随后把它们赋给新增或更新记忆作为父节点。框架交给模型的最近十条消息也必须计入。作者还将原本落盘的明文历史改为仅驻留内存。为降低连带损失，作者提出两种办法：只从短窗口抽取记忆，不回读旧摘要；或者在遗忘后，用仍可读取的输入重新生成受影响会话或窗口的记忆。重新生成的产物重新记录父节点，不恢复被遗忘输入。

## 结果与证据

作者的对照实验先固定模型产物，再比较存储机制，以免把生成差异误当作擦除效果。主实验用四位量化的 Qwen2.5-1.5B，在 LoCoMo 前五段长对话的 128 个会话、2,795 轮消息上生成 967 条衍生记忆；每次写入检索三个旧记忆，生成摘要和最多八条事实。所有方案回放相同文本日志，只改变父节点记录和加密机制。另用 Llama-3.2-3B 检查跨模型现象，并用十六位 Qwen2.5-7B 在单张 H100 上扩展到全部十段对话。

作者报告，完整来源记录决定了擦除是否覆盖衍生信息。主实验插入并遗忘 35 条人工秘密消息，检查可读文本、文件残留、向量识别和后代主题四类渠道。逻辑删除有 35 条通过至少一个渠道暴露，逐对象与逐时期密钥各有 22 条暴露；LinEra 的三对象归因规则仍暴露 3 条主题，完整规则则为零。代价是完整规则擦除了 526 个对象，归因规则仅擦除 56 个。零泄漏是这些测试的结果，不能单凭实验推出所有场景都安全；论文另外给出形式化安全论证。

作者发现，遗忘的主要可用性成本由一条记忆背后涉及多少源消息决定，而不只是直接父节点数量。若一条记忆涉及 f 条源消息，随机遗忘比例为 p，其存活概率近似为 \(1-p\) 的 f 次方。主实验完整规则下，每条衍生记忆平均有 167.1 个源祖先，遗忘 1% 消息会擦除 74.8% 衍生记忆。在另一次仅覆盖前两段对话的实际写入对照中，四轮窗口把平均源消息数从 126.2 降至 3.8，使同样遗忘率下的擦除比例从 64.4% 降至 3.9%。两组比例对应不同实验范围，不能混为同一对照。

作者报告，保留原始消息与缩小写入窗口都能缓解回答能力损失，但机制不同。主实验的检索指标是前十条结果中是否命中证据会话；仅检索衍生记忆时，遗忘 1% 后命中率由 63.2% 降到 18.9%，同时允许检索加密原始消息时则由 79.5% 降到 70.2%。在前两段对话的 60 道问题上，四轮窗口的无遗忘 token F1 为 24.1%，高于整会话写入的 12.9%，遗忘 1% 后仍为 24.1%。F1 衡量答案词元重合程度；评测只计证据消息仍存活的问题，不要求系统回答本应忘记的内容。

更大模型的实验延续了泄漏与可用性的权衡。作者在全部十段 LoCoMo 对话上植入 71 条秘密；会话写入下，逻辑删除暴露 70 条，逐对象或逐时期密钥暴露 67 条，完整规则为零。7B 模型在 1,323 道问题上的会话写入 F1 从 27.8% 降到遗忘 1% 后的 13.8%，重新生成后回到 27.9%；四轮窗口则从 31.8% 降至 30.7%，重新生成后为 31.8%。扩展的 100 个 LongMemEval-S 历史中，77 道合格问题也呈现重新生成恢复表现的趋势。这支持所测设置中的缓解效果，不是所有记忆任务的统一增益。

作者的集成和规模实验显示，实际代价既取决于来源图，也取决于检索实现。60 条消息的 mem0 案例中，默认删除后仍有 6 个秘密留在历史库；接入 LinEra 后未检出秘密，但 130 条记忆仅剩 3 条，说明默认上下文会造成很大的连带损失。百万对象合成测试采用平坦来源图，写入约 0.28 毫秒、冷密钥缓存读取约 0.16 毫秒、遗忘中位数约 9.05 毫秒；这些数字不能套用到深链依赖。全分片热扫描搜索需 326 毫秒，是主要成本，作者建议生产环境增加分片内近似索引。

## 适用边界与注意事项

作者的安全目标针对遗忘完成后取得全部历史存储和当前密钥的对手，不覆盖遗忘前已经泄露的秘密状态、已被复制出去的内容、遗忘时的内存或运行侧信道。来源封闭性的论证还假设源输入相互独立：若用户在另一条消息重复同一秘密，只忘掉其中一条不会清除该事实。来源图形状、对象大小和创建时间保持公开，因此内容擦除不等于隐藏交互结构。模型权重中的既有知识也不在这一存储方案的保护范围内。

本次材料提供了完整抽取的论文正文，但未提供附录全文，也不能据文本抽取确认图形和数学排版。因此，上述实验数值与机制说明属于对作者正文报告的解读，不是独立复现，也不代表附录安全证明已逐步核验。论文明确指出模型最大为 7B，尚未测试前沿模型；量化模型换用硬件或推理引擎会改变部分答案，故只在同一表内比较条件。作者留下的开放问题是隐藏来源图结构，以及把外部存储擦除与模型权重遗忘连接起来。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A71（该引文获审阅确认）：The price is a larger forgetting radius, which follows a simple fan-in law and which small-context writing and re-derivation bring down sharply.

> A70（该引文获审阅确认）：Lineage capture assumes that the hook sees the whole prompt; tools that read memory outside the framework would bypass it.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A10（该引文获审阅确认）：Later retrievals bring these memories back into new prompts, so memories are written from memories.

> A6（该引文获审阅确认）：erases the targeted object but not the memories that the model derived from it.

> A13（该引文获审阅确认）：Machine unlearning removes the influence of training data from model weights \[19\]; it is complementary to our work, which concerns external memory.

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A15（该引文获审阅确认）：A source object is an input that the agent received: a user message, a tool result, a document chunk.

> A16（该引文获审阅确认）：P\(d\) is every object whose plaintext is in the writer’s context when d is written:

> A16（该引文获审阅确认）：the three context objects whose embeddings are closest to d

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A22（该引文获审阅确认）：It returns a new key K\_\{\\\{x\\\}\} that still computes F\(K,y\) for every y\\neq x , but reveals nothing about F\(K,x\) .

> A23（该引文获审阅确认）：The tags and the parent lists are stored in clear next to the ciphertext.

> A23（该引文获审阅确认）：Forgetting a wrong fact punctures the fact and its descendants only.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A26（该引文获审阅确认）：Search decrypts and caches the shards in RAM and scans them;

> A25（该引文获审阅确认）：A forget request is durable as soon as the new state is on disk;

> A37（该引文获审阅确认）：Object keys are memoised in RAM; a forget request drops the cached keys of its closure.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A27（该引文获审阅确认）：every memory that mem0 then inserts or updates receives the context as parents.

> A27（该引文获审阅确认）：The wrapper therefore keeps that history in RAM only.

> A28（该引文获审阅确认）：The new memories get sound parents.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A41（该引文获审阅确认）：128 sessions and 2,795 turns.

> A41（该引文获审阅确认）：only the recorded parents and the cryptography differ.

> A40（该引文获审阅确认）：Qwen2.5-7B-Instruct in 16-bit precision

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A45（该引文获审阅确认）：In total 22 of the 35 forgotten canaries leak.

> A45（该引文获审阅确认）：LinEra with the sound rule leaks nothing through any channel.

> A45（该引文获审阅确认）：526 objects to do so, against 56 for the attributed rule:

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A46（该引文获审阅确认）：167.1 source ancestors.

> A47（该引文获审阅确认）：a memory survives a random forget rate p with probability about \(1-p\)^\{f\}

> A47（该引文获审阅确认）：64.4% to 3.9%

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A49（该引文获审阅确认）：from 63.2% to 18.9% at 1%

> A51（该引文获审阅确认）：F1 24.1 against 12.9

> A48（该引文获审阅确认）：score only the questions whose evidence turns all survive

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A58（该引文获审阅确认）：The sound rule leaks none in either setting.

> A60（该引文获审阅确认）：Over 1,323 LoCoMo questions

> A60（该引文获审阅确认）：On LongMemEval-S \(77 eligible questions, standard deviation about 3.6 points\)

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A64（该引文获审阅确认）：only 3 of the 130 memories survived

> A65（该引文获审阅确认）：9.05 ms \(median\) at 10^\{6\} objects.

> A66（该引文获审阅确认）：all shards \(326 ms at 10^\{6\} \) is the main cost

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A19（该引文获审阅确认）：It does not see the secret state S of the store before the forget requests.

> A17（该引文获审阅确认）：Let the sources be independent random variables

> A18（该引文获审阅确认）：forgetting one message does not forget the code

> A35（该引文获审阅确认）：The lineage graph, object sizes and creation times are in clear:

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A70（该引文获审阅确认）：Our LLM experiments use open models of at most 7B parameters:

> A70（该引文获审阅确认）：we compare conditions only within a table computed on one machine.

> A71（该引文获审阅确认）：Two questions remain open: hiding the shape of the lineage graph, and connecting storage-level erasure with the unlearning of model weights.

</details>

## 资料来源与阅读范围

- [Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory](https://arxiv.org/abs/2611.18133v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261221-0900/items/arxiv-d6bebde3bbfc/original.md)。
