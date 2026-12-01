---
title: Alba AI Notes — 深入浅出动手学 AI：从机器学习、深度学习到大模型与 Agent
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

# Alba AI Notes — 深入浅出动手学现代 AI

欢迎来到 **Alba AI Notes**。本知识库追求像李沐《动手学深度学习》一样**“标题说人话、先算痛点账、从笨办法一步步推导出聪明办法”**的通透教学风格，对标顶尖公开课与 OpenAI / Anthropic / DeepSeek 一手官方工程文档，将现代 AI 技术栈按**零前置概念倒挂**的阶梯划分为**四大知识卷**。

---

## 四大渐进知识卷

| 顺序 | 目录 | 知识卷名 | 手把手递进主线 | 入口 |
| :---: | :--- | :--- | :--- | :--- |
| **01** | `machine-learning/` | **《机器学习基础》** | 距离、秩与信息熵 → 没标签怎么降维聚类（PCA/K-Means） → 有标签怎么评估与建树（决策树到 XGBoost） → 怎么打开黑盒算功劳（SHAP） | [[machine-learning/index\|进入机器学习基础]] |
| **02** | `deep-learning/` | **《动手学深度学习原理》** | 搭多层感知机跑通训练闭环 → 把深网训稳 → 看图的 CNN 与读序列的 Transformer → 视觉检测分割实战 → 自监督 / 生成扩散 / 强化学习 → GPU 与多卡加速 | [[deep-learning/index\|进入深度学习原理]] |
| **03** | `llm/` | **《动手学大模型与多模态》** | 分词与搭最小现代 GPT（懂 KV 缓存） → 长文注意力与 MoE → 看懂算力卡与几千张卡 5D 并行 → 洗数据预训练 → 微调（LoRA）与慢思考强化（DPO/GRPO） → 压缩与 vLLM/PD 分离上线 → 多模态、世界模型、决策大模型与打开黑盒 | [[llm/index\|进入大模型与多模态]] |
| **04** | `agent-harness/` | **《动手学 AI Agent 与工程脚手架》** | 30 行代码调起第一个工具跑通循环 → 五种工作流与规划 → 好用的工具接口、MCP 与安全沙箱 → 接知识库（RAG）与长期记忆 → 省 80% 缓存账单与按需加载 Skills → 连干几小时不崩的 Harness 脚手架 → 多 Agent 分工与拆解 Claude Code 等产品 → 评测防注入上线与强化学习训 Agent | [[agent-harness/index\|进入 Agent 与脚手架]] |

---

## 四卷核心知识阶梯图

```mermaid
flowchart LR
    subgraph ML["01 · 机器学习基础"]
        M1["范数距离 · 矩阵的秩 · 交叉熵"]
        M2["PCA降维 · K-Means聚类"]
        M3["分类打分 · 决策树 → XGBoost → SHAP解释"]
    end

    subgraph DL["02 · 动手学深度学习"]
        D1["MLP与反向传播 · 优化与归一化"]
        D2["CNN卷积 · RNN · 标准Transformer"]
        D3["视觉检测分割 · 自监督 · 扩散生成 · PPO强化"]
        D4["GPU内存带宽 · 混合精度 · 多卡DDP"]
    end

    subgraph LLM["03 · 动手学大模型与多模态"]
        L1["分词 · 最小现代GPT · 注意力瘦身(MLA/FA) · MoE"]
        L2["A/H/B与昇腾卡 · 万卡5D并行 · 洗数据预训练"]
        L3["SFT与LoRA · DPO与GRPO慢思考 · vLLM/PD分离部署"]
        L4["多模态看听说 · 世界模型 · 决策与具身 · SAE黑盒透视"]
    end

    subgraph AG["04 · 动手学Agent与Harness"]
        A1["30行调工具主循环 · 五种工作流 · ACI接口与沙箱/MCP"]
        A2["知识库RAG与长期记忆 · 三厂Prompt缓存省钱账 · SKILL.md"]
        A3["防崩Harness脚手架 · Ralph自检 · 跨窗口长任务接力"]
        A4["多Agent分工 · 拆解Claude Code/调研/控电脑 · 评测安全与Agentic RL"]
    end

    M1 -->|"损失函数与低秩直觉"| D1
    M1 -->|"低秩矩阵分解"| L3
    M2 -->|"向量聚类索引底座"| A2
    M3 -.->|"表格预测对照"| L4
    D1 --> D2 --> D3
    D2 -->|"改造出Decoder积木"| L1
    D3 -->|"扩散与PPO底座"| L3
    D3 -->|"时空扩散与决策底座"| L4
    D4 -->|"硬件带宽与通信原语"| L2
    L3 -->|"推理、工具调用与前缀缓存"| A1
    A1 --> A2 --> A3 --> A4
```

---

## 推荐学习路径

- **路径 A（从零系统打通全栈）**：按 `01 机器学习基础` → `02 动手学深度学习` → `03 动手学大模型` → `04 动手学 Agent 与脚手架` 拾级而上，全程无前置概念跳步。
- **路径 B（会写代码，直奔大模型与 Agent 实战）**：先翻一下 [[矩阵的秩]] 与 [[熵与交叉熵]]，看完 [[deep-learning/index|《深度学习》第 01、04 章]] 搞懂反向传播与标准 Transformer 后，直接进入 [[llm/index|《动手学大模型》]] 或 [[agent-harness/index|《动手学 AI Agent》第 01 章（30行代码写第一个Agent）]]。

---

## 在线授课课件（Slides）

本知识库配套维护基于 Marp 的网页端/PDF 授课课件（配图与正文同源复用）：

- [第 1 讲：长上下文与上下文工程（Write / Select / Compress / Isolate）](/slides/agent-harness/01-长上下文与上下文工程授课课件.html)

---

## 笔记状态说明

每篇笔记通过头部 `status` 与 `draft` 标识成熟度：

- **`draft: true`（`status: seed`）**：已搭好直白写作提纲并预埋大厂官方文档/经典论文引用的草稿文件，在本地 Obsidian 可直接点开填充正文，公网站点构建时自动过滤隐藏。
- **`draft: false, status: growing`**：已完成核心推导、算清痛点账并配有图表的正式教程笔记。
- **`draft: false, status: evergreen`**：经过多轮打磨或实际授课检验的定稿章节。
