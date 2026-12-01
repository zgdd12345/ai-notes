---
title: "把重复状态分摊到多卡：从 DDP、DeepSpeed ZeRO 到 PyTorch FSDP"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - distributed-training
  - zero
  - fsdp
  - deepspeed
  - allgather
---

# 把重复状态分摊到多卡：从 DDP、DeepSpeed ZeRO 到 PyTorch FSDP

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 标准 DDP 在每张 GPU 上完整复制一份参数（$2\Psi$）、梯度（$2\Psi$）与 FP32 Adam 优化器状态（$12\Psi$）——64 张卡存了 64 份完全一模一样的冗余副本！ZeRO 与 FSDP 通过将这 $16\Psi$ 状态均匀切分到 $N_d$ 张卡上，在“计算前按需拼装、算完即刻释放”中用可控通信换取 $N_d$ 倍显存容量。

---

## 1. 核心写作提纲（待展开）

1. **DDP vs ZeRO-1（切优化器）vs ZeRO-2（+切梯度）vs ZeRO-3 / FSDP（+切模型参数）单卡显存公式与总通信量对比表**（算清为何 ZeRO-1/2 通信量与 DDP 完全持平为 $2\Psi$，而 ZeRO-3 增至 $3\Psi$）
2. **FSDP 前反向生命周期时序图（Mermaid）**：前向 `AllGather` 预取下一层参数（计算与通信双流重叠）→ 计算 → 释放非本分片权重 → 反向再次 `AllGather` + `ReduceScatter` 梯度归约分片
3. **ZeRO++ / Hybrid Sharding（HSDP：机内全分片 ZeRO-3 + 跨机仅做梯度同步）如何规避跨节点低带宽 IB/RoCE 瓶颈**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Hugging Face — The Ultra-Scale Playbook (Data Parallelism & ZeRO)](https://huggingface.co/spaces/nanotron/ultrascale-playbook)** — 动态图解 ZeRO Stage 1/2/3 通信原语拆解与重叠流水线
- **[Rajbhandari et al. (Microsoft, SC 2020) — ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](https://arxiv.org/abs/1910.02054)** — DeepSpeed ZeRO 零冗余优化器奠基论文
- **[PyTorch Official Tutorials — Getting Started with Fully Sharded Data Parallel (FSDP2 / DTensor)](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)** — PyTorch 官方基于 DTensor 的新一代 FSDP2 逐参数分片与通信预取指南

---

## 5. 关联知识节点

- **前置基础**：[[PyTorch分布式训练基础]]、[[先把单卡显存省到极致：激活重计算与融合交叉熵]]
- **延伸阅读**：[[一张卡装不下一层怎么办：张量并行（TP）与序列并行（SP）]]、[[万卡集群实战：5D并行组合方案与掉卡容错]]
