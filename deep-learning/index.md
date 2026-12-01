---
title: 《深度学习原理与现代架构》导读与目录
date: 2026-11-30
updated: 2026-12-01
series: deep-learning
status: growing
draft: false
aliases:
  - 深度学习基础笔记
  - 深度学习原理与现代架构
tags:
  - deep-learning
  - moc
---

# 《深度学习原理与现代架构》

> [!abstract] 本卷定位
> 对标 *Understanding Deep Learning*（Prince）、*Deep Learning: Foundations and Concepts*（Bishop）、*d2l v2* 与 Stanford CS231n / Berkeley CS182 体系，从**可微计算图**出发，系统构建**深层优化与泛化动力学 → 四大几何归纳偏置骨干（CNN / RNN & SSM & Transformer / GNN） → 自监督表征（SSL） / 深度生成（VAE~Diffusion） / 深度强化学习（MDP~PPO） → 视觉密集预测与 GPU 算力系统**。
>
> **前置参考**：通用线性代数与信息论见 [[machine-learning/index|《数理与统计机器学习》]]。

---

## 01. 可微计算与前馈神经网络
- [ ] *待补齐*：张量内存布局（Stride / 广播）与计算图基础
- [x] [[雅可比向量积]] — 雅可比矩阵、前向自动微分（JVP）与反向模式自动微分（VJP）
- [x] [[PyTorch梯度清零机制（zero_grad）]] — 反向传播梯度累加机制与微批次应用
- [ ] *待补齐*：多层感知机（MLP）、分段线性近似直觉与通用近似定理
- [x] [[Softplus激活函数]] — 平滑修正特性与梯度分析 *(计划扩充：Sigmoid / ReLU 族 / GELU / SwiGLU 演进对比)*
- [x] [[交叉熵损失函数（CrossEntropy）]] — 概率分布对齐度量 *(计划扩充：最大似然视角下的回归 MSE/Huber 与度量对比损失)*
- [x] [[PyTorch训练流程代码解析]] — `nn.Module`、`Dataset/DataLoader` 与标准训练验证循环

## 02. 深层网络优化、正则化与泛化动力学
- [ ] *待补齐*：深层信号传播方差分析与权重初始化（Xavier / Kaiming 初始化）
- [x] [[梯度下降与反向传播]] — 链式法则与梯度更新直觉 *(计划扩充：现代优化器演进 SGD+Momentum → Adam → AdamW → Muon 初识)*
- [x] [[Batch Size与学习率的关系]] — 梯度噪声尺度、线性/平方根缩放法则 *(计划扩充：Warmup 与 Cosine 退火调度)*
- [x] [[深入理解Normalization]] — 内部协变量偏移争议、BatchNorm / LayerNorm / RMSNorm 机制 *(计划扩充：残差跳连平滑损失曲面机理)*
- [ ] *待补齐*：显式正则化工具箱（权重衰减 Weight Decay、Dropout、Label Smoothing、Mixup）
- [ ] *待补齐*：现代深度学习泛化动力学——过参数化、双下降曲线（Double Descent）与隐式正则化

## 03. 卷积神经网络与空间归纳偏置
- [x] [[转置卷积（Transposed Convolution）]] — 上采样矩阵等价推导与棋盘效应 *(计划前置补齐：标准卷积算术、平移等变性、感受野与空洞卷积)*
- [x] [[可变形卷积网络（Deformable ConvNets）精读]] — 自适应空间采样偏移与几何形变建模
- [ ] *待补齐*：经典与现代 CNN 骨干演进（LeNet → AlexNet *(已有草稿)* → VGG → GoogLeNet → **ResNet 残差网络** → MobileNet / ConvNeXt）
- [x] [[视觉中的注意力机制（SE-SK-CBAM-NonLocal）]] — 通道重标定、动态核选择、混合域注意力与全局 Non-Local 桥梁
- *本地草稿*：`AlexNet学习笔记.md`、`CNN池化层改进随手记.md`

## 04. 序列、注意力与图网络原语
- [x] [[循环神经网络（RNN）]] — 序列隐状态递归、BPTT 随时间反向传播与长程梯度瓶颈
- [x] [[长短期记忆网络（LSTM）]] — 细胞状态门控机制 *(计划扩充：GRU 简化门控与线性状态空间模型 SSM / Mamba 核心直觉)*
- [ ] *待补齐*：Seq2Seq 编码-解码信息瓶颈与早期交叉注意力（Bahdanau / Luong Attention）
- [x] [[对Transformer的核心理解]] — QKV 检索视角、矩阵维度流转与 $\sqrt{d_k}$ 方差缩放推导
- [x] [[多头注意力机制（Multi-Head Attention）]] — 多表征子空间并行投影与置换等变性
- [x] [[Transformer位置编码]] — 打破置换不变性：绝对位置编码与正弦相对波长性质 *(RoPE 旋转编码见 [[llm/index|《大模型技术》第 02 章]])*
- [x] [[详解Transformer架构]] — 标准 Encoder-Decoder 掩码自注意力、前馈层与残差归一化全解
- [ ] *待补齐*：图神经网络（GNN）导论——消息传递机制（MPNN）、GCN、GAT 及“Transformer 即全连接图注意力”统一视角

## 05. 深度自监督表征学习（SSL）
- [ ] *待补齐*：深度度量学习与对比自监督（InfoNCE 互信息下界、SimCLR、MoCo 动量字典）
- [ ] *待补齐*：非对比自蒸馏与表征坍缩防范机制（BYOL、SimSiam、DINO 视觉涌现特性）
- [ ] *待补齐*：掩码图像建模（MAE）与联合嵌入预测架构（JEPA / 能量模型 EBM 直觉）

## 06. 深度生成模型原理
- [ ] *待补齐*：深度生成模型谱系全景（显式密度自回归/流模型 vs 变分推断 vs 隐式对抗 vs 去噪扩散）
- [ ] *待补齐*：自编码器（AE）、变分自编码器（VAE / ELBO 推导 / 重参数化技巧）与离散编码（VQ-VAE）
- [ ] *待补齐*：生成对抗网络（GAN 极小极大博弈、模式崩溃与 WGAN Wasserstein 距离）
- [x] [[pix2pix条件生成对抗网络论文精读]] — 成对图像翻译、PatchGAN 局部判别器与 L1 重建复合损失
- [x] [[CycleGAN无配对图像翻译论文精读]] — 循环一致性损失（Cycle Consistency）与无监督跨域风格转换
- [ ] *待补齐*：去噪扩散模型（DDPM 马尔可夫推导、分数匹配视角、DDIM 加速、Latent Diffusion / DiT 基础与 Flow Matching；视频基座与世界模型见 [[llm/index|《大模型技术》第 09 章]]）

## 07. 深度强化学习基础
- [x] [[强化学习导论（EasyRL笔记）]] — 智能体-环境交互、马尔可夫决策过程（MDP）、折扣回报与贝尔曼方程
- [ ] *待补齐*：基于价值的深度强化学习（蒙特卡洛 vs 时序差分 TD、Q-Learning、DQN 经验回放与目标网络）
- [ ] *待补齐*：策略梯度定理、REINFORCE 基线减方差、Actor-Critic 与广义优势估计（GAE）
- [ ] *待补齐*：近端策略优化（PPO）——重要性采样修正、信赖域直觉与 PPO-Clip 目标函数（直连 [[llm/index|《大模型技术》第 06 章 RLHF/GRPO]]）
- [ ] *待补齐*：基于模型的强化学习初探（Model-Based RL：环境状态转移建模、RSSM 潜空间想象与 Dreamer 直觉；世界模型与决策基础模型见 [[llm/index|《大模型技术》第 09–10 章]]）

## 08. 计算机视觉密集预测与视觉基座
- [x] [[ImageNet数据集介绍]] & [[ImageNet数据集处理实践]] — 大规模视觉基准结构与预处理工程管线
- [x] [[Vision Transformer（ViT）精读]] — 图像 Patch 序列化、Cls Token 与归纳偏置权衡
- [x] [[Swin Transformer精读]] — 层次化特征图与移位窗口自注意力（W-MSA / SW-MSA）线性复杂度机制
- [x] [[目标检测基础]] — 锚框（Anchor）、IoU 度量族、NMS 后处理与 Two-Stage / One-Stage 范式对比
- [x] [[Faster R-CNN学习笔记]] — 区域提议网络（RPN）与 RoI Pooling 两阶段检测经典架构
- [x] [[YOLO核心原理笔记]] & [[YOLO系列演进原理]] — 网格端到端回归与 YOLO 家族演进脉络 *(计划补齐：DETR 集合预测端到端检测)*
- [x] [[特征对齐金字塔网络（FaPN）精读]] — 多尺度特征上采样错位校准与可变形特征对齐
- [x] [[小目标检测基础]] → [[小目标检测文献综述（2023）]] → [[小目标检测综述：通用、医学与工业场景]]
- [x] [[Dice损失函数（DiceLoss）]] — 像素级分割类别极度不平衡下的集合重叠度优化
- [x] [[全卷积网络（FCN）学习笔记]] — 稠密像素预测开山之作与跨层跳跃特征融合 *(计划补齐：U-Net 对称编码解码结构)*
- [x] [[Segment Anything（SAM）精读]] — 可提示分割任务定义、轻量掩码解码器与三阶段 Data Engine 数据飞轮
- [x] [[堆叠沙漏网络（Stacked Hourglass）姿态估计精读]] — 多尺度对称下采样-上采样与中间监督人体关键点热力图回归
- [x] [[全景图像拼接（Panoramic Image Mosaics）]] — 选修延伸：RANSAC 单应性配准、APAP 局部形变与多频段融合
- *本地草稿*：`Torchvision常用组件.md`、`ViT结构速览笔记.md`、`Focal损失函数（FocalLoss）.md`、`SegFormer语义分割笔记.md`

## 09. 深度学习系统与计算优化
- [x] [[Conda虚拟环境管理速查]] — 多环境隔离规范 *(计划扩充：现代 Python 极速工具链 `uv` 与随机种子可复现工程)*
- [x] [[CUDA编程与GPU算力基础]] — Thread/Block/Grid 层次、SRAM vs HBM 访存层次与算术强度（Roofline 模型直觉）
- [x] [[Apple Silicon MPS（Metal）加速核心原理]] — 统一内存架构（UMA）零拷贝特性与 PyTorch MPS 算子调度
- [ ] *待补齐*：单卡显存账本剖析、自动混合精度训练（FP16 / BF16 / GradScaler）、梯度累积与激活检查点（Activation Checkpointing）
- [x] [[PyTorch分布式训练基础]] — 集合通信原语（AllReduce）与 DDP 梯度桶异步同步机制 *(ZeRO / FSDP / 5D 并行见 [[llm/index|《大模型技术》第 04 章]])*
- [x] [[ONNX中间表示与跨平台部署]] — 计算图静态导出与跨后端推理 *(计划扩充：`torch.compile` / Triton 算子融合导论)*
