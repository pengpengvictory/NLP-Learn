# W20：第一次真实 LoRA 微调

## 目标

用你自己的数据微调一个小模型，前后效果有可见差异。

## 本周任务

### 周一-周三：准备数据（200-500 条）

格式（[ShareGPT](https://huggingface.co/docs/trl/dataset_formats) 或 [Alpaca](https://github.com/tatsu-lab/stanford_alpaca)）：

```jsonl
{"messages": [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]}
```

数据来源建议：

- 你自己用 GPT-4 / Claude 合成（指定风格 / 格式）
- 用 W18 准备好的自有数据
- 公开数据集（如 [`Open-Hermes-2.5`](https://huggingface.co/datasets/teknium/OpenHermes-2.5)）做风格学习

**重点**：少而精比多而杂好。200 条精挑过的优于 5000 条噪声大的。

### 周四-周五：在 Colab 微调

用 W19 跑通的 Unsloth notebook 模板，把 dataset 换成你的：

- 模型：建议从 Qwen2.5-3B 或 Llama-3.2-3B 开始（Colab T4 16GB 够）
- 训练 1-2 个 epoch
- 关注 train loss 是不是稳定下降

### 周六（60m）：评估 + 导出

- **微调前 vs 微调后**：用 10 条没在训练集里的测试问题，定性对比答案风格 / 准确度
- 导出为 GGUF 格式（Unsloth 支持一键导）
- 下载到本地，下周用 Ollama 加载

## 验收标准

- [ ] 微调跑完，看到 loss 下降
- [ ] 微调后模型在你想要的风格 / 任务上明显更好
- [ ] 拿到 `.gguf` 文件

## 常见坑

- **过拟合**：训太多 epoch，模型只会复读训练集。1-3 epoch 是常态
- **数据格式错**：tokenizer 加错 chat template → 模型学了"特殊 token 出现位置"而不是内容。**一定先 print 几条 tokenize 后的样本检查**
- **试图学新知识**：LoRA 适合学风格 / 格式 / 工具调用，不适合"灌新事实"——那是 RAG 的活
