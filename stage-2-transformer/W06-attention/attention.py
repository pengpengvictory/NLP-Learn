"""W6 周六：用 numpy 实现 self-attention。

公式：Attention(Q, K, V) = softmax(Q K^T / sqrt(d_k)) V
"""

from __future__ import annotations

import numpy as np


def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    # 数值稳定版本：减去最大值
    x = x - np.max(x, axis=axis, keepdims=True)
    e = np.exp(x)
    return e / np.sum(e, axis=axis, keepdims=True)


def attention(
    Q: np.ndarray,
    K: np.ndarray,
    V: np.ndarray,
    mask: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Q, K, V: (T, d_k) 矩阵（T = 序列长度）
    mask: (T, T) bool；True 表示"屏蔽"（softmax 前置 -inf）
    返回 (out, attn_weights) 其中 out: (T, d_k), attn_weights: (T, T)
    """
    # TODO 周六：
    # 1. d_k = Q.shape[-1]
    # 2. scores = Q @ K.T / sqrt(d_k)         # (T, T)
    # 3. if mask is not None: scores[mask] = -inf
    # 4. weights = softmax(scores, axis=-1)   # (T, T) 行和为 1
    # 5. out = weights @ V                    # (T, d_k)
    raise NotImplementedError("week-6 saturday task")


def causal_mask(T: int) -> np.ndarray:
    """返回上三角为 True 的 (T, T) bool 矩阵——屏蔽"未来" token。"""
    return np.triu(np.ones((T, T), dtype=bool), k=1)


def main() -> None:
    rng = np.random.default_rng(42)
    T, d_k = 4, 3
    Q = rng.normal(size=(T, d_k))
    K = rng.normal(size=(T, d_k))
    V = rng.normal(size=(T, d_k))

    out, w = attention(Q, K, V)
    assert out.shape == V.shape, f"shape mismatch: {out.shape} vs {V.shape}"
    assert np.allclose(w.sum(axis=-1), 1.0), "attention weights should sum to 1 per row"
    print("output:")
    print(out)
    print()
    print("attention weights (each row sums to 1):")
    print(w)
    print()

    out_c, w_c = attention(Q, K, V, mask=causal_mask(T))
    print("with causal mask, attention weights (upper triangle = 0):")
    print(w_c)


if __name__ == "__main__":
    main()
