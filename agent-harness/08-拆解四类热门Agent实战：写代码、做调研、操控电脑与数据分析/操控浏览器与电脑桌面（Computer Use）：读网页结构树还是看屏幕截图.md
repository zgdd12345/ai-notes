---
title: "操控浏览器与电脑桌面（Computer Use）：读网页结构树还是直接看屏幕截图？"
date: 2026-12-01
updated: 2026-12-01
series: agent-harness
status: seed
draft: true
aliases: []
tags:
  - computer-use
  - browser-agent
  - gui-agent
  - anthropic
  - openai
---

# 操控浏览器与电脑桌面（Computer Use）：读网页结构树还是直接看屏幕截图？

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 现实世界仍有大量遗留系统与桌面软件没有开放 API。Browser Use 与 Computer Use 让智能体直接“看屏幕/读 DOM + 动键鼠”接管通用图形界面，核心工程抉择在于何时用结构化无障碍树（ARIA Snapshot），何时退回纯像素视觉坐标（Visual Grounding）。

---

## 1. 核心写作提纲（待展开）

1. **两大感知-行动路线深度对比表**：DOM / 可访问性树引用定位（`aria-ref`：Token 省、定位准、抗分辨率缩放）vs 纯截图视觉像素坐标（`Computer Use`：覆盖 Canvas/原生桌面应用、跨一切 GUI）
2. **Anthropic `Computer Use` 与 OpenAI `CUA` 控制循环时序图**：截图分辨率缩放换算、动作空间（Click / Drag / Type / Keypress / Scroll / Wait）、动作后界面稳定等待与观察闭环
3. **高危边界与人机协同接管**：登录态 Profile 复用、支付/删除确认拦截、验证码/反爬门控合规停机移交人类，以及网页内嵌隐藏文字的视觉提示注入防御

## 2. 原理推导与控制流拆解

<!-- 待填充：结合 Mermaid sequenceDiagram / flowchart 与底层消息结构展开 -->

## 3. 工程实践、上下文/缓存影响与边界条件

<!-- 待填充：剖析对上下文信噪比、Prompt Cache 命中率、延迟成本的影响及失效模式 -->

---

## 4. 权威官方文档、课程与论文参考（References）

- **[Claude Platform Docs — Computer Use Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)** — Anthropic 官方桌面级键鼠屏幕操作工具规范、分辨率缩放计算与容器隔离部署指南
- **[Claude Platform Docs — Browser Use Tool & SDK](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool)** — Anthropic 官方浏览器自动化工具接口与最佳实践
- **[OpenAI API Docs — Computer Use Tool & Integration Guide](https://developers.openai.com/api/docs/guides/tools-computer-use)** — OpenAI 官方 Computer-Using Agent (CUA) 循环实现、安全确认拦截与驱动适配文档
- **[OpenAI Codex Docs — Browser & Computer Use](https://learn.chatgpt.com/codex/browser)** — OpenAI Codex 在前端开发预览验证与浏览器交互中的工程实践
- **[Xie et al. (NeurIPS 2024) — OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972)** — 真实操作系统跨应用多模态 GUI 智能体权威评测基准

---

## 5. 关联知识节点

- **前置基础**：[[视觉语言大模型（VLM）怎么搭：看清高清大图与多维位置编码]]、[[别让Agent误删电脑或泄密：安全执行沙箱与Git工作树隔离]]
- **延伸阅读**：[[怎么给Agent建安全防线：把指令和外部脏数据隔开（CaMeL）与密钥代填]]
