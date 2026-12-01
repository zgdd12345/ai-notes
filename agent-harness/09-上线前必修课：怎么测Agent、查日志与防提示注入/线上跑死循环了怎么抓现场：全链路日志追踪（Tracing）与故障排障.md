---
title: "线上跑死循环了怎么抓现场：全链路日志追踪（Tracing）与常见故障排障"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - observability
  - opentelemetry
  - tracing
  - debugging
  - agentops
---

# 线上跑死循环了怎么抓现场：全链路日志追踪（Tracing）与常见故障排障

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 没有完整的多层级分布式追踪（Trace → Agent Run → Model Turn → Tool Span），线上一个跑了 25 步失败的智能体任务就像没有黑匣子的空难。可观测性不仅是记日志，更是定位缓存击穿、死循环与隐性幻觉的显微镜。

---

## 1. 核心写作提纲（待展开）

1. **智能体追踪树状数据模型（Trace / Span 层级图）**：记录完整渲染后 Prompt、原始思维链、工具入参/出参耗时、重试次数与分级 Token 账单（Input / Output / Cache Read / Cache Write）
2. **OpenTelemetry GenAI 语义规范与官方 SDK 集成**（OpenAI Agents SDK Built-in Tracing & Claude OpenTelemetry 导出）
3. **生产环境六大高频故障图谱与自动告警规则**：原地死循环重试（Doom Loop）、过早声称完成（Premature Victory）、上下文缓存雪崩失效、工具静默截断漏读、子代理传话失真

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI Agents SDK Docs — Tracing](https://openai.github.io/openai-agents-python/tracing/)** — OpenAI Agents SDK 内置全链路 Agent/Generation/Function/Guardrail/Handoff Span 追踪架构与自定义导出
- **[Claude Platform Docs — OpenTelemetry Monitoring](https://platform.claude.com/docs/en/manage-claude/opentelemetry)** — Anthropic 官方 OpenTelemetry 指标与追踪集成文档
- **[OpenTelemetry Official — Semantic Conventions for Generative AI Systems](https://opentelemetry.io/docs/specs/semconv/gen-ai/)** — 云原生基金会（CNCF）OpenTelemetry 针对 LLM 与 Agent Span 属性的行业统一标准

---

## 5. 关联知识节点

- **前置基础**：[[撞大运跑通一次不算数：生产稳定性指标（pass^k）与核心测试榜单]]、[[怎么省下80%的API账单：OpenAI、Claude与DeepSeek缓存机制对比与避坑]]
- **延伸阅读**：[[网页和工具描述里藏了坏指令怎么办：间接提示注入与MCP投毒攻击]]
