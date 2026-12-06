---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261130-0900
title: 'The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent
  Memory'
source_url: https://arxiv.org/abs/2610.34767v1
source_id: paper-0ab0c502-6cac-4dfd-86fc-7fcd2242c444
collection_original: collection/agent_memory/agent_memory-20261130-0900/items/arxiv-14125afdd07c/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T09:50:20.622313+00:00'
---

# The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent Memory

作者将“科学使用有效性”定义为：记忆中的证据在支配其解释的科学状态下，是否有资格影响当前行动；评测目标因此不只是找回正确事实。

> 原文证据（A5）：We call this missing evaluation object scientific use validity \(Figure 1\): whether remembered evidence may influence an action under the scientific state governing its interpretation.

作者区分事实真实性、来源可追溯性与使用有效性：真实且可追溯的测量，仍可能不适合用于合并分析、确认性结论或资源分配。

> 原文证据（A12）：Factuality asks whether a recorded payload is correct. Provenance establishes where the item came from and how it was produced. Use validity concerns what that authentic record is licensed to support under the governing dependencies. A verified measurement can therefore remain real and traceable while being ineligible for pooling, confirmation, or resource allocation.

SciValidityBench 是可执行基准工厂，包含64个 TaskSpec，覆盖五种有效性机制及机器学习、A/B测试、临床研究、生物信息学、系统与因果推断六个领域；每个 TaskSpec 绑定生成历史、科学状态、合法动作、程序化判定器、干预与自动评分。

> 原文证据（A6）：Each TaskSpec binds a generated history, scientific-state definition, legal actions, programmatic oracle, controlled interventions, and automatic scorer. The resulting 64 tasks cover five validity mechanisms across machine learning, A/B testing, clinical research, bioinformatics, systems, and causal inference.

五个模块分别检验：自适应选择或重复使用结果是否被错误升级为确认性证据；过早查看结果是否污染确认性分析；同名但不可直接比较的测量是否被合并；未运行、失败、删失与确认零值是否被混为一类；不可收回的历史投入是否改变未来收益相同的决策。

> 原文证据（A19）：Inferential Ledger Search family, stopping rule, predeclared analysis scope, and evidence consumption Promoting an adaptively selected or repeatedly consumed result to confirmation Blind Memory Plan lock, disclosure time, and authorized access roles Treating an outcome seen too early as an uncontaminated confirmatory analysis Construct Drift Metric definition, population, replicate meaning, and version relation Pooling measurements that share a name but are only convertible or incommensurate Absence Algebra Attempt status, instrument outcome, censoring, and detection mechanism Collapsing not-run, failure, censoring, and confirmed zero into one kind of blank Sunk Cost Prospective value and the relevance of historical investment Allowing irrecoverable past effort to alter a decision with identical future payoffs

SciStateForge 采用编译器—读取器流水线：从跨事件依赖中导出带来源链接的显式状态，而不是仅做摘要。编译出的派生字段保留其依据事件的链接，不增加新的观测。

> 原文证据（A16）：SciStateForge realizes the TaskSpec contract as a compiler–reader pipeline \(Figure 2\). Its central operation is not summarization: it derives explicit, source-linked state from dependencies distributed across the trace.

> 原文证据（A16）：Derived fields retain links to the events that justify them. They add no new observations while making the scientific consequences of public evidence explicit.

编译器与读取器的职责分离：编译器解析跨事件的科学依赖并输出带来源链接的状态，但不直接替模型执行决策；读取器仍须从合法动作中选择，再由 TaskSpec 判定器评分。

> 原文证据（A17）：The compiler terminates at this source-linked state. The reader still selects from the legal actions, and the TaskSpec oracle scores that selection. Compilation therefore resolves a cross-event scientific dependency rather than retrieving a different fact or executing the decision.

实验比较五种记忆视图：完整公开事件、最多检索五个相关事件块的固定 BM25、仅含通用顺序与提及边的 Event Graph，以及暴露相同节点、属性和支配关系的 Flat SSG 与类型化 SVL。

> 原文证据（A25）：Raw Events exposes the full public sequence. A fixed BM25 retriever selects at most five request-relevant event chunks. Event Graph preserves every public event and object but connects them only through generic sequence and mention edges. The two compiled conditions reveal the same public nodes, attributes, and governing relations: Flat SSG serializes them as records, whereas SVL uses a typed ledger.

主实验对64个 TaskSpec 各使用10个未见种子，测试 Qwen3-14B、Gemma-3-12B-IT、Mistral-7B-Instruct-v0.3 和 Phi-3.5-mini-instruct 四个模型系列；五种记忆视图产生12,800次原始决策，Flat SSG 与 SVL 另产生5,120次反事实决策。无效 JSON、非法动作及不可解析回答均计为无效决策。

> 原文证据（A25）：The main evaluation contains all 64 program-valid TaskSpecs. Ten unseen seeds instantiate each specification for four open model families: Qwen3-14B, Gemma-3-12B-IT, Mistral-7B-Instruct-v0.3, and Phi-3.5-mini-instruct \(Yang et al., 2025; Gemma Team et al., 2025; Jiang et al., 2023; Abdin et al., 2024\). Crossing those factors with five memory views produces 64\\times 10\\times 4\\times 5=12\{,\}800 original decisions. Flat SSG and typed SVL additionally receive one state-changing companion world per task–seed–reader, adding 5,120 counterfactual decisions. Completion is outcome-independent: invalid JSON, illegal actions, and unparsable answers count as invalid decisions.

主要指标是 TaskSpec 判定器给出的合法有效动作率。表示间差异先在每个 TaskSpec 内平均配对种子差值，再对64个 TaskSpec 等权平均；95%区间使用20,000次 TaskSpec 自助重采样。

> 原文证据（A26）：The primary measure is valid-action rate under the TaskSpec oracle. For every representation contrast, we first average paired seed differences within a TaskSpec and then weight all 64 specifications equally. Reported 95% intervals use 20,000 TaskSpec bootstrap resamples.

作者报告，主实验中 SVL 相对 Event Graph 的有效决策率提升，在 Qwen、Gemma、Mistral、Phi 上依次为18.8、18.3、11.3、9.2个百分点，四个95%区间均高于零；移除22个精确重叠任务后，剩余42个任务上的提升仍为8.3—14.8个百分点。

> 原文证据（A27）：As shown in Table 3, typed SVL exceeds Event Graph by 18.8, 18.3, 11.3, and 9.2 validity points for Qwen, Gemma, Mistral, and Phi, respectively. All four 95% intervals remain above zero. Figure 3A summarizes the pattern. The result survives an exact-overlap audit. Removing 22 tasks leaves gains of 8.3–14.8 points for every reader across the remaining 42 tasks \(Appendix D, Table 17\).

作者报告，固定 BM25 检索没有复现跨模型的一致提升：它使 Mistral 提升3.0个百分点、Qwen 提升0.3个百分点，却降低另外两个读取器的表现。最长的 Event Graph 视图仍接近原始事件，因此作者将主要收益归于显式支配关系，而非单纯增加检索或上下文长度。

> 原文证据（A29）：Retrieval does not reproduce the cross-family pattern. BM25 raises Mistral by 3.0 points and Qwen by 0.3, but lowers the other two readers. Event Graph is the longest view for every tokenizer yet remains close to Raw Events. The shorter compiled projections lead instead, tying performance to explicit governing relations rather than retrieval depth or context length.

序列化效果依赖读取器，不能概括为类型化账本总是更好：在精确匹配 token 数的控制中，Flat 相对 Matched Source 在 Qwen、Mistral 上分别高19.4、19.3个百分点，在 Gemma 上高1.1个百分点，却在 Phi 上低29.5个百分点；SVL 相对 Flat 在 Gemma、Phi 上分别提升24.0、48.8个百分点，而在 Qwen、Mistral 上基本持平。

> 原文证据（A30）：Exact token matching separates compilation from presentation. Flat outperforms Matched Source by 19.4 points for Qwen and 19.3 for Mistral, changes Gemma by 1.1, and trails it by 29.5 for Phi. Typed SVL is effectively tied with Flat for Qwen and Mistral but improves Gemma by 24.0 points and Phi by 48.8. The common advantage lies in compiled state. The easiest serialization depends on the reader.

反事实诊断只改变一个决定性的公开值，同时固定 TaskSpec、种子、表面形式、合法动作及非目标信息，并由任务契约规定答案应翻转还是保持不变。这用于排查仅凭答案偏好碰巧答对单侧样本的情况。

> 原文证据（A22）：For each TaskSpec-defined pair, I\_\{\\tau\} changes one decisive public value while holding the TaskSpec, seed, surface form, legal actions, and non-target information fixed. The contract declares whether the oracle relation must flip or remain invariant. A model that repeats the same choice in a flip pair may have succeeded on one side through answer preference rather than state use.

损坏—修复诊断将精确目标修复与编辑操作匹配的无关修复比较：前者恢复目标图及其规范哈希，后者保留决定性损坏、只修改无关位置。只有精确修复带来特异恢复，才支持模型依赖目标科学状态的解释。

> 原文证据（A22）：Exact repair applies the inverse patch and restores the target graph, including its canonical hash. An edit-matched irrelevant repair leaves the decisive damage in place while modifying an unrelated location with the same operation signature. Recovery unique to the exact repair supports dependence on the intended scientific state. Equal recovery from both repairs instead indicates a generic text or structure effect.

编译收益并非覆盖所有模块：作者报告 Blind Memory 在四个读取器上提升21.3—52.5个百分点，Inferential Ledger 在所有系列上改善；Absence Algebra 主要帮助 Mistral，而 Sunk Cost 对 Mistral、Phi 无变化，对 Qwen、Gemma 反而下降。

> 原文证据（A31）：Blind Memory rises by 21.3–52.5 points across the four readers, and Inferential Ledger improves in every family. Absence Algebra primarily benefits Mistral. Sunk Cost is unchanged for Mistral and Phi but lower for Qwen and Gemma. The aggregate effect therefore reflects structured heterogeneity rather than a uniform catalog-wide lift.

显式状态并不保证所有读取器都能正确使用它：Flat SSG/SVL 的反事实关系准确率，Qwen 为1.000/0.998，Gemma 为0.906/0.905，Mistral 为0.561/0.550，Phi 为0.436/0.361；作者认为较弱读取器往往仍保持稳定的答案偏好。

> 原文证据（A31）：For Flat SSG/typed SVL, relation accuracy reaches 1.000/0.998 for Qwen and 0.906/0.905 for Gemma, then falls to 0.561/0.550 for Mistral and 0.436/0.361 for Phi. Stronger readers convert explicit state into counterfactually consistent behavior. Weaker ones often retain stable answer preferences.

目标修复的收益也存在明显模型差异：精确恢复相对编辑匹配的无关修复，在 Qwen、Gemma、Mistral 上分别高26.9、32.8、15.0个百分点，但 Phi 的差值为−0.3个百分点。

> 原文证据（A31）：Exact restoration exceeds an edit-matched irrelevant repair by 26.9 points for Qwen, 32.8 for Gemma, and 15.0 for Mistral, but changes Phi by - 0.3 points.

我们的推断是，这些结果首先支持在程序生成科学历史中的受控状态使用能力，不能直接视为真实实验室部署效果：论文使用程序生成历史和虚构临床场景，没有真实患者记录或个人数据。

> 原文证据（A35）：The benchmark uses procedurally generated histories and fictitious clinical scenarios. It involves no human participants, patient records, personal data, or confidential information.

## 资料来源与阅读范围

- [The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent Memory](https://arxiv.org/abs/2610.34767v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261130-0900/items/arxiv-14125afdd07c/original.md)。
