# 阶段二：NLP / Transformer 原理（W5-10，约 15 小时）

## 目标

能看懂主流技术博客和论文摘要，能向别人解释 GPT 从 token 到 token 的全流程。**不是去发论文，而是去掉魔法感**。

## 周清单

- [W05-tokenization](W05-tokenization/) — Tokenization + 词向量演进
- [W06-attention](W06-attention/) — Attention 机制
- [W07-transformer-pt1](W07-transformer-pt1/) — Karpathy 视频上半（self/multi-head attention）
- [W08-transformer-pt2](W08-transformer-pt2/) — Karpathy 视频下半（FFN/LayerNorm/scale）
- [W09-training-paradigm](W09-training-paradigm/) — Pre-training / SFT / RLHF / DPO
- [W10-modern-llm](W10-modern-llm/) — KV cache / RoPE / MoE / 量化（**Milestone 2**）

## 阶段产出

- 一个跑得通的 mini-GPT（Karpathy 风格，~10M 参数，能在 Mac mps 上训练）
- 一篇 500 字 "GPT 全流程" 笔记
- 能在 30 秒内向别人解释 attention 公式 `softmax(QK^T/√d)V`

## 阶段关键决策

- **Karpathy 视频是核心**：[Let's build GPT from scratch](https://www.youtube.com/watch?v=kCc8FmEb1nY) 必看，跟着写代码——本阶段一半时间花在这上面
- **不要陷入数学细节**：能看懂矩阵乘法的形状变化就够了，不需要从头推导反向传播
- **要写代码不只看视频**：每天 20 min 中至少 10 min 在编辑器里
