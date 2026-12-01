---
title: "上百个领域 SOP 怎么按需装进脑子：SKILL.md 技能包与渐进式加载"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - context-engineering
  - agent-skills
  - progressive-disclosure
  - anthropic
  - openai
---

# 上百个领域 SOP 怎么按需装进脑子：SKILL.md 技能包与渐进式加载

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 把几十个领域的 SOP 与上百个工具塞进初始 System Prompt 会引发严重的注意力稀释与上下文腐化。以 `SKILL.md` 为核心的 Agent Skills 标准通过文件系统三层按需加载，让智能体以极小常驻开销挂载无限专业技能。

---

## 1. 核心写作提纲（待展开）

1. **为什么全量预加载提示词与工具会失效？**：Token 预算侵蚀、相似指令干扰与缓存频繁击穿
2. **三层渐进式披露（Progressive Disclosure）数据流（Mermaid 图解）**：Layer 1 启动仅注入 `name + description` 索引 → Layer 2 命中意图按需读取 `SKILL.md` 正文 → Layer 3 执行期按需加载 `scripts/` 与 `references/`
3. **跨平台 `SKILL.md` 规范解剖**：YAML Frontmatter 触发描述写作准则（何时触发/何时不触发）、正文行数上限约束与确定性脚本封装
4. **Skills vs MCP vs Subagents 职责边界矩阵**：何时写 Skill（流程知识），何时接 MCP（外部数据/工具连接），何时派发 Subagent（上下文隔离执行）

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Agent Skills Open Standard — Official Specification](https://agentskills.io/specification)** — `SKILL.md` 跨平台开放标准官方规范与目录结构定义
- **[Anthropic Engineering — Equipping Agents for the Real World with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)** — Anthropic 工程团队详解 Agent Skills 设计动机与三层渐进式披露原理
- **[Claude Platform Docs — Agent Skills Overview & Best Practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)** — Claude API `/v1/skills` 接口与高质量技能包编写指南
- **[Claude Code Docs — Skills](https://code.claude.com/docs/en/skills)** — Claude Code 本地与项目级 Skills 发现、触发与权限控制文档
- **[OpenAI API Docs — Tools: Skills Guide](https://developers.openai.com/api/docs/guides/tools-skills)** — OpenAI 官方 API 中挂载与执行 Skills 的开发文档
- **[OpenAI Codex Docs — Build Skills & Plugins](https://learn.chatgpt.com/codex/build-skills)** — OpenAI Codex 官方关于 `.agents/skills` 构建、描述优化与脚本复用的实践指南

---

## 5. 关联知识节点

- **前置基础**：[[长上下文与上下文工程（Write-Select-Compress-Isolate）]]、[[怎么省下80%的API账单：OpenAI、Claude与DeepSeek缓存机制对比与避坑]]
- **延伸阅读**：[[工具上千个、返回几万行怎么办：按需搜工具与写Python调工具（CodeAct）]]、[[模型上下文协议（MCP）与多智能体通信协议综述]]
