---
title: 大语言模型辅助超参数调优（HPO）与 AutoML 智能体调研报告
date: 2026-11-30
updated: 2026-11-30
series: agent-harness
status: evergreen
draft: false
aliases:
  - 大语言模型辅助超参数调优方法调研报告
tags:
  - automl
  - hpo
  - ai-agent
  - llm
  - survey
---

# 大语言模型辅助超参数调优方法调研报告

## 摘要

在传统机器学习中，模型的最终性能在很大程度上依赖于一组训练前需手动设定的超参数，如学习率、批量大小、正则化强度等。如何高效地为这些超参数寻找合适取值，长期以来是机器学习工程实践中的核心问题之一。近两年来，随着大语言模型（LLM）能力的快速提升，研究者尝试利用其内含的语义先验、上下文学习与代码生成能力辅助甚至自动完成调参任务，形成了一条新的技术路线。本报告对该方向的代表性方法进行系统梳理，将其归纳为五类：(1) 直接将 LLM 作为黑盒优化器；(2) 将 LLM 与贝叶斯优化结合；(3) 构建面向调优的 LLM 智能体；(4) 多智能体的全流程自动机器学习系统；(5) 利用 LLM 搜索推理阶段的计算资源分配策略。同时，本报告分析上述方法在准确性、成本和可复现性等方面的局限，并结合工程实践提出相应建议，供后续研究参考。

## 一、研究背景与问题动机

### 1.1 超参数及其调优

在机器学习模型的开发流程中，存在两类参数：一类是模型权重，可由训练数据自动学习得到；另一类是控制学习过程本身的参数，必须在训练前由人工设定，称为“超参数”。常见的超参数包括学习率、批量大小、网络层数、正则化系数、优化器类型等。超参数的取值会显著影响模型的最终精度、收敛速度和泛化能力，因此寻找最优超参数组合的过程——即超参数优化（Hyperparameter Optimization, HPO）——是模型开发不可或缺的一步。

### 1.2 传统调优方法及其局限

经典HPO方法包括网格搜索、随机搜索以及更先进的贝叶斯优化（Bayesian Optimization, BO）和早停类方法（如 Hyperband、BOHB）。这些方法在标准的连续或离散数值空间上效果良好，但在以下场景中仍存在明显短板：

- **冷启动效率低**：在没有任何先验试验时，需消耗较多试验才能定位有希望的区域；
- **难以利用语义信息**：传统方法将每个超参数视为独立数值，无法理解参数之间的领域含义；
- **黑盒反馈受限**：仅能利用“配置→最终评分”，难以借助训练曲线、损失日志等中间信息；
- **搜索空间受限**：难以应对包含代码片段、模型结构选择或预处理流程的广义搜索空间。

随着 LLM 在自然语言理解、代码生成与推理方面的能力增强，研究者开始尝试将其引入 HPO 流程，以弥补传统方法在上述方面的不足。

## 二、关键术语说明

为便于阅读，本报告涉及的核心术语简要说明如下，正文中不再赘述。

| 术语 | 简要解释 |
| --- | --- |
| 超参数（Hyperparameter） | 训练前需要人工设定、不通过模型训练自动学习得到的参数。 |
| 贝叶斯优化（BO） | 利用统计模型对目标函数进行建模，迭代选择最有希望的下一个候选点的搜索方法。 |
| 代理模型（Surrogate Model） | 在贝叶斯优化中替代真实目标函数进行预测的辅助模型。 |
| 冷启动（Cold Start） | 优化初期缺乏历史数据、难以判断有希望区域的状态。 |
| 上下文学习（In-context Learning） | LLM 仅依据提示中的示例完成新任务、无需更新参数的能力。 |
| 智能体（Agent） | 能感知环境、执行动作并根据反馈调整策略的程序系统。 |
| 自动机器学习（AutoML） | 将数据预处理、模型选择、超参数调优等流程自动化的研究方向。 |
| 提示（Prompt） | 输入给 LLM 的自然语言指令或上下文信息。 |

## 三、大语言模型对调优范式的价值

LLM 在大量学术论文、开源代码与技术文档上完成预训练，因此具备一定的“机器学习领域常识”。其引入使调优范式由纯数值搜索转向语义增强的启发式搜索，主要价值体现在四个方面：

- **语义先验与零样本热启动**：LLM 可根据任务描述（如数据规模、任务类型、模型结构）直接生成符合领域经验的初始配置，缓解冷启动问题 [6]。
- **过程可解释性**：当与智能体框架结合后，LLM 可读取训练日志和损失曲线，识别过拟合、梯度异常等问题，并以自然语言给出修改建议 [8]。
- **搜索空间扩展**：得益于代码生成能力，LLM 可将网络结构、预处理脚本等编码内容纳入“广义超参数”，突破固定的数值搜索空间 [9]。
- **代理建模辅助**：在与贝叶斯优化结合时，LLM 可参与初始点生成、候选采样与潜力评估，提高样本效率 [6]。

## 四、主要方法分类与代表性工作

### 4.1 LLM 作为黑盒优化器：OPRO 类方法

> [!abstract] 核心思路
> 将优化任务以自然语言描述，并把已尝试的候选与对应得分作为示例放入提示中，让 LLM 据此预测下一组候选。

OPRO（Optimization by PROmpting）[5] 是该思路的代表，已在提示工程等离散任务上取得优于人工设计的结果。然而，后续研究发现，当作为优化器的 LLM 规模较小（如 7B 量级）时，其推理能力不足以支撑迭代式自我优化，效果显著下降，甚至弱于简单的链式思考提示 [7]。因此，此类方法目前更适合作为概念验证或低成本探索工具，尚不宜直接用于工程化生产。

### 4.2 LLM 增强贝叶斯优化：LLAMBO 类方法

> [!abstract] 核心思路
> 保留贝叶斯优化的统计框架与理论保证，让 LLM 在关键环节注入语义先验。

LLAMBO 框架 [6] 将 HPO 问题以自然语言形式输入 LLM，并在以下三个环节融合 LLM 与 BO 的优势：

- **零样本热启动**：依据数据集和模型描述生成高质量初始配置；
- **语义化代理建模**：结合历史观测与参数语义评估候选潜力；
- **候选采样**：在代理模型指导下生成更符合经验的候选点。

实验表明，该混合范式在搜索早期样本稀缺阶段对热启动质量、代理建模和采样效率均有显著提升 [6]。该方法采用模块化设计，可作为既有 BO 系统的插件，也可独立运行。

### 4.3 调优专用智能体：AgentHPO

> [!abstract] 核心思路
> 将 LLM 从“候选生成器”提升为可自主开展实验的“虚拟研究助手”。

AgentHPO [8] 由若干角色协作完成：Creator Agent 负责理解任务并提出超参数组合，Executor Agent 调用底层训练流程并回收结果，整个系统在迭代中不断改进。其优势在于不仅可减少所需试验次数，还能为每次决策提供可解释的自然语言依据 [8]。需要指出，此类系统在生产环境中需要严格的沙盒执行环境，以防 LLM 生成不合法的配置或触发执行风险。

### 4.4 全流程 AutoML 系统：AutoML-GPT 与 AutoML-Agent

> [!abstract] 核心思路
> 把 LLM 的辅助范围从超参数扩展到整条机器学习流水线（数据处理、模型架构、训练脚本生成等）。

- AutoML-GPT [9] 将用户任务描述与“数据卡 / 模型卡”拼接成提示，由 LLM 生成端到端训练脚本，并预测训练日志。该方法在多个视觉与自然语言任务上取得了不错的结果。
- AutoML-Agent [10] 进一步采用多智能体架构，引入检索增强规划，将整体任务拆分为子任务（数据预处理、模型设计等），由不同 LLM 代理并行执行，并通过多阶段验证保证可靠性。在七个任务、十四个数据集上的实验显示其成功率优于单代理方案。

两者分别代表了“单代理”与“多代理”两条 AutoML 思路。

### 4.5 测试时计算资源分配:AgentTTS

> [!abstract] 核心思路
> 将“调参”概念外推到推理阶段——在多步骤复杂任务中，为每个子步骤动态选择模型与计算预算。

AgentTTS [11] 关注测试时计算最优分配（test-time compute-optimal scaling）问题:当一个复杂任务可分解为若干子步骤、每个子步骤有多种模型与预算可选时，组合呈指数级爆炸。AgentTTS 通过 LLM 智能体迭代搜索资源分配方案，并基于实验反馈进行修正，在多任务上的搜索效率和鲁棒性优于传统方法及其他 LLM 基线 [11]。该方向为模型蒸馏预算分配、级联路由策略等场景提供了新的视角。

## 五、五类方法对比

为便于横向比较，将上述五类方法的关键特征汇总如下表。

| 类别 | 代表方法 | LLM 角色 | 主要优势 | 主要风险 |
| --- | --- | --- | --- | --- |
| 4.1 黑盒优化器 | OPRO | 直接生成候选 | 接入简单、零先验 | 对模型规模敏感 |
| 4.2 增强 BO | LLAMBO | 提供先验、参与代理建模 | 兼顾理论性与语义性 | 实现复杂度较高 |
| 4.3 调优智能体 | AgentHPO | 自主迭代实验 | 可解释、可减少试验次数 | 需要安全沙盒 |
| 4.4 全流程 AutoML | AutoML-GPT / Agent | 生成完整流水线 | 覆盖端到端开发 | 输出正确性保障难 |
| 4.5 测试时分配 | AgentTTS | 选择模型与预算 | 拓展到推理阶段 | 适用范围相对窄 |

## 六、局限性与挑战

- **物理约束与幻觉问题**：LLM 输出的配置可能违反硬件限制（如显存超限）或引用不存在的 API 函数，需要在执行前进行模式校验和约束过滤。
- **算力与成本**：调用大型 LLM 自身具有不可忽视的能耗与费用，对于简单任务可能得不偿失。
- **能力依赖于规模**：研究表明 [7]，OPRO 等方法在小规模 LLM 上几乎失效，因此需要根据任务复杂度匹配合适规模的模型。
- **可复现性问题**：依赖闭源 API 的方案在模型升级后可能产生不一致输出。需在记录提示、模型版本与随机种子的同时，逐步迁移到可控的开源模型。

## 七、工程实现建议

基于上述分析，建议在实际项目中采用“LLM 增强 + 传统优化器”的混合架构，而非完全替换。

- **混合范式优先**：让 LLM 负责零样本热启动、语义候选生成与训练日志诊断，由贝叶斯优化或早停算法承担稳定的资源调度与搜索。LLAMBO 等工作已证明该范式的有效性 [6]。
- **分层校验与安全沙盒**：对 LLM 生成的配置依次进行 JSON Schema 校验、重复检测和硬件约束过滤；任何由 LLM 生成的脚本应在受限沙盒中执行。
- **按需选用模型规模**：对资源受限的简单任务，可优先使用小型微调模型；仅在复杂场景下才调用 GPT-4 等大型模型，控制成本。
- **完善实验记录**：每轮调优应记录提示、模型版本、随机种子、训练代码与数据版本，确保结果可复现，并降低对单一闭源服务的依赖。

## 八、结论

利用大语言模型辅助超参数调优已成为 AutoML 领域的重要新方向。其核心价值在于借助 LLM 的语义先验、上下文学习与代码生成能力，弥补传统方法在冷启动、复杂搜索空间和过程可解释性上的不足。OPRO 类方法证明了“用 LLM 直接生成参数”的可行性，但对模型规模敏感 [7]；LLAMBO 在贝叶斯优化框架内验证了混合范式的样本效率优势 [6]；AgentHPO 展示了智能体在简化工作流和提供解释方面的潜力 [8]；AutoML-GPT 与 AutoML-Agent 代表了单代理与多代理两条全流程 AutoML 路径 [9, 10]；AgentTTS 则把调优概念延伸到了推理时的资源分配 [11]。综合各方法的特点，工程实践中以“LLM 增强型 HPO”较为稳妥：让 LLM 负责语义层面的判断与解释，传统优化器负责稳定收敛，配合严格的校验与记录机制，可在保留方法可解释性的同时控制风险与成本。

## 参考文献

[1] Bergstra J, Bengio Y. Random search for hyper-parameter optimization. Journal of Machine Learning Research, 2012, 13: 281–305.

[2] Snoek J, Larochelle H, Adams R P. Practical Bayesian optimization of machine learning algorithms. In: Advances in Neural Information Processing Systems, 2012.

[3] Li L, Jamieson K, DeSalvo G, et al. Hyperband: A novel bandit-based approach to hyperparameter optimization. Journal of Machine Learning Research, 2018, 18(185): 1–52.

[4] Falkner S, Klein A, Hutter F. BOHB: Robust and efficient hyperparameter optimization at scale. In: Proceedings of the 35th International Conference on Machine Learning, 2018.

[5] Yang C, Wang X, Lu Y, et al. Large language models as optimizers. In: International Conference on Learning Representations, 2024. arXiv:2309.03409.

[6] Liu T, Astorga N, Seedat N, et al. Large language models to enhance Bayesian optimization. In: International Conference on Learning Representations, 2024.

[7] Zhang T, Yuan J, Avestimehr S. Revisiting OPRO: The limitations of small-scale LLMs as optimizers. In: Findings of the Association for Computational Linguistics: ACL 2024. arXiv:2405.10276.

[8] Liu S, Gao C, Li Y. AgentHPO: Large language model agent for hyper-parameter optimization. Proceedings of Machine Learning Research, 2025, 280: 1146–1169.

[9] Zhang S, Gong C, Wu L, et al. AutoML-GPT: Automatic machine learning with GPT. arXiv preprint arXiv:2305.02499, 2023.

[10] Trirat P, Jeong W, Hwang S J. AutoML-Agent: A multi-agent LLM framework for full-pipeline AutoML. arXiv preprint arXiv:2410.02958, 2025.

[11] Wang F, Liu H, Dai Z, et al. AgentTTS: Large language model agent for test-time compute-optimal scaling strategy in complex tasks. arXiv preprint arXiv:2508.00890, 2025.

---

## 关联知识节点

- **超参数基础**：[[Batch Size与学习率的关系]] — 学习率与批量大小的经典缩放法则
- **Agent 架构**：[[AI Agent核心架构：规划、工具、记忆与多智能体]] — 单智能体（AgentHPO）与多智能体（AutoML-Agent）协作范式
- **模型路由与测试时计算**：[[上下文工程与分层记忆系统设计思考]] — 测试时计算资源分配（AgentTTS）与模型分层路由
