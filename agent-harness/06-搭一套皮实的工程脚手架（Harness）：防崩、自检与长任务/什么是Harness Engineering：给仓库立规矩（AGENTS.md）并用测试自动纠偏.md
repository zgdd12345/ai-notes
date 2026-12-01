---
title: "什么是 Harness Engineering：给仓库立规矩（AGENTS.md）并用测试自动纠偏"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - harness-engineering
  - agents-md
  - cybernetics
  - openai
  - anthropic
---

# 什么是 Harness Engineering：给仓库立规矩（AGENTS.md）并用测试自动纠偏

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 当基座模型足够聪明后，智能体落地成败的分水岭已从“改提示词”转向“造环境（Harness Engineering）”。优秀的 Harness 像一套闭环控制论调节器：用结构化仓库契约做前馈引导，用确定性编译器/Linter/测试套件做反馈纠偏。

---

## 1. 核心写作提纲（待展开）

1. **控制论视角下的 Harness 架构图（Mermaid）**：前馈引导（Feed-forward：`AGENTS.md` / 目录架构 / 类型系统）+ 执行回路 + 确定性反馈传感器（Feedback：Linter / Typecheck / Test / CI）
2. **OpenAI《Harness Engineering》官方实践拆解**：百万行零手写代码仓库如何靠仓库级可读文档地图、架构 Linter 自定义报错信息与熵增清理守护进程维持演进
3. **级联 `AGENTS.md` / `CLAUDE.md` 编写反模式与黄金准则**：拒绝写成冗长过期的百科全书，聚焦目录边界、验证命令与防踩坑不变量

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI Engineering Blog — Harness Engineering: Leveraging Codex in an Agent-First World](https://openai.com/index/harness-engineering/)** — OpenAI 官方工程团队定义 Harness Engineering 范式、仓库知识组织与架构约束的标杆文章
- **[OpenAI Codex Docs — Custom Instructions with AGENTS.md](https://learn.chatgpt.com/codex/agent-configuration/agents-md)** — OpenAI 官方关于目录树级联加载 `AGENTS.md` 的优先级与编写规范
- **[Claude Code Docs — How Claude Code Works & Memory (CLAUDE.md)](https://code.claude.com/docs/en/how-claude-code-works)** — Anthropic 官方解析终端 Agent 主循环、环境感知与 `@imports` 模块化规则配置
- **[Martin Fowler — Harness Engineering for Coding Agents](https://martinfowler.com/)** — 软件工程视角下将 Harness 抽象为前馈引导与确定性控制反馈调节器的架构论述

---

## 5. 关联知识节点

- **前置基础**：[[到底什么时候才该上自主Agent：OpenAI与Anthropic官方选型指南对比]]、[[上百个领域SOP怎么按需装进脑子：SKILL.md技能包与渐进式加载]]
- **延伸阅读**：[[断网重启怎么接着干、运行一半怎么插话：状态保存与流式控制协议]]、[[Stop Hook与自验证闭环：Ralph Loop机制解析]]
