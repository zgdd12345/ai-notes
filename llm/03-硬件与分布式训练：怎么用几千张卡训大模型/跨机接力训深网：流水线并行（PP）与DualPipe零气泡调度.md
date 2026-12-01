---
title: "跨机接力训深网：流水线并行（PP：1F1B 到 DualPipe 零气泡调度）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - distributed-training
  - pipeline-parallelism
  - 1f1b
  - dualpipe
  - deepseek-v3
---

# 跨机接力训深网：流水线并行（PP：1F1B 到 DualPipe 零气泡调度）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 跨机网络带宽远低于机内 NVLink，无法承受 TP 的高频全量同步；按层纵向切分的流水线并行（PP）跨机只需点对点传输边界单层激活值，但朴素串行切分会让 $(P-1)/P$ 的卡都在干等（流水线气泡 Bubble）。现代 PP 的全部艺术就是用微批次交错与算子拆分把气泡挤干到接近零。

---

## 1. 核心写作提纲（待展开）

1. **朴素层切分空闲率灾难 → GPipe 微批次切分（气泡率 $\frac{P-1}{M + P - 1}$，但峰值需存全部 $M$ 个微批次激活）**
2. **1F1B（One-Forward-One-Backward）调度时序图**：让早期微批次尽早进入反向传播释放激活显存，将峰值激活严格封顶在 $P$ 份而非 $M$ 份
3. **Interleaved 1F1B（虚拟流水线阶段 $v$）与 Zero-Bubble PP（将反向拆解为对输入的梯度 $B$ 与对权重的梯度 $W$，用无依赖的 $W$ 填平气泡槽位）**
4. **DeepSeek-V3 `DualPipe` 双向流水线精解**：两端同时对向喂入微批次，在消除流水线气泡的同时将 MoE 跨节点 All-to-All 专家通信彻底隐藏在计算块背后

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[DeepSeek-AI Official GitHub — DualPipe (Bidirectional Pipeline Parallelism)](https://github.com/deepseek-ai/DualPipe)** — DeepSeek 官方开源双向流水线调度算法实现与气泡/显存对比公式
- **[Qi et al. (Sea AI Lab, ICLR 2024) — Zero Bubble Pipeline Parallelism](https://arxiv.org/abs/2401.10241)** — 揭示反向传播拆分为 B 与 W 两步以达成理论零气泡流水线的关键论文
- **[Narayanan et al. (SC 2021) — Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473)** — 1F1B 与 Interleaved 交织流水线调度经典论文

---

## 5. 关联知识节点

- **前置基础**：[[一张卡装不下一层怎么办：张量并行（TP）与序列并行（SP）]]
- **延伸阅读**：[[超长文本与MoE怎么切分：上下文并行（CP）与专家并行（EP）]]、[[万卡集群实战：5D并行组合方案与掉卡容错]]
