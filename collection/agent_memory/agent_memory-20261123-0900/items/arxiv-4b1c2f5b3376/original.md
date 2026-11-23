---
schema_version: 1
kind: original_snapshot
title: 'PACE-Mem: Prefix-Aware Complementary Evidence for Multimodal Agents'
source_id: paper-fed625a5-923f-4473-b492-5f024671b940
source: arXiv
authors:
- Ren, Shidu
- Tu, Rong-cheng
- Zhou, Hang
- Luo, Xiao
published_at: '2026-10-17'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2610.24378v1
captured_at: '2026-11-23T08:40:58.467315+00:00'
content_sha256: ff1f5da9f468db6a320af359a141f20d030c4736d82822d7228894e4ffc60637
coverage: full_text
research_coverage: full_text
---

# PACE-Mem: Prefix-Aware Complementary Evidence for Multimodal Agents

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2610.24378v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2610.24378v1)；响应 SHA-256：`cb8d480bc5fe15da5b488f056dc861848eea1f6982e00b54a3d241123952491a`；抓取时间：2026-11-23T08:40:33.662650+00:00。
- [text/html](https://arxiv.org/html/2610.24378v1)；响应 SHA-256：`45f90772ccbce97ea94fb237af98697e9af541aa3910fb57529fabd45e89d499`；抓取时间：2026-11-23T08:40:36.813843+00:00。

## 抽取正文

### S1 · PACE-Mem: Prefix-Aware Complementary Evidence for Multimodal Agents

[原文定位](https://arxiv.org/html/2610.24378v1)

Shidu Ren

Rong-cheng Tu

Hang Zhou

Xiao Luo

††thanks: Code: https://github.com/Shidu-Ren/PACE-Mem.††thanks: Corresponding author: Rong-cheng˜Tu.††thanks: Shidu Ren is with the Edward S. Rogers Sr. Department of Electrical and Computer Engineering, University of Toronto, Toronto, ON M5S 3G4, Canada (e-mail: ryan.ren@mail.utoronto.ca).††thanks: Rong-cheng Tu is with the College of Computing and Data Science, Nanyang Technological University, Singapore 639798 (e-mail: rongcheng.tu@ntu.edu.sg).††thanks: Hang Zhou is with the Department of Statistics and Operations Research and the School of Data and Information Science, The University of North Carolina at Chapel Hill, Chapel Hill, NC 27599 USA (e-mail: hzh@unc.edu).††thanks: Xiao Luo is with the Department of Statistics, University of Wisconsin–Madison, Madison, WI 53706 USA (e-mail: xiao.luo@wisc.edu).

### S2 · Abstract

[原文定位](https://arxiv.org/html/2610.24378v1#abstract1)

As multimodal agents accumulate experience, their long-term memories contain many similar observations of recurring scenes, actions, and entities. Answer quality depends on the evidence retrieved from these memories into the model’s context. However, query-relevant memories may contain overlapping information, and a fixed retrieval depth may return too little or too much evidence for a given question. To address these challenges, we propose PACE-Mem, Prefix-Aware Complementary Evidence, which constructs a complementary evidence sequence and determines its length from the same selection trajectory. For structured memories, query-guided pooling combines records within each clip to obtain relevance scores and representations. Using these relevance scores and representations, maximal marginal relevance (MMR) selection balances query relevance against overlap with previously selected evidence. From the resulting score trajectory, a prefix-length selection algorithm determines retrieval depth by comparing length-normalized adjacent declines, accounting for both score changes and the amount of evidence accumulated. PACE-Mem is a training-free, plug-in retrieval method for clip-based agent memory systems, leaving memory construction and answer generation unchanged. Across three long-video benchmarks and two agent frameworks, PACE-Mem improves question-answering accuracy by an average of 1.6% over Adaptive- k , the strongest baseline at comparable mean retrieval depths. Further analysis reveals that jointly adding and removing evidence is associated with larger net accuracy gains than either change alone.

### S3 · Index Terms:

[原文定位](https://arxiv.org/html/2610.24378v1)

Long-term memory, memory retrieval, multimodal agents, retrieval depth, video question answering.

Fig. 1: Evidence selection in long-video memory, illustrated with VideoMME-Long frames. Top: retrieved views repeat nearby activity around a pole-vault attempt while omitting the view that reveals contact with the bar. Middle: a short prefix misses the check handoff. Bottom: a long prefix includes unrelated artwork after the key view. PACE-Mem chooses prefix length from the scores obtained while selecting complementary clips.

### S4 · I Introduction

[原文定位](https://arxiv.org/html/2610.24378v1#S1)

Multimodal agents use long-term memory to answer questions about visual events and speech encountered in past experiences [1, 2, 3]. As interactions accumulate, this memory preserves information beyond the agent’s current observation. Retrieval brings relevant experiences into the model’s context [4, 5], making the evidence available at answering time depend on which parts of the stored history are returned.

Agent memory retrieval operates over an accumulated stream of experience, where relevant records can be strongly correlated. This overlap within a shared history distinguishes memory retrieval from search over heterogeneous document collections [6]. In multimodal memory, adjacent video intervals often depict the same scene, people, or ongoing action. An event may appear in both visual descriptions and speech transcripts, and structured memory may associate multiple episodic and semantic records with one interval. Ranking records independently by relevance can therefore return repeated content while overlooking a decisive detail. In the top example of Fig. 1, relevance-only retrieval returns similar pole-vault views but misses the view revealing contact with the bar. Evidence needs also vary by question: a short context may omit necessary facts, while a long one can make relevant information difficult to use [7]. The middle and bottom examples of Fig. 1 illustrate a missed check handoff and the inclusion of visually salient but unrelated artwork, respectively.

These examples show why retrieval must determine both which records to return and how many. A longer context can preserve existing evidence while adding new clips, whereas changing its composition can introduce a missing fact and remove competing information without increasing its size.

Existing work addresses agent memory through memory-system design and retrieval-time evidence selection. xMemory builds a revisable hierarchy of memory components and groups, then retrieves through this hierarchy with uncertainty-guided evidence expansion [6]. A-MEM organizes memories as interconnected notes and updates their links and contextual attributes as new experiences arrive [8]. A complementary direction develops retrieval methods that control which evidence enters the answer context. Adaptive-RAG uses a question-complexity classifier to choose among no retrieval, single-step retrieval, and iterative retrieval [9]. Adaptive- k locates the largest gap in ranked query–document relevance scores and extends the resulting cutoff with a fixed buffer [10]. Redundancy-aware selection has also been combined with quantity control, using relative declines between consecutive maximal marginal relevance (MMR) scores or gaps between utilities that account for redundancy [11, 12].

Improved memory organization alone does not ensure complementary evidence or a suitable retrieval depth. Even structured memories can retain overlapping observations of the same scene from similar viewpoints. Fixed-depth retrieval cannot adapt to varying evidence needs, while question-based routing and initial relevance-gap cutoffs do not track overlap with subsequently selected evidence. Redundancy-aware selection accounts for this overlap, but adjacent score declines alone do not explicitly reflect the amount of evidence already selected. The remaining question is how to compare candidate stopping points that correspond to different prefix lengths.

To address this problem, we propose PACE-Mem, Prefix-Aware Complementary Evidence, which determines evidence composition and retrieval depth from a shared selection trajectory. For structured memories, query-guided pooling combines related records within each clip to obtain relevance scores and representations for ranking and redundancy assessment. Flat memories use their existing clip representations. MMR [13] then constructs an evidence sequence by balancing query relevance against overlap with earlier selections. From the recorded scores, our prefix-length selection algorithm chooses the initial portion of this sequence to return. It compares adjacent score declines after length normalization, accounting for both local score changes and the amount of evidence accumulated. PACE-Mem is training-free and can be plugged into these memory interfaces without changing memory construction or answer generation. Evidence selection requires no additional foundation-model calls.

We evaluate PACE-Mem with M3-Agent and a retrieval-based SiLVR configuration on M3Bench Robot, M3Bench Web, and VideoMME-Long. Average accuracy rises from 44.2% with Original M3-Agent to 52.2% with PACE-Mem, an 8.0% gain. Across the two frameworks and three benchmarks, PACE-Mem improves accuracy by an average of 1.6% over Adaptive- k , the strongest baseline at comparable mean retrieval depths.

Further evidence-set analysis shows that similar retrieval depths can correspond to different evidence compositions. In SiLVR’s single-retrieval setting, questions for which PACE-Mem both adds and removes clips relative to Fixed-7 exhibit larger within-group net accuracy gains than those involving only additions or only removals. This finding highlights the importance of evidence composition: retrieval must determine not only how much evidence to return, but also which evidence to retain, introduce, and remove.

Our contributions are as follows:

•

We formulate memory retrieval as the joint selection of evidence composition and retrieval depth, where the returned amount depends on the complementary evidence accumulated for each question.

•

We propose PACE-Mem, a training-free, plug-in method that combines complementary sequence construction with length-normalized prefix-length selection. For structured memories, query-guided pooling supplies relevance scores and representations for both candidate ranking and redundancy assessment.

•

We evaluate PACE-Mem in two agent frameworks across three long-video benchmarks, covering structured and flat memory interfaces. Paired evidence-set analysis relates membership changes to answer corrections and regressions, complementing aggregate accuracy and retrieval-depth comparisons.

### S5 · II Related Work

[原文定位](https://arxiv.org/html/2610.24378v1#S2)

Fig. 2: Retrieval with PACE-Mem. The host encodes video into textual memory. For structured memories, similar records within each clip are grouped before query-guided pooling produces relevance scores and evidence representations. Consistent blue shades track clip identities across the relevance ranking and MMR sequence. The largest raw decline occurs at k=2 , while the length-normalized criterion selects K^{*}=4 . The answer model receives the selected prefix in chronological order. The question, answer, and memory excerpts are adapted from VideoMME-Long question 769-2; clip IDs and scores are schematic.

### S6 · II-A Agent Memory

[原文定位](https://arxiv.org/html/2610.24378v1#S2.SS1)

Agent memory systems organize, update, and retrieve accumulated experience to support later interactions [14]. Generative Agents and MemoryBank retain observations or conversational information, while Reflexion stores feedback to guide subsequent attempts [4, 5, 15]. MemGPT and MemoryOS manage growing histories across memory tiers [16, 17]. To update content, Mem0 reconciles extracted conversational facts with existing memories, while A-MEM links new notes to prior records and revises their contextual attributes [18, 8]. xMemory addresses correlated records through hierarchical organization and uncertainty-guided expansion [6]. For multimodal experience, M3-Agent links episodic and semantic records around entities and retrieves them during iterative reasoning [1]. SiLVR [2] provides video descriptions that form the flat evidence store in our retrieval-based configuration. Memory organization alone does not determine which overlapping records to return for a particular question. PACE-Mem selects complementary evidence and its quantity over these structured and flat interfaces without changing memory construction.

### S7 · II-B Long-Video Reasoning

[原文定位](https://arxiv.org/html/2610.24378v1#S2.SS2)

Long-video reasoning requires identifying and integrating relevant evidence across time under limited input capacity [19]. M3Bench, Video-MME, and related benchmarks evaluate reasoning over video content and long-term multimodal experience [1, 20, 3]. Visual–language models provide alignment and video interaction capabilities [21, 22, 23], while MovieChat, Flash-VStream, and LongVU extend temporal coverage through memory or token compression [24, 25, 26]. Language-based approaches include concept-based video captioning [27, 28], and LLoVi reasons over descriptions of local intervals [29]. For evidence selection, Video Précis favors diverse content under a summary-length constraint, and multi-view summarization combines joint embeddings with sparse optimization [30, 31]. For question answering and localization, spatiotemporal or event graphs model relevant relations [32, 33, 34], while language hierarchies and caption-assisted retrieval identify target moments [35, 36]. R-VLM learns to retrieve a prescribed number of video chunks [37]. UniVid revises the evidence set using evaluator feedback and MMR within Pyramid Reflection to expand or prune frames [38]. A prescribed retrieval size cannot adapt to varying evidence needs, while feedback-driven revision requires evaluating intermediate selections. PACE-Mem selects complementary clips and their quantity from stored memories using a shared score trajectory, without additional foundation-model calls.

### S8 · II-C Adaptive Retrieval

[原文定位](https://arxiv.org/html/2610.24378v1#S2.SS3)

Adaptive retrieval controls evidence access in retrieval-augmented generation [39, 40, 41, 42, 43] using query characteristics, model feedback, or retrieval scores. Query and corpus features predict document counts [44], and Adaptive-RAG routes questions by complexity [9]. FLARE, Self-RAG, and CRAG use generation confidence, learned self-assessment, or evidence evaluation to guide retrieval [45, 46, 47]. Score-based control includes Adaptive- k ’s relevance-gap cutoff with a buffer and EviRerank’s threshold relative to the top-scoring block [10, 48]. A cutoff derived from the initial relevance ranking does not reflect how a candidate’s novelty changes as evidence is selected. This motivates coupling quantity control to a redundancy-aware selection sequence. MMR penalizes overlap with earlier selections [13], and DF-RAG adjusts its geometric variant’s diversity weight through model-based planning and evaluation [49]. Extending redundancy-aware selection to quantity control, MMR-based microblog retrieval uses relative score declines between consecutive results as a stopping criterion [11]. AdaGReS selects evidence with positive redundancy-aware gains under a token budget [50], whereas AdaGATE sets capacity from the largest gap in utilities incorporating redundancy and information-gap coverage [12]. Relative score declines capture local changes but do not explicitly include the length of the preceding evidence prefix. PACE-Mem incorporates this length through a prefix-dependent power transformation of declines normalized by the initial score. This adjusts the comparison of candidate stopping positions according to the amount of evidence already selected.

### S9 · III-A Overview

[原文定位](https://arxiv.org/html/2610.24378v1#S3.SS1)

PACE-Mem couples complementary evidence selection with adaptive retrieval depth through three connected stages (Fig. 2). For structured memories, query-guided pooling groups related records within each clip and aggregates query-relevant groups into a relevance score and representation. MMR uses these outputs to construct an evidence sequence, balancing query relevance against overlap with previously selected clips. Prefix-length selection uses the same MMR score trajectory to determine how many clips to return by comparing length-normalized score declines. Records from the selected prefix are supplied chronologically to the answer model. Algorithm III-E summarizes the procedure.

### S10 · III-B Problem Setup

[原文定位](https://arxiv.org/html/2610.24378v1#S3.SS2)

Memory retrieval determines which evidence to return and how much to include for a question. These decisions are coupled because the usefulness of additional evidence depends on what is already selected. Given a query q and accumulated memory \mathcal{M} , the host provides T temporal evidence units \mathcal{X}=\{x_{i}\}_{i=1}^{T} , each associated with stored records and a temporal identifier. In our video setting, an evidence unit is a clip, which can contain multiple memory records. For each unit x_{i} , we compute query relevance r_{i} and use an \ell_{2} -normalized representation z_{i} to assess overlap. Retrieval selects an ordered sequence of unit indices (i_{1},\ldots,i_{K}) , with S_{K}=\{i_{1},\ldots,i_{K}\} denoting its index set and K its returned length. The corresponding records are supplied chronologically to the answer model F , which predicts \hat{y} .

### S11 · III-C Query-Guided Pooling

[原文定位](https://arxiv.org/html/2610.24378v1#S3.SS3)

PACE-Mem obtains clip-level relevance scores and representations through query-guided pooling for structured memories or directly from flat memories. In M3-Agent, multiple episodic and semantic records, stored as memory nodes, describe one interval [1]. Pooling combines their most query-relevant groups into a clip-level score and representation, carrying information from related records forward to the subsequent selection stage. In our retrieval-based SiLVR configuration [2], each 30-s interval is represented by one document containing a visual description and automatic speech recognition (ASR) transcripts. Its stored \ell_{2} -normalized embedding supplies z_{i} , and cosine similarity to the query supplies r_{i} .

Within-clip grouping clusters similar query-relevant records. For clip i with n_{i} records, v_{ij} , s_{ij} , and c_{ij} denote record j ’s normalized embedding, query score, and memory type. The score s_{ij} follows the host’s node retrieval: the maximum cosine similarity over query variants and the record’s stored embeddings. We cluster up to H highest-scoring records in descending score order. Each joins the most similar existing cluster if its cosine similarity to the centroid exceeds \tau , or starts a new cluster otherwise. For cluster index set G_{i\ell} , we use weights w_{ij}=\max(s_{ij},\eta) with a positive floor \eta>0 to form the centroid

\mu_{i\ell}=\operatorname{norm}\!\left(\sum_{j\in G_{i\ell}}w_{ij}v_{ij}\right),

(1)

where \operatorname{norm} denotes \ell_{2} normalization. The centroid is updated after each record joins the cluster.

Query-guided aggregation combines the leading clusters into a clip-level relevance score and representation. We rank the m_{i} clusters by their strongest query scores u_{i\ell}=\max_{j\in G_{i\ell}}s_{ij} and pool the leading L_{i}=\min(L,m_{i}) clusters:

\displaystyle r_{i}

\displaystyle=

\displaystyle\sum_{\ell=1}^{L_{i}}\alpha_{\ell}u_{i\ell}+\beta_{\rm type}b_{i}^{\rm type}+\beta_{\rm cov}\min(m_{i}-1,C),

\displaystyle z_{i}

\displaystyle=

\displaystyle\operatorname{norm}\!\left(\sum_{\ell=1}^{L_{i}}\alpha_{\ell}\max(u_{i\ell},\eta)\mu_{i\ell}\right).

(2)

Here L caps the pooled clusters, and decreasing rank weights \alpha_{\ell} reduce weaker matches’ contributions. The indicator b_{i}^{\rm type}\in\{0,1\} is one when records in the leading \min(P,m_{i}) clusters contain both episodic and semantic types. Thus, P controls the type check, while C caps the additional clusters rewarded. The coefficients \beta_{\rm type} and \beta_{\rm cov} weight these bonuses. With cluster membership fixed, lower-scoring records cannot increase the maximum score, but their embeddings contribute to the centroid used for overlap assessment.

Candidate admission retains the top-scoring clips and normalizes their relevance for complementary selection. We recompute pooling from stored embeddings, retaining node order for score ties and the earliest cluster for similarity ties. We keep at most N clips, with candidate index set \mathcal{C}_{q}=\operatorname{TopN}_{i\in\{1,\ldots,T\}}r_{i} . An empty pool returns no evidence. Otherwise, we rescale relevance as

\bar{r}_{i}=\frac{r_{i}-r_{\min}}{\max(r_{\max}-r_{\min},10^{-12})},

(3)

where r_{\min} and r_{\max} are the pool’s minimum and maximum scores. This preserves ranking and places relevance in [0,1] for combination with cosine similarity in [-1,1] .

### S12 · III-D Complementary Evidence Sequence

[原文定位](https://arxiv.org/html/2610.24378v1#S3.SS4)

Complementary sequence construction produces an evidence ordering and a score trajectory for subsequent depth selection. Selection balances query relevance against overlap with earlier selections. Starting from S_{0}=\varnothing , step t selects the index i_{t}=\arg\max_{i\in\mathcal{C}_{q}\setminus S_{t-1}}g_{t}(i) using

g_{t}(i)=\begin{cases}\bar{r}_{i},&t=1,\\[4.0pt]

\displaystyle\lambda\bar{r}_{i}-(1-\lambda)\max_{j\in S_{t-1}}\cos(z_{i},z_{j}),&t>1.\end{cases}

(4)

The first clip is chosen by relevance alone. Subsequent steps use classical MMR [13], where \lambda\in[0,1] balances relevance against maximum similarity to an earlier selection. We update S_{t}=S_{t-1}\cup\{i_{t}\} and retain the selected score g_{t}=g_{t}(i_{t}) . Each g_{t} is thus conditioned on the preceding selections.

The maximum-similarity penalty accounts for overlap with any previously selected clip. Averaging similarities over the selected set could dilute a strong match to one clip when the other selected clips are unrelated, making repeated content less visible in the resulting penalty. Within-clip grouping summarizes related records within each interval, while this cross-clip penalty discourages selecting similar evidence from different intervals.

From the second selection onward, the scores are non-increasing. Relevance scores, representations, and \lambda remain fixed during sequence construction. As S_{t-1} expands to S_{t} , each remaining candidate’s maximum similarity can only increase or stay unchanged. Since 1-\lambda\geq 0 , its score therefore satisfies g_{t+1}(i)\leq g_{t}(i) for t\geq 2 . The next selected candidate was also available at step t , giving g_{t+1}=g_{t+1}(i_{t+1})\leq g_{t}(i_{t+1})\leq g_{t} . The first transition follows separately when min-max scaling gives g_{1}=1 . With \bar{r}_{i}\leq 1 and \cos(z_{i},z_{j})\geq-1 , we have g_{2}\leq\lambda+(1-\lambda)=1=g_{1} .

### S13 · III-E Prefix-Length Selection

[原文定位](https://arxiv.org/html/2610.24378v1#S3.SS5)

Prefix-length selection uses a length-normalized score decline to choose a boundary on the complementary sequence. Adaptive- k compares gaps between independently ranked relevance scores and adds a fixed buffer [10]. Evaluating boundaries on the MMR trajectory instead couples depth selection to evidence composition: an earlier near-duplicate can change a candidate’s score, position, and adjacent declines. For a positive, non-increasing trajectory, the adjacent-score ratio p_{k}=g_{k+1}/g_{k} measures how much retrieval value the next clip retains relative to the current selection. A ratio near one supports continuation because the next clip remains similarly valuable under the relevance–overlap criterion, whereas a small ratio indicates a sharp decline and supports truncation. This relative measure is invariant to a common positive rescaling of the score trajectory and lies in (0,1] , motivating its use as a local continuation probability. Stopping after clip k requires k-1 continuations followed by a stop, yielding the probability \Pr(K=k) and its length-normalized score a_{k} :

\displaystyle\Pr(K=k)

\displaystyle=

\displaystyle\left(\prod_{i=1}^{k-1}p_{i}\right)(1-p_{k})=\frac{g_{k}-g_{k+1}}{g_{1}},

\displaystyle a_{k}

\displaystyle=

\displaystyle\Pr(K=k)^{1/k}=\left(\frac{g_{k}-g_{k+1}}{g_{1}}\right)^{1/k}.

(5)

Algorithm 1 PACE-Mem evidence selection

0:

Query q , memory \mathcal{M} , N , K_{\min} , K_{\max} , \lambda

0:

Selected memory records in chronological order

1:

Form clip candidates \mathcal{X} (Section III-C)

2:

\mathcal{C}_{q}\leftarrow\operatorname{TopN}_{i\in\{1,\ldots,T\}}r_{i}

3:

if \mathcal{C}_{q}=\varnothing then return \varnothing

4:

Rescale relevance as in Section III-C

5:

K_{\rm ret}\leftarrow\min(K_{\max},|\mathcal{C}_{q}|)

6:

K_{\rm obs}\leftarrow\min(K_{\rm ret},|\mathcal{C}_{q}|-1) S_{0}\leftarrow\varnothing

7:

for t=1,\ldots,K_{\rm obs}+1 do

8:

i_{t}\leftarrow\arg\max_{i\in\mathcal{C}_{q}\setminus S_{t-1}}g_{t}(i) using (4)

9:

g_{t}\leftarrow g_{t}(i_{t}) S_{t}\leftarrow S_{t-1}\cup\{i_{t}\}

10:

end for

11:

\mathcal{K}_{+}\leftarrow\{k\in\{1,\ldots,K_{\rm obs}\}:g_{k}>g_{k+1}\}

12:

\widetilde{K}\leftarrow K_{\rm ret}

13:

if g_{1}>0 and \mathcal{K}_{+}\neq\varnothing then

14:

\widetilde{K}\leftarrow\arg\max_{k\in\mathcal{K}_{+}}[(g_{k}-g_{k+1})/g_{1}]^{1/k}

15:

end if

16:

K^{*}\leftarrow\min(K_{\rm ret},\max(K_{\min},\widetilde{K}))

17:

return First K^{*} MMR-selected clips in temporal order

Length normalization accounts for the different numbers of factors underlying candidate stopping positions. A prefix of length k involves k-1 continuation factors and one stopping factor. Multiplying additional continuation factors in (0,1] reduces or preserves their cumulative product, which can disadvantage longer prefixes when stopping factors are comparable. The full boundary probability also depends on the stopping factor, so its ranking reflects both effects. Taking the k th root converts the product of k factors into their geometric mean: \log a_{k}=k^{-1}[\sum_{i=1}^{k-1}\log p_{i}+\log(1-p_{k})] for positive boundary probabilities. This compares the average log score per decision across candidate lengths, a motivation related to length normalization in sequence generation [51]. Without the root, maximizing \Pr(K=k) simply maximizes g_{k}-g_{k+1} because g_{1}>0 is shared across boundaries; on a relevance-ranked trajectory, this recovers Adaptive- k ’s largest-gap criterion before its buffer is added. For an equal normalized decline in (0,1) , it favors a longer prefix: a decline of 0.16 gives a_{2}=0.40 and a_{4}\approx 0.63 (Fig. 2). More generally, writing \delta_{k}=(g_{k}-g_{k+1})/g_{1} for an eligible boundary, comparison of two positive normalized declines gives

a_{\ell}>a_{k}\quad\Longleftrightarrow\quad\frac{\log\delta_{\ell}}{\ell}>\frac{\log\delta_{k}}{k}\quad\Longleftrightarrow\quad\delta_{\ell}>\delta_{k}^{\ell/k}.

(6)

For \ell>k and 0<\delta_{k}<1 , the threshold is smaller than \delta_{k} , allowing a later boundary to win with a smaller decline. Unlike a fixed buffer, this preference depends on both the decline and the relative prefix lengths.

Final selection applies the boundary score within the host’s depth bounds and available candidates. The decline-based score remains well-defined whenever g_{1}>0 and g_{k}>g_{k+1} , including when later scores are nonpositive. We therefore compute it directly from the normalized decline, extending the selection rule beyond the positive trajectories used in the probability derivation. Each observable boundary requires a successor, so the host’s bounds K_{\min} and K_{\max} give

\displaystyle K_{\rm ret}

\displaystyle=

\displaystyle\min(K_{\max},|\mathcal{C}_{q}|),

\displaystyle K_{\rm obs}

\displaystyle=

\displaystyle\min(K_{\rm ret},|\mathcal{C}_{q}|-1).

(7)

We compare boundaries from the first position onward, defining \mathcal{K}_{+}=\{k\in\{1,\ldots,K_{\rm obs}\}:g_{k}>g_{k+1}\} . If g_{1}>0 and \mathcal{K}_{+}\neq\varnothing , we select \widetilde{K}=\arg\max_{k\in\mathcal{K}_{+}}a_{k} ; otherwise, \widetilde{K}=K_{\rm ret} . This fallback handles equal relevance scores, which yield g_{1}=0 under min-max scaling, and trajectories without a strictly decreasing boundary. The lower bound preserves the host’s minimum context size, while the upper bound limits the returned evidence to its budget and available candidates. The final length is

K^{*}=\min\!\left(K_{\rm ret},\max(K_{\min},\widetilde{K})\right).

(8)

If fewer than K_{\min} candidates exist, all are returned. The bounded trajectory is constructed before prefix selection, including a successor when needed to evaluate K_{\max} . Although evaluating a boundary requires inspecting the following clip, that successor supplies only its comparison score and is excluded from the returned prefix at that boundary. The answer is \hat{y}=F(q,\operatorname{order}_{\rm time}(S_{K^{*}})) , where temporal sorting changes only presentation order, not the selected members or boundary scores.

### S14 · IV-A Experimental Setup

[原文定位](https://arxiv.org/html/2610.24378v1#S4.SS1)

TABLE I: Question-answering accuracy and mean retrieval depth in two agent frameworks. Clips reports the mean evidence count per nonempty ordinary retrieval call. Results are compared within each host block, with SiLVR Web evaluated on a fixed subset of 3,171 questions

M3Bench Robot

M3Bench Web

VideoMME-Long

Method

Acc. (%)

Clips

Acc. (%)

Clips

Acc. (%)

Clips

Avg. Acc.

M3-Agent Answer model: M3-Agent-Control (Qwen3-32B)

Original

30.7

1.7

48.9

1.8

53.0

1.8

44.2

Fixed-4

38.4

3.9

56.4

4.0

56.9

4.0

50.6

Fixed-5

38.9 \uparrow 0.5

4.8

56.7 \uparrow 0.3

5.0

57.6 \uparrow 0.7

5.0

51.1 \uparrow 0.5

Adaptive- k

38.8 \uparrow 0.4

4.0

55.3 \downarrow 1.1

4.1

57.9 \uparrow 1.0

4.1

50.7 \uparrow 0.1

Adaptive-RAG

38.3 \downarrow 0.1

4.0

55.1 \downarrow 1.3

4.2

56.8 \downarrow 0.1

4.1

50.1 \downarrow 0.5

PACE-Mem (ours)

40.3 \uparrow 1.9

3.9

57.6 \uparrow 1.2

4.1

58.7 \uparrow 1.8

4.3

52.2 \uparrow 1.6

SiLVR Answer model: Qwen3-VL-8B-Instruct

Fixed-7

40.8

7.0

55.9

7.0

56.9

7.0

51.2

Fixed-8

41.3 \uparrow 0.5

8.0

57.6 \uparrow 1.7

8.0

58.0 \uparrow 1.1

8.0

52.3 \uparrow 1.1

Adaptive- k

41.4 \uparrow 0.6

6.8

56.1 \uparrow 0.2

6.8

56.2 \downarrow 0.7

6.9

51.2 \rightarrow 0.0

Adaptive-RAG

41.0 \uparrow 0.2

7.0

56.3 \uparrow 0.4

7.2

57.2 \uparrow 0.3

7.1

51.5 \uparrow 0.3

PACE-Mem (ours)

42.4 \uparrow 1.6

7.1

57.2 \uparrow 1.3

7.0

59.0 \uparrow 2.1

7.2

52.9 \uparrow 1.7

Accuracy changes (percentage points) are relative to Fixed-4 for M3-Agent and Fixed-7 for SiLVR ( \rightarrow : unchanged). Bold marks the best accuracy per framework.

Datasets. We evaluate PACE-Mem on M3Bench Robot, M3Bench Web [1], and the long-video subset of Video-MME, referred to as VideoMME-Long [20]. Robot comprises 1,276 open-ended questions from 100 embodied indoor videos, while Web comprises 3,214 questions from 920 YouTube videos. VideoMME-Long contains 900 multiple-choice questions from 300 videos. M3-Agent uses the released questions and memories, whereas SiLVR memories are reconstructed from the source videos. Since 14 Web videos were unavailable, SiLVR is evaluated on a fixed subset of 906 videos and 3,171 questions. Within each host configuration, all methods use the same questions.

Baselines. We compare PACE-Mem with fixed-depth retrieval and two adaptive context controllers within each host framework, alongside Original M3-Agent. M3-Agent retrieves during ordinary memory searches under its existing control policy, whereas the SiLVR configuration retrieves once from flat caption and ASR memory. Original M3-Agent retains its released relevance threshold and chain-of-retrieval behavior. The other M3-Agent variants remove this threshold and backfill candidates to share a common candidate-admission policy. Fixed- k returns the highest-ranked clips by dense relevance. Fixed-4 in M3-Agent and Fixed-7 in SiLVR provide comparisons at similar mean retrieval depths, while Fixed-5 and Fixed-8 provide additional comparisons with larger returned contexts. Adaptive- k selects a relevance-gap boundary and appends a buffer [10]. Adaptive-RAG uses its released T5-large complexity classifier without retraining [9]; we map its three retrieval-strategy classes to context depths while retaining each host’s reasoning loop. The buffers and class mappings approximate PACE-Mem’s mean returned depth within each host and remain fixed across benchmarks.

Metrics. We evaluate answer quality using accuracy and returned evidence quantity using Clips. Accuracy is determined by exact option matching on VideoMME-Long and GPT-4o correctness judgments on M3Bench [52]. All methods use the same judging prompt, containing the question, reference answer, and generated answer; method identities and retrieval budgets are omitted. Avg. Acc. is the unweighted mean accuracy across the three benchmarks, rounded to one decimal place. For the overall comparison, we select the single baseline with the highest mean accuracy across both frameworks and all three benchmarks among those at comparable mean retrieval depths. Overall gains are averaged across these six evaluations before rounding. Clips is the mean number of evidence clips returned per nonempty ordinary retrieval call, excluding M3-Agent’s entity lookups and other searches. It measures evidence quantity at the retrieval-call level, where record lengths and the number of calls per question can vary. The realized depth can fall below the requested depth when candidates are exhausted.

Implementation details. We retain each host’s model configuration and use fixed retrieval parameters across benchmarks. M3-Agent uses the released M3-Agent-Control (DAPO-trained Qwen3-32B) with its official decoding settings and text-embedding-3-large for query encoding [1]. To construct SiLVR memories, we divide source videos into nonoverlapping 30-s intervals. Qwen3-VL-8B-Instruct [53] generates descriptions from each interval and its timestamped transcript, and Qwen3-Embedding-4B [54] encodes the caption and ASR records. SiLVR uses Qwen3-VL-8B-Instruct with the official task-specific answer prompts [2] and greedy decoding. Within each host, methods share the evidence store, clip boundaries, query representations, dense search, answer model, prompts, and decoding settings. The answer model receives the question together with the selected records ordered chronologically. Both hosts use N=200 , \lambda=0.85 , and K_{\min}=2 . We set K_{\max}=5 for M3-Agent, which can request further evidence in subsequent calls, and K_{\max}=8 for SiLVR’s single returned context. Query-guided pooling in M3-Agent uses H=8 , L=4 , P=3 , \tau=0.85 , \eta=10^{-3} , \boldsymbol{\alpha}=(1,0.35,0.15,0.05) , \beta_{\rm type}=0.05 , \beta_{\rm cov}=0.03 , and C=3 . Original M3-Agent uses its released relevance threshold of 0.5. Adaptive- k appends two clips in M3-Agent and five in SiLVR. Adaptive-RAG’s classes for no retrieval, single retrieval, and iterative retrieval map to depths 2/4/5 in M3-Agent and 2/7/8 in SiLVR. Its classifier receives only the question, whereas multiple-choice retrieval queries include all answer options.

TABLE II: Component ablations in SiLVR on VideoMME-Long. Checks indicate enabled components. Removing MMR uses relevance order, and removing depth selection fixes K=7 . Clips is the mean returned depth

Variant

MMR

Depth selection

Acc. (%)

Clips

PACE-Mem

\checkmark

\checkmark

59.0

7.2

w/o MMR

–

\checkmark

58.1

7.4

w/o depth selection

\checkmark

–

57.6

7.0

w/o both

–

–

56.9

7.0

TABLE III: Complementary evidence selection ablation in SiLVR at fixed depth K=7 . Both variants disable depth selection, and w/o both also removes MMR. Entries are accuracies (%)

Variant

Robot

Web

VideoMME-Long

Avg. Acc.

w/o depth selection

41.1

56.7

57.6

51.8

w/o both

40.8

55.9

56.9

51.2

TABLE IV: Query-guided pooling ablation in M3-Agent. The w/o pooling variant uses each clip’s strongest query-matched node for relevance and representation. MMR and depth selection are retained

Benchmark

PACE-Mem

w/o pooling

Acc. (%)

Clips

Acc. (%)

Clips

M3Bench Robot

40.3

3.9

38.7

3.9

M3Bench Web

57.6

4.1

56.7

4.1

VideoMME-Long

58.7

4.3

57.6

4.3

### S15 · IV-B Main Results

[原文定位](https://arxiv.org/html/2610.24378v1#S4.SS2)

PACE-Mem achieves the best average accuracy. It leads the evaluated methods in both host configurations (Table I). These two configurations expose different memory interfaces: M3-Agent uses structured memories containing multiple records per clip, whereas SiLVR retrieves from a flat store of interval-level documents. Relative to Adaptive- k , the strongest baseline at comparable mean retrieval depths, PACE-Mem improves accuracy in all six evaluations, with an average increase of 1.6%. Compared with Original M3-Agent, average accuracy rises from 44.2% to 52.2%.

Gains over fixed-depth retrieval span all three benchmarks. At approximately four clips per call in M3-Agent, PACE-Mem improves over Fixed-4 by 1.9, 1.2, and 1.8 percentage points on Robot, Web, and VideoMME-Long, respectively. At approximately seven clips per call in SiLVR, the corresponding gains over Fixed-7 are 1.6, 1.3, and 2.1 percentage points. These consistent gains at similar mean depths indicate that evidence selection matters beyond the number of returned clips, across both multi-round and single-retrieval settings.

Larger fixed contexts do not close the average accuracy gap. PACE-Mem achieves average accuracies of 52.2% and 52.9% with approximately 4.1 and 7.1 clips, compared with 51.1% at 4.9 clips for Fixed-5 and 52.3% at eight clips for Fixed-8. Increasing fixed depth improves baseline accuracy, but uniformly adding more relevance-ranked clips remains less effective on average than adapting evidence composition and depth to the question. Fixed-8 scores higher on Web (57.6% versus 57.2%), while PACE-Mem leads on Robot and VideoMME-Long.

### S16 · IV-C Ablation Studies

[原文定位](https://arxiv.org/html/2610.24378v1#S4.SS3)

Complementary ordering and depth selection both improve accuracy. We remove each selection component in SiLVR on VideoMME-Long (Table II). Removing MMR applies the same depth rule to relevance order, while removing depth selection fixes the returned length at K=7 . Accuracy decreases from 59.0% for the full method to 58.1% without MMR and 57.6% without depth selection, and removing both yields 56.9%. Depth selection improves accuracy by 1.2 percentage points under relevance ordering and 1.4 under MMR, showing that it benefits both ordering rules. Removing MMR increases mean returned depth from 7.2 to 7.4 even as accuracy falls, motivating a separate comparison of the ordering rules at a common depth.

Complementary ordering remains beneficial at fixed depth. Table III holds K=7 and disables depth selection across all three SiLVR benchmarks. Retaining MMR raises average accuracy from 51.2% to 51.8%, with gains of 0.3 percentage points on Robot, 0.8 on Web, and 0.7 on VideoMME-Long. With the clip count held fixed, these results show that changing evidence composition improves accuracy across the three benchmarks.

Query-guided pooling outperforms the strongest-node alternative. We replace pooled relevance and representations in M3-Agent with those of each clip’s strongest query-matched node, retaining MMR and depth selection (Table IV). Accuracy falls on all three benchmarks, with the average decreasing from 52.2% to 51.0% at the same reported mean depths. This result supports aggregating information beyond the strongest query match when constructing clip-level relevance scores and representations.

Fig. 3: Evidence changes and answer outcomes in SiLVR relative to Fixed-7. (a) Mean clip counts in schematic sets. (b) Set-change frequencies; rows follow (a). (c) Rates pooled across benchmarks by change pattern. Correction and regression condition on initially wrong and initially correct answers, respectively. \Delta Acc. is corrections minus regressions divided by all questions in the group, in percentage points. Set comparisons disregard retrieval order.

(a)

(b)

Fig. 4: Retrieval analysis in SiLVR. (a) Sensitivity to \lambda on VideoMME-Long. Teal circles show accuracy (left axis), and copper squares show mean clip count (right axis). The dashed marker indicates \lambda=0.85 . (b) Returned-depth distributions by benchmark and method. Adaptive- k includes the five-clip buffer.

### S17 · IV-D Retrieval Analysis

[原文定位](https://arxiv.org/html/2610.24378v1#S4.SS4)

Fig. 5: VideoMME-Long cases with M3-Agent under identical single search requests. Top left: Clip 58 recovers both parents’ results at the same five-clip depth. Top right: retaining the explicit budget fact allows a correct answer with three clips instead of five. Bottom: omitting Clip 39 removes the target-final result, and PACE-Mem predicts the winner of another race. Frames and brief descriptions illustrate text-memory records. Rows show returned clip IDs and shortened predictions, with supporting evidence in green and replaced or omitted clips in peach.

Evidence changes reveal the value of jointly adding and removing clips. Fig. 4 compares Fixed-7 and PACE-Mem in SiLVR’s single-retrieval setting. Across Robot, Web, and VideoMME-Long, the methods share an average of 6.46–6.62 clips, while PACE-Mem adds 0.51–0.56 and removes 0.38–0.54. Thus, similar returned depths can contain different evidence: additions minus removals gives the net depth change, whereas their sum measures membership turnover. Add-only returns retain all Fixed-7 clips, remove-only returns are strict subsets, and mixed changes replace members through both operations. Add-only changes are most frequent, and identical sets account for approximately one quarter of questions (Fig. 4(b)). To relate these patterns to answer quality, Fig. 4(c) pools questions across benchmarks within each group. Correction and regression rates use initially wrong and initially correct Fixed-7 answers as their respective denominators; net accuracy gain divides corrections minus regressions by all questions in the group. Mixed changes have the largest within-group net gain, at 5.31 percentage points, compared with 1.91 for add-only and 1.55 for remove-only changes. They also have the highest correction rate (14.88%) and lowest regression rate (4.0%), although they occur in only 4.2–5.3% of questions per benchmark. Removal-only changes correct a slightly larger fraction of errors than add-only changes, but also lose more initially correct answers, yielding a smaller net gain. One possible explanation for the mixed group’s advantage is that replacement introduces missing cues while excluding repeated or competing event information. Adding alone retains potential distractions, whereas removing alone cannot supply a missing fact. This association makes evidence replacement a useful focus alongside context expansion and pruning. Across all 5,347 paired questions, PACE-Mem corrects 180 errors and introduces 100 regressions, yielding 80 additional correct answers; 2,707 questions are correct under both methods and 2,360 are incorrect under both. These pooled counts summarize question-level outcomes, while Table I reports averages with equal benchmark weights.

Performance is stable across the tested relevance weights. We vary the MMR relevance weight \lambda from 0.70 to 0.91 on SiLVR VideoMME-Long while keeping the other retrieval settings fixed. Larger values emphasize query relevance, while smaller values give more weight to avoiding overlap with selected clips. In Fig. 4(a), accuracy varies nonmonotonically between 58.4% and 59.0%, and mean depth ranges from 7.17 to 7.25. The default \lambda=0.85 matches the highest accuracy at \lambda=0.79 . The narrow accuracy and depth ranges indicate that the observed performance is maintained across several relevance–overlap balances within this interval, rather than depending on a single sharply tuned weight.

PACE-Mem varies retrieval depth across questions. Similar mean depths can conceal different evidence allocations, as shown in Fig. 4(b). PACE-Mem returns two to eight clips, with fewer than eight returned for 52.2% of Robot questions, 53.1% of Web questions, and 49.4% of VideoMME-Long questions. Eight is the most frequent depth and equals the configured cap K_{\max} . Prefixes of at most five clips account for 10.6%, 11.6%, and 7.3% of questions, respectively, so shorter contexts serve a minority while most questions receive six to eight clips. Adaptive- k mainly returns six to eight clips after its five-clip buffer, with six accounting for 47.0%–49.6% of questions. Adaptive-RAG returns seven clips for 804 of the 900 VideoMME-Long questions. Compared with these more concentrated allocations, PACE-Mem uses a broader range of depths while preserving longer contexts for most questions. Together with its higher average accuracy at similar mean depths (Table I), this distribution supports adapting the returned prefix to the question-specific evidence trajectory rather than applying a nearly uniform context length.

### S18 · IV-E Case Studies

[原文定位](https://arxiv.org/html/2610.24378v1#S4.SS5)

Fig. 5 compares Fixed-5 and PACE-Mem on three VideoMME-Long questions under M3-Agent, illustrating recovered evidence, a shorter context, and event confusion. For each question, both methods issue the same single search request, and shared clips contain identical memory text. Clip IDs distinguish retained, omitted, and newly selected evidence.

Replacing one clip recovers a missing result without increasing retrieval depth. Question 890-2 asks whether the parents shown before the marathon participated and what results they achieved. Both methods return five clips and share four members. PACE-Mem replaces Clip 15, which describes support from the coach, companions, and parents without their race results, with Clip 58. The latter explicitly states that the father completed the full marathon and the mother reached 38 km. Fixed-5 predicts that the results were not mentioned, whereas PACE-Mem answers correctly. The replacement supplies the outcome asked for in the question, moving beyond related background about the parents’ presence and support.

Preserving an explicit answer fact allows a shorter context to retain the correct response. Question 867-3 asks for the initial budget per person. Fixed-5 returns Clips 1, 2, 56, 91, and 11, while PACE-Mem returns the subset 1, 2, and 91. Both methods answer correctly because the retained context includes Clip 1’s explicit £69 budget. The omitted clips describe a later challenge (Clip 56) and an updated group budget (Clip 11), which also repeats the initial amount. Clip 11 therefore provides an additional mention of the answer, while Clip 1 alone already states the requested amount explicitly. The question’s temporal qualifier distinguishes the requested initial amount from subsequent budget updates. The selected subset retains that direct support with three clips instead of five.

Similar content does not necessarily provide redundant evidence. Question 780-2 asks who wins the women’s A final. Both methods return five clips and share four members, including Clip 30, which names Caitlin Pelkey as the winner of a different race. Fixed-5 also retains Clip 39, which explicitly identifies Hee Won Son as the winner of the target final, and answers correctly. PACE-Mem replaces Clip 39 with Clip 66, which introduces the men’s 1000 m A final. It therefore loses the explicit result for the target race while retaining the competing winner from Clip 30, and incorrectly answers Caitlin Pelkey. Although these memories share race terminology and similar settings, they describe different events and their results are not interchangeable. This case illustrates why evidence selection must preserve facts that distinguish the target event from similar events, rather than treating topical similarity alone as evidence redundancy.

### S19 · V Conclusion

[原文定位](https://arxiv.org/html/2610.24378v1#S5)

We presented PACE-Mem, a training-free, plug-in retrieval method that jointly determines which memories to return and how much evidence to provide. A shared score trajectory connects complementary evidence selection with query-dependent retrieval depth. Across three benchmarks and two agent frameworks, PACE-Mem improves answer accuracy by an average of 1.6% over Adaptive- k , the strongest baseline at comparable mean retrieval depths, without additional foundation-model calls for evidence selection. Results across structured and flat memories, together with fixed-depth ablations, support the importance of evidence composition alongside context length. Similar memories can nevertheless contain distinct event-specific facts required for an answer. Future work will explore preserving these distinctions during redundancy assessment and extending prefix selection to account for evidence accumulated across retrieval rounds.

### S20 · References

[原文定位](https://arxiv.org/html/2610.24378v1#bib)

[1]

L. Long, Y. He, W. Ye, Y. Pan, Y. Lin, H. Li, J. Zhao, and W. Li (2026)

Seeing, listening, remembering, and reasoning: a multimodal agent with long-term memory.

In Proc. Int. Conf. Learn. Represent. (ICLR),

Cited by: §I,

§II-A,

§II-B,

§III-C,

§IV-A,

§IV-A.

[2]

C. Zhang, Y. Lin, Z. Wang, M. Bansal, and G. Bertasius (2026)

SiLVR: a simple language-based video reasoning framework.

Trans. Mach. Learn. Res..

Cited by: §I,

§II-A,

§III-C,

§IV-A.

[3]

S. Ren, Y. Liu, X. Liu, C. Wu, E. Zhou, and J. Shen (2026)

ICM-Bench: person-level identity reasoning in multimodal agents with long-term memory.

Note: arXiv:2609.04438

External Links: Link

Cited by: §I,

§II-B.

[4]

J. S. Park, J. C. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein (2023)

Generative agents: interactive simulacra of human behavior.

In Proc. ACM Symp. User Interface Softw. Technol. (UIST),

pp. 1–22.

External Links: Document

Cited by: §I,

§II-A.

[5]

W. Zhong, L. Guo, Q. Gao, H. Ye, and Y. Wang (2024)

MemoryBank: enhancing large language models with long-term memory.

In Proc. AAAI Conf. Artif. Intell.,

Vol. 38, pp. 19724–19731.

External Links: Document

Cited by: §I,

§II-A.

[6]

Z. Hu, Q. Zhu, R. Zhao, D. Liang, H. Yan, Y. He, and L. Gui (2026)

Beyond RAG for agent memory: retrieval by decoupling and aggregation.

Note: arXiv:2602.02007v4

Cited by: §I,

§I,

§II-A.

[7]

N. F. Liu, K. Lin, J. Hewitt, A. Paranjape, M. Bevilacqua, F. Petroni, and P. Liang (2024)

Lost in the middle: how language models use long contexts.

Trans. Assoc. Comput. Linguistics 12, pp. 157–173.

External Links: Document

Cited by: §I.

[8]

W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang (2025)

A-Mem: agentic memory for LLM agents.

In Adv. Neural Inf. Process. Syst.,

Vol. 38, pp. 17577–17604.

External Links: Document,

Link

Cited by: §I,

§II-A.

[9]

S. Jeong, J. Baek, S. Cho, S. J. Hwang, and J. C. Park (2024)

Adaptive-RAG: learning to adapt retrieval-augmented large language models through question complexity.

In Proc. Conf. North Amer. Chapter Assoc. Comput. Linguistics (NAACL),

pp. 7036–7050.

External Links: Document

Cited by: §I,

§II-C,

§IV-A.

[10]

C. Taguchi, S. Maekawa, and N. Bhutani (2025)

Efficient context selection for long-context QA: no tuning, no iteration, just adaptive- k .

In Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP),

pp. 20105–20130.

External Links: Document,

Link

Cited by: §I,

§II-C,

§III-E,

§IV-A.

[11]

K. Lu, D. Roa, and H. Fang (2014)

Concept based tie-breaking and maximal marginal relevance retrieval in microblog retrieval.

In Proc. Text REtrieval Conf. (TREC),

External Links: Link

Cited by: §I,

§II-C.

[12]

Y. Guo, Y. Wang, and Y. Wang (2026)

AdaGATE: adaptive gap-aware token-efficient evidence assembly for multi-hop retrieval-augmented generation.

Note: arXiv:2605.05245v1

External Links: Link

Cited by: §I,

§II-C.

[13]

J. G. Carbonell and J. Goldstein (1998)

The use of MMR, diversity-based reranking for reordering documents and producing summaries.

In Proc. ACM SIGIR Conf. Res. Develop. Inf. Retr.,

pp. 335–336.

External Links: Document

Cited by: §I,

§II-C,

§III-D.

[14]

B. J. Gutiérrez, Y. Shu, Y. Gu, M. Yasunaga, and Y. Su (2024)

HippoRAG: neurobiologically inspired long-term memory for large language models.

In Adv. Neural Inf. Process. Syst.,

Vol. 37, pp. 59532–59569.

External Links: Document

Cited by: §II-A.

[15]

N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao (2023)

Reflexion: language agents with verbal reinforcement learning.

In Adv. Neural Inf. Process. Syst.,

Vol. 36, pp. 8634–8652.

External Links: Document

Cited by: §II-A.

[16]

C. Packer, S. Wooders, K. Lin, V. Fang, S. G. Patil, I. Stoica, and J. E. Gonzalez (2023)

MemGPT: towards LLMs as operating systems.

Note: arXiv:2310.08560

Cited by: §II-A.

[17]

J. Kang, M. Ji, Z. Zhao, and T. Bai (2025)

Memory OS of AI agent.

In Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP),

pp. 25961–25970.

External Links: Document,

Link

Cited by: §II-A.

[18]

P. Chhikara, D. Khant, S. Aryan, T. Singh, and D. Yadav (2025)

Mem0: building production-ready AI agents with scalable long-term memory.

In Proc. Eur. Conf. Artif. Intell. (ECAI),

pp. 2993–3000.

External Links: Document

Cited by: §II-A.

[19]

T. Qian, R. Cui, J. Chen, P. Peng, X. Guo, and Y. Jiang (2024)

Locate before answering: answer guided question localization for video question answering.

IEEE Trans. Multimedia 26, pp. 4554–4563.

External Links: Document

Cited by: §II-B.

[20]

C. Fu, Y. Dai, Y. Luo, L. Li, S. Ren, R. Zhang, Z. Wang, C. Zhou, Y. Shen, M. Zhang, P. Chen, Y. Li, S. Lin, S. Zhao, K. Li, T. Xu, X. Zheng, E. Chen, C. Shan, R. He, and X. Sun (2025)

Video-MME: the first-ever comprehensive evaluation benchmark of multi-modal LLMs in video analysis.

In Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR),

pp. 24108–24118.

External Links: Document

Cited by: §II-B,

§IV-A.

[21]

A. Radford, J. W. Kim, C. Hallacy, A. Ramesh, G. Goh, S. Agarwal, G. Sastry, A. Askell, P. Mishkin, J. Clark, G. Krueger, and I. Sutskever (2021)

Learning transferable visual models from natural language supervision.

In Proc. ICML,

pp. 8748–8763.

Cited by: §II-B.

[22]

J. Li, D. Li, S. Savarese, and S. Hoi (2023)

BLIP-2: bootstrapping language-image pre-training with frozen image encoders and large language models.

In Proc. ICML,

pp. 19730–19742.

Cited by: §II-B.

[23]

H. Zhang, X. Li, and L. Bing (2023)

Video-LLaMA: an instruction-tuned audio-visual language model for video understanding.

In Proc. EMNLP Syst. Demonstr.,

pp. 543–553.

External Links: Document

Cited by: §II-B.

[24]

E. Song, W. Chai, G. Wang, Y. Zhang, H. Zhou, F. Wu, H. Chi, X. Guo, T. Ye, Y. Zhang, Y. Lu, J. Hwang, and G. Wang (2024)

MovieChat: from dense token to sparse memory for long video understanding.

In Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR),

pp. 18221–18232.

Cited by: §II-B.

[25]

H. Zhang, Y. Wang, Y. Tang, Y. Liu, J. Feng, and X. Jin (2025)

Flash-VStream: efficient real-time understanding for long video streams.

In Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV),

pp. 21059–21069.

External Links: Document

Cited by: §II-B.

[26]

X. Shen, Y. Xiong, C. Zhao, L. Wu, J. Chen, C. Zhu, Z. Liu, F. Xiao, B. Varadarajan, F. Bordes, Z. Liu, H. Xu, H. J. Kim, B. Soran, R. Krishnamoorthi, M. Elhoseiny, and V. Chandra (2025)

LongVU: spatiotemporal adaptive compression for long video-language understanding.

In Proc. ICML,

pp. 54582–54599.

Cited by: §II-B.

[27]

H. Wang, G. Lin, S. C. H. Hoi, and C. Miao (2022)

Cross-modal graph with meta concepts for video captioning.

IEEE Trans. Image Process. 31, pp. 5150–5162.

External Links: Document

Cited by: §II-B.

[28]

B. Yang, M. Cao, and Y. Zou (2023)

Concept-aware video captioning: describing videos with effective prior information.

IEEE Trans. Image Process. 32, pp. 5366–5378.

External Links: Document

Cited by: §II-B.

[29]

C. Zhang, T. Lu, M. M. Islam, Z. Wang, S. Yu, M. Bansal, and G. Bertasius (2024)

A simple LLM framework for long-range video question-answering.

In Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP),

pp. 21715–21737.

External Links: Document

Cited by: §II-B.

[30]

N. Shroff, P. Turaga, and R. Chellappa (2010)

Video précis: highlighting diverse aspects of videos.

IEEE Trans. Multimedia 12 (8), pp. 853–868.

External Links: Document

Cited by: §II-B.

[31]

R. Panda and A. K. Roy-Chowdhury (2017)

Multi-view surveillance video summarization via joint embedding and sparse optimization.

IEEE Trans. Multimedia 19 (9), pp. 2010–2021.

External Links: Document

Cited by: §II-B.

[32]

Y. Cheng, H. Fan, D. Lin, Y. Sun, M. Kankanhalli, and J. Lim (2024)

Keyword-aware relative spatio-temporal graph networks for video question answering.

IEEE Trans. Multimedia 26, pp. 6131–6141.

External Links: Document

Cited by: §II-B.

[33]

Z. Bai, R. Wang, D. Gao, and X. Chen (2024)

Event graph guided compositional spatial–temporal reasoning for video question answering.

IEEE Trans. Image Process. 33, pp. 1109–1121.

External Links: Document

Cited by: §II-B.

[34]

R. Wang, Y. Luo, F. Zhang, M. Liu, and X. Luo (2024)

HSSHG: heuristic semantics-constrained spatio-temporal heterogeneous graph for VideoQA.

IEEE Trans. Multimedia 26, pp. 11176–11190.

External Links: Document

Cited by: §II-B.

[35]

X. Ding, N. Wang, S. Zhang, Z. Huang, X. Li, M. Tang, T. Liu, and X. Gao (2022)

Exploring language hierarchy for video grounding.

IEEE Trans. Image Process. 31, pp. 4693–4706.

External Links: Document

Cited by: §II-B.

[36]

P. Xie, J. Li, G. Lu, Y. Xu, and D. Zhang (2025)

Caption assisted multimodal large language model for video moment retrieval.

IEEE Trans. Image Process. 34, pp. 6755–6766.

External Links: Document

Cited by: §II-B.

[37]

J. Xu, C. Lan, W. Xie, X. Chen, and Y. Lu (2026)

Long video understanding with learnable retrieval in video-language models.

IEEE Trans. Multimedia 28, pp. 5254–5261.

External Links: Document

Cited by: §II-B.

[38]

J. Luo, J. Lin, Z. Zhang, B. Wu, M. Fang, L. Chen, and H. Tang (2025)

UniVid: the open-source unified video model.

Note: arXiv:2509.24200v2

Cited by: §II-B.

[39]

P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, and D. Kiela (2020)

Retrieval-augmented generation for knowledge-intensive NLP tasks.

In Adv. Neural Inf. Process. Syst.,

Vol. 33, pp. 9459–9474.

Cited by: §II-C.

[40]

V. Karpukhin, B. Oguz, S. Min, P. Lewis, L. Wu, S. Edunov, D. Chen, and W. Yih (2020)

Dense passage retrieval for open-domain question answering.

In Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP),

pp. 6769–6781.

External Links: Document

Cited by: §II-C.

[41]

G. Izacard, M. Caron, L. Hosseini, S. Riedel, P. Bojanowski, A. Joulin, and E. Grave (2022)

Unsupervised dense information retrieval with contrastive learning.

Trans. Mach. Learn. Res..

Cited by: §II-C.

[42]

O. Khattab and M. Zaharia (2020)

ColBERT: efficient and effective passage search via contextualized late interaction over BERT.

In Proc. ACM SIGIR Conf. Res. Develop. Inf. Retr.,

pp. 39–48.

External Links: Document

Cited by: §II-C.

[43]

G. Izacard and E. Grave (2021)

Leveraging passage retrieval with generative models for open domain question answering.

In Proc. Conf. Eur. Chapter Assoc. Comput. Linguistics (EACL),

pp. 874–880.

External Links: Document

Cited by: §II-C.

[44]

B. Kratzwald and S. Feuerriegel (2018)

Adaptive document retrieval for deep question answering.

In Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP),

pp. 576–581.

External Links: Document

Cited by: §II-C.

[45]

Z. Jiang, F. F. Xu, L. Gao, Z. Sun, Q. Liu, J. Dwivedi-Yu, Y. Yang, J. Callan, and G. Neubig (2023)

Active retrieval augmented generation.

In Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP),

pp. 7969–7992.

External Links: Document

Cited by: §II-C.

[46]

A. Asai, Z. Wu, Y. Wang, A. Sil, and H. Hajishirzi (2024)

Self-RAG: learning to retrieve, generate, and critique through self-reflection.

In Proc. Int. Conf. Learn. Represent. (ICLR),

pp. 9112–9141.

Cited by: §II-C.

[47]

S. Yan, J. Gu, Y. Zhu, and Z. Ling (2024)

Corrective retrieval augmented generation.

Note: arXiv:2401.15884

Cited by: §II-C.

[48]

M. Li, E. Gaussier, J. Li, and G. Zhou (2026)

EviRerank: adaptive evidence construction for long-document LLM reranking.

Note: arXiv:2411.06254v6

External Links: Link

Cited by: §II-C.

[49]

S. H. Khan, S. Hong, J. Wu, K. Lybarger, Y. Yin, E. Babinsky, and D. Liu (2026)

DF-RAG: query-aware diversity for retrieval-augmented generation.

In Findings Assoc. Comput. Linguistics: EACL,

pp. 2873–2894.

External Links: Document

Cited by: §II-C.

[50]

C. Peng, B. Wang, Z. Long, and J. Sheng (2025)

AdaGReS: adaptive greedy context selection via redundancy-aware scoring for token-budgeted RAG.

Note: arXiv:2512.25052v1

External Links: Link

Cited by: §II-C.

[51]

K. Murray and D. Chiang (2018)

Correcting length bias in neural machine translation.

In Proc. Conf. Mach. Transl. (WMT),

pp. 212–223.

External Links: Document,

Link

Cited by: §III-E.

[52]

OpenAI (2024)

GPT-4o system card.

Note: arXiv:2410.21276

External Links: Link

Cited by: §IV-A.

[53]

S. Bai, Y. Cai, R. Chen, K. Chen, X. Chen, Z. Cheng, L. Deng, W. Ding, C. Gao, C. Ge, W. Ge, Z. Guo, Q. Huang, J. Huang, F. Huang, B. Hui, S. Jiang, Z. Li, M. Li, et al. (2025)

Qwen3-VL technical report.

Note: arXiv:2511.21631

Cited by: §IV-A.

[54]

Y. Zhang, M. Li, D. Long, X. Zhang, H. Lin, B. Yang, P. Xie, A. Yang, D. Liu, J. Lin, F. Huang, and J. Zhou (2025)

Qwen3 embedding: advancing text embedding and reranking through foundation models.

Note: arXiv:2506.05176

Cited by: §IV-A.
