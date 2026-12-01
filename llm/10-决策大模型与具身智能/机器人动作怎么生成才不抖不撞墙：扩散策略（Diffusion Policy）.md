---
title: "机器人动作怎么生成才不抖不撞墙：扩散策略（Diffusion Policy）与流匹配"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - decision-model
  - diffusion-policy
  - flow-matching
  - robotics
  - dppo
---

# 机器人动作怎么生成才不抖不撞墙：扩散策略（Diffusion Policy）与流匹配

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 人类演示推箱子绕过柱子时，一半轨迹从左边绕、一半从右边绕；如果用传统均方误差（MSE）或单峰高斯策略网络去拟合，模型算出的“左边+右边平均值”就是**笔直撞上正中间的柱子**！**Diffusion Policy 与流匹配动作块（Action Chunking）**通过建模任意多峰条件动作分布，彻底统治了现代连续控制与具身小脑。

---

## 1. 核心写作提纲（待展开）

1. **连续控制三大历史痛点几何图解**：多峰动作分布均值坍缩、单步高频预测累积抖动、高维关节空间能量函数难归一化
2. **Diffusion Policy & Action Chunking（一次预测未来 $H=16$ 步连续动作轨迹块、执行前 $k=8$ 步滚动重规划）架构拆解**：视觉条件注入（FiLM / Cross-Attention DiT）与时间平滑集成
3. **实时高频控制加速（50Hz+ 机械臂控制预算 <20ms）**：从 DDIM 10 步去噪转向 **Flow Matching（流匹配单步/几步积分）**
4. **模仿学习天花板突破——扩散策略强化学习微调（DPPO）**：将多步去噪链构建为两层马尔可夫决策过程，在保持动作处于合法流形上的同时通过策略梯度超越人类次优演示

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Chi et al. (Columbia & Toyota Research, RSS 2023 / IJRR) — Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137)** — 现代表征具身操作控制领域的统治级算法 Diffusion Policy 原论文与官网代码库
- **[Zhao et al. (Stanford, RSS 2023) — Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ACT / Action Chunking)](https://arxiv.org/abs/2304.13705)** — 提出动作分块预测（Action Chunking）与时序指数加权融合消除控制抖动的经典工作
- **[Ren et al. (Princeton, ICLR 2025) — Diffusion Policy Policy Optimization (DPPO)](https://arxiv.org/abs/2409.00588)** — 对扩散连续控制策略进行高效稳定强化学习微调的代表性算法

---

## 5. 关联知识节点

- **前置基础**：[[把强化学习当成语言序列来预测：Decision Transformer]]
- **延伸阅读**：[[让大模型操控机器人：视觉-语言-动作大模型（VLA）与脑内预演]]
