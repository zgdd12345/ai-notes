---
title: "怎么防止训练中途崩掉：WSD 学习率调度、μP 超参迁移与 FP8 训练"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - pre-training
  - wsd-scheduler
  - mup
  - fp8
  - deepseek-v3
---

# 怎么防止训练中途崩掉：WSD 学习率调度、μP 超参迁移与 FP8 训练

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 万卡集群跑一个月预训练，最可怕的噩梦莫过于训到第 20 天突然出现不可恢复的 Loss Spike（损失尖峰爆炸），或者小模型调好的最优学习率放大到千亿模型直接发散。本节拆解现代大模型实现“零回滚稳定收敛”与“FP8 翻倍算力”的四大工程武器。

---

## 1. 核心写作提纲（待展开）

1. **学习率调度器演进：Cosine Decay（必须预先锁死总步数）→ WSD（Warmup-Stable-Decay 梯形调度）**：为何 WSD 允许恒定学习率持续训练并在任意检查点随时分叉快速退火？
2. **最大更新参数化（$\mu$P, Maximal Update Parametrization）直觉**：按层宽度 $d$ 缩放初始化与各层学习率，让 100M 代理模型搜出的最优超参零样本直接迁移至 100B 主模型
3. **Loss Spike 成因剖析与防线**：嵌入层梯度突变、注意力 Logits 溢出（QK-Norm + Z-Loss）与全局梯度范数裁剪（Grad Clip = 1.0）
4. **DeepSeek-V3 原生 FP8 混合精度训练架构**：E4M3 动态范围局限、激活离群值挑战与 **1×128 Tile（激活）/ 128×128 Block（权重）细粒度在线缩放 + 高精度累加**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Hu et al. (2024) — MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies (WSD Scheduler)](https://arxiv.org/abs/2404.06395)** — 系统验证 WSD（Warmup-Stable-Decay）调度器及其退火阶段特性的代表论文
- **[Yang et al. (Microsoft & OpenAI, 2022) — Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer (μP)](https://arxiv.org/abs/2203.03466)** — 跨模型宽度零样本超参迁移理论 μP 原论文
- **[DeepSeek-AI (2024) — DeepSeek-V3 Technical Report (Section 3.3: FP8 Mixed Precision Training)](https://arxiv.org/abs/2412.19437)** — 首次在超大规模 MoE 基座上验证细粒度 FP8 混合精度预训练无损收敛的工程蓝本
- **[DeepSeek-AI Official GitHub — DeepGEMM (Clean and Efficient FP8 GEMM Kernels)](https://github.com/deepseek-ai/DeepGEMM)** — DeepSeek 官方开源细粒度缩放 FP8 矩阵乘 CUDA 算子库

---

## 5. 关联知识节点

- **前置基础**：[[Batch Size与学习率的关系]]、[[现代GPT积木改造：RMSNorm、SwiGLU与RoPE位置编码]]
- **延伸阅读**：[[分阶段喂数据：退火提纯、长文扩窗、代码填空（FIM）与继续预训练]]、[[看懂AI服务器硬件：英伟达（A-H-B卡）与国产昇腾等芯片对比]]
