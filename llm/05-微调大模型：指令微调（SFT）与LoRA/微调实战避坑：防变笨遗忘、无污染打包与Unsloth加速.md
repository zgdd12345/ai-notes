---
title: "微调实战避坑：防变笨遗忘、无污染打包（Packing）与 Unsloth 加速"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - sft
  - peft
  - catastrophic-forgetting
  - unsloth
  - packing
---

# 微调实战避坑：防变笨遗忘、无污染打包（Packing）与 Unsloth 加速

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 很多开发者跑通 SFT 后发现模型“学会了新格式，却变笨了（通用推理掉点）”或因为 Padding 填充导致 70% 的算力在空转且跨样本串味。本节聚焦高质量微调落地的工程魔鬼细节与算子加速内核。

---

## 1. 核心写作提纲（待展开）

1. **Padding 显存浪费 vs 朴素拼接污染 → 无污染序列打包（Multipack / FlashAttention `cu_seqlens` 变长块对角掩码 + Position IDs 重置）**
2. **全量 SFT vs LoRA 遗忘特性对比（“LoRA 学得少但忘得也少”谱空间解释）**：学习率量级差异（LoRA 约 $10\times$ 全参学习率）、NEFTune 嵌入均匀噪声防过拟合与通用指令回放
3. **单卡极速微调内核剖析（Unsloth 原理）**：手写 Triton 反向传播导数推导消除 PyTorch Autograd 临时张量拷贝 + QLoRA 动态反量化融合

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[OpenAI API Docs — Supervised Fine-Tuning & Best Practices](https://developers.openai.com/api/docs/guides/supervised-fine-tuning)** — OpenAI 官方关于 SFT 数据集构造、超参调整（Epochs / LR Multiplier）与过拟合排查指南
- **[Hugging Face TRL Docs — SFTTrainer & Packing Best Practices](https://huggingface.co/docs/trl/sft_trainer)** — HF 官方后训练库 TRL 关于 Chat Template 助手掩码与免污染 Packing 的实现文档
- **[Biderman et al. (TMLR 2024) — LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673)** — 系统对比 LoRA 与全参数微调在学习新领域知识与保留基座能力之间权衡曲线的重要论文
- **[Unsloth Official GitHub & Technical Documentation](https://github.com/unslothai/unsloth)** — 单卡省 70% 显存、提速 2x 的开源微调算子优化实现

---

## 5. 关联知识节点

- **前置基础**：[[大模型指令微调（Instruction Tuning）]]、[[低秩适应（LoRA）数学原理与技术演进综述]]
- **延伸阅读**：[[LLaMA-Factory微调快速上手]]、[[不花算力合体多个微调模型：权重融合（Model Merging）]]
