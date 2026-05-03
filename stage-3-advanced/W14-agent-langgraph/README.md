# W14：Agent 进阶（LangGraph）

## 目标

把 W13 的"循环式 agent"升级为"图式 agent"——支持条件分支、human-in-the-loop、多 agent 协作。

## 每日打卡

### 周一（20m）— LangGraph Quickstart

读 [LangGraph 文档 Quickstart](https://langchain-ai.github.io/langgraph/)。

带走：

- LangGraph 把 agent 抽象成 **State + Nodes + Edges** 的图
- 比 W13 的 while-loop 灵活：你能画出"如果 X 走 A，否则走 B"
- 支持 checkpoint（可以暂停/恢复）

### 周二（20m）— ReAct from Scratch

```bash
uv add langgraph langchain-openai
```

跟着 LangGraph 的 [ReAct from scratch tutorial](https://langchain-ai.github.io/langgraph/tutorials/get-started/4-human-in-the-loop/) 跑一遍。

### 周三（20m）— 重写研究助手

把 W13 的"研究助手 Agent"用 LangGraph 重写（[`graph_agent.py`](graph_agent.py)）。

体会：

- 显式定义 State 类型（用 TypedDict）
- 节点函数 = 纯函数，输入输出都是 State
- 工具调用变成一个独立节点

### 周四（20m）— 条件分支 (Router)

加一个 router 节点，根据问题类型走不同路径：

- 数学题 → 计算器节点
- 信息查询 → web search 节点
- 闲聊 → 直接回复节点

LangGraph 用 `add_conditional_edges` 实现。

### 周五（20m）— Human-in-the-loop

在某个节点（如"执行高风险操作前"）加一个 `interrupt`，让用户确认后才继续。

### 周六（60m）— 多 Agent 协作

实现 Researcher + Writer 两个角色：

1. Researcher 用 web_search + read_url 搜集资料
2. 把资料传给 Writer
3. Writer 写一篇 500 字小报告

参考 [Multi-Agent 文档](https://langchain-ai.github.io/langgraph/tutorials/multi_agent/multi-agent-collaboration/)。

## 验收标准

- [ ] 能画出你的 agent 是什么图（手画或 mermaid）
- [ ] 一个 agent 系统里有至少 2 个不同角色 / 节点
- [ ] 知道何时该用 LangGraph、何时简单 while-loop 就够（**多数情况下后者就够**）

## 常见坑

- **过度工程**：如果你的需求其实是"先 A 再 B 再 C"的固定流程，根本不用 agent，写个函数就行
- **State 设计**：State 里塞太多东西后期难维护；只放真正需要跨节点共享的
