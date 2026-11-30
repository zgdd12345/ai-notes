---
title: 《大模型与多模态技术》导读与目录
date: 2026-11-30
updated: 2026-11-30
series: llm
status: growing
draft: false
aliases:
  - 大模型技术笔记
  - 大模型与多模态技术
tags:
  - llm
  - multimodal
  - moc
---

# 《大模型与多模态技术》

> [!abstract] 本卷定位
> 对标 Stanford CS336（*Language Modeling from Scratch*）、CS224N、Hugging Face *The Ultra-Scale Playbook* 与 Raschka *LLMs & Reasoning Models from Scratch*，按现代基座模型**全生命周期**系统拆解：**现代架构组件 → Scaling Laws 与万卡集群预训练 → 指令微调与高效适配（PEFT） → 偏好对齐与慢思考推理强化（DPO / RLVR / GRPO） → AI 算力服务器（NVIDIA & 国产）与推理引擎部署 → 多模态基座 → 科学评测与机械可解释性**。
>
> **边界约定**：应用层的上下文工程、RAG 检索增强与代码智能体统一归入第四卷 [[agent-harness/index|《AI Agent 与 Harness Engineering》]]。

---

## 01. 现代基座架构与核心组件
- [x] [[大模型经典论文与演进路线图]] — 语言建模范式演进（Encoder / Decoder 分化）与核心技术论文全景索引
- [ ] *待补齐*：分词器原理与词表工程（Byte-level BPE / Unigram、中英文压缩率权衡、数字切分与词表扩充）
- [ ] *待补齐*：现代 Decoder-only 组件精解（Pre-Norm + RMSNorm、SwiGLU 门控前馈网络、RoPE 旋转位置编码与 YaRN 长文外推）
- [ ] *待补齐*：注意力机制显存与访存演进（MQA → GQA → MLA 多头潜在注意力、FlashAttention 分块在线 Softmax 与线性/稀疏注意力）
- [ ] *待补齐*：稀疏混合专家模型（MoE）通用原理（Top-K 门控路由、辅助损失 vs 无损动态偏置负载均衡、共享与细粒度专家）
- [x] [[GLM-5.2：面向长程任务的稀疏注意力与MoE架构]] — 前沿基座案例：744B MoE、DeepSeek 稀疏注意力（DSA）、IndexShare 跨层复用与 MTP 多 Token 预测

## 02. 预训练工程：缩放定律、数据与集群并行
- [x] [[大模型参数量与显存占用计算]] — Transformer 各层参数精确核算、训练四态显存账本（参数/梯度/优化器/激活）与推理显存估算
- [ ] *待补齐*：Scaling Laws 缩放定律（Kaplan vs Chinchilla 计算最优配比、面向推理成本最优的 Over-training 与数据墙挑战）
- [ ] *待补齐*：预训练数据管线与多阶段课程（网页清洗、MinHash 模糊去重、质量模型过滤、合成数据及退火扩窗 Mid-training）
- [ ] *待补齐*：分布式显存分片——DeepSpeed ZeRO（Stage 1/2/3）与 PyTorch FSDP 通信计算重叠
- [ ] *待补齐*：超大规模集群 5D 并行策略（张量并行 TP、流水线并行 1F1B/DualPipe、序列与上下文并行 Ring Attention、专家并行 EP）

## 03. 指令微调与参数高效适配（SFT & PEFT）
- [x] [[大模型指令微调（Instruction Tuning）]] — 预训练目标错位修正、Chat Template 损失掩码、高质量指令合成与遗忘缓解
- [x] [[LoRA与参数高效微调（PEFT）全景调研]] — Adapter、Prefix/Prompt Tuning 到低秩适配生态脉络
- [x] [[低秩适应（LoRA）数学原理与技术演进综述]] — 内在低秩维度、入侵者维度谱分析及 LoRA+ / DoRA / PiSSA / QLoRA 全栈演进（数学前置：[[矩阵的秩]]、[[PCA主成分分析]]）
- [x] [[LoRA原论文精读笔记]] — 原论文实验控制变量、秩选择消融与非对称零初始化细节
- [ ] *待补齐*：多模型权重融合技术（Model Merging：Linear / SLERP / TIES / DARE）
- *本地草稿*：`LLaMA-Factory微调快速上手.md`

## 04. 偏好对齐与推理大模型（Alignment & Reasoning）
- [x] [[大模型的指令对齐与偏好优化概览]] — SFT → Bradley-Terry 奖励建模 → PPO-RLHF 对齐链路、对齐税与 Reward Hacking（前置：[[强化学习导论（EasyRL笔记）]]）
- [ ] *待补齐*：直接偏好优化（DPO）闭式推导及无奖励模型变体对比（IPO / KTO / SimPO / ORPO）
- [ ] *待补齐*：可验证奖励强化学习（RLVR）与 GRPO 算法精解——去 Critic 组内相对优势估计、长度偏置治理与长思维链（Long-CoT）反思涌现
- [ ] *待补齐*：自回归采样策略（Temperature / Top-p / Min-p）、过程奖励模型（PRM vs ORM）与测试时计算扩展（Test-Time Compute Scaling）

## 05. 算力硬件、模型压缩与推理服务部署
- [ ] *待补齐*：AI 算力服务器硬件谱系——**NVIDIA 数据中心 GPU（A100 / A800 / H100 / H200 / Blackwell B200）** 与 **国产算力集群（华为昇腾 Ascend 910B/910C、海光 DCU、寒武纪、摩尔线程）** 的计算精度（BF16/FP8/FP4）、HBM 带宽、NVLink/HCCS 机内互联、IB/RoCE 组网及软件栈生态（CUDA vs CANN/MindIE）对比
- [x] [[KV Cache与内存调度机制]] — Prefill 计算受限与 Decode 访存受限剖析、KV Cache 量化、RadixAttention 前缀树缓存共享与淘汰策略
- [x] [[vLLM核心原理：PagedAttention与连续批处理]] — 虚拟分页消除显存碎片与 Continuous Batching 动态批调度 *(计划扩充：Chunked Prefill 与 PD 分离架构)*
- [ ] *待补齐*：投机解码（Speculative Decoding / EAGLE / MTP 自投机）与有限状态机结构化约束生成（FSM / XGrammar）
- [x] [[模型压缩技术：量化、剪枝与知识蒸馏]] — 硬件访存瓶颈、结构化/非结构化剪枝、PTQ/QAT 量化（GPTQ / AWQ / SmoothQuant / FP8）与白盒/黑盒蒸馏
- [x] [[主流大模型本地与服务端部署工具对比]] — vLLM、SGLang、TensorRT-LLM、Ollama、llama.cpp 选型与压测指标（TTFT / TPOT / 吞吐量）

## 06. 多模态大模型技术（VLM & Omni）
- [x] [[CLIP跨模态对比学习精读]] — 图文双塔对比预训练与零样本开放词汇迁移 *(计划扩充：SigLIP Sigmoid 损失改进)*
- [ ] *待补齐*：现代视觉语言大模型（VLM）架构演进——视觉编码器 + 连接器（MLP / Q-Former）+ 动态高分辨率切块（LLaVA / Qwen-VL / InternVL 范式）
- [ ] *待补齐*：原生多模态统一理解与生成架构（离散视觉 Token VQGAN、自回归+扩散混合架构 Transfusion 及端到端语音视频 Omni 模型）

## 07. 大模型科学评测、安全与可解释性
- [ ] *待补齐*：基准评测方法论、LLM-as-a-Judge 偏见校准（位置/长度/自我偏好）与预训练测试集污染检测
- [ ] *待补齐*：大模型幻觉成因剖析、越狱攻防（Jailbreak）安全护栏与定位知识编辑（ROME / MEMIT）
- [ ] *待补齐*：机械可解释性初探（Mechanistic Interpretability）——归纳头（Induction Heads）、稀疏自编码器（SAE）单义特征提取与激活引导（Activation Steering）
