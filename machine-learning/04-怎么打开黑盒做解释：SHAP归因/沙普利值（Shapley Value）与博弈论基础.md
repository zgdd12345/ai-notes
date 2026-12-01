---
title: 沙普利值（Shapley Value）与合作博弈收益分配
date: 2026-11-30
updated: 2026-11-30
series: machine-learning
status: growing
draft: false
aliases:
  - 沙普利值（Shapley Value）
tags:
  - machine-learning
  - xai
  - shapley-value
  - game-theory
---

沙普利值（Shapley Value）来自博弈论，是一种 **公平分配合作收益的方法**。
- 在一个合作博弈里：
    - 有一群玩家 $N=\{1,2,\dots,n\}$。
    - 不同玩家组成的**子集（联盟）**$S \subseteq N$可以带来一定的收益$v(S)$。
    - 问题：整个收益 $v(N)$ 怎么在玩家之间分配才“公平”？

**Shapley 提出**：每个玩家的“合理贡献” = **在所有可能的加入顺序里，玩家的边际贡献的平均值**。


## 数学公式

对玩家 $i$，沙普利值为：

$$
\phi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|! \, (n - |S| - 1)!}{n!} \, [v(S \cup \{i\}) - v(S)]
$$
解释：
- 遍历所有不含$i$的子集 $S$。
- 计算当 i 加入这个子集时的边际贡献：  $[v(S \cup \{i\}) - v(S)]$。
- 用组合学系数$\frac{|S|!(n-|S|-1)!}{n!}$做加权（表示该子集在所有可能加入顺序中的概率）。
- 把所有情况加总，就是玩家 $i$的 Shapley 值。

---

## 关联知识节点

- **机器学习落地**：[[SHAP模型可解释性分析]] — 基于沙普利值的加性特征归因框架
