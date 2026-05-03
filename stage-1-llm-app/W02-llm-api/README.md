# W2：LLM API + Prompt 工程

## 目标

熟练用裸 SDK 调 LLM——单轮、多轮、流式、工具调用都能写出来；建立"prompt 设计"的直觉。

## 每日打卡

### 周一（20m）— 申请 key + 第一次调用

1. 申请 [OpenAI](https://platform.openai.com/api-keys) 或 [Anthropic](https://console.anthropic.com/) key（**充 5 美元就够本阶段全部花销**）
2. 把 key 填进项目根的 `.env`
3. 装 SDK：`uv add openai python-dotenv`（或 `anthropic`）
4. 跑 [`hello.py`](hello.py) 模板，打印一次响应

### 周二（20m）— 流式输出

把 [`hello.py`](hello.py) 改成流式版本——观察 chunk 是怎么一段段吐出来的，理解为什么 ChatGPT 能"打字机"效果。

OpenAI: `stream=True` + `for chunk in response`
Anthropic: `client.messages.stream(...)` + `with ... as stream`

### 周三（20m）— Prompt Engineering 上半

读 [OpenAI Prompting Guide](https://platform.openai.com/docs/guides/prompt-engineering)：

- 写清楚的 instruction
- few-shot examples
- 用 delimiters（``` 或 XML）分隔输入

边读边在 chatbot 里试 3 个不同的 system prompt 看输出差异。

### 周四（20m）— Prompt Engineering 下半

读 [Anthropic Prompt Engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) 的：

- Chain of Thought（"先思考再回答"）
- XML tags（结构化 prompt）
- Prefilling assistant response

### 周五（20m）— 多轮对话

写一段维护 `messages` 列表的脚本，至少 3 轮对话，验证模型记得上下文。

参考 [`chatbot.py`](chatbot.py) 骨架。

### 周六（60m）— 命令行 chatbot

把 [`chatbot.py`](chatbot.py) 完成成一个能跑的 chatbot：

- 多轮对话（保持 history）
- 流式输出
- `/reset` 命令清空历史
- `/system <prompt>` 命令切换 system prompt
- `Ctrl+C` 退出

跑：`uv run python chatbot.py`

## 验收标准

- [ ] 不查文档能写一个流式 + 多轮的 LLM 调用
- [ ] 知道 system / user / assistant 三种角色的区别
- [ ] 能用 XML tag 或 markdown delimiter 把多个变量塞进一个 prompt 而不混淆模型

## 常见坑

- **API key 泄漏**：确认 `.env` 在 `.gitignore` 里；不要 print key
- **rate limit**：开发时用 `gpt-4o-mini` / `claude-haiku` 这种便宜快的模型
- **token 烧得快**：每次跑前心里有数——`messages` 越长越贵
