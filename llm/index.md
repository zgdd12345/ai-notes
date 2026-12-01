---
title: 《大模型与多模态技术》导读与目录
date: 2026-11-30
updated: 2026-12-01
series: llm
status: growing
draft: false
aliases:
  - 大模型技术笔记
  - 大模型与多模态技术
tags:
  - llm
  - multimodal
  - world-model
  - decision-model
  - moc
---

# 《大模型与多模态技术》

> [!abstract] 本卷定位
> 对标 Stanford CS336（*Language Modeling from Scratch*）、CS224N、CMU 11-667 / 11-777、Hugging Face *The Ultra-Scale Playbook*、Raschka *LLMs & Reasoning Models from Scratch* 以及浙大 `Foundations-of-LLMs` / Datawhale `happy-llm`，按现代基座模型全生命周期与前沿决策演进系统拆解：**语言建模与表征基础 → 现代基座架构改造 → 预训练缩放定律与数据动力学 → 万卡集群 5D 并行 → 指令微调与高效适配（PEFT） → 偏好对齐与慢思考推理强化（DPO / RLVR / GRPO） → AI 算力服务器与推理引擎 → 多模态与全模态（VLM & Omni） → 视频生成与世界模型 → 决策基础模型与具身智能（DT / Diffusion Policy / VLA / TabPFN / LDM） → 科学评测、安全与机械可解释性**。
>
> **边界约定**：应用层的上下文工程、生产级 RAG 管线与软件智能体统一归入第四卷 [[agent-harness/index|《AI Agent 与 Harness Engineering》]]；底层自动微分、标准 Transformer、扩散与强化学习通用原语见第二卷 [[deep-learning/index|《深度学习原理与现代架构》]]。

---

## 01. 语言建模基础、分词与表征范式
- [x] [[大模型经典论文与演进路线图]] — 统计 N-gram → 预训练语言模型（Encoder-only / Encoder-Decoder / Decoder-only 因果掩码优势）与核心论文谱系
- [ ] *待补齐*：自回归概率建模、困惑度（Perplexity, PPL）信息论解释与解码采样策略全景（Greedy / Beam Search / Temperature / Top-$k$ / Top-$p$ / Min-$p$ / 重复惩罚）
- [ ] *待补齐*：分词器（Tokenizer）原理与词表工程——Byte-level BPE / WordPiece / Unigram 算法拆解、中英文压缩率权衡、数字切分与多语言词表扩充
- [ ] *待补齐*：规模涌现、上下文学习（In-Context Learning 隐式梯度下降视角）与思维链（CoT）基座激发边界
- [ ] *待补齐*：文本稠密表征（Embedding）与重排模型（Reranker）训练原理——双塔 InfoNCE 对比预训练 vs Cross-Encoder 精排、难负例挖掘与 Matryoshka 嵌套维度表征（支撑 [[agent-harness/index|第四卷 RAG 检索底座]]）

## 02. 现代基座架构演进与长上下文机制
- [ ] *待补齐*：归一化与门控前馈网络改造——Pre-Norm vs Post-Norm 梯度方差推导、RMSNorm、QK-Norm 与 SwiGLU 参数等量换算（前置：[[深入理解Normalization]]）
- [ ] *待补齐*：旋转位置编码（RoPE）复数推导与长上下文频域外推（Position Interpolation / NTK-aware 缩放 / YaRN 温度修正；前置：[[Transformer位置编码]]）
- [ ] *待补齐*：KV 压缩注意力架构演进——MHA → MQA → GQA 分组查询注意力 → DeepSeek **MLA（多头潜在注意力与矩阵吸收完整推导）**
- [ ] *待补齐*：IO 感知注意力算子——FlashAttention（1/2/3）HBM-SRAM 访存账本、分块 Tiling 在线 Softmax 等价推导与 Triton Kernel 设计直觉
- [ ] *待补齐*：线性注意力、混合状态空间基座（Mamba-2 / Gated DeltaNet 混合层配比）与多 Token 预测（MTP）机制
- [ ] *待补齐*：稀疏混合专家模型（MoE）通用架构——Top-$K$ 门控路由、辅助损失 vs 无损动态偏置负载均衡、细粒度专家切分与共享专家隔离
- [x] [[GLM-5.2：面向长程任务的稀疏注意力与MoE架构]] — 前沿基座综合拆解：744B MoE、DeepSeek 稀疏注意力（DSA）、IndexShare 跨层复用与 MTP

## 03. 预训练工程：缩放定律、数据管线与训练动力学
- [x] [[大模型参数量与显存占用计算]] — 各层参数精确核算、$6ND$ 计算量推导、训练四态显存账本（参数/梯度/优化器/激活）与推理显存估算
- [ ] *待补齐*：Scaling Laws 缩放定律演进——Kaplan vs Chinchilla 计算最优配比、面向推理部署成本最优的 Over-training 定律与高质量数据墙
- [ ] *待补齐*：万亿 Token 预训练数据工程——Common Crawl 网页抽取清洗、MinHash-LSH 模糊去重、质量分类器分级过滤、领域配比优化与合成数据
- [ ] *待补齐*：预训练超参动力学与数值稳定性——WSD（Warmup-Stable-Decay）调度器、$\mu$P 跨尺度超参零样本迁移、Loss Spike 成因治理与 **FP8 原生细粒度混合精度训练**
- [ ] *待补齐*：多阶段课程与持续预训练（Mid-training & CPT）——退火阶段（Annealing）提纯、渐进长窗口扩展、代码完形填空（FIM）及垂直领域持续预训练防遗忘

## 04. 超大规模分布式训练与集群并行（Ultra-Scale）
- [ ] *待补齐*：单卡训练显存极限压榨——激活值显存逐项算账、算子融合（Fused Cross-Entropy）与选择性激活重计算（Selective Activation Checkpointing）
- [ ] *待补齐*：显存分片数据并行——DDP 冗余瓶颈（前置：[[PyTorch分布式训练基础]]）、DeepSpeed ZeRO（Stage 1/2/3）通信账本、PyTorch FSDP 通信计算重叠与 CPU Offload
- [ ] *待补齐*：张量并行（TP）与序列并行（SP）——Megatron-LM 线性层行列切分、AllReduce 同步点分析、SP 切分归一化/Dropout 激活及机内高带宽约束
- [ ] *待补齐*：流水线并行（PP）与气泡消除调度——GPipe 微批次、1F1B 显存封顶、Interleaved 交织调度与 **DualPipe 双向前反向零气泡重叠**
- [ ] *待补齐*：上下文并行（CP）与专家并行（EP）——超长序列 Ring Attention / DeepSpeed-Ulysses 切分，以及 MoE 跨节点 All-to-All Dispatch/Combine 通信隐藏
- [ ] *待补齐*：万卡集群 5D 并行组合策略——`[DP, TP, PP, CP, EP]` 硬件拓扑映射推演、慢节点（Straggler）诊断与异步 Checkpoint 容错工程

## 05. 指令微调、参数高效适配与模型融合（SFT & PEFT）
- [x] [[大模型指令微调（Instruction Tuning）]] — 预训练目标错位修正、Chat Template 损失掩码、Packing 序列拼接防跨样本污染与高质量指令合成
- [x] [[LoRA与参数高效微调（PEFT）全景调研]] — Adapter、Prefix-Tuning、Prompt-Tuning 到低秩适配生态复杂度横评
- [x] [[低秩适应（LoRA）数学原理与技术演进综述]] — 内在低秩维度、入侵者维度谱分析及 LoRA+ / DoRA / PiSSA / rsLoRA / QLoRA NF4 全栈演进（数学前置：[[矩阵的秩]]、[[PCA主成分分析]]）
- [x] [[LoRA原论文精读笔记]] — 原论文实验控制变量、秩选择消融与非对称零初始化细节
- [ ] *待补齐*：微调稳定性、灾难性遗忘缓解（NEFTune / 数据回放）与高效微调工具链内核（LLaMA-Factory / Unsloth 算子优化）
- [ ] *待补齐*：多模型权重融合技术（Model Merging）——线性插值、SLERP 球面插值、Task Arithmetic 任务向量、TIES-Merging 符号冲突消解与 DARE 稀疏合并
- *本地草稿*：`LLaMA-Factory微调快速上手.md`

## 06. 偏好对齐与慢思考推理强化（Alignment & Reasoning RL）
- [x] [[大模型的指令对齐与偏好优化概览]] — Bradley-Terry 成对偏好建模、经典 PPO-RLHF 四模型对齐链路、对齐税与 Reward Hacking（前置：[[强化学习导论（EasyRL笔记）]]）
- [ ] *待补齐*：离线偏好优化算法谱系——直接偏好优化（DPO）隐式奖励闭式推导、离线分布偏移局限及变体演进（IPO / KTO / SimPO / ORPO）
- [ ] *待补齐*：奖励信号工程与过程监督——结果奖励（ORM）vs 过程奖励模型（PRM）、生成式裁判（GenRM / Rubric）与可验证规则奖励（RLVR）
- [ ] *待补齐*：推理大模型强化学习——GRPO 去 Critic 组内相对优势估计、KL 估计器修正、长度偏置治理（Dr. GRPO / DAPO 动态采样与解耦 Clip）及长思维链（Long-CoT）反思涌现
- [ ] *待补齐*：测试时计算扩展（Test-Time Compute Scaling）与推理蒸馏——拒绝采样自举（STaR）、Best-of-$N$、树搜索（MCTS）、思考预算控制及长思维链向小模型蒸馏（R1-Distill）

## 07. AI 算力硬件、模型压缩与高性能推理引擎
- [ ] *待补齐*：AI 算力加速卡微架构与精度谱系——**NVIDIA 数据中心 GPU（A100 / A800 / H100 / H200 / Blackwell B200）** 与 **国产算力芯片（华为昇腾 Ascend 910B/910C、海光 DCU、寒武纪 MLU、摩尔线程）** 的计算单元、BF16/FP8/FP4 算力与 HBM 带宽对标
- [ ] *待补齐*：超节点机内互联、集群组网与异构软件栈——NVLink / NVSwitch vs 昇腾 HCCS 超节点拓扑、IB / RoCEv2 RDMA 组网及 CUDA/TensorRT vs CANN / MindIE / vLLM-Ascend 适配生态
- [x] [[KV Cache与内存调度机制]] — Prefill 计算受限 vs Decode 访存受限 Roofline 剖析、KV Cache 量化、RadixAttention 前缀树缓存共享与淘汰策略
- [x] [[vLLM核心原理：PagedAttention与连续批处理]] — 操作系统虚拟分页消除显存碎片、块表映射与 Continuous Batching 动态批调度
- [ ] *待补齐*：现代分布式推理架构——Chunked Prefill 分块预填充防阻塞、Prefill-Decode（PD）分离式跨机部署、KV 传输流水线与大规模跨节点 EP 推理
- [ ] *待补齐*：投机解码加速（Speculative Decoding / Medusa / EAGLE / MTP 自投机）与有限状态机结构化语法约束解码（FSM / XGrammar）
- [x] [[模型压缩技术：量化、剪枝与知识蒸馏]] — 激活离群值成因、PTQ/QAT 量化（GPTQ / AWQ / SmoothQuant / GGUF / FP8）、结构化剪枝与白盒/黑盒知识蒸馏
- [x] [[主流大模型本地与服务端部署工具对比]] — vLLM、SGLang、TensorRT-LLM、Ollama、llama.cpp 架构横评与生产压测指标（TTFT / TPOT / ITL / Goodput）

## 08. 多模态与原生全模态大模型（VLM & Omni）
- [x] [[CLIP跨模态对比学习精读]] — 图文双塔对比预训练、温度系数动力学、零样本迁移与后续演进 *(计划扩充：SigLIP Sigmoid 损失解耦与 BLIP-2 / Flamingo 桥接)*
- [ ] *待补齐*：现代视觉语言大模型（VLM）骨干设计——ViT 视觉编码 + 连接器（MLP / Pixel Shuffle 压缩）、原生动态高分辨率切块（AnyRes / NaViT）与多模态三维旋转位置编码（M-RoPE）
- [ ] *待补齐*：多模态后训练、长视频时空压缩（Video-LLM）与视觉幻觉对齐（OCR/GUI 细粒度感知增强与 MM-DPO/RLVR）
- [ ] *待补齐*：语音大模型与端到端全模态（Omni）架构——离散神经音频编解码器（RVQ）、级联管线 vs 原生语音语言模型及流式全双工视听交互
- [ ] *待补齐*：原生多模态统一理解与生成——离散视觉 Token 自回归路线（VQGAN / Chameleon）vs 自回归文本 + 连续扩散图像混合架构（Transfusion / Show-o）

## 09. 视频生成与世界模型（Video Generation & World Models）
- [ ] *待补齐*：视频生成基座架构（3D VAE 与 DiT）——因果时空压缩分词、Diffusion Transformer（DiT / MMDiT）架构演进与长视频时序一致性机制（Sora / Veo / Wan / HunyuanVideo 范式）
- [ ] *待补齐*：世界模型核心范式对决：像素生成派 vs 抽象潜空间派——状态转移与反事实因果建模 $P(s_{t+1} \mid s_{\le t}, a_t)$、视频物理仿真底座（NVIDIA Cosmos）vs 联合嵌入预测架构（LeCun V-JEPA 2）vs 潜空间想象（DreamerV3/V4）的算力账本与物理保真度边界
- [ ] *待补齐*：可交互世界模型与三维空间智能——无动作标注潜在动作建模（Latent Action Model）、实时可交互环境生成（Google Genie 2 / Genie 3）与 3D 空间几何表征（3DGS / 空间智能基座）
- [ ] *待补齐*：世界模型长程推演瓶颈与物理评测体系——自回归长时漂移（误差累积）、物理守恒幻觉治理、合成数据飞轮（Sim-to-Real）与基准评测（VBench / WorldArena）

## 10. 决策基础模型与具身智能（Decision & Embodied Foundation Models）
- [ ] *待补齐*：序列决策建模——离线强化学习困境、**Decision Transformer（DT）** 轨迹条件自回归生成 `(Return-to-Go, State, Action)`、长视野信用分配与大模型数值轨迹对齐（DecisionLLM；前置：[[强化学习导论（EasyRL笔记）]]）
- [ ] *待补齐*：生成式连续控制策略——多模态动作分布均值坍缩机理、**Diffusion Policy / DiT-Policy** 动作块（Action Chunking）去噪、流匹配（Flow Matching）高频控制与扩散策略强化微调（DPPO）
- [ ] *待补齐*：视觉-语言-动作大模型（VLA）与世界-动作模型（WAM）——从离散动作 Token（RT-2 / OpenVLA）到流匹配具身基座（$\pi_0$），以及在世界模型脑内沙盒中进行闭环策略优化（WMPO）
- [ ] *待补齐*：结构化、时序与生成式推荐决策基座——表格基础模型 **TabPFN v2**（合成结构化因果先验与表格上下文学习，对照 [[梯度提升决策树（GBDT与XGBoost）]]）、零样本时序预测基座（TimesFM / Chronos）与万亿参数生成式序列推荐（Meta HSTU）
- [ ] *待补齐*：单步校准判别决策模型（Large Decision Models, LDMs）——慢思考文本生成（System 2）vs 单次前向类型化决策（System 1）的延迟/成本账本、概率校准强化训练（RLCD）与生产路由/风控门控实践

## 11. 大模型科学评测、安全治理与机械可解释性
- [ ] *待补齐*：科学评测方法论与污染检测——核心基准体系（MMLU-Pro / LiveCodeBench / AIME）、LLM-as-a-Judge 偏见校准（位置/长度/自我偏好）、Arena Elo 统计原理与测试集污染检测
- [ ] *待补齐*：大模型幻觉机理、越狱攻防（Jailbreak 对抗后缀/多轮诱导）与安全对齐护栏（Constitutional AI / 输入输出分类护栏）
- [ ] *待补齐*：定位知识编辑与机器遗忘——MLP 键值记忆假说、ROME / MEMIT 局部权重闭式编辑与隐私合规机器遗忘（Machine Unlearning）
- [ ] *待补齐*：机械可解释性（Mechanistic Interpretability）——残差流读写视角、归纳头（Induction Heads）复制电路、叠加假说（Superposition）、稀疏自编码器（SAE）单义特征提取与激活引导（Activation Steering）
