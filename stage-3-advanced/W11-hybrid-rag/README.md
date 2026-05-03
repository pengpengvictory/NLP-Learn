# W11：Hybrid Search + Reranking

## 目标

让 RAG 同时用上"语义检索"（向量）和"关键词检索"（BM25），最后用 reranker 排序。

## 每日打卡

### 周一（20m）— BM25 是什么

读一篇 BM25 入门文章。带走：

- BM25 是个改进版 TF-IDF，给"关键词命中"打分
- 向量检索擅长"同义词 / 改写"，但对**专有名词、错别字、数字**容易翻车
- 两路并用，互补

### 周二（20m）— 加 BM25 路

```bash
uv add rank-bm25
```

在 W4 的 `rag.py` 基础上加一路 BM25 检索（先全量扫文档，性能不重要）。

### 周三（20m）— RRF 融合

读 [Reciprocal Rank Fusion](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking) 算法（一行公式：`score = sum(1 / (k + rank))`，k 通常 60）。

实现把向量 top-N 和 BM25 top-N 融合的函数。

### 周四（20m）— Reranker 概念

读 [Cohere: Rerank](https://docs.cohere.com/docs/rerank) 或 [bge-reranker](https://huggingface.co/BAAI/bge-reranker-base) 介绍。

带走：

- Reranker = 一个比 embedding 更精细的相似度模型
- 流程：retriever 先取 top-50（粗排）→ reranker 精排到 top-5
- 慢但准

### 周五（20m）— 接入 Reranker

选一个：

- Cohere API（最快上手，需 key）
- 本地 `bge-reranker-base`（需要 `uv add sentence-transformers torch`）

把 hybrid search 的结果送进 reranker，取 top-5。

### 周六（60m）— 三路对比

用 W4 的评测集对比：

| 配置 | 通过率 |
|------|--------|
| 纯向量 | ? |
| Hybrid (向量 + BM25 + RRF) | ? |
| Hybrid + Reranker | ? |

记到 [`results.md`](results.md)。

## 验收标准

- [ ] 知道什么场景下 BM25 比向量更好（专有名词、缩写、人名）
- [ ] 知道 reranker 在哪一步介入
- [ ] 三种方案的对比有量化数字

## 常见坑

- **BM25 中文分词**：`rank-bm25` 默认按空白分词，对中文要先用 jieba 切
- **Reranker 慢**：每次 query 要给 reranker 喂 N 个 (query, doc) 对，N 不要太大（50 是上限）
