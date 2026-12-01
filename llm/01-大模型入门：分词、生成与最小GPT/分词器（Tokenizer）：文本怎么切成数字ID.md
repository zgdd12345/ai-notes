---
title: "分词器（Tokenizer）：文本怎么切成数字 ID"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - tokenizer
  - bpe
  - tiktoken
  - vocabulary
---

# 分词器（Tokenizer）：文本怎么切成数字 ID

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 大模型看不见字符，只看见离散整数 Token ID。许多看似诡异的模型缺陷（数不清单词里有几个 r、多位数算术出错、中文推理比英文慢一倍、代码缩进浪费显存）根源全在分词器（Tokenizer）的切分粒度与词表设计。

---

## 1. 核心写作提纲（待展开）

1. **三大主流子词算法对比与手写 BPE 合并循环**：Byte-level BPE（GPT / Llama / Qwen / DeepSeek）vs WordPiece（BERT）vs Unigram LM（SentencePiece）
2. **词表大小（Vocab Size：32k → 128k → 152k）的显存与算力定量算账**：Embedding / LM Head 参数膨胀 vs 序列长度缩短带来的 KV Cache 与注意力 $O(S^2)$ 收益平衡点
3. **关键工程细节**：预分词正则（Pre-tokenization 防止跨标点合并）、数字单字符切分 vs 三位切分、多语言/中文压缩率优化与特殊控制符（`<|im_start|>` / `<|endoftext|>`）防注入隔离

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Stanford CS336 — Assignment 1: BPE Tokenizer from Scratch](https://stanford-cs336.github.io/)** — 从零手写高性能字节级 BPE 分词器的工业级课程讲义与实验规范
- **[OpenAI Official GitHub — tiktoken (Fast BPE Tokeniser)](https://github.com/openai/tiktoken)** — OpenAI 官方开源极速字节级 BPE 分词库与 `cl100k_base` / `o200k_base` 预分词正则实现
- **[OpenAI API Docs — Token Counting Guide](https://developers.openai.com/api/docs/guides/token-counting)** — OpenAI 官方关于消息封装、工具定义与多模态输入的精确 Token 核算文档
- **[Claude Platform Docs — Token Counting API](https://platform.claude.com/docs/en/build-with-claude/token-counting)** — Anthropic 官方请求预估 Token 计数接口规范
- **[Andrej Karpathy — Let's Build the GPT Tokenizer](https://github.com/karpathy/minbpe)** — Karpathy 经典分词器专题代码库，透彻拆解 Tokenizer 引发的各类大模型疑难杂症

---

## 5. 关联知识节点

- **前置基础**：[[模型怎么一个词一个词往外蹦：预填充、KV缓存直觉与采样策略]]
- **延伸阅读**：[[大模型参数量与显存占用计算]]、[[分阶段喂数据：退火提纯、长文扩窗、代码填空（FIM）与继续预训练]]
