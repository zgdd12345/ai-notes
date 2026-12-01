---
title: "一张卡装不下一层怎么办：张量并行（TP）与序列并行（SP）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - distributed-training
  - tensor-parallelism
  - sequence-parallelism
  - megatron-lm
  - nvlink
---

# 一张卡装不下一层怎么办：张量并行（TP）与序列并行（SP）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 当单层矩阵太大或激活显存连 ZeRO-3 都压不住时，就必须把**同一个矩阵乘法切到多张卡上协同算**。Megatron-LM 最精妙的设计在于“第一层按列切、第二层紧接着按行切”，巧妙消掉了中间激活函数后的同步通信，把每块 FFN/Attention 的同步次数压到极致！

---

## 1. 核心写作提纲（待展开）

1. **MLP 块 Column-Parallel + Row-Parallel 矩阵分块乘法推导（Shape 全程追踪）**：为何 GeLU/SwiGLU 非线性激活在按列切分后可直接本地逐元素计算，无需通信，直到按行切分输出才做一次 `AllReduce`？
2. **多头/分组查询注意力（MHA / GQA）按头切分映射规则**（为何 GQA 的 KV 头数必须能被 TP 度数整除）
3. **序列并行（Sequence Parallelism, SP）**：将原本 TP 未切分的 LayerNorm / Dropout / 残差流在序列维度切分，并将 `AllReduce` 等价拆解为 `ReduceScatter + AllGather`（零额外通信量砍掉残余激活冗余！）
4. **工程死线——为什么 TP 度数原则上绝不跨节点（通常锁死 $\text{TP} \le 8$ 走机内 NVLink/HCCS）？**：逐层阻塞同步延迟与算术强度临界点核算

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Shoeybi et al. (NVIDIA, 2019) — Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053)** — 提出 Transformer 行列配对张量并行（TP）的开山之作
- **[NVIDIA Official Docs — Megatron-Core Developer Guide (Parallelism Strategies)](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)** — NVIDIA 官方工业级分布式大模型训练框架 Megatron-Core 并行原语文档
- **[Hugging Face — The Ultra-Scale Playbook (Tensor & Sequence Parallelism)](https://huggingface.co/spaces/nanotron/ultrascale-playbook)** — 图解 TP 与 SP 结合后的完整前反向通信算子轨迹

---

## 5. 关联知识节点

- **前置基础**：[[把重复状态分摊到多卡：从DDP、DeepSpeed ZeRO到FSDP]]、[[给KV缓存瘦身：从多头注意力、GQA到DeepSeek MLA]]
- **延伸阅读**：[[跨机接力训深网：流水线并行（PP）与DualPipe零气泡调度]]、[[多张卡怎么连成一台超算：NVLink、昇腾超节点与RDMA网络]]
