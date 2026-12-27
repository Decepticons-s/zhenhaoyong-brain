---
tags: [AI, ClaudeCode, OpenClaw, 自动化]
updated: 2026-12-27
sources: 1
---

# 让两个 AI 工具接力：干完再通知

让 OpenClaw 派活给 Claude Code 时，**别每分钟去问“写完了吗”，让 Claude Code 干完后自己发通知**。反复询问很费 token。

## 做法

1. 安装并登录：`npm install -g @anthropic-ai/claude-code`，再 `claude auth login`。
2. 在 `~/.claude/settings.json` 里配 Hooks：
   - `Stop`：每次回答结束时触发，适合报进度
   - `SessionEnd`：会话结束时触发，适合报最终结果
3. Hook 把 `session_id` 发到 OpenClaw 本地端口，视频用的是 18789。
4. OpenClaw 收到后处理结果，再推送到飞书或钉钉。

视频是写一个脚本来发请求。现在 Claude Code 可以直接配 `"type": "http"` 的 Hook，填地址就能发，不用写脚本（[已核实](https://code.claude.com/docs/en/hooks)）。

## 没反应时按顺序查

1. 脚本路径是不是绝对路径
2. 手动运行脚本，看有没有报错
3. OpenClaw 是否开着，端口对不对
4. 防火墙有没有拦

再补一条：`SessionEnd` 默认只给 **1.5 秒**，发请求慢就会被中断，需要给这个 Hook 单独设 `timeout`（[已核实](https://code.claude.com/docs/en/hooks)）。

## 存疑

- “省 90% token”是作者的说法，没给测量过程。省多少取决于原来多久问一次。
- OpenClaw 那边的配置写法没有核实，以它的官方文档为准。
- 接收通知的端口只对本机开放，不要暴露到公网。

## 相关

- [[让 AI 连续干活：任务清单、验证和护栏]]
- [[OpenClaw 热潮：两位投资人怎么看]]

## 来源

- [[OpenClaw操控Claude Code零轮询配置教程 (63567)]]：原理 00:06，安装 00:35，脚本 00:58，两个触发点 01:26，排错 02:46
