---
schema_version: 1
kind: original_snapshot
title: Lattice 4D Real-World Dataset
source_id: blog-a2b6a40d-293e-4795-a80e-075218204e60
source: Hugging Face Blog
authors: []
published_at: '2026-10-21'
source_version: null
topics:
- world-model
source_url: https://huggingface.co/blog/LatticeAdmin/sample-4d-dataset
captured_at: '2026-12-14T16:10:14.723556+00:00'
content_sha256: f3534adaa18391a008ad4b50dd75c78b95cda1cd7061f292a3986ba375cf7fdf
coverage: full_text
research_coverage: full_text
---

# Lattice 4D Real-World Dataset

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://huggingface.co/blog/LatticeAdmin/sample-4d-dataset)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。

## 获取记录

- [text/html](https://huggingface.co/blog/LatticeAdmin/sample-4d-dataset)；响应 SHA-256：`a6795fa8117fe5af59f55fe1b033ad3e6316f24b3d293bc1c107b8f0d8a109bc`；抓取时间：2026-12-14T16:01:35.337525+00:00。

## 抽取正文

> 以下仅按句子整理阅读段落；精确原文与内容散列保留在不可变归档检查点。

Back to Articles Lattice 4D Real-World Dataset Community Article Published October 21, 2026 Upvote 8 +2 Lattice Admin LatticeAdmin Follow The Lattice 4D Dataset is an early, publicly available collection of real-world human-object interactions, showcasing how synchronized multiview captures can be transformed into temporally aligned 3D/4D reconstructions and rich, structured representations of the physical world. The dataset combines multiview RGB-D recordings, reconstructed geometry, human motion, derived egocentric views, structured world states, and LeRobot-compatible data to support robotics and physical AI research. Why 4D Data? Most AI models today learn from 2D images and video.

The goal is to understand the physical world, but that requires more than recognizing what appears in a frame. Depth, occlusion, object motion, and spatial relationships are fundamental to physical interactions, but are lost or difficult to recover when a space is projected to a single 2D perspective. We believe 4D data can provide richer supervision for the next generation of world models and physical AI , allowing models to learn how the world moves and changes through space and time. At Lattice, we're building a way to capture this information directly from real-world activity and make it available at scale. What's in the Dataset? The dataset captures people performing physical tasks, including ball handling and shirt folding.

Each recording provides multiple aligned representations: Multiview RGB-D: Synchronized video, depth, and camera calibration. 4D Reconstruction: Dynamic 3D scene geometry across time. Human and Object Motion: 3D body and hand tracking, object states, and action annotations. Derived Egocentric Views: Virtual first-person perspectives generated from multiview captures, without head-mounted cameras. LeRobot Integration: LeRobot-compatible episodes for robotics learning workflows. All representations are time-aligned so the same physical interaction can be seen through multiple camera views, reconstructed 3D geometry, and derived first-person perspectives.

What's Next? Our goal is to make real-world 4D data available at scale. We're preparing deployments in textile manufacturing environments to capture complex human-object interactions involving deformable materials, from folding and sewing to ironing and packaging. We hope to enable new research in world models, robot learning, physical prediction, and simulation. We're actively looking to collaborate with researchers and physical AI teams to help shape future datasets, representations, and collection efforts. Explore the Dataset | Interactive 4D Scene — The Lattice Team
