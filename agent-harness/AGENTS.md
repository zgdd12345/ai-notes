# AGENTS.md — 《AI Agent 与 Harness Engineering》分卷写作规范

> 本文件继承仓库根目录 [../AGENTS.md](../AGENTS.md) 的全局通用规范，定义 `agent-harness/` 分卷（`01`–`07` 章）专属的系统架构视角与写作要求。

---

## 1. 核心思想主轴

本卷所有章节均围绕核心工程等式展开：
$$\text{Agentic System} = \text{Model（概率推理内核）} + \text{Harness（确定性运行时与控制护栏）}$$

- 写作时始终帮助读者建立工程判断力：**什么问题应该靠升级模型/后训练解决？什么问题应该靠确定性工作流（Workflow）解决？什么问题必须靠 Harness 层（上下文裁剪、ACI 防错接口、沙箱隔离、Linter/测试反馈闭环）在结构上兜底？**

---

## 2. 本卷专属写作要求（控制流图解 + 生产可靠性）

1. **交互时序与状态流转可视化**：
   - 讲解规划循环（ReAct/Reflexion）、协议通信（MCP/A2A）、多智能体编排（Subagent/Handoffs）或自验证闭环（Ralph Loop）时，**必须配 Mermaid `sequenceDiagram`（时序图）或 `flowchart`（状态流转图）**，标清 User、Host/Harness、LLM、Sandbox/Tool 之间每一步的输入输出载荷。
2. **显式剖析上下文窗口影响与成本三难权衡（质量 · 延迟 · Token 成本）**：
   - 介绍任何 Agent 机制时，必须分析它对**上下文窗口信噪比**与 **Prefix Cache 命中率**（可双链关联 `[[KV Cache与内存调度机制]]`）的影响，指出潜在故障模式（如死循环、工具输出撑爆窗口、旧状态污染、间接提示注入）及熔断/兜底设计。
3. **去框架黑盒化（Primitives Over Framework Magic）**：
   - 讲解原理时优先拆解**底层通用原语**（如 JSON Schema 消息结构、状态机节点与条件边、文件 diff/行号切片 ACI 设计），避免写成某个快速过时的第三方 SDK API 调用说明书。
