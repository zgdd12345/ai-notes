---
title: "模型怎么一个词一个词往外蹦：预填充、KV 缓存直觉与采样策略"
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
  - decoding
  - sampling
---

# 模型怎么一个词一个词往外蹦：预填充、KV 缓存直觉与采样策略

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 大语言模型的预训练本质仅是链式法则下的下一词条件概率估计 $P(x) = \prod_t P(x_t \mid x_{<t})$；但概率最高并不等于人类最满意的回复（贪心搜索极易陷入死循环复读）。本节打通从交叉熵/困惑度度量到现代截断采样算法的数学闭环。

---

## 1. 核心写作提纲（待展开）

1. **自回归概率分解与困惑度（Perplexity, $\text{PPL} = \exp(\mathcal{L}_{\text{CE}})$）的信息论直觉**：等概率分支数解释及跨词表模型的比特每字节（BPB, Bits-Per-Byte）公平对比
2. **确定性搜索 vs 随机截断采样对比表**：Greedy / Beam Search 退化复读机理 → Temperature 缩放（$T \to 0$ 与 $T \to \infty$ 极限分析）→ Top-$k$ → Nucleus（Top-$p$）→ **Min-$p$（按峰值概率动态缩放截断）**
3. **重复惩罚（Frequency / Presence Penalty）与API采样参数调优边界**（代码/数学低温确定性 vs 创意生成高温多样性）

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Stanford CS336 — Language Modeling from Scratch](https://stanford-cs336.github.io/)** — 斯坦福从零构建语言模型课程：语言建模目标、交叉熵与生成解码基础
- **[Holtzman et al. (ICLR 2020) — The Curious Case of Neural Text Degeneration (Nucleus Sampling)](https://arxiv.org/abs/1904.09751)** — 揭示 Beam Search 文本退化并提出 Top-p 核采样的经典论文
- **[Nguyen et al. (ICLR 2025) — Turning Up the Heat: Min-p Sampling for Creative and Coherent LLM Outputs](https://arxiv.org/abs/2407.01082)** — 现代开源推理框架标配 Min-p 动态阈值采样算法原论文
- **[DeepSeek 官方文档 — 创建对话补全 API 参数规范（temperature / top_p / penalty）](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/)** — DeepSeek 官方关于采样温度与场景推荐值的工程说明
- **[ZJU-LLMs — Foundations of LLMs（浙江大学《大模型基础》第 1 章）](https://github.com/ZJU-LLMs/Foundations-of-LLMs)** — 系统梳理统计与神经语言模型、采样方法与 PPL 评测的开源教材

---

## 5. 关联知识节点

- **前置基础**：[[熵与交叉熵]]、[[交叉熵损失函数（CrossEntropy）]]、[[大模型经典论文与演进路线图]]
- **延伸阅读**：[[分词器（Tokenizer）：文本怎么切成数字ID]]、[[多想一会儿效果更好：测试时计算扩展与推理蒸馏]]
