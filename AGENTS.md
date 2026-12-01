# AGENTS.md — Alba AI Notes 协作与写作规范

本文件定义了 AI 智能体在 `ai-notes` 知识库中进行**内容撰写、笔记重构、公式推导与目录维护**时必须遵守的核心准则。所有产出的技术内容均面向两大目标：**帮助作者构建严密通透的知识体系**，以及**作为高质量、零门槛理解的系统化公开教程供他人学习**。

---

## 1. 仓库架构与四卷职责边界

本仓库为单一 Obsidian Vault，按学科递进关系划分为四大知识卷，新增或归档笔记时必须严格遵守以下边界：

| 知识卷目录 | `series` 标识 | 职责范围与归属边界 |
| :--- | :--- | :--- |
| `machine-learning/` | `machine-learning` | **数理与统计机器学习**：通用线性代数（范数/秩/SVD）、微积分与概率信息论公理、分类/回归评估指标与可解释性（SHAP）、树模型集成（RF/GBDT/XGBoost）、降维与聚类（PCA/K-Means）。*注：当前保持精简存量结构，除非用户明确要求，不主动扩充空白章节。* |
| `deep-learning/` | `deep-learning` | **深度学习原理与现代架构**：计算图与自动微分（JVP/VJP/Autograd）、MLP、深层优化与泛化动力学（初始化/AdamW/归一化/双下降）、四大几何归纳偏置原语（CNN / RNN & SSM & 标准 Transformer / GNN）、深度自监督学习（SSL）、深度生成模型（VAE/GAN/Diffusion）、深度强化学习基础（MDP~PPO）、计算机视觉密集预测及 PyTorch/CUDA/DDP 计算底座。 |
| `llm/` | `llm` | **大模型与多模态技术**：语言建模基础、分词器（Tokenizer）与表征重排模型（Embedding/Reranker）、现代基座架构改造（RMSNorm/SwiGLU/RoPE/GQA/MLA/FlashAttention/线性混合注意力/MoE）、Scaling Laws 与预训练数据/稳定性动力学（WSD/$\mu$P/FP8/CPT）、超大规模集群 5D 并行（ZeRO/FSDP/TP/SP/PP/CP/EP）、指令微调与高效适配（SFT/LoRA/Model Merging）、偏好对齐与慢思考推理强化（RLHF/DPO/RLVR/GRPO/Test-Time Scaling）、AI 算力服务器硬件（NVIDIA A/H/B 系与昇腾等国产算力）与高性能推理引擎（KV Cache/vLLM/PD 分离/投机解码/量化压缩）、多模态与全模态（CLIP/VLM/Omni）、视频生成与世界模型（DiT/Cosmos/Genie/V-JEPA 2）、决策基础模型与具身智能（Decision Transformer/Diffusion Policy/VLA/WAM/TabPFN/TimesFM/HSTU/LDM）及科学评测、安全与机械可解释性。 |
| `agent-harness/` | `agent-harness` | **AI Agent 与 Harness Engineering**：围绕 `Agent = Model + Harness` 展开——确定性工作流（Workflows）五大模式与自主规划循环（ReAct/Reflexion）、上下文工程与生产级 RAG/GraphRAG/Agentic RAG 及长期记忆、工具工程（ACI 接口设计）与沙箱及 MCP/A2A 协议、Harness 运行时控制（StateGraph/Checkpointer/前馈规范与 Ralph Loop 自验证/HITL 门控）、Subagent 上下文隔离与多智能体编排、垂直旗舰智能体（Coding/Deep Research/GUI）及 Agentic RL 训练与轨迹评测安全。 |

- **导读入口**：根目录 [index.md](./index.md) 为全站总览；各卷下的 `index.md` 为该卷的课程目录与学习进度 Checklist（MOC）。
- **辅助目录**：`templates/` 存放标准模板；`slides/` 存放 Marp 授课课件；`scripts/` 存放维护与构建脚本。

---

## 2. 核心写作风格规范（通透、直观、易懂的教程级文风）

撰写或重构任何技术笔记时，**严禁写成枯燥的公式辞典、晦涩的论文机翻或零散的摘抄堆砌**，必须贯彻**“直觉先行、层层递进、图表说话、落地闭环”**的清晰表达风格：

### 2.1 痛点驱动与直觉先行（Motivation & Mental Model First）
- **开篇定锚**：每篇笔记开篇必须用 `> [!abstract] 核心直觉`（2–3 句话）回答三个问题：
  1. **前序痛点**：没有它之前，旧方法卡在了什么瓶颈？
  2. **核心破局点**：它最本质的创新思想是什么？
  3. **体系坐标**：它在整个知识链路中承上启下连接了谁？
- **善用精准类比**：在引入抽象概念前，先给出贴切的工程或几何直觉类比（例如：将上下文窗口类比为 CPU 高速缓存 RAM、将 PagedAttention 类比为操作系统虚拟内存分页、将矩阵的秩类比为高维数据的真实骨架维度）。

### 2.2 结构化视觉表达（Tables & Diagrams Over Walls of Text）
- **拒绝大段纯文字墙**：凡涉及多方案对比、演进脉络、复杂度权衡或概念辨析，**优先使用高信息密度对比表格**（明确列出核心思想、时间/空间复杂度、优势与局限边界）。
- **流程图解**：涉及数据流转、系统架构或多步交互时，主动绘制清晰的 **Mermaid 图表**（`flowchart` / `sequenceDiagram`）或精炼的 ASCII 架构图（注意 Mermaid 节点标签含括号等特殊字符时务必使用双引号包裹，如 `A["Query (B, H, S, D)"]`）。

### 2.3 公式与代码的“无痛拆解”（Accessible Math & Minimal Clean Code）
- **绝不裸抛公式**：
  - 公式出现前先讲清楚**物理/统计动机**；
  - 公式出现后必须逐项解释**关键符号含义、张量维度变化（Shape 追踪，如 `[Batch, Seq, Hidden]`）以及边界行为**（例如温度系数 $T \to 0$ 或 $T \to \infty$ 时的退化表现）。
- **代码聚焦核心机制**：代码示例控制在 15–30 行以内，聚焦算法最核心的张量运算或控制流逻辑，剔除无关样板代码，并在关键行注明维度或设计意图。

### 2.4 工程边界与反直觉误区（Engineering Boundaries & Pitfalls）
- 不仅讲“怎么工作”，还要明确指出**工程落地中的真实约束与常见误区**（如显存访存瓶颈、数值溢出隐患、超参数敏感区间，以及**“什么场景下不该用这项技术”**），培养读者的架构判断力。

---

## 3. Obsidian 排版与文件管理铁律

1. **标准 Frontmatter**：新建或完善笔记时，必须包含完整的 YAML Frontmatter（参考 `templates/`）：
   ```yaml
   ---
   title: "清晰准确的中文标题（可含核心英文缩写）"
   date: YYYY-MM-DD
   updated: YYYY-MM-DD
   series: deep-learning # machine-learning | deep-learning | llm | agent-harness
   status: growing       # seed (半成品草稿) | growing (主体完备) | evergreen (体系定稿)
   draft: false          # 半成品草稿设为 true，可公开阅读的完整笔记设为 false
   aliases: []
   tags: []
   ---
   ```
2. **文件命名（严禁小节数字前缀）**：
   - 具体 `.md` 笔记文件名**禁止添加 `01-`、`02-` 等序号前缀**，一律采用纯语义名称（如 `多层感知机与通用近似定理.md`），确保随时增删小节无需重命名周围文件。
   - 阅读先后顺序统一由各卷 `index.md` 中的列表顺序控制。
3. **双向链接与静态资源**：
   - 跨笔记与跨卷引用统一使用 Obsidian 最短路径双链：`[[目标笔记文件名]]` 或 `[[目标笔记文件名#章节标题|显示文本]]`。
   - 本地配图必须保存在**当前章节目录下的 `./assets/` 文件夹**中，避免引用随时可能失效的外部防盗链图床图片。
4. **数学公式与提示块**：
   - 行内公式使用 `$...$`（紧贴内容不留多余首尾空格），独立公式块使用 `$$...$$` 且前后空行。
   - 合理使用标准 Obsidian Callouts（`> [!abstract]`、`> [!important]`、`> [!tip]`、`> [!warning]`、`> [!summary]-`）突出层次，切勿连续堆叠多个 Callout。

---

## 4. 目录维护与运行环境规范

1. **导读索引同步**：每当新增、改名或完成一篇笔记（将 `draft` 设为 `false`），必须同步更新所属分卷 `index.md` 对应章节下的学习进度条目（将 `- [ ] *待补齐*：...` 更新为 `- [x] [[新笔记名]] — 一句话核心摘要`）。
2. **大章增删与重排**：一级章节目录采用两位数字前缀（`01-章节名`）。如需插入、删除、移动或重新规整大章编号，统一在项目根目录通过虚拟环境调用章节管理工具：
   ```bash
   ./.venv/bin/python scripts/chapter.py list [volume]
   ./.venv/bin/python scripts/chapter.py add <volume> <pos> <新章节名>
   ./.venv/bin/python scripts/chapter.py move <volume> <from_pos> <to_pos>
   ./.venv/bin/python scripts/chapter.py remove <volume> <pos>
   ./.venv/bin/python scripts/chapter.py renumber <volume>
   ```
3. **执行环境约束**：所有 Python 脚本执行、数据处理或包管理操作，必须先确认当前工作目录为仓库根目录，并严格在项目的 `.venv` 虚拟环境中执行（`./.venv/bin/python`）。
