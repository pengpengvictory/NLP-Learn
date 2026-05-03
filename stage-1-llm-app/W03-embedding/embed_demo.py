"""W3 周二-周三：玩 embedding 和余弦相似度。"""

from __future__ import annotations

import os

import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

EMBED_MODEL = "text-embedding-3-small"  # 1536 维，便宜


def embed(text: str) -> np.ndarray:
    resp = client.embeddings.create(model=EMBED_MODEL, input=text)
    return np.array(resp.data[0].embedding, dtype=np.float32)


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    # TODO 周三：实现余弦相似度
    # 公式：dot(a, b) / (norm(a) * norm(b))
    # 提示：np.dot, np.linalg.norm
    raise NotImplementedError("week-3 wednesday task")


def main() -> None:
    pairs = [
        ("猫", "狗"),
        ("猫", "汽车"),
        ("the cat", "一只猫"),
        ("hello world", "你好世界"),
        ("Python is a programming language", "Python 是一种编程语言"),
    ]

    for a, b in pairs:
        va, vb = embed(a), embed(b)
        sim = cosine(va, vb)
        print(f"sim({a!r:>40}, {b!r:>40}) = {sim:.4f}")


if __name__ == "__main__":
    main()
