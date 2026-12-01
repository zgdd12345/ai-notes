---
title: "80% 场景更稳的做法：五种确定性工作流（Workflows）模式"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - ai-agent
  - workflow
  - anthropic
  - openai
  - design-patterns
---

# 80% 场景更稳的做法：五种确定性工作流（Workflows）模式

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 在 80% 的企业生产场景中，预定义代码控制流的确定性工作流（Workflows）在可靠性、可测试性与成本上远优于自由探索的自主 Agent。本节逐一拆解五大标准工作流原语及其适用边界。

---

## 1. 核心写作提纲（待展开）

1. **五大模式控制流图解（Mermaid）与对比表**：Prompt Chaining（提示词链）、Routing（意图路由）、Parallelization（并行分段/投票）、Orchestrator-Workers（主从动态拆解）、Evaluator-Optimizer（评估-优化闭环）
2. **延迟、Token 成本与错误传播分析**：串行链的累积误差阻断（Gate Check）vs 并行投票的方差缩减账本
3. **最小原生 Python 实现（无框架黑盒）**：基于异步并发 `asyncio.gather` 与结构化输出构建五大模式模板
4. **混合演进路径**：如何在确定性骨架局部嵌入受控的自主子循环

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Building Effective Agents (Workflows vs Agents)](https://www.anthropic.com/research/building-effective-agents)** — 首次系统归纳五大确定性 Workflow 模式的原始出处
- **[Claude Code Docs — Common Workflows](https://code.claude.com/docs/en/common-workflows)** — Anthropic 官方展示如何将计划-执行-验证工作流落入研发日常
- **[OpenAI Cookbook — Orchestrating Agents: Routines and Handoffs](https://developers.openai.com/cookbook)** — OpenAI 官方 Cookbook 中关于轻量级路由、状态交接与工作流编排的代码范例
- **[OpenAI API Docs — Cost & Latency Optimization](https://developers.openai.com/api/docs/guides/latency-optimization)** — OpenAI 官方关于路由分级、并行化与输出长度控制的延迟优化指南

---

## 5. 关联知识节点

- **前置基础**：[[到底什么时候才该上自主Agent：OpenAI与Anthropic官方选型指南对比]]
- **延伸阅读**：[[AI Agent核心架构：规划、工具、记忆与多智能体]]、[[动态工作流编排（Dynamic Workflows）]]
