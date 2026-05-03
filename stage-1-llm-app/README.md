# 阶段一：LLM 应用快速上手（W1-4，约 10 小时）

## 目标

用 Python 调通主流 LLM API，做出第一个 RAG demo。Python 在此过程中"用会"，不专门刷语法。

## 周清单

- [W01-env-python](W01-env-python/) — 环境 + Python 速过
- [W02-llm-api](W02-llm-api/) — LLM API + Prompt 工程
- [W03-embedding](W03-embedding/) — Embedding + 向量数据库
- [W04-rag-mvp](W04-rag-mvp/) — 第一个完整 RAG（**Milestone 1**）

## 阶段产出

完成本阶段后你应该有：

- 一个能用的命令行 chatbot（W2）
- 能针对 PDF 提问的最简 RAG（W3）
- 一个领域文档知识助手（W4，Milestone 1）

## 阶段关键决策

- **Python 不专门学**：在做项目过程中遇到不懂的语法/库再查
- **用裸 SDK，不上框架**：W4 之前不要碰 LangChain/LlamaIndex，先理解原始 API
- **API 选一个开始**：OpenAI 和 Anthropic 选一个就行，不要纠结
