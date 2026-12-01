---
title: "现代 GPT 积木改造：RMSNorm、SwiGLU 与 RoPE 旋转位置编码"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - architecture
  - rmsnorm
  - swiglu
  - qk-norm
---

# 现代 GPT 积木改造：RMSNorm、SwiGLU 与 RoPE 旋转位置编码

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 从 2017 年原始 Transformer 到现代千亿基座，虽然宏观骨架未变，但每一处局部替换（Post-Norm → Pre-RMSNorm + QK-Norm、ReLU FFN → SwiGLU）都直接决定了百层深网能否免 Warmup 稳定收敛、免于 FP16/BF16 注意力溢出崩溃。

---

## 1. 核心写作提纲（待展开）

1. **Post-Norm vs Pre-Norm vs Sandwich/Peri-Norm 反向传播梯度范数推导**：为什么 Post-Norm 深层易梯度爆炸而 Pre-Norm 极深层会出现表征方差膨胀？
2. **LayerNorm → RMSNorm 访存收益算账**：省去均值中心化计算为何在 Memory-Bound 逐元素算子上带来 10%–30% 实测加速；**QK-Norm** 如何抑制大规模训练中的 Attention Logits 极端尖峰
3. **FFN → SwiGLU 门控线性单元**：双线性分支逐元素门控机制，以及为何中间维度从 $4d$ 调整为 $\frac{8}{3}d$（向上对齐 128/256 倍数以吃满 Tensor Core）以保持总参数量 $12d^2$ 不变

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Stanford CS336 — Transformer Architecture & Modern Ablations](https://stanford-cs336.github.io/)** — CS336 逐项对比归一化位置、RMSNorm 与激活函数的消融讲义
- **[Zhang & Sennrich (NeurIPS 2019) — Root Mean Square Layer Normalization (RMSNorm)](https://arxiv.org/abs/1910.07467)** — RMSNorm 原始论文
- **[Shazeer (Google, 2020) — GLU Variants Improve Transformer (SwiGLU)](https://arxiv.org/abs/2002.05202)** — 提出 SwiGLU 并完成等参数量替换对比的经典论文
- **[Grattafiori et al. (Meta, 2024) — The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783)** — 现代标准稠密 Decoder-only 基座架构工程设计范本

---

## 5. 关联知识节点

- **前置基础**：[[深入理解Normalization]]、[[详解Transformer架构]]
- **延伸阅读**：[[怎么让模型读百万字长文：RoPE外推与YaRN]]、[[大模型参数量与显存占用计算]]
