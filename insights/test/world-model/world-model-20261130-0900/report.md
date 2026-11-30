---
schema_version: 1
topic: world-model
cycle_id: world-model-20261130-0900
backend: codex
review_policy: advisory_review
review_status: advisory
simulation: false
production_accepted: false
kind: codex_insight_report
title: 综合研究报告
outcome: ready
---

> TEST：审阅意见随结果保留，尚未正式入库。

# 综合研究报告

WorldReforge 作者在失败接触的模拟评估中发现，五个预训练动作条件模型的物体运动误差，相对复制首帧的静态基线最多降低10.4%，其中两个模型反而更差。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-765e3b115f7c/original.md)：On our simulated evaluation, five pretrained models from three families \[37, 13, 29\] achieve object\-motion error at most 10\.4% lower than a static baseline that copies the first frame, and two are worse \(Tab\. 1\)\.

在 Cosmos3 Nano 上，WorldReforge 将两个动作所致结果差异的预测误差降低43.3%，这是动作响应辨别能力的特定评估结果。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-765e3b115f7c/original.md)：On Cosmos3 Nano, WorldReforge reduces object ADE by 28\.2% overall and by 35\.0% on objects unseen during post\-training, and it predicts the divergence between two actions’ outcomes with 43\.3% lower error\.

AFFECT 作者报告，在 DROID 上，世界模型与真实机器人策略成功率的皮尔逊相关系数由0.47升至0.79。

- [已采集原文](../../../../collection/world-model/world-model-20261123-0900/items/arxiv-6c1cde3e03e1/original.md)：On DROID, the Pearson correlation between policy success rates in the world model and on the real robot rises from 0\.47 to 0\.79, alongside up to 23% lower FVD\.

LongWM-Bench 对12个交互世界模型的评估表明，外观一致性接近的模型，其重访记忆保持能力仍可能显著不同。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-a5402c9483d6/original.md)：Evaluating 12 interactive world models reveals distinct capability profiles: models with similar appearance consistency differ substantially in revisit retention, while accurate camera responses can coexist with weak physical and causal validity\.

MemoRenderer 在引擎提供几何信息的条件下，通过跨视角和物体运动的表面对应关系检索历史图像块，其外观一致性优于相同条件下的可学习记忆基线。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-67caefdc7e28/original.md)：Code\-driven retrieval uses these correspondences to select historical patches as memory context, achieving better appearance consistency than learnable memory baselines under the same conditioning\.

ShowNow 在 ViZDoom 中的完整部署，相对原生分块 SolarWM-FT 部署，将输入到显示的中位延迟从620毫秒降至208毫秒。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-08d0d4073138/original.md)：In ViZDoom, the complete ShowNow deployment reduces median input\-to\-display latency from 620 to 208 ms relative to the native\-block SolarWM\-FT deployment\.

VideoCoS 作者发现，可执行状态在需要结合多个带噪状态估计，或依赖手部交互、流体和照片级真实感的任务中仍有不足。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-747a32e30fe3/original.md)：\(2\) They fall short when answers combine several noisy state estimates \(e\.g\., object order\) or depend on physical realism, such as hand interaction, fluids, and photorealism\.

NoPeWorld 作者报告，在六个视频世界模型上，物理违规率的平均值从74%降至16%。

- [已采集原文](../../../../collection/world-model/world-model-20261123-0900/items/arxiv-7fe4262b0bd2/original.md)：Despite its simplicity, NoPeWorld substantially reduces the physical violation rate, averaged over six video world models, from 74% to 16%\.

## 研究洞察 1

综合这些评估，我们推断，面向长期交互的模型选型应单独验证重访记忆，不能仅凭外观一致性判断其持久性；这一推断适用于需要返回既有场景的使用情境。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-a5402c9483d6/original.md)：Evaluating 12 interactive world models reveals distinct capability profiles: models with similar appearance consistency differ substantially in revisit retention, while accurate camera responses can coexist with weak physical and causal validity\.

## 研究洞察 2

我们推断，可执行世界状态的重建目标宜按下游任务所需信息制定，而非统一追求渲染相似度；这一判断限于 VideoCoS 所研究的状态推理任务。

- [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-747a32e30fe3/original.md)：\(3\) Executable states outperform raw perception inputs, and their effectiveness in reasoning depends on the accuracy of task\-relevant information rather than visual fidelity\.

## 参考资料

- [Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures](https://arxiv.org/abs/2611.33925v1) · [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-765e3b115f7c/original.md)
- [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088v1) · [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-a5402c9483d6/original.md)
- [MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory](https://arxiv.org/abs/2611.37359v1) · [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-67caefdc7e28/original.md)
- [ShowNow: Fine-Grained Speculative Streaming for Responsive World Models](https://arxiv.org/abs/2611.34693v1) · [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-08d0d4073138/original.md)
- [VideoCoS: When Do Executable World States Help Video Reasoning and Generation?](https://arxiv.org/abs/2611.35375v1) · [已采集原文](../../../../collection/world-model/world-model-20261130-0900/items/arxiv-747a32e30fe3/original.md)
- [Learning What Actions Change: Action Effect Matching for Dynamics-Faithful World Models](https://arxiv.org/abs/2611.25980v1) · [已采集原文](../../../../collection/world-model/world-model-20261123-0900/items/arxiv-6c1cde3e03e1/original.md)
- [Non-penetrating World Models](https://arxiv.org/abs/2611.27963v1) · [已采集原文](../../../../collection/world-model/world-model-20261123-0900/items/arxiv-7fe4262b0bd2/original.md)
