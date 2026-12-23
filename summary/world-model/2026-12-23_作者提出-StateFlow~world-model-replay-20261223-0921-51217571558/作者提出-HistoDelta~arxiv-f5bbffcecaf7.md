---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-replay-20261223-0921-51217571558
title: 'HistoDelta: Forecasting Serial Histology by Learning Only What Changes'
source_url: https://arxiv.org/abs/2612.31846v1
source_id: paper-4f5e1cb2-4a01-4f2d-899d-461e74079a58
collection_original: collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-f5bbffcecaf7/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-23T02:18:23.998811+00:00'
---

# HistoDelta: Forecasting Serial Histology by Learning Only What Changes

作者提出 HistoDelta，研究如何根据当前组织切片，预测尚未切下的下一张切片会在哪里、发生多大变化。这类“世界模型”模拟的是组织随切片深度的变化，而非随时间的变化，目标是在切片和染色前提供预览。方法不生成图像，而是在固定的病理特征上添加预测变化，并先用三维组织预训练。作者报告，它在训练患者很少时优于同数据训练的预测器，在前列腺三维体积的较大深度间隔上也优于直接复制当前切片；这些结论尚不等于临床部署有效。

## 论文要解决什么问题

作者要解决的是“只看当前切片向更深处预测”，不是利用目标两侧已有切片做插值。困难首先在于配准成对数据少：皮肤数据没有记录切片间距，多数序列只有两张。其次，相邻切片大部分结构相同，直接复制当前切片就能获得较高图像相似度，掩盖模型是否学到变化。作者因此把问题改写为：少量患者的数据，能否支持一个真正优于“不变预测”的模型？

## 方法如何运作

作者用空间特征网格表示组织状态，预测器只负责写入变化。固定参数的病理编码器 CONCH 将每个256×256像素图块编码为14×14个特征单元，每个单元有768个通道；六层、宽度512的 Transformer 读取这些特征与深度间隔嵌入，为每个位置输出残差，即相对当前状态的增量。将增量加回原特征，就得到下一切片的预测。它不把整块变化压成一个向量，也不需要先生成图像再编码。

作者通过初始化和训练目标，让模型从“不变”出发学习。输出层在三维预训练前置零，因此初始预测严格等于当前切片；随后以预测特征和真实下一切片特征的均方误差训练，编码器始终固定。皮肤微调继承预训练参数，并不重新从复制状态开始。推理时模型参数固定，把各位置预测增量的长度叠加到当前图像上，即得到变化图。平方误差对应对可能变化取平均，作者报告预测变化长度平均仅为真实变化的0.56倍。

作者用三维预训练补足配对数据，并用相对复制基线的技能分数评价预测。预训练包含四个前列腺活检体积的10万对平面，四种已知间隔覆盖0.9—45微米；皮肤间距未知，统一使用一个可学习嵌入，实际上表示域偏移而非物理深度。技能分数 SS 等于1减去模型误差与复制误差之比，误差先在切片内汇总：0表示与复制相同，正值表示改善，0.228表示去除了22.8%的复制基线平方误差。图像生成器也先经同一编码器转换后评分。

## 结果与证据

作者的主要实验使用 COBRA 皮肤基底细胞癌连续切片，按患者划分互不重叠的训练、验证和测试集。训练集有365名患者、129,408对图块，固定验证集为64张切片的1,000对，测试集为139张切片的4,000对。低数据实验每次抽取四名或七名训练患者，分别对应1%和2%，各做四次独立抽样，但模型选择仍使用完整验证集。模型在单张 A100 上以批量256训练，三维预训练3万步，皮肤微调最多3万步。

作者报告，少患者条件下 HistoDelta 的平均误差最低，但优势幅度较小且并非每次比较都显著。1%和2%训练患者时，未缩放的测试 SS 分别为0.228、0.243；相较经过验证集缩放校准的 DINO-Foresight，汇总四次抽样的优势分别为0.0041和0.0055，95%置信区间分别为0.0017—0.0064和0.0036—0.0071。直接 Transformer 等基线也获得缩放校准，HistoDelta 则没有；不过首次1%抽样中，它与其中两个基线的差异区间包含零。

作者的结果不支持 HistoDelta 在所有数据规模下都最好。使用全部训练患者时，测试 SS 为：岭回归0.216、DINO-Foresight 0.299、HistoDelta 0.305、直接预测下一切片特征的 Transformer 0.319。后者从5%训练患者开始反超，10%及以上时每次抽样都胜出。全量数据下，HistoDelta 有无三维预训练分别为0.305和0.304，也几乎相同。因此，其主要价值是缓解配对数据稀缺，而不是提高充分数据条件下的性能上限。

作者发现，被测图像生成器的问题不只是图像相似度低，而是变化方向偏离目标。四种配置在单个、未缩放样本条件下的验证 SS 为−0.95至−2.63；归一化的偏离方向误差中位数为1.27—1.89，而 HistoDelta 为0.46。不过，这不是所有生成式预测都无效的证据：生成器主要沿用已发表配置，未做广泛调参；像素空间平均八个样本、缩放变化或采用分布评分时，部分设置可以超过复制基线。

作者的消融表明，三维预训练主要迁移组织表征，而非强烈依赖正确的深度演化顺序。打乱目标平面顺序后，相对无预训练模型仍保留0.065的 SS 增益，正常顺序的增益为0.081，二者汇总八次低数据抽样。零初始化则主要加速早期训练：无预训练、5%患者时，500步后的验证 SS 为0.17，对照为0.02，但最终差距不超过0.01。效果还依赖编码器：换成 UNI2-h 后，预训练测试增益最多0.003，领先方法也不再是 HistoDelta。

作者在更深间隔实验中报告了正向预测能力，但这是加入相应间隔训练后的结果，不是从浅层训练直接外推。实验额外加入100、200、300微米配对，联合训练七种间隔；六个前列腺活检体积轮流留一测试，其余四个训练、一个验证。HistoDelta 在每个测试体积、每种间隔都优于复制，平均 SS 为0.355—0.361，比岭回归高0.019—0.031。不过间隔变大后，变化排序和定位变差，岭回归在200和300微米的定位反而更好。

作者报告，特征预测可以表达变化位置，但临床定位准确性仍未证实。4,000对皮肤测试图块上，三种神经特征预测器对整块真实变化量的 Spearman 排序相关为0.81—0.83，岭回归为0.75；块内位置排序相关中位数为0.47—0.48，对照为0.34，三种预测器彼此接近。计算方面，HistoDelta 有1,980万参数，预计算特征后的批量预测每对0.09毫秒，另需约1.0毫秒编码；这些速度不能直接代表临床全切片处理效率。

## 适用边界与注意事项

作者承认，现有评估距离“切之前决定是否值得切”还有明显距离。研究仅覆盖福尔马林固定石蜡包埋组织、间距未知的皮肤切片及六个前列腺活检体积，尚未测试冰冻切片。皮肤测试对象是成功配对并完成形变配准的切片，图块纳入还使用了两侧组织掩膜，不等同于未知下一切片的实际部署。模型目前只预测单个图块的特征；病理医生在两次盲评中均难以确认局部变化范围，因此仍需全切片预测与读片研究验证。

综合这些证据，更稳妥的理解是：HistoDelta 展示了“固定表征、以当前状态为锚、学习小幅变化”在少样本切片预测中的价值，而不是建立了通用组织演化模拟器。全量数据反例、编码器依赖和深层定位退化都限制了这一结论的外推。上述解读依据已提供正文及其中对补充实验的转述；补充材料的详细表格、图像和实现并未全部核验，因此不能将作者报告视为独立复现，更不能据此认定可以安全减少临床切片。

## 证据提示

以下段落保留原文写作内容，但相应引文尚未得到明确支持，请核对原文后使用。

- 第 10 段：独立审阅认为现有引文未能支持整段或其中的细节；本段保留，内容待核实。

## 逐段引文与核验状态

以下为模型提供的候选引文；每条标明核验状态，未获支持的内容仅提示、不删段落。

<details>
<summary>查看第 1 段原文依据</summary>

> A2（该引文获审阅确认）：To address these problems, we propose HistoDelta, a world model that forecasts the change between sections in frozen pathology features.

> A3（该引文获审阅确认）：Trained on only 1% of the skin training patients \(four patients per draw\), HistoDelta has the lowest average error among the forecasters we trained on the same data.

</details>

<details>
<summary>查看第 2 段原文依据</summary>

> A10（该引文获审阅确认）：However, both groups need tissue on both sides of the target, either cut or imaged.

> A5（该引文获审阅确认）：our skin data \[18, 49\] do not record the spacing between sections, and most serial groups hold only two sections.

> A6（该引文获审阅确认）：Reusing the current section, which we call copy, therefore scores high without predicting any change

</details>

<details>
<summary>查看第 3 段原文依据</summary>

> A22（该引文获审阅确认）：predicts this residual change on the 14\{\\times\}14 CONCH \[41\] token grid, with 768 channels per token

> A23（该引文获审阅确认）：g\_\{\\theta\} is a six-layer transformer of width 512 that reads the frozen tokens and a \\Delta z embedding

> A8（该引文获审阅确认）：Unlike DeltaTok \[28\], it predicts a residual for every token instead of compressing the change into one delta token.

</details>

<details>
<summary>查看第 4 段原文依据</summary>

> A23（该引文获审阅确认）：Its output layer is zero-initialized before 3D pretraining, so HistoDelta starts as exact copy

> A14（该引文获审阅确认）：overlaying \\\|\\hat\{\\Delta\}\\\| on x\_\{z\} then gives the change map.

> A22（该引文获审阅确认）：the predicted changes of HistoDelta are on average 0.56 times as long as the true ones.

</details>

<details>
<summary>查看第 5 段原文依据</summary>

> A25（该引文获审阅确认）：uses 100k plane pairs from four prostate biopsy volumes

> A26（该引文获审阅确认）：which acts as a domain offset rather than a physical depth interval.

> A15（该引文获审阅确认）：SS is thus the fraction of copy’s squared error that the forecast removes, and positive values beat copy.

</details>

<details>
<summary>查看第 6 段原文依据</summary>

> A27（该引文获审阅确认）：The training set holds 129,408 patch pairs from 365 patients.

> A27（该引文获审阅确认）：Checkpoint selection and validation rescaling still use the full validation split.

> A29（该引文获审阅确认）：HistoDelta is pretrained on 3D prostate volumes for 30k steps and fine-tuned on skin sections for up to 30k steps.

</details>

<details>
<summary>查看第 7 段原文依据</summary>

> A30（该引文获审阅确认）：Pooled over the four draws, HistoDelta scores higher than rescaled DINO-Foresight by 0.0041 at 1% \(95% CI 0.0017–0.0064\) and 0.0055 at 2% \(0.0036–0.0071\).

> A31（该引文获审阅确认）：In the first 1% draw, the intervals against DINO-Foresight and the rescaled direct transformer include 0.

</details>

<details>
<summary>查看第 8 段原文依据</summary>

> A30（该引文获审阅确认）：With all training patients, ridge regression reaches \\mathrm\{SS\}=0.216 , DINO-Foresight \[27\] 0.299 , HistoDelta 0.305 and the direct transformer 0.319 .

> A31（该引文获审阅确认）：The rescaled direct transformer overtakes it from 5% of the training patients

</details>

<details>
<summary>查看第 9 段原文依据</summary>

> A19（该引文获审阅确认）：Scored by one unscaled sample, all four settings fall below copy in CONCH \[41\] token error, with SS from -0.95 to -2.63

> A20（该引文获审阅确认）：their median off-direction error is far larger, y=1.27 – 1.89 against 0.46

> A19（该引文获审阅确认）：some settings beat copy when eight images are averaged in pixels, when the change is rescaled, or under the energy score

</details>

<details>
<summary>查看第 10 段原文依据</summary>

> A33（审阅未支持）：Rescaled, it leads HistoDelta without 3D pretraining by 0.065, pooled over the eight low-data draws, against 0.081 for HistoDelta.

> A23（该引文获审阅确认）：Later in training, the final scores with and without it differ by at most 0.01

> A34（该引文获审阅确认）：HistoDelta leads on CONCH \[41\], while ridge regression or DINO-Foresight \[27\] leads on UNI2-h \[6\]

</details>

<details>
<summary>查看第 11 段原文依据</summary>

> A31（该引文获审阅确认）：We therefore add 3D prostate training pairs at these three spacings and train HistoDelta jointly on all seven spacings.

> A32（该引文获审阅确认）：HistoDelta beats copy on all six held-out biopsies at each depth interval, with an average \\mathrm\{SS\} of 0.355 – 0.361 .

> A32（该引文获审阅确认）：Ridge regression localizes changes better at 200 and 300 µm

</details>

<details>
<summary>查看第 12 段原文依据</summary>

> A35（该引文获审阅确认）：each feature forecaster ranks the true change size at Spearman 0.81–0.83, against 0.75 for ridge regression.

> A35（该引文获审阅确认）：The median within-pair Spearman correlations are 0.48 , 0.48 and 0.47 , against 0.34 for ridge regression.

> A28（该引文获审阅确认）：HistoDelta has 19.8M parameters and forecasts a pair in 0.09 ms batched from precomputed tokens

</details>

<details>
<summary>查看第 13 段原文依据</summary>

> A37（该引文获审阅确认）：Frozen sections and more 3D datasets with recorded spacing are yet to be tested.

> A37（该引文获审阅确认）：HistoDelta forecasts features rather than images, and only for single patches.

> A37（该引文获审阅确认）：Finally, our skin evaluation scores successfully paired and deformably registered sections \(whose patch inclusion uses both tissue masks\), rather than unsectioned clinical deployment.

</details>

<details>
<summary>查看第 14 段原文依据</summary>

> A31（该引文获审阅确认）：Thus, the design helps most when registered sections are limited, not at every data scale.

> A36（该引文获审阅确认）：we do not interpret this reading as evidence of clinical localization accuracy.

</details>

## 资料来源与阅读范围

- [HistoDelta: Forecasting Serial Histology by Learning Only What Changes](https://arxiv.org/abs/2612.31846v1)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-replay-20261223-0921-51217571558/items/arxiv-f5bbffcecaf7/original.md)。
