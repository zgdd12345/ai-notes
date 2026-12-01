# AGENTS.md — 《大模型与多模态技术》分卷写作规范

> 本文件继承仓库根目录 [../AGENTS.md](../AGENTS.md) 的全局通用规范，定义 `llm/` 分卷（`01`–`11` 章）专属的工程量化视角与边界准则。

---

## 1. 跨卷切分红线

- **模型层 vs 应用层解耦**：本卷严格聚焦**基础大模型、多模态模型、世界模型与决策/具身基础模型（DT/Diffusion Policy/VLA/TabPFN/LDM）的本体架构、预训练动力学与万卡集群 5D 并行、微调对齐（SFT/PEFT/DPO/GRPO）、AI 算力硬件与高性能推理引擎（KV Cache/vLLM/PD 分离/量化）及科学评测与机械可解释性**。
- **应用态外置**：凡涉及上下文工程（Context Engineering）、RAG 检索增强、长期记忆、MCP 工具调用协议与 Coding Agent 代码仓库索引的内容，一律归入 `../agent-harness/` 并通过双链引用。

---

## 2. 本卷专属写作要求（算力显存账本 + Roofline 硬件视角）

1. **万物皆可算“显存与带宽账本”（Back-of-the-Envelope Math）**：
   - 讲解任何大模型架构改造（如 GQA/MLA、MoE）、分布式策略（ZeRO/TP/PP）或推理优化（KV Cache、量化、投机解码）时，**禁止只定性喊口号“省显存、提速度”**，必须给出具体的**量化算账示例**（例如：以 7B 或 70B 模型、BF16 精度、指定上下文长度为例，对比优化前后的字节数或通信量变化）。
2. **明确区分 Compute-Bound（计算受限）与 Memory-Bound（访存受限）**：
   - 涉及训练算子（如 FlashAttention）、推理双阶段（Prefill vs Decode）及服务器硬件（NVIDIA A100/H100/B200 vs 昇腾 910B/910C 等国产算力）时，必须结合 **HBM 显存带宽、SRAM 容量、机内互联（NVLink/HCCS）与算术强度（Roofline 模型）** 解释性能瓶颈所在。
3. **演进脉络清晰对标**：
   - 后训练与对齐章节需讲清技术代际因果链（例如：为什么 PPO-RLHF 显存重且不稳定 $\rightarrow$ DPO 离线闭式简化及其分布偏移局限 $\rightarrow$ 数学/代码推理为何重回在线强化学习 RLVR + GRPO 去 Critic 方案）。
