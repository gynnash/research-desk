---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261130-0900
title: 'Taking Trainium3 to the Track: Generating Videos with LTX-2.5'
source_url: https://huggingface.co/blog/video-trainium3
source_id: blog-921994a0-428e-4691-8e4f-ea91c3a85c10
collection_original: collection/world-model/world-model-20261130-0900/items/huggingface-blog-57dc05709f8f/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-11-30T10:35:07.314313+00:00'
---

# Taking Trainium3 to the Track: Generating Videos with LTX-2.5

文章转述 LTX 将 LTX-2.5 称为世界模型，并将机器人视为新兴用途；这一定位是厂商表述。

> 原文证据（A10）：LTX calls LTX-2.5 a world model, with robotics as an emerging use.

作者提出的视频世界模型用途是扩充机器人、汽车和无人机的视觉训练素材，包括难以实拍的罕见或高风险事件；本文相关实验采用真实摄像视频的第一秒作为条件，生成后续内容。

> 原文证据（A11）：Robots, cars and drones learn from videos of what their cameras see, and a world model can make more of them, including events too rare or too risky to film. So I also tried it on real footage, with the same code: a shot can start from the first second of a real camera clip and invent what happens next.

作者报告，单帧条件不足以让模型判断运动速度，因此其真实视频续写实验使用了第一秒视频，而不是仅使用一张图像。

> 原文证据（A11）：So I also tried it on real footage, with the same code: a shot can start from the first second of a real camera clip and invent what happens next. One frame was not enough, as the model cannot tell from it how fast things move.

在作者描述的 GR1-T2 机器人头部摄像机案例中，真实片段长六秒，内容是左手将盘中的橙子移入托盘；模型只看到动作发生前、双手抬起的第一秒。作者称模型自行生成了抓取，并保持桌面、双手和水果与真实画面一致。

> 原文证据（A11）：In the real 6-second clip, the robot's left hand picks an orange from a plate and drops it in a tray. The model only sees the first second of that clip \(the hands raised, before anything moves\) and invents the rest.

> 原文证据（A11）：Same scene, same pick: the model invents the grab on its own, and keeps the table, the hands and the fruit consistent with the real footage.

作者还在保持同一秒初始视频不变、只更换提示词的条件下，生成了人类协助机器人共同搬运橙子的替代事件。五次生成中，人的动作和时序不同，作者观察到机器人手臂随之调整，并将这种可由文件和种子复现的多样续写视为训练素材的吸引力。

> 原文证据（A11）：From the same second, with only the prompt changed, a person leans over and grabs the orange too, and the human hand and the robot hand carry it to the tray together. Five takes, with the real footage first:

> 原文证据（A12）：The person's gestures and timing differ in each take, and the robot's arm adapts to them. That is the appeal for training: not one continuation of a clip, but a distribution of them, each reproducible from its film file and seed.

真实视频条件也会限制提示词的控制效果：在汽车案例中，作者要求车辆加速，但模型仍保持原有速度；作者据此指出，提示词没有覆盖第一秒视频已经隐含的运动状态。

> 原文证据（A12）：Asked to make the car accelerate instead, the model kept its speed: the prompt does not override what the first second of footage already implies.

这些示例生成的是提示词条件视频，而不是机器人或汽车控制指令条件视频。作者指出，用于训练的方案需要加入动作条件，并描述了用各自机器人的视频帧与动作数据微调 LTX-2.5 预训练检查点的路径。

> 原文证据（A12）：These videos follow prompts, not the robot's or car's commands: a training setup would need generation conditioned on those actions. For that, a team fine-tunes the pre-trained checkpoint of LTX-2.5 on the frames and actions of its own robots.

跨镜头一致性依赖显式视频帧条件，而非仅靠提示词：作者用 from 指定从先前镜头末尾帧开始，用 to 指定结束于后续镜头开头帧。按作者经验，使用上一镜头的最后一帧可维持主体外观，使用最后 25 帧（一秒）还可延续运动。

> 原文证据（A3）：Shots are chained with two keys. This chaining is the point, since prompts alone do not keep a subject from one shot to the next: from : the shot starts from the last frames of an earlier shot. Starting from the earlier shot's last frame keeps a subject's look across a cut; starting from its last 25 frames \(1 s\) also continues the motion. to : the shot ends on the first frames of a later shot, so that it leads into it.

实现上，三个 diffusers 管线共享 LTX-2.5 模型：LTX2Pipeline 负责纯提示词生成，LTX2ConditionPipeline 负责以其他镜头帧作为起始或结束条件的生成；两者先执行八步，再由 LTX2LatentUpsamplePipeline 将潜变量放大两倍，最后执行三步。

> 原文证据（A4）：On the diffusers side, three pipelines share the models of LTX-2.5 . LTX2Pipeline makes the shots from their prompt alone, and LTX2ConditionPipeline makes the shots that start or end on frames of another shot. These two follow the two-stage distilled recipe of the model card: 8 steps, then the third pipeline, LTX2LatentUpsamplePipeline , upscales the latents ×2 before 3 final steps.

作者报告了主体与场景连续性的失败案例：早期狐狸影片试图在一个镜头内从森林移动到湖边，模型却生成了交叉溶解转场，并变成另一只狐狸。因此，这里的跨帧生成不能被视为已解决主体身份和场景迁移一致性。

> 原文证据（A9）：A film needs more than prompts. Prompts alone do not keep a character, or a mountain, from one shot to the next, so shots start or end on frames of other shots. Each shot also stays in one place: when a shot in an early version of the fox film took the fox from the forest to the lake, the model made a cross-dissolve to another fox.

作者将当前影片用途限定在草稿层面：细节错误要求每个新镜头生成多个候选；各镜头独立生成声音，音量均衡并不带来跨镜头声音连续性；模型单镜头时长上限为 20 秒。

> 原文证据（A10）：What keeps it at drafts: The model still gets details wrong, so each new shot needs several takes. Each shot makes its own sound. The film evens out the background level, but the sound does not carry over from one shot to the next. A shot lasts at most 20 s, the model's limit.

Trainium3 部署需要同时解决模型容量与计算图容量问题：作者称 Transformer 无法放入单个 NeuronCore，张量并行还受 32 个注意力头限制；序列并行将单个片段分配到整机 64 个 NeuronCore 中的 32 个，并通过缩小每个核心的计算图，使 2048×1024 生成能够加载运行。

> 原文证据（A9）：Sequence parallelism is how one clip uses the machine. Tensor parallelism is imposed by memory \(the transformer does not fit on one core\) and capped by the 32 attention heads. Splitting the sequence over more cores is what puts 32 of the 64 NeuronCores on a single clip, and what made 2048×1024 possible at all, by shrinking each core's graph until it loaded.

作者报告，在模型已加载的条件下，使用半台实例生成一段带声音、2048×1024 分辨率、时长十秒的视频耗时 22 至 23 秒；这一稳态时延不包括约三分钟的模型加载，且首次生成片段需要约 80 秒。

> 原文证据（A10）：On the performance side, once the models are loaded, a 10-second 2048×1024 clip with sound takes 22 to 23 s. That rivals LTX's paid API, on half of the instance. A service would keep its processes up, as they take about 3 minutes to load the models, and 80 s for their first clip.

性能比较并非同条件 CUDA 实测：作者没有采用 LTX 宣称的四张 B200 GPU 生成十秒 720p 视频耗时 6.8 秒这一数字，因为缺少测量细节；最终参照的是 LTX 所称在线 API 生成十秒 1080p 视频耗时 23.7 秒。

> 原文证据（A2）：The only one is LTX's claim of 6.8 s for a 10-second 720p clip on four B200 GPUs, with no detail on how it was measured. So I set CUDA aside and compared with LTX's online API instead, which LTX says makes a 10-second 1080p clip in 23.7 s.

## 资料来源与阅读范围

- [Taking Trainium3 to the Track: Generating Videos with LTX-2.5](https://huggingface.co/blog/video-trainium3)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261130-0900/items/huggingface-blog-57dc05709f8f/original.md)。
