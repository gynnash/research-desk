---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261214-0900
title: 'DC-Bench: Does Agent Memory Keep What Decisions Depend On?'
source_url: https://arxiv.org/abs/2612.01503v1
source_id: paper-91711ebb-3be4-4893-a1d9-63010c6470c4
collection_original: collection/agent_memory/agent_memory-20261214-0900/items/arxiv-ff342c373dca/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-14T15:42:31.259819+00:00'
---

# DC-Bench: Does Agent Memory Keep What Decisions Depend On?

DC-Bench 将“决策关键信息”定义为：在任务和当前观察不变时，改变其取值会改变正确下一步动作的历史信息。

> 原文证据（A2）：We call this information decision-critical when changing its value changes the correct next action while the task and current observation remain fixed.

DC-Bench 包含来自 420 个任务、覆盖网页、桌面、移动端和工具使用八个领域的 800 对轨迹；每对仅在更早的一次观察或动作结果上不同，任务、当前观察和可用动作相同，但正确下一步动作不同。

> 原文证据（A6）：DC-Bench contains 800 trajectory pairs from 420 tasks across eight domains spanning web, desktop, mobile, and tool-use settings. Within each pair, the two trajectories differ only in one earlier observation or action outcome; they have the same task, current observation, and available actions, but require different next actions.

构造轨迹时，作者要求任务指令在信息出现时就提供记住它的理由，并要求该信息在早先轨迹中可见、在当前观察中不可见，从而检验任务相关信息的保留。

> 原文证据（A18）：To evaluate retention of task-relevant information, the instruction must give the agent a reason to remember the information when it encounters it.

> 原文证据（A19）：To test memory retention, we require the decision-critical information to be available in earlier parts of the trajectory but absent from the current observation.

正确动作标签不是仅由模型判断：程序跟踪所选颜色、优惠码是否已应用等事实，再结合任务要求和预设动作规则计算标签。

> 原文证据（A17）：A program tracks facts such as the selected color and whether an offer code has been applied. We compute the correct next-action label for each trajectory using these recorded facts, the task requirements, and the programmed action rules.

评测将信息可恢复性 L1 与决策使用 L2 分开：L1 用固定读取器恢复关键信息，L2 用固定策略选择动作。两层都报告成对准确率，只有同一对中的两个回答均正确才计分，因此只在一条历史上奏效的默认动作不能得分。

> 原文证据（A7）：Information recoverability \(L1\) tests whether a fixed reader can recover the decision-critical information from the method’s memory. Decision use \(L2\) tests whether this memory supports correct action selection by a fixed policy. At each level, we report paired accuracy: a pair receives credit only when both responses are correct, so the agent that always clicks “Payment” receives no L2 credit for the kettle pair.

各方法在未看到 L1 问题时，从相同的已记录历史构建记忆；记忆写入和动作选择使用 Qwen3.8-27B，L1 固定读取器使用 Qwen3.5-9B。L1、L2 使用同一份已保存记忆，L2 不接收 L1 问题或答案。

> 原文证据（A27）：Each method builds its memory from the same recorded histories, without seeing the L1 question. We use Qwen3.8-27B \(Qwen Team, 2026\) whenever a method needs an LLM to create or update memory. The same model chooses the next action. At L1, a fixed reader, Qwen3.5-9B \(Qwen Team, 2026\), receives the task and memory and answers the recall question. At L2, the agent receives the task, rules, memory, and current observation, without the L1 question or answer. Both evaluations use the same saved memory.

比较包含 12 种历史管理基线：五种规则式保留、三种上下文内记忆和四种外部记忆。外部记忆基线中，智能体仅根据任务和当前观察生成搜索查询，不看历史或 L1 问题；四种方法对一对历史使用同一查询。

> 原文证据（A28）：We compare DC-Ledger with 12 approaches to managing history: five rule-based history retention methods, following Agent-S3 \(Gonzalez-Pumariega et al., 2025\), WebVoyager \(He et al., 2024\), SteP \(Sodhi et al., 2024\), MindAct \(Deng et al., 2023\), and the WebArena baseline \(Zhou et al., 2023\); three in-context memory methods, ReSum \(Wu et al., 2026b\), ACON \(Kang et al., 2026\), and Magentic-One’s task ledger \(Fourney et al., 2024\); and four external memory methods, BM25 retrieval \(Robertson and Zaragoza, 2009\), dense retrieval \(Reimers and Gurevych, 2019\), an adapted MemGPT configuration \(Packer et al., 2024\), and Mem0 \(Chhikara et al., 2025\).

> 原文证据（A28）：For each pair, the agent writes a search query from the task and current observation, without seeing either history or the L1 question. All four external-memory methods use this query for both histories \(Appendix D\).

DC-Ledger 是无需训练的上下文内记忆压缩方法：它维护任务字段表，根据字段取值是否可能改变当前或后续正确动作来选择保留字段，而不是仅按历史内容做一般性摘要。

> 原文证据（A25）：We introduce the Decision-Critical Ledger \(DC-Ledger\), a training-free, in-context memory compression method designed to preserve decision-critical information.

> 原文证据（A25）：DC-Ledger maintains a ledger: a table of task information kept in the agent’s context. Each row tracks a field, such as the selected product color or whether a discount was applied. Given the task, DC-Ledger reasons about how a field’s value could affect a current or later decision. It identifies the field as decision-critical and retains it when it judges that changing the value would change the correct action.

DC-Ledger 的每行记录任务要求、已观察内容及其动作含义；新证据到来时修订取值、增加或细化字段，未观察到或证据含糊的关键值记为 unresolved，而不直接视作已知事实。

> 原文证据（A25）：Each row records what the task requires, what has been observed, and how the observed value affects the required action. During an update, DC-Ledger fills or revises observed values and adds or refines fields when it identifies additional decision-critical information. If a decision-critical value has not been observed or the evidence is ambiguous, the ledger records it as unresolved.

除字段表外，DC-Ledger 还保留简短事件日志和原始历史尾部：日志保存字段值背后的动作经过，例如优惠应用失败的原因；每次重写后，原始尾部逐字保留最近八步动作及其后续观察。

> 原文证据（A26）：In addition to the ledger, DC-Ledger keeps a short event log and a raw tail. The event log records the action history behind ledger values, such as why a discount application failed. The raw tail preserves recent actions and their following observations verbatim, retaining eight steps after each rewrite.

作者报告，DC-Ledger 的 L1/L2 成对准确率为 64.6%/37.5%，高于现有方法各层最优的 MemGPT 57.5% 和 Magentic-One 27.9%，但低于完整历史的总体结果 76.0%/41.7%；其工具使用 L2 为 27.0%，也低于 Magentic-One 的 32.0%，因此优势并非覆盖所有领域。

> 原文证据（A31）：Under paired scoring, DC-Ledger reaches 64.6% at L1 and 37.5% at L2 \(Table 2\), exceeding the strongest existing methods: MemGPT at L1 \(57.5%\) and Magentic-One at L2 \(27.9%\). Full history remains higher overall \(76.0% L1 and 41.7% L2\). At L2, our method leads the existing approaches on web, desktop, and mobile, but trails Magentic-One on tool use \(27.0% versus 32.0%\).

作者用 SteP 展示单条历史计分的掩盖效应：其 L2 单历史准确率为 46.4%，成对准确率却仅 4.1%；在全部轨迹对的 79.2% 中，它对两条历史选择同一动作且仅答对一条。即使提供完整历史，这种情况仍占 44.1%。

> 原文证据（A31）：At L2, SteP answers 46.4% of histories correctly, compared with 66.4% for our method, but their paired accuracies are 4.1% and 37.5%. In 79.2% of all pairs, SteP chooses the same action for both histories and gets exactly one correct. Even with full history, this occurs in 44.1% of pairs.

作者发现，信息可恢复不保证动作正确：在两个 L1 问题均答对的轨迹对中，完整历史仍有 52.8% 至少选错一个动作，DC-Ledger 为 59.4%。但由于 L1、L2 的模型和提示不同，这些结果不能确定每次错误的原因。

> 原文证据（A32）：We therefore examine pairs where the reader answers both L1 questions correctly. Among these pairs, the agent chooses at least one wrong action in 52.8% of cases with full history and 59.4% with DC-Ledger. Information that the reader can recover does not always lead to correct decisions. Because L1 and L2 use different models and prompts, these outcomes do not isolate the cause of each error.

一个失败案例中，任务要求应用优惠码，历史 B 的两次尝试均失败；记忆保留了失败记录，读取器也正确回答优惠码未应用，但动作策略仍在两条历史中都前往付款，没有在 B 中返回购物篮补做要求。

> 原文证据（A32）：A task requires applying an offer code, but two attempts fail in history B. Our memory records the failures, and the reader correctly answers that no code is applied. At the later gift screen, the agent nevertheless proceeds to payment in both histories instead of returning to the basket in B to apply the required code.

作者报告，DC-Ledger 以中位数 5.7k token 的决策提示达到 37.5% L2；保留最近原始步骤在 6.6k token 时为 18.9%，到 17.6k token 时才达到相近的 38.1%。这些 token 数只覆盖决策提示，不包含记忆写入或搜索成本，不能直接解释为端到端总成本节省。

> 原文证据（A34）：DC-Ledger reaches 37.5% L2 accuracy with a median decision prompt of 5.7k tokens \(Figure 2\). Keeping recent raw steps reaches 18.9% at 6.6k tokens and needs about three times as many tokens to achieve similar accuracy \(38.1% at 17.6k\).

> 原文证据（A34）：These counts cover the decision prompt, excluding the cost of writing or searching memory.

在历史信息距决策超过 20 步的样本中，作者报告完整历史和 DC-Ledger 的 L2 分别为 34.3% 和 33.7%；Agent-S3 与 ReSum 均为 2.9%，6k token 最近步骤为 0.6%，Magentic-One 和 MemGPT 分别为 27.4% 和 21.1%。

> 原文证据（A35）：Beyond 20 steps, Agent-S3 retention and ReSum each reach only 2.9% L2 accuracy, and recent steps within 6k tokens reach 0.6% \(Figure 3\). Full history and DC-Ledger maintain 34.3% and 33.7%, and Magentic-One and MemGPT degrade less, keeping 27.4% and 21.1%.

在 Railplan、Deskflow、RetailDesk 的 300 对消融样本上，将每步重写改为超过 4k token 才重写，L2 从 11.7% 提升至 27.7%；将阈值再提高到 6k 并保留八步原文后达到 35.0%。作者明确指出，后一比较同时改变两个设置，不能隔离各自贡献。

> 原文证据（A37）：To examine which design choices contribute to these results, we evaluate variants on 300 pairs from Railplan, Deskflow, and RetailDesk \(Table 4\). Rewriting memory when it exceeds 4k tokens rather than after every step raises L2 accuracy from 11.7% to 27.7%. Raising the threshold to 6k and keeping eight raw steps raises it to 35.0%; this comparison changes both settings, so it does not isolate their effects.

事件日志消融中，加入日志使 L1 从 51.0% 提高到 67.7%，L2 仅从 35.0% 变为 36.0%；作者据此认为，其主要观察收益是改善信息恢复，而非同比例改善决策。

> 原文证据（A38）：Adding the event log raises L1 accuracy from 51.0% to 67.7%, while L2 changes from 35.0% to 36.0%. Its main observed benefit is improved information recovery, reinforcing Finding 2: better recovery need not produce a comparable improvement in decisions.

基准检查中，不提供历史时，全部 800 对的 L2 成对准确率为 0.0%；将每次决策缩减至五个选项后，完整历史结果从 41.7% 变为 41.0%。作者认为，动作选项数量不是主要难度来源。

> 原文证据（A39）：Without history, L2 paired accuracy is 0.0% across all 800 pairs, as expected when identical current observations require different actions. Reducing each decision to five options changes full-history accuracy from 41.7% to 41.0%, suggesting that the number of available actions is not the main source of difficulty.

在 AppWorld 端到端补充实验中，各方法使用同一智能体和 4,000 token 历史预算；所有方法均完成评测的 142 个任务上，DC-Ledger 的目标完成率为 66%，ReSum 为 67%、MemGPT 为 68%、截断历史为 59%。作者强调，这不证明 DC-Bench 排名可以预测任务完成率。

> 原文证据（A40）：To assess usefulness during complete tasks, we also evaluate AppWorld \(Trivedi et al., 2024\), using the same agent and a 4,000-token history budget for each method. On the 142 tasks with completed evaluation runs for all methods, DC-Ledger achieves 66% task goal completion, compared with 67% for ReSum, 68% for MemGPT, and 59% for truncated history.

> 原文证据（A40）：The method is competitive on complete tasks, but this does not establish that DC-Bench rankings predict task completion.

AppWorld 比较排除了因技术故障而缺失运行结果的任务；作者承认，这些排除可能影响所报告的比较。

> 原文证据（A47）：The AppWorld comparison covers 142 tasks for which all five methods finished their evaluation runs; tasks with missing runs due to technical failures are excluded. These exclusions may affect the reported comparison.

DC-Bench 使用合成受控环境；桌面、移动和工具领域采用阶段式流程，而非自由应用操作。作者指出，沿用既有基准的观察格式并不意味着复现其完整交互复杂度。

> 原文证据（A42）：DC-Bench uses synthetic environments so that history differences can be controlled and correct actions computed. Real applications have changing interfaces, noisy observations, and tasks with less explicit requirements. The desktop, mobile, and tool-use domains also follow staged workflows rather than unrestricted application use. Matching the observation formats of established benchmarks does not reproduce their full interaction complexity.

主评测是在给定历史之后选择动作，而非让被测智能体生成完整轨迹；因此它不能测量记忆如何影响探索、后续观察及完整任务中的错误累积。

> 原文证据（A43）：We evaluate decisions after supplied histories rather than trajectories generated by the evaluated agent. This makes comparisons between memory methods consistent, but does not measure how memory affects exploration, subsequent observations, or the accumulation of errors over a complete task.

结果依赖单一记忆写入及动作模型、单一 L1 读取器；更换模型可能改变方法排名，读取器恢复失败也不等于信息一定不存在。作者特别指出，L1 与 L2 的分数差不能直接当作“记住但未使用”的失败数量。

> 原文证据（A44）：All memory-writing and action-selection results use one agent model. Other models may preserve or use information differently, changing the method rankings. L1 also uses one reader model: information that this reader cannot recover may still be present in memory. Because L1 and L2 use different models and tasks, their score difference does not directly count failures to use remembered information.

输入是文本化历史，不是直接浏览器或操作系统交互；工具调用及结果被序列化为文本，桌面和移动历史还同时包含元素名及屏幕索引，可能使历史动作更容易解释。

> 原文证据（A45）：Methods process textual histories rather than interacting directly with browsers, operating systems, or mobile applications. Tool calls and results are serialized as text rather than supplied as native multi-turn API messages. Desktop and mobile histories include element names alongside their screen-specific indices, which may make earlier actions easier to interpret.

动作正确性依赖公开的环境约定，包括按顺序完成未满足要求和采用最短路径；这些约定使答案唯一，但也可能将其他合理动作判错。自动检查、独立模型审查和作者检查不能排除全部标签或构造错误。

> 原文证据（A46）：Correct actions depend on disclosed environment conventions, including completing outstanding requirements in order and taking the shortest route. These conventions make answers unique, but another reasonable action can be marked incorrect if it violates them. Automated checks, independent model reviews, and author inspection reduce label and construction errors without ruling out every error.

## 资料来源与阅读范围

- [DC-Bench: Does Agent Memory Keep What Decisions Depend On?](https://arxiv.org/abs/2612.01503v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261214-0900/items/arxiv-ff342c373dca/original.md)。
