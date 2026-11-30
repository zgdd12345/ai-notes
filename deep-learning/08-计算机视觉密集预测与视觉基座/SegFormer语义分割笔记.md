---
title: SegFormer 语义分割笔记
date: 2026-11-30
updated: 2026-11-30
series: deep-learning
status: seed
draft: true
aliases:
  - Segformer
tags:
  - cv
  - segmentation
  - transformer
---

经典的语义分割方法， encoder大多会输出*高分辨率的粗粒度特征* 和*低分辨率的细粒度特征*。 这样设计的好处在于语义分割可以同时保留这两种特征，从而像素分类更准以及边缘等细节的分割效果更精细。这也是我们期待设计出的Transformer encoder的效果。
