# W3：Embedding + 向量数据库

## 目标

理解"语义相似度"是怎么从向量来的；跑通最简版 RAG（PDF → chunks → 向量库 → 检索 → LLM 回答）。

## 每日打卡

### 周一（20m）— Embedding 入门

读 [HuggingFace: Getting Started with Embeddings](https://huggingface.co/blog/getting-started-with-embeddings)。

要带走的概念：

- Embedding = 把文本映射到 n 维向量（n 一般 384 / 768 / 1536 / 3072）
- 语义相近的文本 → 向量相近
- 相近度用 **余弦相似度** 衡量（不是欧氏距离）

### 周二（20m）— 调 embedding API

```bash
uv add openai numpy
```

跑 [`embed_demo.py`](embed_demo.py)：把 5 段文字转成向量，打印 shape 和前 5 个值。

### 周三（20m）— 余弦相似度

完成 [`embed_demo.py`](embed_demo.py) 里的 `cosine` 函数；用它对比：

- "猫" vs "狗"
- "猫" vs "汽车"
- "the cat" vs "一只猫"（跨语言）

观察相似度数值变化。

### 周四（20m）— Chroma 入门

```bash
uv add chromadb
```

跟着 [Chroma Quickstart](https://docs.trychroma.com/getting-started)：

- 创建 collection
- `add` 几条文档
- `query` 一次

理解：你不用自己存向量，Chroma 帮你算 embedding + 存 + 查。

### 周五（20m）— 文本切块入库

写 [`simple_rag.py`](simple_rag.py) 的 `add_document(text)` 函数：

- 用固定大小切块（如 500 字符 + overlap 50）
- 每块转 embedding（让 Chroma 自动处理或用你 W3-周二的代码）
- 入库

提示：先用 fixed-size，下周再看 chunking 策略。

### 周六（60m）— PDF RAG

```bash
uv add pypdf
```

完成 [`simple_rag.py`](simple_rag.py)：

1. 用 pypdf 提取一份 PDF（选你熟悉领域的，10-50 页）
2. 调用 `add_document` 入库
3. 写 `ask(question)`：检索 top-3 → 拼进 prompt → 调 LLM 回答
4. 跑 5 个真实问题测试

## 验收标准

- [ ] 能解释"为什么向量检索能找到语义相关而不只是关键词匹配"
- [ ] 跑通 PDF → 提问 → 答案 的最简流水线
- [ ] 知道 chunk size、top-k、embedding 模型这三个参数都影响什么

## 常见坑

- **chunk 太大**：检索精度下降；**太小**：上下文不足
- **不带 overlap**：边界信息可能被切断
- **用错距离度量**：Chroma 默认用 L2，对 OpenAI embedding 更建议显式用 cosine（创建 collection 时 `metadata={"hnsw:space": "cosine"}`）
