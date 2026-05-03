"""W2 周六：命令行 chatbot 骨架。

完成后跑：uv run python chatbot.py

要求：
- 多轮对话（保持 history）
- 流式输出
- /reset 命令清空历史
- /system <prompt> 命令切换 system prompt
- Ctrl+C 退出
"""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

DEFAULT_SYSTEM = "You are a concise, helpful assistant. Reply in the user's language."


class Chatbot:
    def __init__(self, system: str = DEFAULT_SYSTEM, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        self.model = model
        self.system = system
        self.history: list[dict[str, str]] = []

    def reset(self) -> None:
        self.history.clear()

    def chat_stream(self, user_input: str) -> str:
        # TODO: 把 user_input 加入 self.history
        # TODO: 构造完整 messages = [system] + history
        # TODO: 用 stream=True 调用，边收边 print
        # TODO: 把 assistant 完整回复也加入 history 并返回
        raise NotImplementedError("week-2 saturday task")


def repl(bot: Chatbot) -> None:
    print(f"chatbot ready (model={bot.model}). 输入 /reset 清空，/system <prompt> 切换，Ctrl+C 退出。\n")
    while True:
        try:
            user_input = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nbye")
            return

        if not user_input:
            continue
        if user_input == "/reset":
            bot.reset()
            print("(history cleared)")
            continue
        if user_input.startswith("/system "):
            bot.system = user_input[len("/system "):]
            bot.reset()
            print(f"(system prompt updated; history cleared)")
            continue

        print("bot> ", end="", flush=True)
        bot.chat_stream(user_input)
        print()


if __name__ == "__main__":
    repl(Chatbot())
