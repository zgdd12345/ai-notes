---
title: "别让 Agent 误删电脑或泄密：安全执行沙箱与 Git 工作树并行隔离"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - sandbox
  - security
  - microvm
  - git-worktree
  - anthropic
  - openai
---

# 别让 Agent 误删电脑或泄密：安全执行沙箱与 Git 工作树并行隔离

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 赋予智能体 Bash 与代码执行能力后，若没有操作系统与网络层硬隔离，一次错误命令或间接提示注入就可能删空宿主机或窃取私钥；而若每条命令都弹窗让用户审批，又会引发“审批疲劳（Approval Fatigue）”。沙箱隔离是实现安全自治的物理基石。

---

## 1. 核心写作提纲（待展开）

1. **四大隔离层级技术横评表**：OS 原生进程沙箱（macOS Seatbelt / Linux bubblewrap & seccomp）vs 容器（Docker / gVisor）vs 轻量微虚拟机（Firecracker / E2B / Kata）vs WebAssembly，对比启动延迟、内存开销与内核逃逸边界
2. **双维度纵深边界（Anthropic & OpenAI Codex 官方沙箱模型）**：文件系统写白名单（仅限当前工作目录）+ 网络出站代理隔离（默认断网或域名白名单代理注入凭证，根治外带泄露）
3. **多智能体并发代码隔离——Git Worktree 机制**：共享 `.git` 对象库零拷贝秒级拉起独立工作树分支，避免多个并行 Agent 互相踩踏工作区文件

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Claude Code Sandboxing: Making Claude Code More Secure and Autonomous](https://www.anthropic.com/research/claude-code-sandboxing)** — Anthropic 官方深度解析文件系统与网络双隔离如何减少 84% 权限弹窗同时阻断外带攻击
- **[Anthropic Engineering — How We Contain Claude](https://www.anthropic.com/research/how-we-contain-claude)** — Anthropic 关于不可信代码执行容器化与可信边界设计的工程复盘
- **[OpenAI Codex Docs — Sandboxing & Cloud Environments](https://learn.chatgpt.com/codex/sandboxing)** — OpenAI Codex 官方本地 OS 沙箱（Seatbelt/Landlock）与云端断网执行阶段隔离架构
- **[OpenAI Codex Docs — Git Worktrees for Parallel Agents](https://learn.chatgpt.com/codex/environments/git-worktrees)** — OpenAI 官方文档：利用 Git Worktree 实现多智能体并行开发互不干扰的工作区管理
- **[Claude Platform Docs — Code Execution Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool)** — Anthropic 托管安全容器执行环境的生命周期与资源配额说明

---

## 5. 关联知识节点

- **前置基础**：[[工具上千个、返回几万行怎么办：按需搜工具与写Python调工具（CodeAct）]]
- **延伸阅读**：[[危险操作怎么踩刹车：权限分级、自动安全审查与人工审批门控]]、[[怎么给Agent建安全防线：把指令和外部脏数据隔开（CaMeL）与密钥代填]]
