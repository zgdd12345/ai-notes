---
title: K-Means 聚类算法解析
date: 2026-11-30
updated: 2026-11-30
series: machine-learning
status: growing
draft: false
aliases:
  - Kmeans算法解析
tags:
  - machine-learning
  - clustering
  - unsupervised
---

无监督
聚类
难点：如何评估与调参

## 基本概念
1. 要得到簇的个数需要指定K值
2. 质心：均值，向量各维取平均即可
3. 距离的向量：常用欧几里得距离和余弦相似度（先标准化）
4. 优化目标： 
   $$ min\sum_{i = 1}^{k}\sum_{x \in C_1}dist(c_i,x)^2 $$

优点： 简单、快速、适合常规数据集
劣势：K值难以确定、复杂性与样本数量呈线性关系、很难发现任意形状的簇

Notes：初始状态可能导致错误聚类
