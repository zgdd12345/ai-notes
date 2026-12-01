---
title: SHAP（SHapley Additive exPlanations）模型可解释性分析
date: 2026-11-30
updated: 2026-11-30
series: machine-learning
status: growing
draft: false
aliases:
  - SHAP分析
tags:
  - machine-learning
  - xai
  - shap
---

**SHAP（SHapley Additive exPlanations）** 基于博弈论的 **沙普利值（Shapley Value）**，用于解释机器学习模型的预测结果。其核心思想是将单个样本的模型输出分解为各特征的加性贡献，形式为：

$$
f(x) = \phi_0 + \sum_{j=1}^{M} \phi_j(x)
$$

其中，$\phi_j(x)$表示特征 $j$对预测结果的 **平均边际贡献**，$\phi_0$ 为模型在基线样本（背景分布）上的期望输出。  
SHAP 通过枚举特征加入顺序并计算边际增益的期望，实现了 **公平、可解释** 的特征归因，能够同时考虑特征之间的交互作用，并满足 **局部精确性（Local Accuracy）**、**零贡献性（Missingness）** 和 **一致性（Consistency）** 等理论公理，因此结果具有明确的数学依据。

在实现上，**TreeSHAP** 可在树模型中高效（近似）精确计算，**KernelSHAP** 适用于任意黑盒模型。  
全局层面可通过$\text{mean}(|\phi_j|)$对特征重要性排序；  
局部层面可使用依赖图（Dependence Plot）揭示非线性与交互效应，或通过瀑布图（Waterfall Plot）解释单个样本的预测来源。  
需注意背景分布的选择及强相关特征可能导致的归因偏差。

---

## 关联知识节点

- **博弈论底座**：[[沙普利值（Shapley Value）与博弈论基础]] — 边际贡献期望与公平分配公理
- **树模型应用**：[[决策树（Decision Tree）]] & [[梯度提升决策树（GBDT与XGBoost）]] — TreeSHAP 高效归因
