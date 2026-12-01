---
title: "代码表征的本质：AST 与控制流"
date: 2026-11-30
updated: 2026-11-30
series: agent-harness
status: seed
draft: true
aliases:
  - Intrinsic nature of code
tags:
  - code-llm
  - ast
---

**程序是现实世界解决方案在计算机系统中的映射。** 因此，程序源代码呈现出很多独特的性质，例如：<u>强结构性、可执行性等等。</u> 有效地表示和建模这些特性，对于代码生成等任务来说至关重要。

代码天然能被解析为抽象语法树，其语法规则严格组织了代码语句之间的关系。在语法规则之上，也有很多方式描述代码之间的流转关系，例如控制流图、调用流图等等。顾名思义，控制流图会展示整个代码控制与条件关系，什么样的条件下哪个分支代码会运行。调用流图则展示的是代码之间的调用关系，实现一个功能时在什么样的地方调用什么样的代码模块是能展示出来的。

---

## 1. 核心写作提纲（待展开）

1. **源代码的四层结构化表征对比表**：Token 序列 → 抽象语法树（AST）→ 控制流图（CFG）→ 数据流与调用图（DFG / Call Graph）
2. **Tree-sitter 增量容错语法解析在 Coding Harness 中的工程应用**：在代码未写完或存在局部语法错误时依然提取类/函数签名骨架（Repo Map 底座）
3. **LSP（Language Server Protocol）符号跳转引用 vs 正则文本搜索在重构任务中的精度对比**

## 2. 权威官方文档与参考资料（References）

- **[Tree-sitter Official Documentation](https://tree-sitter.github.io/tree-sitter/)** — 现代 IDE 与 Coding Agent（Aider / Cursor / Zed）通用的增量容错语法树解析引擎官方文档
- **[OpenAI Engineering — Harness Engineering: Leveraging Codex in an Agent-First World](https://openai.com/index/harness-engineering/)** — OpenAI 官方阐述代码库模块化结构与架构静态分析对编码智能体的重要性
- **[Guo et al. (ICLR 2021) — GraphCodeBERT: Pre-training Code Representations with Data Flow](https://arxiv.org/abs/2009.08366)** — 将语法结构与变量数据流引入代码预训练表征的经典论文
- **[Language Server Protocol (LSP) Official Specification](https://microsoft.github.io/language-server-protocol/)** — 跨语言跳转定义、查找引用与静态诊断标准协议规范

## 3. 关联知识节点

- **前置基础**：[[分阶段喂数据：退火提纯、长文扩窗、代码填空（FIM）与继续预训练]]
- **延伸阅读**：[[大型代码库中的Code Agent工作机制]]、[[领域自动编程Agent：ACI接口、GraphRAG与语法约束解码]]
