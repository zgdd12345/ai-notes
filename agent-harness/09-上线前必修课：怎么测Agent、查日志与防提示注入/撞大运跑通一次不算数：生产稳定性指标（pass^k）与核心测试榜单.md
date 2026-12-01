---
title: "撞大运跑通一次不算数：生产稳定性指标（pass^k）与核心测试榜单"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - agent-evals
  - pass-at-k
  - swe-bench
  - tau-bench
  - gaia
---

# 撞大运跑通一次不算数：生产稳定性指标（pass^k）与核心测试榜单

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 科研刷榜看 `pass@k`（试 $k$ 次只要撞对 1 次就算成功），而企业生产客服或金融操作看的是 **`pass^k`**（连续跑 $k$ 次必须每一次都稳定合规成功）！单次成功率 80% 的智能体在 `pass^5` 下可靠性仅剩 $0.8^5 = 32.8\%$。

---

## 1. 核心写作提纲（待展开）

1. **数学定义与业务含义对比**：`pass@k`（探索潜力上限，适用编码候选生成）vs `pass^k`（生产确定性下限，适用面向客户的自动化执行）随 $k$ 增长的分叉曲线
2. **五大黄金基准全景对标表**：SWE-bench Verified（软件工程）、$\tau$-bench（多轮对话+工具+业务规则一致性）、GAIA（多步现实助手）、OSWorld（桌面跨端 GUI）、BrowseComp（深层网页考证）
3. **成本-延迟-准确率帕累托前沿评估**：拒绝不计 Token 成本与超时率的单维准确率比较

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Demystifying Evals for AI Agents (`pass@k` vs `pass^k`)](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)** — 详解 `pass@k` 与 `pass^k` 在智能体产品化决策中的核心区别
- **[Yao et al. (2024) — τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045)** — 首次提出 `pass^k` 一致性指标并评测动态用户交互+业务政策遵守能力的经典基准
- **[Mialon et al. (ICLR 2024) — GAIA: A Benchmark for General AI Assistants](https://arxiv.org/abs/2311.12983)** — 通用智能体多模态多工具现实任务评测基准
- **[Anthropic Engineering — AI-Resistant Technical Evaluations](https://www.anthropic.com/research/AI-resistant-technical-evaluations)** — 关于基准饱和与构建贴近真实工程复杂度评测的前沿思考

---

## 5. 关联知识节点

- **前置基础**：[[解题路径有十种怎么自动打分：大厂官方评测方法与三类评分器]]
- **延伸阅读**：[[线上跑死循环了怎么抓现场：全链路日志追踪（Tracing）与故障排障]]
