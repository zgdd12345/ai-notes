---
title: "多个 Agent 怎么配合才不白烧 Token：主从调度、交接控制权（Handoffs）与大厂实战复盘"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - multi-agent
  - orchestration
  - handoffs
  - anthropic
  - openai
---

# 多个 Agent 怎么配合才不白烧 Token：主从调度、交接控制权（Handoffs）与大厂实战复盘

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 多智能体绝非“三个臭皮匠顶个诸葛亮”的玄学角色扮演——它的真实工程价值只有两个：**上下文隔离（Context Isolation）**与**并行搜索带宽扩展（Parallel Exploration）**，且必须付出高达单代理 3–15 倍的 Token 通信税。

---

## 1. 核心写作提纲（待展开）

1. **四大协作拓扑对比与 Mermaid 架构图**：Manager / Agent-as-Tool（中心化主控保留会话权）vs Handoffs（去中心化控制权移交）vs Map-Reduce 并行扇出 vs Evaluator 对抗评审
2. **Anthropic《Multi-Agent Research System》官方生产复盘精读**：Lead Orchestrator（Opus）+ 并行 Subagents（Sonnet）+ Citation Agent 的任务切分、防重复搜索提示准则、状态容错与 15x Token 成本归因
3. **何时多智能体反而劣化表现？**：强耦合共享状态写冲突（如多人同时改同一模块代码）下的协调开销失控分析

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — How We Built Our Multi-Agent Research System](https://www.anthropic.com/research/building-effective-agents)** — Anthropic 工程团队复盘多代理研究系统架构、并行加速比、评测方法与生产踩坑（注：亦见 Anthropic Engineering 专栏 Multi-Agent Research 专题）
- **[OpenAI API Docs — Multi-Agent Orchestration in Responses API](https://developers.openai.com/api/docs/guides/responses-multi-agent)** — OpenAI 官方对比 Agent-as-Tool（中心编排）与 Handoffs（对话控制权移交）的架构选型指南
- **[OpenAI Agents SDK Docs — Handoffs & Multi-Agent Patterns](https://openai.github.io/openai-agents-python/handoffs/)** — OpenAI Agents SDK 多智能体上下文过滤与控制权交接原语实现
- **[Claude Code Docs — Custom Subagents](https://code.claude.com/docs/en/sub-agents)** — Claude Code 子代理工具权限收敛、模型降级配比与独立上下文配置规范
- **[OpenAI Codex Docs — Subagents Configuration](https://learn.chatgpt.com/codex/agent-configuration/subagents)** — OpenAI Codex 多代理并行分工与隔离配置文档

---

## 5. 关联知识节点

- **前置基础**：[[Subagent子智能体架构与上下文隔离实践]]
- **延伸阅读**：[[动态工作流编排（Dynamic Workflows）]]、[[主流开源Agent框架对比与生态]]
