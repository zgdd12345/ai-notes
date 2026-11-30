---
title: "CycleGAN 论文精读：循环一致性无配对图像转换"
date: 2026-07-14
updated: 2026-11-30
series: deep-learning
status: evergreen
draft: false
aliases:
  - CycleGAN
  - Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks
  - CycleGAN 论文精读
tags:
  - paper
  - computer-vision
  - gan
  - image-to-image-translation
  - cv
  - image-translation
  - paper-reading
---

# CycleGAN 论文精读：Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks

> **Status: complete**  
> Mode: `graduate` | Failed task IDs: none | Retries: none | External cutoff: 2026-07-14

## 1. Paper identity and one-sentence takeaway

- **题目**：*Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks*
- **作者**：Jun-Yan Zhu, Taesung Park, Phillip Isola, Alexei A. Efros
- **会议与年份**：ICCV 2017
- **规范入口**：[arXiv:1703.10593](https://arxiv.org/abs/1703.10593)

**一句话结论**：CycleGAN 用两个方向的对抗学习匹配两个图像域的边缘分布，再用双向循环一致性约束输入信息可被恢复，从而在没有成对样本的情况下学习图像到图像的转换；但“可逆且像目标域”并不等于“语义对应唯一且正确”。[Paper section 3.2] [Interpretation]

## 2. Research problem and background

监督式图像转换通常需要配对样本 $\{(x_i,y_i)\}$，例如标签图与同一场景照片。CycleGAN 研究的是更弱的设定：只有源域样本集 $\{x_i\}_{i=1}^N$ 和目标域样本集 $\{y_j\}_{j=1}^M$，不知道任何 $x_i$ 与 $y_j$ 的对应关系。[Figure 2]

核心困难不是“让输出看起来像目标域”，而是“决定每个输入应映射到目标域中的什么位置”。单独使用 GAN 时，只要生成分布与目标分布一致，任意置换式映射也可能满足目标，因此逐样本对应关系不可识别。[Paper section 1] [Paper section 3.2]

论文引入的结构假设是：若 $G:X\to Y$ 把图像从 $X$ 翻译到 $Y$，而 $F:Y\to X$ 执行逆向翻译，则理想情况下

$$
F(G(x))\approx x,\qquad G(F(y))\approx y.
$$

这类似语言翻译中的“翻译过去再翻译回来”。它利用未配对数据提供集合级监督，再用循环约束减少可行映射空间。[Paper section 1] [Figure 3]

阅读本文需要的背景包括：GAN 的生成器与判别器博弈、卷积网络与残差块、实例归一化、PatchGAN，以及像素准确率、类别准确率和 mean class IoU 等语义分割指标。[Paper section 4] [Paper section 5.1.1]

## 3. Core contributions

1. **通用的无配对双向转换框架**：同时学习 $G:X\to Y$、$F:Y\to X$ 及两个目标域判别器，不要求成对样本，也不预设任务相关的内容相似度函数。[Paper section 2] [Figure 3]
2. **双向循环一致性**：用 $F(G(x))$ 和 $G(F(y))$ 的 L1 重建误差约束两个映射，使其在观测样本附近近似互逆。[Paper section 3.2] [Equation 2]
3. **对抗损失与循环损失的联合目标**：对抗项负责目标域真实性，循环项负责输入信息可恢复性；消融实验表明，两类损失以及两个循环方向都重要。[Paper section 3.3] [Table 4] [Table 5]
4. **统一覆盖多类应用**：包括艺术风格集合迁移、物体变形、季节迁移、照片增强、标签与照片互转、地图与航拍图互转等。[Paper section 5.2] [Figure 13]
5. **较完整的工程细节**：论文给出生成器、判别器、优化日程、重放缓冲区、数据规模和任务特定 identity loss 等复现信息。[Paper section 4] [Paper section 7.1] [Paper section 7.2]

## 4. Method walkthrough

**步骤 1：准备两个无配对样本集。** 采样 $x\sim p_{data}(x)$ 和 $y\sim p_{data}(y)$，训练时不使用样本之间的对应关系。[Paper section 3]

**步骤 2：建立四个网络。**

- $G:X\to Y$：把源域图像转换为目标域图像；
- $F:Y\to X$：执行反向转换；
- $D_Y$：区分真实 $y$ 与生成的 $G(x)$；
- $D_X$：区分真实 $x$ 与生成的 $F(y)$。[Figure 3]

**步骤 3：在两个方向做对抗分布匹配。** $G$ 与 $D_Y$ 竞争，使 $G(x)$ 像 $Y$ 域；$F$ 与 $D_X$ 竞争，使 $F(y)$ 像 $X$ 域。这里约束的是边缘分布，不是逐样本配对。[Paper section 3.1] [Interpretation]

**步骤 4：加入两个循环。** 前向循环要求 $x\to G(x)\to F(G(x))\approx x$，后向循环要求 $y\to F(y)\to G(F(y))\approx y$。双向约束比单向约束稳定；论文观察到仅保留一个循环方向时容易训练不稳或模式崩塌。[Paper section 3.2] [Figure 7]

**步骤 5：联合优化。** 两个生成器最小化两个对抗项与加权循环项，两个判别器最大化相应对抗目标。[Equation 3] [Equation 4]

**步骤 6：用工程策略稳定训练。** 实际训练把论文编号公式中的对数 GAN 损失替换为 least-squares GAN，判别器使用 50 张历史生成图像的缓冲区。[Paper section 4]

**步骤 7：必要时加入任务特定先验。** 在 painting-to-photo 和花卉照片增强任务中加入 identity mapping loss，使已经属于目标域的输入尽量保持不变，以抑制不必要的色调变化。它不是基础目标的通用组成部分。[Paper section 5.2] [Figure 9]

一个有用的理解是把系统看作两个耦合自编码器：$F\circ G:X\to X$ 与 $G\circ F:Y\to Y$。其中间表示必须同时像另一个真实图像域，因此对抗项约束“中间表示属于哪个域”，循环项约束“中间表示保留多少输入信息”。[Paper section 3.3] [Interpretation]

## 5. Key equations and symbol-by-symbol explanations

### 5.1 正向对抗损失

$$
\mathcal{L}_{GAN}(G,D_Y,X,Y)
=\mathbb{E}_{y\sim p_{data}(y)}[\log D_Y(y)]
+\mathbb{E}_{x\sim p_{data}(x)}[\log(1-D_Y(G(x)))].
\tag{1}
$$

[Equation 1]

- $X,Y$：源图像域和目标图像域。
- $x,y$：分别从 $X,Y$ 采样的图像。
- $p_{data}(x),p_{data}(y)$：两个域的经验数据分布。
- $G:X\to Y$：正向生成器。
- $G(x)$：由输入 $x$ 生成的目标域候选图像。
- $D_Y$：目标域判别器，区分真实 $y$ 与生成的 $G(x)$。
- $\mathbb{E}$：对指定数据分布求期望。
- $\mathcal{L}_{GAN}$：$G$ 与 $D_Y$ 的对抗目标；$G$ 最小化，$D_Y$ 最大化。

反向方向对应 $\mathcal{L}_{GAN}(F,D_X,Y,X)$，其中 $F:Y\to X$，$D_X$ 判断 $X$ 域真实性。[Paper section 3.1]

重要实现差异：编号公式 (1) 是对数形式，实际训练使用 least-squares GAN。生成器最小化 $\mathbb{E}_x[(D(G(x))-1)^2]$，判别器最小化 $\mathbb{E}_y[(D(y)-1)^2]+\mathbb{E}_x[D(G(x))^2]$。因此复现时不能只照抄公式 (1)。[Paper section 4]

### 5.2 双向循环一致性

$$
\mathcal{L}_{cyc}(G,F)
=\mathbb{E}_{x\sim p_{data}(x)}[\lVert F(G(x))-x\rVert_1]
+\mathbb{E}_{y\sim p_{data}(y)}[\lVert G(F(y))-y\rVert_1].
\tag{2}
$$

[Equation 2]

- $F:Y\to X$：反向生成器。
- $F(G(x))$：输入 $x$ 经正向再反向转换后的重建。
- $G(F(y))$：输入 $y$ 经反向再正向转换后的重建。
- $\lVert\cdot\rVert_1$：逐元素绝对差之和。
- $\mathcal{L}_{cyc}(G,F)$：前向与后向重建误差之和。

[Interpretation] 该式约束的是复合函数在数据样本上的近似恒等性。它没有直接比较 $G(x)$ 与某个真实配对 $y$，也不能证明跨域语义映射唯一。[Paper section 6]

### 5.3 完整目标

$$
\mathcal{L}(G,F,D_X,D_Y)
=\mathcal{L}_{GAN}(G,D_Y,X,Y)
+\mathcal{L}_{GAN}(F,D_X,Y,X)
+\lambda\mathcal{L}_{cyc}(G,F).
\tag{3}
$$

[Equation 3]

- $D_X,D_Y$：分别判断 $X,Y$ 域真实性的判别器。
- $\lambda$：循环一致性相对于两个对抗项的权重；所有报告实验中设为 10。
- $\mathcal{L}$：两个方向的对抗损失与循环损失的加权和。

[Interpretation] $\lambda$ 控制目标域真实性与输入重建之间的权衡，但论文没有报告 $\lambda$ 敏感性分析，也没有证明固定值 10 在所有任务上尺度等价。

### 5.4 极小极大优化

$$
G^*,F^*=\arg\min_{G,F}\max_{D_X,D_Y}\mathcal{L}(G,F,D_X,D_Y).
\tag{4}
$$

[Equation 4]

- $G^*,F^*$：优化后得到的两个生成器。
- $\arg\min_{G,F}$：在生成器参数上寻找使目标最小的解。
- $\max_{D_X,D_Y}$：判别器尝试最大化对抗目标。
- $\mathcal{L}(G,F,D_X,D_Y)$：公式 (3) 的完整目标。

### 5.5 任务特定的恒等映射损失

$$
\mathcal{L}_{identity}(G,F)
=\mathbb{E}_{y\sim p_{data}(y)}[\lVert G(y)-y\rVert_1]
+\mathbb{E}_{x\sim p_{data}(x)}[\lVert F(x)-x\rVert_1].
$$

[Paper section 5.2]

- $G(y)$：把已经属于目标域 $Y$ 的样本送入 $G$ 后的输出。
- $F(x)$：把已经属于目标域 $X$ 的样本送入 $F$ 后的输出。
- $\mathcal{L}_{identity}$：惩罚不必要变化的恒等正则项。
- $x,y,G,F,p_{data},\lVert\cdot\rVert_1$：含义与前述公式一致。

相关任务使用权重 $0.5\lambda$。该式没有编号，且只用于指定应用，不能当作所有 CycleGAN 实验的默认目标。[Paper section 7.1]

## 6. Experimental setup and results

**定量任务与数据。** Cityscapes labels-to-photos 使用 2,975 张 128×128 训练图，验证集测试；Google Maps maps-to-aerial 使用 1,096 张 256×256 图像并按地理位置划分。配对数据只用于获得测试真值，CycleGAN 训练仍不使用配对关系。[Paper section 5.1] [Paper section 7.1]

**其他数据。** CMP Facade 400 张；UT Zappos50K 约 50,000 张；ImageNet 中 horse 939、zebra 1,177、apple 996、orange 1,020；Flickr Yosemite 中 summer 1,273、winter 854；花卉增强中 smartphone 1,813、DSLR 3,326。[Paper section 7.1]

**不可消解的数据计数冲突。** Section 5.2 报告 Cezanne、Monet、Van Gogh、Ukiyo-e 分别为 **526、1,073、400、563** 张；Appendix 7.1 则报告 **584、1,074、401、1,433** 张。论文没有解释差异，本笔记保留两组数字，不选择其中一组作为“正确值”。[Paper section 5.2] [Paper section 7.1]

**基线。** 无配对基线包括 CoGAN、SimGAN、VGG-16 `relu4_2` feature-loss + GAN、适配后的 BiGAN/ALI；paired pix2pix 被视为具有更多监督信息的上界，而不是同信息预算的方法。[Paper section 5.1.2]

**指标。** 地图任务使用 AMT real-vs-fake；labels-to-photo 使用 FCN score；photo-to-labels 使用 per-pixel accuracy、per-class accuracy、mean class IoU。AMT 每算法 25 名参与者，每次 10 个练习试次和 40 个计分试次。[Paper section 5.1.1]

**主要结果。**

- 地图与航拍图 256×256：CycleGAN 在 map-to-photo 和 photo-to-map 上分别有 **26.8%±2.8%** 与 **23.2%±3.4%** 的结果被判断为真实；列出的无配对基线分别仅为 0.6%-2.1% 与 0.3%-2.6%。[Table 1]
- Cityscapes labels-to-photo：CycleGAN 为 **0.52 / 0.17 / 0.11**，高于所有列出无配对基线，但低于 paired pix2pix 的 **0.71 / 0.25 / 0.18**。[Table 2]
- Cityscapes photo-to-labels：CycleGAN 为 **0.58 / 0.22 / 0.16**，高于列出无配对基线，但低于 pix2pix 的 **0.85 / 0.40 / 0.32**。[Table 3]

三个数字依次为 per-pixel accuracy、per-class accuracy、class IoU。

**消融。** labels-to-photo 上，cycle-only 为 0.22/0.07/0.02，GAN-only 为 0.51/0.11/0.08，完整模型为 0.52/0.17/0.11；photo-to-labels 上分别为 0.10/0.05/0.02、0.53/0.11/0.07、0.58/0.22/0.16。单方向循环还会产生训练不稳定或模式崩塌。[Table 4] [Table 5] [Figure 7]

**证据边界。** Figure 4 使用少量随机样本展示重建接近输入；但 Figures 12-13 明确展示相对成功样例，Figure 14 展示最成功的部分测试结果并承认平均表现明显更差，正文还指出训练样本通常比测试样本更好看。因此，应用图不能当作无偏平均质量估计。[Figure 4] [Figure 14] [Interpretation]

AMT 数字也不能与早期 pix2pix 论文直接横比，因为图像处理、参与者池和实验时间不同；只能比较本文在相同条件下重跑的方法。[Paper section 5.1.1]

## 7. Limitations, failure modes, and conclusion boundaries

1. **几何变化能力弱。** dog-to-cat 等需要显著形状变化的任务往往只产生微小修改。作者推测原因是生成器偏向外观变化，但没有架构对照实验建立因果关系。[Paper section 6] [Figure 17]
2. **依赖训练分布覆盖。** horse-to-zebra 训练集中没有骑乘场景，模型不能正确处理骑马图像；无配对学习不能补足从未出现的语义组合。[Paper section 6] [Figure 17]
3. **循环一致性不保证语义正确。** photos-to-labels 有时交换 tree 与 building 标签。一个映射可以循环可逆，却仍使用错误的语义编码。[Paper section 6] [Interpretation]
4. **与配对监督仍有差距。** Tables 2-3 中 pix2pix 明显更强。论文认为某些歧义仅凭无配对数据可能无法消除，可能需要弱监督或半监督。[Table 2] [Table 3] [Paper section 6]
5. **基础目标可能偏离用户意图。** Monet-to-photo 可能把白天画作映射成日落照片；identity loss 能约束颜色，但也说明标准目标在部分任务上需要额外先验。[Figure 9]
6. **确定性单输出。** 论文承认严格的分布匹配一般需要随机映射，但实现中的 $G,F$ 没有显式噪声变量，无法自然表达一个输入对应多种合理输出。[Paper section 3.2] [Interpretation]
7. **定性样例存在选择偏差。** 部分图展示训练集输入或挑选的成功结果，且没有系统量化各类失败率。[Paper section 5.2] [Figure 12] [Figure 14]

结论应限定为：在颜色、纹理、风格和部分相近物体域上，CycleGAN 证明了完全无配对转换的可行性，并优于本文测试的无配对基线；它没有证明任意两个域之间都能恢复真实语义对应，也没有消除配对监督的价值。[Paper section 6] [Interpretation]

## 8. Reproduction notes

**生成器。** Johnson 风格残差网络，使用 reflection padding 与 instance normalization。128×128 使用 6 个残差块，256×256 及更高分辨率使用 9 个。6-block 主干为：

```text
c7s1-64, d128, d256,
R256, R256, R256, R256, R256, R256,
u128, u64, c7s1-3
```

其中 `c7s1-k` 是 7×7 Conv-InstanceNorm-ReLU，`dk` 是 stride-2 的 3×3 下采样层，`Rk` 是两个 3×3 卷积组成的残差块，`uk` 是 stride-1/2 的 fractionally-strided convolution。[Paper section 7.2]

**判别器。** 70×70 PatchGAN，结构为 `C64-C128-C256-C512`，最后卷积输出一维真假判断；第一层不使用 InstanceNorm，LeakyReLU slope 为 0.2。[Paper section 4] [Paper section 7.2]

**训练配置。**

- 从头训练，Adam，batch size 1；
- 学习率 0.0002，前 100 epochs 固定，后 100 epochs 线性衰减至 0；
- 权重初始化 $\mathcal{N}(0,0.02)$；
- $\lambda=10$；
- 判别器目标除以 2，以减慢判别器相对学习速度；
- least-squares GAN，而非编号公式 (1) 的对数损失；
- 50 张历史生成图像的 replay buffer；
- painting-to-photo 与 flower enhancement 的 identity loss 权重为 $0.5\lambda$。[Paper section 4] [Paper section 7.1]

**仍缺少的信息。** 精确 Adam momentum 参数、随机种子、若干数据集的完整图像清单与划分、下载日期、人工清洗规则和处理后的 AMT 材料没有给出。项目网站在提取文本中没有保留 URL，因此无法从本地全文解析其代码、模型、视频和随机结果。[Paper section 7.1]

全文只说明提供 PyTorch 与 Torch 实现，但本次证据包没有独立核验官方仓库，所以不把代码主张标为 [External: official-code]。

## 9. Similar methods

以下 5 项均由 arXiv 规范摘要页核验题名、作者、年份和链接；方法细节证据范围均为 [abstract-only]，不据此复述未见的实验表格。

1. **[Coupled Generative Adversarial Networks](https://arxiv.org/abs/1606.07536) (2016)**，Ming-Yu Liu, Oncel Tuzel。[External: citation] [abstract-only]  
   关系：无配对多域联合分布学习，也是 CycleGAN 的直接基线。差异：CoGAN 通过两套 GAN 的权重共享和共同潜表示约束联合分布；CycleGAN 直接学习图像映射，并使用双向循环重建。
2. **[Unsupervised Image-to-Image Translation Networks](https://arxiv.org/abs/1703.00848) (2017)**，Ming-Yu Liu, Thomas Breuel, Jan Kautz。[External: citation] [abstract-only]  
   关系：同期通用无配对图像转换框架。差异：UNIT 假设两个域共享潜空间并建立在 Coupled GANs 上；CycleGAN 不要求共享低维嵌入，以循环一致性约束直接映射。
3. **[Learning to Discover Cross-Domain Relations with Generative Adversarial Networks](https://arxiv.org/abs/1703.05192) (2017)**，Taeksoo Kim, Moonsu Cha, Hyunsoo Kim, Jung Kwon Lee, Jiwon Kim。[External: citation] [abstract-only]  
   关系：DiscoGAN 同样从无配对数据发现跨域关系，并强调保持方向、身份等属性。差异：CycleGAN 全文明确定义两个域判别器与 L1 双向循环目标；所核验的 DiscoGAN 摘要没有暴露足够细节来断言更具体的损失差异。
4. **[DualGAN: Unsupervised Dual Learning for Image-to-Image Translation](https://arxiv.org/abs/1704.02510) (2017)**，Zili Yi, Hao Zhang, Ping Tan, Minglun Gong。[External: citation] [abstract-only]  
   关系：与 CycleGAN 独立同期、结构最接近的闭环无配对转换方法。差异：DualGAN 以机器翻译 dual learning 为动机，描述 primal/dual GAN；CycleGAN 以 $G,F$ 的前后向 L1 cycle consistency 表述同类结构原则。
5. **[Unsupervised Pixel-Level Domain Adaptation with Generative Adversarial Networks](https://arxiv.org/abs/1612.05424) (2017)**，Konstantinos Bousmalis, Nathan Silberman, David Dohan, Dumitru Erhan, Dilip Krishnan。[External: citation] [abstract-only]  
   关系：同期的无监督像素空间转换与域适应方法。差异：PixelDA 聚焦单向源到目标适应，并被 CycleGAN 论文概括为使用类别标签空间的预定义内容约束；CycleGAN 使用逆映射和循环一致性，不要求任务特定相似度。

[Interpretation] 这些方法不是简单的先后替代关系：CoGAN/UNIT 以共享表示解决欠约束问题，CycleGAN/DualGAN/DiscoGAN 以双向或关系保持结构缩小映射空间，PixelDA 则用域适应目标与内容约束缩小任务范围。

## 10. Subsequent improvements and latest related methods

以下 4 项是本次有界检索核验的代表性后续工作，证据均限于 [abstract-only]。

1. **[Multimodal Unsupervised Image-to-Image Translation](https://arxiv.org/abs/1804.04732) (2018)**，Xun Huang, Ming-Yu Liu, Serge Belongie, Jan Kautz。[External: citation] [abstract-only]  
   关系：直接处理 CycleGAN 确定性一对一输出缺乏多样性的问题。差异：MUNIT 将图像分解为跨域共享内容码与域特定风格码，通过采样目标风格码实现一对多翻译。
2. **[Diverse Image-to-Image Translation via Disentangled Representations](https://arxiv.org/abs/1808.00948) (2018)**，Hsin-Ying Lee, Hung-Yu Tseng, Jia-Bin Huang, Maneesh Kumar Singh, Ming-Hsuan Yang。[External: citation] [abstract-only]  
   关系：扩展循环约束下的多模态无配对翻译。差异：DRIT 分离域不变内容与域特定属性，使用 cross-cycle consistency，并在测试时采样属性向量生成多种输出。
3. **[Contrastive Learning for Unpaired Image-to-Image Translation](https://arxiv.org/abs/2007.15651) (2020)**，Taesung Park, Alexei A. Efros, Richard Zhang, Jun-Yan Zhu。[External: citation] [abstract-only]  
   关系：重新设计内容保持约束并支持单向训练。差异：CUT 使用多层 patch 对比学习保持输入与输出局部对应，以单向映射取代 CycleGAN 的逆向生成器和双向像素重建。
4. **[One-Step Image Translation with Text-to-Image Models](https://arxiv.org/abs/2403.12036) (2024)**，Gaurav Parmar, Taesung Park, Srinivasa Narasimhan, Jun-Yan Zhu。[External: citation] [abstract-only]  
   关系：其中的 CycleGAN-Turbo 把无配对目标迁移到预训练扩散骨干。差异：它整合预训练潜空间扩散模块，以少量可训练权重构成单步端到端生成器并用对抗目标适配新域，而不是从头训练原始双生成器 CycleGAN。

CycleGAN-Turbo 只是**本次有界检索中找到并核验的最新年份方法**，不是对截至 2026-07-14 全部文献的“绝对最新”或 SOTA 声明。不同论文的数据集、指标、训练预算和先验不同，也不能从摘要中的自报结果建立统一排名。[Interpretation]

## 11. Learning-check questions

1. 为什么两个对抗损失只能约束边缘分布，不能确定逐样本语义对应？
2. 请分别写出前向循环和后向循环，并解释为什么单向循环仍可能留下一个方向欠约束。
3. 在公式 (3) 中，$\lambda$ 增大可能如何改变真实性与重建之间的权衡？论文提供了哪些证据，缺少哪些证据？
4. 为什么“$F(G(x))\approx x$”不等于“$G(x)$ 是语义正确的目标图像”？请用 tree/building 标签置换说明。
5. 编号公式 (1) 与实际训练使用的对抗损失有什么不同？复现时应采用哪一个？
6. Tables 2-3 为什么既支持 CycleGAN 的有效性，又限制了“无配对方法已经替代配对监督”的结论？
7. identity loss 解决了什么问题？为什么它也暴露了基础目标的欠约束性？
8. MUNIT、CUT 与 CycleGAN-Turbo 分别改变了 CycleGAN 的哪一项核心假设或工程结构？
9. Section 5.2 与 Appendix 7.1 的艺术家数据量冲突应如何在复现实验报告中处理？
10. 若目标任务需要大幅几何变化，你会优先检查数据覆盖、生成器架构还是损失设计？请说明可证伪的实验方案。

## 12. Sources and verification record

**工作流状态**

- Mode: `graduate`
- Final status: `complete`
- Full-text status: readable，已覆盖正文 Sections 1-7、Equations 1-4、Figures 1-17、Tables 1-5 与 Appendix
- Failed task IDs: none
- Failure history: none
- Retries: none
- Audit packet: not applicable for graduate profile
- Recovery actions: none required
- Final path: `.evidraft/notes/paper-explanations/unpaired-image-to-image-translation-using-cycle-consistent-adversarial-networks.md`

**论文来源**

- 本地全文：`/private/tmp/cyclegan.txt`
- 规范记录：[https://arxiv.org/abs/1703.10593](https://arxiv.org/abs/1703.10593)
- 全文标题与四位作者可核验；提取文本显示 `arXiv:1703.10593v7`、2020-08-24，而输入身份为 ICCV 2017。提取首页未显式打印 `ICCV 2017` 和规范 URL，此差异作为来源不确定性保留。
- 艺术家数据计数冲突已原样保留：Section 5.2 的 526/1,073/400/563 与 Appendix 7.1 的 584/1,074/401/1,433，未擅自裁决。

**外部检索范围**

- Cutoff: `2026-07-14`
- Included similar methods: **5**
- Included subsequent methods: **4**
- Rejected candidates/claims: **6**
- Evidence scope: 9 项外部工作均为 `[abstract-only]`
- Providers: `arXiv API (export.arxiv.org)`、`arXiv canonical abstract pages (arxiv.org/abs)`；R2 记录的等价名称为 `arXiv API`、`arXiv abstract pages`

**精确查询**

```text
arXiv 1606.07536 Coupled Generative Adversarial Networks
arXiv 1703.00848 Unsupervised Image-to-Image Translation Networks
arXiv 1703.05192 Learning to Discover Cross-Domain Relations with Generative Adversarial Networks
arXiv 1704.02510 DualGAN Unsupervised Dual Learning for Image-to-Image Translation
arXiv 1612.05424 Unsupervised Pixel-Level Domain Adaptation with Generative Adversarial Networks
arXiv 1804.04732 MUNIT
arXiv 1808.00948 DRIT
arXiv 2007.15651 CUT
arXiv 2403.12036 CycleGAN-Turbo
```

**拒绝记录与理由**

1. `SimGAN`：相关，但 5-source 上限下优先保留能覆盖共享表示、关系发现、双向闭环和像素域适应的组合。
2. `Image Style Transfer Using Convolutional Neural Networks`：从特定参考图迁移风格，不是两个无配对集合之间的双向映射。
3. `pix2pix`：需要配对监督，在本文中是监督上界，不属于相似无配对方法集合。
4. “CycleGAN-Turbo 是截至 cutoff 的绝对最新方法或 SOTA”：有界检索未覆盖全部文献，不支持绝对排名。
5. “根据摘要复述 MUNIT、DRIT、CUT 或 CycleGAN-Turbo 的具体性能提升数值”：摘要证据不足以审计完整实验协议和表格。
6. “四种后续方法都是对 CycleGAN 的同一种直接改进”：它们分别改变多模态建模、表示解耦、内容保持目标、训练方向数或生成器先验，研究目标不同。

除论文全文与上述 9 个规范摘要页外，没有使用搜索片段或未核验材料作为证据；由于官方代码仓库未在本次验证包中独立核验，未将任何实现标记为 `[External: official-code]`。

---

## 关联知识节点

- **配对基线**：[[pix2pix条件生成对抗网络论文精读]] — 条件 GAN 与 70×70 PatchGAN 判别器
