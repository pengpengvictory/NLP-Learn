# W21：本地部署与量化

## 目标

会用 Ollama / llama.cpp 在本地跑量化模型；把 W20 微调的模型用上。

## 本周任务

### 周一-周三：装 Ollama 并玩开源模型

```bash
brew install ollama
ollama serve  # 后台跑

# 拉几个模型试
ollama pull qwen2.5:3b
ollama pull llama3.2:3b
ollama pull phi3:mini

ollama run qwen2.5:3b "用一句话介绍 LoRA"
```

理解 [Ollama Library](https://ollama.com/library) 上的命名规则：`{model}:{size}-{quantization}`。

### 周四-周五：GGUF 与量化等级

读关于 GGUF 量化的简介。带走：

| 量化 | 体积 | 质量 | 推荐 |
|------|------|------|------|
| F16 / BF16 | 100% | 满血 | 训练用 |
| Q8_0 | ~50% | 几乎无损 | 高质量推理 |
| Q5_K_M | ~35% | 微损 | 平衡 |
| Q4_K_M | ~25% | 微损 | **本地推荐**默认 |
| Q3_K_M | ~20% | 明显损失 | 极限场景 |
| Q2_K | ~12% | 大损 | 不建议 |

### 周六（60m）：加载 W20 微调模型

把 W20 导出的 `.gguf` 文件用 Ollama 加载：

```bash
# 写一个 Modelfile
cat > Modelfile <<EOF
FROM ./your-finetuned-model.gguf
TEMPLATE """{{ .System }}
User: {{ .Prompt }}
Assistant:"""
EOF

ollama create my-tuned -f Modelfile
ollama run my-tuned "测试问题"
```

测试微调效果是否在量化后还保留。

## 验收标准

- [ ] Ollama 能跑至少 3 个不同的开源模型
- [ ] 知道 Q4_K_M / Q8 / F16 的取舍
- [ ] W20 的微调模型在 Ollama 上跑起来
