"""W5 周三：用 tiktoken 玩 token 编解码。"""

from __future__ import annotations

import tiktoken


def show_tokens(text: str, encoding_name: str = "o200k_base") -> None:
    enc = tiktoken.get_encoding(encoding_name)
    ids = enc.encode(text)
    print(f"text: {text!r}")
    print(f"encoding: {encoding_name}, total tokens: {len(ids)}")
    print(f"{'id':>8}  {'string':<30}")
    print("-" * 42)
    for tid in ids:
        s = enc.decode([tid])
        print(f"{tid:>8}  {s!r:<30}")
    print()


if __name__ == "__main__":
    samples = [
        "Hello, world!",
        "你好，世界！",
        "unhappiness vs un happiness",
        "def hello(): print('hi')",
        "🤔 emoji time",
    ]
    for s in samples:
        show_tokens(s)
