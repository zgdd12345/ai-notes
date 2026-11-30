---
title: 《AI Agent 与 Harness Engineering》导读与目录
date: 2026-11-30
updated: 2026-11-30
series: agent-harness
status: growing
draft: false
aliases:
  - AI Agent 与 Harness Engineering 实践笔记
  - Agent 工程笔记
tags:
  - ai-agent
  - harness-engineering
  - moc
---

# 《AI Agent 与 Harness Engineering》

> [!abstract] 本卷定位
> 对标 UC Berkeley CS294-196/280（*LLM Agents*）、Anthropic *Building Effective Agents* & *Effective Context Engineering* 以及工业界 **Harness Engineering** 体系，围绕核心等式 **`Agentic System = Model + Harness`** 展开：系统梳理**认知与工作流模式 → 上下文工程、RAG 与记忆 → 工具工程（ACI）、沙箱与开放协议（MCP/A2A） → Harness 运行时状态与自验证闭环 → 多智能体并发编排 → Coding / Research / GUI 三大旗舰智能体 → Agentic RL 训练、轨迹评测与安全攻防**。

---

## 01. 智能体认知架构与工作流模式
- [x] [[AI Agent发展脉络与产业化研究报告]] — 从早期符号代理、AutoGPT 到企业级生产智能体的演进脉络
- [x] [[自主智能体架构、推理原理与编程应用综述]] — 感知-规划-记忆-行动闭环与自主智能体理论全景
- [ ] *待补齐*：确定性工作流（Workflows）五大工程模式（Prompt Chaining / Routing / Parallelization / Orchestrator-Workers / Evaluator-Optimizer）与自主 Agent 的选型边界
- [x] [[AI Agent核心架构：规划、工具、记忆与多智能体]] — CoT、ReAct 推理行动交织、Plan-and-Solve 与 Reflexion 反思机制拆解

## 02. 上下文工程、RAG 与分层记忆系统
- [x] [[长上下文与上下文工程（Write-Select-Compress-Isolate）]] — 长窗口五大退化机理与写入、筛选、压缩、隔离四大核心策略（配套课件：[在线 Slides](/slides/agent-harness/01-长上下文与上下文工程授课课件.html)）
- [x] [[上下文工程与分层记忆系统设计思考]] — 上下文类比高速缓存、分层隐私控制与模型分级路由 *(计划扩充：Prompt Cache 前缀稳定性布局与 Skills 渐进式披露机制)*
- [ ] *待补齐*：标准生产级 RAG 全链路工程——复杂文档解析、语义分块（Chunking）、混合检索（BM25 + Dense；底层索引参考 [[K-Means聚类算法解析]]）与 Rerank 重排
- [x] [[高级RAG与Agentic RAG检索策略]] — Query 重写路由、知识图谱增强（GraphRAG）与多步自主迭代检索
- [ ] *待补齐*：智能体长期记忆系统架构——情景/语义/程序记忆建模与主流记忆层实现（Letta/MemGPT、Mem0）

## 03. 工具工程（ACI）、执行沙箱与通信协议
- [ ] *待补齐*：Function Calling 底层机制、结构化参数校验与工具调用失败自愈循环
- [ ] *待补齐*：面向大模型的接口工程（ACI, Agent-Computer Interface）——高信噪比返回裁剪、防错参数设计与幂等操作准则
- [ ] *待补齐*：代码与终端安全执行沙箱——容器隔离（Docker）、微虚拟机（Firecracker / E2B）与 Git Worktree 并发工作区隔离
- [x] [[模型上下文协议（MCP）与多智能体通信协议综述]] — JSON-RPC 通信、Host-Client-Server 解耦、MCPGauge 评测及 MCP / ACP / A2A / ANP 开放协议栈对比

## 04. Harness 运行时、状态与自验证
- [ ] *待补齐*：Harness Engineering 核心哲学——前馈规范引导（`AGENTS.md` / `CLAUDE.md` 契约）与确定性反馈传感器（Linter / Typecheck / Test）
- [ ] *待补齐*：有状态执行图（StateGraph）、检查点持久化（Checkpointer）、时间旅行回滚与长程断点恢复
- [x] [[Stop Hook与自验证闭环：Ralph Loop机制解析]] — 拦截过早退出、基于外部测试信号的自引用修复循环与最大迭代熔断阀
- [ ] *待补齐*：权限分级护栏、高危操作拦截与人机协同审批门控（Human-in-the-Loop / Human-on-the-Loop）

## 05. 多智能体编排、上下文隔离与框架生态
- [x] [[Subagent子智能体架构与上下文隔离实践]] — 独立上下文窗口防污染、只读探索与读写执行分离及并发汇聚
- [ ] *待补齐*：多智能体协作拓扑模式——中心化 Supervisor、去中心化 Handoffs / Swarm 与对抗辩论（Debate）的收益及通信税边界
- [x] [[主流开源Agent框架对比与生态]] — LangGraph、AutoGen、OpenAI Agents SDK、MetaGPT、Dify 等框架状态管理与适用场景横评
- *本地草稿*：`动态工作流编排（Dynamic Workflows）.md`（代码级并行/流水线编排与程序化工具调用）

## 06. 旗舰领域智能体：Coding、Research 与 GUI
- [x] [[领域自动编程Agent：ACI接口、GraphRAG与语法约束解码]] — SWE-agent 专用文件查看/编辑接口、代码知识图谱定位与语法约束生成
- [x] [[Claude Code系统架构与提示词工程解析]] — 工业级终端编码 Harness 全貌、极简单主循环设计、KV 缓存复用（关联 [[KV Cache与内存调度机制]]）与工具行为约束
- [x] [[Cursor AI编程编辑器从入门到精通]] — AI Native IDE 交互范式：Tab 预测补全、双模 Agent 工作流、Rules 上下文治理与调试闭环
- [x] [[大语言模型辅助超参数调优（HPO）与AutoML智能体调研报告]] — 科研与自动化机器学习智能体：从贝叶斯优化热启动到多智能体代码级实验闭环
- [ ] *待补齐*：延伸旗舰形态——深度研究智能体（Deep Research 广度+深度搜索综合）与跨端视觉操作智能体（Browser Use / Computer Use）
- *本地草稿*：`代码表征的本质：AST与控制流.md`、`大型代码库中的Code Agent工作机制.md`（Repo Map / 符号索引 / Agentic Search）

## 07. Agentic RL 训练、轨迹评测与安全攻防
- [ ] *待补齐*：Agentic Post-Training——多步工具调用轨迹合成、环境沙箱交互采样与端到端强化微调
- [ ] *待补齐*：智能体科学评测体系——核心基准（SWE-bench Verified / τ-bench / GAIA / BrowseComp）、过程评分器与生产可靠性指标（`pass@k` vs `pass^k`）
- [ ] *待补齐*：长程轨迹可观测性（OpenTelemetry Tracing）、Token 成本归因与典型死循环/幻觉故障模式诊断
- [ ] *待补齐*：智能体安全攻防——间接提示注入（Indirect Prompt Injection）、MCP 工具描述投毒与最小权限纵深防御
