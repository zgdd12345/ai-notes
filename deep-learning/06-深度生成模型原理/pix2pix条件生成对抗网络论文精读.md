---
title: "pix2pix 论文精读：条件生成对抗网络（cGAN）图像翻译"
date: 2026-07-16
updated: 2026-11-30
series: deep-learning
status: evergreen
draft: false
aliases:
  - pix2pix
  - Image-to-Image Translation with Conditional Adversarial Networks
  - pix2pix 论文精读
tags:
  - paper
  - computer-vision
  - gan
  - image-to-image-translation
  - cv
  - image-translation
  - paper-reading
---

# pix2pix 论文精读：Image-to-Image Translation with Conditional Adversarial Networks

- 模式：`graduate`
- 论文：Phillip Isola, Jun-Yan Zhu, Tinghui Zhou, Alexei A. Efros
- 会议与年份：CVPR 2017
- 规范入口：[arXiv:1611.07004v3](https://arxiv.org/abs/1611.07004)
- 官方项目页：[phillipi.github.io/pix2pix](https://phillipi.github.io/pix2pix/)
- 原始代码：[phillipi/pix2pix](https://github.com/phillipi/pix2pix)
- 当前推荐实现：[junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix)
- 核查日期：2026-07-15

## 一句话结论

pix2pix 把有配对监督的图像到图像转换统一成一个条件生成问题：U-Net 负责把输入的空间结构传给输出，L1 损失约束低频和配对内容，70x70 PatchGAN 学习局部真实感；它的历史贡献主要是把已有组件组合成一个简单、通用并经过多任务消融验证的框架，而不是分别发明 cGAN、U-Net 或 PatchGAN。[Paper sections 1-3] [Interpretation]

## 1. 论文要解决什么问题

给定配对训练样本 $(x,y)$，其中 $x$ 是输入表示，$y$ 是同一对象或场景的目标表示，论文希望学习映射

$$
G:\{x,z\}\to y.
$$

例如，$x$ 可以是语义标签图、边缘图、灰度图、地图或白天照片，$y$ 则是对应的真实照片、彩色图、航拍图或夜间图像。[Paper sections 1, 3; Figure 1]

传统做法通常为每个任务手工设计不同损失。逐像素 L2 在输出具有多种合理可能性时会平均这些可能性，产生模糊结果。pix2pix 的问题意识是：能否让判别器从数据中学习“输出是否像真实图像”，从而把任务相关的高阶损失也学出来？[Paper section 1]

[Interpretation] 这里的“通用”有明确边界：接口和目标函数可以复用，但每个任务仍需自己的配对数据并单独训练模型。它不是一个训练一次即可执行任意图像编辑的基础模型。

理解本文需要的前置概念包括：监督学习与配对数据、GAN 极小极大博弈、卷积编码器-解码器、U-Net 跳连、BatchNorm、感受野、L1/L2 损失，以及语义分割中的像素准确率、类别准确率与 class IoU。

## 2. 贡献与创新边界

### 2.1 主要贡献

1. **把 image-conditioned GAN 验证为通用图像转换框架**：同一套架构和目标覆盖标签图到照片、地图与航拍、灰度上色、边缘到商品图、日夜转换、热成像着色和图像修复等任务。[Paper sections 1, 4; Figure 1]
2. **组合条件对抗损失与 L1 重建损失**：对抗项推动局部输出更像真实图像，L1 项保证输出与配对目标保持低频和整体对应。[Paper section 3.1; Equation 4]
3. **用 U-Net 适配空间对齐的 dense prediction**：镜像层之间的通道拼接让边缘、位置等低层信息绕过瓶颈。[Paper section 3.2.1; Figure 3]
4. **系统分析 PatchGAN 感受野**：论文比较 1x1、16x16、70x70 和 286x286 判别器，说明局部判别尺度会改变锐度、颜色、多样性与平铺伪影。[Paper section 4.4; Figure 6; Table 3]
5. **通过损失、生成器与判别器消融解释配方**：不仅展示结果，还分别检查条件输入、L1、跳连和 patch size 的作用。[Paper sections 4.2-4.4]

### 2.2 不应夸大的地方

- cGAN 在本文之前已经存在；U-Net 来自医学分割；类似局部 PatchGAN 的结构也已用于纹理与风格建模。[Paper section 2]
- 作者将主要贡献表述为证明 image-conditioned GAN 在广泛任务上产生“reasonable results”，以及给出并分析一个简单框架，而不是宣称每个组件均为原创。[Paper section 1]
- 社区创作案例可能修改过代码，也不是受控实验，只能说明易用性与应用潜力，不能替代定量证据。[Paper section 4.7; Figures 11-12]
- 在 photo-to-labels 语义分割中，纯 L1 明显优于 cGAN；因此“对抗损失总是更好”与论文证据矛盾。[Paper section 4.6; Table 6]

## 3. 方法：pix2pix 如何工作

### 3.1 训练数据与两个网络

- **生成器 $G$**：输入 $x$ 和形式上的噪声 $z$，生成 $\hat y=G(x,z)$。
- **判别器 $D$**：同时观察输入和输出，判断图像对 $(x,y)$ 是真实配对，还是 $(x,G(x,z))$ 是生成配对。[Figure 2]

让 $D$ 观察 $x$ 很关键。若 $D$ 只判断输出本身是否真实，生成器可以无视输入，反复输出一张看似真实但不匹配的图；Table 1 中无条件 GAN 的退化结果支持这一点。[Paper sections 3.1, 4.2; Table 1]

### 3.2 U-Net 生成器

普通 encoder-decoder 必须把全部信息压过最深瓶颈。图像转换通常需要输入与输出在像素位置上大致对齐，例如边缘位置、道路轮廓或建筑布局应被保留。pix2pix 在编码器第 $i$ 层与镜像解码器第 $n-i$ 层之间建立 skip connection，并把通道直接拼接。[Paper section 3.2.1; Figure 3]

[Interpretation] U-Net 在这里不仅是“更深的网络”，而是把任务分工显式化：主干学习外观与语义变化，跳连传递位置和细节。它也解释了为什么这个框架更擅长输入输出几何大致对齐的任务。

### 3.3 70x70 PatchGAN 判别器

PatchGAN 不对整张图只给一个真假分数，而是在图像上卷积滑动，对每个 $N\times N$ patch 判真伪，再汇总所有位置的响应。默认 $N=70$。论文把它解释成一种 Markov random field 假设：相距超过 patch 直径的像素不由判别器直接联合建模。[Paper section 3.2.2]

论文的频率分工是：

- L1 已能约束低频结构和全局配对关系；
- PatchGAN 专注高频纹理、边缘与局部真实感；
- U-Net 与条件输入帮助保存更大尺度的几何结构。[Paper section 3.2.2] [Interpretation]

因此，PatchGAN 并不保证全局语义正确。它可以生成局部锐利但整体错误的结构，这在 Figure 10 的语义分割“幻觉小物体”和 Figure 21 的异常输入失败中十分明显。

### 3.4 实际优化

训练时交替更新一次 $D$ 和一次 $G$。生成器使用 GAN 论文中的非饱和替代目标，即最大化 $\log D(x,G(x,z))$，而不是直接最小化 $\log(1-D(x,G(x,z)))$。更新 $D$ 时将目标除以 2，以减慢判别器相对生成器的学习速度。[Paper section 3.3]

Adam 配置为学习率 0.0002、$\beta_1=0.5$、$\beta_2=0.999$。权重从均值 0、标准差 0.02 的高斯分布初始化。常见数据增强是把 256x256 图像缩放到 286x286，再随机裁回 256x256，并按任务做镜像。[Paper sections 3.3, 6.2]

## 4. 关键公式与逐符号解释

### 4.1 条件 GAN 目标

$$
\mathcal{L}_{cGAN}(G,D)
=\mathbb{E}_{x,y}[\log D(x,y)]
+\mathbb{E}_{x,z}[\log(1-D(x,G(x,z)))].
\tag{1}
$$

[Equation 1]

- $x$：输入图像。
- $y$：与 $x$ 配对的真实目标图像。
- $z$：形式上的随机噪声变量。
- $G$：生成器；$G(x,z)$ 是合成输出。
- $D(x,y)$：判别器认为 $(x,y)$ 是真实配对的分数。
- $\mathbb{E}$：对下标所示训练变量求期望。
- $\mathcal{L}_{cGAN}$：$D$ 希望最大化、$G$ 希望最小化的条件对抗目标。

第一项奖励 $D$ 识别真实配对；第二项奖励 $D$ 拒绝生成配对。$G$ 的方向相反，希望 $D(x,G(x,z))$ 越大越好。

### 4.2 无条件判别器对照

$$
\mathcal{L}_{GAN}(G,D)
=\mathbb{E}_{y}[\log D(y)]
+\mathbb{E}_{x,z}[\log(1-D(G(x,z)))].
\tag{2}
$$

[Equation 2]

符号含义与公式 (1) 相同，但 $D$ 不再观察输入 $x$。这是一个消融对照，用来检验判别器是否必须判断“输出不仅真实，而且与输入匹配”。

### 4.3 L1 配对重建损失

$$
\mathcal{L}_{L1}(G)
=\mathbb{E}_{x,y,z}\left[\lVert y-G(x,z)\rVert_1\right].
\tag{3}
$$

[Equation 3]

- $\lVert\cdot\rVert_1$：所有输出元素绝对误差的 L1 范数。
- $y-G(x,z)$：配对真值与生成图像之间的逐元素差。
- 其余符号与公式 (1) 相同。

论文选择 L1 而非 L2，因为 L1 通常比 L2 少产生一些模糊。但 L1 仍倾向输出条件分布的中心值，无法单独产生锐利且多样的样本。[Paper section 3.1; Figure 4]

### 4.4 完整目标

$$
G^*=\arg\min_G\max_D
\mathcal{L}_{cGAN}(G,D)+\lambda\mathcal{L}_{L1}(G).
\tag{4}
$$

[Equation 4]

- $G^*$：优化后得到的生成器。
- $\arg\min_G$：在生成器参数中寻找使目标最小的解。
- $\max_D$：判别器在对抗项上寻找最大值。
- $\lambda$：L1 相对对抗损失的权重；核心 L1+cGAN 实验设为 100。[Paper section 4.2]

[Interpretation] 可以把公式 (4) 理解成两个评分器的合作：L1 检查“是不是这个输入对应的目标”，PatchGAN 检查“局部看起来像不像真实图”。缺少前者会偏离输入，缺少后者会趋向平均和模糊。

### 4.5 噪声变量的实现落差

形式化目标包含 $z$，但作者发现生成器会忽略显式高斯噪声。最终模型仅在生成器若干层使用 dropout，并且训练与测试都启用。即便如此，输出随机性仍然很小。论文明确把“生成高度随机、能覆盖完整条件分布熵的 cGAN”留作开放问题。[Paper section 3.1]

这意味着原始 pix2pix 本质上接近单输入、单主输出的映射，不适合自然表达“同一草图对应多种合理照片”。

## 5. 网络结构细节

[Paper section 6.1]

定义：

- `Ck`：`Conv-BatchNorm-ReLU`，含 $k$ 个滤波器；
- `CDk`：`Conv-BatchNorm-Dropout-ReLU`，dropout rate 为 50%；
- 所有卷积核为 4x4、stride 2；编码器和判别器下采样，解码器上采样。

编码器：

```text
C64-C128-C256-C512-C512-C512-C512-C512
```

U-Net 解码器：

```text
CD512-CD1024-CD1024-C1024-C1024-C512-C256-C128
```

末层卷积映射到输出通道，再接 Tanh。编码器第一层不使用 BatchNorm；编码器与判别器使用 slope 0.2 的 Leaky ReLU，解码器使用普通 ReLU。

默认 70x70 判别器：

```text
C64-C128-C256-C512 -> output convolution -> Sigmoid
```

不同 patch size 通过改变判别器深度实现：1x1 与 16x16 更浅，286x286 更深。[Paper section 6.1.2]

## 6. 实验设计与关键结果

### 6.1 任务、数据与指标

论文覆盖 Cityscapes labels-to-photo、CMP Facades、地图与航拍、ImageNet 灰度上色、边缘到鞋/手袋、手绘草图、日夜转换、热成像着色与图像修复。[Paper section 4]

主要评价包括：

1. **AMT real-vs-fake**：图像显示 1 秒；前 10 次为练习，后 40 次计分；每种算法约 50 名参与者；没有 vigilance trials。[Paper section 4.1]
2. **FCN-score**：用真实 Cityscapes 图像训练的 FCN-8s 判断合成图是否包含可识别语义结构。这只是代理指标，不等同于人类真实感或任务正确性。[Paper section 4.1] [Interpretation]

### 6.2 损失函数消融

Cityscapes labels-to-photo 的结果依次为“per-pixel / per-class / class IoU”：[Table 1]

| 损失 | Per-pixel | Per-class | Class IoU |
|---|---:|---:|---:|
| L1 | 0.42 | 0.15 | 0.11 |
| GAN | 0.22 | 0.05 | 0.01 |
| cGAN | 0.57 | 0.22 | 0.16 |
| L1 + GAN | 0.64 | 0.20 | 0.15 |
| L1 + cGAN | **0.66** | **0.23** | **0.17** |
| Ground truth | 0.80 | 0.26 | 0.21 |

纯 GAN 不看输入，几乎对不同输入生成相同结果。cGAN 单独使用时更锐利但有伪影；L1+cGAN 兼顾输入对应与局部真实感。[Paper section 4.2; Figure 4]

### 6.3 生成器消融

[Table 2; Figure 5]

| 生成器与损失 | Per-pixel | Per-class | Class IoU |
|---|---:|---:|---:|
| Encoder-decoder, L1 | 0.35 | 0.12 | 0.08 |
| Encoder-decoder, L1+cGAN | 0.29 | 0.09 | 0.05 |
| U-Net, L1 | 0.48 | 0.18 | 0.13 |
| U-Net, L1+cGAN | **0.55** | **0.20** | **0.14** |

U-Net 在两种损失下都优于没有跳连的 encoder-decoder，说明收益不只来自对抗目标。该实验使用 batch size 10，与其他常用 batch size 1 的表格不可直接混用。[Table 2 note; Paper section 6.4]

### 6.4 判别器 patch size 消融

[Table 3; Figure 6]

| 感受野 | Per-pixel | Per-class | Class IoU | 主要现象 |
|---|---:|---:|---:|---|
| 1x1 | 0.39 | 0.15 | 0.10 | 增加颜色多样性，但不约束空间结构 |
| 16x16 | 0.65 | 0.21 | 0.17 | 局部锐利，但会产生超出感受野尺度的平铺伪影 |
| 70x70 | **0.66** | **0.23** | **0.17** | 锐度与可训练性的最佳折中 |
| 286x286 | 0.42 | 0.16 | 0.11 | 全图判别器参数更多、更难训练，得分反而下降 |

### 6.5 人类感知与任务边界

- Map-to-photo 中，L1 结果被判断为真实的比例为 **0.8% +/- 0.3%**，L1+cGAN 为 **18.9% +/- 2.5%**。[Table 4]
- Photo-to-map 中，两者分别为 **2.8% +/- 1.0%** 与 **6.1% +/- 1.3%**，差异不显著。[Table 4; Paper section 4.5]
- 彩色化中，L2 为 **16.3% +/- 2.4%**，pix2pix 为 **22.5% +/- 1.6%**，任务专用方法为 **27.8% +/- 2.7%**；pix2pix 与 L2 差异不显著，也没有超过专用方法。[Table 5; Figure 9]
- Photo-to-labels 中，纯 L1 为 **0.86 / 0.42 / 0.35**，L1+cGAN 为 **0.83 / 0.36 / 0.29**。对抗项会生成锐利但不存在的小物体，说明真实感目标不等于语义预测正确。[Table 6; Figure 10]

Facades 仅使用 400 张训练图，论文报告在单张 Pascal Titan X 上训练少于两小时。训练于 256x256 的全卷积模型还能在 512x512 上运行，但这不等于任意分辨率都能保持全局一致性。[Paper section 4; Figure 8] [Interpretation]

## 7. 局限、失败模式与主张边界

1. **依赖配对数据**：每个输入必须有对应目标，获取和对齐成本高。这也是 CycleGAN 等后续工作要放宽的核心假设。
2. **输出多样性不足**：显式噪声被忽略，test-time dropout 也只带来轻微随机性，难以覆盖一对多条件分布。[Paper section 3.1]
3. **局部真实不等于全局正确**：PatchGAN 直接约束局部 patch；全局结构更多依赖输入、U-Net 和 L1。[Paper section 3.2.2] [Interpretation]
4. **会产生锐利幻觉**：语义分割输出可能看起来逼真却包含虚构小物体；异常输入也会生成“像真的但不对”的内容。[Figure 10; Figure 21]
5. **稀疏与分布外输入脆弱**：Figure 21 的最差案例显示稀疏区域伪影，以及对不寻常标签图、边缘图或草图的处理失败。[Figure 21]
6. **上色会灰暗或欠饱和**：即使有 cGAN，灰度或低饱和仍是常见失败模式。[Figure 9]
7. **评价覆盖有限**：AMT 没有 vigilance trials，FCN-score 是代理指标；论文没有报告完整的多随机种子均值、方差或 GAN 稳定性统计。[Paper section 4.1]
8. **社区结果不是受控证据**：社区应用可能改过代码，且没有统一数据、基线和指标。[Paper section 4.7]

结论应限定为：pix2pix 证明了“配对数据 + 条件对抗损失 + U-Net + PatchGAN”是多种结构化图像输出任务的有效通用基线，尤其能改善局部锐度；它没有证明该方法适用于无配对、开放指令、一对多输出或所有视觉预测任务。[Paper section 5] [Interpretation]

## 8. 复现建议与关键勘误

### 8.1 论文内可复现配置

- Adam：学习率 0.0002，$\beta_1=0.5$，$\beta_2=0.999$；
- 权重初始化：$\mathcal N(0,0.02)$；
- 默认 $\lambda=100$；
- 更新次序：$D$ 一步、$G$ 一步；$D$ 目标除以 2；
- 常见增广：256 -> 286 -> 随机裁回 256，并镜像；
- 训练与测试阶段均启用 dropout；
- BatchNorm 使用测试 batch 的统计量；batch size 按实验为 1 到 10。[Paper sections 3.3, 4.2, 6.2]

### 8.2 必须保留的 v3 勘误

batch size 1 时，瓶颈层 BatchNorm 会把该层激活置零，等价于跳过最内层。公开代码已移除瓶颈层 BatchNorm；arXiv v2 还用 batch size 10 重跑了生成器架构比较。因此，复现时必须明确区分：

1. 论文表格使用的原始配置；
2. 修复瓶颈 BatchNorm 后的公开代码；
3. Table 2 的 batch size 10 与其他相关表格的 batch size 1。[Paper sections 6.2-6.4; Table 2 note]

### 8.3 仍缺少的信息

论文没有给出随机种子、学习率衰减日程、随机划分数据集的完整索引、完整多次训练统计或可重建的 AMT 材料。形式目标含 $z$，实际又以 dropout 代替，复现报告必须说明采用哪一种随机性。[Paper sections 3.1, 4.1, 6.2]

### 8.4 代码选择

- [External: official-code] 原始 Lua/Torch 仓库最接近论文时代实现：[phillipi/pix2pix](https://github.com/phillipi/pix2pix)。
- [External: official-code] 官方项目页当前推荐 PyTorch 实现，并明确说明其结果可与原始软件相当或更好，但若目标是严格复现论文结果，应回到原始 Torch 代码：[junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix)。
- 当前 PyTorch 仓库提供 Facades 数据下载、训练、测试和预训练模型命令；复现时仍应固定代码提交、依赖、数据划分、方向参数、归一化、dropout 和随机种子。

## 9. 相似方法、后续改进与现代路线

以下是截至 2026-07-15 的有界代表性比较。检索范围限定为任务指定的 9 个候选；每项均打开规范页面并核对标题与第一作者。方法差异只使用摘要页或明确标注的官方代码信息，因此统一标记为 `[abstract-only]`。这不是穷尽式综述，也不是“最新 SOTA”排名。

### 9.1 放宽配对监督

1. **[Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks](https://arxiv.org/abs/1703.10593)**, Jun-Yan Zhu et al., ICCV 2017。[External: citation] [abstract-only]  
   CycleGAN 增加反向映射与 cycle-consistency loss，把 pix2pix 的配对训练放宽为无配对域级训练。它解决的是数据配对要求，但也引入了跨域对应不可识别的问题。

2. **[Contrastive Learning for Unpaired Image-to-Image Translation](https://arxiv.org/abs/2007.15651)**, Taesung Park et al., ECCV 2020。[External: citation] [abstract-only]  
   CUT 用多层 patch-wise contrastive learning 保持输入与输出的局部对应，以单向模型执行无配对翻译，不需要 CycleGAN 的反向生成器和双向像素重建。

### 9.2 表达一对多输出

3. **[Toward Multimodal Image-to-Image Translation](https://arxiv.org/abs/1711.11586)**, Jun-Yan Zhu et al., NIPS 2017。[External: citation] [abstract-only]  
   BicycleGAN 面向“一个输入对应多个合理输出”，引入可采样低维 latent code，并约束潜变量与输出模式之间的双射关系，直接回应原始 pix2pix 随机性很弱的问题。

### 9.3 高分辨率与语义条件注入

4. **[High-Resolution Image Synthesis and Semantic Manipulation with Conditional GANs](https://arxiv.org/abs/1711.11585)**, Ting-Chun Wang et al., 2017。[External: citation] [abstract-only]  
   pix2pixHD 使用多尺度生成器、判别器与新的对抗训练设计，把配对语义合成扩展到 2048x1024，并加入 instance-level 控制。

5. **[Semantic Image Synthesis with Spatially-Adaptive Normalization](https://arxiv.org/abs/1903.07291)**, Taesung Park et al., CVPR 2019 oral。[External: citation] [abstract-only]  
   SPADE 不只在入口喂入语义布局，而是让布局空间自适应地调制 normalization activations，避免语义信息在归一化中被削弱。

### 9.4 扩散模型、自然语言与可控生成

6. **[Palette: Image-to-Image Diffusion Models](https://arxiv.org/abs/2111.05826)**, Chitwan Saharia et al., arXiv 2021 / SIGGRAPH 2022。[External: citation] [abstract-only]  
   Palette 用条件扩散与去噪目标替代 cGAN 训练，以同一框架覆盖上色、修补、扩图和 JPEG 修复。它保留 image-to-image 问题，但生成机制不再是单次 GAN 前向。

7. **[InstructPix2Pix: Learning to Follow Image Editing Instructions](https://arxiv.org/abs/2211.09800)**, Tim Brooks et al., CVPR 2023。[External: citation] [abstract-only]  
   InstructPix2Pix 的名称延续 pix2pix，但条件变成“输入图像 + 自然语言编辑指令”。它用合成训练对训练条件扩散模型，不是原始 pix2pix 的 U-Net + PatchGAN 直接升级版。

8. **[Adding Conditional Control to Text-to-Image Diffusion Models](https://arxiv.org/abs/2302.05543)**, Lvmin Zhang et al., 2023。[External: citation] [abstract-only]  
   ControlNet 将边缘、深度、分割等空间控制接入冻结的预训练 text-to-image diffusion backbone，并用 zero-initialized convolutions 渐进学习条件分支。它利用大规模预训练先验，而原始 pix2pix 从头学习一个任务特定映射。

### 9.5 单步扩散骨干与 GAN 目标重新汇合

9. **[One-Step Image Translation with Text-to-Image Models](https://arxiv.org/abs/2403.12036)**, Gaurav Parmar et al., 2024。[External: citation] [abstract-only]  
   pix2pix-Turbo / CycleGAN-Turbo 把配对与无配对的对抗目标迁移到单步 diffusion backbone。它把潜空间扩散模块整合为单个端到端生成器，以少量可训练权重实现 one-step inference。[External: official-code] 官方实现为 [GaParmar/img2img-turbo](https://github.com/GaParmar/img2img-turbo)。

[Interpretation] 这条发展线不是简单的“新方法替代旧方法”。它依次放宽或重写了不同假设：是否需要配对、是否允许一对多、怎样保存高分辨率语义、是否借助大规模预训练、以及是否接受迭代式采样成本。原始 pix2pix 仍是理解这些权衡的最清晰基线之一。

## 10. 学习检查题

1. 为什么让判别器观察 $x$ 能抑制“所有输入都生成同一张真实图”的退化解？请对比公式 (1) 与公式 (2)。
2. L1 与 70x70 PatchGAN 分别主要约束哪些频率或统计性质？为什么它们能互补？
3. Table 1 中，为什么 L1+GAN 即使使用无条件判别器，也远好于纯 GAN？
4. 如何解释 16x16 判别器的平铺伪影，以及 286x286 全图判别器得分反而下降？
5. 为什么“输出看起来真实”不能推出“输出与输入语义对应正确”？请结合 Figure 10 回答。
6. 若要严格复现 Table 2，你会如何控制 batch size、瓶颈 BatchNorm、test-time dropout、代码提交和随机种子？
7. BicycleGAN、CycleGAN、CUT、Palette 和 pix2pix-Turbo 分别修改了 pix2pix 的哪一个核心假设？

## 11. 来源与核验记录

- [Paper evidence] 读取 arXiv v3 的 17 页 PDF 全文；arXiv 官方 HTML 转换不可用，因此没有把摘要代替全文。
- [Paper evidence] 使用文本提取逐页定位 Sections 1-6、Equations 1-4、Tables 1-6、Figures 1-21，并目视核对方法、实验、失败案例和附录关键页面。
- [External: official-code] 核对官方项目页、原始 Torch 仓库、当前推荐 PyTorch 仓库与 img2img-turbo 仓库。
- [External: citation] 9 个外部候选均打开规范 arXiv 页面并匹配标题与第一作者；Palette 与 InstructPix2Pix 的会议记录另有 DOI 匹配。外部方法细节均保留 `[abstract-only]` 边界。
- 检索范围：pix2pix 谱系、配对与无配对转换、多模态输出、高分辨率语义合成、扩散式 image-to-image、语言/空间控制和单步现代后继；检索日期 2026-07-15。
- 具名缺口：未做穷尽式系统综述；未独立重跑训练；原论文未提供随机种子、完整学习率日程、全部数据划分索引和多次训练统计。

Status: complete

---

## 关联知识节点

- **无配对演进**：[[CycleGAN无配对图像翻译论文精读]] — 从配对 L1 监督到无配对双向循环一致性
- **损失底座**：[[L1范数与L2范数]] — L1 损失抑制模糊与 PatchGAN 高频纹理建模的分工
