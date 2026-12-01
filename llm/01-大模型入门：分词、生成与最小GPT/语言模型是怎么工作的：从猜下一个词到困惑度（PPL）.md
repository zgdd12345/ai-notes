---
title: "语言模型是怎么工作的：从猜下一个词到困惑度（PPL）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - language-modeling
  - perplexity
---

# 语言模型是怎么工作的：从猜下一个词到困惑度（PPL）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 不管是千亿参数的 GPT 还是 DeepSeek，剥掉所有华丽外衣，它干的最核心一件事其实特别朴素：**给你前半句话，猜下一个词最可能是什么**（$P(x_t \mid x_{<t})$）。如果把猜词错得有多离谱算成一个分数，就是我们在所有论文里天天见到的**困惑度（Perplexity, PPL）**。

---

## 1. 核心写作提纲（待展开）

1. **先用最笨的办法猜词（N-gram 统计查表）**：数词频有多直观，为什么句子稍微一长就遇到“没见过的组合算出来概率全是 0”？
2. **三大 Transformer 路线为什么最后是 GPT（Decoder-only）一统江湖？**：完形填空派（BERT Encoder-only）vs 翻译派（T5 Encoder-Decoder）vs 接龙派（GPT Decoder-only 因果掩码高训练效率与零样本泛化）对比表
3. **手算搞懂困惑度（PPL）与比特每字节（BPB）**：为什么 $\text{PPL} = 10$ 直观上等于“模型每猜一个词就像在 10 个等可能选项里蒙一个”？不同词表大小的模型怎么用 BPB 公平比高低？

## 2. 一步步推导与直观小例子

<!-- 待填充：按李沐式风格先拿 4 个词的小句子手算交叉熵与 PPL -->

## 3. 工程踩坑与适用边界

<!-- 待填充：为什么 PPL 低的模型聊起天来不一定让人觉得聪明？引出后续微调与对齐 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Stanford CS336 — Language Modeling from Scratch (Lecture 1 Overview)](https://stanford-cs336.github.io/)** — 斯坦福从零搭语言模型公开课开篇导论
- **[Radford et al. (OpenAI, 2019) — Language Models are Unsupervised Multitask Learners (GPT-2)](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)** — OpenAI 验证纯粹靠“预测下一个词”就能无监督涌现多任务能力的经典论文
- **[ZJU-LLMs — 浙江大学《大模型基础》第 1–2 章](https://github.com/ZJU-LLMs/Foundations-of-LLMs)** — 从统计语言模型平滑过渡到大语言模型架构分化的中文开源教材

---

## 5. 关联知识节点

- **前置基础**：[[熵与交叉熵]]、[[交叉熵损失函数（CrossEntropy）]]、[[详解Transformer架构]]
- **延伸阅读**：[[分词器（Tokenizer）：文本怎么切成数字ID]]、[[模型怎么一个词一个词往外蹦：预填充、KV缓存直觉与采样策略]]
