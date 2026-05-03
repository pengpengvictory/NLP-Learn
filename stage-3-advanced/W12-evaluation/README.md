# W12：评估（RAGAs + LLM-as-Judge + 评测集）

## 目标

不再"手动测几个题感觉还行"，而是有自动化的评测系统，能在改代码后秒级回归测试。

## 每日打卡

### 周一（20m）— RAGAs 概览

读 [RAGAs 文档 Quickstart](https://docs.ragas.io/)。

核心指标：

- **faithfulness**：答案是否忠实于 context（不编造）
- **answer_relevancy**：答案是否回答了问题
- **context_precision** / **context_recall**：检索质量

### 周二（20m）— 装 ragas 跑一次

```bash
uv add ragas datasets
```

把 W11 的 RAG 输出转成 ragas 要求的格式（question, answer, contexts, ground_truth），跑一次评估。

### 周三（20m）— LLM-as-Judge 自写

写一个 judge prompt，让 LLM 评分另一个 LLM 的答案。模板：

```
你是一个严格的评分员。
问题：{question}
参考答案：{ground_truth}
待评答案：{answer}

按以下标准打分（0-5）：
- 准确性：是否事实正确
- 完整性：是否覆盖参考答案的关键点
- 简洁性：是否啰嗦

只返回 JSON：{"accuracy": x, "completeness": x, "concision": x, "comment": "..."}
```

### 周四（20m）— 扩充评测集到 30+

把 W4 的 `eval_set.json` 扩到 30+ 条，覆盖：

- 直答题（问明确事实）
- 推理题（需要综合多个 chunk）
- 边界题（文档里**没有**答案的——应该回答"不知道"）
- 对抗题（容易诱导模型编造的问题）

### 周五（20m）— pytest 化

用 [pytest](https://docs.pytest.org/) 改造 [`test_rag.py`](test_rag.py)：

```bash
uv add --dev pytest
uv run pytest test_rag.py -v
```

每次改代码 → 一键回归。

### 周六（60m）— 对比与选优化点

跑评测，根据结果列出 **top 3 待优化点**（如"边界题 80% 都瞎编"），挑一个解决。

## 验收标准

- [ ] 评测集 30+ 条，覆盖 4 类题型
- [ ] `uv run pytest` 一键跑回归
- [ ] 知道你的 RAG 在哪类题上弱

## 常见坑

- **LLM judge 不稳定**：同样的回答打不同分，缓解方式：用更强的模型当 judge、跑多次取平均
- **ground_truth 标注成本高**：先标 10-20 条精品的，比 100 条粗糙的更有用
