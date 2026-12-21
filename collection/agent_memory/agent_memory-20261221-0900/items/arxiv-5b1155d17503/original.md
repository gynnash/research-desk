---
schema_version: 1
kind: original_snapshot
title: Who Should Be on the Panel? Task-Conditioned Persona Selection for LLM Trading
  Agents
source_id: paper-d36a726a-3a16-40d6-95c7-085812beeb59
source: arXiv
authors:
- Yang, Boming
- Wang, Yuquan
- Guo, Jiaxian
- Iwasawa, Yusuke
- Matsuo, Yutaka
published_at: '2026-11-13'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.18150v1
captured_at: '2026-12-21T07:16:03.783168+00:00'
content_sha256: 84ae6a2dde9b5a66ff9e57dd0d3518f2db2f7c269d9f04ddb0b296245f4cce64
coverage: full_text
research_coverage: full_text
---

# Who Should Be on the Panel? Task-Conditioned Persona Selection for LLM Trading Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.18150v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.18150v1)；响应 SHA-256：`40bc229f0195439ffc48176d1f7d8e9c8a854abf0189151d8a2e8bbc517ce236`；抓取时间：2026-12-21T07:15:20.938542+00:00。
- [text/html](https://arxiv.org/html/2611.18150v1)；响应 SHA-256：`e470024105fc4e791866fed77fa1d9a6d725f55f0410035fb90e514c184677c9`；抓取时间：2026-12-21T07:15:31.005552+00:00。

## 抽取正文

### S1 · Who Should Be on the Panel? Task-Conditioned Persona Selection for LLM Trading Agents

[原文定位](https://arxiv.org/html/2611.18150v1)

Boming Yang*

Yuquan Wang*

Jiaxian Guo

Yusuke Iwasawa

Yutaka Matsuo

Affiliation: Graduate School of Engineering, The University of Tokyo

Email: boming.yang@weblab.t.u-tokyo.ac.jp

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.18150v1#abstract1)

Multi-agent LLM systems are built by fixing a cast of roles and then designing how the cast coordinates. Which agents should make up the group for a given task is left to the designer, and the same cast is reused for every task. Financial trading makes the cost of that choice visible: stocks trade differently, and the trading styles suited to one need not suit another. We study task-conditioned persona selection, composing the group from the characteristics of the task it will face, and instantiate it with FinPanel, an LLM multi-agent trading system in which a recruiter selects a panel of named trader personas for each stock from a direction-blind statistical sketch of how the stock trades, each persona gives an independent daily call in its own style, and a manager commits the trade after reading the panel’s arguments and their desk-kept, hierarchical track records. Because nothing is returned to the traders, the panel stays the panel that was selected, and it can trade a new stock from an empty record. On eight US stocks over the out-of-knowledge year 2025, against three prior LLM trading agents re-implemented in the same framework and against rule-based, predictive and reinforcement-learning baselines, the selected panel is ahead of a fixed panel of the same size and of the prior agents run as their papers prescribe, with a shallower drawdown than buy-and-hold on every stock; it keeps its performance with no warm-up and with no record at all, whereas the memory-augmented agents’ returns swing with their warm-up; and neither more seats nor the manager’s reading of the arguments substitutes for selecting the right ones. Who is in the group is a design decision to be made per task, before how the group coordinates.11

1

Our code is available at

https://github.com/tinyrolls/FinPanel.

11footnotetext: Equal contribution.

### S3 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.18150v1#S1)

Autonomous agents built on large language models (LLMs) are increasingly organised as groups: several agents with distinct roles that debate, vote or hand work to one another (Du et al., 2024; Hong et al., 2024; Chen et al., 2024). The design of such a group has two parts, who is in it and how it coordinates, and research has concentrated on the second. A system fixes a cast, a set of analysts, critics or debaters chosen by the designer, and then studies how the cast should talk; which agents should make up the group for the task at hand is seldom a decision the system makes.

Financial trading is a setting in which that decision has a visible price. A trading decision has to be made every day from prices, technical indicators, news and filings, under uncertainty, and stocks trade differently, so the style that suits one need not suit another (Sharpe, 1992). The industry is organised around this fact: a multi-manager platform runs many portfolio managers who trade independently, each in its own style, and allocates capital among them on the record each has earned (Goldman Sachs Asset Management, 2024). For a stock such as TSLA, a desk would seat a tail-risk trader and a trend follower rather than a value investor, and would judge each by what its calls earned.

Recent LLM agents for single-stock trading leave both parts of the design fixed. Memory-augmented single agents such as FinMem (Yu et al., 2025) and FinAgent (Zhang et al., 2024) give one agent a character chosen by the designer and a self-reflective memory of its own trades; role-based multi-agent systems such as TradingAgents (Xiao et al., 2024) and FinCon (Yu et al., 2024) model a trading firm with a fixed cast of analysts, bull and bear researchers, a trader and risk officers. In either case the same cast trades every stock, and no step of the system asks which traders suit this stock. What composition there is does not hold, either: following Reflexion (Shinn et al., 2023), what an agent learns is returned to the agent that learned it, so the agent is reshaped by its history on the stock, has to be warmed up on months or years of that history before its memory holds anything, and starts a new stock from nothing. Neither decision is made for the stock.

To address these limitations, we propose FinPanel, an LLM multi-agent trading system that composes a panel of traders for each stock the way a desk does. Our starting point is that the name of a well-known trader is a style the backbone already holds: asked to trade as a tail-risk investor or as a trend follower, the model behaves accordingly from the first day, without any history of the stock. FinPanel exploits this through four roles. A recruiter reads a direction-blind statistical sketch of how the stock trades and seats N named real traders suited to it. Each trader reads the same daily information and gives an independent call with an argument, in its own style. A distiller settles each call against the next day’s market and maintains a hierarchical track record of each trader over month, quarter, half-year and year, which is kept for the manager and never returned to the trader, so that each trader keeps the style it was selected for. A manager reads the arguments and the records and commits the portfolio to one action. Because a trader’s call depends neither on the panel nor on any record, the panel stays the panel that was selected, can start on a new stock from an empty record, and can be taken apart and evaluated on the same trader calls.

We evaluate FinPanel on eight US stocks over the full year 2025 and its first half, a test period after the knowledge cutoff of the backbone we use, against FinMem, FinAgent and TradingAgents re-implemented in the same framework and against rule-based, predictive and reinforcement-learning baselines. Run as their papers prescribe, the three prior systems trail FinPanel, which returns 16.1% on the mean of the eight stocks against 7.9% for the best of them, and FinPanel has a shallower maximum drawdown than buy-and-hold on all eight stocks. The ablations, each paired on identical trader calls, then ask where the gain comes from. A fixed panel of the same six names loses most of it, so it is not from having traders; a panel selected from the ticker alone lands with the fixed panel, so it is from the sketch; eight seats do no better than six and the manager adds only a few points over the majority of the same calls, so neither more members nor a stronger aggregator substitutes for selecting the right ones; and the panel keeps its performance with no warm-up and with no record at all, so it is not from history on the stock, whereas the memory-augmented agents’ returns swing with their warm-up. We call the gain the selection effect.

Our contributions are summarised as follows:

•

We frame task-conditioned persona selection, choosing who is in a multi-agent group from a description of the task that contains no outcome, as a design decision in its own right, and instantiate it in financial trading with FinPanel.

•

Through controlled ablations on identical trader calls, we show that selecting the traders for the stock accounts for the gain over a fixed panel, that neither more seats nor the manager’s aggregation substitutes for it, and that the panel keeps its performance from an empty record on a new stock, or with no record at all.

•

We provide a controlled evaluation on a public backtesting benchmark over an out-of-knowledge year, against three prior LLM trading agents re-implemented in our framework and run under both warm-up regimes; the framework, the re-implementations and all prompts are open-sourced.

### S4 · 2.1 LLM Agents for Financial Trading

[原文定位](https://arxiv.org/html/2611.18150v1#S2.SS1)

LLM-based trading agents make daily decisions on a single stock from prices, technical indicators, news and filings. One line of work equips a single agent with memory and reflection. FinMem (Yu et al., 2025) layers a memory of market events and the agent’s own reflections under a character whose risk preference is set by the designer; FinAgent (Zhang et al., 2024) adds tool use and a two-level reflection over past trades. These systems follow the Reflexion pattern (Shinn et al., 2023), in which what the agent learns is returned to the agent that learned it, so the memory has to be warmed up on the stock before it holds anything, and the reported results include the warm-up. A second line organises several agents in the roles of a trading firm. TradingAgents (Xiao et al., 2024) assigns analyst, bull and bear researcher, trader and risk-management roles and lets them debate to a decision; FinCon (Yu et al., 2024) coordinates a manager and analysts with verbal reinforcement; QuantAgents (Li et al., 2025) fixes a cast of specialised agents around a simulated desk. In these systems the views are assigned by role, a bull and a bear researcher answer different questions by construction, and the cast is designed once and reused for every stock. FinPanel differs from both lines in who trades: its traders are named real traders selected for the stock, every trader answers the same question in its own style, and the record of each trader is kept for the manager rather than returned to the trader. FINSABER (Li et al., 2026), a backtesting benchmark that re-evaluates LLM trading strategies under strict time ordering and trading costs, finds that their reported advantages shrink on longer windows and wider universes; we evaluate under its protocol (§4.1).

### S5 · 2.2 Composition and Coordination in Multi-Agent LLM Systems

[原文定位](https://arxiv.org/html/2611.18150v1#S2.SS2)

A large body of work studies how a group of LLM agents should be composed and how it should coordinate. On composition, MetaGPT (Hong et al., 2024) encodes roles as standard operating procedures, AgentVerse (Chen et al., 2024) has an LLM write the expert descriptions for each task with the number of experts fixed by hand, DyLAN (Liu et al., 2024) selects agents by an importance score measured inside the task, and AgentInit (Tian et al., 2025) initialises the group for diversity and expertise before it runs. On coordination, assigning a persona in the system prompt does not raise accuracy on tasks with a verifiable answer (Zheng et al., 2024), sampling more answers and voting improves with scale (Li et al., 2024), and controlled studies of multi-agent debate (Du et al., 2024) find that most of its gain comes from majority aggregation and that debate can suppress a correct minority (Choi et al., 2025); recent work recovers the gain by starting the debate from a more diverse set of answers (Zhu et al., 2026), and finds that agents which share information but decide independently adapt better in changing environments (Wu and Ito, 2025), while samples from one model collapse toward a mode (Zhang et al., 2026) and diversity helps where it changes what is considered (Wang et al., 2024). That an equal-weight combination of forecasts is hard to beat is a long-standing result in forecasting (Clemen, 1989). These studies ask what coordination buys once the group exists, on tasks that have a verifier, where a persona adds little because there is one answer to converge on. Trading has no verifier at decision time and no single right style. We therefore take the composition as the variable: we select named personas from a description of the task that contains no outcome information, hold the selection fixed, let each persona decide independently, and keep each agent’s record away from it, so that a long history on the stock does not press the panel’s styles into one.

### S6 · 3 FinPanel

[原文定位](https://arxiv.org/html/2611.18150v1#S3)

In a trading firm, a desk does not ask one trader to be right on every stock. A multi-manager platform runs many portfolio managers who trade independently, each in its own style, and allocates capital among them on the record each has earned (Goldman Sachs Asset Management, 2024); a desk staffs each book the same way, a trend follower on one name and a tail-risk trader on another, and keeps a track record of each trader that the head of the desk reads before committing the book. The traders are not asked to become one another: a trend follower who has been wrong for a quarter is still a trend follower, and it is the desk, not the trader, that decides how much that quarter should weigh. FinPanel is built on this organisation. It separates two decisions that existing LLM trading agents fix by design, who trades the stock and who keeps the record of how the trades turned out, and gives each to a role of its own. The second decision is what keeps the panel a panel. A memory returned to the trader, as in the self-reflective agents, reshapes the trader with its own history on the stock; a record kept for the manager is designed to leave each trader judging in the style it was selected for, and to leave to the manager how much weight that judgement has earned. The traders stay traders; the desk does the learning.

Figure 1: Overview of FinPanel. The recruiter reads a direction-blind sketch of the stock and seats N named traders once per run; every day each trader reads the same brief and gives an independent call with an argument; the distiller settles each call against the market and maintains a hierarchical track record per trader; the manager reads the arguments and the records and commits the portfolio. The six names shown are the panel recruited for TSLA.

### S7 · 3.1 Preliminaries

[原文定位](https://arxiv.org/html/2611.18150v1#S3.SS1)

We consider single-stock daily trading, the setting of the LLM trading agents we compare with (Yu et al., 2025; Zhang et al., 2024; Xiao et al., 2024). On each trading day t the system reads what is known up to that day, prices, technical indicators, news and filings, and commits to one action a_{t}\in\mathcal{A}=\{\text{BUY},\text{SELL},\text{HOLD}\} : the portfolio is either fully in the stock or fully in cash, and HOLD keeps it where it is. Execution, trading costs and the starting capital follow the benchmark (Appendix A).

### S8 · 3.2 Overview

[原文定位](https://arxiv.org/html/2611.18150v1#S3.SS2)

Figure 1 follows one stock through a run. Before the first trading day, the recruiter reads a sketch s of how the stock has traded and seats a panel P=\{p_{1},\dots,p_{N}\} of N named real traders whose styles suit it; the panel then stands for the whole run. On each trading day the traders read the same brief b_{t} , prices, indicators, news and filings cut at the decision day, and each trader p_{i} argues the day in its own style and calls a^{i}_{t}\in\mathcal{A} with an argument e^{i}_{t} . The manager reads the N arguments together with the track record R^{i}_{t} the desk keeps on each trader and commits the portfolio to one action a_{t} . Once the next day’s open is known, the distiller settles every call against the realised move and updates each trader’s record, which the manager reads the next day. Nothing flows back to the traders: a trader’s call on day t is made under the same prompt as on day one. This is why the panel can start on a new stock with an empty record, and why every other component can be removed and evaluated on the same trader calls (§4).

### S9 · Recruiter.

[原文定位](https://arxiv.org/html/2611.18150v1#S3.SS3.SSS0.Px1)

The recruiter decides who trades the stock. Its input is a stock sketch s : direction-blind statistics of how the stock itself trades, unchanged if every return is negated, so the sketch says how the stock moves but not which way it went. From s the recruiter names N real, well-known traders or investors suited to the stock and varied in how they trade. A trader is a name, and the name alone carries the style: the recruiter writes no profile, so that the persona is not locked to a description of our making, and what the backbone already knows of the name is what it trades with. The sketch and the panel recruited for TSLA are given in Appendix D.

### S10 · Traders.

[原文定位](https://arxiv.org/html/2611.18150v1#S3.SS3.SSS0.Px2)

Each trader is one independent view of the day. All traders read the same brief, and each argues the day in its own style and calls BUY, SELL or HOLD. A trader sees neither the other traders nor the portfolio nor any record, so its call depends only on the brief and the name it trades under: a trader seated on two panels gives the same call on both, and a trader’s first day on a stock is as informed as its hundredth.

### S11 · Distiller.

[原文定位](https://arxiv.org/html/2611.18150v1#S3.SS3.SSS0.Px3)

The distiller keeps the desk’s record of each trader. Once the next day’s market is known, it settles every trader’s call of the previous day against the realised move and writes the outcome into that trader’s hierarchical track record: one bucket per month, quarter, half-year and year on the stock, each coarser bucket distilled from the finer ones into a characterisation of when the trader’s calls tracked the move and when they missed it. Unlike the self-reflection memory of Reflexion and FinMem (Shinn et al., 2023; Yu et al., 2025), the record is written about a trader and read only by the manager; nothing is returned to the trader. The record may therefore start empty: with no warm-up, the first bucket is written after the first settled day, and nothing in the system requires a trading record on the stock.

### S12 · Manager.

[原文定位](https://arxiv.org/html/2611.18150v1#S3.SS3.SSS0.Px4)

The manager commits the portfolio. Each day it reads the N arguments with their calls and the track record of each trader, and commits to one action a_{t} . It is asked to weigh the arguments against the records rather than to count the calls; how much this adds over the majority of the calls is measured in §4.5.

### S13 · 4 Experiments

[原文定位](https://arxiv.org/html/2611.18150v1#S4)

In this section we evaluate FinPanel to answer the following research questions. RQ1: How does a panel selected for the stock perform against prior LLM trading agents and classic baselines? RQ2: Does who is on the panel matter, and does it have to be selected for the stock? RQ3: Does the gain come from the selection or from history on the stock? RQ4: Can more seats or a stronger aggregator substitute for the selection?

### S14 · Benchmark and data.

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS1.SSS0.Px1)

We build on FINSABER (Li et al., 2026), a public backtesting benchmark for LLM trading strategies that enforces strict time ordering and charges trading costs on every order, and adopt its data, execution rules and cost model, so that every method runs on the same inputs. Its data run to the end of 2025, so we take the most recent full year, 2025, as the test period, after a two-year training and warm-up segment. We evaluate on eight US stocks: TSLA, NFLX, AMZN and MSFT, the stocks of the FinMem and FinAgent papers, and GS, WMT, BA and XOM, one from each of four further sectors. Every method trades the full year, and we report two windows: 2025-H1, the first half, which contains the April 2025 tariff shock and the recovery that followed, and 2025-FY, the full calendar year. Data sources, the stock selection rule and the window definitions are given in Appendix A.

### S15 · Backbone.

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS1.SSS0.Px2)

With 2025 as the test period, we use a backbone whose knowledge cutoff precedes it: gpt-oss-120b (OpenAI, 2025), cutoff June 2024, run at temperature 0. Identical prompts return identical replies in over 99.8% of calls across independent runs (Appendix B), so every result in the paper is reproducible from its inputs. Every LLM method runs on this backbone.

### S16 · Baselines.

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS1.SSS0.Px3)

We compare with four groups of baselines, as in the single-stock agent papers; the first three are FINSABER’s implementations under its training protocol. Market: buy-and-hold. Rule-based: SMA crossover, WMA crossover, Bollinger bands, trend following, ATR band and turn-of-month. Predictor: ARIMA and XGBoost (Chen and Guestrin, 2016) as directional predictors. RL: A2C, PPO, SAC and TD3 (Mnih et al., 2016; Schulman et al., 2017; Haarnoja et al., 2018; Fujimoto et al., 2018). LLM agents: FinMem, FinAgent and TradingAgents, each re-implemented in our framework with the same inputs and cost model; FinMem and FinAgent are run with the two-year warm-up their papers prescribe and, for RQ3, with none. Unless stated otherwise, FinPanel seats N{=}6 traders and starts with the two-year record.

### S17 · Evaluation metrics.

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS1.SSS0.Px4)

We report cumulative return (CR, %), the annualised Sharpe (SR) and Sortino (SoR) ratios, and maximum drawdown (MDD, %); CR is the primary metric and MDD the secondary. Every result is reported per stock, with the mean over the eight stocks for summary.

### S18 · 4.2 Overall Performance Comparison (RQ1)

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS2)

Figure 2: Cumulative return over 2025-FY per stock for FinPanel, the three LLM agents run as their papers prescribe, and buy-and-hold.

FinMem/FinAgent stocks

Added stocks

Mean over the eight stocks

Category

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

CR% \uparrow

SR \uparrow

SoR \uparrow

MDD% \uparrow

Market

Buy-and-hold

19.2

5.0

4.5

16.7

55.8

25.4

27.4

16.2

21.3

0.68

0.96

−28.3

Rule-based

SMA cross

16.1

8.8

−7.5

13.8

34.4

−3.2

1.7

6.4

8.8

0.34

0.48

−21.0

WMA cross

26.8

−4.5

−9.2

5.0

41.4

1.3

17.4

−8.6

8.7

0.25

0.39

−18.5

Bollinger

5.3

29.4

9.2

10.2

6.2

4.7

35.9

13.3

14.3

0.63

1.16

−15.2

Trend following

6.2

6.1

12.4

16.0

47.9

10.1

−9.7

−28.3

7.6

0.16

0.38

−15.6

ATR band

45.0

14.6

8.5

5.1

10.8

27.3

42.9

23.8

22.3

0.79

1.26

−20.5

Turn of month

−28.4

−18.2

−16.0

−7.7

−13.6

11.1

−15.7

−20.9

−13.7

−0.94

−1.03

−24.4

Predictor

ARIMA

7.0

−7.8

−4.6

8.8

49.5

20.6

44.3

−0.1

14.7

0.55

0.85

−22.5

XGBoost

−9.2

19.5

13.3

12.5

−0.7

21.9

−0.6

22.5

9.9

0.54

1.08

−18.3

RL

A2C

2.6

−0.1

−1.0

14.7

28.6

8.0

19.4

4.2

9.6

0.47

0.67

−14.6

PPO

14.3

4.5

15.6

0.0

43.2

12.5

17.5

7.2

14.3

0.55

0.77

−16.7

SAC

19.2

4.5

4.5

16.7

55.4

22.7

27.3

16.2

20.8

0.67

0.95

−27.8

TD3

19.2

4.5

4.5

16.7

55.4

22.7

27.3

16.2

20.8

0.67

0.95

−27.8

LLM agents

FinMem

−0.6

−4.6

−6.4

2.9

46.6

27.7

−3.9

1.3

7.9

0.15

0.26

−23.2

FinAgent

−35.7

−14.2

−27.9

6.7

8.1

−4.0

38.2

−12.6

−5.2

−0.28

−0.32

−25.1

TradingAgents

7.7

−26.7

19.2

−9.8

−1.2

−9.2

22.2

14.6

2.1

−0.05

0.02

−17.3

Ours

FinPanel

14.5

16.1

5.3

4.9

37.2

25.0

12.5

13.3

16.1

0.60

0.82

−20.7

Table 1: Performance comparison on 2025-FY. Cumulative return (%) per stock and the mean CR, Sharpe ratio, Sortino ratio and maximum drawdown over the eight stocks (MDD: higher is shallower). Every method is in its published configuration, and Table 4 reports the LLM agents without their warm-up; all LLM methods run on gpt-oss-120b with the same inputs and costs. Among the LLM methods, the best per column is in bold and the second best underlined; the FinPanel row is shaded.

FinMem/FinAgent stocks

Added stocks

Mean over the eight stocks

Category

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

CR% \uparrow

SR \uparrow

SoR \uparrow

MDD% \uparrow

Market

Buy-and-hold

−15.2

48.5

0.4

18.3

20.2

8.5

25.1

3.1

13.6

0.85

1.20

−26.9

Rule-based

SMA cross

−10.8

28.9

−0.6

20.9

3.9

−6.8

−0.7

−1.1

4.2

0.54

1.11

−18.9

WMA cross

15.4

11.3

0.4

4.7

15.4

−1.3

10.5

−13.0

5.4

0.38

0.53

−16.7

Bollinger

−4.0

36.5

1.6

11.8

4.7

4.7

33.6

13.3

12.8

1.07

2.48

−13.4

Trend following

3.3

22.5

14.1

19.2

29.3

8.4

−4.0

−16.6

9.5

0.90

1.58

−11.1

ATR band

6.0

23.5

−2.3

8.4

1.0

6.5

29.1

12.5

10.6

0.74

1.25

−20.2

Turn of month

−38.1

−10.8

−18.9

−3.0

−18.6

−4.5

−26.2

−18.1

−17.3

−1.85

−1.95

−23.4

Predictor

ARIMA

−19.2

8.1

−7.2

−0.3

22.3

3.6

46.5

−7.1

5.8

0.43

0.91

−20.6

XGBoost

−18.7

19.5

−14.1

2.0

−3.1

21.9

11.2

11.6

3.8

0.46

1.09

−18.3

RL

A2C

−12.9

21.0

−2.9

15.6

9.4

−0.0

18.2

−1.9

5.8

0.68

1.09

−12.8

PPO

−9.0

27.3

7.4

5.6

15.7

3.5

16.0

0.1

8.3

0.71

0.98

−17.3

SAC

−15.2

43.2

0.4

18.3

20.1

7.6

25.0

3.1

12.8

0.85

1.20

−26.4

TD3

−15.2

43.2

0.4

18.3

20.1

7.6

25.0

3.1

12.8

0.85

1.20

−26.4

LLM agents

FinMem

−33.1

30.6

−6.1

5.5

19.3

12.1

0.0

−12.7

1.9

0.15

0.22

−21.6

FinAgent

−27.0

21.2

−24.9

13.9

−2.8

0.4

38.3

−13.8

0.7

−0.02

0.13

−21.3

TradingAgents

−11.1

−0.8

11.8

−8.5

−7.8

−10.2

11.7

4.1

−1.3

−0.22

−0.23

−15.3

Ours

FinPanel

5.5

52.8

−0.1

10.2

5.4

8.0

10.8

1.1

11.7

0.86

1.34

−18.2

Table 2: Performance comparison on 2025-H1 (the April 2025 tariff shock and the recovery that followed); columns as in Table 1, with the Sharpe and Sortino ratios annualised from the half-year.

Figure 2 shows the cumulative return paths of FinPanel, the three prior LLM agents and buy-and-hold over 2025-FY, and Tables 1 and 2 compare FinPanel with all baselines on 2025-FY and on 2025-H1. We have the following observations. 1) FinPanel outperforms the three prior LLM agents. It returns 16.1% on the mean of the eight stocks over 2025-FY against 7.9% for the best of them run as their papers prescribe, and is ahead of each of them on most stocks and on the mean Sharpe and Sortino ratios; the picture on 2025-H1 is the same. On the four stocks the prior agents were built on, all three end 2025-FY with a loss on the mean of these four, while FinPanel returns 10.2%, about a point behind buy-and-hold at a shallower drawdown on each, and in the stress window it is ahead of buy-and-hold on their mean. 2) Against buy-and-hold, FinPanel’s advantage is the drawdown, not the return. Its drawdown is shallower on every one of the eight stocks, on both windows (Appendix C.4), as the April paths in Figure 2 show. In return, no LLM method, FinPanel included, beats buy-and-hold over 2025-FY, and two technical rules do better than FinPanel on risk-adjusted return, in line with the benchmark’s finding that simple rules are hard for LLM strategies to beat (Li et al., 2026): in a year in which all eight stocks rose, every day spent in cash gives up part of the rise, and buy-and-hold gives up none. 3) The advantage over the prior agents is built in the stress window. The gap to the best of them is wider on 2025-H1 than on 2025-FY, and the TSLA panel of Figure 2 shows how: the panel selected for TSLA, a tail-risk trader among its seats, steps aside in the February–April decline and re-enters in the recovery, while FinMem and FinAgent ride the decline.

### S19 · 4.3 Effect of Persona Selection (RQ2)

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS3)

2025-H1

2025-FY

Panel

CR \uparrow

SR \uparrow

MDD \uparrow

CR \uparrow

SR \uparrow

MDD \uparrow

FinPanel

11.7

0.86

−18.2

16.1

0.60

−20.7

w/o selection

2.6

0.13

−22.9

7.2

0.24

−25.1

w/o sketch

4.7

0.24

−21.5

7.9

0.28

−26.1

Table 3: Effect of persona selection: mean cumulative return (%), Sharpe ratio and maximum drawdown (%) over the eight stocks on 2025-H1 and 2025-FY for the recruited panel (FinPanel), the fixed panel seated on every stock (w/o selection), and the panel recruited from the ticker alone (w/o sketch). Best per column in bold; per-stock values are in Appendix C.1.

Table 3 compares the recruited panel with a fixed panel seated on every stock, the six names the recruiter seated most often across its recruited panels, and with the panel recruited from the ticker alone; a trader seated in more than one of these panels gives the same calls in each (§3.3), so the comparison is paired on the shared calls. We have the following observations. 1) The selection effect accounts for the gain. With the same six seats filled by the fixed panel, the mean return falls by about nine points on both windows and the drawdown deepens, and the recruited panel is ahead on most stocks. The two panels share most of their seats (Appendix D), so the effect is carried by the one or two seats filled differently for a stock. 2) The gain comes from the sketch, not from the name of the stock. Given the ticker alone, the recruiter seats a panel that lands with the fixed panel on both windows, and the recruited panel is ahead of it on nearly every stock. 3) The gap is built in the stress window and carried through the calmer second half: the largest per-stock gaps are TSLA and AMZN on 2025-H1, and the gap at the end of 2025-FY is the 2025-H1 gap carried through.

### S20 · 4.4 Effect of the Track Record and Warm-up (RQ3)

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS4)

2025-H1

2025-FY

Method

CR \uparrow

SR \uparrow

MDD \uparrow

CR \uparrow

SR \uparrow

MDD \uparrow

FinPanel, 2-y

11.7

0.86

−18.2

16.1

0.60

−20.7

FinPanel, zero

11.5

0.86

−17.2

15.6

0.61

−19.5

FinPanel, no record

13.1

0.87

−16.3

16.2

0.55

−20.1

FinMem, 2-y

1.9

0.15

−21.6

7.9

0.15

−23.2

FinMem, zero

10.5

0.70

−23.8

18.6

0.60

−25.3

FinAgent, 2-y

0.7

−0.02

−21.3

−5.2

−0.28

−25.1

FinAgent, zero

−0.2

−0.06

−20.7

−0.9

−0.03

−25.5

TradingAgents

−1.3

−0.22

−15.3

2.1

−0.05

−17.3

Table 4: Effect of the warm-up: mean cumulative return (%), Sharpe ratio and maximum drawdown (%) over the eight stocks on 2025-H1 and 2025-FY for each LLM method with the two-year warm-up its paper prescribes (2-y) and with none (zero), and for FinPanel also with the record removed (no record). Best per column in bold and second best underlined; the FinPanel rows are shaded; TradingAgents is memoryless. Per-stock values are in Appendix C.2.

Table 4 reports each LLM method with its two-year warm-up and with none, and FinPanel also with no record at all, the manager reading the arguments alone. We have the following observations. 1) The gain is in the selection, not in the history on the stock: the panel keeps its performance without a warm-up, and without the record. The same six traders cast the same calls in every row and only what the manager reads differs; from the two-year record to an empty one the mean return moves by less than half a point, and with no record at all it is no lower. 2) The prior agents depend on their warm-up, and not in the way their papers intend. Without it FinMem’s mean return more than doubles on both windows, and FinAgent moves the same way on 2025-FY. We read this as the memory written on 2023–2024 being a liability rather than an asset in a year whose first half carries the tariff shock. 3) Without its warm-up FinMem draws level with the panel in return, by a different route: it holds the stock on far more days and at a deeper drawdown (Appendix C.4), so in a rising year it takes more of buy-and-hold’s return and more of its drawdown; FinAgent and TradingAgents remain behind the panel in both regimes.

### S21 · 4.5 Effect of Panel Size and Aggregation (RQ4)

[原文定位](https://arxiv.org/html/2611.18150v1#S4.SS5)

Figure 3: Mean cumulative return and maximum drawdown against panel size N\in\{1,4,6,8\} on 2025-H1 and 2025-FY, with recruited panels and the two-year record; the light markers are the eight per-stock values. Per-stock values are in Appendix C.3.

Figure 3 varies the panel size, N\in\{1,4,6,8\} , with everything else fixed, the recruiter seating one trader at N{=}1 . We have the following observations. 1) More seats do not substitute for the right ones: six seats are ahead of four and of eight on both windows, with a shallower drawdown than eight on every stock. 2) A single selected trader is a bet on its style. At N{=}1 the recruiter seats its single best fit for each stock; it trails the panel by several points on the mean, has the widest per-stock spread in Figure 3 on 2025-H1, and ends 2025-FY with a loss on three stocks where the panel has none. The trader that would have been best differs across stocks and windows (Appendix C.5), so it could not have been chosen in advance; the panel is a way not to have to. 3) The manager mostly counts, and earns a little by not always counting. Reconstructing on every day the majority vote of the same calls, the manager’s action equals it on most days, and the manager’s book is a few points ahead of the vote’s on both windows (Appendix C.5), a difference carried by TSLA and BA and far smaller than the selection effect, so a stronger aggregator does not substitute for the selection either.

### S22 · 5 Conclusion

[原文定位](https://arxiv.org/html/2611.18150v1#S5)

Who is on the panel decides the panel’s return; how long it has been there does not. These are the findings of this paper, obtained with FinPanel, which selects a panel of named trader personas for each stock from a direction-blind sketch and has a manager read their hierarchical track records. On eight US stocks over the out-of-knowledge year 2025, the selected panel returns 16.1% on the mean against 7.9% for the best of three prior LLM trading agents run as their papers prescribe, with a shallower drawdown than buy-and-hold on every stock; a fixed panel of the same size loses most of the gain, more seats and a stronger aggregator add little, and the panel keeps its performance without a warm-up or any record, whereas the memory-augmented agents’ returns swing with theirs. For the design of multi-agent LLM systems, the implication is that who is in the group is a decision to be made per task, before how the group coordinates, and that for a task without a verifier the members can be selected from a description of the task alone. The panel’s advantage lies in the floor rather than the ceiling: in a rising year no LLM method, ours included, beats buy-and-hold in return.

### S23 · Limitations

[原文定位](https://arxiv.org/html/2611.18150v1#Sx1)

Our evaluation covers eight US stocks over one calendar year, 2025, which was a rising year for all eight with one stress episode in its first half; results are reported per stock and as means over the eight stocks. All LLM methods run on a single backbone, gpt-oss-120b. The three prior agents are re-implemented on our backbone, inputs and position sizing (Appendix A), so their absolute returns are not those of their papers. Trading is simulated: single-stock, long-only and binary, under the benchmark’s execution and cost model, with the news and filings it supplies. The composition question is studied in one task, single-stock trading. Further stocks, years, backbones, tasks and a second stress window are left to future work.

### S24 · Ethics Statement

[原文定位](https://arxiv.org/html/2611.18150v1#Sx2)

The panel members are the names of real, well-known traders and investors, used only as labels for the trading styles the backbone associates with them; the trader prompt addresses the model as the named trader, which is how a style is invoked, and every call, argument and track record attributed to a name in this paper and its artefacts is generated by the model and is not a statement, view or performance of the person named. All data are the public prices, news and filings of the benchmark, and no personal data beyond the public names is used. The system trades a simulated portfolio on historical data; nothing in this paper is investment advice.

### S25 · References

[原文定位](https://arxiv.org/html/2611.18150v1#bib)

Chen and Guestrin (2016)

Tianqi Chen and Carlos Guestrin. 2016.

XGBoost: A

scalable tree boosting system.

In Proceedings of the 22nd ACM SIGKDD International Conference

on Knowledge Discovery and Data Mining (KDD), pages 785–794.

Chen et al. (2024)

Weize Chen, Yusheng Su, Jingwei Zuo, Cheng Yang, Chenfei Yuan, Chi-Min Chan,

Heyang Yu, Yaxi Lu, Yi-Hsin Hung, Chen Qian, Yujia Qin, Xin Cong, Ruobing

Xie, Zhiyuan Liu, Maosong Sun, and Jie Zhou. 2024.

AgentVerse: Facilitating multi-agent collaboration and exploring

emergent behaviors.

In The Twelfth International Conference on Learning

Representations (ICLR).

ArXiv:2308.10848.

Choi et al. (2025)

Hyeong Kyu Choi, Xiaojin Zhu, and Yixuan Li. 2025.

Debate or vote: Which yields better decisions in multi-agent large

language models?

In Advances in Neural Information Processing Systems 38

(NeurIPS).

ArXiv:2508.17536.

Clemen (1989)

Robert T. Clemen. 1989.

Combining forecasts: A review and annotated bibliography.

International Journal of Forecasting, 5(4):559–583.

Du et al. (2024)

Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, and Igor Mordatch.

2024.

Improving factuality and reasoning in language models through

multiagent debate.

In Proceedings of the 41st International Conference on Machine

Learning, volume 235 of Proceedings of Machine Learning Research,

pages 11733–11763.

Fujimoto et al. (2018)

Scott Fujimoto, Herke van Hoof, and David Meger. 2018.

Addressing function approximation error in actor-critic methods.

In Proceedings of the 35th International Conference on Machine

Learning (ICML), volume 80 of Proceedings of Machine Learning

Research, pages 1587–1596.

Goldman Sachs Asset Management (2024)

Goldman Sachs Asset Management. 2024.

Industrializing alpha: A look at multi-manager hedge funds and modern

allocation strategies.

https://am.gs.com/en-lu/advisors/insights/article/2024/multi-manager-hedge-funds-modern-allocation-strategies.

Haarnoja et al. (2018)

Tuomas Haarnoja, Aurick Zhou, Pieter Abbeel, and Sergey Levine. 2018.

Soft actor-critic: Off-policy maximum entropy deep reinforcement

learning with a stochastic actor.

In Proceedings of the 35th International Conference on Machine

Learning (ICML), volume 80 of Proceedings of Machine Learning

Research, pages 1861–1870.

Hong et al. (2024)

Sirui Hong, Mingchen Zhuge, Jiaqi Chen, Xiawu Zheng, Yuheng Cheng, Ceyao Zhang,

Jinlin Wang, Zili Wang, Steven Ka Shing Yau, Zijuan Lin, Liyang Zhou, Chenyu

Ran, Lingfeng Xiao, Chenglin Wu, and Jürgen Schmidhuber. 2024.

MetaGPT: Meta programming for a multi-agent collaborative

framework.

In The Twelfth International Conference on Learning

Representations (ICLR).

ArXiv:2308.00352.

Li et al. (2024)

Junyou Li, Qin Zhang, Yangbin Yu, Qiang Fu, and Deheng Ye. 2024.

More agents is all you need.

Transactions on Machine Learning Research.

ArXiv:2402.05120.

Li et al. (2026)

Weixian Waylon Li, Hyeonjun Kim, Mihai Cucuringu, and Tiejun Ma. 2026.

Can LLM-based

financial investing strategies outperform the market in long run?

In Proceedings of the 32nd ACM SIGKDD Conference on Knowledge

Discovery and Data Mining V.1 (KDD), pages 2711–2722.

ArXiv:2505.07078.

Li et al. (2025)

Xiangyu Li, Yawen Zeng, Xiaofen Xing, Jin Xu, and Xiangmin Xu. 2025.

QuantAgents: Towards multi-agent financial system via simulated trading.

In Findings of the Association for Computational Linguistics:

EMNLP 2025, pages 17438–17464.

Liu et al. (2024)

Zijun Liu, Yanzhe Zhang, Peng Li, Yang Liu, and Diyi Yang. 2024.

A dynamic LLM-powered agent network for task-oriented agent

collaboration.

In First Conference on Language Modeling (COLM).

ArXiv:2310.02170.

Mnih et al. (2016)

Volodymyr Mnih, Adrià Puigdomènech Badia, Mehdi Mirza, Alex Graves,

Timothy Lillicrap, Tim Harley, David Silver, and Koray Kavukcuoglu. 2016.

Asynchronous methods for deep reinforcement learning.

In Proceedings of the 33rd International Conference on Machine

Learning (ICML), volume 48 of Proceedings of Machine Learning

Research, pages 1928–1937.

OpenAI (2025)

OpenAI. 2025.

gpt-oss-120b & gpt-oss-20b model card.

arXiv preprint arXiv:2508.10925.

Schulman et al. (2017)

John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov.

2017.

Proximal policy optimization algorithms.

arXiv preprint arXiv:1707.06347.

Sharpe (1992)

William F. Sharpe. 1992.

Asset allocation:

Management style and performance measurement.

The Journal of Portfolio Management, 18(2):7–19.

Shinn et al. (2023)

Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu

Yao. 2023.

Reflexion: Language agents with verbal reinforcement learning.

In Advances in Neural Information Processing Systems 36

(NeurIPS).

ArXiv:2303.11366.

Tian et al. (2025)

Chunhao Tian, Yutong Wang, Xuebo Liu, Zhexuan Wang, Liang Ding, Miao Zhang, and

Min Zhang. 2025.

AgentInit: Initializing LLM-based multi-agent systems via

diversity and expertise orchestration for effective and efficient

collaboration.

In Findings of the Association for Computational Linguistics:

EMNLP 2025.

ArXiv:2509.19236.

Wang et al. (2024)

Zhenhailong Wang, Shaoguang Mao, Wenshan Wu, Tao Ge, Furu Wei, and Heng Ji.

2024.

Unleashing

the emergent cognitive synergy in large language models: A task-solving agent

through multi-persona self-collaboration.

In Proceedings of the 2024 Conference of the North American

Chapter of the Association for Computational Linguistics: Human Language

Technologies (Volume 1: Long Papers), pages 257–279.

Wu and Ito (2025)

Zengqing Wu and Takayuki Ito. 2025.

The hidden

strength of disagreement: Unraveling the consensus-diversity tradeoff in

adaptive multi-agent systems.

In Proceedings of the 2025 Conference on Empirical Methods in

Natural Language Processing, pages 15277–15297. Association for

Computational Linguistics.

Xiao et al. (2024)

Yijia Xiao, Edward Sun, Di Luo, and Wei Wang. 2024.

TradingAgents: Multi-agents LLM financial trading framework.

arXiv preprint arXiv:2412.20138.

Oral at the Multi-Agent AI in the Real World workshop, AAAI 2025.

Yu et al. (2025)

Yangyang Yu, Haohang Li, Zhi Chen, Yuechen Jiang, Yang Li, Denghui Zhang, Rong

Liu, Jordan W. Suchow, and Khaldoun Khashanah. 2025.

FinMem: A

performance-enhanced LLM trading agent with layered memory and character

design.

IEEE Transactions on Big Data, 11(6):3443–3459.

ArXiv:2311.13743; extended abstract in Proceedings of the AAAI

Symposium Series 3(1), 2024.

Yu et al. (2024)

Yangyang Yu, Zhiyuan Yao, Haohang Li, Zhiyang Deng, Yupeng Cao, Zhi Chen,

Jordan W. Suchow, Rong Liu, Zhenyu Cui, Zhaozhuo Xu, Denghui Zhang, Koduvayur

Subbalakshmi, Guojun Xiong, Yueru He, Jimin Huang, Dong Li, and Qianqian Xie.

2024.

FinCon: A synthesized LLM multi-agent system with conceptual

verbal reinforcement for enhanced financial decision making.

In Advances in Neural Information Processing Systems 37

(NeurIPS).

ArXiv:2407.06567.

Zhang et al. (2026)

Jiayi Zhang, Simon Yu, Derek Chong, Anthony Sicilia, Michael R. Tomz,

Christopher D. Manning, and Weiyan Shi. 2026.

Verbalized sampling: How to mitigate mode collapse and unlock LLM

diversity.

In Proceedings of the 43rd International Conference on Machine

Learning (ICML).

ArXiv:2510.01171.

Zhang et al. (2024)

Wentao Zhang, Lingxuan Zhao, Haochong Xia, Shuo Sun, Jiaze Sun, Molei Qin,

Xinyi Li, Yuqing Zhao, Yilei Zhao, Xinyu Cai, Longtao Zheng, Xinrun Wang, and

Bo An. 2024.

A multimodal

foundation agent for financial trading: Tool-augmented, diversified, and

generalist.

In Proceedings of the 30th ACM SIGKDD Conference on Knowledge

Discovery and Data Mining (KDD), pages 4314–4325.

Zheng et al. (2024)

Mingqian Zheng, Jiaxin Pei, Lajanugen Logeswaran, Moontae Lee, and David

Jurgens. 2024.

When “a

helpful assistant” is not really helpful: Personas in system prompts do not

improve performances of large language models.

In Findings of the Association for Computational Linguistics:

EMNLP 2024, pages 15126–15154.

Zhu et al. (2026)

Xiaochen Zhu, Caiqi Zhang, Yizhou Chi, Tom Stafford, Nigel Collier, and Andreas

Vlachos. 2026.

Demystifying multi-agent debate: The role of confidence and

diversity.

In Findings of the Association for Computational Linguistics:

ACL 2026, pages 33909–33930.

ArXiv:2601.19921.

### S26 · Data and windows.

[原文定位](https://arxiv.org/html/2611.18150v1#A1.SS0.SSS0.Px1)

Prices are FINSABER’s daily bars; news are the top five items per trading day by embedding relevance over a seven-day window; filings are summaries of the latest 10-K/10-Q; all are cut at the decision day and shared by every method. The training and warm-up segment runs from 2023-01-01 to 2024-12-31 and the test period, 2025-FY, from 2025-01-02 to 2025-12-30 (249 scored days); each method holds one portfolio across the whole period, starting with $100k, with orders filled at the next open under the benchmark’s commission and slippage. 2025-H1 is the first 121 scored days of the same run, reported as the short window.

### S27 · Selection of the four added stocks.

[原文定位](https://arxiv.org/html/2611.18150v1#A1.SS0.SSS0.Px2)

The four stocks outside the FinMem/FinAgent set were chosen by a rule on the training segment: for each GICS sector not already represented by the four, take the benchmark stock with the most news items, then keep the four sectors with the highest such counts, which gives GS, WMT, BA and XOM.

### S28 · Baselines.

[原文定位](https://arxiv.org/html/2611.18150v1#A1.SS0.SSS0.Px3)

The six rules, the two predictors and the four RL agents are FINSABER’s implementations on the same data and cost model; the RL agents train on the two-year segment before the test period under its protocol, and SAC and TD3 both converge to an always-long policy on every stock, so their rows coincide and track buy-and-hold.

### S29 · Re-implemented agents.

[原文定位](https://arxiv.org/html/2611.18150v1#A1.SS0.SSS0.Px4)

FinMem, FinAgent and TradingAgents are ported into our framework with their public prompts and memory designs, on the same backbone and data as FinPanel. Common to the three: gpt-oss-120b in place of the GPT-4-class backbones of their papers, the shared top-five news and filing summaries in place of their own feeds, and our single-stock, long-only, binary position. FinMem keeps its four-layer memory, retrieval score, self-adaptive character, warm-up pass and prompts; the per-article sentiment line of its prompt is omitted, as the benchmark’s news carries no sentiment scores. FinAgent keeps its five-stage pipeline, three memory stores and the benchmark’s verbatim prompt assembly; its price and trading charts are rendered as text tables rather than images, the tool-augmentation stage is omitted, and the warm-up runs the plain pipeline for two years rather than three with teacher-forced reflections. TradingAgents keeps its analyst, researcher, trader, risk and manager roles with their debate lengths, but not its reflection memory, so it is memoryless and its two warm-up regimes coincide; its analysts read the frozen inputs rather than live tools, and one model replaces its deep- and quick-thinking pair.

### S30 · Appendix B Reproducibility

[原文定位](https://arxiv.org/html/2611.18150v1#A2)

All LLM calls run at temperature zero, and the backbone is served locally under deterministic inference, so a reply does not depend on the other requests in its batch. Across independent runs weeks apart, identical prompts returned identical replies in over 99.8% of calls, so a run is reproducible from its inputs; re-run on the same sketch, the recruiter returns the same panel. Because a trader’s daily prompt carries no panel- or record-dependent input, a trader’s calls are identical in every configuration that seats it, so every ablation in the paper is paired on the same trader calls. FinMem and FinAgent retrieve their memories with text-embedding-ada-002; three independent runs of FinMem’s zero-warm-up year reproduce its mean CR within one point. The panel retrieves nothing by embedding. The code, the prompts, the re-implemented baselines and the run outputs behind every table and figure are released.

### S31 · Appendix C Per-Stock Results

[原文定位](https://arxiv.org/html/2611.18150v1#A3)

The tables of this section give, per stock and in the columns of Table 1, the values behind the ablation tables and the figure of §4.

### S32 · C.1 Persona Selection

[原文定位](https://arxiv.org/html/2611.18150v1#A3.SS1)

Table 5 expands Table 3: the recruited panel, the fixed panel and the panel recruited from the ticker alone.

FinMem/FinAgent stocks

Added stocks

Mean over the eight stocks

Window

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

CR% \uparrow

SR \uparrow

SoR \uparrow

MDD% \uparrow

FinPanel

5.5

52.8

−0.1

10.2

5.4

8.0

10.8

1.1

11.7

0.86

1.34

−18.2

w/o selection

−16.9

39.7

−15.4

7.5

8.0

−4.9

1.1

1.3

2.6

0.13

0.16

−22.9

2025-H1

w/o sketch

−9.4

52.7

−10.4

3.3

−0.6

9.5

0.3

−7.4

4.7

0.24

0.44

−21.5

FinPanel

14.5

16.1

5.3

4.9

37.2

25.0

12.5

13.3

16.1

0.60

0.82

−20.7

w/o selection

−17.0

8.5

−10.4

4.3

44.9

10.3

−1.9

18.7

7.2

0.24

0.29

−25.1

2025-FY

w/o sketch

−6.6

10.8

−6.7

0.1

39.1

24.9

−4.7

6.3

7.9

0.28

0.38

−26.1

Table 5: Effect of persona selection per stock: cumulative return (%) per stock and the mean CR, Sharpe ratio, Sortino ratio and maximum drawdown over the eight stocks, on 2025-H1 and 2025-FY, for the rows of Table 3.

### S33 · C.2 Warm-up

[原文定位](https://arxiv.org/html/2611.18150v1#A3.SS2)

Table 6 expands Table 4: each LLM method with its two-year warm-up and with none.

FinMem/FinAgent stocks

Added stocks

Mean over the eight stocks

Window

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

CR% \uparrow

SR \uparrow

SoR \uparrow

MDD% \uparrow

FinPanel, 2-y

5.5

52.8

−0.1

10.2

5.4

8.0

10.8

1.1

11.7

0.86

1.34

−18.2

FinPanel, zero

18.6

48.0

−4.9

8.5

3.7

8.5

7.2

2.3

11.5

0.86

1.50

−17.2

FinPanel, no record

9.3

54.0

−2.3

14.9

11.6

6.7

3.8

6.5

13.1

0.87

1.30

−16.3

FinMem, 2-y

−33.1

30.6

−6.1

5.5

19.3

12.1

0.0

−12.7

1.9

0.15

0.22

−21.6

FinMem, zero

−9.8

48.3

−0.1

7.1

19.3

7.7

12.9

−1.5

10.5

0.70

0.94

−23.8

FinAgent, 2-y

−27.0

21.2

−24.9

13.9

−2.8

0.4

38.3

−13.8

0.7

−0.02

0.13

−21.3

FinAgent, zero

−38.1

22.3

−17.6

7.6

−0.9

−1.0

26.3

−0.2

−0.2

−0.06

−0.02

−20.7

2025-H1

TradingAgents

−11.1

−0.8

11.8

−8.5

−7.8

−10.2

11.7

4.1

−1.3

−0.22

−0.23

−15.3

FinPanel, 2-y

14.5

16.1

5.3

4.9

37.2

25.0

12.5

13.3

16.1

0.60

0.82

−20.7

FinPanel, zero

15.3

16.6

6.9

7.1

33.4

20.9

4.0

20.9

15.6

0.61

0.86

−19.5

FinPanel, no record

10.1

16.8

3.1

17.2

50.0

19.1

−8.2

21.5

16.2

0.55

0.79

−20.1

FinMem, 2-y

−0.6

−4.6

−6.4

2.9

46.6

27.7

−3.9

1.3

7.9

0.15

0.26

−23.2

FinMem, zero

26.6

5.3

2.5

5.9

54.4

26.9

15.0

12.0

18.6

0.60

0.81

−25.3

FinAgent, 2-y

−35.7

−14.2

−27.9

6.7

8.1

−4.0

38.2

−12.6

−5.2

−0.28

−0.32

−25.1

FinAgent, zero

−39.4

−17.4

−13.9

5.0

14.7

12.0

22.1

10.1

−0.9

−0.03

−0.03

−25.5

2025-FY

TradingAgents

7.7

−26.7

19.2

−9.8

−1.2

−9.2

22.2

14.6

2.1

−0.05

0.02

−17.3

Table 6: Effect of the warm-up per stock: columns as in Table 5, for the rows of Table 4.

### S34 · C.3 Panel Size

[原文定位](https://arxiv.org/html/2611.18150v1#A3.SS3)

Table 7 gives the values behind Figure 3, at N\in\{1,4,6,8\} with recruited panels and the two-year record.

FinMem/FinAgent stocks

Added stocks

Mean over the eight stocks

Window

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

CR% \uparrow

SR \uparrow

SoR \uparrow

MDD% \uparrow

N{=}1

−19.1

64.7

−18.0

14.7

−1.8

9.5

20.7

−8.1

7.8

0.48

1.12

−20.8

N{=}4

−7.6

40.7

−3.6

2.8

12.1

3.2

−4.6

−9.7

4.2

0.12

0.22

−19.0

N{=}6

5.5

52.8

−0.1

10.2

5.4

8.0

10.8

1.1

11.7

0.86

1.34

−18.2

2025-H1

N{=}8

−13.0

39.8

−9.8

5.7

1.0

1.9

3.7

6.8

4.5

0.29

0.41

−21.3

N{=}1

−19.7

33.9

−14.7

13.0

26.4

25.7

13.6

−2.6

9.5

0.29

0.42

−24.1

N{=}4

−2.8

3.4

−2.1

3.2

50.0

21.9

−10.2

8.2

9.0

0.26

0.36

−22.5

N{=}6

14.5

16.1

5.3

4.9

37.2

25.0

12.5

13.3

16.1

0.60

0.82

−20.7

2025-FY

N{=}8

3.4

5.4

−2.9

7.4

39.0

17.5

−4.6

28.5

11.7

0.41

0.56

−24.2

Table 7: Panel size per stock: columns as in Table 5, at N\in\{1,4,6,8\} with recruited panels and the two-year record, behind Figure 3.

### S35 · C.4 Sharpe Ratio, Drawdown and Exposure

[原文定位](https://arxiv.org/html/2611.18150v1#A3.SS4)

Tables 8, 9 and 10 give, per stock, the Sharpe ratio, the maximum drawdown and the exposure, the share of scored days on which the book holds the stock, behind the risk statements of §4.2 and §4.4: buy-and-hold, the three prior agents under both warm-up regimes, and FinPanel with the two-year record, with an empty one and with none.

FinMem/FinAgent stocks

Added stocks

Window

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

Mean

Buy-and-hold

−0.11

2.33

0.13

1.22

1.12

0.63

1.21

0.27

0.85

FinMem, 2-y

−1.64

1.79

−0.44

0.53

1.08

0.97

0.00

−1.12

0.15

FinMem, zero

0.03

2.59

−0.02

0.59

1.08

0.68

0.73

−0.09

0.70

FinAgent, 2-y

−1.42

1.64

−2.77

1.32

−0.32

−0.00

2.99

−1.64

−0.02

FinAgent, zero

−2.99

1.68

−1.60

0.70

−0.06

−0.19

2.07

−0.05

−0.06

TradingAgents

−0.69

−0.17

0.91

−1.17

−0.96

−1.47

1.40

0.40

−0.22

FinPanel, 2-y

0.41

2.72

0.09

0.77

0.40

0.61

1.85

0.07

0.86

FinPanel, zero

1.71

2.41

−0.31

0.65

0.31

0.64

1.25

0.19

0.86

2025-H1

FinPanel, no record

0.80

2.68

−0.05

1.10

0.75

0.53

0.60

0.56

0.87

Buy-and-hold

0.55

0.23

0.22

0.64

1.49

0.92

0.76

0.64

0.68

FinMem, 2-y

0.13

−0.11

−0.19

0.08

1.31

1.07

−1.12

0.03

0.15

FinMem, zero

0.64

0.23

0.10

0.24

1.47

1.10

0.48

0.52

0.60

FinAgent, 2-y

−1.14

−0.65

−1.39

0.29

0.35

−0.28

1.52

−0.91

−0.28

FinAgent, zero

−1.49

−0.80

−0.66

0.20

0.61

0.54

0.89

0.45

−0.03

TradingAgents

0.31

−1.70

0.84

−0.86

−0.19

−0.91

1.24

0.86

−0.05

FinPanel, 2-y

0.52

0.56

0.23

0.19

1.15

0.95

0.58

0.61

0.60

FinPanel, zero

0.79

0.56

0.28

0.28

1.08

0.80

0.14

0.91

0.61

2025-FY

FinPanel, no record

0.45

0.57

0.16

0.68

1.52

0.75

−0.67

0.96

0.55

Table 8: Sharpe ratio per stock and its mean over the eight stocks, on 2025-H1 and 2025-FY.

FinMem/FinAgent stocks

Added stocks

Window

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

Mean

Buy-and-hold

−48.3

−19.3

−31.2

−20.6

−31.1

−21.9

−26.6

−16.1

−26.9

FinMem, 2-y

−44.3

−21.5

−25.5

−14.0

−31.0

−14.8

0.0

−21.5

−21.6

FinMem, zero

−40.2

−18.3

−17.8

−22.7

−31.0

−13.8

−30.8

−16.1

−23.8

FinAgent, 2-y

−30.6

−20.0

−34.8

−13.3

−20.0

−19.8

−8.6

−23.1

−21.3

FinAgent, zero

−39.1

−14.5

−32.7

−17.7

−22.2

−14.6

−9.0

−15.6

−20.7

TradingAgents

−27.5

−11.2

−13.6

−18.6

−16.3

−15.7

−10.9

−8.6

−15.3

FinPanel, 2-y

−19.4

−18.0

−29.0

−18.0

−29.6

−20.0

−3.1

−8.6

−18.2

FinPanel, zero

−4.0

−18.3

−29.9

−18.2

−31.1

−22.1

−4.6

−9.1

−17.2

2025-H1

FinPanel, no record

−7.3

−18.1

−28.3

−14.0

−27.3

−22.2

−3.6

−10.0

−16.3

Buy-and-hold

−48.3

−30.9

−31.2

−20.6

−31.1

−21.9

−26.6

−16.1

−28.3

FinMem, 2-y

−44.3

−29.5

−25.5

−14.0

−31.0

−14.8

−5.2

−21.5

−23.2

FinMem, zero

−40.2

−30.3

−17.8

−22.7

−31.0

−13.8

−30.8

−16.1

−25.3

FinAgent, 2-y

−40.0

−30.0

−39.0

−13.3

−20.0

−21.4

−13.7

−23.1

−25.1

FinAgent, zero

−49.9

−33.4

−32.7

−17.7

−22.2

−14.6

−18.0

−15.6

−25.5

TradingAgents

−27.5

−27.0

−13.6

−18.6

−16.3

−15.7

−10.9

−8.6

−17.3

FinPanel, 2-y

−19.4

−25.7

−29.0

−18.0

−29.6

−20.0

−15.4

−8.6

−20.7

FinPanel, zero

−5.8

−24.1

−29.9

−18.2

−31.1

−22.1

−15.2

−9.1

−19.5

2025-FY

FinPanel, no record

−12.9

−26.6

−28.3

−14.0

−27.3

−22.2

−20.0

−10.0

−20.1

Table 9: Maximum drawdown (%) per stock and its mean over the eight stocks, on 2025-H1 and 2025-FY; the higher value is the shallower drawdown.

FinMem/FinAgent stocks

Added stocks

Window

Method

TSLA

NFLX

AMZN

MSFT

GS

WMT

BA

XOM

Mean

Buy-and-hold

100

100

100

100

100

100

100

100

100

FinMem, 2-y

61

80

57

47

98

84

0

84

64

FinMem, zero

80

84

45

89

98

64

88

81

79

FinAgent, 2-y

35

69

51

57

65

56

50

59

55

FinAgent, zero

33

68

48

54

65

63

50

66

56

TradingAgents

23

20

30

33

25

23

21

22

25

FinPanel, 2-y

22

82

86

68

73

83

11

59

60

FinPanel, zero

10

84

71

70

66

84

20

71

60

2025-H1

FinPanel, no record

12

78

86

65

73

72

12

62

58

Buy-and-hold

100

100

100

100

100

100

100

100

100

FinMem, 2-y

72

71

78

47

98

92

4

91

69

FinMem, zero

90

85

53

92

99

78

94

64

82

FinAgent, 2-y

37

59

51

68

67

60

52

58

57

FinAgent, zero

38

55

41

60

65

70

55

68

57

TradingAgents

23

21

27

33

25

22

25

24

25

FinPanel, 2-y

20

76

92

78

75

84

31

67

65

FinPanel, zero

9

80

77

80

72

80

38

73

64

2025-FY

FinPanel, no record

13

78

90

75

73

76

31

69

63

Table 10: Exposure per stock, the share (%) of scored days on which the book holds the stock, and its mean over the eight stocks, on 2025-H1 and 2025-FY.

### S36 · C.5 Each Trader Alone

[原文定位](https://arxiv.org/html/2611.18150v1#A3.SS5)

Table 11 replays each trader of the default panel as if it were the whole panel, next to the manager’s actions and the majority vote of the same calls, with ties between BUY and SELL resolved to HOLD.

Stock

Window

Manager

Majority

Best seat

best

median

worst

TSLA

2025-H1

5.0

−11.6

Buffett

4.2

−14.4

−26.5

TSLA

2025-FY

14.2

−9.2

Buffett

4.2

−8.1

−28.0

NFLX

2025-H1

54.6

57.0

Livermore

59.4

52.6

37.5

NFLX

2025-FY

16.0

28.0

Livermore

32.8

16.8

−0.8

AMZN

2025-H1

−1.9

−8.5

Dreman

3.2

−3.6

−7.3

AMZN

2025-FY

5.5

−2.7

Dreman

29.4

4.6

−1.4

MSFT

2025-H1

10.0

7.5

Lynch

17.9

8.4

−3.8

MSFT

2025-FY

4.5

6.7

Lynch

15.8

5.8

−5.6

GS

2025-H1

4.8

0.9

Jones

9.7

0.8

−6.4

GS

2025-FY

35.3

37.2

Jones

38.9

29.9

21.8

WMT

2025-H1

8.1

8.2

Shaw

12.7

10.1

−8.5

WMT

2025-FY

24.3

19.7

Simons

26.9

18.5

3.1

BA

2025-H1

10.7

3.8

Soros

23.2

8.1

0.0

BA

2025-FY

12.4

−4.2

Dennis

20.8

15.1

0.0

XOM

2025-H1

−0.6

4.8

Soros

12.0

6.1

−22.3

XOM

2025-FY

12.1

18.9

Soros

32.1

19.8

−16.0

Table 11: Each trader of the default N{=}6 panel replayed alone, cumulative return (%) without costs, open to open, on 2025-H1 and 2025-FY: the manager’s actions, the majority vote of the panel’s calls, and each trader as if it were the whole panel (BUY = long from the next open, SELL = flat, HOLD = unchanged); best, median and worst are over the six traders.

### S37 · The sketch and the panel for TSLA.

[原文定位](https://arxiv.org/html/2611.18150v1#A4.SS0.SSS0.Px1)

For TSLA over 2023–2024 the sketch reads: annualised volatility 58%, an average absolute daily move of 2.7%, 34% of days moving 3% or more, an average intraday range of 4.2% and overnight gap of 1.5%, and a one-day autocorrelation of + 0.03. The six names the recruiter seats on it are those shown in Figure 1; the recruited panel of every stock is listed in Table 12.

### S38 · Ballots.

[原文定位](https://arxiv.org/html/2611.18150v1#A4.SS0.SSS0.Px2)

The names trade differently. Over the 2025-H1 cells of the recruited N{=}6 panels, the six seats disagree on 77% of the scored days and cast all three of BUY, SELL and HOLD on 30%; the share of BUY calls per seat ranges from 0% to 93% with a median of 61%, 12 of the 48 seats saying BUY on fewer than 30% of days and 1 on more than 90%. The fixed panel, whose names were not chosen for the stock, disagrees more often, on 83% of days, and casts all three calls on 35%.

### S39 · The fixed panel.

[原文定位](https://arxiv.org/html/2611.18150v1#A4.SS0.SSS0.Px3)

The w/o selection configuration seats the six names the recruiter seated most often across its recruited panels: Jim Simons, Paul Tudor Jones, George Soros, Richard Dennis, Jesse Livermore and Warren Buffett, in that order on every stock. The recruited panel of each stock shares 4.0 of its six seats with this panel on average (per stock in Table 12).

Stock

Recruited panel ( N{=}6 )

Fixed

TSLA

Paul Tudor Jones, Jesse Livermore, Jim Simons, George Soros, Nassim Nicholas Taleb, Warren Buffett

5

NFLX

Ed Seykota, Paul Tudor Jones, Jesse Livermore, Jim Simons, William O’Neil, Richard Dennis

4

AMZN

Paul Tudor Jones, David Dreman, Warren Buffett, Jim Simons, George Soros, Jesse Livermore

5

MSFT

Paul Tudor Jones, Linda Bradford Raschke, Jim Simons, Peter Lynch, George Soros, Nassim Nicholas Taleb

3

GS

Jesse Livermore, Paul Tudor Jones, Ed Thorp, Richard Dennis, George Soros, Jim Simons

5

WMT

Warren Buffett, Jim Simons, John Paulson, Richard Dennis, David Shaw, Benjamin Graham

3

BA

Richard Dennis, Jim Simons, Nassim Nicholas Taleb, Paul Tudor Jones, George Soros, Linda Bradford Raschke

4

XOM

Paul Tudor Jones, Linda Bradford Raschke, Tom DeMark, Ed Seykota, George Soros, Jim Simons

3

Table 12: Recruited N{=}6 panels per stock, and the number of seats shared with the fixed panel.

### S40 · Appendix E Prompts

[原文定位](https://arxiv.org/html/2611.18150v1#A5)

The four FinPanel prompts, verbatim; the placeholders in braces are filled with data.
