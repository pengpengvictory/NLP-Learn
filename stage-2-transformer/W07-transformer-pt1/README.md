# W7：Transformer 架构（Karpathy 视频上半）

## 目标

跟 Karpathy 从零写一个 GPT，写到 multi-head attention。

## 主线资源

[Andrej Karpathy - Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY)

视频约 2 小时，本周分 3 天看完上半部分（约 75 分钟），第 4-5 天复习巩固。

## 准备

```bash
uv add torch
```

> macOS 用户：默认会装 mps 加速版。如果训练慢就改 `device = "cpu"`。
> 确认：`uv run python -c "import torch; print(torch.backends.mps.is_available())"`

## 每日打卡

### 周一（20m）— Karpathy 0:00 - 25:00

数据准备 + bigram baseline。跟着写 [`bigram.py`](bigram.py)。

跑通 `python bigram.py`，看到 loss 下降即可。

### 周二（20m）— Karpathy 25:00 - 50:00

self-attention 引入。在 [`gpt.py`](gpt.py) 里实现 `Head` 类。

### 周三（20m）— Karpathy 50:00 - 75:00

multi-head attention + feedforward 雏形。补 `MultiHeadAttention` + `FeedForward` 类。

### 周四（20m）— 复习

回到昨天的代码，给每行加 shape 注释（标 batch / seq / embed 维度）。不懂的行打 `# ?` 标记，再看一遍视频对应片段。

### 周五（20m）— Shape 标注

把 multi-head attention forward 函数里**每个张量的输入输出 shape** 在注释里标全。

格式建议：
```python
# x: (B, T, C)
# k: (B, T, head_size)
# wei: (B, T, T)
# out: (B, T, head_size)
```

### 周六（60m）— 训练 + 调参

跑一次完整训练（用 `tinyshakespeare` 数据集，Karpathy 提供）。

记录：

- 每 500 step 的 train_loss / val_loss
- 改 `n_head` (4 → 8) 看影响
- 改 `n_embd` (32 → 64 → 128) 看影响

最后用训练好的模型 `model.generate(...)` 生成 200 token 的文本。

## 验收标准

- [ ] 看到 `B, T, C` 这种 shape 写法不会困惑
- [ ] 能解释 `Head.forward` 里每一行做什么
- [ ] 训练 loss 从 ~4.5 降到 ~2.5

## 常见坑

- **数据下载**：[tinyshakespeare](https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt)，1MB
- **MPS 偶发数值不稳**：如果 nan，改 `device='cpu'` 或减小 lr
- **CUDA 才有的 op**：跟 Karpathy 视频时如果遇到 `flash_attn` 之类，先用 `F.softmax` 朴素版替代
