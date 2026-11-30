---
title: 大型代码库中的 Code Agent 工作机制
date: 2026-11-30
updated: 2026-11-30
series: agent-harness
status: seed
draft: true
aliases:
  - "How Code Agent works in large codebase？"
tags:
  - harness-engineering
  - coding-agent
---

# 大型代码库中的 Code Agent 工作机制

> [!note] 学习大纲占位（待迭代补充）
> 本文聚焦 Coding Agent 在大型代码库（10w+ LOC）中如何解决上下文受限、检索漂移与修改验证问题。

## 1. 代码库全局地图（Repo Map 与 AST 符号索引）
- Tree-sitter 解析符号定义与调用图，使用 PageRank 按依赖权重压缩上下文。

## 2. Agentic Search vs 传统向量 RAG
- `ripgrep` / `fd` / LSP 跳转与按需读取局部代码切片，避免 chunk 切分破坏函数语义。

## 3. 上下文隔离与 Subagent 探索
- 探索型 Subagent 隔离大量文件检索噪音，仅向主 Agent 返回结构化定位摘要。

## 4. Edit → Lint → Test → Verify 工程闭环
- 通过工具返回结构化诊断、增量测试与沙箱隔离实现长程任务自修复。
