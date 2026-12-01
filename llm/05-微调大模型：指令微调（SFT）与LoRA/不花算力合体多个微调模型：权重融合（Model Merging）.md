---
title: "不花算力合体多个微调模型：权重融合（Model Merging）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - model-merging
  - mergekit
  - ties
  - dare
---

# 不花算力合体多个微调模型：权重融合（Model Merging）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 如果团队基于同一个基座分别微调出了一个“数学强模型”、一个“代码强模型”和一个“中文角色扮演模型”，能否**不花一分钱 GPU 训练算力**，直接在参数空间把三个专长无损合成到一个模型里？权重空间线性模式连通性（Linear Mode Connectivity）让这成为了现实。

---

## 1. 核心写作提纲（待展开）

1. **为什么从同一预训练基座微调出的多个检查点处于同一低损失盆地（Loss Basin），而两个独立从头训练的模型直接平均会彻底乱码？**
2. **四大融合算法数学公式与适用场景对比表**：Linear 加权平均 → **SLERP（高维球面线性插值，保持权重范数不坍缩）** → **Task Arithmetic（任务向量 $\tau_i = \theta_i - \theta_{\text{base}}$ 加减法）** → **TIES-Merging（裁剪微扰 + 投票统一正负号消解参数打架）** → **DARE（90% 随机丢弃微调增量并按 $1/(1-p)$ 重缩放）**
3. **进化搜索自动寻优各层融合权重（Evolutionary Model Merge）与 `mergekit` 实战配置**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Goddard et al. (2024) — Arcee's MergeKit: A Toolkit for Merging Large Language Models](https://github.com/arcee-ai/mergekit)** — 开源社区事实标准的模型融合工具链 MergeKit 官方仓库与算法综述论文
- **[Yadav et al. (NeurIPS 2023) — TIES-Merging: Resolving Interference When Merging Models](https://arxiv.org/abs/2306.01708)** — 揭示多任务参数融合中幅值冗余与符号冲突两大退化根源的经典论文
- **[Yu et al. (ICML 2024) — Language Models are Super Mario: Absorbing Abilities from Homologous Models as a Free Lunch (DARE)](https://arxiv.org/abs/2311.03099)** — 发现微调增量 ΔW 极端稀疏冗余并提出 DARE 随机丢弃重缩放合并法的代表作

---

## 5. 关联知识节点

- **前置基础**：[[大模型指令微调（Instruction Tuning）]]、[[低秩适应（LoRA）数学原理与技术演进综述]]
- **延伸阅读**：[[不用训奖励模型也能对齐：直接偏好优化（DPO）推导与改进]]
