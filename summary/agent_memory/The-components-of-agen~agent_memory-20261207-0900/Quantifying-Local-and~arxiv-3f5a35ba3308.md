---
schema_version: 1
kind: research_summary
topic: agent_memory
cycle_id: agent_memory-20261207-0900
title: Quantifying Local and Global Fidelity of Nonlinear Embeddings
source_url: https://arxiv.org/abs/2611.00290v2
source_id: paper-9c236030-8d34-4ccf-a4d8-9ab22e743e86
collection_original: collection/agent_memory/agent_memory-20261207-0900/items/arxiv-3f5a35ba3308/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T09:59:01.931767+00:00'
---

# Quantifying Local and Global Fidelity of Nonlinear Embeddings

作者将压缩记忆评估区分为局部召回与全局组织保持：以未压缩嵌入为参照，DLP\_k 对应压缩索引的 recall@k，L 加入机会水平校正；G 则检查原始记忆中相距较远的主题、情景或文档在压缩后是否仍然分离。

> 原文证据（A26）：For a compressed agent memory, the uncompressed embedding is the natural reference. Against it, \\mathrm\{DLP\}\_\{k\} is the recall of the compressed index at k , the quantity by which approximate nearest-neighbor search is already evaluated 9, and L adds the correction for chance. G is new to this setting. It measures whether topics, episodes or documents that lie far apart in the full memory stay far apart in the compressed one.

论文的局部保真度 L 在机会校正后的邻域保持曲线上读取 k=10；全局保真度 G 则平均读取 k/n 为 0.3 至 0.5 的区间，两者使用同一种统计量。

> 原文证据（A42）：L reads the profile at k=10 and G averages it over 0.3\\leq k/n\\leq 0.5 . Both lie on one scale, so they can be compared directly.

作者给出的全局解释是：曲线中点衡量每个点的“近半数据／远半数据”划分是否被保持；它与距离秩相关的联系并非无条件等同于 Kendall τ，后者需要 Gaussian copula 条件。

> 原文证据（A35）：At the midpoint it is the agreement on which half of the data is near each point. This agreement is Blomqvist’s rank correlation of the distances, and Kendall’s \\tau under a Gaussian copula.

在十二个大数据集的 84 张映射上，作者报告 G 与距离秩相关、随机三元组准确率的秩相关分别为 0.84 和 0.93；作为对照，R\_NX 曲线下面积与这两项全局指标的相关仅为 0.22 和 0.30。该结果属于跨数据集的映射指标验证。

> 原文证据（A11）：Over the 84 maps of the twelve large datasets, G has rank correlation 0.84 with the distance rank correlation and 0.93 with random-triplet accuracy.

> 原文证据（A11）：The area under R\_\{NX\} , the usual summary of neighbor curves 17, reaches 0.22 and 0.30, because it weights the lower end.

百万段落记忆案例使用 BGE-base 的 768 维向量进行实际检索，二维映射用于检查和组织记忆，分别服务于查询附近段落检查与大范围主题合并、删除判断；不能把二维映射的保真度改善直接当作实际检索性能提升。

> 原文证据（A82）：An agent keeps one million MS MARCO passages as BGE-base vectors and retrieves in that 768-dimensional space. A two-dimensional map is the view in which a person or the agent inspects and organizes the memory, and it serves two kinds of question. One asks which passages lie near a query and its retrieved set, a question about a few points. The other asks which topics lie far apart and which to merge or delete, a question about large parts of the memory.

LG 反转检验要求局部与全局两个单侧检验同时拒绝原假设，才宣布 A 更局部、B 更全局；声明的 p 值取两个单侧 p 值的较大者。作者通过输入空间中的 20 个 k-means 块进行删组 jackknife，以处理邻近点共享邻居带来的依赖。

> 原文证据（A50）：A is declared local and B global, a reversal, when both nulls are rejected at level \\alpha . With p\_\{L\} and p\_\{G\} the p-values of the two tests, the p-value of the declaration is p=\\max\(p\_\{L\},p\_\{G\}\) .

> 原文证据（A50）：Two points that are near each other share neighbors, so a map that tears one region apart lowers the L\(i\) of every point in it, and the per-point differences are dependent.

> 原文证据（A51）：We cut the data into C=20 blocks by k -means in the input space, so that most shared neighborhoods fall inside one block.

> 原文证据（A51）：The delete-a-group jackknife 29 leaves out one block c at a time and recomputes the mean difference \\bar\{d\}\_\{\(c\)\} from the remaining points.

在 MS MARCO 记忆案例中，检验使用均匀抽取的 5,000 段落和 20 个 k-means 块：t-SNE 相对 PCA 的局部优势为 0.213，PCA 的全局优势为 0.062，反转声明 p=2.6×10^-5；交叉规模为 150,400 段落，95% 区间为 79,100–221,700。

> 原文证据（A17）：We test t-SNE against PCA on a uniform subsample of 5,000 passages with 20 k -means blocks \(Figure 2b–d\). The local test gives L^\{\\rm t\\text\{-\}SNE\}-L^\{\\rm PCA\}=0.213 with jackknife standard error 0.009 and p\_\{L\}=3.6\\times 10^\{-16\} . The global test gives G^\{\\rm PCA\}-G^\{\\rm t\\text\{-\}SNE\}=0.062 with standard error 0.012 and p\_\{G\}=2.6\\times 10^\{-5\} . Both nulls are rejected, and the reversal is declared with p=2.6\\times 10^\{-5\} .

> 原文证据（A17）：The crossover is s^\{\\times\}=0.150 , with 95% interval 0.079 to 0.222, that is, 150,400 passages \(79,100 to 221,700\).

局部指标的抽样尺度是重要限制：大数据集上的反转检验使用 5,000 点子样本，其 k=10 比全量记忆中的精确十近邻更粗；MS MARCO 的 t-SNE 局部差值因此在检验中为 0.213，在精确评分表中为 0.253。

> 原文证据（A53）：On the large datasets the test runs on a uniform subsample of 5,000 points. On this subsample k=10 is a coarser relative scale than in the exact L of Supplementary Table 4, so the local differences of the test are read at that scale. On MS MARCO the local difference of t-SNE is 0.213 in the test and 0.253 in the table.

实体保真度 E 按每个点所属实体的大小选择邻域尺度，并逐点做机会校正；它只使用实体大小。当所有实体大小相同时，E 退化为曲线上的单一尺度，因此其额外信息主要出现在实体大小不同时。

> 原文证据（A45）：E applies the chance correction of Equation \(3\) at a scale that varies with the point, so it is corrected point by point before the average. E uses the entity sizes alone. When every entity has n\_\{0\} members, E=\\nu\_\{n\_\{0\}-1\} , a single point of the profile; E adds most where entity sizes differ.

二进制压缩实验包含 106 家 S&P 500 公司年报的 8,356 个 BGE-base 段落向量；每家公司先在二进制码上取段落数两倍、且至少 100 个候选，再以全精度重评分。这一选择流程在 65 家公司中漏掉了其段落，共漏掉 223 段。

> 原文证据（A12）：An agent’s memory of 8,356 passages from the annual reports of 106 S&P 500 companies 22, embedded with BGE-base 20, was compressed to binary codes. Each company’s passages were selected as a vector database does: twice as many candidates as passages, at least 100, were taken on the codes and rescored at full precision 23. The selection missed passages of their own company for 65 of the 106 companies, 223 passages in all.

在上述二进制记忆实验中，查询前从编码读取的 E 与公司漏检率的秩相关为 -0.74，L 为 -0.44；控制 L 后，E 的偏相关为 -0.66，95% 区间为 -0.76 至 -0.52。PNC 在重评分后仍有 L=0.96，却漏掉 105 段中的 17 段，其 E 排在 106 家公司的倒数第 16 位。

> 原文证据（A13）：E , read on the codes before any query, has rank correlation -0.74 with the miss rate, and L has -0.44 . The partial correlation of E given L is -0.66 \(95% interval -0.76 to -0.52 ; Figure 2l\). PNC Financial Services \(PNC\) keeps L=0.96 after rescoring and loses 17 of its 105 passages \(Figure 2a\); its E is the 16th lowest of 106.

论文的实体漏检评测采用质心选择任务：参考选择是原数据中距实体质心最近的 n\_c 个点，映射选择是在映射中距其质心最近的 n\_c 个点；漏检率是参考选择中未被映射返回的比例。这一指标具有明确的质心任务条件，而非任意自然语言查询的召回率。

> 原文证据（A59）：The task retrieves each entity from its centroid. For entity c , the exact selection is the n\_\{c\} points nearest to the centroid of c in the data. The map selection is the n\_\{c\} points nearest to its centroid on the map. The miss rate is the share of the exact selection that the map does not return.

G 的计算利用相对邻域尺度进行抽样估计。作者报告：在所测数据集及 PCA、t-SNE 两类映射上，2,000 点子样本的平均估计与 8,000 点结果相差不超过 0.010，抽样标准差不超过 0.012；最终 G 使用十个 2,000 点子样本的均值，而 L 使用全体点的精确十近邻。

> 原文证据（A48）：At m=2\{,\}000 the mean estimate lies within 0.010 of its value at m=8\{,\}000 on every dataset and for both maps, and at m=4\{,\}000 within 0.005. The standard deviation over draws is at most 0.012 at m=2\{,\}000 .

> 原文证据（A48）：We therefore report G as the mean over ten subsamples of 2,000 points, which takes seconds for any n .

> 原文证据（A48）：L is therefore computed exactly from the 10 nearest neighbors of every point.

固定已拟合映射后，作者在每个大数据集上重抽 50 个独立的 5,000 点均匀子样本；t-SNE 对 PCA 的检验声明在各数据集的 50 次抽样中保持一致。但检验推断对象是这两张已拟合映射，不是对所有重新训练结果的无条件保证。

> 原文证据（A83）：The maps of each large dataset were kept fixed, and the test was rerun on 50 independent uniform subsamples of 5,000 points \(Figure 6, Supplementary Table 10\). For t-SNE against PCA the declaration is the same in all 50 subsamples of every dataset, and the crossover moves by a standard deviation of 0.002 to 0.008.

> 原文证据（A54）：The test makes inference for the two fitted maps.

文本压缩的证据仅来自四段 LoCoMo 对话的试验：Qwen2.5-14B 读取约为原对话四分之一 token 的压缩上下文，并根据前一轮重述每一轮，再将重述轮次嵌入与原轮次比较。五种压缩方式（包括数据集的会话摘要）使 L 从 0.57 降至 0.05–0.08、G 从 0.69 降至 0.09–0.15，接近空上下文的 0.04 和 0.07；这支持该重述评测中的结构损失，不能直接扩展为所有会话摘要或记忆压缩的普遍结论。

> 原文证据（A90）：In a pilot on four LoCoMo conversations 47, Qwen2.5-14B read a compressed context of about a quarter of the conversation’s tokens and restated each turn from the turn before it. We embedded the restated turns and compared them with the originals. Five compressions, among them the dataset’s session summaries, lowered L from 0.57 to 0.05–0.08 and G from 0.69 to 0.09–0.15, close to the values of an empty context \(0.04 and 0.07\).

全局保真度的含义依赖所选参照几何：论文真实数据使用欧氏或余弦距离，合成流形使用测地距离。因此，这里的“全局保持”是相对于指定距离的保真度，而不是独立于表示选择的语义正确性保证。

> 原文证据（A27）：The user chooses the geometry, and the test answers for it. In each of these uses, global structure is defined relative to a reference dissimilarity. Here the reference is the Euclidean or cosine distance for real data and the geodesic distance for the synthetic manifolds, where Isomap and the neighbor embeddings lead.

## 资料来源与阅读范围

- [Quantifying Local and Global Fidelity of Nonlinear Embeddings](https://arxiv.org/abs/2611.00290v2)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/agent_memory/agent_memory-20261207-0900/items/arxiv-3f5a35ba3308/original.md)。
