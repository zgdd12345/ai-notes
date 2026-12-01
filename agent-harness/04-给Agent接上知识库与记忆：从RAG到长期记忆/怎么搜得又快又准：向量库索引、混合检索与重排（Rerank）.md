---
title: "怎么搜得又快又准：向量库索引、关键词+向量混合检索与重排（Rerank）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - rag
  - vector-database
  - hnsw
  - hybrid-search
  - rerank
---

# 怎么搜得又快又准：向量库索引、关键词+向量混合检索与重排（Rerank）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 纯稠密向量检索擅长语义泛化却常在专有名词、错误码与精确型号匹配上翻车；纯稀疏 BM25 恰好相反。生产级检索底座必须由“近似最近邻索引 + 稀疏稠密混合召回 + Cross-Encoder 精排”三级漏斗构成。

---

## 1. 核心写作提纲（待展开）

1. **近似最近邻（ANN）核心索引剖析**：倒排乘积量化（IVF-PQ 聚类码本压缩，关联 K-Means）vs 分层可导航小世界图（HNSW 跳表图游走）的内存/延迟/召回率权衡
2. **混合检索（Hybrid Search）数学融合**：BM25 词频逆文档打分 + Dense Embedding 余弦相似度 → 倒数秩融合（RRF, Reciprocal Rank Fusion）无参归一化
3. **两阶段漏斗重排（Bi-Encoder 粗召回 Top-100 → Cross-Encoder Reranker 精排 Top-10）延迟账本**
4. **OpenAI File Search / Vector Stores 官方托管检索管线拆解与自建选型边界**

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI API Docs — Retrieval & File Search Tool](https://developers.openai.com/api/docs/guides/retrieval)** — OpenAI 官方向量存储、元数据过滤、重写查询与混合分块检索文档
- **[OpenAI API Docs — File Search in Responses API](https://developers.openai.com/api/docs/guides/tools-file-search)** — 在 Agent 循环中挂载托管向量检索工具的参数调优与引用溯源
- **[Claude Platform Docs — Search Results & Citations](https://platform.claude.com/docs/en/build-with-claude/search-results)** — Anthropic 官方检索结果结构化块注入与防幻觉溯源引用规范
- **[Malkov & Yashunin (TPAMI 2020) — Efficient and Robust Approximate Nearest Neighbor Search Using HNSW Graphs](https://arxiv.org/abs/1603.09320)** — 现代向量数据库默认索引 HNSW 原论文

---

## 5. 关联知识节点

- **前置基础**：[[K-Means聚类算法解析]]、[[PDF与表格怎么切才不断章取义：文档解析、分块与Contextual Retrieval]]
- **延伸阅读**：[[高级RAG与Agentic RAG检索策略]]、[[RAG答错了到底怪检索还是怪模型：评测指标与排错套路]]
