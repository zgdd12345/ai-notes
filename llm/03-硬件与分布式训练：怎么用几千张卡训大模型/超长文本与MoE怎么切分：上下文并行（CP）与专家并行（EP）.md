---
title: "超长文本与 MoE 怎么切分：上下文并行（CP）与专家并行（EP）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - distributed-training
  - context-parallelism
  - ring-attention
  - expert-parallelism
  - deepep
---

# 超长文本与 MoE 怎么切分：上下文并行（CP）与专家并行（EP）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 当训练上下文扩至 128K–1M 时，单卡连单条样本的序列激活都放不下，必须引入**上下文并行（CP）**将同一序列切到多卡计算全局注意力；而当 MoE 拥有 256 个路由专家时，必须用**专家并行（EP）**把不同专家分摊到不同卡，并通过 `All-to-All` 动态分发/回收 Token。

---

## 1. 核心写作提纲（待展开）

1. **两大上下文并行路线对决（对比表 + 时序图）**：**Ring Attention**（固定注意力头，KV 块沿环拓扑点对点传递并与在线 Softmax 块计算重叠，注意因果三角掩码导致的负载不均与 Striped/ZigZag 对称切分修复！）vs **DeepSpeed-Ulysses**（通过两次轻量 `All-to-All` 在“序列切分”与“注意力头切分”之间转置，受限于总头数）
2. **混合 2D 上下文并行（USP：机内 Ulysses + 跨机 Ring Attention）**
3. **专家并行（EP）核心原语剖析**：Token `Dispatch`（路由分发）与 `Combine`（加权回收）双次 `All-to-All` 通信量核算、负载倾斜木桶效应及 **DeepSeek `DeepEP` NVLink+RDMA 异步低延迟通信核**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Liu et al. (ICLR 2024) — Ring Attention with Blockwise Transformers for Near-Infinite Context](https://arxiv.org/abs/2310.01889)** — 环状分块在线注意力通信计算重叠奠基论文
- **[Jacobs et al. (Microsoft, 2023) — DeepSpeed Ulysses: System Optimizations for Enabling Training of Extreme Long Sequence Transformer Models](https://arxiv.org/abs/2309.14509)** — 基于 All-to-All 序列-头转置的高效长序列并行方案
- **[DeepSeek-AI Official GitHub — DeepEP (Efficient Expert-Parallel Communication Library)](https://github.com/deepseek-ai/DeepEP)** — DeepSeek 官方开源面向 MoE 训练与推理的机内 NVLink + 跨机 RDMA 非对称域转发 All-to-All 通信库

---

## 5. 关联知识节点

- **前置基础**：[[为什么注意力老是爆显存：FlashAttention分块计算拆解]]、[[混合专家模型（MoE）：怎么做到总参数大、每次算得少]]
- **延伸阅读**：[[万卡集群实战：5D并行组合方案与掉卡容错]]、[[大规模线上推理架构：分块预填充、PD分离与多机专家并行]]
