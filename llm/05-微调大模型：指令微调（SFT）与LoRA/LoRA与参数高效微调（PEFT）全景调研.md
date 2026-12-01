---
title: LoRA 与参数高效微调（PEFT）全景调研
date: 2026-11-30
updated: 2026-11-30
series: llm
status: growing
draft: false
aliases:
  - LoRA技术综述
tags:
  - llm
  - lora
  - peft
---

## 引言

近年来，大规模预训练模型（尤其是大型语言模型，LLM）的微调需求激增。然而，全参数微调（对模型所有参数进行重新训练）在实践中往往不可行，原因是模型参数量巨大导致训练成本和部署开销过高[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=tasks%20or%20domains,LoRA)。以GPT-3 (1750亿参数)为例，为每个下游任务训练一个独立的微调模型在存储和计算上都近乎不可承受[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=tasks%20or%20domains,LoRA)。针对这一挑战，Hu等人于2021年提出了**LoRA（Low-Rank Adaptation）** 方法[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=parameters%2C%20is%20prohibitively%20expensive,We%20also)。LoRA通过**冻结预训练模型权重，仅注入少量可训练的低秩矩阵**来表示模型的增量更新，大幅减少下游任务需训练的参数量[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=parameters%2C%20is%20prohibitively%20expensive,We%20also)。实验表明，LoRA能以极少的可训练参数达到与全参数微调相当甚至更好的效果[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=GPT,We%20also)。由于高效且性能优异，LoRA迅速成为大模型参数高效微调（PEFT）领域的核心方法之一[arxiv.org](https://arxiv.org/abs/2404.13628#:~:text=,identity%20of%20LoRAs%2C%20thereby%20yielding)。

 

LoRA的优势是显著的：首先，**训练开销低、内存占用小**，使得在消费级硬件上微调大模型成为可能[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Low,some%20advantages%20over%20previous%20methods)。其次，**产出的模型增量体积小**（仅数MB而非数百GB），便于存储和部署[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=,tuned%20models%20together%20at%20runtime)。再次，由于LoRA模块以插件形式存在，还**支持组合多个已微调的LoRA模块**以实现能力的复用和叠加[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=hardware.%20,tuned%20models%20together%20at%20runtime)。例如，社区项目Alpaca-LoRA通过LoRA在一块普通GPU上重现了Stanford Alpaca的指令微调效果，证明了在**消费级硬件**上对LLaMA等大模型进行廉价高效微调的可行性[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Fast,and%20perhaps%20composable%29%20outputs)。本综述将回顾LoRA自提出以来的发展，包括其技术原理、衍生的改进方法、应用于多任务和多模态的扩展方向，以及与其他参数高效微调方法的对比，最后列举代表性研究工作及其贡献。

## 技术原理：低秩适配的机制

**基本思想。** LoRA的核心思想是在不改动原模型权重的前提下，通过**低秩矩阵分解**近似模型在新任务上的参数更新[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=parameters%2C%20is%20prohibitively%20expensive,We%20also)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%9F%BA%E4%BA%8E%E6%AD%A4%EF%BC%8C%E6%88%91%E4%BB%AC%E5%81%87%E8%AE%BE%E6%9D%83%E9%87%8D%E7%9A%84%E6%9B%B4%E6%96%B0%E5%9C%A8%E9%80%82%E5%BA%94%E8%BF%87%E7%A8%8B%E4%B8%AD%E4%B9%9F%E5%85%B7%E6%9C%89%E4%BD%8E%E2%80%9C%E5%86%85%E5%9C%A8%E7%A7%A9%E2%80%9D%E3%80%82%E5%AF%B9%E4%BA%8E%E9%A2%84%E8%AE%AD%E7%BB%83%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5%20%20W%200%20%E2%88%88,min%28d%2C%20k%29%20r%E2%89%AAmin%28d%2Ck%29%E3%80%82)。具体而言，假设预训练模型中的某层权重矩阵为$W_0\in\mathbb{R}^{d\times k}$，LoRA引入两个小矩阵$B\in\mathbb{R}^{d\times r}$和$A\in\mathbb{R}^{r\times k}$（其中$r \ll \min(d,k)$）来表示权重增量$\Delta W$，并将其加到原权重上：  
W0+ΔW≈W0+B×A.W0​+ΔW≈W0​+B×A.  
在LoRA训练过程中，**预训练权重$W_0$被冻结不更新**，仅有低秩矩阵$A$和$B$含有可训练参数[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%9C%A8%E8%AE%AD%E7%BB%83%E8%BF%87%E7%A8%8B%E4%B8%AD%EF%BC%8C%20W%200%20W_0%20W,W_0%20x%20h%3DW%200%20x%EF%BC%8C%E6%88%91%E4%BB%AC%E4%BF%AE%E6%94%B9%E5%90%8E%E7%9A%84%E5%89%8D%E5%90%91%E4%BC%A0%E9%80%92%E5%8F%98%E4%B8%BA%EF%BC%9A)。前向计算时，原始输出$h = W_0 x$将被修改为$h' = W_0 x + BAx$，相当于在原模型的基础上添加一个经过低秩变换的“调整”[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%9C%A8%E8%AE%AD%E7%BB%83%E8%BF%87%E7%A8%8B%E4%B8%AD%EF%BC%8C%20W%200%20W_0%20W,W_0%20x%20h%3DW%200%20x%EF%BC%8C%E6%88%91%E4%BB%AC%E4%BF%AE%E6%94%B9%E5%90%8E%E7%9A%84%E5%89%8D%E5%90%91%E4%BC%A0%E9%80%92%E5%8F%98%E4%B8%BA%EF%BC%9A)[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=LoRA%20introduces%20two%20low,the%20adaptation%20as%20equation%20below)。由于$B$和$A$的秩很低，相比$W_0$本身（常为全秩矩阵），需要训练的参数量大幅减少[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=For%20a%20typical%20Transformer%20layer,number%20of%20trainable%20parameters%20by)。例如，在Transformer层维度$d=4096$、秩$r=16$的典型设置下，每层LoRA新增参数仅约13万（$4096\times16 + 16\times4096$），相对于全参数微调的约1677万，大幅降低了**99.2%** 的可训练参数[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=For%20a%20typical%20Transformer%20layer,number%20of%20trainable%20parameters%20by)。

 

**参数高效微调。** LoRA通过上述低秩适配实现了参数高效微调（PEFT）。与全量微调需要针对每个任务学习一整套参数$\Delta \Phi$不同，LoRA将任务特定的参数增量编码为远小于$|\Phi_0|$的参数集$\Theta$（即所有LoRA矩阵的参数）[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%85%B6%E4%B8%AD%E4%B8%80%E4%B8%AA%E4%B8%BB%E8%A6%81%E7%BC%BA%E7%82%B9%E6%98%AF%EF%BC%8C%E5%AF%B9%E4%BA%8E%E6%AF%8F%E4%B8%AA%E4%B8%8B%E6%B8%B8%E4%BB%BB%E5%8A%A1%EF%BC%8C%E5%BF%85%E9%A1%BB%E5%AD%A6%E4%B9%A0%E4%B8%80%E7%BB%84%E4%B8%8D%E5%90%8C%E7%9A%84%E5%8F%82%E6%95%B0%20%20%CE%94%20%CE%A6%20,3%20%E5%85%B7%E6%9C%89%E7%BA%A6%201750%20%E4%BA%BF%E5%8F%82%E6%95%B0%EF%BC%89%EF%BC%8C%E5%AD%98%E5%82%A8%E5%92%8C%E9%83%A8%E7%BD%B2%E5%A4%9A%E4%B8%AA%E7%8B%AC%E7%AB%8B%E7%9A%84%E5%BE%AE%E8%B0%83%E6%A8%A1%E5%9E%8B%E5%B0%86%E9%9D%9E%E5%B8%B8%E5%85%B7%E6%9C%89%E6%8C%91%E6%88%98%E6%80%A7%EF%BC%8C%E7%94%9A%E8%87%B3%E4%B8%8D%E5%8F%AF%E8%A1%8C%E3%80%82)。这样，**对模型的适应过程转化为对$\Theta$的优化**[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%85%B6%E4%B8%AD%E4%B8%80%E4%B8%AA%E4%B8%BB%E8%A6%81%E7%BC%BA%E7%82%B9%E6%98%AF%EF%BC%8C%E5%AF%B9%E4%BA%8E%E6%AF%8F%E4%B8%AA%E4%B8%8B%E6%B8%B8%E4%BB%BB%E5%8A%A1%EF%BC%8C%E5%BF%85%E9%A1%BB%E5%AD%A6%E4%B9%A0%E4%B8%80%E7%BB%84%E4%B8%8D%E5%90%8C%E7%9A%84%E5%8F%82%E6%95%B0%20%20%CE%94%20%CE%A6%20,3%20%E5%85%B7%E6%9C%89%E7%BA%A6%201750%20%E4%BA%BF%E5%8F%82%E6%95%B0%EF%BC%89%EF%BC%8C%E5%AD%98%E5%82%A8%E5%92%8C%E9%83%A8%E7%BD%B2%E5%A4%9A%E4%B8%AA%E7%8B%AC%E7%AB%8B%E7%9A%84%E5%BE%AE%E8%B0%83%E6%A8%A1%E5%9E%8B%E5%B0%86%E9%9D%9E%E5%B8%B8%E5%85%B7%E6%9C%89%E6%8C%91%E6%88%98%E6%80%A7%EF%BC%8C%E7%94%9A%E8%87%B3%E4%B8%8D%E5%8F%AF%E8%A1%8C%E3%80%82)。由于$|\Theta| \ll |\Phi_0|$，LoRA显著降低了训练开销和存储需求[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=)。论文报告中，使用Adam优化器微调GPT-3 175B时，LoRA将训练过程中所需的显存从约1.2TB降低到350GB，并将模型微调后的存储从350GB压缩到仅35MB（当$r=4$且只调节注意力层的Q、V投影矩阵时）[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E6%9C%80%E6%98%BE%E8%91%97%E7%9A%84%E4%BC%98%E5%8A%BF%E6%9D%A5%E8%87%AA%E4%BA%8E%E5%87%8F%E5%B0%91%E4%BA%86%E5%86%85%E5%AD%98%E5%92%8C%E5%AD%98%E5%82%A8%E7%9A%84%E4%BD%BF%E7%94%A8%E3%80%82%E5%AF%B9%E4%BA%8E%E4%BD%BF%E7%94%A8%20Adam%20%E4%BC%98%E5%8C%96%E5%99%A8%E8%AE%AD%E7%BB%83%E7%9A%84%E5%A4%A7%E5%9E%8B%20Transformer%EF%BC%8CVRAM%20%E4%BD%BF%E7%94%A8%E9%87%8F%E5%8F%AF%E4%BB%A5%E5%87%8F%E5%B0%91%E6%9C%80%E5%A4%9A,%E7%9A%84%E5%8A%A0%E9%80%9F%EF%BC%8C%E5%9B%A0%E4%B8%BA%E6%88%91%E4%BB%AC%E4%B8%8D%E9%9C%80%E8%A6%81%E4%B8%BA%E5%A4%A7%E5%A4%9A%E6%95%B0%E5%8F%82%E6%95%B0%E8%AE%A1%E7%AE%97%E6%A2%AF%E5%BA%A6%E3%80%82)。这意味着**GPU内存占用降低约2/3，模型存储大小减少了约1万倍**[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=decomposition%20matrices%20into%20each%20layer,We%20also)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E6%9C%80%E6%98%BE%E8%91%97%E7%9A%84%E4%BC%98%E5%8A%BF%E6%9D%A5%E8%87%AA%E4%BA%8E%E5%87%8F%E5%B0%91%E4%BA%86%E5%86%85%E5%AD%98%E5%92%8C%E5%AD%98%E5%82%A8%E7%9A%84%E4%BD%BF%E7%94%A8%E3%80%82%E5%AF%B9%E4%BA%8E%E4%BD%BF%E7%94%A8%20Adam%20%E4%BC%98%E5%8C%96%E5%99%A8%E8%AE%AD%E7%BB%83%E7%9A%84%E5%A4%A7%E5%9E%8B%20Transformer%EF%BC%8CVRAM%20%E4%BD%BF%E7%94%A8%E9%87%8F%E5%8F%AF%E4%BB%A5%E5%87%8F%E5%B0%91%E6%9C%80%E5%A4%9A,%E7%9A%84%E5%8A%A0%E9%80%9F%EF%BC%8C%E5%9B%A0%E4%B8%BA%E6%88%91%E4%BB%AC%E4%B8%8D%E9%9C%80%E8%A6%81%E4%B8%BA%E5%A4%A7%E5%A4%9A%E6%95%B0%E5%8F%82%E6%95%B0%E8%AE%A1%E7%AE%97%E6%A2%AF%E5%BA%A6%E3%80%82)。更重要的是，LoRA**对推理几乎没有额外开销**：训练完毕后，可将$W = W_0 + BA$直接合并存储，推理时仍按原结构计算，不引入额外算子延迟[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E6%97%A0%E9%A2%9D%E5%A4%96%E6%8E%A8%E7%90%86%E5%BB%B6%E8%BF%9F)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=LoRA%20%E5%9C%A8%E6%8E%A8%E7%90%86%E8%BF%87%E7%A8%8B%E4%B8%AD%E6%B2%A1%E6%9C%89%E9%A2%9D%E5%A4%96%E7%9A%84%E5%BB%B6%E8%BF%9F%E3%80%82%E6%88%91%E4%BB%AC%E5%8F%AF%E4%BB%A5%E6%98%BE%E5%BC%8F%E8%AE%A1%E7%AE%97%E5%B9%B6%E5%AD%98%E5%82%A8%20%20W%20%3D,W%200%20W_0%20W%200%EF%BC%8C%E8%BF%99%E6%98%AF%E4%B8%80%E4%B8%AA%E9%AB%98%E6%95%88%E7%9A%84%E6%93%8D%E4%BD%9C%EF%BC%8C%E5%87%A0%E4%B9%8E%E6%B2%A1%E6%9C%89%E5%86%85%E5%AD%98%E5%BC%80%E9%94%80%E3%80%82%E8%BF%99%E7%A1%AE%E4%BF%9D%E4%BA%86%E5%9C%A8%E6%8E%A8%E7%90%86%E8%BF%87%E7%A8%8B%E4%B8%AD%EF%BC%8C%E4%B8%8D%E4%BC%9A%E5%BC%95%E5%85%A5%E6%AF%94%E5%BE%AE%E8%B0%83%E6%A8%A1%E5%9E%8B%E6%9B%B4%E5%A4%9A%E7%9A%84%E5%BB%B6%E8%BF%9F%E3%80%82)。在需要切换任务时，只需减去当前LoRA增量再加上新任务的LoRA增量，即可在不改动基础模型的情况下高效加载新任务的能力[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E6%97%A0%E9%A2%9D%E5%A4%96%E6%8E%A8%E7%90%86%E5%BB%B6%E8%BF%9F)。

 

**性能表现。** LoRA在保证效率的同时，保持了出色的性能。Hu等人的实验表明，在多项NLP基准任务上，LoRA微调后模型的效果与全参数微调相当，某些任务上甚至略有提升[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=GPT,We%20also)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,%EF%BC%89%E3%80%82)。例如，在GPT-3上仅训练约0.3%（4.7M）的参数，LoRA在WikiSQL问答、MNLI自然语言推理、SAMSum摘要等任务上取得的准确率和Rouge得分几乎与全微调持平或更好[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,m%20%E4%B8%8A%E8%A1%A8%E7%8E%B0%E7%9B%B8%E4%BC%BC%EF%BC%8891.0%25%EF%BC%89%EF%BC%8C%E4%BD%86%E5%9C%A8%20WikiSQL%20%E4%B8%8A%E7%9A%84%E5%87%86%E7%A1%AE%E7%8E%87%E7%95%A5%E4%BD%8E%EF%BC%8871.3%25%EF%BC%89%E3%80%82Rouge%20%E5%BE%97%E5%88%86%E4%B9%9F%E6%AF%94%E5%AE%8C%E5%85%A8%E5%BE%AE%E8%B0%83%E7%95%A5%E4%BD%8E%E3%80%82)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,%EF%BC%89%E3%80%82)。相比之下，其他PEFT方法如只调节偏置的BitFit（训练14M参数）在部分任务上性能略逊，全局添加前缀向量的Prefix-Tuning在复杂任务上效果更差，而Houlsby提出的Adapter方法虽然性能尚可但增加了一定推理开销[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E4%B8%8A%E7%9A%84%E5%87%86%E7%A1%AE%E7%8E%87%E7%95%A5%E4%BD%8E%EF%BC%8871.3)[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=performs%20on,We%20also)。综合来看，LoRA以**极小的参数开销实现了接近甚至超越全量微调的效果**[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=)，在大模型微调中展现出卓越的效率和效果平衡。

## 核心发展方向

LoRA提出后，研究者围绕其展开了大量改进和扩展工作，主要集中在以下几个方向：

### 2.1 结构优化与改进变体

**QLoRA：量化低秩微调。** 2023年，Dettmers等人提出**QLoRA**[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is), 将LoRA与模型量化相结合，进一步降低大模型微调的资源需求[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is)。QLoRA通过将预训练模型权重压缩为4比特整数（引入了优化的4-bit NormalFloat数据类型和“双重量化”等技术），然后对**冻结的4-bit量化模型**反传梯度，只训练LoRA低秩适配器[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is)。这样一来，大幅削减了显存占用，使得**在单张48GB GPU上微调65B参数模型成为可能**[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is)。尽管底层模型被低精度表示，QLoRA微调后的性能几乎可达全16位精度微调的水平[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is)。基于QLoRA，他们微调得到的Guanaco模型在Vicuna基准上达到ChatGPT性能的99.3%，仅用单卡训练24小时[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=preserving%20full%2016,memory%20footprint%20by%20quantizing%20the)。QLoRA的成功证明了LoRA在**结合模型量化**时仍能保持高性能，并为资源受限环境下微调超大模型提供了可行方案。

 

**AdaLoRA：自适应秩分配。** LoRA原始实现通常为每个权重矩阵设定固定的秩$r$，这实际上**均匀分配**了各层的参数开销。然而，不同层对下游任务的重要性各异，固定秩可能不是最优分配[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=number%20of%20downstream%20tasks%20are,the%20form%20of%20singular%20value)。为此，Zhang等人在2023年提出**AdaLoRA**[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=overlook%20the%20varying%20importance%20of,models%20on%20natural%20language%20processing)。AdaLoRA通过引入**重要度评分**机制，**动态分配**有限的LoRA参数预算：重要的权重矩阵给予更高秩，不重要的则降低秩[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=overlook%20the%20varying%20importance%20of,We%20conduct%20extensive)。技术上，AdaLoRA以奇异值分解形式参数化LoRA更新，便于裁剪不重要更新的奇异值，从而削减次要部分的参数占用[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=propose%20AdaLoRA%2C%20which%20adaptively%20allocates,demonstrate%20that%20AdaLoRA%20manifests%20notable)。这一方法能够在不显著增加计算的情况下，根据任务需要**按层自适应调整LoRA容量**。实验结果显示，AdaLoRA在相同总参数预算下显著优于普通LoRA，尤其在极低参数预算的设置下提升明显[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=experiments%20with%20several%20pre,Our%20code%20is)。也就是说，AdaLoRA使LoRA的每一点参数都用在“刀刃上”，进一步提高了微调效率和任务适配能力。

 

**LoRA+：优化训练超参数。** 2024年，Hayou等人分析了LoRA在超宽神经网络中的行为，指出原始LoRA对所有适配矩阵$A$和$B$采用**相同学习率**可能导致学习低效[arxiv.org](https://arxiv.org/abs/2402.12354#:~:text=introduced%20in%20Hu%20et%20al,sim%24%202X)。基于随机矩阵理论，他们提出**LoRA+**，即对$A$和$B$采用**不同的学习率**按一定比例进行更新[arxiv.org](https://arxiv.org/abs/2402.12354#:~:text=A%20and%20B%20in%20LoRA,same%20computational%20cost%20as%20LoRA)。这一简单调整纠正了LoRA在无限宽度近似下的不匹配，提高了特征学习效率[arxiv.org](https://arxiv.org/abs/2402.12354#:~:text=introduced%20in%20Hu%20et%20al,sim%24%202X)。在多项实验中，LoRA+在计算开销几乎不变的情况下，实现了**1~2%的微调性能提升**，并将收敛速度提升约**2倍**[arxiv.org](https://arxiv.org/abs/2402.12354#:~:text=rate%20for%20A%20and%20B,same%20computational%20cost%20as%20LoRA)。LoRA+证明了一些细节超参数对LoRA效果的影响，并提供了低成本提升LoRA性能的思路。

### 2.2 任务适应性提升

**多LoRA融合与专家路由。** 随着LoRA的普及，研究者开始探索**组合多个LoRA模块**来适应**多任务或多域**场景[arxiv.org](https://arxiv.org/abs/2404.13628#:~:text=pre,based%20fusion%20exhibits)。直接对不同任务的LoRA结果进行算术合并往往会导致性能退化或相互干扰[arxiv.org](https://arxiv.org/abs/2404.13628#:~:text=the%20most%20prevalent%20fine,challenges%2C%20this%20paper%20introduces%20the)。为此，Wu等人提出**MoLE（Mixture of LoRA Experts）**方法，引入层级门控机制，有选择地激活不同任务的LoRA专家[arxiv.org](https://arxiv.org/abs/2404.13628#:~:text=of%20multiple%20LoRAs,substantiate%20the%20efficacy%20of%20MoLE)。MoLE可以被视为一种Mixture-of-Experts架构：每层拥有多个LoRA子专家，通过可训练的gate函数动态调整其加权，从而在不丢失各LoRA个性化能力的情况下实现有效融合[arxiv.org](https://arxiv.org/abs/2404.13628#:~:text=of%20multiple%20LoRAs,substantiate%20the%20efficacy%20of%20MoLE)。实验表明，在自然语言处理和视觉-语言等领域，MoLE比简单合并LoRA取得更好的性能[arxiv.org](https://arxiv.org/abs/2404.13628#:~:text=Mixture%20of%20LoRA%20Experts%20,substantiate%20the%20efficacy%20of%20MoLE)。类似地，Yang等人将多个任务的LoRA通过一个**路由网络**来选择，为每个输入token挑选最相关的LoRA专家，成功缓解了多任务微调中的梯度冲突问题，提升了模型在众多信息抽取任务上的持续学习能力[aclanthology.org](https://aclanthology.org/2025.findings-emnlp.718/#:~:text=Mixture%20of%20LoRA%20Experts%20for,knowledge%20transfer%20among%20IE%20tasks)[ijcai.org](https://www.ijcai.org/proceedings/2025/0772.pdf#:~:text=IJCAI%20www,To%20achieve)。这些研究体现了LoRA在**多任务/持续学习**环境中的适应性提升：通过巧妙设计的融合和路由策略，模型能够在共享底座上灵活调度多个LoRA插件，从而在不同任务间取得良好的表现和平衡。

 

**个性化与领域自适应。** LoRA还被用于提升模型对特定领域或风格的适应能力。例如，在生成式图像模型Stable Diffusion中，研究者应用LoRA训练出“风格迁移”模块，只需少量示例图像就能定制出特定艺术风格，推理时可动态加载不同风格LoRA来生成对应风格的图像[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Last%20month%20we%20blogged%20about,to%20create%20highly%20customized%20images)[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=LoRA%20technique%20to%20Stable%20diffusion%2C,to%20create%20highly%20customized%20images)。由于LoRA模块小巧且可组合，用户甚至可以**同时加载多个风格LoRA**实现风格叠加，生成混合特征的图像[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=hardware.%20,tuned%20models%20together%20at%20runtime)[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=you%20want%20an%20API%20to,was%20done%20with%20language%20models)。在大语言模型方面，社区已经涌现出大量针对不同领域和语言的LoRA适配模型（如医学问答LoRA、法律顾问LoRA等），用户可以按需将这些“小插件”合并到基础模型中，以赋予其相应领域知识，而无需训练整个模型。总的来说，LoRA的出现大大降低了定制大模型的门槛，开发者能够通过训练并分享小型LoRA模块，实现大模型的**个性化微调**和**领域快速迁移**。

### 2.3 多模态迁移与扩展

LoRA的理念也自然拓展到了**多模态模型**上。在多模态场景中，模型需要同时处理文本、图像等不同类型的输入，这通常依赖增加专门的视觉编码器或跨模态融合模块。LoRA提供了一种参数高效的途径，将这些新能力集成到现有模型中：

- **视觉注入到LLM：Vision-as-LoRA。** Wang等人（2025）提出的**VoRA (Vision as LoRA)** 将视觉处理能力以LoRA形式直接内嵌到语言模型中[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=,wise)。传统的多模态LLM架构往往需要一个外部视觉编码器，然后将提取的图像特征送入语言模型；而VoRA的做法是**在LLM内部添加视觉专用LoRA层**，使模型自身具备图像信息处理能力[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=,wise)。这些LoRA层在推理时可以无缝合并进LLM，从而避免了引入新模块的结构复杂性和额外开销[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=an%20LLM%20into%20an%20MLLM,wise)。VoRA还通过将预训练视觉Transformer (ViT) 的知识**蒸馏**到LoRA层中，加速了模型对视觉概念的学习[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=,model%20weights%20will%20be%20released)。结果表明，采用额外的预训练数据后，接入VoRA的多模态LLM性能可与传统“编码器+LLM”架构相媲美[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=Additionally%2C%20we%20apply%20bi,model%20weights%20will%20be%20released)。VoRA代表了一种**新颖范式**：利用LoRA机制为LLM赋予视觉能力，实现了模型在语言-视觉多模态上的统一。
    
- **多模态指令微调：以LLaVA为例。** 另一项工作LLaVA (Large Language and Vision Assistant)通过在开源Vicuna语言模型和CLIP视觉编码器间加入一个小型投影层，并使用**LoRA对整个多模态架构进行指令微调**[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=LLaVA,MLP)[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=The%20key%20insight%20for%20LoRA,architecture%2C%20which%20provides%20distinct%20purposes)。在LLaVA-1.5的设计中，研究者针对视觉编码器、语言模型以及二者之间的投影层**分别应用LoRA进行调节**[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=The%20key%20insight%20for%20LoRA,architecture%2C%20which%20provides%20distinct%20purposes)。这样做的好处是：LoRA可以在不破坏原有模型的情况下，**高效调整视觉编码器**以提取任务相关的图像特征，**微调语言模型**以更好地生成描述性文字，并**优化投影层**以改进跨模态对齐[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=The%20key%20insight%20for%20LoRA,architecture%2C%20which%20provides%20distinct%20purposes)。据报道，通过LoRA微调7B参数的LLaVA，多模态模型仅训练了约1.5%的参数，就能保持模型性能而显著降低训练显存需求和时间[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=Instead%20of%20updating%20all%207,suddenly%20managing%20massive%20computational%20burden)。这使得原本需要28GB以上显存的大模型多模态微调，变得在单张消费级GPU（如RTX 4090）上也可实现[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=Instead%20of%20updating%20all%207,suddenly%20managing%20massive%20computational%20burden)[ai.plainenglish.io](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=But%20here%E2%80%99s%20the%20interesting%20part,memory%20requirements%20and%20training%20time)。LLaVA的成功案例展示了LoRA在**视觉-语言模型**中的威力：只需极少的参数修改，就能让语言模型掌握视觉理解和描述能力，实现复杂的跨模态任务。
    
- **多语言模型扩展。** 在多语言场景下，LoRA同样展现出独特价值。对于支持多种语言的大模型，如果直接在所有语言上微调，很容易出现“多语言干扰”——模型容量被不同语言竞争，反而降低个别语言性能[arxiv.org](https://arxiv.org/abs/2506.21555#:~:text=advanced%20model%20architectures%20and%20available,results%20demonstrate%20that%20the%20proposed)。Li等人（2025）提出利用**LoRA语言专家**来高效微调Whisper多语种语音识别模型[arxiv.org](https://arxiv.org/abs/2506.21555#:~:text=sharing%20model%20capacity%20across%20them,agnostic%20scenarios%2C%20respectively)。具体做法是为每种语言预先训练一个LoRA模块（语言专家），然后通过**专家融合**或知识蒸馏的方式，将这些LoRA专家整合，以提升目标语言的识别性能[arxiv.org](https://arxiv.org/abs/2506.21555#:~:text=sharing%20model%20capacity%20across%20them,agnostic%20scenarios%2C%20respectively)。实验结果显示，与直接微调相比，引入LoRA语言专家后，模型在所关注语言上的错误率相对降低了10%–15%[arxiv.org](https://arxiv.org/abs/2506.21555#:~:text=framework%20for%20customized%20multilingual%20ASR,agnostic%20scenarios%2C%20respectively)。这说明，通过为不同语言定制LoRA适配器并灵活组合，模型能够更有效地**跨语言迁移**，缓解多语言模型中的干扰现象。同样地，在文本多语言任务上，也有工作采用类似思路：例如针对100多种语言的XLM-R模型，给每种语言训练独立LoRA模块，既保证了各语言的本地优化，又通过共享基础模型实现了参数高效的多语言支持。总之，LoRA使得**多语言模型**的适配更加弹性：开发者可以按语言加载相应LoRA，实现针对性增强，而不必在一个模型中硬塞下所有语言的优化。
    

### 2.4 与其他PEFT方法的对比

LoRA属于**参数高效微调（PEFT）**范畴，其它典型方法包括**Adapter微调**、**前缀微调（Prefix Tuning）**、**提示微调（Prompt Tuning）**、**BitFit**等。各方法在策略上有所不同，现比较如下：

- **结构插入 vs 参数分解：** Adapter方法（如Houlsby等人提出的Adapter层）是在每层Transformer中插入小型瓶颈网络，增加少量参数用于调整表示；LoRA则不添加新层，而是通过**低秩矩阵分解**直接近似权重的变化[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=which%20freezes%20the%20pre,We%20also)。因此LoRA不改变模型结构，没有额外的前向计算路径，而Adapter在推理时需要经过新插入的层，带来**额外的推理开销**[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=performs%20on,We%20also)。LoRA利用低秩近似达到与Adapter相近的表达能力，但推理效率更高[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=performs%20on,We%20also)。
    
- **参数高效程度：** Prompt Tuning和Prefix Tuning通过在输入序列或隐藏层前添加可训练向量来引导模型生成，训练参数只占几个词嵌入维度（百万级别），对大模型尤其节省参数。然而这类方法对于模型内部表示的改造有限，在复杂任务上往往需要结合其他技巧，性能有时落后于LoRA[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E4%B8%8A%E7%9A%84%E5%87%86%E7%A1%AE%E7%8E%87%E7%95%A5%E4%BD%8E%EF%BC%8871.3)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,%E4%B8%8A%E7%9A%84%E8%A1%A8%E7%8E%B0%E7%9B%B8%E5%AF%B9%E8%BE%83%E5%B7%AE%EF%BC%8C%E5%B0%A4%E5%85%B6%E6%98%AF%20PreEmbed%20%E6%A8%A1%E5%9E%8B%EF%BC%8C%E4%B8%8E%20LoRA%20%E5%92%8C%E5%AE%8C%E5%85%A8%E5%BE%AE%E8%B0%83%E7%9B%B8%E6%AF%94%E5%BE%97%E5%88%86%E6%98%BE%E8%91%97%E8%BE%83%E4%BD%8E%E3%80%82)。BitFit仅调节每层的偏置参数，参数量极少，但也因此在需要大幅改变模型行为的任务上表现受限[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,m%20%E4%B8%8A%E8%A1%A8%E7%8E%B0%E7%9B%B8%E4%BC%BC%EF%BC%8891.0%25%EF%BC%89%EF%BC%8C%E4%BD%86%E5%9C%A8%20WikiSQL%20%E4%B8%8A%E7%9A%84%E5%87%86%E7%A1%AE%E7%8E%87%E7%95%A5%E4%BD%8E%EF%BC%8871.3%25%EF%BC%89%E3%80%82Rouge%20%E5%BE%97%E5%88%86%E4%B9%9F%E6%AF%94%E5%AE%8C%E5%85%A8%E5%BE%AE%E8%B0%83%E7%95%A5%E4%BD%8E%E3%80%82)[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E4%B8%8A%E7%9A%84%E5%87%86%E7%A1%AE%E7%8E%87%E7%95%A5%E4%BD%8E%EF%BC%8871.3)。相较之下，LoRA在一个层的大权重矩阵上仍保留一定维度的可学习自由度（由秩$r$控制，可按需选取），因此在**参数数量和效果**之间提供了更好的折中：既大幅减少参数（典型LoRA只训练百万量级参数），又能保持接近全微调的表现[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,%EF%BC%89%E3%80%82)。
    
- **任务通用性与灵活性：** LoRA体现出很强的**通用性**和**可组合性**。一方面，LoRA可应用于神经网络中的任意线性层，Transformer的Self-Attention投影和FFN层都可利用LoRA调节[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%8E%9F%E5%88%99%E4%B8%8A%EF%BC%8C%E6%88%91%E4%BB%AC%E5%8F%AF%E4%BB%A5%E5%B0%86%20LoRA%20%E5%BA%94%E7%94%A8%E4%BA%8E%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E4%B8%AD%E7%9A%84%E4%BB%BB%E4%BD%95%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5%E5%AD%90%E9%9B%86%EF%BC%8C%E4%BB%A5%E5%87%8F%E5%B0%91%E5%8F%AF%E8%AE%AD%E7%BB%83%E5%8F%82%E6%95%B0%E7%9A%84%E6%95%B0%E9%87%8F%E3%80%82%E5%9C%A8%20Transformer%20%E6%9E%B6%E6%9E%84%E4%B8%AD%EF%BC%8C%E8%87%AA%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%A8%A1%E5%9D%97%E4%B8%AD%E7%9A%84%E5%9B%9B%E4%B8%AA%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5,%E3%80%82%E8%87%B3%E4%BA%8E%E9%80%82%E9%85%8D%20MLP%20%E5%B1%82%E3%80%81LayerNorm%20%E5%B1%82%E4%BB%A5%E5%8F%8A%E5%81%8F%E5%B7%AE%E6%9D%83%E9%87%8D%E7%9A%84%E5%AE%9E%E8%AF%81%E7%A0%94%E7%A9%B6%EF%BC%8C%E5%88%99%E7%95%99%E5%BE%85%E6%9C%AA%E6%9D%A5%E5%B7%A5%E4%BD%9C%E3%80%82)（原始论文中主要调节注意力层权重，并指出也可以扩展到FFN等层[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%8E%9F%E5%88%99%E4%B8%8A%EF%BC%8C%E6%88%91%E4%BB%AC%E5%8F%AF%E4%BB%A5%E5%B0%86%20LoRA%20%E5%BA%94%E7%94%A8%E4%BA%8E%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E4%B8%AD%E7%9A%84%E4%BB%BB%E4%BD%95%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5%E5%AD%90%E9%9B%86%EF%BC%8C%E4%BB%A5%E5%87%8F%E5%B0%91%E5%8F%AF%E8%AE%AD%E7%BB%83%E5%8F%82%E6%95%B0%E7%9A%84%E6%95%B0%E9%87%8F%E3%80%82%E5%9C%A8%20Transformer%20%E6%9E%B6%E6%9E%84%E4%B8%AD%EF%BC%8C%E8%87%AA%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%A8%A1%E5%9D%97%E4%B8%AD%E7%9A%84%E5%9B%9B%E4%B8%AA%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5,%E3%80%82%E8%87%B3%E4%BA%8E%E9%80%82%E9%85%8D%20MLP%20%E5%B1%82%E3%80%81LayerNorm%20%E5%B1%82%E4%BB%A5%E5%8F%8A%E5%81%8F%E5%B7%AE%E6%9D%83%E9%87%8D%E7%9A%84%E5%AE%9E%E8%AF%81%E7%A0%94%E7%A9%B6%EF%BC%8C%E5%88%99%E7%95%99%E5%BE%85%E6%9C%AA%E6%9D%A5%E5%B7%A5%E4%BD%9C%E3%80%82)）。这一点使LoRA适用于NLP、CV、语音等各类模型。另一方面，LoRA作为插件可以**动态启用或禁用**，允许在单个基础模型上维护多个任务的LoRA模块并随需切换[blog.csdn.net](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=VRAM%20%E6%B6%88%E8%80%97%E4%BB%8E%201,%E7%9A%84%E5%8A%A0%E9%80%9F%EF%BC%8C%E5%9B%A0%E4%B8%BA%E6%88%91%E4%BB%AC%E4%B8%8D%E9%9C%80%E8%A6%81%E4%B8%BA%E5%A4%A7%E5%A4%9A%E6%95%B0%E5%8F%82%E6%95%B0%E8%AE%A1%E7%AE%97%E6%A2%AF%E5%BA%A6%E3%80%82)。这一特性是其他方法很难实现的：例如Prefix/Prompt通常固定作用于一个任务，切换任务需要重新加载对应的前缀；Adapter虽然也可切换但每层多个Adapter的管理更加复杂。而LoRA仅需按任务存储一组低秩矩阵，并在推理前合并到模型即可，无缝便捷。上述优势使LoRA在需要**多任务并行**或**个性化配置**的场景下更具吸引力[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=hardware.%20,tuned%20models%20together%20at%20runtime)。
    

综上，LoRA以其**结构无侵入、参数高效、性能出色、组合灵活**等优点，在PEFT众方法中脱颖而出，成为当前大模型微调的首选方案之一。在未来，LoRA也可能与其他PEFT手段结合，如与Prompt Tuning联合以进一步提升效果，或与Adapter模块混合用于不同层次的调优，形成新的混合微调范式。

## 应用场景

LoRA的出现显著拓展了大模型在各领域的可用性。下面简要列举LoRA在主要领域中的典型应用：

- **自然语言处理（NLP）：** LoRA最初在NLP任务上验证，其应用范围涵盖了分类、问答、对话生成等各类任务。研究者通过LoRA微调如BERT、GPT-2、GPT-3等模型，在GLUE基准、翻译、阅读理解等任务上取得与全微调相当的成绩[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=GPT,We%20also)。在大规模对话模型方面，LoRA被用于快速微调基础LLM以适应特定风格或指令。例如，Stanford Alpaca项目使用LoRA将一个7B参数的LLaMA模型调整为遵循指令的聊天助手，大幅降低了训练成本。开源社区大量复现此过程，如Alpaca-LoRA、Vicuna等模型皆利用LoRA以极低资源完成对LLaMA的指令调校，实现了类似ChatGPT的问答能力[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Fast,and%20perhaps%20composable%29%20outputs)。此外，一些工作将LoRA用于增量地学习新知识，或结合知识蒸馏将外部知识融入大型语言模型，使模型能够持续更新知识库而无需重新训练全部参数。
    
- **计算机视觉（CV）：** 尽管LoRA提出时主要面向NLP，但低秩适配思想同样适用于视觉模型。ViT、ResNet等模型在图像分类、目标检测任务上也可通过LoRA高效微调。例如，在迁移学习中，用LoRA微调预训练的视觉Transformer以适应新数据集，取得接近全微调的精度，但训练参数量显著减少。这对于模型部署在边缘设备上尤为有利，可根据新环境快速调整。生成模型领域，LoRA在**个性化图像生成**中大放异彩。正如前文所述，LoRA已成为Stable Diffusion社区训练风格模型的标准工具[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Last%20month%20we%20blogged%20about,to%20create%20highly%20customized%20images)。用户仅需少量样本图像，就能训练一个LoRA模块来注入特定角色或画风，然后在推理时将其应用到基础扩散模型，生成包含该风格的新图像[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Last%20month%20we%20blogged%20about,to%20create%20highly%20customized%20images)。多个风格LoRA还能级联组合，实现丰富的创意效果[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=LoRA%20technique%20to%20Stable%20diffusion%2C,to%20create%20highly%20customized%20images)[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=you%20want%20an%20API%20to,was%20done%20with%20language%20models)。相比传统fine-tune需要拷贝整个扩散模型（数GB）来实现一个新风格，LoRA仅需保存几MB的差异，这对传播和共享模型定制成果极为有利。因此可以说，LoRA推动了视觉领域**小样本定制**和**模型个性化**的风潮。
    
- **多语言和语音技术：** 在机器翻译和多语言预训练模型（如mBERT、XLM-R）方面，LoRA被用于高效地在单一语言上微调模型以提高特定语言的表现。通过为每种新语言训练专门的LoRA适配器，研究者能够避免对整模型的干扰，提升低资源语言的性能。例如，有工作报告在XLM模型上对印地语等低资源语言应用LoRA微调，使模型的生成困惑度显著下降，同时对其他语言几乎无负面影响。这种**语言定制LoRA**思路还能用于多语言ASR，如前文提到的对Whisper模型加入各语言LoRA专家[arxiv.org](https://arxiv.org/abs/2506.21555#:~:text=sharing%20model%20capacity%20across%20them,agnostic%20scenarios%2C%20respectively)。结果表明，相较直接微调一个多语种模型，LoRA专家可以更好地区分各语言特性，提高识别准确率[arxiv.org](https://arxiv.org/abs/2506.21555#:~:text=sharing%20model%20capacity%20across%20them,agnostic%20scenarios%2C%20respectively)。在语音合成、语者适配等任务中，LoRA也开始受到关注：通过微调TTS模型的部分层（如解码器自注意力层）的LoRA，可赋予模型模仿某一特定说话人的声音，而不影响其他声音合成能力。这些探索显示LoRA为**多语言处理**和**个性化语音**提供了新手段，使一个基础模型能灵活服务于多种语言和风格，而维护成本依然低廉。
    
- **科研和工业部署：** LoRA在产业界也获得了迅速应用。许多云服务和机器学习平台（如Hugging Face的PEFT库）都集成了LoRA，方便开发者对预训练模型进行轻量级微调并部署。LoRA微调模型的**小文件大小**便于通过网络分发，下游用户只需获取LoRA权重并应用到公共基础模型上即可复现微调效果[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=,tuned%20models%20together%20at%20runtime)。这大大促进了开源模型生态：社区中涌现出海量LoRA权重分享（语言模型的对话风格LoRA、视觉模型的艺术风格LoRA、音频模型的音色LoRA等）。这些LoRA模块成为一种**可交换的知识单元**，通过组合它们可以快速孵化出新功能的模型。可以预见，在大模型部署愈加广泛的未来，LoRA将作为重要工具被用于定制模型以满足垂直领域的需求，如企业专用对话模型、医学影像分析模型等，实现**低成本高效率**的模型开发与迭代。
    

## 代表性研究与贡献

以下列出LoRA技术发展过程中具有代表性的研究工作及其主要贡献：

1. **LoRA: Low-Rank Adaptation of Large Language Models (Hu et al., 2021)** – LoRA原始论文[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=parameters%2C%20is%20prohibitively%20expensive,We%20also)。提出通过冻结预训练模型权重、注入可训练的低秩分解矩阵来高效微调大模型，实现**训练参数减少约10000倍，显存占用降低3倍**，性能与全微调相当且无额外推理开销[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=decomposition%20matrices%20into%20each%20layer,We%20also)。该工作奠定了PEFT领域的重要基础，证明了大型Transformer在下游适配中存在低秩结构可被利用[arxiv.org](https://arxiv.org/abs/2106.09685#:~:text=GPT,We%20also)。
    
2. **Alpaca-LoRA 项目 (Eric J. Wang等人, 2023)** – 首批将LoRA应用于大语言模型指令微调的开源项目[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Fast,and%20perhaps%20composable%29%20outputs)。该项目使用LoRA在LLaMA-7B上重现了Stanford Alpaca指令跟随模型，以**极低的计算资源**达到类似ChatGPT的效果[replicate.com](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Fast,and%20perhaps%20composable%29%20outputs)。Alpaca-LoRA证明了LoRA在**消费级硬件**上微调LLM的可行性，催生了众多后续模型（如中文Alpaca、日语Alpaca等各语言版本）的涌现[github.com](https://github.com/tloen/alpaca-lora#:~:text=%2A%207B%3A%20%2A%203%EF%B8%8F%E2%83%A3%20https%3A%2F%2Fhuggingface.co%2Ftloen%2Falpaca,alpaca)。这一实践加速了社区对LoRA的认知和采用。
    
3. **AdaLoRA: Adaptive Budget Allocation for PEFT (Zhang et al., ICLR 2023)** – LoRA方法的改进变体[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=overlook%20the%20varying%20importance%20of,We%20conduct%20extensive)。引入重要性评估机制，**动态分配LoRA秩预算**，通过奇异值裁剪提高参数利用效率[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=propose%20AdaLoRA%2C%20which%20adaptively%20allocates,demonstrate%20that%20AdaLoRA%20manifests%20notable)。实验证明AdaLoRA在相同参数量下优于固定秩LoRA，在低参数开销场景下提升尤为明显[arxiv.org](https://arxiv.org/abs/2303.10512#:~:text=experiments%20with%20several%20pre,Our%20code%20is)。该方法增强了LoRA对不同层和任务的自适应能力。
    
4. **QLoRA: Efficient Finetuning of Quantized LLMs (Dettmers et al., 2023)** – 将LoRA与4-bit量化结合的里程碑工作[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is)。通过在**4比特量化模型**上应用LoRA微调，使得65B模型在单GPU上微调成为现实[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is)。QLoRA在Vicuna基准上的模型（Guanaco）达到ChatGPT ~99%的性能，仅用24小时单卡训练完成[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=preserving%20full%2016,memory%20footprint%20by%20quantizing%20the)。此外提出了NF4量化格式和双重量化等创新[arxiv.org](https://arxiv.org/abs/2305.14314#:~:text=the%20performance%20level%20of%20ChatGPT,that%20would%20be%20infeasible%20to)。QLoRA显著降低了大模型微调门槛，成为业界微调开源LLM的标准方案之一。
    
5. **LoRA+: Efficient Low Rank Adaptation of Large Models (Hayou et al., 2024)** – 对LoRA训练策略的细节改进[arxiv.org](https://arxiv.org/abs/2402.12354#:~:text=introduced%20in%20Hu%20et%20al,sim%24%202X)。发现原LoRA对$A$、$B$使用同一学习率在宽层中次优，提出采用不同学习率比例的**LoRA+**算法[arxiv.org](https://arxiv.org/abs/2402.12354#:~:text=A%20and%20B%20in%20LoRA,same%20computational%20cost%20as%20LoRA)。在不增加计算成本下，LoRA+实现了**1-2%性能提升**并将微调速度提高约一倍[arxiv.org](https://arxiv.org/abs/2402.12354#:~:text=rate%20for%20A%20and%20B,same%20computational%20cost%20as%20LoRA)。该工作提供了理解LoRA在极限宽度下行为的新视角，并提升了其实用效果。
    
6. **Vision as LoRA (VoRA) (Wang et al., 2025)** – LoRA在多模态领域的重要探索[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=,wise)。提出将视觉能力作为LoRA模块内嵌到LLM中，在不借助外部编码器的情况下赋予LLM处理图像的能力[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=,wise)。VoRA通过在LLM内部加入视觉LoRA层并配合知识蒸馏，加速了跨模态融合训练[arxiv.org](https://arxiv.org/abs/2503.20680#:~:text=,model%20weights%20will%20be%20released)。该方法实现了与传统多模态架构相当的性能，却有效简化了模型结构，在多模态LLM方向具有开创意义。
    

_（以上列举的研究均极大推动了LoRA技术的发展与应用。它们表明，通过持续的改进和跨领域扩展，LoRA正日趋成熟，为大型模型的高效定制提供了丰富工具。未来，随着更多创新的出现，LoRA及其变体有望在工业界和学术界获得更广泛的应用，为 AI 模型的**高效微调和个性化定制**开辟新的可能。）_

Citations

[

[2106.09685] LoRA: Low-Rank Adaptation of Large Language Models

https://arxiv.org/abs/2106.09685

](https://arxiv.org/abs/2106.09685#:~:text=tasks%20or%20domains,LoRA)[

[2106.09685] LoRA: Low-Rank Adaptation of Large Language Models

https://arxiv.org/abs/2106.09685

](https://arxiv.org/abs/2106.09685#:~:text=parameters%2C%20is%20prohibitively%20expensive,We%20also)[

[2106.09685] LoRA: Low-Rank Adaptation of Large Language Models

https://arxiv.org/abs/2106.09685

](https://arxiv.org/abs/2106.09685#:~:text=GPT,We%20also)[

[2404.13628] Mixture of LoRA Experts

https://arxiv.org/abs/2404.13628

](https://arxiv.org/abs/2404.13628#:~:text=,identity%20of%20LoRAs%2C%20thereby%20yielding)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Low,some%20advantages%20over%20previous%20methods)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=,tuned%20models%20together%20at%20runtime)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=hardware.%20,tuned%20models%20together%20at%20runtime)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Fast,and%20perhaps%20composable%29%20outputs)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%9F%BA%E4%BA%8E%E6%AD%A4%EF%BC%8C%E6%88%91%E4%BB%AC%E5%81%87%E8%AE%BE%E6%9D%83%E9%87%8D%E7%9A%84%E6%9B%B4%E6%96%B0%E5%9C%A8%E9%80%82%E5%BA%94%E8%BF%87%E7%A8%8B%E4%B8%AD%E4%B9%9F%E5%85%B7%E6%9C%89%E4%BD%8E%E2%80%9C%E5%86%85%E5%9C%A8%E7%A7%A9%E2%80%9D%E3%80%82%E5%AF%B9%E4%BA%8E%E9%A2%84%E8%AE%AD%E7%BB%83%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5%20%20W%200%20%E2%88%88,min%28d%2C%20k%29%20r%E2%89%AAmin%28d%2Ck%29%E3%80%82)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%9C%A8%E8%AE%AD%E7%BB%83%E8%BF%87%E7%A8%8B%E4%B8%AD%EF%BC%8C%20W%200%20W_0%20W,W_0%20x%20h%3DW%200%20x%EF%BC%8C%E6%88%91%E4%BB%AC%E4%BF%AE%E6%94%B9%E5%90%8E%E7%9A%84%E5%89%8D%E5%90%91%E4%BC%A0%E9%80%92%E5%8F%98%E4%B8%BA%EF%BC%9A)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%9C%A8%E8%AE%AD%E7%BB%83%E8%BF%87%E7%A8%8B%E4%B8%AD%EF%BC%8C%20W%200%20W_0%20W,W_0%20x%20h%3DW%200%20x%EF%BC%8C%E6%88%91%E4%BB%AC%E4%BF%AE%E6%94%B9%E5%90%8E%E7%9A%84%E5%89%8D%E5%90%91%E4%BC%A0%E9%80%92%E5%8F%98%E4%B8%BA%EF%BC%9A)[

LoRA in Vision Language Models: Efficient Fine-tuning with LLaVA | by Phrugsa Limbunlom (Gift) | Artificial Intelligence in Plain English

https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f

](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=LoRA%20introduces%20two%20low,the%20adaptation%20as%20equation%20below)[

LoRA in Vision Language Models: Efficient Fine-tuning with LLaVA | by Phrugsa Limbunlom (Gift) | Artificial Intelligence in Plain English

https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f

](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=For%20a%20typical%20Transformer%20layer,number%20of%20trainable%20parameters%20by)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%85%B6%E4%B8%AD%E4%B8%80%E4%B8%AA%E4%B8%BB%E8%A6%81%E7%BC%BA%E7%82%B9%E6%98%AF%EF%BC%8C%E5%AF%B9%E4%BA%8E%E6%AF%8F%E4%B8%AA%E4%B8%8B%E6%B8%B8%E4%BB%BB%E5%8A%A1%EF%BC%8C%E5%BF%85%E9%A1%BB%E5%AD%A6%E4%B9%A0%E4%B8%80%E7%BB%84%E4%B8%8D%E5%90%8C%E7%9A%84%E5%8F%82%E6%95%B0%20%20%CE%94%20%CE%A6%20,3%20%E5%85%B7%E6%9C%89%E7%BA%A6%201750%20%E4%BA%BF%E5%8F%82%E6%95%B0%EF%BC%89%EF%BC%8C%E5%AD%98%E5%82%A8%E5%92%8C%E9%83%A8%E7%BD%B2%E5%A4%9A%E4%B8%AA%E7%8B%AC%E7%AB%8B%E7%9A%84%E5%BE%AE%E8%B0%83%E6%A8%A1%E5%9E%8B%E5%B0%86%E9%9D%9E%E5%B8%B8%E5%85%B7%E6%9C%89%E6%8C%91%E6%88%98%E6%80%A7%EF%BC%8C%E7%94%9A%E8%87%B3%E4%B8%8D%E5%8F%AF%E8%A1%8C%E3%80%82)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客
[https://blog.csdn.net/weixin_42136827/article/details/142187452](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E6%9C%80%E6%98%BE%E8%91%97%E7%9A%84%E4%BC%98%E5%8A%BF%E6%9D%A5%E8%87%AA%E4%BA%8E%E5%87%8F%E5%B0%91%E4%BA%86%E5%86%85%E5%AD%98%E5%92%8C%E5%AD%98%E5%82%A8%E7%9A%84%E4%BD%BF%E7%94%A8%E3%80%82%E5%AF%B9%E4%BA%8E%E4%BD%BF%E7%94%A8%20Adam%20%E4%BC%98%E5%8C%96%E5%99%A8%E8%AE%AD%E7%BB%83%E7%9A%84%E5%A4%A7%E5%9E%8B%20Transformer%EF%BC%8CVRAM%20%E4%BD%BF%E7%94%A8%E9%87%8F%E5%8F%AF%E4%BB%A5%E5%87%8F%E5%B0%91%E6%9C%80%E5%A4%9A,%E7%9A%84%E5%8A%A0%E9%80%9F%EF%BC%8C%E5%9B%A0%E4%B8%BA%E6%88%91%E4%BB%AC%E4%B8%8D%E9%9C%80%E8%A6%81%E4%B8%BA%E5%A4%A7%E5%A4%9A%E6%95%B0%E5%8F%82%E6%95%B0%E8%AE%A1%E7%AE%97%E6%A2%AF%E5%BA%A6%E3%80%82)
[[2106.09685] LoRA: Low-Rank Adaptation of Large Language Models
[https://arxiv.org/abs/2106.09685](https://arxiv.org/abs/2106.09685#:~:text=decomposition%20matrices%20into%20each%20layer,We%20also)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E6%97%A0%E9%A2%9D%E5%A4%96%E6%8E%A8%E7%90%86%E5%BB%B6%E8%BF%9F)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=LoRA%20%E5%9C%A8%E6%8E%A8%E7%90%86%E8%BF%87%E7%A8%8B%E4%B8%AD%E6%B2%A1%E6%9C%89%E9%A2%9D%E5%A4%96%E7%9A%84%E5%BB%B6%E8%BF%9F%E3%80%82%E6%88%91%E4%BB%AC%E5%8F%AF%E4%BB%A5%E6%98%BE%E5%BC%8F%E8%AE%A1%E7%AE%97%E5%B9%B6%E5%AD%98%E5%82%A8%20%20W%20%3D,W%200%20W_0%20W%200%EF%BC%8C%E8%BF%99%E6%98%AF%E4%B8%80%E4%B8%AA%E9%AB%98%E6%95%88%E7%9A%84%E6%93%8D%E4%BD%9C%EF%BC%8C%E5%87%A0%E4%B9%8E%E6%B2%A1%E6%9C%89%E5%86%85%E5%AD%98%E5%BC%80%E9%94%80%E3%80%82%E8%BF%99%E7%A1%AE%E4%BF%9D%E4%BA%86%E5%9C%A8%E6%8E%A8%E7%90%86%E8%BF%87%E7%A8%8B%E4%B8%AD%EF%BC%8C%E4%B8%8D%E4%BC%9A%E5%BC%95%E5%85%A5%E6%AF%94%E5%BE%AE%E8%B0%83%E6%A8%A1%E5%9E%8B%E6%9B%B4%E5%A4%9A%E7%9A%84%E5%BB%B6%E8%BF%9F%E3%80%82)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,%EF%BC%89%E3%80%82)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,m%20%E4%B8%8A%E8%A1%A8%E7%8E%B0%E7%9B%B8%E4%BC%BC%EF%BC%8891.0%25%EF%BC%89%EF%BC%8C%E4%BD%86%E5%9C%A8%20WikiSQL%20%E4%B8%8A%E7%9A%84%E5%87%86%E7%A1%AE%E7%8E%87%E7%95%A5%E4%BD%8E%EF%BC%8871.3%25%EF%BC%89%E3%80%82Rouge%20%E5%BE%97%E5%88%86%E4%B9%9F%E6%AF%94%E5%AE%8C%E5%85%A8%E5%BE%AE%E8%B0%83%E7%95%A5%E4%BD%8E%E3%80%82)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E4%B8%8A%E7%9A%84%E5%87%86%E7%A1%AE%E7%8E%87%E7%95%A5%E4%BD%8E%EF%BC%8871.3)[

[2106.09685] LoRA: Low-Rank Adaptation of Large Language Models

https://arxiv.org/abs/2106.09685

](https://arxiv.org/abs/2106.09685#:~:text=performs%20on,We%20also)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=)[

[2305.14314] QLoRA: Efficient Finetuning of Quantized LLMs

https://arxiv.org/abs/2305.14314

](https://arxiv.org/abs/2305.14314#:~:text=,new%20data%20type%20that%20is)[

[2305.14314] QLoRA: Efficient Finetuning of Quantized LLMs

https://arxiv.org/abs/2305.14314

](https://arxiv.org/abs/2305.14314#:~:text=preserving%20full%2016,memory%20footprint%20by%20quantizing%20the)[

[2303.10512] AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning

https://arxiv.org/abs/2303.10512

](https://arxiv.org/abs/2303.10512#:~:text=number%20of%20downstream%20tasks%20are,the%20form%20of%20singular%20value)[

[2303.10512] AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning

https://arxiv.org/abs/2303.10512

](https://arxiv.org/abs/2303.10512#:~:text=overlook%20the%20varying%20importance%20of,models%20on%20natural%20language%20processing)[

[2303.10512] AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning

https://arxiv.org/abs/2303.10512

](https://arxiv.org/abs/2303.10512#:~:text=overlook%20the%20varying%20importance%20of,We%20conduct%20extensive)[

[2303.10512] AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning

https://arxiv.org/abs/2303.10512

](https://arxiv.org/abs/2303.10512#:~:text=propose%20AdaLoRA%2C%20which%20adaptively%20allocates,demonstrate%20that%20AdaLoRA%20manifests%20notable)[

[2303.10512] AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning

https://arxiv.org/abs/2303.10512

](https://arxiv.org/abs/2303.10512#:~:text=experiments%20with%20several%20pre,Our%20code%20is)[

[2402.12354] LoRA+: Efficient Low Rank Adaptation of Large Models

https://arxiv.org/abs/2402.12354

](https://arxiv.org/abs/2402.12354#:~:text=introduced%20in%20Hu%20et%20al,sim%24%202X)[

[2402.12354] LoRA+: Efficient Low Rank Adaptation of Large Models

https://arxiv.org/abs/2402.12354

](https://arxiv.org/abs/2402.12354#:~:text=A%20and%20B%20in%20LoRA,same%20computational%20cost%20as%20LoRA)[

[2402.12354] LoRA+: Efficient Low Rank Adaptation of Large Models

https://arxiv.org/abs/2402.12354

](https://arxiv.org/abs/2402.12354#:~:text=rate%20for%20A%20and%20B,same%20computational%20cost%20as%20LoRA)[

[2404.13628] Mixture of LoRA Experts

https://arxiv.org/abs/2404.13628

](https://arxiv.org/abs/2404.13628#:~:text=pre,based%20fusion%20exhibits)[

[2404.13628] Mixture of LoRA Experts

https://arxiv.org/abs/2404.13628

](https://arxiv.org/abs/2404.13628#:~:text=the%20most%20prevalent%20fine,challenges%2C%20this%20paper%20introduces%20the)[

[2404.13628] Mixture of LoRA Experts

https://arxiv.org/abs/2404.13628

](https://arxiv.org/abs/2404.13628#:~:text=of%20multiple%20LoRAs,substantiate%20the%20efficacy%20of%20MoLE)[

[2404.13628] Mixture of LoRA Experts

https://arxiv.org/abs/2404.13628

](https://arxiv.org/abs/2404.13628#:~:text=Mixture%20of%20LoRA%20Experts%20,substantiate%20the%20efficacy%20of%20MoLE)[

Mixture of LoRA Experts for Continual Information Extraction with LLMs

https://aclanthology.org/2025.findings-emnlp.718/

](https://aclanthology.org/2025.findings-emnlp.718/#:~:text=Mixture%20of%20LoRA%20Experts%20for,knowledge%20transfer%20among%20IE%20tasks)[

[PDF] Collaborative Multi-LoRA Experts with Achievement-based ... - IJCAI

https://www.ijcai.org/proceedings/2025/0772.pdf

](https://www.ijcai.org/proceedings/2025/0772.pdf#:~:text=IJCAI%20www,To%20achieve)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Last%20month%20we%20blogged%20about,to%20create%20highly%20customized%20images)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=LoRA%20technique%20to%20Stable%20diffusion%2C,to%20create%20highly%20customized%20images)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=hardware.%20,tuned%20models%20together%20at%20runtime)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=you%20want%20an%20API%20to,was%20done%20with%20language%20models)[

[2503.20680] Vision as LoRA

https://arxiv.org/abs/2503.20680

](https://arxiv.org/abs/2503.20680#:~:text=,wise)[

[2503.20680] Vision as LoRA

https://arxiv.org/abs/2503.20680

](https://arxiv.org/abs/2503.20680#:~:text=an%20LLM%20into%20an%20MLLM,wise)[

[2503.20680] Vision as LoRA

https://arxiv.org/abs/2503.20680

](https://arxiv.org/abs/2503.20680#:~:text=,model%20weights%20will%20be%20released)[

[2503.20680] Vision as LoRA

https://arxiv.org/abs/2503.20680

](https://arxiv.org/abs/2503.20680#:~:text=Additionally%2C%20we%20apply%20bi,model%20weights%20will%20be%20released)[

LoRA in Vision Language Models: Efficient Fine-tuning with LLaVA | by Phrugsa Limbunlom (Gift) | Artificial Intelligence in Plain English

https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f

](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=LLaVA,MLP)[

LoRA in Vision Language Models: Efficient Fine-tuning with LLaVA | by Phrugsa Limbunlom (Gift) | Artificial Intelligence in Plain English

https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f

](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=The%20key%20insight%20for%20LoRA,architecture%2C%20which%20provides%20distinct%20purposes)[

LoRA in Vision Language Models: Efficient Fine-tuning with LLaVA | by Phrugsa Limbunlom (Gift) | Artificial Intelligence in Plain English

https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f

](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=Instead%20of%20updating%20all%207,suddenly%20managing%20massive%20computational%20burden)[

LoRA in Vision Language Models: Efficient Fine-tuning with LLaVA | by Phrugsa Limbunlom (Gift) | Artificial Intelligence in Plain English

https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f

](https://ai.plainenglish.io/lora-in-vision-language-models-efficient-fine-tuning-with-llava-c8948674d855?gi=04f185e80d8f#:~:text=But%20here%E2%80%99s%20the%20interesting%20part,memory%20requirements%20and%20training%20time)[

[2506.21555] Efficient Multilingual ASR Finetuning via LoRA Language Experts

https://arxiv.org/abs/2506.21555

](https://arxiv.org/abs/2506.21555#:~:text=advanced%20model%20architectures%20and%20available,results%20demonstrate%20that%20the%20proposed)[

[2506.21555] Efficient Multilingual ASR Finetuning via LoRA Language Experts

https://arxiv.org/abs/2506.21555

](https://arxiv.org/abs/2506.21555#:~:text=sharing%20model%20capacity%20across%20them,agnostic%20scenarios%2C%20respectively)[

[2506.21555] Efficient Multilingual ASR Finetuning via LoRA Language Experts

https://arxiv.org/abs/2506.21555

](https://arxiv.org/abs/2506.21555#:~:text=framework%20for%20customized%20multilingual%20ASR,agnostic%20scenarios%2C%20respectively)[

[2106.09685] LoRA: Low-Rank Adaptation of Large Language Models

https://arxiv.org/abs/2106.09685

](https://arxiv.org/abs/2106.09685#:~:text=which%20freezes%20the%20pre,We%20also)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%2A%20GPT,%E4%B8%8A%E7%9A%84%E8%A1%A8%E7%8E%B0%E7%9B%B8%E5%AF%B9%E8%BE%83%E5%B7%AE%EF%BC%8C%E5%B0%A4%E5%85%B6%E6%98%AF%20PreEmbed%20%E6%A8%A1%E5%9E%8B%EF%BC%8C%E4%B8%8E%20LoRA%20%E5%92%8C%E5%AE%8C%E5%85%A8%E5%BE%AE%E8%B0%83%E7%9B%B8%E6%AF%94%E5%BE%97%E5%88%86%E6%98%BE%E8%91%97%E8%BE%83%E4%BD%8E%E3%80%82)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=%E5%8E%9F%E5%88%99%E4%B8%8A%EF%BC%8C%E6%88%91%E4%BB%AC%E5%8F%AF%E4%BB%A5%E5%B0%86%20LoRA%20%E5%BA%94%E7%94%A8%E4%BA%8E%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E4%B8%AD%E7%9A%84%E4%BB%BB%E4%BD%95%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5%E5%AD%90%E9%9B%86%EF%BC%8C%E4%BB%A5%E5%87%8F%E5%B0%91%E5%8F%AF%E8%AE%AD%E7%BB%83%E5%8F%82%E6%95%B0%E7%9A%84%E6%95%B0%E9%87%8F%E3%80%82%E5%9C%A8%20Transformer%20%E6%9E%B6%E6%9E%84%E4%B8%AD%EF%BC%8C%E8%87%AA%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%A8%A1%E5%9D%97%E4%B8%AD%E7%9A%84%E5%9B%9B%E4%B8%AA%E6%9D%83%E9%87%8D%E7%9F%A9%E9%98%B5,%E3%80%82%E8%87%B3%E4%BA%8E%E9%80%82%E9%85%8D%20MLP%20%E5%B1%82%E3%80%81LayerNorm%20%E5%B1%82%E4%BB%A5%E5%8F%8A%E5%81%8F%E5%B7%AE%E6%9D%83%E9%87%8D%E7%9A%84%E5%AE%9E%E8%AF%81%E7%A0%94%E7%A9%B6%EF%BC%8C%E5%88%99%E7%95%99%E5%BE%85%E6%9C%AA%E6%9D%A5%E5%B7%A5%E4%BD%9C%E3%80%82)[

LoRA: Low-Rank Adaptation Abstract-CSDN博客

https://blog.csdn.net/weixin_42136827/article/details/142187452

](https://blog.csdn.net/weixin_42136827/article/details/142187452#:~:text=VRAM%20%E6%B6%88%E8%80%97%E4%BB%8E%201,%E7%9A%84%E5%8A%A0%E9%80%9F%EF%BC%8C%E5%9B%A0%E4%B8%BA%E6%88%91%E4%BB%AC%E4%B8%8D%E9%9C%80%E8%A6%81%E4%B8%BA%E5%A4%A7%E5%A4%9A%E6%95%B0%E5%8F%82%E6%95%B0%E8%AE%A1%E7%AE%97%E6%A2%AF%E5%BA%A6%E3%80%82)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=Fast,and%20perhaps%20composable%29%20outputs)[

How to use Alpaca-LoRA to fine-tune a model like ChatGPT – Replicate blog

https://replicate.com/blog/fine-tune-alpaca-with-lora

](https://replicate.com/blog/fine-tune-alpaca-with-lora#:~:text=,tuned%20models%20together%20at%20runtime)[

GitHub - tloen/alpaca-lora: Instruct-tune LLaMA on consumer hardware

https://github.com/tloen/alpaca-lora

](https://github.com/tloen/alpaca-lora#:~:text=%2A%207B%3A%20%2A%203%EF%B8%8F%E2%83%A3%20https%3A%2F%2Fhuggingface.co%2Ftloen%2Falpaca,alpaca)[

[2305.14314] QLoRA: Efficient Finetuning of Quantized LLMs

https://arxiv.org/abs/2305.14314

](https://arxiv.org/abs/2305.14314#:~:text=the%20performance%20level%20of%20ChatGPT,that%20would%20be%20infeasible%20to)
