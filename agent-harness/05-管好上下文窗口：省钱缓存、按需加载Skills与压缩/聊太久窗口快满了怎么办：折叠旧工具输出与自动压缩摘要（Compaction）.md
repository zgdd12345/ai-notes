---
title: "聊太久窗口快满了怎么办：折叠旧工具输出与自动压缩摘要（Compaction）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - context-engineering
  - compaction
  - context-editing
  - anthropic
  - openai
---

# 聊太久窗口快满了怎么办：折叠旧工具输出与自动压缩摘要（Compaction）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 即便拥有百万级上下文窗口，智能体在接近窗口上限时仍会出现“上下文焦虑（Context Anxiety）”而草率收尾，或被上百轮陈旧终端日志淹没关键架构约束。本节拆解生产级上下文裁剪、折叠与服务端自动压缩机制。

---

## 1. 核心写作提纲（待展开）

1. **上下文腐化（Context Rot）与上下文焦虑（Context Anxiety）现象诊断**
2. **工具观察结果折叠（Observation Masking / Context Editing）**：为何优先清理历史巨型文件读取/搜索原始输出，而保留结构化决策轨迹？
3. **结构化会话压缩（Compaction）机制对比**：Anthropic 服务端 `compaction` 块与客户端 `/compact` 摘要检查点 vs OpenAI `compaction` 状态瘦身
4. **压缩与 Prompt Cache 命中的权衡算账**：触发压缩的水位线设定（如 75%–85% 阈值）与“无损外置文件 + 有损历史摘要”双轨设计

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Effective Context Engineering for AI Agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)** — Anthropic 官方系统阐述上下文生命周期、Compaction 压缩与子代理隔离
- **[Claude Platform Docs — Context Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)** — Anthropic 官方服务端自动会话压缩 API 原理与摘要保留策略
- **[Claude Platform Docs — Context Editing & Managing Tool Context](https://platform.claude.com/docs/en/build-with-claude/context-editing)** — Anthropic 官方关于自动清理陈旧工具结果与思考块以释放上下文空间的指南
- **[Claude Code Docs — Context Window Management](https://code.claude.com/docs/en/context-window)** — Claude Code 中上下文占用监控、自动压缩与 `/clear` / `/compact` 机制
- **[OpenAI API Docs — Context Compaction Guide](https://developers.openai.com/api/docs/guides/compaction)** — OpenAI 官方长对话与长程 Agent 状态压缩实践文档

---

## 5. 关联知识节点

- **前置基础**：[[长上下文与上下文工程（Write-Select-Compress-Isolate）]]、[[怎么省下80%的API账单：OpenAI、Claude与DeepSeek缓存机制对比与避坑]]
- **延伸阅读**：[[怎么让Agent连干几小时不跑偏：跨窗口交接棒与JSON进度清单]]、[[怎么让Agent跨会话记住你的习惯：长期记忆系统设计（文件记忆、Letta与Mem0）]]
