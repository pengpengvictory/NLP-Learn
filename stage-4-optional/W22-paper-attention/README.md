# W22：读《Attention Is All You Need》

## 目标

读完原论文——以 W6-W8 的实战经验回头看，会有"原来这就是当年那篇"的清晰感。

## 论文

[Attention Is All You Need (Vaswani et al., 2017)](https://arxiv.org/abs/1706.03762)

## 本周任务（每天 1-2 节，共 5 节）

### 周一：第 1-2 节（Introduction + Background）

带走：

- 之前 RNN / LSTM 的瓶颈：序列必须串行处理，难并行
- Transformer 的卖点：完全靠 attention，可以全并行

### 周二：第 3.1 节（Encoder-Decoder Stacks）

理解：

- 论文是 encoder-decoder 架构（机器翻译）
- 今天的 GPT 是 decoder-only，BERT 是 encoder-only

### 周三：第 3.2 节（Attention）

最核心一节。逐字读：

- Scaled Dot-Product Attention
- Multi-Head Attention
- 三个地方用 attention：encoder self / decoder self (masked) / decoder cross

### 周四：第 3.3 + 3.4 节（FFN + Embeddings + PE）

- FFN：每个位置独立的两层 MLP
- Positional Encoding：sinusoidal 公式（今天主流改用 RoPE）

### 周五：第 4-5 节（Why + Training）

- 为什么 self-attention 比 RNN/CNN 好（计算复杂度对比表）
- 训练设置（lr warmup、label smoothing 这些细节）

### 周六（60m）：写读后笔记

发到 `~/notes/papers/attention-is-all-you-need.md`，500 字，回答：

- 这篇论文最关键的洞察是什么？
- 哪些设计今天还在沿用？哪些已经被替代？
- 你看了之后理解了之前没理解的什么？

## 验收标准

- [ ] 读完整篇（包括公式）
- [ ] 写出 500+ 字读后笔记
- [ ] 能在朋友面前花 10 分钟讲清这篇做了什么

## 常见坑

- **跳过公式**：你 W6-W8 已经手写过 attention，回头看公式应该有"啊原来"的感觉。**别跳**
- **想读懂全部细节**：训练超参、scheduler 这些不重要，关注核心架构
