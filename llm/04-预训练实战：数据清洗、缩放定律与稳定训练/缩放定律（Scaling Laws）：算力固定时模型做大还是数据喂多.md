---
title: "缩放定律（Scaling Laws）：算力固定时，模型做大还是数据喂多？"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - scaling-laws
  - chinchilla
  - pre-training
---

# 缩放定律（Scaling Laws）：算力固定时，模型做大还是数据喂多？

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 在砸下数千万美元启动万卡预训练前，必须先在小模型上拟合并回答核心预算方程：给定总算力预算 $C \approx 6ND$，究竟该训一个“大而欠训”的模型，还是“小而多喂数据”的模型？而当把训练完上亿次线上推理成本算进总账单时，Chinchilla 最优比例又被彻底改写。

---

## 1. 核心写作提纲（待展开）

1. **幂律损失方程拆解**：$L(N, D) = E + \frac{A}{N^\alpha} + \frac{B}{D^\beta}$ 中不可约熵 $E$、参数幂指数与数据幂指数的物理意义
2. **Kaplan (2020) vs Chinchilla (2022) 为何得出不同配比结论？**：固定退火周期偏差校正与经典的“1B 参数配 20B Token”训练计算最优法则（Compute-Optimal）
3. **工业界真相——面向推理部署成本最优的 Over-training（Llama 3 / Qwen3：8B 模型喂 15T–36T Token！）**：训练一次性沉没成本 vs 全生命周期推理 FLOPs 账本算账
4. **数据墙（Data Wall）、重复 Epoch 边际收益衰减定律与 MoE 稀疏缩放定律**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Stanford CS336 — Assignment 3: Scaling Laws](https://stanford-cs336.github.io/)** — 基于小算力网格实验拟合 IsoFLOP 曲线并外推最优模型规模与学习率的实战讲义
- **[Kaplan et al. (OpenAI, 2020) — Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361)** — OpenAI 开创性揭示参数、数据、算力与交叉熵损失幂律关系的经典论文
- **[Hoffmann et al. (DeepMind, NeurIPS 2022) — Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/abs/2203.15556)** — 确立计算最优等比例扩展 $N$ 与 $D$ 的 Chinchilla 论文
- **[Sardana et al. (ICML 2024) — Beyond Chinchilla-Optimal: Accounting for Inference in Language Model Scaling Laws](https://arxiv.org/abs/2401.00448)** — 将线上推理总需求纳入联合优化目标，解释现代小模型超长 Over-training 的理论依据

---

## 5. 关联知识节点

- **前置基础**：[[大模型参数量与显存占用计算]]
- **延伸阅读**：[[万亿词预训练数据从哪来：网页清洗、MinHash去重与质量过滤]]、[[怎么防止训练中途崩掉：WSD学习率调度、超参迁移与FP8训练]]
