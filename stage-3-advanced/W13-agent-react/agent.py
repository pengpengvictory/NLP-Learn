"""W13：从计算器到研究助手 Agent。

OpenAI function calling 版本。Anthropic 版本结构类似（tools 字段）。
"""

from __future__ import annotations

import json
import os
from typing import Any, Callable

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

MAX_ITERATIONS = 10


# === 工具实现 ===

def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("division by zero")
    return a / b


# 周四扩展：
# def web_search(query: str) -> str: ...
# 周六扩展：
# def read_url(url: str) -> str: ...


TOOLS: dict[str, Callable] = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


# === function calling 描述 ===

TOOLS_SCHEMA: list[dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "Add two numbers and return the result.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                },
                "required": ["a", "b"],
            },
        },
    },
    # TODO 周三：补完 subtract / multiply / divide 的 schema
    # TODO 周四：加 web_search 的 schema
    # TODO 周六：加 read_url 的 schema
]


def run_agent(user_message: str, model: str = "gpt-4o-mini") -> str:
    """运行 ReAct-style agent loop（基于 function calling）。"""
    messages: list[dict] = [
        {"role": "system", "content": "You are a helpful assistant. Use tools when needed."},
        {"role": "user", "content": user_message},
    ]

    for iteration in range(MAX_ITERATIONS):
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOLS_SCHEMA,
        )
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))

        if not msg.tool_calls:
            return msg.content or ""

        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            print(f"[iter {iteration}] {name}({args})")

            tool = TOOLS.get(name)
            if tool is None:
                result = f"unknown tool: {name}"
            else:
                try:
                    result = tool(**args)
                except Exception as e:
                    result = f"error: {e}"

            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": str(result),
            })

    return "(max iterations reached)"


if __name__ == "__main__":
    print(run_agent("3 加 5 再乘 2 等于多少？"))
