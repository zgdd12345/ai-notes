---
title: "工具上千个、返回几万行怎么办：按需搜工具与让模型写 Python 调工具（CodeAct）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - tool-use
  - codeact
  - programmatic-tool-calling
  - tool-search
  - anthropic
  - openai
---

# 工具上千个、返回几万行怎么办：按需搜工具与让模型写 Python 调工具（CodeAct）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 当企业挂载数十个 MCP Server（上千个工具）时，全量工具定义直接吃光 50k+ Token；而查询百条记录再逐条调用工具又会产生几十轮串行往返并将数兆原始 JSON 灌爆上下文。`Tool Search` + `CodeAct（程序化工具调用）`彻底终结了这两大瓶颈。

---

## 1. 核心写作提纲（待展开）

1. **痛点算账**：1000 个工具常驻上下文 vs `defer_loading` 按需动态搜索（Tool Search Tool）节省 85%+ 前缀开销与提升选工具准确率
2. **JSON 逐轮工具调用 vs CodeAct / Programmatic Tool Calling 时序对比（Mermaid SequenceDiagram）**：模型在沙箱中编写一段 Python 脚本完成循环调用、条件分支与聚合统计，仅将最终 200 字结论送回模型上下文
3. **Anthropic《Code Execution with MCP》与《Advanced Tool Use》官方架构精解**
4. **安全边界**：何时允许代码编排（只读聚合、批量幂等查询），何时必须回退到逐次受控审批的显式工具调用

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Advanced Tool Use (Tool Search, Programmatic Tool Calling, Tool Examples)](https://www.anthropic.com/research/advanced-tool-use)** — Anthropic 官方重磅工程文章：三大高阶工具原语实测数据与架构拆解
- **[Anthropic Engineering — Code Execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)** — 详解将 MCP 工具暴露为沙箱代码 API、替代多轮 JSON 工具调用的架构模式
- **[Claude Platform Docs — Programmatic Tool Calling & Tool Search Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling)** — Claude API 程序化工具调用与延迟加载工具检索（`tool-search-tool`）官方文档
- **[OpenAI API Docs — Programmatic Tool Calling & Tool Search](https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling)** — OpenAI 官方关于大规模工具按需搜索与代码级工具编排的开发指南
- **[Wang et al. (ICML 2024) — Executable Code Actions Elicit Better LLM Agents (CodeAct)](https://arxiv.org/abs/2402.01030)** — 学术界提出以可执行 Python 代码统一智能体行动空间的经典论文

---

## 5. 关联知识节点

- **前置基础**：[[为什么模型老是传错参数：专门面向大模型设计工具接口（ACI）]]、[[上百个领域SOP怎么按需装进脑子：SKILL.md技能包与渐进式加载]]
- **延伸阅读**：[[别让Agent误删电脑或泄密：安全执行沙箱与Git工作树隔离]]、[[动态工作流编排（Dynamic Workflows）]]
