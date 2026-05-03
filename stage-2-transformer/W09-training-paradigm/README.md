# W9：训练范式（Pre-training / SFT / RLHF / DPO）

## 目标

理解今天的"对话模型"是怎么从一个"接龙模型"变成的——pre-train → SFT → RLHF/DPO 三阶段。

## 每日打卡

### 周一（20m）— RLHF 文章上半

读 [HF: Illustrating RLHF](https://huggingface.co/blog/rlhf) 的 pre-training + SFT 部分。

带走：

- pre-train：互联网级文本上做 next-token prediction
- SFT：用人工标注的 (instruction, response) 对继续训
- 区别：base model 像"自动接龙"，SFT 后像"听话的助手"

### 周二（20m）— RLHF 文章下半

读完剩余部分（reward model + PPO）。

带走：

- reward model：让人类比较 A/B 两个回答哪个好，训一个评分网络
- PPO：用 reward model 当 reward 强化学习地优化 LM

### 周三（20m）— DPO 替代

读 [Sebastian Raschka: LLM Training: RLHF and Its Alternatives](https://magazine.sebastianraschka.com/p/llm-training-rlhf-and-its-alternatives) 的 DPO 部分。

带走：

- DPO 不需要训单独的 reward model，直接从偏好对学
- 实现简单、效果接近 PPO，是近年主流

### 周四（20m）— Base vs Instruct 对比

找两个版本同模型（如 [`Llama-3.1-8B`](https://huggingface.co/meta-llama/Llama-3.1-8B) vs [`Llama-3.1-8B-Instruct`](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)），用同一个 prompt 调（OpenRouter / Together / 本地 Ollama 都行）：

> "What is photosynthesis?"

观察 base 是"接龙"（可能继续生成虚构的章节标题），instruct 是"回答"。

### 周五（20m）— InstructGPT 论文摘要

读 [InstructGPT 论文](https://arxiv.org/abs/2203.02155) 摘要 + 引言（约 5 页）。

> 这是 ChatGPT 之前 OpenAI 公开的最完整训练 pipeline 论文。理解它就理解了 90% 的现代对话模型。

### 周六（60m）— 流程图

用 mermaid 或手画一张图，画出从 raw text 到 ChatGPT 的完整训练管道。要素：

```
[Web Crawl] → [Pre-training] → Base Model
                                   ↓
                  [(prompt, response) pairs] → SFT → SFT Model
                                                       ↓
                  [(prompt, A, B, preference)] → Reward Model
                                                       ↓
                                                       + SFT Model
                                                       ↓ PPO/DPO
                                                  Aligned Model
```

把图存到 `~/notes/llm-training-pipeline.md`。

## 验收标准

- [ ] 能解释为什么单纯 pre-train 不够，需要 SFT
- [ ] 能解释为什么 SFT 不够，需要 RLHF/DPO（对齐人类偏好）
- [ ] 看到论文标题里有 "DPO" / "RLHF" / "alignment" 不会困惑

## 常见坑

- **不要陷入 PPO 数学**：你不需要会写 PPO 代码，理解"用 RL 优化 LM"的 idea 就够
- **DPO 不是 RLHF**：技术上 DPO 不需要 RL，但目标一样（对齐偏好）
