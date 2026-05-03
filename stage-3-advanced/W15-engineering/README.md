# W15：工程化（流式 / 重试 / 可观测性）

## 目标

让你的 RAG / Agent 不再是个 hacky 脚本，而是有 web 接口、错误重试、成本统计、调用追踪的"半生产"系统。

## 每日打卡

### 周一（20m）— FastAPI + SSE 流式

```bash
uv add fastapi uvicorn[standard] sse-starlette
```

写一个最简 [`server.py`](server.py)：

- POST `/chat` 接收 `{"message": "..."}`
- 返回 SSE 流式响应

跑：`uv run uvicorn server:app --reload`

### 周二（20m）— 错误重试

```bash
uv add tenacity
```

包装 OpenAI 调用：

```python
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type

@retry(
    wait=wait_exponential(multiplier=1, min=2, max=30),
    stop=stop_after_attempt(5),
    retry=retry_if_exception_type((openai.RateLimitError, openai.APIConnectionError)),
)
def call_llm(...): ...
```

### 周三（20m）— Token 计数与成本

读取 OpenAI 响应里的 `usage`（prompt_tokens / completion_tokens），用一个简单 dict 维护当前模型的单价：

```python
PRICING = {
    "gpt-4o-mini": {"input": 0.15 / 1e6, "output": 0.6 / 1e6},  # USD per token
}
```

每次调用结束打印：`tokens: 1234 in + 567 out, cost: $0.0009`

### 周四（20m）— 调用追踪

二选一：

- **LangSmith**（最简单）：把 `LANGSMITH_TRACING=true` 写到 `.env`，用 `langsmith` 装饰你的函数
- **自建**（最透明）：写一个装饰器把每次 LLM 调用记入 SQLite (`prompt`, `response`, `tokens`, `latency_ms`, `model`, `timestamp`)

### 周五（20m）— Prompt 模板版本管理

把所有 prompt 抽到 [`prompts/`](prompts/) 目录，每个 prompt 一个 `.md` 文件。文件开头加：

```markdown
---
version: 2026-05-10-v2
purpose: RAG 答题主 prompt
---

You are a helpful assistant that answers based ONLY on the provided context...
```

代码里 `load_prompt("rag_answer")` 加载。

### 周六（60m）— 故障演练

模拟 3 种"故障"：

1. 把 API key 改错 → 应该看到清晰的错误日志、重试 N 次、最后给用户友好提示
2. 让 prompt 里的变量未填充 → 应该被发现（assertion / 模板引擎报错）
3. 让某次调用 timeout → tenacity 应该重试

每种故障跑一次，验证你的可观测性能不能定位问题。

## 验收标准

- [ ] 有 web 接口，浏览器/curl 能调
- [ ] 失败有重试，且重试有上限
- [ ] 每次调用的成本都有日志
- [ ] 模拟故障时能从日志快速定位

## 常见坑

- **重试雪崩**：所有失败都立即重试 → 把 API 打挂。一定要 exponential backoff
- **日志泄漏 PII**：日志里别全文记 user prompt（特别是涉及隐私的场景），脱敏或只记 hash
- **prompt 版本号忘改**：A/B 测试时一定要锁版本，不然根本不知道你测的是哪个版本
