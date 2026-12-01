---
title: "怎么给 Agent 建安全防线：把指令和外部脏数据隔开（CaMeL）与密钥代填"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - agent-security
  - defense-in-depth
  - camel
  - secret-broker
  - openai
  - anthropic
---

# 怎么给 Agent 建安全防线：把指令和外部脏数据隔开（CaMeL）与密钥代填

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 既然基于神经网络的语言模型在数学上无法像 SQL 参数化查询那样 100% 根绝提示注入，生产级防御就绝不能寄希望于单层“防注入提示词”，而必须在 Harness 架构层建立**最小权限、双模型控制流隔离、网络出站锁死与密文代填**的纵深防线。

---

## 1. 核心写作提纲（待展开）

1. **纵深防御五层架构模型**：输入来源标记（Spotlighting）→ 推理中注入检测分类器 → 系统级控制流与数据流解耦（CaMeL 双模型模式）→ 沙箱网络白名单阻断外带 → 高危写操作人工确认
2. **系统安全原语 CaMeL 拆解**：特权规划模型（Privileged LLM：只看可信用户指令生成控制流代码，绝不接触外部原始网页内容）+ 隔离提取模型（Quarantined LLM：只处理不可信数据填槽，无任何工具调用权）
3. **零信任凭证管理（Secret Broker）与企业合规**：绝不让 API Key / Token 明文进入模型上下文（由网关代理在出站层动态注入）及 OpenAI ZDR 零数据留存规范

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI API Docs — Safety in Building Agents & Safety Best Practices](https://developers.openai.com/api/docs/guides/safety-best-practices)** — OpenAI 官方智能体安全防护指南：不可信输入处理、权限收敛与线上滥用监控
- **[OpenAI API Docs — Automated Red Teaming](https://developers.openai.com/api/docs/guides/red-teaming)** — OpenAI 官方智能体与大模型自动化红队对抗评测指南
- **[OpenAI Codex Docs — Recommended Cyber-Safety Configuration](https://learn.chatgpt.com/codex/cyber-safety/recommended-configuration)** — OpenAI Codex 官方生产安全加固清单：沙箱、网络控制、MCP 审计与密钥保护
- **[Debenedetti et al. (Google DeepMind, 2025) — Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813)** — 借鉴操作系统能力安全（Capability-based Security）从控制流/数据流分离根治间接提示注入的代表作
- **[DeepSeek 官方文档 — 安全合规指南](https://api-docs.deepseek.com/zh-cn/guides/safety/)** — DeepSeek 官方 API 安全使用规范与风控说明

---

## 5. 关联知识节点

- **前置基础**：[[网页和工具描述里藏了坏指令怎么办：间接提示注入与MCP投毒攻击]]、[[危险操作怎么踩刹车：权限分级、自动安全审查与人工审批门控]]
- **延伸阅读**：[[大模型为什么爱一本正经胡说八道：幻觉成因、越狱攻防与安全护栏]]
