---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261207-0900
title: The components of agent memory
source_url: https://www.anthropic.com/research/components-of-agent-memory
source_id: blog-87343125-73b5-4fea-8e2f-1d499e55ad59
collection_original: collection/agent_memory/agent_memory-20261207-0900/items/hackernews-33ffc0c95511/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T09:43:49.026008+00:00'
---

# The components of agent memory

作者将智能体记忆限定为从经验中获得、以可供后续读取的上下文形式跨会话保存的知识；明确排除权重更新、单次对话内的上下文学习，以及替换旧轮次以继续工作的上下文压缩。

> 原文证据（A2）：By “agent memory,” we mean knowledge that Claude gains from experience—including interactions with users and tasks it’s been assigned—and that it retains between sessions, saved as context it can read later. It excludes other ways models can learn or manage context, such as changes to their weights \(the internal parameters set during training\), in-context learning \(knowledge gained within a single conversation\), and compaction \(summaries written by Claude that replace its older turns so it can continue working in a new context window\).

作者把 dreaming 描述为利用交互间的空闲计算反思日志、纠正错误并产生新笔记或表示的后台整理过程，而不仅是在任务进行时写入记忆。

> 原文证据（A1）：Researchers at Letta and UC Berkeley proposed sleep-time compute as a way for models to use idle time between interactions to reorganize their existing context. The same idea can help agents organize their memory by reflecting on logs to fix mistakes or produce new notes and representations. This process is often called dreaming \(Figure 1\).

作者认为，写入规则本身是在预测未来什么信息有用；在有正确答案反馈的任务中，记忆可以支持“记录失败—提出解释—验证解释—形成规则”的学习闭环。

> 原文证据（A3）：By writing down a rule, an agent predicts that the pattern it’s describing will be relevant again.

> 原文证据（A3）：After Claude gives an answer, it’s told the correct solution and can write a memory to help answer future questions. Memory can support a learning loop here. If Claude gets a question wrong, it can record the failure, come up with theories about what went wrong, test those theories, and turn what it finds into a rule about how to answer in the future.

作者的 CL-Bench 1.0 实验通过每道题开启新会话、只保留可检索的跨会话记忆目录来测试记忆作用。Sonnet 4.6 的笔记停留在未经检验的猜测，而 Opus 5 是所比较模型中首个完成学习闭环的模型，其多数条目包含规则、规则成立的依据、历史答案和陷阱警告。

> 原文证据（A4）：We ran the CL-Bench 1.0 task using Claude Managed Agents . Claude started each question in a fresh session, with one exception: it could retrieve files from a memory directory that persisted from one session to the next. Different models achieved different levels of success at creating their own learning loops. Claude Sonnet 4.6 got as far as generating theories about why an answer was wrong. Its memory directory contained a scattering of files, each listing several untested guesses.

> 原文证据（A4）：Claude Opus 5 was the first of these models to close the loop. Most of its entries included a rule \(and also how it knew the rule was true\), answers to earlier questions, and clear warnings about traps it had discovered along the way \(Figure 3\).

作者在《Pokémon Red》中比较 Sonnet 3.7 与 Fable 5 各一次、进行到约 10,000 步时的运行：前者写入 225 个文件夹中的 413 个记忆文件并获得一枚徽章；后者写入两个文件夹中的九个文件及一个顶层 global.md，并获得四枚徽章。这是单次运行对照，不能据此视为重复实验的平均效果。

> 原文证据（A5）：We compared the memory folders from one run each of Claude Sonnet 3.7 and Claude Fable 5, when each was about 10,000 steps into the game.

> 原文证据（A5）：Ultimately, Sonnet 3.7 wrote 413 memory files across 225 folders and earned one badge \(badges mark a player’s progress through the game\). Fable 5, by comparison, wrote nine files in two folders, plus a single top-level file called global.md , and earned four badges.

作者指出，动态环境中的细粒度状态档案容易持续过期，并让记忆维护挤占任务执行：Sonnet 3.7 在约第 10,000 步之后的一段连续 17 步中创建六个文件、删除九个文件，却没有执行游戏动作。

> 原文证据（A5）：Sonnet 3.7’s approach was a problem mainly because the game state of Pokémon changes constantly—Sonnet 3.7’s detailed record was continuously going out of date.

> 原文证据（A6）：Around step 10,000, for example, Sonnet 3.7 started its fourth folder of “master” memory files. Over the next 17 steps, it created six files, deleted nine others, and took no actions in the game itself.

作者将 Fable 5 的记忆选择概括为优先保存无法直接从当前观察重新获得的策略、计划和经测试的规则，而非每回合都能从屏幕读取的金钱或位置；其 global.md 保存当前目标、道馆计划和记忆使用规则，另按路线与玩法组织笔记。

> 原文证据（A6）：Some of the kinds of information Sonnet 3.7 wrote to memory—such as how much money the player has or where the player is on the map—can be read off the screen every turn, so storing it is redundant. By contrast, memory files about strategy, plans, and tested rules exist only if Claude works them out, and they disappear unless Claude writes them down. Fable 5 organized its memory accordingly. Its global.md file acted as a dashboard, holding the current goal, a prewritten plan for tackling gyms \(the challenges where badges are won\), and the model’s own rules for using memory. A locations folder held plans for navigating particular routes, and a gameplay folder held strategies based on what it had learned about how the game works.

在作者的 CL-Bench 测试中，固定规定“只记录失败”会使 Opus 5 与 Opus 4.7 丧失相当一部分记忆带来的性能收益；作者据此认为，对较强模型，允许其自行判断信息显著性可能优于预先规定写入规则。

> 原文证据（A7）：When we set a rule to “record only failures,” both Opus 5 and Opus 4.7 lost much of the performance boost that memory gave them \(Figure 5, right\). For stronger models, giving them freedom to judge salience was more effective than setting fixed rules in advance, and those rules could end up weakening performance.

记忆使用提示对较旧模型更有帮助：作者报告，要求 Sonnet 4.6 回答前读取记忆并显式验证猜测，使其基准分数接近翻倍；不加该提示时，Sonnet 5 十次中有九次先读取记忆，而 Sonnet 4.6 不足一半。

> 原文证据（A8）：We also noticed that steering helped older models the most. For instance, Sonnet 4.6 often didn’t read files from its memory directory and failed to test its theories about why an answer was wrong. In this case, prompting Claude to read its memory files before answering—and then to explicitly test its theories—nearly doubled its benchmark score \(Figure 5, left\). Sonnet 5 does this on its own. Without being prompted to, it read its memory before answering 9 out of 10 times. By comparison, Sonnet 4.6 did this less than half of the time.

作者指出，记忆既可能从写入时就错误，也可能因环境变化而失效，却仍在后续会话中被信任；dreaming 的一种纠错机制是回查原始会话记录，而不是仅在已有笔记之间重新总结。

> 原文证据（A8）：Since Claude writes to memory based on what it judges to be salient in-session, a note that’s wrong from the start or that drifts as the environment changes can be read, and trusted, by Claude in a later session. Dreaming gives Claude a way to test its notes against the original transcripts \(Figure 6\).

在 Mt. Moon 导航案例中，作者让 dreaming 将错误的 PokéCenter 位置笔记与会话记录核对并改写；修正后 Claude 返回洞穴并到达 Cerulean City，未修正的运行则三次掉回先前路线，最终未到达目标城市。这支持该具体案例中的记忆纠错效果，而非总体成功率结论。

> 原文证据（A10）：We ran dreaming on the memory folder that contained the wrong location for the PokéCenter: Claude checked the note against the session transcript, caught its error, and rewrote it. The transcript gave Claude a ground truth to validate its memory against. With the corrected memory note, Claude went straight back into Mt. Moon and eventually reached Cerulean City. In the run with the uncorrected note, Claude dropped back onto that earlier route three times.

> 原文证据（A10）：The run ended without Claude ever reaching Cerulean City.

作者提出的 wiki 是由 Claude 编写和维护、按主题汇集知识并链接其他笔记的记忆表示；链接为后续定位记忆提供导航结构。

> 原文证据（A10）：One type of memory representation it uses is called a wiki , a collection of pages written and maintained by Claude that gathers what Claude knows about one subject and links it to other notes.

> 原文证据（A11）：These links effectively provide Claude with a map it can use to sift through its memory and efficiently locate memories when they’re needed.

作者在 Stainless 内部文档语料上构建 wiki：语料约 350,000 个文件、420M tokens，评测包含 25 个问题；Opus 5 在最多 128 个会话中探索文档、维护链接页面、合并重复项并核查来源，通过共享日志协调且继承此前进展。dreaming 从两个会话扩展至 128 个会话时，评测标准满足比例从 13% 升至 48%。

> 原文证据（A11）：We explored the benefit of wikis as a memory representation using a corpus of internal documents—about 350,000 files, roughly 420M tokens—from Stainless, a software company we acquired in May. We created an evaluation set of 25 questions about this corpus and gave Claude a search tool to explore it. We also instructed Claude to build a wiki based on these files using dreaming. Over 128 sessions, we prompted Opus 5 agents to explore the files, write or correct linked wiki pages, merge duplicates, and check claims against the sources. Each session built on the progress that agents made in prior sessions, using a shared log to coordinate work. As we scaled dreaming from two sessions to 128, performance on the 25 questions grew from 13% to 48% of graded criteria \(Figure 10\).

在该文档问答测试中，作者报告搜索与 wiki 联用的综合分数随 wiki 增长从 54% 升至 61%，仅搜索为 53%，仅 wiki 的最高分为 48%；搜索与 wiki 联用还每题节省约 20,000 tokens。这里的证据支持两者互补，而不是 wiki 全面替代搜索。

> 原文证据（A12）：In our tests, we found that the wiki helped Claude the most when we also gave it access to a search tool. When it used both search and the wiki, Claude’s aggregate score rose from 54% to 61% as that wiki grew, compared with 53% when it had access to the search tool alone. Claude’s best score was 48% when it used only the wiki to answer questions. Using search and the wiki also saved about 20,000 tokens per question.

wiki 的收益与任务结构有关：在包含 24 个并购问题的测试中，对需要跨文档查找、且其中许多还需判断或计算的项目，作者报告查阅 wiki 得分为 87%，仅搜索为 73%；但在某个 LAB 法律文书任务中，多数评分要求可从单篇文档直接检索满足，wiki 相比搜索没有明确收益。

> 原文证据（A13）：One test asked 24 questions about the merger \(Figure 11, left\), more than half of which needed Claude to find information across several documents, and many of which also needed Claude to use judgment or do math. On those items \(red and orange lines\), Claude scored 87% when it consulted the wiki, compared with 73% when it used search alone.

> 原文证据（A13）：On one LAB task \(Figure 11, right\), brief criteria often could be retrieved with a text search from a single document, and the wiki showed no clear gain in performance relative to search.

作者还观察到表示膨胀的失败案例：某个 LAB 任务生成的 wiki 比原始文档还大，作者认为它过于细致，实际上没有形成有效抽象。

> 原文证据（A13）：On another LAB task, the wiki grew larger than the documents themselves \(Figure 12\).

> 原文证据（A14）：Like the mapmakers in Borges’s one-paragraph short story “On Exactitude in Science,” who drafted a map so detailed it was as large as the empire it represented, Claude had made an extremely detailed wiki that effectively abstracted nothing.

作者提出用 dreaming 将重要笔记提升到记忆层级顶部，由智能体运行框架在每次会话开始时预加载，从而避免模型必须先知道要搜索什么；但预加载会占用上下文，也可能把错误带入每个会话，因此顶层应保持较小，并将细节下移、留下链接。

> 原文证据（A14）：Dreaming can also float notes to the top of the memory hierarchy, and the agent harness can preemptively load them into Claude’s context at the start of every session \(Figure 13\). This means Claude doesn’t need to search for them, or even to know there’s something to search for. Promoting memories into a new session \(a form of context injection \) must be done carefully. Injected memories use up valuable tokens, and an incorrect note can be carried into every session.

> 原文证据（A14）：So the top layer of the memory hierarchy has to stay relatively small, and much of dreaming’s work here is keeping it that way—by moving some details down the hierarchy and leaving links behind.

作者给出的 Claude Code 实现细节是：不会把全部自动记忆注入每次会话，而只加载 MEMORY.md 的前 200 行或 25 KB；该头部作为索引，指示已有知识及其存放位置，下层内容则按需读取或搜索。

> 原文证据（A14）：Claude doesn’t load all of its auto memory into every session’s context window.

> 原文证据（A15）：It loads only the first 200 lines or 25 KB of MEMORY.md . This header serves as an index, which shows Claude what it knows and where to find it.

> 原文证据（A15）：Injected context is loaded into every session, and the layers below it are read or searched when Claude needs them.

作者在合同 wiki 构建中发现并发写入冲突：多个智能体共同维护合同条款表时，摘要质量差且相互覆盖，导致基于 wiki 生成的文书只包含 57 项事实中的 41 项，即 72%。

> 原文证据（A16）：The result was a wiki that was missing key facts. When we graded a brief generated from the wiki, Claude had included only 41 of the 57 facts \(72%\). When we looked at what had gone wrong, we found that the shared table summarized the contract terms poorly and was missing some of them altogether, because agents had overwritten one another’s work.

作者通过“反思失败—修改构建指令—重建 wiki”的循环，将合同记忆改为每份合同由单个智能体维护独立页面、逐字引用条款，而不是汇总到共享表格；改进后，基于 wiki 生成的文书可满足的评分标准比例由 72% 提升至 100%。该结果针对文中的合同任务。

> 原文证据（A16）：To find better instructions, we ran a loop in which Claude reflected on its failures, proposed a change to the instructions, and rebuilt the wiki. This loop allowed Claude to discover how important it was to follow the contract terms, and it rewrote the instructions for building the wiki accordingly. Each contract got its own page in the wiki, written by a single agent, which quoted the terms word for word rather than summarizing them into a shared table. When we graded the brief generated from this improved wiki, 100% of the criteria could be met, up from 72%.

dreaming 还被用于修复记忆表示的结构性缺口：在一个 LAB 任务的第二轮整理中，作者报告发现九处指向缺失页面的链接，将其改指向同一文档已有页面，并新增三个页面，其中包括索引。

> 原文证据（A17）：On one task \(Figure 15\), dreaming found nine links to a missing page in the wiki and repointed them to an existing page for the same document. It also added three new pages, including an index, to improve the wiki.

作者指出写入时机存在权衡：任务进行时记录可立即保留重要细节，却会分散对主任务的注意；后台 dreaming 可转移创建记忆的负担，但其产物可能无法立即供 Claude 使用。

> 原文证据（A17）：When Claude works on a task, it can write to a memory store \(e.g., a folder, file, or database\), capturing salience at the source and making important details immediately available for future turns or sessions. But logging notes in the moment inevitably draws Claude’s attention away from its main task. In contrast, dreaming can push memory creation to the background, but any outputs from dreaming may not be immediately accessible to Claude.

作者没有把持续校验全部记忆视为已解决的方案，而是指出其可能不切实际，并提出优先整理易变化信息、按访问频率调整 dreaming 节奏等方向；维护 wiki 等表示还需要额外计算，以避免错误或幻觉积累。

> 原文证据（A18）：Directing Claude to continuously check all its memories might not be practical. It may be important instead to focus dreaming on information that’s likely to change or to carefully tune the cadence of dreaming \(e.g., based on how often memories are accessed\).

> 原文证据（A18）：But Claude needs to use compute to maintain memory representations and make sure they don’t accumulate errors or hallucinations.

## 资料来源与阅读范围

- [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261207-0900/items/hackernews-33ffc0c95511/original.md)。
