---
title: "给 KV 缓存瘦身：从多头注意力、GQA 到 DeepSeek MLA"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - attention
  - gqa
  - mla
  - deepseek
  - kv-cache
---

# 给 KV 缓存瘦身：从多头注意力、GQA 到 DeepSeek MLA

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 在自回归 Decode 阶段，吞吐量的头号杀手不是算力不够，而是每生成一个词都要把庞大的历史 KV Cache 从 HBM 显存搬进计算核（严重 Memory-Bound）。从 GQA 头间共享到 DeepSeek MLA 的低秩潜向量压缩与矩阵吸收，本质都是一场极致的**显存带宽保卫战**。

---

## 1. 核心写作提纲（待展开）

1. **定量显存账本对比表（以 70B 级模型、128K 上下文、BF16 为例）**：精确核算 MHA vs MQA vs GQA-8 vs MLA 的单 Token KV Cache 字节数与压缩倍率
2. **MHA → MQA → GQA 演进**：为什么 GQA 能在几乎零精度损失下砍掉 87.5% KV 显存且天然对齐张量并行（TP）切分度数？
3. **DeepSeek MLA（Multi-head Latent Attention）完整数学拆解**：低秩联合压缩 $c_t^{KV} = W^{DKV} h_t$、**矩阵吸收技巧（推理期消去解压矩阵避免显存回弹）**，以及为何必须设计**解耦 RoPE（Decoupled RoPE）**打破不可交换矩阵死结

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Ainslie et al. (EMNLP 2023) — GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)** — 分组查询注意力 GQA 原论文
- **[DeepSeek-AI (2024) — DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434)** — 首次提出 MLA 多头潜在注意力与解耦 RoPE 的原始技术报告
- **[DeepSeek-AI Official GitHub — FlashMLA](https://github.com/deepseek-ai/FlashMLA)** — DeepSeek 官方开源针对 Hopper GPU 深度优化的变长 KV 潜向量解码算子实现

---

## 5. 关联知识节点

- **前置基础**：[[多头注意力机制（Multi-Head Attention）]]、[[怎么让模型读百万字长文：RoPE外推与YaRN]]、[[矩阵的秩]]
- **延伸阅读**：[[为什么注意力老是爆显存：FlashAttention分块计算拆解]]、[[KV Cache与内存调度机制]]
