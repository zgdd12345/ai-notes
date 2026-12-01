---
title: "教模型学会“慢思考”与自我检查：GRPO 与 DAPO 算法拆解"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - reasoning-llm
  - grpo
  - dapo
  - deepseek-r1
  - rlvr
---

# 教模型学会“慢思考”与自我检查：GRPO 与 DAPO 算法拆解

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 在长思维链（动辄 16K–64K Token）在线强化学习中，PPO 最大的包袱是要维护一个与策略模型同规模的 Critic 价值网络（显存直接翻倍，且超长序列价值估计极不准）。**GRPO（Group Relative Policy Optimization）** 刀法极准：对同一道题并行采样一组 $G$ 条回答，直接用组内奖励均值与标准差充当基线，彻底砍掉 Critic！

---

## 1. 核心写作提纲（待展开）

1. **显存与训练流对比图（PPO 四模型 vs GRPO 三模型/免 Critic）**
2. **GRPO 目标函数逐项解剖**：重要性采样比 $r_{i,t}(\theta)$、组内标准化优势 $\hat{A}_{i,t} = \frac{R_i - \text{mean}(R)}{\text{std}(R)}$，以及直接加在损失上的无偏非负 KL 散度估计器 $D_{\text{KL}} = \frac{\pi_{\text{ref}}}{\pi_\theta} - \log\frac{\pi_{\text{ref}}}{\pi_\theta} - 1$
3. **后继关键改进（Dr. GRPO & 字节 DAPO 四大手术）**：
   1. **长度偏置修复**：为何除以序列长度 $|o_i|$ 会导致错误回答越写越长、正确回答越压越短？（改为全局 Token 级归一化）；
   2. **Clip-Higher 解耦上下界裁剪**（防熵坍缩，给低概率反思词如 `Wait, let me recheck` 留出抬升空间）；
   3. **Dynamic Sampling 动态剔除全对/全错零梯度组**
4. **Aha Moment（自我怀疑、回溯验算等慢思考行为）在纯 RL 下的自然涌现条件分析**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Shao et al. / DeepSeek-AI (2024) — DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (GRPO Origin)](https://arxiv.org/abs/2402.03300)** — 首次提出 GRPO 算法的原始论文
- **[DeepSeek-AI (2025) — DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948)** — R1-Zero 纯 RL 慢思考涌现与四阶段完整后训练流水线
- **[Yu et al. (ByteDance Seed, 2025) — DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://arxiv.org/abs/2503.14476)** — 公开复现大规模推理 RL 的全部踩坑细节（Clip-Higher、动态采样、Token-level Loss、软超长惩罚）
- **[Liu et al. (Sea AI Lab, 2025) — Understanding R1-Zero-Like Training: A Critical Perspective (Dr. GRPO)](https://arxiv.org/abs/2503.20783)** — 从数学上剖析原始 GRPO 的长度偏置与难度偏置并给出极简无偏修正
- **[Sebastian Raschka — Build a Reasoning Model (From Scratch)](https://github.com/rasbt/reasoning-from-scratch)** — 从零手写可运行 RLVR 与 GRPO 推理模型训练循环的开源配套代码库

---

## 5. 关联知识节点

- **前置基础**：[[大模型的指令对齐与偏好优化概览]]、[[怎么给模型推理打分：结果奖励、步骤奖励（PRM）与硬验证（RLVR）]]
- **延伸阅读**：[[多想一会儿效果更好：测试时计算扩展与推理蒸馏]]、[[不止写提示词：怎么靠环境打分直接强化微调模型（OpenAI RFT入门）]]
