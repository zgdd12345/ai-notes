---
title: "让吐字速度翻倍：投机解码（先猜后验）与严格 JSON 格式约束解码"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - inference
  - speculative-decoding
  - eagle
  - xgrammar
  - structured-outputs
---

# 让吐字速度翻倍：投机解码（先猜后验）与严格 JSON 格式约束解码

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 单请求解码时 GPU 90% 的算力都在闲置等显存搬运权重——既然搬一次 70B 权重算 1 个词和并行校验 5 个词耗时几乎一样，何不用轻量草稿头先“盲猜”几步让主模型一次性并行验算？而语法约束解码则通过预编译状态机掩码，以接近零开销保证 JSON / SQL 100% 不跑偏。

---

## 1. 核心写作提纲（待展开）

1. **投机解码（Speculative Sampling）数学无损性证明**：接受概率 $\min(1, \frac{p(x)}{q(x)})$ 与残差分布修正采样 $p'(x) = \text{norm}(\max(0, p(x) - q(x)))$ 为何严格等价于直接从大模型 $p(x)$ 逐词采样？
2. **草稿机制三代演进对比表**：独立小模型 Draft → 多头预测 Medusa → **特征层自回归草稿 EAGLE-2/3（树状候选注意力掩码）** 与 **原生预训练 MTP 头自投机**，以及高并发大 Batch 下投机解码失效拐点算账
3. **有限状态机（FSM）与下推自动机约束解码（Outlines / XGrammar / llguidance）**：为何要在编译期预计算词表 Token 掩码位图并在 CPU 异步压栈，从而实现零微秒级 GPU 阻塞的 `strict: true` JSON 输出？

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Leviathan et al. (Google, ICML 2023) — Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)** — 投机解码算法与严格分布无损拒绝采样证明的奠基论文
- **[Li et al. (ICML 2024 / NeurIPS 2025) — EAGLE / EAGLE-3: Speculative Sampling Requires Rethinking Feature Uncertainty](https://github.com/SafeAILab/EAGLE)** — 目前工业界推理引擎（vLLM / SGLang / TensorRT-LLM）集成度最高的特征级投机解码方案
- **[Dong et al. (CMU, MLSys 2025) — XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/abs/2411.15100)** — vLLM 与 SGLang 默认内置的高性能上下文无关文法（CFG）结构化约束解码引擎原论文
- **[OpenAI API Docs — Predicted Outputs Guide](https://developers.openai.com/api/docs/guides/predicted-outputs)** — OpenAI 官方利用已知文本草稿（如代码小幅修改原文件）大幅加速重写的投机预测接口指南

---

## 5. 关联知识节点

- **前置基础**：[[KV Cache与内存调度机制]]、[[模型怎么一个词一个词往外蹦：预填充、KV缓存直觉与采样策略]]
- **延伸阅读**：[[让模型稳定吐出JSON并调用第一个工具（Function Calling）]]、[[主流大模型本地与服务端部署工具对比]]
