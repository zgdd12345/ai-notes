---
title: "教模型自己在思考中学会查资料：Search-R1 与外部结果掩码技巧"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - agentic-rl
  - search-r1
  - rag
  - grpo
  - ppo
---

# 教模型自己在思考中学会查资料：Search-R1 与外部结果掩码技巧

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 传统 Agentic RAG 用硬编码提示词规定搜索流程；Search-R1 通过端到端强化学习，让模型自己在 `<think>` 过程中体悟“自身参数知识够不够、何时该发起 `<search>`、搜不到时如何改写关键词再搜”，其中的生死了穴是**检索返回文档的损失掩码（Retrieved Token Masking）**。

---

## 1. 核心写作提纲（待展开）

1. **交织生成与环境交互 Rollout 状态机**：`<think> → <search>query</search> → <information>docs</information> → <think> → ... → <answer>`
2. **核心数学细节——为什么必须对 `<information>` 环境返回块做 Loss Masking？**：环境文档由外部搜索引擎生成而非当前策略采样，若纳入策略梯度对数似然与 KL 项会导致严重方差爆炸与训练崩溃
3. **结果奖励（Exact Match / F1）vs 检索次数惩罚与格式合规奖励的配比陷阱（防刷搜索次数或拒不搜索）**

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Jin et al. (2025) — Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://arxiv.org/abs/2503.09516)** — Search-R1 原论文：系统验证多轮搜索强化学习与 Retrieved Token Masking 关键机制
- **[Search-R1 Official GitHub Repository (built on veRL)](https://github.com/PeterGriffinJin/Search-R1)** — 基于 veRL 的多轮检索交互采样与 PPO/GRPO 训练开源代码实现

---

## 5. 关联知识节点

- **前置基础**：[[不止写提示词：怎么靠环境打分直接强化微调模型（OpenAI RFT入门）]]、[[高级RAG与Agentic RAG检索策略]]
- **延伸阅读**：[[在真实代码仓库里跑单元测试训模型：SWE-RL原理拆解]]、[[深度调研Agent（Deep Research）：怎么自动多轮查证写出带引用的长报告]]
