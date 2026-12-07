---
schema_version: 1
kind: research_summary
topic: world-model
cycle_id: world-model-20261207-0900
title: 'GTA in a neural network: an open world model, and the Summaryformer'
source_url: https://huggingface.co/blog/lucidml/gta-in-a-neural-network-an-open-world-model-and-th
source_id: blog-17a2333b-b4fe-450c-8569-10b1998dc0ab
collection_original: collection/world-model/world-model-20261207-0900/items/huggingface-blog-6605564b1e42/original.md
coverage: full_text
review_status: advisory
research_model: gpt-6.1-sol
review_model: gpt-6-astra
generated_at: '2026-12-07T10:30:26.958679+00:00'
---

# GTA in a neural network: an open world model, and the Summaryformer

作者将该系统描述为 GTA V 的交互式世界模型：输入一张起始图像并持续按 WASD，模型便逐帧生成游戏画面；底层没有游戏引擎，而是一个从零设计和训练的约 6.3 亿参数 Transformer。

> 原文证据（A1）：I trained a world model of GTA V. You give it one start image and hold WASD, and it generates the game one frame at a time while you play. There is no game engine underneath, the whole thing is a neural network. It is a 630M-parameter transformer that I designed and trained from scratch.

作者认为，全分辨率历史缓存与可交互性之间存在计算成本冲突：在 384×672 分辨率下，每帧为 1,008 个 token；若完整保留历史窗口，每个新帧 token 在每次去噪的全部 28 个块中都要关注 26,208 个 key，而只保留少量帧又会丢失历史上下文。

> 原文证据（A2）：At 384x672 one frame is 1,008 tokens. If I keep the whole history window at full resolution, every token of a new frame attends to 26,208 keys, in all 28 blocks, on every denoising pass. That is too much work to stay playable. If I keep only a few frames instead, the model has almost no past to work with.

Summaryformer 的设计假设是：近期帧需要保留细节以连续生成运动，较久以前的帧则主要需要保留场景内容和大致位置。因此，每帧同时保存原始表示与较小的摘要表示。

> 原文证据（A2）：My bet is that the two kinds of past are not needed equally. A frame generated a moment ago matters in detail, because the next frame has to continue its motion pixel for pixel. A frame generated many seconds ago should matter only in outline: what was there, roughly where. So in Summaryformer every frame is stored twice, at two sizes, and the model writes both itself.

每帧记录由 1,008 个原始潜变量网格 token 和 96 个摘要 token 组成。摘要 token 从所有帧共享的可学习初始值出发，没有网格位置，并与原始 token 在同一次前向传播中经过相同的 28 个块；作者称，训练会推动摘要保存该帧的紧凑描述。

> 原文证据（A2）：record\(t\) = \[ raw\(t\) : 1,008 tokens \] ++ \[ sum\(t\) : 96 tokens \] raw\(t\) is the frame's latent grid, one token per cell \(24x42\). sum\(t\) is 96 summary tokens. They start from a learned init that is the same for every frame, they have no position on the grid, and they go through the same 28 blocks in the same forward pass as the raw tokens. The summary tokens are all that later frames will get from this one, so training pushes them to hold a compact description of the frame.

摘要是生成当前帧的副产物，不需要独立摘要网络或额外前向传播。生成时，当前帧可关注自身的原始与摘要 token、前两帧的完整记录、24 帧窗口中更早帧的摘要，以及永不驱逐的起始图像完整记录。

> 原文证据（A3）：There is no separate summarizer network and no extra pass. The summary is a by-product of generating the frame.

> 原文证据（A3）：While frame t is being generated, each of its tokens attends to: itself, raw tokens and summary tokens; the last 2 frames as whole records, at full resolution; the older frames in the window of 24, as their 96 summary tokens only; the start image as a whole record. It is never evicted.

缓存采用每个块一个预分配 KV 缓冲区的实现：起始图像独立保留，RAW 区循环保存当前帧和前两帧，SUM 区循环保存较早帧的摘要。帧退出 RAW 区时，仅将其 96 个摘要 token 的 key 和 value 复制到 SUM 区，原始行随后由新帧覆盖。

> 原文证据（A3）：All of that lives in one preallocated key/value buffer per block: \| Z0 : record\(0\) \| RAW : 3 records, rotating \| SUM : 22 x 96 summary rows, rotating \| read = buffer\[0 : end\] Z0 is the start image. RAW holds the frame being generated and the 2 before it. SUM holds one 96-row summary for each older frame in the window. When a frame falls out of the raw region, the keys and values of its 96 summary tokens are copied into SUM , over the oldest summary there, and its 1,008 raw rows are overwritten by the next frame.

作者称，缓存中每个 key 的旋转位置都携带帧编号，因此槽位顺序不重要；注意力只需对已填充缓冲区做一次稠密读取，无须注意力掩码或拼接。在训练所用窗口下，该方案保存 6,528 个 key，同跨度全部保留完整帧则需要 26,208 个 key；这里报告的是 key 数量比较，而非实测加速比。

> 原文证据（A4）：The order of the slots does not matter, because every key carries its own frame id in its rotary position. Attention is then one dense read of the filled part of the buffer. There is no attention mask and nothing is concatenated: what a frame may see is decided by what is in the buffer. With the trained window the buffer holds 6,528 keys. The same span with every frame kept whole would be 26,208.

为区分同一时刻的原始 token 与摘要 token，作者没有添加 token 类型嵌入，而是将摘要 token 在两个最慢的时间 RoPE 平面上精确旋转四分之一圈。作者认为，这两个平面在窗口范围内几乎不携带可用位置信息，可用于让查询分别赋权于摘要和像素。

> 原文证据（A4）：The raw tokens and the summary tokens of a frame share the same position in time, so rotary positions alone cannot tell them apart. I did not add a token-type embedding. Each attention head has 12 temporal RoPE planes, and the two slowest ones barely rotate over the distances that occur inside the window, so they carry no usable position. Summary tokens get an exact quarter turn on those two planes. A query can then weight "summary of frame t" and "pixel of frame t" separately, using dimensions that were idle anyway.

起始图像通过原地旋转缓存 key 跟随移动窗口：当它与内存中最早帧的间隔达到 5 时，系统将间隔恢复为 1；value 不变，也不重新计算起始图像表示。

> 原文证据（A5）：Whenever the gap between the start image and the oldest frame in memory reaches 5, the start image's keys are rotated forward, in place, to bring the gap back to 1. Values are untouched and nothing is recomputed.

推理时，按键被编码为五维动作；新潜变量帧先在 t=999、878、669 三个时间步去噪，再对干净结果执行一次前向传播并重写缓存槽，使持久内存只保存干净帧。随后，一个潜变量帧被解码成四张 RGB 帧，以 H.264 编码后传到浏览器。

> 原文证据（A5）：The keys you are holding become a 5-number action. If the raw region is full, the oldest frame in it is evicted to its summary. The new frame is denoised in three passes \(t = 999, 878, 669\). Each pass writes the frame's record into its slot and reads the buffer. One more pass runs on the clean result and rewrites that slot, so the memory only ever holds clean frames. The frame is committed and the autoencoder decodes that one latent frame into 4 RGB frames. Those frames are encoded as H.264 and streamed to the browser.

作者报告模型共有 630,205,008 个参数，包含 28 个块、1,280 隐藏宽度、20 个维度为 64 的注意力头及 SwiGLU 前馈层。自有自编码器使用 48 通道、下采样倍率为 16 的潜变量网格；后续每个潜变量帧对应四张 RGB 帧，因此 24 个潜变量帧的窗口覆盖 96 张 RGB 帧。

> 原文证据（A5）：630,205,008 parameters. 28 blocks, width 1280, 20 heads of 64, SwiGLU feed-forward. Latents. 48 channels on a /16 grid, from my own autoencoder. The start image is one latent frame, and every later latent frame is 4 RGB frames, so a window of 24 covers 96 RGB frames.

该 GTA 模型不接受文本条件，作者移除了文本交叉注意力。其条件注入方式是由去噪时间步调制每个块，再通过各自的可学习门控，将玩家动作、帧率和网格形状加入调制；扩散采用 v-prediction、余弦噪声日程和 log-SNR 偏移。

> 原文证据（A5）：There is no text. I stripped the text cross-attention out for the GTA model.

> 原文证据（A6）：In the GTA model, the denoising timestep modulates every block, and the player's action, the frame rate and the grid shape are added to that modulation, each through its own learned gate. Diffusion. v-prediction on a cosine noise schedule with a log-SNR shift.

作者称，模型及自编码器全部从零训练，并非微调他人模型；预训练数据包括一亿张图像、四百万段视频和二十万段超长视频，随后使用自建 GG800 数据集训练，后者约含 800 小时、十万段带操作记录的 GTA V 游戏视频。

> 原文证据（A6）：Everything is trained from scratch, the autoencoder too. Nothing is fine-tuned from someone else's model. The model was pretrained on 100 million images, 4 million videos and 200,000 very long videos. It was then trained on GG800, my own dataset of about 800 hours of GTA V gameplay \(100,000 videos\) with recorded controls.

作者对新颖性的主张是已有组件的组合，而不是发明 KV 缓存、旋转位置或额外可学习 token：其强调生成器自行产生摘要、旧帧仅保留摘要、近期帧保留完整记录，以及通过驱逐维护统一缓冲区并用一次无掩码注意力读取。

> 原文证据（A6）：I am not claiming the ingredients are new. KV caches, rotary positions and extra learned tokens all existed before this. What I have not seen put together is: summary tokens produced by the generator's own forward pass and kept as the only trace of older frames, with whole records kept for the newest few; one key/value buffer with a raw region and a summary region, fed by eviction and read with a single unmasked attention call; marking the kind of a token with a fixed rotation on RoPE planes that carry no position; rotating the cached keys of the anchor frame so it stays next to a moving window.

长期记忆能力仍未得到确证：作者明确说明，该检查点因预算原因未训练至收敛，尚不清楚它能否充分使用 24 个潜变量帧的窗口，而且当前仍不能长时间维持上下文。

> 原文证据（A7）：The architecture gives the model a window of 24 latent frames at a low cost, but this checkpoint was not trained to convergence, for budget reasons, so I don't know yet whether it can fully use that window. Right now it can't hold context for long.

运行存在明确边界：位置表仅容纳 4,096 个帧编号，会话到最后一个编号即停止；服务器默认还限制每次会话为 180 秒。系统需要 CUDA GPU，且每个 GPU 进程同时只服务一名玩家。

> 原文证据（A7）：Sessions are finite. The position table holds 4096 frame ids and a session stops at the last one. The server also has a time limit per session, 180 seconds by default. It needs a CUDA GPU, and one GPU process serves one player at a time.

开放范围是权重和推理代码，采用 Apache-2.0 许可；发布不包含训练代码，因此不能将其表述为开放了完整训练实现。

> 原文证据（A7）：The weights and the inference code are on Hugging Face, under Apache-2.0:

> 原文证据（A6）：The release is inference only. There is no training code in the repository.

## 资料来源与阅读范围

- [GTA in a neural network: an open world model, and the Summaryformer](https://huggingface.co/blog/lucidml/gta-in-a-neural-network-an-open-world-model-and-th)：已阅读完整抽取正文，未独立复现实验。

- [阅读已采集的完整原文](../../../collection/world-model/world-model-20261207-0900/items/huggingface-blog-6605564b1e42/original.md)。
