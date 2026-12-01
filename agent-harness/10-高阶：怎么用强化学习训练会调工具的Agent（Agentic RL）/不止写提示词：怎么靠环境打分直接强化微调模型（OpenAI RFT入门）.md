---
title: "不止写提示词：怎么靠环境打分直接强化微调模型（OpenAI RFT 入门）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - agentic-rl
  - post-training
  - rft
  - openai
  - deepseek
---

# 不止写提示词：怎么靠环境打分直接强化微调模型（OpenAI RFT 入门）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 仅靠人工编写或强模型蒸馏的静态单轮工具调用 SFT 数据，教不会模型在陌生报错面前“换思路重试”。Agentic Post-Training 将整个多轮“思考-调工具-看报错-修正”循环视为马尔可夫决策过程（MDP），在真实环境反馈中用强化学习直接打磨端到端策略。

---

## 1. 核心写作提纲（待展开）

1. **三代工具能力训练演进对比**：单轮格式 SFT → 拒绝采样轨迹蒸馏（Rejection Sampling / STaR）→ 在线多轮环境强化学习（Agentic RL / RFT）
2. **OpenAI Reinforcement Fine-Tuning（RFT）官方机制拆解**：无需海量专家标准轨迹，仅凭几十至数百道高难度样本 + 自定义多维可编程评分器（Graders）激发垂直领域推理与工具规划
3. **多轮轨迹损失计算细节**：哪些 Token 参与梯度更新（模型生成的 `<think>` 与 `tool_call`），哪些必须屏蔽（System Prompt 与环境返回的外部观察文本）

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI API Docs — Model Optimization & Reinforcement Fine-Tuning (RFT)](https://developers.openai.com/api/docs/guides/model-optimization)** — OpenAI 官方模型优化全景：提示工程、SFT、DPO 与 RFT 强化微调的适用条件与数据准备
- **[OpenAI API Docs — Graders for Evaluation and RFT](https://developers.openai.com/api/docs/guides/graders)** — OpenAI 官方详解用于评测与强化微调的字符串、Python 代码与模型裁判组合评分器
- **[DeepSeek-AI (2025) — DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948)** — 大规模纯强化学习与多阶段后训练管线激发慢思考与自我验证能力的里程碑论文
- **[UC Berkeley CS294-280 — Post-Training Verifiable Agents](https://agenticai-learning.org/)** — 伯克利可验证智能体后训练公开课专题

---

## 5. 关联知识节点

- **前置基础**：[[教模型学会慢思考与自我检查：GRPO与DAPO算法拆解]]、[[让模型稳定吐出JSON并调用第一个工具（Function Calling）]]
- **延伸阅读**：[[教模型自己在思考中学会查资料：Search-R1与外部结果掩码技巧]]、[[在真实代码仓库里跑单元测试训模型：SWE-RL原理拆解]]
