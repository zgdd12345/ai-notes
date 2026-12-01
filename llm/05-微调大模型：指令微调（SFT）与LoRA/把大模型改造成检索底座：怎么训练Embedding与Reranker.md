---
title: "把大模型改造成检索底座：怎么训练 Embedding 与 Reranker 模型"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - embedding
  - reranker
  - contrastive-learning
  - matryoshka
---

# 把大模型改造成检索底座：怎么训练 Embedding 与 Reranker 模型

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 生成式 Decoder-only 模型使用单向因果掩码，直接取最后一层均值做句向量效果很差。现代高性能表征与重排模型（如 Qwen3-Embedding / BGE）通过对比预训练、难负例挖掘与俄罗斯套娃嵌套维度损失，构建起检索系统的语义底座。

---

## 1. 核心写作提纲（待展开）

1. **双塔表征模型（Bi-Encoder Embedding）vs 单塔交叉重排器（Cross-Encoder Reranker）计算复杂度与精度权衡表**
2. **从 BERT 双向编码到现代 LLM 基座改造表征模型**：双向注意力解锁 / EOS 末位池化、InfoNCE 温度缩放对比损失与跨卡 In-batch Negatives + Hard Negatives（难负例挖掘）
3. **俄罗斯套娃表征学习（Matryoshka Representation Learning, MRL）**：一次训练同时支持 256 / 512 / 1024 / 3072 弹性截断维度的多尺度损失设计及向量库存储降本账本

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[OpenAI API Docs — Vector Embeddings & Dimension Reduction Guide](https://developers.openai.com/api/docs/guides/embeddings)** — OpenAI 官方关于 `text-embedding-3` 弹性维度截断（`dimensions` 参数）与余弦检索的工程指南
- **[Claude Platform Docs — Embeddings Guide](https://platform.claude.com/docs/en/build-with-claude/embeddings)** — Anthropic 官方推荐的企业级多领域与代码表征选型评测指南
- **[Kusupati et al. (NeurIPS 2022) — Matryoshka Representation Learning](https://arxiv.org/abs/2205.13147)** — 套娃嵌套多粒度表征学习（MRL）原论文
- **[Zhang et al. (Qwen Team, 2025) — Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models](https://arxiv.org/abs/2506.05176)** — 基于现代大语言模型基座训练多语言 Embedding 与指令感知 Reranker 的完整合成数据与多阶段配方

---

## 5. 关联知识节点

- **前置基础**：[[L1范数与L2范数]]、[[交叉熵损失函数（CrossEntropy）]]
- **延伸阅读**：[[怎么搜得又快又准：向量库索引、混合检索与重排（Rerank）]]、[[CLIP跨模态对比学习精读]]
