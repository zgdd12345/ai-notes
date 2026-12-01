---
title: "把强化学习当成语言序列来预测：Decision Transformer"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - decision-model
  - decision-transformer
  - offline-rl
  - sequence-modeling
---

# 把强化学习当成语言序列来预测：Decision Transformer

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 传统离线强化学习（Offline RL）在静态历史日志上做贝尔曼动态规划时，极易对未见过动作给出虚高 Q 值而彻底发散。**Decision Transformer（DT）** 换了一个颠覆性视角：完全抛弃价值函数自举，把 `(期望未来总回报 Return-to-Go, 状态, 动作)` 当作普通序列喂给 GPT，测试时直接“点单”输入高目标回报让模型自回归吐出对应动作！

---

## 1. 核心写作提纲（待展开）

1. **为什么静态离线数据集上朴素 Q-Learning 必然高估分布外（OOD）动作？**
2. **Decision Transformer 轨迹序列化与因果掩码结构图解**：$\tau = (\hat{R}_1, s_1, a_1, \hat{R}_2, s_2, a_2, \dots)$（注意每步包含 3 个模态嵌入共享同一时间步位置编码！）
3. **致命软肋与反直觉失效边界（必考误区！）**：为什么在**强随机转移环境（Stochastic MDP）**中，单纯以高 Return-to-Go 做条件会把“靠运气中彩票拿高分”和“靠实力最优策略”混为一谈？以及如何用轨迹拼接/在线微调（Online DT）或优势条件修正
4. **从早期小模型 DT 到现代跨任务多模态序列决策基座（Gato / DecisionLLM）的缩放规律**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Chen et al. (UC Berkeley & Google, NeurIPS 2021) — Decision Transformer: Reinforcement Learning via Sequence Modeling](https://arxiv.org/abs/2106.01345)** — 开创将强化学习决策转化为条件序列建模范式的经典奠基论文
- **[Janner et al. (NeurIPS 2021) — Offline Reinforcement Learning as One Big Sequence Modeling Problem (Trajectory Transformer)](https://arxiv.org/abs/2106.02039)** — 同期提出将状态-动作-奖励离散化并用束搜索做模型规划的姊妹奠基作
- **[Paster et al. (NeurIPS 2022) — You Can't Count on Luck: Why Decision Transformers and RvS Fail in Stochastic Environments](https://arxiv.org/abs/2205.15967)** — 深刻剖析回报条件序列模型在随机环境中乐观偏差陷阱的必读论文

---

## 5. 关联知识节点

- **前置基础**：[[强化学习导论（EasyRL笔记）]]、[[详解Transformer架构]]
- **延伸阅读**：[[机器人动作怎么生成才不抖不撞墙：扩散策略（Diffusion Policy）]]
