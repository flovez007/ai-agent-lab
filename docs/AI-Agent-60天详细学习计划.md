# AI Agent 60 天详细学习计划

> 2027-01-04 开始，工作日每天 2 小时，周末/假期不学，2027-04-06 结业。
> 每天固定：10 分钟闭卷回忆 → 20 分钟看课 → 70 分钟构建（AI 写、你审改测；地基手写）→ 20 分钟笔记。
> 每课四要素：学什么 / 重点 / 学完要能回答的理论问题 / 代码产出。理论问题答不出 = 没学会，第二天先补。
> 仓库：https://github.com/flovez007/ai-agent-lab ，笔记放 notes/dayN.md，代码放 weekXX/。

## 第 1 周 应用向模型认知

### Day 1 模型 API 全貌
- 学什么：Hello-Agents 第 1 章；裸 HTTP 调模型
- 重点：请求/响应结构、choices、usage、finish_reason、思考模式的 reasoning_tokens
- 理论问题：①一次调用里模型「记得」上一轮吗，为什么？②usage 里哪些 token 花钱？③finish_reason 有哪几种，各意味着什么？
- 代码产出：week01/day01_hello_llm.py 打印完整响应并逐字段注释

### Day 2 采样参数
- 学什么：Hello-Agents 第 3 章前半；temperature/top_p/max_tokens 实验
- 重点：随机性控制、截断、思考模式下参数失效
- 理论问题：①什么任务该用 temperature=0？②max_tokens 截断时程序该怎么处理？③为什么同一问题每次回答不同？
- 代码产出：参数实验脚本 + 记录表（3 档温度 × 3 次）

### Day 3 流式与错误处理
- 学什么：厂商文档流式部分；SSE 格式
- 重点：首 token 延迟、流式拼接、超时与错误码（401/402/429/5xx）
- 理论问题：①流式为什么体验好，总耗时变了吗？②429 和 402 分别该怎么应对？③超时后重试有什么风险？
- 代码产出：流式打印脚本 + 延迟测量 + 故意填错 key 的错误记录

### Day 4 模型选型实测
- 学什么：两家模型卡与定价；同题对比
- 重点：能力/价格/延迟三角、缓存命中价、思考开关的成本差
- 理论问题：①什么场景值得用贵模型？②缓存命中怎么省钱，什么内容适合放缓存前缀？③选型为什么不能只看榜单？
- 代码产出：10 任务 × 2 模型对比脚本 + 选型表 v1

### Day 5 周复盘
- 学什么：回顾笔记；闭卷写《应用开发者需要懂的 LLM 边界》
- 重点：幻觉、上下文窗口、知识截止、无状态
- 理论问题：①模型为什么会一本正经胡说，工程上怎么兜底？②上下文窗口大就不用 RAG 了吗？
- 代码产出：整理仓库提交；场景矩阵填第一行（直接调 API）

## 第 2 周 裸写 Agent 循环（地基手写）

### Day 6 结构化输出
- 学什么：吴恩达 Module 1；JSON Schema + Pydantic 校验
- 重点：让模型输出可被代码消费、校验失败重试
- 理论问题：①为什么不能靠正则解析模型输出？②校验失败重试几次合理，为什么？
- 代码产出：结构化抽取脚本（输入文本→校验过的对象）

### Day 7 提示工程
- 学什么：Hello-Agents 提示工程；System Prompt 三版对比 + Few-shot
- 重点：角色/约束/格式/示例各自的作用
- 理论问题：①System 和 User 消息的权重差别？②Few-shot 示例选错会怎样？③提示词能当安全边界吗？
- 代码产出：三版提示对比记录

### Day 8 工具调用往返（手写）
- 学什么：Tool Calling 文档；定义 2 个工具
- 重点：tool_calls 结构、参数生成、结果回传格式
- 理论问题：①模型真的「执行」了工具吗？②工具描述写得差会发生什么？③工具参数谁来校验？
- 代码产出：手动完成一轮完整工具调用往返

### Day 9 Agent 循环（手写）
- 学什么：while 循环 + 步数上限 + 停止条件 + 工具报错回传
- 重点：循环终止、异常不崩、轨迹记录
- 理论问题：①Agent 为什么会死循环，怎么防？②工具报错应该抛异常还是回传给模型？③步数上限设多少的依据是什么？
- 代码产出：约 150 行循环核心

### Day 10 里程碑①
- 学什么：组装命令行 Agent（3 工具、多轮）；周五闭卷重写循环
- 重点：多轮状态、工具注册表
- 理论问题：①固定流程和 Agent 的分界在哪？②什么需求坚决不该用 Agent？
- 代码产出：里程碑①可演示；矩阵填 Agent 循环行

## 第 3 周 范式与源码定向读

### Day 11 ReAct
- 学什么：Hello-Agents 第 4 章 ReAct
- 重点：思考-行动-观察显式轨迹
- 理论问题：①ReAct 比直接工具调用多了什么？②轨迹显式化对调试和成本的影响？
- 代码产出：里程碑①加 ReAct 轨迹输出

### Day 12 Plan-and-Solve 与 Reflection
- 学什么：Hello-Agents 第 4 章后半；同题三范式对比
- 重点：先规划后执行、自我批评的代价
- 理论问题：①什么任务适合先规划？②Reflection 为什么可能越改越差？
- 代码产出：三范式对比表（步数/Token/效果）

### Day 13 Python 工程化补齐
- 学什么：FastAPI/Pydantic 文档；async 基础
- 重点：参数校验、异步并发、项目结构
- 理论问题：①Agent 服务为什么需要 async？②Pydantic 校验和手写 if 的区别？
- 代码产出：FastAPI 一个带校验的接口

### Day 14 源码定向读 smolagents
- 学什么：读 agents.py 核心；与自己实现对照
- 重点：框架在循环外包了什么（记忆、工具、停止）
- 理论问题：①框架的价值到底在哪几处？②什么情况下裸写比框架好？
- 代码产出：一页对照笔记

### Day 15 周复盘
- 学什么：里程碑①加 Reflection 自检；闭卷重建
- 重点：效果对比要有数据
- 理论问题：①自检的收益怎么量化？
- 代码产出：自检版 Agent + 对比数据

## 第 4 周 RAG 全链路（拼装手写）

### Day 16 Embedding
- 学什么：All-in-RAG 基础章；10 句话向量相似度实验
- 重点：语义检索原理、向量维度、相似度度量
- 理论问题：①为什么关键词搜不到的它能搜到？②Embedding 模型换了要重建索引吗？
- 代码产出：相似度排序实验脚本

### Day 17 文档切分
- 学什么：All-in-RAG 数据处理章；两种切分策略对比
- 重点：块大小、重叠、元数据设计
- 理论问题：①块太大和太小各有什么问题？②元数据能解决什么检索问题？
- 代码产出：切分对比 + 元数据方案

### Day 18 向量入库与召回
- 学什么：All-in-RAG 索引章；pgvector 或本地向量库
- 重点：索引、TopK、相似度阈值
- 理论问题：①TopK 取大取小的取舍？②召回不相关片段时模型会怎样？
- 代码产出：入库 + 召回脚本

### Day 19 引用回答与重排
- 学什么：All-in-RAG 检索进阶；混合检索或重排二选一
- 重点：上下文拼装（手写）、出处标注、拒答
- 理论问题：①怎么让模型「不知道就说不知道」？②重排解决的是召回还是排序问题？
- 代码产出：带引用回答的知识库问答

### Day 20 里程碑②
- 学什么：20 条测试问题人工评分；周复盘
- 重点：用分数定位问题在召回还是生成
- 理论问题：①RAG 和长上下文直塞怎么选？②评分低先查哪一环？
- 代码产出：里程碑② + 评分表；矩阵填 RAG 行

## 第 5 周 记忆与上下文工程

### Day 21 会话记忆
- 学什么：Hello-Agents 记忆章；状态保存与恢复
- 重点：历史回写、reasoning 内容不回传
- 理论问题：①API 为什么不存对话？②历史越长成本怎么涨？
- 代码产出：重启可续聊的 Agent

### Day 22 上下文压缩
- 学什么：微软课上下文工程；摘要压缩与裁剪
- 重点：窗口预算、摘要失真
- 理论问题：①压缩丢了什么，什么时候不能压？②裁剪和摘要怎么选？
- 代码产出：长对话压缩策略实现

### Day 23 长期记忆与成本账本（重点课）
- 学什么：微软课记忆课；用户偏好存取；AOCI 认知索引思路（见链接索引）
- 重点：什么该记、记忆污染、单次任务成本核算；记忆的四种形态对比——对话历史、摘要压缩、向量检索记忆、结构化认知索引（AOCI 式：随版本演进的高密度索引）
- 理论问题：①长期记忆写错了怎么纠正？②一次 Agent 任务的成本由哪几部分构成？③为什么「索引先行」比「边做边搜」省 token？④记忆和 RAG 的边界在哪？
- 代码产出：偏好存取 + Token 账本 + 四种记忆形态对比表

### Day 24 编排模式全景
- 学什么：Anthropic《Building Effective Agents》
- 重点：五种编排模式与业务场景映射
- 理论问题：①工作流和 Agent 的本质区别？②什么时候该从工作流升级到 Agent？
- 代码产出：模式-场景映射笔记；节前收尾提交

### Day 25 节后重启
- 学什么：跑通里程碑①②，修遗忘点
- 重点：闭卷回忆全部核心概念
- 理论问题：①前 4 周最重要的三个判断是什么？
- 代码产出：两个里程碑恢复可运行

## 第 6 周 LangGraph + FastAPI 服务化

### Day 26 LangGraph 入门
- 学什么：LangGraph 课程 Module 1；状态/节点/边
- 重点：状态图骨架（手写理解）
- 理论问题：①状态图比 while 循环多了什么表达能力？
- 代码产出：第一个可运行的图

### Day 27 框架重写里程碑①
- 学什么：LangGraph 课程 Module 2
- 重点：裸写 vs 框架的代码量与可控性
- 理论问题：②框架的黑盒风险在哪，什么情况裸写更划算？
- 代码产出：LangGraph 版 Agent + 对比笔记

### Day 28 服务化
- 学什么：FastAPI 流式响应；会话管理、错误处理
- 重点：SSE、并发、超时传递
- 理论问题：①Agent 接口为什么必须流式？②客户端断开后任务该怎么办？
- 代码产出：可被 curl 调用的流式接口

### Day 29 RAG 并入服务
- 学什么：里程碑②并入同一服务
- 重点：路由、统一错误格式、日志
- 理论问题：①一个服务多能力 vs 多个服务怎么选？
- 代码产出：双能力服务

### Day 30 里程碑③
- 学什么：简单压测；闭卷重建图结构
- 重点：并发与延迟瓶颈定位
- 理论问题：①延迟主要花在哪，怎么测？
- 代码产出：里程碑③ + 延迟数据

## 第 7 周 记忆与知识深化（原 Java 集成周，Spring AI 已跳过）

### Day 31 AOCI 实操
- 学什么：AOCI-CODE 文档；给 kidgrow 仓库建认知索引
- 重点：索引条目质量、增量维护、token 成本实测
- 理论问题：①索引条目写什么才对 Agent 有用？②索引过期了会发生什么、怎么发现？
- 代码产出：kidgrow 认知索引 + 建索引成本账

### Day 32 长期记忆落地
- 学什么：Mem0 文档；用户偏好/事实记忆接入你的 Agent
- 重点：写入策略、召回时机、记忆纠正
- 理论问题：①什么该自动记、什么必须用户确认？②记忆冲突时以谁为准？
- 代码产出：带长期记忆的 Agent

### Day 33 知识库增量更新
- 学什么：文档变更检测、增量重嵌入、版本与回滚
- 重点：知识新鲜度、删除同步
- 理论问题：①知识库和源数据不一致时用户会看到什么？②全量重建和增量更新的取舍？
- 代码产出：增量更新管线

### Day 34 记忆与知识的边界实验
- 学什么：同一问题分别用 RAG 知识、长期记忆、认知索引回答
- 重点：成本/准确率/延迟三方对比
- 理论问题：①什么信息放知识库、什么放记忆、什么放索引？
- 代码产出：三方对比数据表

### Day 35 记忆架构设计文
- 学什么：写《Agent 的记忆与知识架构》设计文档
- 重点：四种记忆形态的选型结论
- 理论问题：①你的架构在什么规模下会失效？
- 代码产出：可发布文章；矩阵更新记忆行

## 第 8 周 LangGraph 进阶与多 Agent

### Day 36 人机介入
- 学什么：LangGraph 课程 Module 3；checkpoint
- 重点：中断/恢复/人工改状态
- 理论问题：①什么操作必须人工确认？②checkpoint 存什么、存哪？
- 代码产出：可暂停续跑的任务

### Day 37 进阶特性
- 学什么：LangGraph 课程 Module 4–5；并行/子图/长期记忆选一
- 重点：并行的成本与一致性
- 理论问题：①并行省的是时间还是钱？
- 代码产出：选定特性的可演示实现

### Day 38 双 Agent 实验
- 学什么：Hello-Agents 多 Agent 章；Supervisor 模式
- 重点：分工、通信、结果合并
- 理论问题：①多 Agent 的协调成本花在哪？
- 代码产出：Supervisor 双 Agent

### Day 39 多 vs 单对比
- 学什么：吴恩达多 Agent 部分；成本延迟实测
- 重点：判断表
- 理论问题：①什么信号说明该上多 Agent，什么信号说明不该？
- 代码产出：多/单对比判断表

### Day 40 源码定向读 LangGraph
- 学什么：prebuilt ReAct 源码对照你的图
- 重点：框架预置件的边界
- 理论问题：①预置件什么时候该拆掉自己写？
- 代码产出：对照笔记；周复盘

## 第 9 周 MCP

### Day 41 MCP 概念与试用
- 学什么：MCP 短课前半；接一个现成 Server
- 重点：Client/Server、Tools/Resources/Prompts
- 理论问题：①MCP 解决了什么以前解决不了的问题？②它和普通 API 的区别？
- 代码产出：调用现成 MCP 工具成功

### Day 42 写 MCP Server
- 学什么：MCP 短课后半；FastMCP
- 重点：把真实业务能力协议化
- 理论问题：①什么能力值得做成 MCP，什么不值得？
- 代码产出：本地可调的 MCP Server

### Day 43 测试与权限
- 学什么：MCP Inspector；权限与失败处理
- 重点：工具风险分级、异常返回
- 理论问题：①MCP 工具被提示注入利用的风险在哪？
- 代码产出：异常用例全过

### Day 44 跨客户端调用
- 学什么：用现成 MCP 客户端（Cursor/Claude Desktop 等）调你的 Server
- 重点：协议的客户端无关性、兼容性坑
- 理论问题：①协议标准化对生态意味着什么？
- 代码产出：第三方客户端调通你的 Server

### Day 45 里程碑④
- 学什么：MCP Server 整理成可开源仓库
- 重点：README 与示例即产品
- 理论问题：①别人为什么愿意用你的 Server？
- 代码产出：里程碑④；矩阵填 MCP 行

## 第 10 周 Evals 与可观测

### Day 46 评测集设计
- 学什么：吴恩达评测部分；50 条问题（事实/引用/拒答/边界）
- 重点：评测集代表真实分布
- 理论问题：①评测集和测试用例的区别？②拒答题为什么重要？
- 代码产出：评测集落盘

### Day 47 基线与裁判
- 学什么：All-in-RAG 评估章；LLM-as-Judge + 人工抽查
- 重点：裁判靠谱程度验证（打分逻辑手写）
- 理论问题：①LLM 裁判的偏差有哪些？②基线分有什么用？
- 代码产出：基线报告

### Day 48 Trace 落地
- 学什么：每步耗时/Token/工具入参出参记录
- 重点：任意一次运行可复盘
- 理论问题：①没有 Trace 的 Agent 系统为什么没法运维？
- 代码产出：Trace 查询可用

### Day 49 错误分析
- 学什么：OpenAI《Practical Guide》；失败分类排序
- 重点：按影响排优化优先级
- 理论问题：①为什么先修高频失败而不是最难的？
- 代码产出：优化清单（有序）

### Day 50 迭代复测
- 学什么：修最高优先级问题，复测对比
- 重点：分数变化归因
- 理论问题：①分数没变可能说明什么？
- 代码产出：复测报告；周复盘

## 第 11 周 安全、成本与部署

### Day 51 护栏
- 学什么：微软课安全课；提示注入测试与防御
- 重点：工具风险分级、写操作确认
- 理论问题：①提示注入为什么无法根治，只能分层防御？
- 代码产出：注入测试用例集 + 防御

### Day 52 成本工程
- 学什么：模型分级路由、缓存、成本看板
- 重点：小模型扛大头、大模型兜底
- 理论问题：①分级路由的误判代价是什么？
- 代码产出：单次任务成本看板

### Day 53 模型网关
- 学什么：多供应商接入、限流、熔断、降级
- 重点：切供应商不改业务代码
- 理论问题：①网关抽象漏了什么（各家参数差异）？
- 代码产出：可切换供应商的网关

### Day 54 本地模型降级
- 学什么：Ollama 接入；fans-dell 实测云端混搭
- 重点：断云端降级运行
- 理论问题：①本地小模型适合兜底哪些任务？
- 代码产出：降级链路实测

### Day 55 微调选型判断
- 学什么：Prompt vs RAG vs 找人微调决策表
- 重点：买 vs 建的判断框架
- 理论问题：①什么信号说明该考虑微调了？
- 代码产出：决策表；矩阵补全

## 第 12 周 毕业项目 kidgrow 智能助手

### Day 56 项目骨架
- 学什么：服务 + RAG（恐龙资料）+ 工具（学习进度）整合
- 重点：主链路先通
- 理论问题：①这个项目为什么需要 Agent 而不是固定流程？
- 代码产出：主链路跑通

### Day 57 护栏与评测
- 学什么：儿童适龄控制；50 条评测集第一轮
- 重点：安全边界、拒答策略
- 理论问题：②儿童场景的护栏和成人场景有何不同？
- 代码产出：评测分数 v1

### Day 58 迭代优化
- 学什么：按评测结果修最高优先级问题
- 重点：数据驱动迭代
- 理论问题：①这次优化的归因证据是什么？
- 代码产出：评测分数 v2（提升）

### Day 59 上线与文档
- 学什么：架构全景图、选型说明、部署
- 重点：讲清每个选择为什么
- 理论问题：①如果流量涨 10 倍，先崩的是哪一环？
- 代码产出：可演示的线上项目

### Day 60 结业
- 学什么：项目演示、20 问自测、复盘文章、下一阶段计划
- 重点：场景-技术矩阵定稿
- 理论问题：①12 周前和现在，你的判断力差在哪三件事上？
- 代码产出：作品集完成

## 资料链接索引（按天查）

主教材：
- Hello-Agents 在线阅读（国内加速）：https://hello-agents.datawhale.cc （Day 1、2、7、11、12、21、38）
- Hello-Agents 仓库（含配套代码）：https://github.com/datawhalechina/hello-agents
- All-in-RAG 在线阅读：https://datawhalechina.github.io/all-in-rag/ （Day 16–20、47）
- All-in-RAG 仓库：https://github.com/datawhalechina/all-in-rag

课程（免费）：
- 吴恩达 Agentic AI：https://www.deeplearning.ai/courses/agentic-ai/ （Day 6、15、39、46）
- LangChain Academy Introduction to LangGraph：https://academy.langchain.com/courses/intro-to-langgraph （Day 26、27、36、37）
- MCP 短课（DeepLearning.AI × Anthropic）：https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/ （Day 41、42）
- 微软 AI Agents for Beginners：https://github.com/microsoft/ai-agents-for-beginners （Day 22、23、51）

必读文章：
- Anthropic《Building Effective Agents》：https://www.anthropic.com/research/building-effective-agents （Day 24）
- OpenAI《A Practical Guide to Building Agents》：https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf （Day 49）

官方文档：
- FastAPI 中文文档：https://fastapi.tiangolo.com/zh/ （Day 13、28）
- Pydantic 文档：https://docs.pydantic.dev/ （Day 6、13）
- - LangGraph 文档：https://langchain-ai.github.io/langgraph/ （Day 26、27、36、37）
- MCP 官方文档：https://modelcontextprotocol.io/ （Day 41–43）
- TokenHub 文档：https://cloud.tencent.com/document/product/1823 （Day 1、3、4）
- Ollama：https://ollama.com/ （Day 54）

记忆专题：
- AOCI-CODE（仓库认知索引，MCP）：https://github.com/aoci-spec/aoci-code （Day 23、31）
- Mem0（长期记忆层）：https://github.com/mem0ai/mem0 （Day 23 对照、32 实操）

源码定向读：
- smolagents：https://github.com/huggingface/smolagents （Day 14）
- OpenAI Agents SDK：https://github.com/openai/openai-agents-python （Day 14 对照）
- LangGraph：https://github.com/langchain-ai/langgraph （Day 40）
- FastMCP：https://github.com/PrefectHQ/fastmcp （Day 42 对照）

你的工具：
- 学习仓库：https://github.com/flovez007/ai-agent-lab
- Gemini Notebook（闪卡/测验/音频概览）：https://notebooklm.google.com/
- Gemini Deep Research：https://gemini.google.com/

## 新鲜度核查（2026-12-31 重检）

- Hello-Agents：91K+ star，2026-12-16 仍在更新，16 章含记忆/上下文工程/MCP/Agent Skills 对比——当前有效。
- All-in-RAG：2025-06 建仓持续更新，含 GraphRAG/Agentic RAG——当前有效。
- LangGraph：1.0 于 2025-10 发布并承诺 2.0 前无破坏性变更，2026-12 已到 1.3.x——学 1.x API，三年内不过时；锁定版本学习。
- MCP：协议当前版 2026-07-28（无状态 HTTP 演进）——概念层稳定，传输细节以官方文档为准。
- 吴恩达 Agentic AI / LangGraph Academy / MCP 短课：概念与模式层内容，不随版本过期。
- 视频辅助：黑马 2026 版 LangChain+LangGraph（2026-03）、尚硅谷 2026 版 LangChain（2026-06）均为当年新课。
- 付费课结论：暂不需要。免费官方源已覆盖全部内容且更新更快；付费课的价值在答疑和项目陪跑，等第 6 周后若卡壳再考虑。
- 防过期机制：每月 1 号监督复检一次版本与链接，框架大版本变化时调整对应周任务。
