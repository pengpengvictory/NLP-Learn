"""W7 周二-周三：在 bigram 基础上加 attention。

跟 Karpathy 视频 25:00 - 75:00 边看边补。
"""

from __future__ import annotations

# 视频参考：
# - 25:00-50:00: 引入 self-attention（Head 类）
# - 50:00-75:00: multi-head attention + feedforward

# class Head(nn.Module):
#     """Single head self-attention."""
#
#     def __init__(self, head_size: int, n_embd: int, block_size: int):
#         ...
#         self.key = nn.Linear(n_embd, head_size, bias=False)
#         self.query = nn.Linear(n_embd, head_size, bias=False)
#         self.value = nn.Linear(n_embd, head_size, bias=False)
#         # causal mask 寄存为 buffer
#         self.register_buffer("tril", torch.tril(torch.ones(block_size, block_size)))
#
#     def forward(self, x):
#         # x: (B, T, C)
#         # ...
#         # 返回 (B, T, head_size)
#         pass


# class MultiHeadAttention(nn.Module):
#     """Concatenate multiple heads."""
#     ...


# class FeedForward(nn.Module):
#     """Position-wise FFN."""
#     ...
