# 阶段三：进阶应用（W11-16，约 15 小时）

## 目标

把"玩具 RAG"升级到生产级，掌握 Agent 模式，最终部署一个综合项目（**Milestone 3**）。

## 周清单

- [W11-hybrid-rag](W11-hybrid-rag/) — Hybrid Search (BM25 + Vector) + Reranking
- [W12-evaluation](W12-evaluation/) — RAGAs + LLM-as-Judge + 评测集
- [W13-agent-react](W13-agent-react/) — ReAct 模式 + 工具调用
- [W14-agent-langgraph](W14-agent-langgraph/) — LangGraph + 多 agent 协作
- [W15-engineering](W15-engineering/) — 流式 / 重试 / 可观测性
- [W16-final-project](W16-final-project/) — 综合项目部署上线（**Milestone 3**）

## 阶段产出

- 一个生产级 RAG（带 Hybrid Search、reranker、自动评测）
- 一个能调用多工具的 Agent
- 一个部署上线的 LLM 应用

## 阶段关键决策

- **不要从零造框架**：本阶段会引入 LangChain/LangGraph，但只用其中你需要的部分
- **测试驱动**：W12 之后每次改代码都跑评测集，避免"调好一个题坏掉另一个题"
- **真上线**：部署到 fly.io / Vercel / 自己的小 VPS 都行，体会"让别人能用"的工程量
