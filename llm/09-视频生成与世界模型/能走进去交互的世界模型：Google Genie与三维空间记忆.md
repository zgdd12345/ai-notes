---
title: "能走进去交互的世界模型：Google Genie 与三维空间记忆"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - world-models
  - genie
  - latent-actions
  - spatial-intelligence
  - 3dgs
---

# 能走进去交互的世界模型：Google Genie 与三维空间记忆

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 互联网上有百亿小时的第一视角人类活动与游戏视频，但它们全都没有记录手柄按键或关节力矩标签！Google DeepMind **Genie** 系列最惊艳的破局点是通过**无监督潜在动作模型（Latent Action Model, LAM）**从纯视频帧间变化中逆向归纳出离散控制空间，从而把静态单张图片变成人类与智能体可实时走进去交互的 3D 世界。

---

## 1. 核心写作提纲（待展开）

1. **无动作标注视频逆向挖掘控制信号——Latent Action Model（VQ 瓶颈逆动力学）原理图解**：为防把整张下一帧画面直接偷渡过去，为何必须把潜动作词表压到极小（如 8 个离散动作码）？
2. **实时流式交互世界生成（Genie 2 / Genie 3）核心挑战**：帧级自回归因果生成、<50ms 交互响应延迟预算与转头回看时的**长程空间记忆一致性（Object Permanence：转过身再转回来桌上的杯子还在原位）**
3. **纯 2D 隐式视频记忆 vs 显式三维几何先验（3D Gaussian Splatting / 相机位姿射线条件化）融合路线对比**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Bruce et al. (Google DeepMind, ICML 2024) — Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391)** — 开创从无标注互联网视频自监督学习潜在动作并生成可玩交互环境的奠基论文
- **[Google DeepMind Official Blog — Genie 2 & Genie 3: A New Frontier for World Models](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/)** — DeepMind 官方详解大规模 3D 交互世界模型在物理交互、长程空间一致性与智能体训练沙盒上的演进

---

## 5. 关联知识节点

- **前置基础**：[[什么是世界模型：生成逼真画面（Cosmos）还是预测抽象特征（JEPA）]]
- **延伸阅读**：[[视频好看就代表懂物理吗：长时推演漂移、物理穿模与评测]]、[[让大模型操控机器人：视觉-语言-动作大模型（VLA）与脑内预演]]
