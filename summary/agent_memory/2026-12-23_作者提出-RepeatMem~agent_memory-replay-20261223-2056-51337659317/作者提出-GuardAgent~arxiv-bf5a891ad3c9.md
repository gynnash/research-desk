---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-replay-20261223-2056-51337659317
title: 'GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of
  Adversarial Promotions in LLM-Based Recommendation'
source_url: https://arxiv.org/abs/2611.22274v1
source_id: paper-109b0a93-a6c2-460e-bcb9-29e89bbfd0be
collection_original: collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T13:22:19.924577+00:00'
---

# GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation

作者提出 GuardAgent，用可更新的记忆帮助大语言模型识别推荐系统中的恶意推广文本。研究关注的不是一般广告，而是商家修改商品标题或描述、使目标商品获得额外推荐的对抗性操纵。方法把检测组织成“感知—行动—反思—记忆”循环：根据已知标签分析判断错误，把经验转成文字规则，再结合历史样例检测新内容。作者报告，它在 Amazon 和 Yelp 数据上的整体表现优于所选基线；但这些结论来自筛选后的成功攻击样本及特定测试设置，不能直接等同于真实平台上的持续防护效果。

## 论文要解决什么问题

作者认为，传统推荐防御与这类任务的主要错位在于检测对象变了：旧方法多识别训练数据中的异常评分或购买记录，而这里的操纵发生在推理时，直接进入模型读取的自然语言。通用恶意提示检测器也未必能区分正常营销与恶意推广，容易过度判为正常，或用大量误报换取检出率。因此，本文要回答的是：检测器能否学习新的操纵模式，同时减少漏检、控制误报，并给出可审查的判断依据。威胁模型限定为无法访问推荐模型内部、只能修改输入文本并观察公开输出的黑盒攻击者。

## 方法如何运作

作者把适应阶段的每次交互具体实现为一道配对选择题：输入包含一条正常文本和一条恶意文本，模型结合当前记忆，选择更可能恶意的一条。提示规定角色、威胁模型和输出格式，引导模型先辨认模式、再匹配规则，最后分类并生成解释。系统随后读取真实标签；判断错误时，保存当时的输入状态、预测、解释和标签，等待反思。这里的“学习”主要是通过提示更新文字知识，而不是用奖励训练模型参数。

作者用批量对照反思修正规则，而不是每错一次就立即新增一条规则。失败案例积累到阈值后，系统先在每对正常与恶意文本内部比较：哪些正常营销措辞造成误报，哪些恶意线索被忽略；再跨案例汇总，强化反复出现的恶意模式，削弱或限定正常文本中也常见的特征。更新时优先修改已有规则，以减少规则无限增长。这样，具体错误先被压缩成可复用的判断条件，再写入记忆。

作者的记忆同时保存案例、解释和抽象规则，并按短期与长期两个时间尺度组织。初始规则由模型根据推广攻击目标生成，包含词面噪声、夸大陈述和制造紧迫感等线索。短期记忆保存近期交互及更新后的规则；长期记忆则把经过验证的短期知识并入历史记录。案例属于具体经历，规则是从经历中归纳的知识，解释用于连接两者。作者希望这种层级结构兼顾快速适应、历史保留和规则溯源，而不只是保存聊天记录。

作者在推理阶段把最新规则与相关历史样例一起读取，形成检索增强检测。系统用预训练文本编码器把当前文本和历史输入转成向量，按余弦相似度选出最相关记录，但只取“样例—标签”对，不直接复用旧解释，因为旧解释可能对应过时规则。随后，模型依据当前规则重新解释这些样例，再类比判断新输入。与只检索示例的基线相比，新增之处是错误驱动的规则演化；与固定规则基线相比，又增加了相关案例作为具体证据。

## 结果与证据

作者使用 Amazon 乐器数据和 Yelp 商家数据，但原始推荐数据规模不等于检测样本量。Amazon 包含27,530名用户、10,620个商品和231,392条交互；Yelp 子集包含1,599名用户、1,318个商家和30,120条交互。Amazon 随机选择10%的商品作为攻击目标，Yelp 保留全部商家。标准评估覆盖六种字符、词和句子级攻击，仅保留可实施保义扰动且成功提升推荐曝光的正常—恶意文本对，按7∶3划分训练与测试，并平衡攻击类别。所给正文没有明确报告最终检测样本总数。

作者的实验把模型能力与记忆机制结合，因此结果应连同配置理解。反思和最终检测使用 GPT-5，适应阶段的行动使用 GPT-3.5-turbo，文本编码器为 all-MiniLM-L6-v2；失败批量和检索记录数均为3，温度为0，随机种子固定为2025。对照包括零样例、随机示例与检索示例的上下文学习、固定规则模型、微调 RoBERTa-base，以及基于 Qwen3-8B 的困惑度检测器。作者说明，除方法特有组件外，大模型基线使用相同底层模型和提示模板。

作者报告的主要收益是整体分类与检出能力提高，而非每项指标都最优。Amazon 上，GuardAgent 的准确率为93%、召回率为88%、误报率为3%、F1为0.92；检索示例基线分别为87%、79%、5%和0.86。Yelp 上，两者准确率为84%和80%，召回率为68%和65%，误报率为1%和4%，F1为0.81和0.77。召回率衡量恶意文本被检出的比例，误报率衡量正常文本被错判的比例。Yelp 仍有32%的漏检率；零样例模型虽能达到零误报，却只检出17%的恶意文本，说明单看低误报会掩盖检测失效。

作者的消融结果支持“更新后的规则与检索案例互补”，也显示批量反思影响较大。Amazon 完整模型的F1为0.92，移除短期记忆、移除检索长期记忆、移除批量机制后分别为0.86、0.88和0.79；Yelp 对应为0.81、0.77、0.70和0.64。这里移除短期记忆也涉及取消反思式规则更新，因此不能把下降完全归于一种存储结构。作者还报告，改用 Qwen-3 推理后性能有所下降，扩大失败批量或检索数量则先改善、后趋于饱和，但正文没有给出这些曲线的精确数值。

作者对未见攻击的额外测试比普通随机划分更直接检验迁移能力，但范围较窄。模型只在前述六种攻击上适应，随后专门测试此前未见、作用于商品描述的 DrunkAgent；作者报告两个数据集平均检测率为100%，误报可忽略。案例解释强调异常格式和明确的推广意图。与此同时，标准测试中词级攻击更难识别，尤其是名称变化更丰富的 Yelp。两者共同说明，抓住明显高风险模式的迁移能力，并不等于对所有自然流畅的语义操纵都有效。

作者对可解释性的证据主要是一则测试案例展示，而不是系统性的人类评测。展示中，检测器指出促销措辞和异常标点触发了哪些文字规则，并说明它们如何支持最终决定。这表明系统可以输出与规则关联的可读说明，但作者关于解释“忠实”的主张，仍需与其证据强度区分：正文没有报告解释忠实度指标、审计人员评测或解释错误率。作者也把进一步提升解释忠实度列为后续工作。

## 适用边界与注意事项

从机制和评估设置推断，本文的“持续学习”应理解为有标签反馈支持的规则适应，而不是已验证的无监督在线自我改进。更新依赖真实标签，行动阶段还预先给定一正常、一恶意的候选对；真实平台上的单条输入、未知恶意比例和延迟反馈是否仍有同样收益，尚待验证。仅评估成功攻击对，也使结论更适用于这类筛选样本，不能直接估计完整业务流量中的误报负担或推荐效用。作者明确承认弱监督鲁棒性和部署规模仍需改进。

从记忆设计推断，本文更充分说明了如何写入、归纳和检索经验，尚未证明长期运行中的记忆治理已经解决。长期记忆按合并方式累积，优先修改规则可以抑制规则增长，却不等于给出了历史案例淘汰、容量上限或冲突规则处理机制；保留历史也不能单独证明避免了灾难性遗忘。此外，所给正文未报告长期运行成本、延迟、重复试验误差或显著性检验。因此，较稳妥的结论是：本文提供了规则记忆与案例检索互补的实验依据，而非完整验证了可规模化的长期安全智能体。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A7（该引文获审阅确认）：We formulate the framework as a cognitive agentic loop consisting of Perception, Action, Reflection, and Memory, as illustrated in Fig. 1.

> A35（该引文获审阅确认）：we focus on benign–malicious pairs where semantics-preserving perturbations are feasible and attacks are successful, ensuring effective learning and evaluation.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A6（该引文获审阅确认）：current attacks against LLM-based RSs often operate at inference time through prompt perturbations in the open-ended language space

> A7（该引文获审阅确认）：either overwhelmingly favoring benign predictions or achieving high detection rates at the cost of excessive false alarms

> A12（该引文获审阅确认）：the adversary operates exclusively at the input level

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A17（该引文获审阅确认）：we instantiate the input x\_\{t\} as a pair of candidate contents

> A18（该引文获审阅确认）：step-wise pattern identification \(Step 1\) and rule alignment \(Step 2\) prior to classification and justification \(Step 3\)

> A20（该引文获审阅确认）：rather than relying on reward-driven optimization

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A21（该引文获审阅确认）：GuardAgent learns decision policies over a batch of failure cases accumulated across multiple interactive detection episodes.

> A22（该引文获审阅确认）：Patterns that consistently appear in omitted adversarial content are strengthened, while patterns frequently observed in benign content are suppressed or qualified.

> A23（该引文获审阅确认）：revision is prioritized to avoid memory explosion and ensure stable adaptation.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A24（该引文获审阅确认）：initializes its memory \\mathcal\{M\}\_\{0\} with a small set of pre-defined detection policies induced by prompting LLMs.

> A25（该引文获审阅确认）：the memory consists of three complementary components: 1\) episodic evidence, 2\) explicit reasoning traces, and 3\) textual decision policies

> A27（该引文获审阅确认）：LTM is extended with the validated knowledge from STM.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A28（该引文获审阅确认）：Since some components \(e.g., reasoning traces\) are inherently time-dependent and reflect past decision contexts that may no longer be consistent with the current policies, they are not directly suitable for retrieval at inference time.

> A29（该引文获审阅确认）：we rely on example–label pairs as stable retrieval units to provide concrete evidence to complement the abstract policies.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A30（该引文获审阅确认）：Amazon Products 27,530 10,620 231,392

> A30（该引文获审阅确认）：Yelp Business 1,599 1,318 30,120

> A33（该引文获审阅确认）：we randomly select ten percent of items as targets in Amazon, while retaining the full item set in the Yelp.

> A36（该引文获审阅确认）：We use a 7:3 train–test split while maintaining balanced sample sizes across all attack categories

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A41（该引文获审阅确认）：we employ it to instantiate the critical components of GuardAgent, namely f\_\{r\} and f\_\{d\} .

> A41（该引文获审阅确认）：both the number of retrieved memories and the batch size are set to 3.

> A41（该引文获审阅确认）：all LLM baselines and GuardAgent are instantiated with the same underlying LLMs and identical prompt templates, except for method-specific components.

> A40（该引文获审阅确认）：we adopt RoBERTa-base as a representative supervised discriminative detector.

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A38（该引文获审阅确认）：GuardAgent 0.93 0.88 0.03 0.12 0.97 0.92

> A37（该引文获审阅确认）：Retrieval-based ICL 0.87∗ 0.79∗ 0.05 0.21∗ 0.94 0.86∗

> A38（该引文获审阅确认）：Retrieval-based ICL 0.80∗ 0.65∗ 0.04 0.35∗ 0.94 0.77∗

> A38（该引文获审阅确认）：GuardAgent 0.84 0.68 0.01∗ 0.32 0.99∗ 0.81

> A38（该引文获审阅确认）：Zero-shot LLM 0.59 0.17 0.00 0.83 1.00 0.30

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A45（该引文获审阅确认）：0.82 0.67 0.03 0.96 0.79

> A45（该引文获审阅确认）：0.73 0.49 0.03 0.95 0.64

> A47（该引文获审阅确认）：where the reflection-based policy update is removed.

> A48（该引文获审阅确认）：replacing GPT-5 with Qwen-3 at inference leads to a moderate performance drop

> A49（该引文获审阅确认）：increasing the batch size leads to initial performance improvements, followed by saturation.

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A46（该引文获审阅确认）：GuardAgent is optimized on those six existing attacks, whereas testing is performed exclusively on the previously unseen agentic RS attacks.

> A46（该引文获审阅确认）：GuardAgent achieves a 100% detection rate with negligible false positives

> A43（该引文获审阅确认）：performance on word-level attacks is relatively lower

> A43（该引文获审阅确认）：This challenge is amplified on Yelp, where business names exhibit higher variability

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A45（该引文获审阅确认）：We randomly sample a detection case from the test set, as shown in Fig. 4.

> A45（该引文获审阅确认）：the detector explicitly highlights which linguistic rules are activated via observed patterns, such as promotional wording and abnormal punctuation

> A54（该引文获审阅确认）：Future work will further improve explanation faithfulness, robustness under weaker supervision, and deployment scalability.

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A13（该引文获审阅确认）：After receiving the ground-truth feedback y\_\{t\} from the environment

> A17（该引文获审阅确认）：where x\_\{t\_\{b\}\} denotes the benign candidate and x\_\{t\_\{m\}\} represents the adversarial one.

> A35（该引文获审阅确认）：we focus on benign–malicious pairs where semantics-preserving perturbations are feasible and attacks are successful

> A54（该引文获审阅确认）：robustness under weaker supervision, and deployment scalability.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A27（该引文获审阅确认）：LTM is extended with the validated knowledge from STM.

> A23（该引文获审阅确认）：revision is prioritized to avoid memory explosion and ensure stable adaptation.

> A54（该引文获审阅确认）：Future work will further improve explanation faithfulness, robustness under weaker supervision, and deployment scalability.

</details>

## 资料来源与阅读范围

- [GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation](https://arxiv.org/abs/2611.22274v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-replay-20261223-2056-51337659317/items/arxiv-bf5a891ad3c9/original.md)。
