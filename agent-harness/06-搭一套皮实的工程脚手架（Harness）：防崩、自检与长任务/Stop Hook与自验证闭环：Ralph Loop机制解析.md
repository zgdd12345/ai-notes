---
title: "Stop Hook 与自验证闭环：Ralph Loop 机制解析"
date: 2026-11-30
updated: 2026-11-30
series: agent-harness
status: growing
draft: false
aliases:
  - Ralph Wiggum 插件
tags:
  - harness-engineering
  - hooks
  - ralph-loop
---

### 1.背景与作用
**Ralph Wiggum 插件**可以理解成 Claude Code 的“自动循环开发插件”：你给它一个明确任务，它会反复执行同一个 prompt，每轮基于上轮修改过的文件、测试结果和 git 状态继续修，直到满足完成条件或达到最大迭代次数。官方 Claude Code 插件列表里把它描述为“self-referential AI loops”，命令主要是 `/ralph-loop` 和 `/cancel-ralph`。

### 2.核心机制与使用
核心机制是 **Stop hook**：Claude Code 想结束时，插件拦截退出，把原始 prompt 再喂回去；每一轮 prompt 不变，但代码库状态变了，所以它能持续自我修正。官方 README 给出的用法是：

```
/ralph-loop "<prompt>" --max-iterations <n> --completion-promise "<text>"
```

安装一般是：

```
/plugin marketplace add anthropics/claude-code/plugin install ralph-wiggum@claude-plugins-official
```

然后跑一个小任务：

```
/ralph-loop "为 src/utils 中所有导出的函数补充 JSDoc，并运行测试。完成后输出 <promise>COMPLETE</promise>" \  --completion-promise "COMPLETE" \  --max-iterations 10
```

它的定位是 **Claude Code 里的“自动苦力循环器”**，不是智能项目经理。它最适合这些任务：补测试、修 lint、迁移测试框架、批量重构、补文档、让单测全部通过、做明确验收标准的小功能。官方 README 也明确说，它**适合“有清晰成功标准”和“可自动验证”的任务**，不适合需要人类判断、设计决策、一次性操作或生产故障定位。

**最佳实践：一定要加最大迭代次数。** 官方 README 特别提醒 `--completion-promise` 是精确字符串匹配，不能表达复杂条件，所以 `--max-iterations` 应作为主要安全阀；prompt 里也要写清楚“如果卡住，要记录阻塞点、尝试过什么、建议下一步”

---

## 关联知识节点

- **系统主线**：[[Claude Code系统架构与提示词工程解析]] — Hook 机制与 Harness 控制流
- **强化学习隐喻**：[[强化学习导论（EasyRL笔记）]] — 基于环境验证信号（测试/Lint）的反馈闭环
