---
title: Claude Code 系统架构与提示词工程解析
date: 2026-11-30
updated: 2026-11-30
series: agent-harness
status: growing
draft: false
aliases:
  - Claude code Agent架构以及源码
tags:
  - harness-engineering
  - claude-code
  - coding-agent
---

# 1. claude code核心系统架构

**整体数据运行流程**

![[Pasted image 20251102165414.png]]

**Agent 核心架构图**
![[Pasted image 20251102165542.png]]


![[Pasted image 20251102165921.png]]




## Prompt系统提示词架构解析

  
claude code执行任务的时候，可以持续运行1个多小时（亲测执行半小时的分析和写代码没出错），靠的是稳定可靠的系统。从源代码的系统提示词分析，token 数量至少有2k，但是在用户输入的时候，显示的计费token比预期要少，claude code在缓存，提示词优化做了不少功夫。  
prompt设计的时候，有很多大模型的安全规范，给大模型套上了N个紧箍咒。这些提示词不仅仅是简单的指令，而是一个完整的AI行为规范系统，确保Claude Code能够在复杂的软件开发环境中安全、高效、智能地工作。
![[Pasted image 20251102170229.png]]

---

## 关联知识节点

- **子智能体**：[[Subagent子智能体架构与上下文隔离实践]] — 独立上下文窗口与并发任务委派
- **自验证循环**：[[Stop Hook与自验证闭环：Ralph Loop机制解析]] — 拦截退出的自引用测试修复循环
- **缓存支撑**：[[KV Cache与内存调度机制]] — 长系统提示词背后的 Prefix Cache 成本优化
