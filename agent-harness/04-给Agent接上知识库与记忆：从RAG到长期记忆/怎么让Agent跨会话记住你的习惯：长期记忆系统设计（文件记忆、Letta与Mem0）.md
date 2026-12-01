---
title: "怎么让 Agent 跨会话记住你的习惯与进度：长期记忆系统设计（文件记忆、Letta 与 Mem0）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - ai-agent
  - memory
  - letta
  - mem0
  - anthropic
---

# 怎么让 Agent 跨会话记住你的习惯与进度：长期记忆系统设计（文件记忆、Letta 与 Mem0）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 标准 RAG 存的是静态公共知识库，而智能体长期记忆管理的是随交互动态演化、会过时冲突的用户偏好、项目状态与经验教训。本节对比认知心理学三层记忆映射与业界主流记忆架构。

---

## 1. 核心写作提纲（待展开）

1. **认知记忆三层工程映射**：情景记忆（Episodic：历史交互事件摘要）、语义记忆（Semantic：实体事实与用户画像图谱）、程序记忆（Procedural：沉淀为 `AGENTS.md` / `SKILL.md` 的行为规则）
2. **文件系统记忆派 vs 向量图数据库派横评**：Anthropic 官方 `memory` 工具（结构化 Markdown 目录按需读写）vs Letta/MemGPT（操作系统虚拟内存自编辑）vs Mem0（事实抽取与冲突增删改）
3. **最棘手的工程难题——记忆衰减、时效冲突覆写与记忆投毒隔离**

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Components of Agent Memory](https://www.anthropic.com/research/components-of-agent-memory)** — Anthropic 官方工程文章：拆解智能体工作记忆、持久文件记忆与结构化状态的设计权衡
- **[Claude Platform Docs — Memory Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)** — Anthropic 官方客户端文件系统记忆工具规范：跨会话持久化读写与防路径穿越安全设计
- **[Claude Code Docs — Manage Claude's Memory (CLAUDE.md & Auto Memory)](https://code.claude.com/docs/en/memory)** — Claude Code 生产级分层记忆体系（全局/项目/本地级联记忆与自动学习笔记）
- **[OpenAI Codex Docs — Tasks and Memory](https://learn.chatgpt.com/codex/customization/memories)** — OpenAI Codex 官方跨任务持久记忆管理机制
- **[Packer et al. — MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560)** — 将主存/外存分页调度思想引入智能体记忆管理的经典论文

---

## 5. 关联知识节点

- **前置基础**：[[上下文工程与分层记忆系统设计思考]]、[[聊太久窗口快满了怎么办：折叠旧工具输出与自动压缩摘要（Compaction）]]
- **延伸阅读**：[[怎么让Agent连干几小时不跑偏：跨窗口交接棒与JSON进度清单]]
