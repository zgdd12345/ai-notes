---
title: "GLM-5.2：面向长程任务的稀疏注意力与 MoE 架构"
date: 2026-11-30
updated: 2026-11-30
series: llm
status: growing
draft: false
aliases:
  - GLM-5.2 Built for Long-Horizon Tasks
tags:
  - llm
  - moe
  - sparse-attention
  - long-context
---

**GLM-5.2 的定位是 long-horizon task / agentic coding 模型。** 官方文档说它面向“真正可用的 1M token context”，重点不是单纯把上下文窗口拉长，而是让模型在项目级工程上下文中更稳定地执行长任务，例如需求分析、架构理解、代码修改、测试验证、部署交付等完整流程。

**第一，GLM-5.2 是一个面向 Agent 工程任务优化的 744B MoE 模型。** GLM-5 系列底座是 744B 总参数、约 40B active/token 的 MoE 架构；GLM-5.2 继承这个方向，并强化 1M 上下文和长程 Coding Agent 能力。

**第二，它最重要的工程价值是“长上下文稳定性”。** 官方强调它能持续保留模块边界、架构约束、API contract、目录结构、历史决策，减少长任务后期的“上下文断裂感”。这点对 Claude Code / Codex / OpenCode 这类 agentic coding harness 很关键。

**第三，架构亮点是 IndexShare / IndexCache + DSA + MTP。** 模型卡称 IndexShare 复用每 4 个 sparse attention layer 的同一个 indexer，在 1M context 下可将 per-token FLOPs 降低 2.9×；同时改进 MTP speculative decoding，使 acceptance length 最多提升 20%。

## 1. 技术细节
### 1.1 DSA：长上下文的主要成本来自 attention

传统 Transformer attention 在长上下文下成本很高，因为每个 token 理论上都要看很多历史 token。DSA，也就是 DeepSeek Sparse Attention，思路是：**不是每层都看全部历史 token，而是先用一个轻量 indexer 选出最相关的历史 token，再只对这些 token 做 attention**。GLM-5 技术报告明确说 GLM-5 采用 DSA 来降低训练和推理成本，同时保持长上下文能力。

### 1.2 IndexShare / IndexCache：连“找关键 token”这一步也要省

DSA 虽然省了主 attention 成本，但 indexer 本身也要在每一层跑。GLM-5.2 的 IndexShare 思路是：**相邻层选出来的重要 token 往往高度重合，所以没必要每层都重新选一遍**。

官方模型卡说 GLM-5.2 每 4 个 sparse attention layer 复用同一个 indexer。对应论文链接叫 **IndexCache: Accelerating Sparse Attention via Cross-Layer Index Reuse**，论文摘要说它利用跨层 top-k token 选择的冗余，把层分成 Full 层和 Shared 层；Full 层计算 index，Shared 层复用最近 Full 层的 index。**1M 上下文如果不做这种优化，推理成本会非常恐怖；IndexShare 是为了让 1M context 更接近可部署，而不只是实验室指标。**

### 1.3 MTP speculative decoding：让输出更快

MTP 可以理解为“模型一次尝试预测多个后续 token”，再由主模型校验接受。GLM-5.2 模型卡说它改进 MTP 层，让 speculative decoding 的 acceptance length 最多提升 20%。这对 Agent 很重要，因为 Agent 不是只回答一段话，而是会不断输出计划、调用工具、读结果、继续修复。每轮快一点，长程任务总体就会快很多。

---

## 关联知识节点

- **底层底座**：[[详解Transformer架构]] — Dense Attention 的二次方计算复杂度瓶颈
- **推理系统**：[[KV Cache与内存调度机制]] — 长上下文推理中的内存调度与投机解码
- **跨卷联动（Agent）**：[[长上下文与上下文工程（Write-Select-Compress-Isolate）]] — 1M 上下文窗口为何仍需要上下文工程
- **跨卷联动（Agent）**：[[Claude Code系统架构与提示词工程解析]] — 长程 Coding Agent Harness 对底座模型稳定性的要求
