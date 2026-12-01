---
title: "为什么注意力老是爆显存：FlashAttention（1/2/3）分块计算拆解"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - flash-attention
  - cuda
  - triton
  - roofline
---

# 为什么注意力老是爆显存：FlashAttention（1/2/3）分块计算拆解

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 标准注意力慢且爆显存，不是因为 $O(N^2 d)$ 乘加次数太多，而是它把 $N \times N$ 的巨型中间矩阵 $S$ 和 $P$ 反复写回慢速 HBM 显存。FlashAttention 不改变任何数学结果（零近似），仅靠**分块 Tiling + 在线 Softmax 递推重标定**将中间计算全部锁在片上高速 SRAM 内完成。

---

## 1. 核心写作提纲（待展开）

1. **GPU 存储层次带宽鸿沟算账**：H100 HBM3e（~3.35 TB/s，80GB）vs 片上 SRAM（~30+ TB/s，每 SM 仅 256KB）——算清标准 Attention 的 $O(N^2)$ HBM 读写字节数
2. **核心数学基石——Online Softmax 递推公式无痛推导**：在没看完全行最大值前，如何边分块扫描边用 $\exp(m_{\text{old}} - m_{\text{new}})$ 动态修正累加分母与输出向量 $O$
3. **反向传播重计算（Recomputation）为何总耗时反而更快？**：少搬运 $N^2$ 矩阵省下的 HBM IO 时间远超多算一次矩阵乘的时间
4. **FA-1 → FA-2（调整 Q 外循环与 Warp 分工）→ FA-3（Hopper 异步 TMA + WGMMA 流水线与 FP8 低精度）演进脉络**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Stanford CS336 — Assignment 2: Systems & Triton FlashAttention Kernel](https://stanford-cs336.github.io/)** — 用 OpenAI Triton 亲手编写前反向 FlashAttention-2 算子的课程权威实验
- **[Dao et al. (NeurIPS 2022) — FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135)** — FlashAttention-1 奠基论文
- **[Dao (ICLR 2024) — FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning](https://arxiv.org/abs/2307.08691)** — FlashAttention-2 并行度与循环顺序优化原论文
- **[Shah et al. (NeurIPS 2024) — FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision](https://arxiv.org/abs/2407.08608)** — 针对 H100 Hopper 架构异步张量核心与 FP8 的 FlashAttention-3 论文

---

## 5. 关联知识节点

- **前置基础**：[[CUDA编程与GPU算力基础]]、[[对Transformer的核心理解]]
- **延伸阅读**：[[超长文本与MoE怎么切分：上下文并行（CP）与专家并行（EP）]]、[[看懂AI服务器硬件：英伟达（A-H-B卡）与国产昇腾等芯片对比]]
