---
title: 详解 Transformer 架构（Attention Is All You Need）
date: 2026-11-30
updated: 2026-11-30
series: deep-learning
status: growing
draft: false
aliases:
  - 详解Transformer （Attention Is All You Need）
tags:
  - deep-learning
  - transformer
  - attention
---

## 0. 前言

​		Transformer中抛弃了传统的CNN和RNN，整个网络结构完全由Attention机制组成。更准确地讲，Transformer由且仅由self-Attenion和Feed Forward Neural Network组成。一个基于Transformer的可训练的神经网络可以通过堆叠Transformer的形式进行搭建，作者的实验是通过搭建编码器和解码器各6层，总共12层的Encoder-Decoder。

​		采用Attention机制的原因是考虑到RNN（或者LSTM，GRU等）的计算限制为是顺序的，也就是说RNN相关算法只能从左向右依次计算或者从右向左依次计算，这种机制带来了两个问题：

1. 时间片 $t$ 的计算依赖 $t-1$ 时刻的计算结果，这样限制了模型的并行能力；
2. 顺序计算的过程中信息会丢失，尽管LSTM等门机制的结构一定程度上缓解了长期依赖的问题，但是对于特别长期的依赖现象,LSTM依旧无能为力。

## 1. Transformer 详解

### 1.1 高层Transformer

---

## 关联知识节点

- **核心拆解**：[[对Transformer的核心理解]] — 缩放因子 $\sqrt{d_k}$ 与 QKV 投影维度剖析
- **核心拆解**：[[多头注意力机制（Multi-Head Attention）]] — 多子空间并行注意力
- **核心拆解**：[[Transformer位置编码]] — 绝对与相对位置建模
- **跨卷联动（LLM）**：[[KV Cache与内存调度机制]] — Decode 阶段注意力矩阵的缓存优化
- **跨卷联动（LLM）**：[[GLM-5.2：面向长程任务的稀疏注意力与MoE架构]] — 长上下文下的稀疏注意力（DSA）演进
