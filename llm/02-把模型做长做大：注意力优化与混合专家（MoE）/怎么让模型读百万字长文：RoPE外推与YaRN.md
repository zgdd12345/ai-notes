---
title: "怎么让模型读百万字长文：RoPE 位置编码外推与 YaRN"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - rope
  - long-context
  - yarn
  - positional-encoding
---

# 怎么让模型读百万字长文：RoPE 位置编码外推与 YaRN

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 理想的位置编码希望**通过绝对位置的方式对每个 Q、K 独立注入信息（兼容 KV Cache 缓存），同时让内积结果纯粹只依赖相对距离 $m - n$**。苏剑林提出的 RoPE 用复平面二维旋转优雅地求出了这一方程的解析解，而 YaRN 则在频域上解锁了百万长窗口外推。

---

## 1. 核心写作提纲（待展开）

1. **从函数方程 $\langle f_q(x_m, m), f_k(x_n, n) \rangle = g(x_m, x_n, m-n)$ 一步步推导出二维复数旋转与高维分块对角旋转矩阵**
2. **波长频谱直觉（时钟指针类比）**：低维高频分量（秒针，分辨局部词序）vs 高维低频分量（时针，捕捉长程跨度）与远程衰减特性
3. **为什么直接超长外推会困惑度爆炸？三大频域改造对比表**：线性位置插值（PI：高频局部模糊）→ NTK-aware 基频缩放（`rope_theta` 从 10k 扩至 1M+）→ **YaRN（按波长分段插值 + 注意力熵温度修正）**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Su et al. (2021) — RoFormer: Enhanced Transformer with Rotary Position Embedding (RoPE)](https://arxiv.org/abs/2104.09864)** — 旋转位置编码 RoPE 原始论文
- **[苏剑林（科学空间）— Transformer 升级之路：2、博采众长的旋转式位置编码](https://kexue.fm/archives/8265)** — 原作者极具启发性的复数推导与远程衰减直觉原文
- **[Peng et al. (ICLR 2024) — YaRN: Efficient Context Window Extension of Large Language Models](https://arxiv.org/abs/2309.00071)** — 结合 NTK 分段频域缩放与注意力温度系数的现代长上下文扩展标准方案

---

## 5. 关联知识节点

- **前置基础**：[[Transformer位置编码]]、[[多头注意力机制（Multi-Head Attention）]]
- **延伸阅读**：[[给KV缓存瘦身：从多头注意力、GQA到DeepSeek MLA]]、[[视觉语言大模型（VLM）怎么搭：看清高清大图与多维位置编码]]
