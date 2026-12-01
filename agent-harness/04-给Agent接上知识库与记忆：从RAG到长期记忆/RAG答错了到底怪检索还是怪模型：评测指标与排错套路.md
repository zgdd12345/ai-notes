---
title: "RAG 答错了到底怪检索还是怪模型：评测指标与排错套路"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - rag
  - evaluation
  - ragas
  - debugging
---

# RAG 答错了到底怪检索还是怪模型：评测指标与排错套路

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 当 RAG 回答出错时，盲目换大模型或调提示词往往南辕北辙——必须先把责任拆清：到底是“没搜出来（检索层故障）”还是“搜出来了但模型看错/编造了（生成层故障）”？

---

## 1. 核心写作提纲（待展开）

1. **RAG 评测解耦矩阵（Context ↔ Query ↔ Answer 三角关系）**：Context Precision / Context Recall（检索质量）vs Faithfulness / Answer Relevance（生成忠实度与切题度）
2. **合成评测集构建流程**：从业务文档自动生成单跳、多跳、对比与无答案拒答测试样本
3. **典型故障排查决策树（Mermaid）**：分块过碎、Query 表述鸿沟、相似版本文档冲突、Rerank 截断过窄的对症修复方案

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI API Docs — Evaluation Best Practices & Graders](https://developers.openai.com/api/docs/guides/evaluation-best-practices)** — OpenAI 官方评测体系构建与自动化打分器设计准则
- **[Anthropic Engineering — Contextual Retrieval (Evaluation Methodology)](https://www.anthropic.com/research/contextual-retrieval)** — Anthropic 在多领域知识库上评测 Recall@K 与端到端准确率的实验基准设计
- **[Es et al. (EACL 2024) — RAGAS: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217)** — 无人工标注参考答案下的 RAG 三元组自动化评估框架原论文

---

## 5. 关联知识节点

- **前置基础**：[[怎么搜得又快又准：向量库索引、混合检索与重排（Rerank）]]、[[高级RAG与Agentic RAG检索策略]]
- **延伸阅读**：[[解题路径有十种怎么自动打分：大厂官方评测方法与三类评分器]]
