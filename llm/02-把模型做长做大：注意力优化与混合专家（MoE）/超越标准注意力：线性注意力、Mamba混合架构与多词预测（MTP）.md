---
title: "超越标准注意力：线性注意力、Mamba 混合架构与多词预测（MTP）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - linear-attention
  - mamba
  - hybrid-architecture
  - mtp
---

# 超越标准注意力：线性注意力、Mamba 混合架构与多词预测（MTP）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 纯线性注意力与状态空间模型（SSM）虽然推理显存恒定 $O(1)$、预填充复杂度 $O(N)$，但把无限长历史硬塞进固定大小的隐状态矩阵必然导致“大海捞针精确检索”能力弱于全注意力。**3:1 比例交织的“线性注意力 + 全注意力”混合基座**成了超长上下文的新最优解。

---

## 1. 核心写作提纲（待展开）

1. **Softmax 注意力去核化（Linear Attention）与循环 RNN 形式的对偶性推导**：矩阵乘法结合律 $(Q K^\top)V = Q(K^\top V)$ 如何将时间复杂度从 $O(N^2 d)$ 变为 $O(N d^2)$
2. **从 Mamba 选择性状态空间（SSD 二元性）到 Gated DeltaNet（门控增量法则擦写记忆）**：克服固定容量键值记忆覆盖冲突
3. **现代混合基座设计（如 Qwen3-Next / Jamba / MiniMax）**：为何每隔 3–7 层线性层穿插 1 层全注意力（GQA/MLA）能兼得恒定小 KV Cache 与 100% 精确召回？
4. **多 Token 预测（MTP, Multi-Token Prediction）双收益拆解**：训练期强化局部规划监督信号 + 推理期充当原生自投机草稿头（加速 ~1.8x）

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Dao & Gu (ICML 2024) — Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality (Mamba-2)](https://arxiv.org/abs/2405.21060)** — 揭示结构化状态空间模型与掩码线性注意力严格数学对偶性的里程碑论文
- **[Yang et al. (ICLR 2025) — Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464)** — 结合门控遗忘与 Delta 纠错更新法则的现代混合架构核心层原论文
- **[DeepSeek-AI (2024) — DeepSeek-V3 Technical Report (Multi-Token Prediction Section)](https://arxiv.org/abs/2412.19437)** — 因果链式 MTP 模块设计与推理投机解码复用详解

---

## 5. 关联知识节点

- **前置基础**：[[长短期记忆网络（LSTM）]]、[[给KV缓存瘦身：从多头注意力、GQA到DeepSeek MLA]]
- **延伸阅读**：[[GLM-5.2：面向长程任务的稀疏注意力与MoE架构]]、[[让吐字速度翻倍：投机解码（先猜后验）与JSON格式约束解码]]
