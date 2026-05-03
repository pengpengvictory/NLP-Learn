# W13：Agent 基础（ReAct）

## 目标

理解 Agent ≠ 黑魔法——本质是一个 LLM + 一个工具调用循环；能用裸 SDK 写出来。

## 每日打卡

### 周一（20m）— ReAct 论文

读 [ReAct 论文](https://arxiv.org/abs/2210.03629) 摘要 + 第 1 个例子。

带走：

- ReAct = Reason + Act（思考一步、行动一步、观察一步、循环）
- LLM 输出格式约定：`Thought → Action → ...`
- 模型自己决定何时停（`Final Answer:`）

### 周二（20m）— Anthropic Agent 文章

读 [Anthropic: Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)。

带走（重要原则）：

- **不要把简单任务过度复杂化**：能用 prompt chain 解决就别上 agent
- workflow vs agent：workflow 是预定义的步骤；agent 是 LLM 自主决策
- 工具描述要清晰，工具数量越少越好

### 周三（20m）— 计算器 Agent

写 [`agent.py`](agent.py) 的第一个版本：

- 工具：`add(a, b)`, `subtract(a, b)`, `multiply(a, b)`, `divide(a, b)`
- 用户问"3 加 5 再乘 2 等于多少"，agent 应该调 `add(3, 5)` 然后 `multiply(8, 2)`
- 用 OpenAI / Anthropic 的 function calling 原生支持，不要自己 parse `Thought:` `Action:`

### 周四（20m）— 加第二个工具

加一个 `web_search(query)` 工具。可选：

- [Tavily](https://tavily.com/)（专为 LLM 设计，免费额度够用）
- [DuckDuckGo via duckduckgo-search](https://pypi.org/project/duckduckgo-search/)（无需 key）

### 周五（20m）— 多轮工具调用

确保 agent 能**连续调用多个工具**——一个工具结果不够时再调下一个。

测试题："2026 年的世界杯冠军是谁？乘以 100 等于多少？"

### 周六（60m）— 研究助手 Agent

实现 3 工具的研究助手：

1. `web_search(query)` → 搜索
2. `read_url(url)` → 抓取页面正文（用 [`trafilatura`](https://github.com/adbar/trafilatura)）
3. `summarize(text)` → 这个其实是 LLM 自己做，不用单独工具

测试问题："最近一周关于 [某话题] 有什么新消息？给我一个 200 字总结"

## 验收标准

- [ ] 能用裸 SDK + function calling 写一个 agent loop（不上框架）
- [ ] 知道工具描述（function description）写得好坏对 agent 行为的影响
- [ ] 能解释 ReAct 是什么、为什么早期重要、为什么现在大模型直接 function calling 就行了

## 常见坑

- **死循环**：agent 一直调用不停。加 `max_iterations=10` 强制停
- **工具调用错参数**：完善 function 描述里的 `parameters` JSON Schema
- **多轮 message 累积**：每轮的 `tool_result` 都要拼回 messages
