# AGENTS.md — 《动手学大模型与多模态》分卷写作规范

> 本文件继承仓库根目录 [../AGENTS.md](../AGENTS.md) 的全局通用规范与**“李沐式深入浅出四条军规”**，定义 `llm/` 分卷（`01`–`11` 章）专属的递进路线与量化写作要求。

---

## 1. 循序渐进主线与跨卷切分

- **零倒挂授课路线**：
  1. **先跑通最小闭环（`01`）**：从猜下一个词、分词器讲到搭一个最小现代 GPT，**在第 `01` 章就提前用直白例子把 Prefill/Decode 两阶段与基础 KV 缓存讲清楚**，为第 `02` 章扫清一切前置障碍；
  2. **再破长文与大模型瓶颈（`02`）**：有了基础 GPT，再看怎么读百万字（RoPE 外推）、怎么给 KV 缓存瘦身（GQA/MLA）、怎么防注意力爆显存（FlashAttention）以及怎么用 MoE 扩参数；
  3. **先摸清硬件家底，再学多卡并行与预训练（`03` $\rightarrow$ `04`）**：先看懂英伟达与国产昇腾等算力卡的显存带宽和卡间互联，再推导几千张卡怎么切分模型（ZeRO/TP/PP/EP），随后开展数据清洗、Scaling Laws 与稳定预训练；
  4. **后训练两步走与推理上线（`05` $\rightarrow$ `06` $\rightarrow$ `07`）**：先指令微调（SFT/LoRA/改造训练检索模型），再做偏好对齐与慢思考强化（RLHF $\rightarrow$ DPO $\rightarrow$ GRPO），最后压缩量化并用 vLLM/PD 分离高速部署上线；
  5. **迈向全模态、物理世界与决策（`08` $\rightarrow$ `09` $\rightarrow$ `10` $\rightarrow$ `11`）**：多模态看听说 $\rightarrow$ 视频生成与世界模型 $\rightarrow$ 决策大模型与具身操控 $\rightarrow$ 靠谱评测、安全与打开黑盒。
- **与第四卷解耦**：模型本体、训练与推理引擎归本卷；应用层的提示缓存编排、生产级 RAG 管线、MCP 工具与 Coding Agent 统一归入 `../agent-harness/`。

---

## 2. 本卷专属写作要求（动手算显存带宽实账 + 一手官方报告锚定）

1. **万物皆要先算一笔“显存与搬运带宽账”**：讲任何架构改造（GQA/MLA/MoE）、并行策略（ZeRO/TP/PP）或推理加速（量化/投机解码）时，**必须拿一个具体模型（如 7B 或 70B、BF16 精度）手算优化前后的显存 GB 数或读写字节数**，让读者一眼看懂省在了哪。
2. **分清“卡在算得慢”还是“卡在搬得慢”**：涉及训练算子、Prefill vs Decode 及英伟达 vs 国产算力卡对比时，用直白的“厨师切菜速度（算力）vs 传菜员跑腿速度（显存带宽）”讲透 Roofline 瓶颈。
3. **锚定一线实验室一手报告与开源代码**：优先拆解 DeepSeek（V3/R1 报告及 FlashMLA/DeepEP/DualPipe 仓库与官方 API 文档）、OpenAI、Anthropic（Transformer Circuits SAE 专栏）、Qwen/Llama 报告以及 NVIDIA / 华为昇腾（CANN/MindIE/vLLM-Ascend）官方文档。
