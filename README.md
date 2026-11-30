# Alba AI Notes — 系统化 AI 知识库与多端发布工程

本仓库将现代 AI 技术栈构建为单一 Obsidian 知识库（Vault），采用**“四大知识卷渐进体系 + 内容与构建引擎物理隔离”**架构，支持本地边学边补、在线数字花园发布与授课课件同源生成：

1. **Obsidian 原生管理**：所有笔记采用标准 Obsidian Flavored Markdown（OFM）书写，具体笔记使用纯语义文件名（零重命名增删小节），章节配图就近存放在 `./assets` 目录。
2. **静态网页发布与迭代**：通过 Quartz v4 编译四大知识卷（支持双向链接、知识图谱、悬停预览、KaTeX 公式、Mermaid 图表，自动隐藏 `draft: true` 草稿并按学科递进顺序排列侧边栏）。
3. **授课课件同源衍生**：`slides/` 目录维护基于 Marp 的课件源码，直接复用各章节 `assets/` 配图，一键导出网页版 HTML Slides 与离线 PDF。

---

## 目录结构

```text
ai-notes/
├── index.md                # 知识库总首页与跨卷依赖图谱
├── machine-learning/       # 第一卷：《数理与统计机器学习》（存量数理、评估、树模型与降维聚类）
├── deep-learning/          # 第二卷：《深度学习原理与现代架构》（01–09 章）
├── llm/                    # 第三卷：《大模型与多模态技术》（01–07 章）
├── agent-harness/          # 第四卷：《AI Agent 与 Harness Engineering》（01–07 章）
├── slides/                 # 授课课件（Marp 源码 + alba-tech 自定义主题）
├── templates/              # Obsidian 知识笔记 / 论文精读 / 课件模板
└── scripts/                # 章节增删管理、内容同步、网页与课件构建脚本
```

---

## 灵活增删小节与大章工作流

### 1. 增删或移动“小节（具体笔记）”
- 具体 `.md` 笔记**不加数字前缀**，直接放入对应章目录即可；由于启用了最短路径双链 `[[笔记名]]`，跨章移动笔记无需修改双链引用。
- 半成品保持 `draft: true`（`status: seed`）；定稿后改为 `draft: false` 并在该卷 `index.md` 中将待学项 `[ ]` 勾选为 `[x] [[笔记名]]`。

### 2. 插入、删除、移动或重排“大章（`01-xxx` 目录）”
使用内置的章节管理脚本（基于 `.venv` Python 运行，自动连续重编号并同步更新课件与索引中的目录路径引用）：

```bash
# 查看全部或指定知识卷的章节与笔记统计
./.venv/bin/python scripts/chapter.py list
./.venv/bin/python scripts/chapter.py list deep-learning

# 在指定位置插入新章（后续章节自动顺延重编号）
./.venv/bin/python scripts/chapter.py add deep-learning 5 图神经网络与几何深度学习

# 调整章节顺序（如将第 6 章移到第 4 章位置）
./.venv/bin/python scripts/chapter.py move llm 6 4

# 删除空章节（后续章节自动前移补齐编号；非空章节需加 --force）
./.venv/bin/python scripts/chapter.py remove deep-learning 5

# 手动增删改目录名后，一键重新规整连续编号（01, 02, 03...）
./.venv/bin/python scripts/chapter.py renumber agent-harness
```

---

## 本地网页构建与预览

构建引擎位于 `.web-engine/`（已加入 `.gitignore`），不污染知识库源码：

```bash
# 构建完整静态网站（含 Quartz 四大知识卷 + Marp 在线课件）
./scripts/build-web.sh

# 启动本地实时预览服务器
./scripts/serve-web.sh
```

---

## 授课课件构建与 PDF 导出

```bash
# 仅构建网页版 Slides 到 .web-engine/quartz/public/slides/
./scripts/build-slides.sh

# 将指定课件导出为 PDF（输出到 slides/dist/）
./scripts/export-slides-pdf.sh slides/agent-harness/01-长上下文与上下文工程授课课件.md
```
