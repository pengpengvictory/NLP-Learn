"""W2 周一：第一次 LLM 调用；周二改成流式版本。

OpenAI 版（如果你用 Anthropic 把对应行改成注释里的版本）。
"""

from __future__ import annotations

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

# Anthropic 版：
# from anthropic import Anthropic
# client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def hello_oneshot() -> None:
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "用一句话解释什么是 token。"}],
    )
    print(resp.choices[0].message.content)


def hello_streaming() -> None:
    # TODO 周二：把 hello_oneshot 改成流式版本
    # 提示：stream=True；遍历 response 时打印 chunk.choices[0].delta.content
    raise NotImplementedError("week-2 tuesday task")


if __name__ == "__main__":
    hello_oneshot()
    # 周二切换到：
    # hello_streaming()
