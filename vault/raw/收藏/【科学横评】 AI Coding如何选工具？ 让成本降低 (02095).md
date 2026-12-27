---
id: "7609176794567102095"
平台: 抖音
来源: 收藏
作者: "MyElc"
类型: 视频
链接: https://www.douyin.com/video/7609176794567102095
发布: 2026-02-21
时长: "2:37"
收录: 2026-12-27
---

# 【科学横评】 AI Coding如何选工具？ 让成本降低

## 文案

【科学横评】 AI Coding如何选工具？ 让成本降低80%，效率提升70% 
- AI商用绕不开控制成本、提高生产效率，选好工具可以大大提前产品上线时间 -  
这是一期教学视频，教大家怎么看榜单，正好这两天新出了Gemini3.1 Pro High和
GPT5.3 CodeX Extra High，再给大家做个横评，演示一下怎么根据核心库来选工具。 
测试结果里有Gemini3.1 Pro High和上一代Gemini3 Pro High的比较。 
\#干货分享  \#人工智能  \#ai  \#真实生活分享 \#ai新星计划

## 抖音自动摘要

如何选择AI Coding工具以提高效率和降低成本。通过参考主流编程榜单，如Terminal Bench2.0、SWE Bench Verified和SWE-Bench Pro Public，确定初筛目标。然后，针对项目核心库进行横评，评估模型和agent的代码质量、成本和效率。最终，根据测试结果选择最适合的工具，实现效率提升70%，开销降低80%。

## 画面文字

> 语音识别对这条几乎无效，以下根据画面字幕和图表整理，不是逐字稿。

**怎么看榜单（初筛）**
- 榜单多数是斯坦福、普林斯顿的学术项目，考真实世界里的普通问题；OpenAI、Google、Anthropic 发新模型都会考。
- Terminal Bench 2.0：考 AI Agent 把多步骤工作流跑通，用自动化测试验收。缺点是永远只考固定的 89 道原题，会受题目暴露影响；但误差会在多步里累积，所以就算拿原题强化训练也难刷满。
- SWE-Bench Verified：500 道固定的 Python 题，适合只用 Python 随便写写的人参考。分数普遍刷到 80 左右，参考价值逐年降低。
- SWE-Bench Pro Public：题库来自商业私有库和强 copyleft 协议的库，厂家训练时会剔除，抗污染，成绩最真实。不仅要把 bug 修好，还不能把原来好的地方搞坏、不能引入新 bug。它是多语言榜单，如果主要用 Python，参考价值会降低。

**再到自己的项目里横评**
- 作者的真实项目是一个 5.4 万行代码的 AI Agent，核心库是 LangGraph。
- 选定模型：GPT 5.3 Codex Extra High、Claude 4.6 Opus、Gemini 3.1 Pro。选定工具：Cursor、Codex、Claude Code、Antigravity。
- 针对特定任务做评估套件：①冒烟测试，确认代码能编译、有没有公开 invoke 方法、是否用了 LangGraph 要求的方法，加权求和；②测试验证部署、把 Agent 的记忆分类储存，评分方式同上；③代码质量与实现，以 LangGraph 官方文档为参考，惩罚性评分，结合二元测试。
- 三个不同难度的 LangGraph 任务，每个跑三次，消除方差。

**结果**

| 工具（模型） | 总分 |
|---|---|
| Cursor（Claude 4.6 Opus） | 88.75 |
| Claude Code（Claude 4.6 Opus） | 88.45 |
| Antigravity（Gemini 3.1 Pro High） | 67.00 |
| Codex（GPT-5.3 Codex Extra High） | 58.50 |
| Web 4 Agents（Grok 4.2） | 58.05 |
| Antigravity（Gemini 3 Pro High） | 51.40 |

- 最好的比最差的高 72.57%，第一名和第二名差别不大，这时再比价格。
- 作者的用量：Cursor Ultra 每月 200 美元，实际给了 600 多美元额度，约 12 天用完，一个月至少要买 3 个会员；Claude 100 美元的 Max 套餐可以用一个月。作者算出开销省约 80%（图中写 83.33%）。
