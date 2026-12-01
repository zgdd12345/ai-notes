---
title: "怎么给模型推理打分：结果奖励、步骤奖励（PRM）与代码数学硬验证（RLVR）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - alignment
  - reward-model
  - prm
  - rlvr
  - genrm
---

# 怎么给模型推理打分：结果奖励、步骤奖励（PRM）与代码数学硬验证（RLVR）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 强化学习的上限完全取决于奖励信号的防作弊能力（Goodhart 定律：一旦神经网络奖励模型存在漏洞，策略模型必将在几千步内学会钻空子刷高分即 Reward Hacking）。从神经网络打分转向编译器/符号求解器的**确定性可验证奖励（RLVR）**，正是引爆 o1 与 DeepSeek-R1 推理革命的点火器。

---

## 1. 核心写作提纲（待展开）

1. **四大奖励范式横向对比表**：标量偏好奖励模型（BT-ORM）vs 步级过程奖励模型（PRM：自动蒙特卡洛 Rollout 标注如 Math-Shepherd，及 DeepSeek-R1 复盘为何大规模在线训练中 PRM 仍易被 Hack）vs 生成式奖励模型（GenRM：先写推理判词再给分）vs **规则可验证奖励（RLVR：数学标准答案 AST 比对 / 代码测试沙箱 / 形式化证明）**
2. **如何把 RLVR 扩展到没有唯一标准答案的开放式写作与通用对话？**：基于实例级精细评分量表（Instance-specific Rubrics）与校验器组合

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Lightman et al. (OpenAI, ICLR 2024) — Let's Verify Step by Step](https://arxiv.org/abs/2305.20050)** — OpenAI 系统对比结果监督（ORM）与过程监督（PRM）并开源 PRM800K 的经典论文
- **[Lambert et al. (AllenAI, 2024) — Tulu 3: Pushing Frontiers in Open Language Model Post-Training (RLVR)](https://arxiv.org/abs/2411.15124)** — 正式命名并系统开源全套 SFT → DPO → RLVR 后训练配方的权威报告
- **[DeepSeek-AI (2025) — DeepSeek-R1 Technical Report (Unsuccessful Attempts: PRM & MCTS Discussion)](https://arxiv.org/abs/2501.12948)** — 极具工程价值的坦诚复盘：为何规则奖励（Accuracy + Format）在大规模推理强化中击败神经 PRM

---

## 5. 关联知识节点

- **前置基础**：[[大模型的指令对齐与偏好优化概览]]
- **延伸阅读**：[[教模型学会慢思考与自我检查：GRPO与DAPO算法拆解]]、[[多想一会儿效果更好：测试时计算扩展与推理蒸馏]]
