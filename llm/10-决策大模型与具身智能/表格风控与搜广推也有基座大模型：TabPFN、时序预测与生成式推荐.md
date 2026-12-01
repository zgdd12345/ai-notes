---
title: "表格风控与搜广推也有基座大模型：TabPFN、时序预测与生成式推荐"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - decision-model
  - tabpfn
  - time-series
  - generative-recommendation
  - tabular-dl
---

# 表格风控与搜广推也有基座大模型：TabPFN、时序预测与生成式推荐

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 过去十年深度学习横扫图像与文本，唯独在企业最赚钱的**结构化表格风控、高频时序预测与搜广推**战场上长期被 XGBoost 压制。2024–2026 年，通过抛弃文本分词、针对表格行列交换不变性、连续时间 Patch 与用户超长行为序列定制专属预训练架构，非文本决策基础模型终于实现了零样本超越与范式重构。

---

## 1. 核心写作提纲（待展开）

1. **表格基础模型革命——TabPFN v2（*Nature* 2025）深度拆解**：为什么在亿级人工合成结构化因果模型（SCM）上离线预训练后，推理时只需把几千行训练表作为上下文喂进去做**一次前向传播（无需梯度下降调参！）**，就能近似精确后验预测分布并在中小表格上击败精调数小时的 CatBoost/XGBoost？以及双维行列双向注意力机制与大规模表格局限边界
2. **零样本时序预测基座（TimesFM / Chronos）**：连续时间序列分块嵌入（Time-Patching）vs 均值缩放量化分词，单模型跨金融、电力、供应链零样本外推
3. **从传统判别式 CTR 打分漏斗走向生成式推荐决策（Meta HSTU 万亿参数序列换算器）**：将特征与用户点击/购买动作拉平为统一时间序列，验证推荐系统上的 Scaling Law

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Hollmann, Müller, Hutter et al. (Nature 2025) — Accurate Predictions on Small Data with a Tabular Foundation Model (TabPFN v2)](https://www.nature.com/articles/s41586-024-08328-6)** — 发表于《Nature》正刊的表格基础模型里程碑工作（开源仓库：`PriorLabs/TabPFN`）
- **[Das et al. (Google Research, ICML 2024) — A Decoder-Only Foundation Model for Time-Series Forecasting (TimesFM)](https://arxiv.org/abs/2310.10688)** — Google 开源基于实值 Patch 解码器的通用零样本时序预测基座论文与代码
- **[Zhai et al. (Meta, ICML 2024) — Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations (HSTU)](https://arxiv.org/abs/2402.17152)** — 将工业级推荐系统重塑为生成式序列决策大模型并首次验证推荐万亿级缩放定律的重磅论文

---

## 5. 关联知识节点

- **前置基础**：[[梯度提升决策树（GBDT与XGBoost）]]、[[上下文学习与思维链：为什么给几个例子模型就会了]]
- **延伸阅读**：[[什么时候别用生成大模型：毫秒级判别决策模型与概率校准]]
