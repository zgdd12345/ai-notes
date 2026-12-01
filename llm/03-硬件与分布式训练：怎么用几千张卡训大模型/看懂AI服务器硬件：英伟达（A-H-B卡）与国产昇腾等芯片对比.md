---
title: "看懂 AI 服务器硬件：英伟达（A/H/B 卡）与国产昇腾等芯片核心指标对比"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - hardware
  - gpu
  - npu
  - nvidia
  - ascend
  - roofline
---

# 看懂 AI 服务器硬件：英伟达（A/H/B 卡）与国产昇腾等芯片核心指标对比

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 脱离硬件参数谈大模型训练与推理优化都是空中楼阁。选服务器与排布模型前必须盯死三个命门数字：**低比特峰值算力（TFLOPS）决定 Prefill 首字延迟，HBM 显存容量与带宽（TB/s）决定 Decode 生成速度上限，两者的比值（算术强度拐点）直接决定你的算子卡在计算墙还是内存墙**。

---

## 1. 核心写作提纲（待展开）

1. **NVIDIA 三代数据中心旗舰全景参数表**：Ampere（A100 / A800）→ Hopper（H100 / H800 / H200，引入 Transformer Engine 原生 FP8 与异步 TMA）→ Blackwell（B200 / GB200，双 Die 合封、原生 NVFP4 精度与 8 TB/s HBM3e）
2. **国产主流 AI 加速卡微架构与核心规格对标表**：**华为昇腾 Ascend 910B / 910C**（达芬奇架构 Cube 矩阵核 + Vector 向量核分离设计与内存层次）、**海光深算 DCU**（类 CUDA 生态兼容）、**寒武纪 MLU**、**摩尔线程 MTT** 等的精度支持（BF16 / INT8 / FP8）、HBM 容量与实测带宽对比
3. **手把手算清各卡 Roofline 拐点（Ops:Byte Ratio）**：例如 H100 BF16 拐点 $\approx 989 \text{ TFLOPS} / 3.35 \text{ TB/s} \approx 295 \text{ FLOPs/Byte}$，解释为何 Batch < 256 的线性层解码永远吃不满算力！

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[NVIDIA Hopper & Blackwell Architecture Official Whitepapers](https://resources.nvidia.com/en-us-hopper-architecture/nvidia-h100-tensor-c)** — NVIDIA 官方数据中心 GPU SM 微架构、第四/五代 Tensor Core、FP8/FP4 格式与 HBM 子系统白皮书
- **[华为昇腾社区官方文档 — Ascend C 算子开发与达芬奇 AI Core 硬件架构指南](https://www.hiascend.com/document)** — 昇腾官方详解 AI Core 内部 Cube / Vector / Scalar 计算单元与 Unified Buffer 片上存储流水线
- **[Stanford CS336 — Lecture on GPUs, Roofline Model & Systems](https://stanford-cs336.github.io/)** — 从大模型工程师视角讲透 GPU 微架构与算术强度的公开课讲义

---

## 5. 关联知识节点

- **前置基础**：[[CUDA编程与GPU算力基础]]、[[大模型参数量与显存占用计算]]
- **延伸阅读**：[[多张卡怎么连成一台超算：NVLink、昇腾超节点与RDMA网络]]、[[KV Cache与内存调度机制]]
