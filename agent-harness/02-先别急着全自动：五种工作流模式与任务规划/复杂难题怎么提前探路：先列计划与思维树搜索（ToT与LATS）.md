---
title: "复杂难题怎么提前探路：先列计划与思维树搜索（ToT / LATS）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - ai-agent
  - planning
  - tree-of-thoughts
  - mcts
  - lats
---

# 复杂难题怎么提前探路：先列计划与思维树搜索（ToT / LATS）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 单线贪心式 ReAct 一旦在早期步骤选错方向就会陷入局部死胡同。引入显式树搜索（BFS/DFS/MCTS）与外部环境状态回溯，使智能体具备多分支前瞻与错路剪枝能力，但必须严格核算状态不可逆与调用倍增代价。

---

## 1. 核心写作提纲（待展开）

1. **从线性轨迹（CoT/ReAct）到树状空间搜索（ToT / GoT）**：状态展开、启发式价值评估与剪枝策略
2. **语言智能体树搜索（LATS）闭环**：将蒙特卡洛树搜索（UCT 选择 → 扩展 → 环境模拟 → 价值回传）与外部工具反馈结合
3. **形式化验证器引导规划（Verifier-Guided Planning）**：编译器、求解器（SMT/Lean）或业务规则引擎作为零幻觉剪枝传感器
4. **工程边界警告**：外部世界不可逆副作用（发邮件/写库）下的树搜索禁忌，以及快照沙箱回滚成本账本

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Yao et al. (NeurIPS 2023) — Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601)** — ToT 思维树搜索奠基论文
- **[Zhou et al. (ICML 2024) — Language Agent Tree Search (LATS)](https://arxiv.org/abs/2310.04406)** — 统一推理、行动与蒙特卡洛树搜索规划的代表性框架
- **[UC Berkeley CS294-280 — Advanced Large Language Model Agents (Inference-Time Search)](https://agenticai-learning.org/)** — 伯克利高阶智能体课程关于推理时搜索与形式化验证的专题讲义
- **[OpenAI API Docs — Reasoning Best Practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices)** — 对比模型内置慢思考搜索与外部 Harness 级树搜索的职责边界

---

## 5. 关联知识节点

- **前置基础**：[[AI Agent核心架构：规划、工具、记忆与多智能体]]
- **延伸阅读**：[[多想一会儿效果更好：测试时计算扩展与推理蒸馏]]、[[Stop Hook与自验证闭环：Ralph Loop机制解析]]
