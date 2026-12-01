---
title: "深度调研 Agent（Deep Research）：怎么自动多轮查证写出带引用的长报告"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - deep-research
  - search-agent
  - citations
  - openai
  - anthropic
---

# 深度调研 Agent（Deep Research）：怎么自动多轮查证写出带引用的长报告

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 普通联网搜索问答只看前 3 条摘要就仓促作答；而面对复杂的竞品调研、学术综述或尽职调查，Deep Research 智能体需要在数十分钟内自主执行“问题树分解 → 并行广度检索 → 顺藤摸瓜网页深读 → 冲突信源交叉求证 → 精确到句的引用合成”。

---

## 1. 核心写作提纲（待展开）

1. **单轮联网 RAG vs Deep Research 多跳研究循环的本质差异**
2. **完整架构流水线（Mermaid Flowchart）**：澄清需求与研究计划生成 → 广度并行搜索探路 → 关键信源全文抓取与上下文压缩归档 → 知识缺口识别再检索 → 结构化长文撰写与独立 Citation 核验
3. **接入内部私有数据源**：结合 Web Search 与远程 MCP 连接器（Hosted MCP）打通公网信息与企业内网知识库
4. **核心质量陷阱治理**：SEO 垃圾农场污染、循环转引伪证、断章取义幻觉与长报告结构坍塌

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[OpenAI API Docs — Web Search & Deep Research Patterns](https://developers.openai.com/api/docs/guides/tools-web-search)** — OpenAI 官方联网检索工具与多步研究管线接入文档
- **[OpenAI API Docs — Background Mode for Long Research Tasks](https://developers.openai.com/api/docs/guides/background)** — 使用异步后台模式可靠运行耗时数十分钟的 Deep Research 任务
- **[Claude Platform Docs — Web Search, Web Fetch & Citations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)** — Anthropic 官方搜索/网页抓取工具与字符级防伪造引用（Citations）联动规范
- **[DeepSeek 官方文档 — 联网搜索与网页工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools/)** — DeepSeek 官方搜索与网页抓取工具集成说明
- **[Anthropic Engineering — Eval Awareness & BrowseComp Insights](https://www.anthropic.com/research/eval-awareness-browsecomp)** — 高难度多跳网页浏览考证基准 BrowseComp 上的智能体行为剖析

---

## 5. 关联知识节点

- **前置基础**：[[多个Agent怎么配合才不白烧Token：主从调度、Handoffs与大厂实战复盘]]、[[高级RAG与Agentic RAG检索策略]]
- **延伸阅读**：[[教模型自己在思考中学会查资料：Search-R1与外部结果掩码技巧]]、[[撞大运跑通一次不算数：生产稳定性指标（pass^k）与核心测试榜单]]
