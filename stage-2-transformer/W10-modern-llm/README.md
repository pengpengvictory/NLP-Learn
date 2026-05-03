# W10：现代 LLM 关键概念（Milestone 2）

## 目标

把"教科书 Transformer"和"今天能用的 LLM"之间的 gap 补上——KV cache、长 context、MoE、量化、推理框架。

## 每日打卡

### 周一（20m）— KV Cache

读 [Joao Lages: KV Caching Explained](https://medium.com/@joaolages/kv-caching-explained-276520203249) 或同类文章。

带走：

- 推理时每生成新 token，前面所有 token 的 K, V 不变
- 缓存它们 → 推理速度从 O(n²) 降到 O(n)
- 这就是为什么 vLLM、TGI 等推理引擎重要

### 周二（20m）— 长 Context（RoPE / ALiBi）

搜 "RoPE positional encoding" 的科普文章读一篇。

带走：

- 经典 Transformer 的 sinusoidal PE 训完就固定了 context 长度
- RoPE（Rotary）让模型在更长 context 上 generalize 更好
- 现代 LLM（Llama / Qwen / GPT-4）都用 RoPE 的变种

### 周三（20m）— MoE

读 [HF: Mixture of Experts Explained](https://huggingface.co/blog/moe)。

带走：

- 每个 FFN 替换成 N 个 expert，每个 token 只走 top-k 个 expert
- 总参数变大（容量上去），但推理 FLOPs 没怎么变
- DeepSeek-V3 / Mixtral / GPT-4（传闻）都是 MoE

### 周四（20m）— 量化

读 [HF: Quantization 概览](https://huggingface.co/docs/transformers/quantization/overview)。

带走：

- FP16 → INT8 → INT4 让模型体积/显存大幅下降，性能损失可控
- 推理时主流是 INT4（GGUF Q4_K_M、AWQ、GPTQ）
- 训练时仍用 BF16/FP16

### 周五（20m）— 推理框架对比

简单读一下 vLLM、TGI、llama.cpp、Ollama、MLX 各解决什么问题。一句话总结：

| 框架 | 场景 |
|------|------|
| vLLM | 服务端高并发（连续 batching、PagedAttention） |
| TGI | HuggingFace 官方服务端 |
| llama.cpp | C++ 实现，适合本地 CPU/GGUF |
| Ollama | llama.cpp 的友好封装，本地玩 |
| MLX | Apple Silicon 原生 |

### 周六（60m）— **Milestone 2**：写"GPT 全流程"博客

把 W8 周六 的笔记扩展成一篇完整文章，覆盖：

1. Tokenization（W5）
2. Embedding（token + position）
3. Self-attention 公式（W6）
4. Multi-head + Block 结构（W7-8）
5. 训练三阶段：pre-train → SFT → RLHF/DPO（W9）
6. 推理优化：KV cache + 量化（W10）

写完发到博客 / GitHub gist / 朋友圈也行，**关键是写出来**。

把 Milestone 2 在根 README 和 journal 里勾上。

## 验收标准

- [ ] **Milestone 2**：能完整解释 GPT 从 token 到 token 的全流程
- [ ] 看到技术博客提到 "MoE"、"KV cache"、"RoPE"、"INT4 量化" 不会陌生
- [ ] 知道选哪个推理框架来跑本地模型

## 阶段二总结

- 你现在能看懂 Hacker News / Twitter / 公众号上 90% 的 LLM 技术讨论
- 你不会再觉得 LLM 是魔法
- 但你**还不会调模型**——那是阶段四（可选）的事
