# X 账号跟踪

打开本机设置页（`./setup`），在「X 账号跟踪」填写公开账号的 `@用户名` 并保存。保存账号无需请求 X。

- `originals/<用户名>/` 保存帖子正文、发布时间和来源链接。
- `summaries/<用户名>/` 保存中文总结，每个文件对应一条原帖。

跟踪按账号运行。有采集进度时，手动和定时采集都从上次进度读取新增帖子。首次采集的默认窗口为最近 14 天。回复、纯转发、媒体文件和外链正文不在采集范围。首轮回溯受 X 时间线可返回的条数限制。原文、总结和分页进度保存在本机，不随研究产物回存 GitHub。

采集时先去掉用户名开头的 `@`，按用户名精确查询账号的数字 ID，再读取该 ID 的发帖时间线。首次按 `start_time` 限定起始时间，有采集进度后使用 `since_id`。账号查询和时间线返回的帖子仍按 X API 价格计费。[按用户名查询账号](https://docs.x.com/x-api/users/get-user-by-username) · [读取发帖时间线](https://docs.x.com/x-api/users/get-posts)

## 本机运行

在执行机器上通过 `X_BEARER_TOKEN` 环境变量提供 X App Bearer Token，或把它存入工作台以外的 `~/.config/researchdesk/x-bearer-token`，文件仅当前用户可读写（`0600`）。定时 runner 和从图形界面打开的设置页也可以读取此文件。请按批准的开发者用途使用 X API。[X API 定价](https://docs.x.com/x-api/getting-started/pricing) · [X 开发者政策](https://docs.x.com/developer-terms/policy#content-compliance)

```sh
python scripts/x_tracker.py collect
python scripts/x_tracker.py run
python scripts/x_tracker.py recheck
```

`collect` 只采集新增帖子。`run` 同时补齐缺少的总结，调用本机 `127.0.0.1:11434` 的 Ollama。启动 Ollama 时关闭云功能（`OLLAMA_NO_CLOUD=1`），并安装默认模型 `qwen3:4b`。模型暂不可用时，已采集的原文仍可用于之后补齐总结。[Ollama 本机模式](https://docs.ollama.com/faq#how-do-i-disable-ollamas-cloud-features)

在设置页点击「复查旧帖」，或运行 `recheck`，才会读取已保存账号的归档帖子。复查通过 X API 按帖子 ID 查询，更新编辑后的原文，并清理确认已删除或不可访问的帖子及对应总结。编辑导致的旧总结会在之后运行 `run` 时补写。复查返回的帖子可能按 X API 价格计费。[X API 定价](https://docs.x.com/x-api/getting-started/pricing)

要与已部署的 ResearchDesk 日程一起触发，勾选设置页的定时选项。每次日程独立运行一次 X 追踪。取消定时或移除账号会停掉相应的后续采集，已有文件仍在本机。如需清理已停止追踪的账号，一并删除该账号的原文和总结目录。
