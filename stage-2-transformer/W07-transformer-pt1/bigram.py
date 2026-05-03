"""W7 周一：跟 Karpathy 写 bigram baseline。

跑：uv run python bigram.py
（先下载 input.txt 到本目录：
    curl -O https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
）
"""

from __future__ import annotations

# 这里只放骨架——跟视频边看边补，不要直接抄 Karpathy 的 final 代码
# Step 1: 读 input.txt，构建 char-level vocab
# Step 2: train/val split
# Step 3: get_batch 函数（从随机位置取 block_size 长度的序列）
# Step 4: BigramLanguageModel(nn.Module) - 只有一个 Embedding 表
# Step 5: forward 返回 logits (B, T, vocab_size)
# Step 6: 训练 loop

# 视频参考时间戳：0:00 - 25:00
