---
title: "打开大模型黑盒看电路：归纳头与稀疏自编码器（SAE）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - mechanistic-interpretability
  - sae
  - superposition
  - induction-heads
  - anthropic
---

# 打开大模型黑盒看电路：归纳头与稀疏自编码器（SAE）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 打开大模型黑盒看单个神经元时，你会困惑地发现同一个神经元既对“金门大桥”激活，又对“Python 异常语法”和“阿拉伯语诗歌”激活（多义性 Polysemanticity）——因为模型用 $d$ 维空间近似正交地塞下了远超 $d$ 个稀疏现实概念（**叠加假说 Superposition**）。Anthropic 用**过完备稀疏自编码器（SAE）**成功将混叠激活解耦为数百万个纯粹的单义特征（如著名的 Golden Gate Claude）！

---

## 1. 核心写作提纲（待展开）

1. **Transformer 残差流通信总线视角（Residual Stream as Shared Bandwidth）**：注意力头（跨位置搬运信息）与 MLP（位置内非线性键值映射）对同一残差向量的线性叠加读写
2. **经典微观电路解剖——双层归纳头（Induction Heads：`[A][B] ... [A] -> [B]`）**：前一层 Previous-Token Head 写前缀标记 + 后一层 K-Composition 匹配复制的完整注意力电路
3. **叠加假说（Toy Models of Superposition）几何直觉**：高维空间中指数级多组近似正交方向（Johnson-Lindenstrauss 引理）与概念自然稀疏性的结合
4. **稀疏自编码器（SAE：$f = \text{ReLU}(W_{\text{enc}}(x - b) + b_{\text{enc}})$，L1/Top-$K$ 稀疏字典学习）与激活引导（Activation Steering / Representation Engineering）**：无需微调权重，仅在推理时钳制（Clamp）或加减特定概念特征方向（如诚实度、谄媚度、金门大桥执念）操控模型行为

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Anthropic Transformer Circuits — A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html)** — Anthropic 可解释性团队建立残差流、OV 电路与 QK 电路线性分解分析框架的奠基长文
- **[Anthropic Transformer Circuits — Toy Models of Superposition](https://transformer-circuits.pub/2022/toy_model/index.html)** — 用极简几何玩具模型彻底讲清神经网络多义神经元与叠加假说的神级可视化交互论文
- **[Templeton et al. (Anthropic, 2024) — Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)** — 首次在前沿生产级商业大模型上用稀疏自编码器（SAE）提取数千万单义特征并验证因果激活引导（Golden Gate Claude）的里程碑报告
- **[Anthropic Research — Circuit Tracing & Attribution Graphs (Biology of a Large Language Model, 2025)](https://transformer-circuits.pub/)** — Anthropic 从静态单层 SAE 特征进一步迈向跨层因果归因图（追踪诗歌押韵提前规划、多跳推理与幻觉拒绝电路）的最新突破

---

## 5. 关联知识节点

- **前置基础**：[[多头注意力机制（Multi-Head Attention）]]、[[L1范数与L2范数]]、[[上下文学习与思维链：为什么给几个例子模型就会了]]
- **延伸阅读**：[[大模型为什么爱一本正经胡说八道：幻觉成因、越狱攻防与安全护栏]]
