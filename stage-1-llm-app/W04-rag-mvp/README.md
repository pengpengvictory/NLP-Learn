# W4：第一个完整 RAG（Milestone 1）

## 目标

把 W3 的玩具 RAG 升级到 MVP——能处理一个领域的几十份文档，给出带引用的答案，自己有评测集。

## 每日打卡

### 周一（20m）— LlamaIndex Quickstart

跑一遍 [LlamaIndex Starter Tutorial](https://docs.llamaindex.ai/en/stable/getting_started/starter_example/)。

```bash
uv add llama-index
```

> 这一步是体验"框架的便利"，不是迁过去用。后面继续用 W3 的裸 SDK 思路扩展。

### 周二（20m）— Chunking 策略对比

阅读 [LangChain Text Splitters](https://python.langchain.com/docs/concepts/text_splitters/) 概览。

在 [`rag.py`](rag.py) 的 `chunk_text` 中实现两种额外策略：

- 按段落（按 `\n\n` 分）
- 按 sentence（用 `re.split(r'[。！？.!?]', text)`）

跑同一份 PDF，看检索到的 chunk 质量差异。

### 周三（20m）— Citations

修改 `ask()` 让模型在答案里引用 chunk 编号，最后追加一个 "Sources:" 列表显示来源文件 + 页码。

提示：在 metadata 里存 `{"source": ..., "page": ..., "chunk": ...}`，prompt 里把 chunk 用 `[1] ...` `[2] ...` 编号。

### 周四（20m）— 评测集

在 [`eval_set.json`](eval_set.json) 里写 5-10 个真实问题（针对你导入的文档）：

```json
[
  {"question": "X 是什么？", "expected_keywords": ["A", "B"], "must_cite": "doc.pdf"},
  ...
]
```

写一个 `eval.py` 脚本：循环跑每条问题，打印答案 + 是否包含期望关键词。

### 周五（20m）— 调参

根据周四的评测结果调：

- chunk size（256 / 512 / 1000 ?）
- top-k（3 / 5 / 10 ?）
- system prompt（更严格 vs 更宽松）

记录每组配置的"通过率"。

### 周六（60m）— **Milestone 1**：领域知识助手

- 选一个你工作/兴趣相关的领域，导入 30+ 份文档（PDF / Markdown / Web 都行）
- 跑通 ingest → ask
- 在 `~/notes/nlp-journal.md` 写 200 字总结：学到了什么、哪些场景效果好/差
- 把 Milestone 1 的 checkbox 在根 README 和 journal 里勾上

## 验收标准

- [ ] 答案带 citation，能追溯到原文
- [ ] 有 5+ 题的迷你评测集，能一键跑
- [ ] 知道 chunk size / top-k 对效果的影响方向
- [ ] **Milestone 1**：领域助手跑通

## 常见坑

- **PDF 提取烂**：扫描版 PDF 需要 OCR；尝试 [`pdfplumber`](https://github.com/jsvine/pdfplumber) 或 [`unstructured`](https://github.com/Unstructured-IO/unstructured)
- **答非所问**：检查 prompt 是不是没强调"只用上下文回答"
- **embedding 太贵**：本地用 [`sentence-transformers`](https://www.sbert.net/) 替代 OpenAI（W17 之后会更系统学）
