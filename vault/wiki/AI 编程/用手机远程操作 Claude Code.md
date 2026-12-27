---
tags: [AI, ClaudeCode, 远程]
updated: 2026-12-27
sources: 1
---

# 用手机远程操作 Claude Code

想在外面用手机继续电脑上的 Claude Code，**先试官方的 Remote Control**，不够用再看开源的 Happy。

## 两种方式

| | 官方 Remote Control | Happy |
|---|---|---|
| 怎么用 | 手机 Claude App 或 claude.ai/code 连到自己电脑上的会话 | 电脑和手机都装 Happy，消息加密中转 |
| 代码在哪跑 | 自己的电脑 | 自己的电脑 |
| 要求 | 付费订阅，不支持 API key | 用本机已登录的账号 |

官方功能[已核实](https://code.claude.com/docs/en/remote-control)。Happy 是 MIT 开源项目，目前仍在更新：[slopus/happy](https://github.com/slopus/happy)。

视频作者把电脑放在美国朋友家，用远程桌面连过去，延迟平时 100 多毫秒。

## 存疑

- 作者说用 Happy“平台基本无法检测”“大大减少封号风险”，**没有依据，不要当成保证**。
- Anthropic 只向支持的国家和地区提供服务，中国大陆不在名单里（[名单](https://www.anthropic.com/supported-countries)，2026-12-27 查看）。借海外电脑使用同样有账号被停的风险。
- 官方不允许第三方用订阅账号替别人转发请求（[条款](https://code.claude.com/docs/en/legal-and-compliance)）。视频拿来对比的 claude relay service 就是多人共用账号的中转，**不要用**。

## 相关

- [[Claude Code 日常用法：命令和项目说明]]

## 来源

- [[如何安全地做claude代理 如何安全地做claude代 (03247)]]：远程电脑 00:00，Happy 00:35，中转服务 01:07
