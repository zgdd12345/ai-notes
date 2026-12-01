---
title: 《动手学 AI Agent 与工程脚手架（Harness）》导读与目录
date: 2026-11-30
updated: 2026-12-01
series: agent-harness
status: growing
draft: false
aliases:
  - 动手学 AI Agent 与工程脚手架
  - AI Agent 与 Harness Engineering 实践笔记
  - Agent 工程笔记
tags:
  - ai-agent
  - harness-engineering
  - moc
---

# 《动手学 AI Agent 与工程脚手架（Harness）》

> [!abstract] 本卷怎么学（从 30 行代码手把手搭到工业级系统）
> 拒绝一上来堆满虚头巴脑的架构名词！我们严格按动手顺序一阶一阶往上搭：
> 第 `01` 章先花 **30 行代码让大模型调起第一个外部工具、跑通最小循环** → 第 `02` 章先学会克制，搞懂**五种简单工作流和什么时候别乱上全自动 Agent** → 第 `03` 章把简陋工具**改造成防错接口、接上 MCP 标准协议并关进安全沙箱** → 第 `04` 章给它**接上私域知识库（RAG）与跨会话长期记忆** → 第 `05` 章解决东西塞多后“又笨又贵”的难题（**算清三家大厂缓存省钱账、用 `SKILL.md` 按需加载规范**） → 第 `06` 章搭起**连干几小时不崩、没过测试不准交卷的工程脚手架（Harness）** → 第 `07`–`08` 章做**多 Agent 子代理分工并亲手拆解 Claude Code、Deep Research 等真实王牌产品** → 第 `09` 章补齐上线前必修的**自动评分（`pass^k`）、查日志与防提示注入** → 最后第 `10` 章用前面的沙箱和评分器**通过强化学习（Agentic RL）直接训练会调工具的模型**。

> [!tip] 大厂一手官方文档直达（每节草稿内均已预埋对应官方文档链接）
> - **Anthropic 官方**：[Engineering 专栏](https://www.anthropic.com/engineering) · [Claude Platform Docs](https://platform.claude.com/docs/en/intro) · [Claude Code 文档](https://code.claude.com/docs/en/overview) · [Agent Skills 标准](https://agentskills.io/specification) · [MCP 协议文档](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)
> - **OpenAI 官方**：[Harness Engineering 博客](https://openai.com/index/harness-engineering/) · [Building Agents 实战手册 (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) · [OpenAI API Guides](https://developers.openai.com/api/docs/guides/agents) · [Agents SDK 文档](https://openai.github.io/openai-agents-python/) · [Codex 官方文档](https://learn.chatgpt.com/codex)
> - **DeepSeek 官方**：[DeepSeek API 文档](https://api-docs.deepseek.com/zh-cn/)（[思考模式拼接规矩](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) · [硬盘前缀缓存](https://api-docs.deepseek.com/zh-cn/guides/kv_cache/) · [工具调用](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) · [Anthropic 兼容接口](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api/)）

---

## 01. 动手写第一个 Agent：调工具与主循环
- [ ] [[什么是Agent：模型大脑加工程脚手架（Model + Harness）]] — 为什么光有大模型干不了活？20 行伪代码看穿所有 Agent 最底层的 `while` 循环本质
- [ ] [[让模型稳定吐出JSON并调用第一个工具（Function Calling）]] — 从“求模型别写错括号”到 `strict: true` 语法锁死 100% 合法 JSON，跑通第一次工具调用
- [x] [[AI Agent核心架构：规划、工具、记忆与多智能体|把单次调工具变成自主循环：边想边干（ReAct）与看报错自我纠错（Reflexion）]]
- [ ] [[三家大厂API多轮调工具实战对比（OpenAI、Claude与DeepSeek）]] — 动手接真实接口必看的坑：OpenAI `Responses API`、Claude 交错思考，以及 DeepSeek 为什么同轮必须留 `<think>`、换轮必须删 `<think>`？
- *背景延伸阅读*：[[AI Agent发展脉络与产业化研究报告]] · [[自主智能体架构、推理原理与编程应用综述]]

## 02. 先别急着全自动：五种工作流模式与任务规划
- [ ] [[80%场景更稳的做法：五种确定性工作流（Workflows）模式]] — 串行链、意图分流、并行跑、主从拆解与打分返工：用普通代码管住流程往往比自由发挥稳十倍
- [ ] [[到底什么时候才该上自主Agent：OpenAI与Anthropic官方选型指南对比]] — 精读两家官方手册：给你一张四步判断表，一眼分清该用单次调用、工作流还是自主 Agent
- [ ] [[复杂难题怎么提前探路：先列计划与思维树搜索（ToT与LATS）]] — 走一步看一步容易进死胡同，怎么让模型像下棋一样展开多条思路分支试探与剪枝？

## 03. 把工具做好用、做安全：接口设计、MCP 与沙箱
- [ ] [[为什么模型老是传错参数：专门面向大模型设计工具接口（ACI）]] — 给程序员看的 API 直接丢给大模型必翻车！精读 Anthropic 官方指南看怎么改参数、裁输出、写好报错提示
- [x] [[模型上下文协议（MCP）与多智能体通信协议综述|用一套标准协议接遍外部工具：MCP 协议原理与跨智能体通信对比]]
- [ ] [[工具上千个、返回几万行怎么办：按需搜工具与写Python调工具（CodeAct）]] — 工具塞多了吃光窗口，来回吐 JSON 又太慢：看懂动态搜工具（Tool Search）与让模型直接写脚本批处理（Programmatic Tool Calling）
- [ ] [[别让Agent误删电脑或泄密：安全执行沙箱与Git工作树隔离]] — 把命令关进 OS 沙箱 / 容器 / 微虚拟机并锁死外网，再用 Git Worktree 让几个 Agent 同时改代码互不踩踏

## 04. 给 Agent 接上知识库与记忆：从 RAG 到长期记忆
- [ ] [[PDF与表格怎么切才不断章取义：文档解析、分块与Contextual Retrieval]] — 80% 的知识库答错都是因为切块丢了主语！看懂版面解析与 Anthropic 语境注入切块法
- [ ] [[怎么搜得又快又准：向量库索引、混合检索与重排（Rerank）]] — 关键词搜专有名词 + 向量搜相近意思 + 精排模型把关的三级漏斗（前置：[[K-Means聚类算法解析]]、[[把大模型改造成检索底座：怎么训练Embedding与Reranker|训练 Embedding 与 Reranker]]）
- [x] [[高级RAG与Agentic RAG检索策略|让 Agent 自己决定怎么查资料：知识图谱（GraphRAG）与搜不到换词再搜（Agentic RAG）]]
- [ ] [[RAG答错了到底怪检索还是怪模型：评测指标与排错套路]] — 把“没搜出来”和“搜出来了但模型瞎编”拆开打分（RAGAS），对症下药修知识库
- [ ] [[怎么让Agent跨会话记住你的习惯：长期记忆系统设计（文件记忆、Letta与Mem0）]] — 下周再打开还能记得你的项目偏好与历史踩坑，新旧记忆冲突了怎么更新覆盖？

## 05. 管好上下文窗口：省钱缓存、按需加载 Skills 与压缩
- [x] [[长上下文与上下文工程（Write-Select-Compress-Isolate）|窗口给到一百万字为什么还会变笨：长上下文五大通病与“写、选、压、隔”四招解法]]（配套课件：[在线 Slides](/slides/agent-harness/01-长上下文与上下文工程授课课件.html)）
- [ ] [[怎么省下80%的API账单：OpenAI、Claude与DeepSeek缓存机制对比与避坑]] — 每轮重发几万字提示词太烧钱！算清三家 Prompt 缓存命中规则与最容易不小心打破缓存的五个坏习惯（前置：[[KV Cache与内存调度机制]]）
- [ ] [[上百个领域SOP怎么按需装进脑子：SKILL.md技能包与渐进式加载]] — 平时只占几十字目录，用到哪个技能再翻开哪本说明书：彻底治好系统提示词臃肿症
- [ ] [[聊太久窗口快满了怎么办：折叠旧工具输出与自动压缩摘要（Compaction）]] — 清理陈旧的几千行终端日志，在窗口见底前自动打包交接摘要
- [x] [[上下文工程与分层记忆系统设计思考|隐私数据怎么分级隔离，简单活和烧脑活怎么分给大小模型搭档干？]]

## 06. 搭一套皮实的工程脚手架（Harness）：防崩、自检与长任务
- [ ] [[什么是Harness Engineering：给仓库立规矩（AGENTS.md）并用测试自动纠偏]] — 精读 OpenAI 官方博客：模型够强以后，写好项目说明书 + 配好自动报错检查才是提效关键
- [ ] [[断网重启怎么接着干、运行一半怎么插话：状态保存与流式控制协议]] — 每步自动存盘续跑（Checkpointer），以及像 Codex App Server 一样边跑边实时插话改方向（Steer）
- [x] [[Stop Hook与自验证闭环：Ralph Loop机制解析|没跑通测试不准下班：用 Stop Hook 拦住偷懒交卷，逼模型自己把 Bug 修完（Ralph Loop）]]
- [ ] [[怎么让Agent连干几小时不跑偏：跨窗口交接棒与JSON进度清单]] — 精读 Anthropic 长任务方案：一个上下文窗口干不完的大工程，怎么靠进度清单像白夜班交接一样稳步做完？
- [ ] [[危险操作怎么踩刹车：权限分级、自动安全审查与人工审批门控]] — 读文件直接放行、删库发邮件弹窗待审，再配一个独立安全员自动筛查可疑命令

## 07. 多 Agent 协作：子代理分工、编排与框架怎么选
- [x] [[Subagent子智能体架构与上下文隔离实践|派个独立小弟去翻几十个文件：子代理（Subagent）怎么帮主窗口挡住垃圾噪音？]]
- [ ] [[多个Agent怎么配合才不白烧Token：主从调度、Handoffs与大厂实战复盘]] — 多 Agent 动辄多花十倍 Token，什么时候真划算？拆解 Anthropic 多代理调研系统与 OpenAI 交接模式
- [ ] [[动态工作流编排（Dynamic Workflows）]] — 用一段 Python 代码同时扇出几十个子代理并行干活再汇总结果
- [x] [[主流开源Agent框架对比与生态|把底层原理全摸透后再看工具箱：OpenAI / Claude 官方 SDK、LangGraph 与 Dify 该选谁？]]

## 08. 拆解四类热门 Agent 实战：写代码、做调研、操控电脑与数据分析
- [ ] [[代码表征的本质：AST与控制流]] — 代码不是普通散文：先看懂语法树（Tree-sitter AST）、控制流与函数调用图
- [ ] [[大型代码库中的Code Agent工作机制]] — 面对十几万行老项目，编码 Agent 是怎么画全局地图（Repo Map）并精准搜出要改哪几行的？
- [x] [[领域自动编程Agent：ACI接口、GraphRAG与语法约束解码|拆解自动修 Bug 鼻祖 SWE-agent：专用看码改码接口与仓库定位闭环]]
- [x] [[Claude Code系统架构与提示词工程解析|拆解终端编程标杆 Claude Code：极简主循环、缓存设计与工具约束艺术]]
- [x] [[Cursor AI编程编辑器从入门到精通|拆解 AI 编辑器 Cursor（对照 Codex 异步云端模式）：补全预测、双模协作与规则治理]]
- [ ] [[深度调研Agent（Deep Research）：怎么自动多轮查证写出带引用的长报告]] — 拆问题树、多路搜网页、遇到说法打架交叉求证，最后写出句句可查证的万字报告
- [ ] [[操控浏览器与电脑桌面（Computer Use）：读网页结构树还是看屏幕截图]] — 没有 API 的老软件也能自动化：对比读无障碍树（ARIA）与看截图点鼠标（Anthropic Computer Use / OpenAI CUA）
- [x] [[大语言模型辅助超参数调优（HPO）与AutoML智能体调研报告|数据分析与自动做实验调参 Agent：在沙箱里自己改代码跑实验找最优解]]

## 09. 上线前必修课：怎么测 Agent、查日志与防提示注入
- [ ] [[解题路径有十种怎么自动打分：大厂官方评测方法与三类评分器]] — 精读 Anthropic 与 OpenAI 评测指南：少管中间走了哪条路，盯紧最终结果状态与组合打分器
- [ ] [[撞大运跑通一次不算数：生产稳定性指标（pass^k）与核心测试榜单]] — 为什么刷榜看 `pass@k`，而企业上线必须看严苛得多的“连跑 $k$ 次全对（`pass^k`）”？
- [ ] [[线上跑死循环了怎么抓现场：全链路日志追踪（Tracing）与故障排障]] — 给每一步调工具和花掉的缓存 Token 装上显微镜（OpenTelemetry Tracing），快速揪出原地打转和假装干完
- [ ] [[网页和工具描述里藏了坏指令怎么办：间接提示注入与MCP投毒攻击]] — 读了一封带毒邮件或装了个坏插件，Agent 为什么会乖乖把你的私钥发给黑客？
- [ ] [[怎么给Agent建安全防线：把指令和外部脏数据隔开（CaMeL）与密钥代填]] — 别靠提示词求模型“别听坏人的”，从架构上锁死出站网络、隔离数据流并隐藏真实密码

## 10. 高阶：怎么用强化学习训练会调工具的 Agent（Agentic RL）
- [ ] [[不止写提示词：怎么靠环境打分直接强化微调模型（OpenAI RFT入门）]] — 拿前面第 `03` 章的沙箱和第 `09` 章的评分器当教练，让模型在试错中把调工具本领长进权重里
- [ ] [[教模型自己在思考中学会查资料：Search-R1与外部结果掩码技巧]] — 不用死板规定什么时候搜，让模型自己练出多跳查证；为什么外部搜回来的网页千万不能算进梯度损失？
- [ ] [[在真实代码仓库里跑单元测试训模型：SWE-RL原理拆解]] — 用过没过单元测试当硬奖励，模型是怎么自己悟出“先写复现脚本再改 Bug”的？
- [ ] [[怎么同时开上千个沙箱训Agent：veRL训练框架与多步功劳分配]] — 有的任务跑 3 步完事、有的卡 30 步，怎么防显卡干等？跑了 30 步最后错了到底怪哪一步（GiGPO）？
