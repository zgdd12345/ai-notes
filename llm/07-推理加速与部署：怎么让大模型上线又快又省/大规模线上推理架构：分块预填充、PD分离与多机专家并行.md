---
title: "大规模线上推理架构：分块预填充、预填充与解码分离（PD 分离）及多机专家并行"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - inference
  - pd-disaggregation
  - chunked-prefill
  - expert-parallelism
  - dynamo
---

# 大规模线上推理架构：分块预填充、预填充与解码分离（PD 分离）及多机专家并行

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 传统同构推理实例把计算密集的 Prefill（吃算力、要低 TTFT）和访存密集的 Decode（吃显存带宽、要低且均匀的 TPOT）硬绑在同一组卡上，一个 64K 长提示词进来就会把同批所有正在吐字的请求卡顿数秒！**PD 分离 + 大规模跨节点专家并行（EP）**是 2025–2026 高吞吐推理集群的绝对标配。

---

## 1. 核心写作提纲（待展开）

1. **同构混跑干扰剖析与单机缓解方案——Chunked Prefill（分块预填充）**：把长输入切块与 Decode Token 拼在同一混合 Batch 中吃满算力同时控制单步耗时抖动
2. **Prefill-Decode（PD）分离式架构全景（Mermaid 图解）**：独立扩缩容 P 池（高算力比配小 TP）与 D 池（高显存带宽配大 Batch）、经由 RDMA 零拷贝高速传输 KV Cache（Mooncake / NIXL 传输层算账：为何 MLA 让 PD 分离 KV 传输带宽骤降 80%+！）
3. **DeepSeek-V3 大规模跨节点 EP 生产推理拆解**：Prefill 32 卡 vs Decode 144–320 卡超宽专家并行（每张卡仅常驻 1 个路由专家以凑够大计算 Batch，搭配双微批次计算-RDMA 通信完全重叠）

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Zhong et al. (OSDI 2024) — DistServe: Disaggregating Prefill and Decoding for Goodput-Optimized Large Language Model Serving](https://arxiv.org/abs/2401.09670)** — 系统论证 PD 分离消除两阶段干扰、成倍提升 SLA 有效吞吐（Goodput）的奠基论文
- **[Qin et al. (Kimi / Tsinghua, FAST 2025) — Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](https://arxiv.org/abs/2407.00079)** — 以分布式 KV Cache 存储池与 RDMA 调度为核心的生产级 PD 分离架构论文
- **[NVIDIA Official GitHub — NVIDIA Dynamo (Datacenter Scale Distributed Inference Framework)](https://github.com/ai-dynamo/dynamo)** — NVIDIA 官方开源面向 PD 分离、KV 感知智能路由与异步 NIXL 传输的数据中心级推理编排框架
- **[DeepSeek-AI Official Repo — DeepSeek-V3/R1 Inference System Overview](https://github.com/deepseek-ai/open-infra-index)** — DeepSeek 官方公开线上超高吞吐跨节点 EP + PD 分离生产推理架构全貌与利润率核算

---

## 5. 关联知识节点

- **前置基础**：[[KV Cache与内存调度机制]]、[[vLLM核心原理：PagedAttention与连续批处理]]、[[多张卡怎么连成一台超算：NVLink、昇腾超节点与RDMA网络]]
- **延伸阅读**：[[让吐字速度翻倍：投机解码（先猜后验）与JSON格式约束解码]]、[[主流大模型本地与服务端部署工具对比]]
