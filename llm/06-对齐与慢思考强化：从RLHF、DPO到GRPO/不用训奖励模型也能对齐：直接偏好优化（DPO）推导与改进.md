---
title: "不用训奖励模型也能对齐：直接偏好优化（DPO）一步步推导与改进"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - alignment
  - dpo
  - simpo
  - kto
  - preference-optimization
---

# 不用训奖励模型也能对齐：直接偏好优化（DPO）一步步推导与改进

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 经典 PPO-RLHF 需要同时在显存里塞下 Actor、Critic、Reward、Reference 四个大模型，极难调稳。Rafailov 等人发现带 KL 约束的最优策略与奖励函数之间存在**一一解析映射**，从而绕开显式奖励建模与在线采样，直接把强化学习对齐化简为一个二元交叉熵损失（DPO）——但也埋下了离线分布偏移与似然同时下降的反直觉隐患。

---

## 1. 核心写作提纲（待展开）

1. **无痛逐步数学推导**：从 KL 正则化 RL 目标 $\max_\pi \mathbb{E}[r(x,y)] - \beta D_{\text{KL}}(\pi \| \pi_{\text{ref}})$ 出发 → 导出最优解 $r(x,y) = \beta \log \frac{\pi^*(y|x)}{\pi_{\text{ref}}(y|x)} + \beta \log Z(x)$ → 代入 Bradley-Terry 成对偏好模型完美消去配分函数 $Z(x)$ 得到 DPO 损失！
2. **梯度场物理直觉**：DPO 损失梯度如何按“隐式奖励排错程度”自动给正负样本加权？
3. **DPO 的三大工程痛点与变体对策对比表**：易过拟合极端确定偏好（**IPO** 平方损失修正）· 必须成对标注成本高（**KTO** 前景理论单样本好/坏对齐）· 序列长度偏置且仍需存 Reference 模型（**SimPO** 长度平均对数似然 + 目标间隔 / **ORPO** 单阶段合入 SFT）
4. **为什么在竞赛数学与复杂代码上，离线 DPO 最终仍输给了在线 RL（GRPO）？**（Off-policy 分布偏移与好坏对数概率同步下跌现象）

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Rafailov et al. (Stanford, NeurIPS 2023) — Direct Preference Optimization: Your Language Model is Secretly a Reward Model (DPO)](https://arxiv.org/abs/2305.18290)** — DPO 原始奠基论文，推导极其清晰优雅
- **[OpenAI API Docs — Direct Preference Optimization (DPO) Fine-Tuning Guide](https://developers.openai.com/api/docs/guides/direct-preference-optimization)** — OpenAI 官方关于偏好对构造、`beta` 系数调优与防止对齐税的实践指南
- **[Meng et al. (NeurIPS 2024) — SimPO: Simple Preference Optimization with a Reference-Free Reward](https://arxiv.org/abs/2405.14734)** — 消除 Reference 模型显存开销并对齐生成期长度归一化指标的代表性变体
- **[Hugging Face TRL Docs — DPOTrainer & Preference Tuning](https://huggingface.co/docs/trl/dpo_trainer)** — HF TRL 库中 DPO / IPO / KTO / ORPO 全系列损失函数标准实现与超参参考

---

## 5. 关联知识节点

- **前置基础**：[[大模型的指令对齐与偏好优化概览]]、[[熵与交叉熵]]
- **延伸阅读**：[[怎么给模型推理打分：结果奖励、步骤奖励（PRM）与硬验证（RLVR）]]、[[教模型学会慢思考与自我检查：GRPO与DAPO算法拆解]]
