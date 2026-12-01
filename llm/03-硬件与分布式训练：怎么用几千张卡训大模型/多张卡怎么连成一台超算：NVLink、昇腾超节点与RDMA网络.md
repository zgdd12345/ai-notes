---
title: "多张卡怎么连成一台超算：NVLink、昇腾 HCCS 超节点与 RDMA 网络"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - hardware
  - nvlink
  - hccs
  - rdma
  - cann
  - mindie
---

# 多张卡怎么连成一台超算：NVLink、昇腾 HCCS 超节点与 RDMA 网络

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 单卡装不下千亿模型时，多卡与多机就通过三级血管连成一台超级计算机：**卡间直连超节点总线（Scale-Up：数百 GB/s）**与**跨机柜 RDMA 网络（Scale-Out：数十 GB/s）**存在近十倍的带宽断层；而在国产化落地中，算子编译栈与推理引擎生态的适配成熟度往往比纸面峰值算力更决定最终吞吐。

---

## 1. 核心写作提纲（待展开）

1. **机内与超节点 Scale-Up 互联演进对比**：PCIe Gen5 瓶颈（64 GB/s 双向）→ NVLink 4/5 + NVSwitch 全互联（GB200 NVL72 72 卡超节点统一高带宽域）vs **华为昇腾 HCCS 总线与 CloudMatrix 384 超节点全对等互联架构**（以大超节点高带宽弥补单芯片制程约束的设计哲学）
2. **跨节点 Scale-Out 高性能网络对比**：InfiniBand（NDR 400G / XDR 800G 硬件无损流控与自适应路由）vs RoCEv2 以太网 RDMA（PFC 死锁防范、ECN 拥塞控制与轨道优化胖树拓扑 Rail-Optimized Fat-Tree）
3. **软件栈全层映射对比图**：`CUDA → cuBLAS/CUTLASS → NCCL → Triton → vLLM / TensorRT-LLM` vs **`CANN → Ascend C / ATB → HCCL → Triton-Ascend → MindIE / vLLM-Ascend`** 迁移适配实战要点

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[NVIDIA Official Docs — NVLink, NVSwitch & GB200 NVL72 Architecture](https://www.nvidia.com/en-us/data-center/nvlink/)** — NVIDIA 官方机内全互联与 72 卡超节点架构规格说明
- **[vLLM Ascend Official GitHub & Documentation](https://github.com/vllm-project/vllm-ascend)** — vLLM 官方社区维护的昇腾 NPU 硬件后端插件架构、算子图编译与多机 EP 部署指南
- **[华为昇腾官方文档 — MindIE（Mind Inference Engine）与 CANN 开发文档](https://www.hiascend.com/software/mindie)** — 昇腾原生大模型推理加速引擎（含 PD 分离、大 EP 并行与量化加速）官方文档

---

## 5. 关联知识节点

- **前置基础**：[[看懂AI服务器硬件：英伟达（A-H-B卡）与国产昇腾等芯片对比]]、[[PyTorch分布式训练基础]]
- **延伸阅读**：[[大规模线上推理架构：分块预填充、PD分离与多机专家并行]]、[[万卡集群实战：5D并行组合方案与掉卡容错]]
