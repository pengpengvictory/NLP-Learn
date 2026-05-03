# W17：HuggingFace `transformers` 入门

## 目标

会用 HF 加载、推理任意开源模型；理解 pipeline / Auto-classes / config 三层抽象。

## 本周任务（每天 20m，自由分配）

### 周一-周二：HF NLP Course Ch 1-2

读 [HuggingFace NLP Course](https://huggingface.co/learn/nlp-course) 第 1-2 章。

### 周三-周五：Ch 3 跑 pipeline

跟 Ch 3 跑一遍：

```bash
uv add transformers torch
```

```python
from transformers import pipeline

clf = pipeline("sentiment-analysis")
print(clf("I love this!"))
```

进阶：手动用 `AutoTokenizer` + `AutoModelForXxx` 重写一遍 pipeline。

### 周六（60m）：本地小模型推理

用 `transformers` 加载 `Qwen/Qwen2.5-0.5B-Instruct`（500M 参数，Mac mps 也能跑）：

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct", device_map="mps")
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
# ... 写一个简单 chat 函数
```

对比与 GPT-4 / Claude 的差距——小模型听话度、知识量都差很多，但**够你练手**。

## 验收标准

- [ ] 不查文档能加载任意 HF 模型做推理
- [ ] 知道 pipeline / Auto-classes 何时用哪个
- [ ] 知道为什么选 0.5B 模型先练手
