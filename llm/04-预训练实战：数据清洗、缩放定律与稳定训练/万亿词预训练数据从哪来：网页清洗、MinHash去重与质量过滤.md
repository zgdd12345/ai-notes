---
title: "万亿词预训练数据从哪来：网页清洗、MinHash 去重与质量打分过滤"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - llm
  - pre-training-data
  - deduplication
  - minhash
  - fineweb
---

# 万亿词预训练数据从哪来：网页清洗、MinHash 去重与质量打分过滤

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 现代开源基座之间架构几乎趋同，真正拉开 10 分以上代差的核心机密全在**数据配方（Data Recipe）**里。把原始 Common Crawl 网页垃圾堆提纯成 15T 高信息密度预训练语料，是一套跨越分布式系统、局部敏感哈希与模型打分过滤的精密漏斗。

---

## 1. 核心写作提纲（待展开）

1. **端到端数据提纯漏斗全景（Mermaid Flowchart）**：URL 黑名单 → WARC 正文抽取（Trafilatura / Resiliparse，保留代码与数学 LaTeX 公式！）→ 语言识别 → 启发式规则过滤 → 全局模糊去重 → 模型质量分级 → 隐私 PII 擦除与评测集去污染
2. **海量文档模糊去重算法——MinHash + LSH（局部敏感哈希）原理**：$n$-gram Shingling、Jaccard 相似度估计与 S 型碰撞概率桶切分参数推导
3. **基于模型的质量打分器（FastText / 轻量 LLM 蒸馏打分器）与领域混合权重搜索（Domain Mixing / DoReMi / RegMix）**

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Stanford CS336 — Assignment 4: Pretraining Data Filtering & Deduplication](https://stanford-cs336.github.io/)** — 从原始 Common Crawl 构建 HTML 提取、质量分类器、PII 脱敏与 MinHash-LSH 去重的实战课程
- **[Penedo et al. (Hugging Face, NeurIPS 2024) — The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://arxiv.org/abs/2406.17557)** — Hugging Face 公开 15T 高质量预训练数据集构建全流程消融实验报告（含 FineWeb-Edu 教育质量打分器）
- **[Li et al. (NeurIPS 2024) — DataComp-LM (DCLM): In Search of the Next Generation of Training Sets for Language Models](https://arxiv.org/abs/2406.11794)** — 固定模型与算力控制变量、纯粹比拼预训练数据过滤与分类器配方的权威基准

---

## 5. 关联知识节点

- **前置基础**：[[缩放定律（Scaling Laws）：算力固定时模型做大还是数据喂多]]
- **延伸阅读**：[[分阶段喂数据：退火提纯、长文扩窗、代码填空（FIM）与继续预训练]]、[[怎么靠谱地测大模型：主流榜单、AI裁判偏见与题库泄露检测]]
