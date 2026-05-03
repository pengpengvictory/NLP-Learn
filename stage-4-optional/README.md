# 阶段四（可选）：模型微调与开源生态（W17-24，约 15 小时）

## 是否要做这个阶段？

**先反问自己**：完成 Milestone 3 后，你的工作 / 兴趣里有没有一个清晰的"调用 API 不能解决"的问题？

- 有：继续阶段四
- 没有：跳过，把时间花在更深入做应用、或学其他领域

## 目标

- 会用 HuggingFace 生态加载/使用开源模型
- 用 LoRA 微调一个小模型解决具体业务问题
- 能在本地（Ollama / llama.cpp / MLX）跑量化模型
- 读完 2 篇核心论文

## 周清单

- [W17-hf-transformers](W17-hf-transformers/) — `transformers` 入门
- [W18-hf-datasets](W18-hf-datasets/) — `datasets` + 自训 tokenizer
- [W19-lora-concept](W19-lora-concept/) — LoRA 原理 + Unsloth 跑 demo
- [W20-lora-finetune](W20-lora-finetune/) — 用自己的数据微调一次
- [W21-local-deploy](W21-local-deploy/) — Ollama / GGUF / 量化
- [W22-paper-attention](W22-paper-attention/) — 读《Attention Is All You Need》
- [W23-paper-instructgpt](W23-paper-instructgpt/) — 读《InstructGPT》
- [W24-free-explore](W24-free-explore/) — 自由探索

## 阶段产出

- 一个用你自己数据微调过的小模型（在 Ollama 上跑得起来）
- 2 篇论文笔记
- 一个自由项目

## 阶段关键决策

- **GPU 用 Colab 免费 T4 就够**：不要为了学这个买显卡
- **微调不是万能药**：很多场景 prompt + RAG 比微调更划算，本阶段是为了"会用，知道何时用"
- **节奏更弹性**：本阶段每周不再细到每天，按主题走
