# W19：LoRA 概念

## 目标

理解 LoRA 为什么能用 1% 参数量达到接近全参微调的效果；跑通 Unsloth 的官方 demo。

## 本周任务

### 周一-周二：LoRA 论文摘要

读 [LoRA 论文](https://arxiv.org/abs/2106.09685) 摘要 + 引言 + 第 4 章。

带走（核心 idea）：

- 大模型的权重更新矩阵 ΔW 是低秩的
- 把 ΔW 分解成 `B @ A`，A 是 (d × r) 的瘦矩阵，B 是 (r × d)，r 通常 8-32
- 训练时只训 A, B；推理时把 `W + B @ A` 合回去
- 参数量从 d² 降到 2dr，省 99%+

### 周三-周五：实战指南

读 [Sebastian Raschka: Practical Tips for Finetuning LLMs Using LoRA](https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms)。

带走：

- r 取多大？通常 8-32 够
- alpha 怎么设？常规 alpha = 2 * r
- 给哪些层加 LoRA？q, k, v, o + 全部 linear 都加效果最好
- 学习率比全参微调高 10x（因为参数少）

### 周六（60m）：跑 Unsloth Colab

打开 [Unsloth Colab Notebooks](https://github.com/unslothai/unsloth#-finetune-for-free) 选一个：

- Llama-3.1 8B Conversational
- Qwen 2.5 7B
- Phi-3 mini

在 Google Colab 用免费 T4 GPU 跑通端到端流程。**这一步不是为了学到什么——是为了体验"能跑"。**

## 验收标准

- [ ] 能用一句话解释 LoRA 在做什么
- [ ] 知道 `r`, `alpha`, `target_modules` 这三个超参影响什么
- [ ] Colab 上跑通官方 demo

## 常见坑

- **本地 mps 跑不动 LoRA 训练**：上 Colab，别折腾
- **Unsloth 在 Mac 不支持**：它只支持 NVIDIA GPU。Mac 想本地训用 [MLX-LM](https://github.com/ml-explore/mlx-examples/tree/main/llms)
