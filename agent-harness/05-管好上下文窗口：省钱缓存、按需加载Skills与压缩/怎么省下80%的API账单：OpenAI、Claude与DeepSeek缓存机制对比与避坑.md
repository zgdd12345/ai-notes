---
title: "怎么省下 80% 的 API 账单：OpenAI、Claude 与 DeepSeek 缓存机制对比与避坑"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - context-engineering
  - prompt-caching
  - kv-cache
  - anthropic
  - openai
  - deepseek
---

# 怎么省下 80% 的 API 账单：OpenAI、Claude 与 DeepSeek 缓存机制对比与避坑

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 长程 Agent 每轮动辄携带数万 Token 的系统指令、工具 Schema 与历史轨迹；若破坏前缀稳定性导致缓存失效，延迟将飙升数倍、成本暴涨 5–10 倍。本节精读三家厂商官方缓存文档，算清静态前缀设计的黄金铁律。

---

## 1. 核心写作提纲（待展开）

1. **三大厂商 Prompt Caching 底层机制与计费对比表**：触发阈值、块粒度、显式 vs 隐式控制、TTL 生命周期及读写折扣倍率
2. **Anthropic 显式断点机制（`cache_control`）**：`Tools → System → Messages` 严格层级顺序、最多 4 个缓存断点布局与缓存失效排查
3. **OpenAI 自动前缀路由与 DeepSeek 分布式磁盘前缀缓存（Context Caching on Disk）**：1024-token vs 64-token 块哈希匹配及 `prompt_cache_hit_tokens` 指标监控
4. **破坏缓存的五大工程反模式**：在 System Prompt 头部塞入动态时间戳、每轮动态随机重排工具列表、在中途修改早期消息而非尾部追加

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Claude Platform Docs — Prompt Caching & Cache Diagnostics](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)** — Anthropic 官方缓存文档：4 断点机制、TTL 档位、工具缓存顺序与命中率诊断
- **[Claude Platform Docs — Tool Use with Prompt Caching](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching)** — Anthropic 官方详解多轮工具调用循环中的缓存断点摆放最佳实践
- **[Claude Code Docs — Prompt Caching Architecture](https://code.claude.com/docs/en/prompt-caching)** — Claude Code 生产级终端编码智能体如何维护高命中率缓存前缀
- **[OpenAI API Docs — Prompt Caching & Keep Prefix Unchanged](https://developers.openai.com/api/docs/guides/prompt-caching)** — OpenAI 官方前缀缓存原理、一致性路由与静态头部保持指南
- **[OpenAI API Docs — Keep Prefix Unchanged Best Practices](https://developers.openai.com/api/docs/guides/keep-prefix-unchanged)** — OpenAI 专门针对 Agent 循环保持前缀不变性的工程规范
- **[DeepSeek 官方文档 — 硬盘缓存（Context Caching on Disk）](https://api-docs.deepseek.com/zh-cn/guides/kv_cache/)** — DeepSeek 官方详解默认开启的分布式磁盘前缀缓存原理、64-token 块匹配与计费细则

---

## 5. 关联知识节点

- **前置基础**：[[KV Cache与内存调度机制]]、[[长上下文与上下文工程（Write-Select-Compress-Isolate）]]
- **延伸阅读**：[[上百个领域SOP怎么按需装进脑子：SKILL.md技能包与渐进式加载]]、[[聊太久窗口快满了怎么办：折叠旧工具输出与自动压缩摘要（Compaction）]]
