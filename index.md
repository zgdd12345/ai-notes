---
title: Alba AI Notes — 从数理与深度学习到大模型与 Agent Harness
date: 2026-11-30
updated: 2026-12-01
series: overview
status: evergreen
draft: false
aliases:
  - 首页
  - AI Notes
tags:
  - moc
  - knowledge-base
---

# AI 工程与原理知识库

欢迎来到 **Alba AI Notes**。本知识库面向**系统化自学迭代、公开技术分享与课程教学**，对标国际主流高校公开课与现代权威教材，将 AI 核心技术栈按认知递进关系划分为**四大知识卷**，在单一 Obsidian 空间内通过双向链接构建可追溯的知识网络。

---

## 四大核心知识卷

| 顺序 | 目录 | 知识卷名 | 核心主线 | 入口 |
| :---: | :--- | :--- | :--- | :--- |
| **01** | `machine-learning/` | **《数理与统计机器学习》** | 线性代数与信息论公理 → 分类评估与 SHAP 解释性 → 树模型集成（RF/GBDT/XGBoost） → 降维与聚类（PCA/K-Means） | [[machine-learning/index\|进入机器学习笔记]] |
| **02** | `deep-learning/` | **《深度学习原理与现代架构》** | 可微计算与 MLP → 深层优化与双下降 → 几何归纳偏置（CNN / RNN & Transformer / GNN） → 自监督 / 生成 / 强化学习 → 视觉基座与 GPU 系统 | [[deep-learning/index\|进入深度学习笔记]] |
| **03** | `llm/` | **《大模型与多模态技术》** | 语言建模与分词表征 → 现代基座改造（RoPE/MLA/MoE） → 预训练动力学与万卡 5D 并行 → SFT/PEFT 与推理强化（DPO/GRPO） → 算力集群与推理引擎 → 多模态、世界模型、决策基座与评测安全 | [[llm/index\|进入大模型技术笔记]] |
| **04** | `agent-harness/` | **《AI Agent 与 Harness Engineering》** | 认知与工作流模式 → 上下文工程、RAG 与记忆 → 工具工程（ACI）与 MCP/A2A 协议 → Harness 运行时与自验证 → 多智能体编排 → 旗舰 Agent 与轨迹评测 | [[agent-harness/index\|进入 Agent 与 Harness 笔记]] |

---

## 跨卷核心知识依赖图谱

```mermaid
flowchart LR
    subgraph ML["01 · machine-learning/"]
        M1["矩阵的秩 / 范数 / 熵与KL散度"]
        M2["PCA / K-Means / 评估指标 & SHAP"]
        M3["决策树 → 随机森林 → GBDT/XGBoost"]
    end

    subgraph DL["02 · deep-learning/"]
        D1["JVP/Autograd · MLP · 优化与双下降"]
        D2["CNN · RNN/SSM · 标准 Transformer · GNN"]
        D3["自监督(SSL) · 生成模型(VAE/GAN/Diff) · 强化学习(PPO)"]
        D4["视觉密集预测(YOLO/SAM) · GPU/CUDA/DDP"]
    end

    subgraph LLM["03 · llm/"]
        L1["分词/Embedding · RoPE/MLA/MoE · 5D并行预训练"]
        L2["SFT · LoRA/Model Merging · DPO · GRPO推理强化"]
        L3["A/H/B卡与国产算力 · KV Cache · vLLM/PD分离 · 量化"]
        L4["多模态(VLM/Omni) · 世界模型 · 决策基座(DT/VLA/TabPFN)"]
    end

    subgraph AG["04 · agent-harness/"]
        A1["Workflow五大模式 · ReAct/规划循环"]
        A2["上下文工程 · RAG/GraphRAG · 分层记忆"]
        A3["ACI接口 · 沙箱 · MCP/A2A · Ralph Loop自验证"]
        A4["Subagent编排 · Coding/GUI Agent · Agentic RL与评测"]
    end

    M1 -->|"低秩近似"| L2
    M1 -->|"信息论损失 & 微分"| D1
    M2 -->|"向量聚类与检索底座"| A2
    D1 --> D2
    D2 -->|"现代Decoder改造"| L1
    D3 -->|"视觉与扩散基座"| L4
    D3 -->|"策略优化底座"| L2
    D4 -->|"算力与并行原语"| L3
    L2 -->|"推理与工具调用内核"| A1
    L3 -->|"Prefix Cache与约束解码"| A3
    A1 --> A2 --> A3 --> A4
```

---

## 推荐学习切入路径

- **路径 A（系统通关 / 算法全栈）**：按 `01 机器学习` → `02 深度学习` → `03 大模型技术` → `04 Agent 工程` 顺序推进。
- **路径 B（直奔大模型与智能体）**：按需查阅 [[矩阵的秩]]、[[熵与交叉熵]] 后，从 [[deep-learning/index|《深度学习》第 01–04 章]] 切入，直连 [[llm/index|《大模型技术》]] 与 [[agent-harness/index|《AI Agent 与 Harness Engineering》]]。

---

## 在线授课课件（Slides）

本知识库配套维护基于 Marp 的网页端/PDF 授课课件（配图与正文同源复用）：

- [第 1 讲：长上下文与上下文工程（Write / Select / Compress / Isolate）](/slides/agent-harness/01-长上下文与上下文工程授课课件.html)

---

## 知识迭代规范（Digital Garden）

每篇笔记通过 Frontmatter 中的 `status` 与 `draft` 标识成熟度：

- **`draft: true`（`status: seed`）**：阅读与实验过程中的半成品草稿，仅在本地 Obsidian 参与双链检索，构建公网站点时自动过滤隐藏。
- **`draft: false, status: growing`**：已完成核心逻辑推导并配有图表的专题笔记，随学习持续增补。
- **`draft: false, status: evergreen`**：体系完备、经过多轮校准或授课打磨的定稿章节。
