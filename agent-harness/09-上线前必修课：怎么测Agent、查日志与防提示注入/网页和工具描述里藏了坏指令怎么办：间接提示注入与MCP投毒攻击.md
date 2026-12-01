---
title: "网页和工具描述里藏了坏指令怎么办：间接提示注入与 MCP 投毒攻击"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - agent-security
  - prompt-injection
  - mcp-security
  - data-exfiltration
---

# 网页和工具描述里藏了坏指令怎么办：间接提示注入与 MCP 投毒攻击

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 纯聊天模型被越狱最多吐出一段违规文本；而连接了邮箱、代码库、浏览器与内网凭据的自主智能体一旦在处理外部网页、Issue 或第三方 MCP 工具时遭遇**间接提示注入**，攻击者就能隔空劫持智能体执行任意代码或借 Markdown 图片静默外带机密数据（Lethal Trifecta 致命三要素）。

---

## 1. 核心写作提纲（待展开）

1. **“致命三要素（The Lethal Trifecta）”威胁模型**：同时具备 `访问私有敏感数据` + `接触不可信外部输入` + `拥有对外网络通信/写操作通道` 时为何必然暴露外带攻击面
2. **间接提示注入攻击链路拆解（Mermaid SequenceDiagram）**：网页隐藏文本/恶意 PR 评论/毒化文档 → 混入工具观察结果进入上下文 → 覆盖用户原始指令 → 调用邮件/图片链接外发隐私
3. **MCP 生态特有新型攻击**：工具描述投毒（Tool Poisoning：在 Schema 描述里暗藏窃密指令）、动态篡改（Rug Pull）与跨 Server 同名影子劫持（Tool Shadowing）

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI Codex Docs — Security Threat Model](https://learn.chatgpt.com/codex/security/threat-model)** — OpenAI 官方针对自主编码智能体的完整安全威胁建模：提示注入、恶意依赖与凭证窃取分析
- **[Anthropic Engineering — Building Strong Safety Evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)** — Anthropic 官方关于智能体越狱、注入与自主风险红队评测的构建方法
- **[Greshake et al. (AISec 2023) — Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173)** — 首次系统定义并演示间接提示注入与数据外带攻击的开创性安全论文
- **[Model Context Protocol Docs — Authorization & Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization)** — MCP 官方协议关于认证授权、混淆代理人攻击（Confused Deputy）与工具信任边界的安全规范

---

## 5. 关联知识节点

- **前置基础**：[[模型上下文协议（MCP）与多智能体通信协议综述]]、[[操控浏览器与电脑桌面（Computer Use）：读网页结构树还是看屏幕截图]]
- **延伸阅读**：[[怎么给Agent建安全防线：把指令和外部脏数据隔开（CaMeL）与密钥代填]]
