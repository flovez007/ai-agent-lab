# 第 3 周：范式与源码阅读（1/18–1/22）

目标：三种经典范式亲手实现，再读 smolagents 源码对照。

| 次 | 看什么 | 写什么 | 验收 |
|---|---|---|---|
| 11 | Hello-Agents 第 4 章 ReAct 部分 | 在里程碑①上实现 ReAct（思考→行动→观察显式输出） | 能看到每步推理轨迹 |
| 12 | Hello-Agents 第 4 章 Plan-and-Solve / Reflection | 同一任务分别用两种范式跑，记录步数、Token、效果 | 三范式对比表 |
| 13 | FastAPI/Pydantic 文档（路由、模型校验） | Python 工程化补齐：uv 项目结构、Pydantic 校验、async 基础、FastAPI 一个接口 | 接口能跑、参数校验生效 |
| 14 | 吴恩达 Module 2（Reflection） | 读 smolagents 核心 `agents.py`：找它的循环、工具定义、记忆结构，和你的实现对照 | 一页对照笔记 |
| 15 | — | 给里程碑①加 Reflection 自检；周复盘闭卷重建 | 效果对比有数据 |

## 本周收尾（周五）
- [ ] 闭卷重建本周核心机制
- [ ] 更新 docs/scenario-tech-matrix.md 一行
- [ ] 笔记齐全并已提交
