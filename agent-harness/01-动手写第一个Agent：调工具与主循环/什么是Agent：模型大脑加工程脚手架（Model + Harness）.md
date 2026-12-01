---
title: "什么是 Agent：模型大脑 + 工程脚手架（Model + Harness）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - ai-agent
  - harness-engineering
  - fundamentals
---

# 什么是 Agent：模型大脑 + 工程脚手架（Model + Harness）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 光有一个大模型，就像把一个饱读诗书但没有手脚的智者锁在空屋子里——它只能跟你聊天，查不了今天天气，也改不了你硬盘里的一行代码。所谓 **AI Agent**，说白了就是给这颗“模型大脑（Model）”配上一套用普通代码写的**工程脚手架（Harness）**：帮它递工具、记笔记、装安全护栏，并用一个 `while` 循环让它干完活再停。

---

## 1. 核心写作提纲（待展开）

1. **一图看懂聊天机器人 vs 自主 Agent 的区别（Mermaid 时序图）**：问一句答一句的单次前向 vs “模型要调工具 → 脚手架去跑命令 → 把结果喂回给模型接着想”的闭环
2. **拆解黄金公式 `Agent = Model + Harness`**：哪些事归模型管（意图理解、拆步骤、看报错改方案），哪些事必须由外面的确定性代码管（执行工具、防死循环、拦高危操作、存历史状态）
3. **写一个最土但五脏俱全的 20 行伪代码主循环**：揭秘哪怕是 Claude Code 或 Codex，最底层的主干循环其实也长这样

## 2. 核心交互时序与最小代码拆解

<!-- 待填充：20 行 Python `while True` 最小循环 + Mermaid 时序图 -->

## 3. 新手最常踩的三个误区

<!-- 待填充：误把复杂提示词当万能药、没设最大循环步数跑爆账单、所有小事都硬上 Agent -->

---

## 4. 权威官方文档与参考资料（References）

- **[Anthropic Engineering — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)** — Anthropic 官方开篇定义智能体最小架构与极简循环原则的经典指南
- **[OpenAI Official Guide — A Practical Guide to Building Agents (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)** — OpenAI 官方从零拆解 Model + Tools + Instructions 三要素的入门手册
- **[OpenAI Engineering — Harness Engineering: Leveraging Codex in an Agent-First World](https://openai.com/index/harness-engineering/)** — OpenAI 官方阐述为何工程重心正从“调提示词”转向“搭脚手架（Harness）”

---

## 5. 关联知识节点

- **背景延伸**：[[AI Agent发展脉络与产业化研究报告]]、[[自主智能体架构、推理原理与编程应用综述]]
- **下一课直接动手**：[[让模型稳定吐出JSON并调用第一个工具（Function Calling）]]
