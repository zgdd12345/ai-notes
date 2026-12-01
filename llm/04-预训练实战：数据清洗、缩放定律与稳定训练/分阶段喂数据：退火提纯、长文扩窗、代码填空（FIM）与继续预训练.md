---
title: "分阶段喂数据：退火提纯、长文扩窗、代码中间补全（FIM）与领域继续预训练"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - mid-training
  - continual-pretraining
  - fim
  - long-context
---

# 分阶段喂数据：退火提纯、长文扩窗、代码中间补全（FIM）与领域继续预训练

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 现代预训练早已不是“一锅乱炖从头训到尾”：前 85% 算力在短窗口（4K/8K）广撒网学语言通识，最后 15% 的**中期训练（Mid-training / 退火阶段）**才集中喂入精选数学、代码 FIM 与高密度推理合成语料，并分阶段把上下文窗口拉长至 128K–1M。

---

## 1. 核心写作提纲（待展开）

1. **三阶段预训练课程设计（General Stage → Reasoning/Code Mid-training Annealing → Long-Context Extension）**：为什么短窗口训主体、末期才扩长窗口能省下数倍注意力算力？
2. **Code LLM 专属预训练目标——Fill-in-the-Middle（FIM 完形填空）**：PSM（Prefix-Suffix-Middle）与 SPM 序列重组变换如何在不折损自左向右生成能力的同时赋予光标中间补全能力，以及仓库级拓扑排序拼接
3. **垂直领域持续预训练（Continual Pre-training, CPT）防灾难性遗忘工程配方**：通用历史数据回放比例（Replay 5%–20%）、Re-warmup 学习率上限控制与模型权重滑动平均合并

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Bavarian et al. (OpenAI, 2022) — Efficient Training of Language Models to Fill in the Middle (FIM)](https://arxiv.org/abs/2207.14255)** — OpenAI 提出代码与文本中间补全免费午餐 FIM 变换的经典论文
- **[DeepSeek 官方文档 — FIM 补全（Beta）接口指南](https://api-docs.deepseek.com/zh-cn/guides/fim_completion/)** — DeepSeek 基座模型原生 FIM 补全在 IDE 插件与代码生成中的使用规范
- **[Grattafiori et al. (Meta, 2024) — The Llama 3 Herd of Models (Annealing & Long-Context Pre-training)](https://arxiv.org/abs/2407.21783)** — 详解退火阶段高质量数据上采样与六步渐进扩窗至 128K 的工程指标控制
- **[Ibrahim et al. (TMLR 2024) — Simple and Scalable Strategies to Continually Pre-train Large Language Models](https://arxiv.org/abs/2403.08763)** — 系统消融持续预训练学习率重热（Re-warming）与数据回放防遗忘的权威实验研究

---

## 5. 关联知识节点

- **前置基础**：[[万亿词预训练数据从哪来：网页清洗、MinHash去重与质量过滤]]、[[怎么让模型读百万字长文：RoPE外推与YaRN]]
- **延伸阅读**：[[大模型指令微调（Instruction Tuning）]]、[[代码表征的本质：AST与控制流]]
