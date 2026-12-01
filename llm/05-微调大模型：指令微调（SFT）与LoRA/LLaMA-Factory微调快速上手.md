---
title: LLaMA-Factory 微调快速上手
date: 2026-11-30
updated: 2026-11-30
series: llm
status: seed
draft: true
aliases:
  - Quick Start
tags:
  - llm
  - fine-tuning
  - llama-factory
---

#LLM 
# 1. Backgroud

- [ ]  🆔 26sqw1

---

## 2. 核心写作提纲（待展开）

1. **ShareGPT / Alpaca 标准指令与多轮工具调用数据集注册规范（`dataset_info.json`）**
2. **YAML 训练配置全解析**：模型模板（`template` 与 EOS/助手掩码对齐）、LoRA / QLoRA 参数（`lora_target: all`）、DeepSpeed ZeRO-2/3 显存分片与 FlashAttention-2 / Unsloth / Liger-Kernel 加速开关
3. **训练监控、LoRA 权重合并导出与 vLLM 推理服务联调验证**

## 3. 权威官方文档与参考资料（References）

- **[LLaMA-Factory Official Documentation (ReadTheDocs)](https://llamafactory.readthedocs.io/zh-cn/latest/)** — 官方中文完整配置参数手册、数据集格式规范与分布式训练指南
- **[Zheng et al. (ACL 2024) — LlamaFactory: Unified Efficient Fine-Tuning of 100+ Language Models](https://arxiv.org/abs/2403.13372)** — LLaMA-Factory 架构设计论文
- **[Hugging Face PEFT Official Documentation](https://huggingface.co/docs/peft/index)** — 底层 LoRA / DoRA / PiSSA / QLoRA 适配器官方参考文档

## 4. 关联知识节点

- **前置基础**：[[大模型指令微调（Instruction Tuning）]]、[[低秩适应（LoRA）数学原理与技术演进综述]]
- **延伸阅读**：[[微调实战避坑：防变笨遗忘、无污染打包与Unsloth加速]]、[[主流大模型本地与服务端部署工具对比]]
