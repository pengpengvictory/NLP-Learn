"""W5 周六：验证 king - man + woman ≈ queen。

注意：现代大模型 embedding（如 OpenAI text-embedding-3）侧重句子语义，
对单词的算术性质可能不如经典 word2vec/GloVe 明显。如果效果不好可以改用：

    uv add gensim
    # 然后下载 GloVe 预训练向量手动加载

或者用 sentence-transformers 的小模型试试。
"""

from __future__ import annotations

import os

import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


def embed(text: str) -> np.ndarray:
    resp = client.embeddings.create(model="text-embedding-3-small", input=text)
    return np.array(resp.data[0].embedding, dtype=np.float32)


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def main() -> None:
    words = ["king", "queen", "man", "woman", "boy", "girl", "prince", "princess"]
    vecs = {w: embed(w) for w in words}

    target = vecs["king"] - vecs["man"] + vecs["woman"]
    print("king - man + woman ≈ ?")
    print()

    ranked = sorted(words, key=lambda w: -cosine(target, vecs[w]))
    for w in ranked:
        print(f"  {w:<10} sim = {cosine(target, vecs[w]):.4f}")


if __name__ == "__main__":
    main()
