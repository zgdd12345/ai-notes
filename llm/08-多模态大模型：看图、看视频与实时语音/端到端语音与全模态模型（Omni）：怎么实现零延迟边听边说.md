---
title: "端到端语音与全模态模型（Omni）：怎么实现零延迟边听边说"
date: 2026-12-01
updated: 2026-12-01
series: llm
status: seed
draft: true
aliases: []
tags:
  - multimodal
  - omni
  - speech-llm
  - audio-codec
  - realtime-api
---

# 端到端语音与全模态模型（Omni）：怎么实现零延迟边听边说

> [!abstract] 核心直觉（草稿预埋 · 待填充）
> 传统的 `ASR 语音转字 → LLM 思考 → TTS 字转语音` 三级串联管线不仅首包延迟破 2 秒，还把说话人的叹气、讽刺语调、情绪停顿与环境音丢得一干二净。原生全模态（GPT-4o / Qwen-Omni / Moshi）通过神经音频离散编码与双轨文本-音频流，实现了毫秒级随时打断的全双工共情交互。

---

## 1. 核心写作提纲（待展开）

1. **语音模态表示双基石**：连续声学特征（Mel 频谱 + Whisper 编码器，适合听觉理解）vs **残差矢量量化神经音频编解码器（RVQ Codec：SoundStream / EnCodec / Mimi，多层码本分层表征语义与声学细节，适合离散自回归发声）**
2. **端到端语音生成核心难题——帧率错配与智能退化**：1 秒语音对应 12.5–50 帧多码本音频 Token，而文本仅 3–5 个词；**Interleaved Text-Audio / Thinker-Talker 双塔解耦（如 Qwen2.5-Omni）** 如何用内部隐藏文本引导保住语言智商同时零延迟流式发声？
3. **实时全双工（Full-Duplex）工程协议**：WebRTC 低延迟传输、服务端 VAD 语音活动检测与用户随时插话打断状态清理

## 2. 数学原理与架构机制推导

<!-- 待填充：结合公式推导、张量维度（Shape）流转与直观图表展开 -->

## 3. 显存/带宽定量账本与工程边界

<!-- 待填充：按 llm/AGENTS.md 规范给出具体模型规模下的显存/通信/Roofline 算账与踩坑边界 -->

---

## 4. 权威官方文档、公开课与经典论文参考（References）

- **[OpenAI API Docs — Realtime API & Voice Agents Guide](https://developers.openai.com/api/docs/guides/realtime)** — OpenAI 官方 WebRTC / WebSocket 端到端低延迟语音多模态会话与工具调用架构文档
- **[Défossez et al. (Kyutai, 2024) — Moshi: A Speech-Text Foundation Model for Real-Time Dialogue](https://arxiv.org/abs/2410.00037)** — 首个完全公开双流全双工实时语音大模型架构、Mimi 语义声学联合分词器与 Inner Monologue 机制的论文
- **[Xu et al. (Qwen Team, 2025) — Qwen2.5-Omni Technical Report](https://arxiv.org/abs/2503.20215)** — 详解 Thinker-Talker 解耦架构与 TMRoPE 音视频时间同步对齐的全模态开源基座报告

---

## 5. 关联知识节点

- **前置基础**：[[视觉语言大模型（VLM）怎么搭：看清高清大图与多维位置编码]]
- **延伸阅读**：[[一个模型既能看图聊天又能画画：统一理解与生成架构]]
