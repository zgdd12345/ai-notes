---
title: "让大模型操控机器人：视觉-语言-动作大模型（VLA）与脑内预演"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - decision-model
  - vla
  - embodied-ai
  - pi0
  - world-action-model
---

# 让大模型操控机器人：视觉-语言-动作大模型（VLA）与脑内预演

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 把互联网训练出的多模态大模型（VLM 语义大脑）与高频连续扩散控制器（具身小脑）融为一体，就诞生了**视觉-语言-动作基座（VLA）**；而最新的**世界-动作模型（WAM）**更进一步，让机器人在动手抓取易碎杯或倾倒液体前，先在脑内世界模型中推演下一步物理画面，实现了从“条件反射”到“三思而后动”的跨越。

---

## 1. 核心写作提纲（待展开）

1. **三代 VLA 架构演进对比表**：
   1. **离散动作分箱 Token 化（RT-2 / OpenVLA）**：将连续 $(dx, dy, dz)$ 均分为 256 个桶直接复用词表空闲 Token，简单统一但频率低（3–5Hz）且破坏高层语义特征；
   2. **预训练 VLM 主干 + 独立流匹配动作专家混合（Physical Intelligence $\pi_0$ / $\pi_{0.5}$ 双速协同）**：兼顾高层开放指令理解与 50Hz 丝滑灵巧控制，并通过知识绝缘（Knowledge Insulation）防止连续动作梯度冲坏语言语义；
   3. **世界-动作联合模型（WAM）与世界模型内策略优化（WMPO）**：联合预测未来视觉状态与动作，并在世界模型虚拟沙盒中零真机磨损做 RL 强化

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Brohan et al. (Google DeepMind, CoRL 2023) — RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818)** — 首次提出 VLA 概念并将互联网图文推理泛化迁移至物理机器人动作的开创性论文
- **[Kim et al. (Stanford & UC Berkeley, CoRL 2024) — OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246)** — 7B 开源具身基座模型架构、Open X-Embodiment 跨本体数据集配比与微调基准
- **[Black et al. (Physical Intelligence, 2024/2025) — π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164)** — 结合预训练 VLM 与流匹配动作专家（Action Expert）实现叠衣服等高灵巧连续操控的标杆工作

---

## 5. 关联知识节点

- **前置基础**：[[机器人动作怎么生成才不抖不撞墙：扩散策略（Diffusion Policy）]]、[[视觉语言大模型（VLM）怎么搭：看清高清大图与多维位置编码]]、[[什么是世界模型：生成逼真画面（Cosmos）还是预测抽象特征（JEPA）]]
- **延伸阅读**：[[表格风控与搜广推也有基座大模型：TabPFN、时序预测与生成式推荐]]
