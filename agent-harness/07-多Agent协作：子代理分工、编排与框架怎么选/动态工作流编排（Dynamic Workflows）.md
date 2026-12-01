---
title: 动态工作流编排（Dynamic Workflows）
date: 2026-11-30
updated: 2026-11-30
series: agent-harness
status: seed
draft: true
aliases:
  - Dynamic workflows
tags:
  - harness-engineering
  - workflow
---

官方链接 [introducing-dynamic-workflows-in-claude-code](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)

---

## 1. 核心写作提纲（待展开）

1. **为什么需要代码级动态工作流编排？**：单主智能体串行慢 vs 静态死板 DAG 无法根据中间发现动态扩缩分支
2. **核心编排原语拆解**：`agent` 单任务委托、`parallel` 扇出并发（Map-Reduce 文件级审查/迁移）、`pipeline` 阶段接力与确定性 Python 聚合过滤
3. **与 Subagents 及 Programmatic Tool Calling 的边界对比表**

## 2. 权威官方文档与参考资料（References）

- **[Anthropic Blog — Introducing Dynamic Workflows in Claude Code](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)** — 官方动态工作流编排设计原理解析
- **[Claude Code Docs — Common Workflows & Subagents](https://code.claude.com/docs/en/workflows)** — Claude Code 官方多步并发与流水线研发工作流指南
- **[Claude Agent SDK Docs — Overview](https://code.claude.com/docs/en/agent-sdk/overview)** — 使用 Python/TypeScript SDK 以代码编排多阶段 Claude 智能体的官方文档
- **[OpenAI Agents SDK Docs — Orchestrating Multiple Agents (Code-Driven vs LLM-Driven)](https://openai.github.io/openai-agents-python/multi_agent/)** — OpenAI 官方对比用确定性代码（`asyncio.gather` / 循环分支）编排智能体与由 LLM 自主编排的工程指南

## 3. 关联知识节点

- **前置基础**：[[80%场景更稳的做法：五种确定性工作流（Workflows）模式]]、[[Subagent子智能体架构与上下文隔离实践]]
- **延伸阅读**：[[多个Agent怎么配合才不白烧Token：主从调度、Handoffs与大厂实战复盘]]、[[工具上千个、返回几万行怎么办：按需搜工具与写Python调工具（CodeAct）]]
