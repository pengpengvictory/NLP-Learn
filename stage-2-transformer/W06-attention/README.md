# W6：Attention 机制

## 目标

理解 Q / K / V 是什么、为什么要 softmax、为什么要除以 √d；能用 numpy 实现一个最简版 self-attention。

## 每日打卡

### 周一（20m）— 3Blue1Brown 视频前半

看 [3Blue1Brown - Attention](https://www.youtube.com/watch?v=eMlx5fFNoYc) 前 10 分钟。

带走：

- attention 在解决"长序列里关键信息被稀释"的问题
- query / key / value 的"图书馆"类比

### 周二（20m）— 3Blue1Brown 视频后半

看完剩余部分。

带走：

- 多头注意力（multi-head）的图像直觉
- 因果掩码（causal mask）让模型只看过去不看未来

### 周三（20m）— Illustrated Transformer 上半

读 [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) 到 "Self-Attention in Detail" 章节。

### 周四（20m）— Illustrated Transformer 下半

读完剩余部分（multi-head、positional encoding、整个 encoder-decoder 架构）。

### 周五（20m）— 手算 QKV

在纸上手算一次：

- 序列长度 4，embedding 维度 3
- 写出 Q, K, V 三个 4×3 矩阵
- 算 QK^T → 4×4 attention scores
- softmax(scores / √3) → attention weights
- weights @ V → 4×3 输出

### 周六（60m）— numpy 实现

完成 [`attention.py`](attention.py)：

```python
def attention(Q, K, V, mask=None):
    """Q: (T, d), K: (T, d), V: (T, d) → out: (T, d)"""
```

写完跑一组随机输入，验证：

- 输出 shape 与 V 相同
- attention 权重每行和为 1
- 加 causal mask 后下三角才有非零值

## 验收标准

- [ ] 不看资料能写出 attention 公式 `softmax(QK^T/√d_k) V`
- [ ] 能解释"为什么除以 √d"（防止 softmax 饱和）
- [ ] 能解释"为什么 multi-head 比 single-head 强"（不同 head 学不同关系）

## 常见坑

- **scale 的位置**：是除以 √d_k 不是 √d_model，d_k 是单 head 的 head_dim
- **mask 的填充**：用 `-inf`（softmax 后变 0），不是 0（softmax 后是 1/N）
