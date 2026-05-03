# W18：HuggingFace `datasets` + Tokenizer

## 目标

会准备训练数据；理解 datasets 的 streaming / mapping 设计；自己训一个小 BPE tokenizer 玩玩。

## 本周任务

### 周一-周三：HF NLP Course Ch 5-6

- [Ch 5 datasets](https://huggingface.co/learn/nlp-course/chapter5)：`load_dataset`, `map`, `filter`, `streaming`
- [Ch 6 tokenizers](https://huggingface.co/learn/nlp-course/chapter6)：BPE / WordPiece / Unigram 三种算法

### 周四-周五：自己的数据 → datasets 格式

把你工作 / 兴趣相关的数据转成 [HF Datasets](https://huggingface.co/docs/datasets) 格式：

```python
from datasets import Dataset

ds = Dataset.from_dict({
    "instruction": [...],
    "response": [...],
})
ds.save_to_disk("./my_dataset")
```

数据可以来自：

- 你自己整理的 (问题, 答案) 对
- 从工作日志 / 客服记录里清洗
- 公开数据集二次加工

### 周六（60m）：训自己的 tokenizer

用 `tokenizers` 库训一个 BPE tokenizer：

```bash
uv add tokenizers
```

跑 [HF Tokenizers Quickstart](https://huggingface.co/docs/tokenizers/quicktour)，用你自己的数据训出来，对比中文分词效果。

## 验收标准

- [ ] 有一份至少 200 条的自有数据集（datasets 格式）
- [ ] 跑通过自训的 tokenizer
- [ ] 理解为什么不同模型 token 数差别大（vocab 规模 + 训练语料）
