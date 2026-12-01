---
title: "为什么模型老是传错参数：专门面向大模型设计工具接口（ACI 准则）"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - tool-use
  - aci
  - anthropic
  - swe-agent
  - interface-design
---

# 为什么模型老是传错参数：专门面向大模型设计工具接口（ACI 准则）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 直接把面向微服务或前端页面的底层 REST API 原样暴露给大模型，是工具调用准确率低下的头号元凶。正如人类需要 GUI，大模型需要专为有限注意力窗口与概率推理定制的 ACI（Agent-Computer Interface）。

---

## 1. 核心写作提纲（待展开）

1. **传统 API vs 优秀 ACI 核心差异对比表**：粒度合并、参数枚举化、语义化标识符（替代裸 UUID）、默认高信噪比返回视图
2. **Anthropic 官方《Writing Effective Tools for Agents》五大实战铁律**：命名空间分组、返回结果智能截断与分页引导、报错提示内含修复建议、在描述中写明边界示例
3. **文件查看与代码编辑 ACI 演进案例**：整文件覆写 → 行号区间替换 → 唯一上下文锚点替换（`str_replace`）→ 结构化补丁（`apply_patch`）的错误率对比
4. **用评测驱动工具打磨**：如何分析模型传参失败轨迹来重构工具 Schema 与文档字符串

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Anthropic Engineering — Writing Effective Tools for AI Agents](https://www.anthropic.com/research/writing-tools-for-agents)** — Anthropic 官方必读博文：如何设计、命名、裁剪输出并通过评测迭代面向智能体的工具接口
- **[Claude Platform Docs — Define Tools & Text Editor / Bash Tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools)** — Anthropic 官方内置文件编辑与终端工具的 Schema 设计范本
- **[OpenAI API Docs — Apply Patch & Shell Tools](https://developers.openai.com/api/docs/guides/tools-apply-patch)** — OpenAI 官方面向代码修改的 `apply_patch` 补丁原语设计文档
- **[Yang et al. (NeurIPS 2024) — SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793)** — 首次正式提出 ACI 概念并证明接口设计决定编码智能体成败的奠基论文

---

## 5. 关联知识节点

- **前置基础**：[[让模型稳定吐出JSON并调用第一个工具（Function Calling）]]
- **延伸阅读**：[[工具上千个、返回几万行怎么办：按需搜工具与写Python调工具（CodeAct）]]、[[领域自动编程Agent：ACI接口、GraphRAG与语法约束解码]]
