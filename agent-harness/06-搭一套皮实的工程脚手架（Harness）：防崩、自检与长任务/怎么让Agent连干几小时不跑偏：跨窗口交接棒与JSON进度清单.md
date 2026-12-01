---
title: "怎么让 Agent 连干几小时不跑偏：跨窗口交接棒与 JSON 进度清单"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - harness-engineering
  - long-running-agents
  - anthropic
  - openai
  - state-management
---

# 怎么让 Agent 连干几小时不跑偏：跨窗口交接棒与 JSON 进度清单

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 在跨越数小时乃至数天、经历十几个上下文窗口轮换的大型工程中，智能体极易出现两大顽疾：要么试图一口气写完所有功能导致半途耗尽窗口留下一地半成品，要么新会话启动时误判项目已完成而提前交卷。Anthropic 双阶段接力脚手架给出了教科书级解法。

---

## 1. 核心写作提纲（待展开）

1. **跨窗口长程任务的四大典型失效模式**：一口吃成胖子、换班失忆、未测先标完成、环境脏状态遗留
2. **Anthropic 官方双阶段架构（Mermaid 时序图）**：`Initializer Agent`（首轮生成 `init.sh`、测试基线与全量结构化功能清单）→ `Incremental Worker Agent`（每轮仅认领 1 个子项、端到端验证通过后 Git Commit + 更新进度账本）
3. **为什么用结构化 `feature_list.json` 而非纯 Markdown 追踪完成状态？**：利用 Schema 边界抑制模型随意删改验收标准
4. **Generator-Evaluator 分离对抗自满偏差**：引入独立测试/视觉审查代理验收长程应用质量

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Effective Harnesses for Long-Running Agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)** — Anthropic 官方详解跨多上下文窗口智能体的 Initializer + Coding Agent 接力架构与 JSON 状态账本
- **[Anthropic Engineering — Harness Design for Long-Running Application Development](https://www.anthropic.com/research/harness-design-long-running-apps)** — Anthropic 进一步探讨多小时全栈应用构建中的规划器-生成器-独立评估器闭环设计
- **[OpenAI Codex Docs — Long-Running Work](https://learn.chatgpt.com/codex/long-running-work)** — OpenAI Codex 官方关于长时后台自主研发任务拆解、里程碑检查与验证的工程指南
- **[Claude Code Docs — Sessions & Scheduled Rountines](https://code.claude.com/docs/en/sessions)** — Claude Code 会话持久化恢复与定时自主推进机制文档

---

## 5. 关联知识节点

- **前置基础**：[[Stop Hook与自验证闭环：Ralph Loop机制解析]]、[[聊太久窗口快满了怎么办：折叠旧工具输出与自动压缩摘要（Compaction）]]
- **延伸阅读**：[[多个Agent怎么配合才不白烧Token：主从调度、Handoffs与大厂实战复盘]]
