# W5：Tokenization + 词向量演进

## 目标

理解为什么 LLM 看到的不是字符也不是单词，而是 "token"；理解 word2vec 这种预训练 embedding 的直觉。

## 每日打卡

### 周一（20m）— Tiktokenizer 在线玩

打开 [tiktokenizer.vercel.app](https://tiktokenizer.vercel.app/)，输入：

- 一段中文 + 英文混合
- 一段 Python 代码
- 一些 emoji

观察：

- 中文每字常常是 1-3 token（看模型）
- 英文常见词是 1 token，长词被拆
- 空格、换行也是 token

### 周二（20m）— BPE 算法

读 [HF Tokenizers Course Ch 6.5: BPE](https://huggingface.co/learn/nlp-course/chapter6/5)。

核心 idea：

1. 从字符级别开始
2. 找出现频率最高的字符对，合并成新 token
3. 重复直到 vocab 达到目标大小

### 周三（20m）— tiktoken 实战

```bash
uv add tiktoken
```

跑 [`tokenize_play.py`](tokenize_play.py)：把一段文字编码 → 解码 → 打印每个 token id 和对应字符串。

### 周四（20m）— Word2vec 上半

读 [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) 到 "Skip-gram" 章节。

带走：

- 不同于 BPE（无监督切词），word2vec 是给**每个词**学一个向量
- 训练目标：让"语境相似"的词向量也相似

### 周五（20m）— Word2vec 下半

读完 Illustrated Word2vec 剩余部分。理解 negative sampling 是干啥的（不用细抠）。

### 周六（60m）— Embedding 算术验证

跑 [`embed_arithmetic.py`](embed_arithmetic.py)：

1. 用 OpenAI embedding 把 ["king", "queen", "man", "woman", "boy", "girl"] 转向量
2. 计算 `king - man + woman`
3. 在所有词里找余弦最近的——理论上应该是 queen

如果结果不对（OpenAI embedding 不一定有这个性质），改用更经典的 word2vec / GloVe（用 [`gensim`](https://radimrehurek.com/gensim/) 加载预训练模型）观察。

## 验收标准

- [ ] 能解释 "为什么 'unhappiness' 是多个 token 而不是一个"
- [ ] 知道 BPE 与 word-level / char-level tokenization 的取舍
- [ ] 理解 "embedding 算术" 这种现象的直觉

## 常见坑

- **不同模型 vocab 不同**：cl100k_base (GPT-4)、o200k_base (GPT-4o)、gemma 用 SentencePiece...，token 数对比要同模型
- **中文 token 效率**：很多模型对中文不友好，1 个汉字 ≈ 2 个 token，用 Qwen / GLM 系会好得多
