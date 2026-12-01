---
title: "PDF 与表格怎么切才不断章取义：文档解析、分块与上下文增强（Contextual Retrieval）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - rag
  - chunking
  - contextual-retrieval
  - document-parsing
  - anthropic
---

# PDF 与表格怎么切才不断章取义：文档解析、分块与上下文增强（Contextual Retrieval）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 生产级 RAG 80% 的badcase源于“脏解析与盲切块”——固定长度切块切断了跨页表格，且让脱离上下文的孤立段落（如“该公司营收增长 3%”）彻底丢失主语实体。本节拆解版面感知解析与语境注入分块方案。

---

## 1. 核心写作提纲（待展开）

1. **复杂非结构化文档解析管线**：原生 PDF 视觉解析 vs OCR/版面分析（标题层级树、跨页表格 Markdown/HTML 保真还原）
2. **分块策略演进对比表**：固定窗口重叠 → 递归结构分块 → 语义断点分块 → 父子文档索引（Small-to-Big）
3. **Anthropic《Contextual Retrieval》官方方案精解**：切块入库前用轻量模型为每个 Chunk 生成 50–100 字全局文档语境前缀，同步送入 Embedding 与 BM25
4. **规模化构建成本账本**：如何利用 Prompt Caching 将整篇长文档锁在缓存前缀中，使语境增强切块成本降低 90%+

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Introducing Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)** — Anthropic 官方提出的 Contextual Embeddings + Contextual BM25 + Reranking 经典工程方案及失效率消融数据
- **[Claude Platform Docs — PDF Support & Citations](https://platform.claude.com/docs/en/build-with-claude/pdf-support)** — Anthropic 官方原生 PDF 图文双模解析与精确原文引用（Citations API）文档
- **[DeepSeek 官方文档 — 文档解析与 OCR 指南](https://api-docs.deepseek.com/zh-cn/guides/document_parsing/)** — DeepSeek 官方文档解析与结构化文本提取接口规范
- **[OpenAI API Docs — File Inputs & Retrieval](https://developers.openai.com/api/docs/guides/file-inputs)** — OpenAI 官方文件输入解析与分块检索配置说明

---

## 5. 关联知识节点

- **前置基础**：[[怎么省下80%的API账单：OpenAI、Claude与DeepSeek缓存机制对比与避坑]]
- **延伸阅读**：[[怎么搜得又快又准：向量库索引、混合检索与重排（Rerank）]]、[[高级RAG与Agentic RAG检索策略]]
