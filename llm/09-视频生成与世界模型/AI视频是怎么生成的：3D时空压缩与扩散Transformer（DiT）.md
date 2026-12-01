---
title: "AI 视频是怎么生成的：3D 时空压缩与扩散 Transformer（DiT）"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - video-generation
  - dit
  - 3d-vae
  - flow-matching
  - sora
  - wan
---

# AI 视频是怎么生成的：3D 时空压缩与扩散 Transformer（DiT）

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 从生成单张静态图跨越到生成 10 秒 1080p 连贯视频，像素维度瞬间暴涨上百倍，传统 2D U-Net 彻底触及扩展天花板。Sora、Wan 与 HunyuanVideo 确立了现代视频基座的黄金范式：**3D 因果时空 VAE 压缩潜空间 + 全注意力/窗口时空 DiT + Rectified Flow 直线流匹配采样**。

---

## 1. 核心写作提纲（待展开）

1. **3D 因果时空变分自编码器（3D Causal VAE）算账**：例如空间 $8\times 8$、时间 $4\times$ 联合下采样（总压缩比 $4 \times 8 \times 8 = 256\times$），且为何必须用时间因果卷积防止未来帧泄露并支持任意长度流式编解码
2. **U-Net → DiT（adaLN-Zero 调制）→ MMDiT（文本与视频潜变量双流对称联合注意力 + 3D RoPE）架构演进图解**
3. **训练与采样效率加速**：从百步 DDPM 曲折去噪转向 **Flow Matching / Rectified Flow** 最优传输直线轨迹及移位时间步采样

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[Peebles & Xie (ICCV 2023) — Scalable Diffusion Models with Transformers (DiT)](https://arxiv.org/abs/2212.09748)** — 用 Transformer 取代扩散模型 U-Net 骨干并验证生成质量与计算 FLOPs 严格幂律扩展的奠基之作
- **[OpenAI Research (2024) — Video Generation Models as World Simulators (Sora Technical Report)](https://openai.com/index/video-generation-models-as-world-simulators/)** — OpenAI 提出 Spacetime Patches 统一变分辨率/变时长视频扩散并探讨物理世界模拟涌现的经典报告
- **[Wan Team (Alibaba, 2025) — Wan: Open and Advanced Large-Scale Video Generative Models](https://github.com/Wan-Video/Wan2.1)** — 开源旗舰视频生成基座 Wan 系列完整 3D Causal VAE、DiT 架构与数据并行技术报告

---

## 5. 关联知识节点

- **前置基础**：[[Vision Transformer（ViT）精读]]、[[一个模型既能看图聊天又能画画：统一理解与生成架构]]
- **延伸阅读**：[[什么是世界模型：生成逼真画面（Cosmos）还是预测抽象特征（JEPA）]]
