# W8：Transformer 架构（Karpathy 视频下半）

## 目标

写完整个 mini-GPT 模型——包括 Block / residual / LayerNorm / dropout / scale up。

延续 [W07-transformer-pt1/gpt.py](../W07-transformer-pt1/gpt.py) 的代码。

## 每日打卡

### 周一（20m）— Karpathy 75:00 - 100:00

feed-forward + residual connection。理解为什么要"加自己"（让深层网络好训练）。

补完 `Block` 类：
```python
class Block(nn.Module):
    def __init__(self, n_embd, n_head):
        self.sa = MultiHeadAttention(...)
        self.ffwd = FeedForward(...)
        self.ln1 = nn.LayerNorm(n_embd)
        self.ln2 = nn.LayerNorm(n_embd)

    def forward(self, x):
        x = x + self.sa(self.ln1(x))   # pre-norm + residual
        x = x + self.ffwd(self.ln2(x))
        return x
```

### 周二（20m）— Karpathy 100:00 - 125:00

LayerNorm + Dropout + 完整 GPT 类。

### 周三（20m）— Karpathy 125:00 - end

scale up（变大 + 更深）+ 视频收尾。完成完整训练脚本。

### 周四（20m）— 凭记忆重写

新建 `gpt_review.py`，**不看原代码**凭记忆把 GPT 类写一遍。卡住就回去对照，错的地方做笔记。

### 周五（20m）— 生成实验

用训练好的模型跑 `model.generate(idx, max_new_tokens=500)`：

- temperature = 0.5 / 1.0 / 1.5 各试一次
- top_k = None / 5 / 50 各试一次

观察输出风格差异。

### 周六（60m）— 写笔记 "GPT 全流程"

在 `~/notes/` 新建一篇 `gpt-flow.md`，500 字描述：

> 给一段 prompt（如 "The quick brown"），GPT 是怎么生成下一个 token 的？

要覆盖：

1. tokenize → token id 序列
2. token embedding + position embedding
3. 进入 N 个 Transformer block
4. 每个 block 内：LayerNorm → multi-head attention → residual → LayerNorm → FFN → residual
5. 最后 LayerNorm + linear projection → logits
6. softmax → 采样下一个 token
7. 把新 token 拼回输入，重复

## 验收标准

- [ ] 不看视频不看 GPT 代码，能从头写出 Block 类
- [ ] 能解释 pre-norm vs post-norm 的差别
- [ ] 训练出的模型生成出像样（虽然不通顺）的英文片段

## 常见坑

- **训练发散（loss 变 nan）**：先试更小的 `lr` 和更小的 `n_embd`
- **过拟合**：训练 loss 远小于 val loss，加 dropout 或减小模型
- **生成重复**：调高 temperature 或加 `top_k` 采样
