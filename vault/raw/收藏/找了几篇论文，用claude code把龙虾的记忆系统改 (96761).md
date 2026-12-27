---
id: "7615467609543696761"
平台: 抖音
来源: 收藏
作者: "Token达人"
类型: 图文
链接: https://www.douyin.com/note/7615467609543696761
发布: 2026-03-10
收录: 2026-12-27
---

# 找了几篇论文，用claude code把龙虾的记忆系统改

## 文案

找了几篇论文，用claude code把龙虾的记忆系统改造了一下，不知道效果如何。

## 图片文字

**我的记忆系统架构**

1. 双层记忆
   - 长期：`MEMORY.md` 是核心知识，永久保存；`memory/` 下按主题分 `contacts.md`（联系人）、`decisions.md`（重要决策）、`preferences.md`（用户偏好）、`projects.md`（项目）、`patterns.md`（模式和最佳实践）、`feedback.md`（反馈）
   - 短期：`memory/YYYY-MM-DD.md`，每日会话日志，随时间衰减
2. 检索：BM25 关键词加向量语义搜索；本地 Embedding 用 Ollama + nomic-embed-text；30 天衰减，近期内容权重更高；每次回答前自动搜索
3. 写入：重要性 1–5 分。≥4 追加到 `MEMORY.md`，2–3 记到当日日志，<2 不记
   - 手动触发词：“记下来”“记住这个”“别忘了”“永久保存”“这是一个重点”
   - 会话结束前，由 silent agent 自动识别关键信息并整理
