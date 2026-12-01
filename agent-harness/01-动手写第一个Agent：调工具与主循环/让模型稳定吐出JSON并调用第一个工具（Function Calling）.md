---
title: "让模型稳定吐出 JSON 并调用第一个工具（Function Calling 原理）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - tool-use
  - function-calling
  - structured-outputs
  - openai
  - anthropic
  - deepseek
---

# 让模型稳定吐出 JSON 并调用第一个工具（Function Calling 原理）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 早期靠提示词祈祷模型输出合法 JSON 在多步串联中必然崩溃。现代 `strict: true` 结构化工具调用将 JSON Schema 编译为上下文无关文法（CFG）掩码，在采样期物理屏蔽非法 Token，将语法错误率降至零。

---

## 1. 核心写作提纲（待展开）

1. **提示词约束 vs JSON Mode vs Strict Structured Outputs（CFG 语法掩码解码）三级可靠性对比**
2. **完整工具调用生命周期时序图（Mermaid）**：工具注册 → `tool_calls` 生成 → 宿主解析校验与执行 → `tool` 结果消息回填 → 模型汇总或继续调用
3. **三厂官方参数细节与边界**：OpenAI `strict: true` 子集限制、Anthropic `strict` 工具与流式细粒度参数传输（Fine-grained Tool Streaming）、DeepSeek Strict Function Calling 配置
4. **语义级错误自愈循环**：语法 100% 合法不代表业务参数合法——如何将校验异常格式化为高可操作性的 Tool Error 回传模型自纠错

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI API Docs — Function Calling Guide](https://developers.openai.com/api/docs/guides/function-calling)** — OpenAI 官方工具定义、并行调用、`tool_choice` 控制与错误处理完整指南
- **[OpenAI API Docs — Structured Outputs (`strict: true`)](https://developers.openai.com/api/docs/guides/structured-outputs)** — OpenAI 官方详解基于上下文无关文法（CFG）约束解码实现 100% Schema 合规的原理与限制
- **[Claude Platform Docs — How Tool Use Works & Strict Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)** — Anthropic 官方工具调用消息流转协议与 Strict Schema 保证机制
- **[Claude Platform Docs — Structured Outputs & Fine-Grained Streaming](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)** — Anthropic 官方结构化输出与工具参数低延迟流式解析文档
- **[DeepSeek 官方文档 — 工具调用（Tool Calls）与 JSON Output](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/)** — DeepSeek 官方 Function Calling 与 Strict 模式参数规范

---

## 5. 关联知识节点

- **前置基础**：[[三家大厂API多轮调工具实战对比（OpenAI、Claude与DeepSeek）]]
- **延伸阅读**：[[为什么模型老是传错参数：专门面向大模型设计工具接口（ACI）]]、[[让吐字速度翻倍：投机解码（先猜后验）与JSON格式约束解码]]
