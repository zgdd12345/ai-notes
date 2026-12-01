# AGENTS.md — 《深度学习原理与现代架构》分卷写作规范

> 本文件继承仓库根目录 [../AGENTS.md](../AGENTS.md) 的全局通用规范，定义 `deep-learning/` 分卷（`01`–`09` 章）专属的写作重心与跨卷切分准则。

---

## 1. 跨卷切分红线

- **向前引用（不重复造轮子）**：基础范数、矩阵的秩、PCA、香农熵与交叉熵公理直接双链引用 `../machine-learning/` 中的对应笔记，本卷直接从**计算图与自动微分（JVP/VJP）**起步。
- **向后切分（与 `../llm/` 解耦）**：
  - 本卷 `04` 章聚焦**经典序列模型（RNN/LSTM/SSM 初识）与标准 Encoder-Decoder Transformer + 绝对/正弦位置编码**；将语言模型分词/表征及现代 Decoder-only 改造（RoPE 外推、RMSNorm、SwiGLU、GQA/MLA、FlashAttention、MoE）留给 `../llm/01-语言建模基础、分词与表征范式/` 与 `../llm/02-现代基座架构演进与长上下文机制/`。
  - 本卷 `06`、`07` 章讲透**通用扩散原语（DDPM/LDM/Flow Matching）**与 **MDP $\rightarrow$ DQN $\rightarrow$ PPO $\rightarrow$ MBRL 基础**；将大规模视频生成（DiT）与世界模型（Cosmos/Genie/V-JEPA 2）留给 `../llm/09-视频生成与世界模型/`，将序列与生成式决策模型（Decision Transformer/Diffusion Policy/VLA/TabPFN/LDM）留给 `../llm/10-决策基础模型与具身智能/`，将 RLHF、DPO 与 GRPO 推理强化留给 `../llm/06-偏好对齐与慢思考推理强化/`。
  - 本卷 `09` 章覆盖 **CUDA 基础、混合精度（AMP）、单机多卡 DDP 与 ONNX/`torch.compile`**；将 ZeRO/FSDP 与万卡 5D 并行留给 `../llm/04-超大规模分布式训练与集群并行/`。

---

## 2. 本卷专属写作要求（梯度流 + 张量维度 + 归纳偏置）

1. **归纳偏置（Inductive Bias）视角贯穿架构章**：
   - 讲解任何网络结构（CNN、RNN、Transformer、GNN、ViT）时，必须回答：**它对输入数据做了什么对称性或拓扑结构假设？**（如网格平移等变性、时间马尔可夫性、集合置换等变性、图局部消息传递），以及这种假设在数据规模变大时是助力还是束缚。
2. **强制追踪张量维度（Shape Tracking）与梯度流**：
   - 拆解算子或网络模块时，必须用表格、流程图或代码注释清晰标出每一步的张量维度变换（例如卷积 `[B, C_in, H, W] -> [B, C_out, H', W']`、多头注意力 `[B, S, D] -> [B, H, S, d_k]`）。
   - 讲解激活函数、初始化、归一化与残差连接时，必须从**前向激活方差与反向传播梯度范数（是否消失/爆炸/饱和）**的角度给出直观解释。
3. **代码规范**：
   - 统一采用清晰、现代的原生 `PyTorch`（`torch.nn`）编写最小可理解模块实现，严禁粘贴数百行冗余的训练脚本样板代码。
