# NLP 学习计划（每日打卡 · 每周 2～3 小时 · 约 6 个月）

**用途**：本文件专为 **Notion「导入 Markdown」** 准备（无 YAML、标题层级稳定）。  
**代码仓库**：`~/Projects/nlp-learn/`  
**打卡日记**：`~/notes/nlp-journal.md`  
**说明**：导入前可将下方「打卡模板」单独复制到日记页；全文导入适合作为「总览页」，也可按「阶段」拆成子页面。

---

## 总体策略

你的优势是**十几年编程经验**，劣势是 **Python 不熟、ML/DL 没系统学过**。所以不走传统学院派路线，而是采用 **「应用驱动 + 原理穿插 + 每日小步」**：

- **80% 动手，20% 看课/读文章**：你不缺工程能力，缺的是「概念落地到代码」的肌肉记忆
- **Python 不专门学**：在做 LLM 项目过程中自然掌握，遇到不熟的语法/库再查
- **Milestone 驱动**：每阶段结束有可演示产出，避免学完忘完

## 每日打卡节奏

每周 7 天分配：

- **周一至周五**：每天约 20 分钟（输入为主，看视频/读文章/写小段代码）
- **周六**：约 60 分钟（整合本周所学，做小项目）
- **周日**：休息 / 弹性补卡（错过的某天可在此日补；不需要补则休息）

**总计每周约 160 分钟（约 2.7 小时）**，符合每周 2～3 小时的预算。

### 打卡规则

1. 每天完成后在 `~/notes/nlp-journal.md` 写一行：日期 + 学了什么 + 一句感想或疑问  
2. 工作日某天没时间就跳过，周日补；如果周日也没时间，**直接进入下一周**——不要「补课式」赶进度  
3. 连续 3 天没打卡时，重读文末「防坑提醒」再继续，不要愧疚式硬学  

---

## 阶段一：LLM 应用快速上手（第 1～4 周，约 10 小时）

**阶段目标**：用 Python 调通主流 LLM API，做出第一个 RAG demo。Python 在此过程中「用会」。

### 第 1 周：环境 + Python 速过

- **周一（20m）**：安装 [uv](https://github.com/astral-sh/uv)；在 `~/Projects/nlp-learn` 下运行 `uv run python -c "print('hi')"`，并提交到 git  
- **周二（20m）**：[Python Tutorial 第 3～4 章](https://docs.python.org/3/tutorial/)——数据结构（list/dict/set/tuple/推导式），只看与你已知语言不同的部分  
- **周三（20m）**：Python Tutorial 第 5～6 章——模块、包、异常处理；自己写一个抛错 + 捕获异常的示例  
- **周四（20m）**：Python Tutorial 第 9 章——类与继承；写一个 `Animal` → `Dog` 的小例子  
- **周五（20m）**：安装 Jupyter（`uv add jupyter`），在 VS Code 里跑通一个 `.ipynb`  
- **周六（60m）**：练手项目——写脚本扫描本机某目录的 `.md` 文件并输出字数 Top10（用上 list 推导式 + `pathlib`）  
- **周日**：休息 / 补卡  

### 第 2 周：LLM API + Prompt 工程

- **周一（20m）**：申请 OpenAI 或 Anthropic API key；`uv add openai` 或 `anthropic`，跑通「Hello」调用  
- **周二（20m）**：写一段流式输出（streaming）的脚本，理解 chunk 是怎么一段段输出的  
- **周三（20m）**：阅读 [OpenAI Prompting Guide](https://platform.openai.com/docs/guides/prompt-engineering) 前半部分（结构化、few-shot、明确指令）  
- **周四（20m）**：阅读 [Anthropic Prompt Engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) 中 chain-of-thought 与 XML tag 章节  
- **周五（20m）**：写一段多轮对话脚本，维护 `messages` 列表  
- **周六（60m）**：实现命令行 chatbot：多轮 + 流式 + `/reset` 命令  
- **周日**：休息 / 补卡  

### 第 3 周：Embedding + 向量数据库

- **周一（20m）**：阅读 embedding 入门（例如 [Hugging Face: What are embeddings](https://huggingface.co/blog/getting-started-with-embeddings)）  
- **周二（20m）**：调用 `openai.embeddings.create`，把 5 段文字转成向量并打印维度  
- **周三（20m）**：手写余弦相似度，对比「猫/狗」与「猫/汽车」两组 embedding 的相似度差距  
- **周四（20m）**：安装 Chroma（`uv add chromadb`），跑通官方 Quickstart  
- **周五（20m）**：把第 2 周的 chatbot 思路拆开，写 `add_document(text)`，把文本切块存入 Chroma  
- **周六（60m）**：选一份熟悉的 PDF（用 [pypdf](https://pypi.org/project/pypdf/) 提取），切块入库；写 `ask(question)`：检索 top-3 chunk + 拼进 prompt  
- **周日**：休息 / 补卡  

### 第 4 周：第一个完整 RAG（Milestone 1）

- **周一（20m）**：浏览 [LlamaIndex Starter Tutorial](https://docs.llamaindex.ai/en/stable/getting_started/starter_example/)，跟跑一遍  
- **周二（20m）**：研究 chunking：固定大小 vs 按段落 vs 按 token；选一种实现  
- **周三（20m）**：在 RAG 答案里加 citations（标明 source 文件 + chunk 编号）  
- **周四（20m）**：手动测 5～10 个问题，记录好坏（作为 mini 评测集）  
- **周五（20m）**：根据周四结果调整 chunk size 或 top-k  
- **周六（60m）**：**Milestone 1**——把一个领域（工作/兴趣）的几十份文档做成可问答助手；在 `~/notes/nlp-journal.md` 写约 200 字总结  
- **周日**：休息 / 补卡  

---

## 阶段二：NLP / Transformer 原理（第 5～10 周，约 15 小时）

**阶段目标**：能看懂主流技术博客与论文摘要，理解 Transformer 为何这样设计。

### 第 5 周：Tokenization + 词向量演进

- **周一（20m）**：在 [Tiktokenizer](https://tiktokenizer.vercel.app/) 玩中英文混合文本，观察 token 切分  
- **周二（20m）**：阅读 BPE 说明（[HF Tokenizers Course 6.5](https://huggingface.co/learn/nlp-course/chapter6/5)）  
- **周三（20m）**：用 `tiktoken` 编码、解码一段文字，打印每个 token id 对应片段  
- **周四（20m）**：阅读 [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) 前半  
- **周五（20m）**：读完 Illustrated Word2vec 后半，理解 skip-gram 直觉  
- **周六（60m）**：用 OpenAI embedding 给 king/queen/man/woman 算向量，验证 king − man + woman ≈ queen  
- **周日**：休息 / 补卡  

### 第 6 周：Attention 机制

- **周一（20m）**：[3Blue1Brown - Attention](https://www.youtube.com/watch?v=eMlx5fFNoYc) 前 10 分钟  
- **周二（20m）**：看完该视频剩余部分  
- **周三（20m）**：阅读 [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) 至「Self-Attention in Detail」  
- **周四（20m）**：读完 Illustrated Transformer 剩余部分  
- **周五（20m）**：纸上手算 QKV：4 个 token、维度 3，写一遍 softmax(QK^T/√d)V  
- **周六（60m）**：用 NumPy 实现最简 `attention(Q, K, V)`，随机矩阵跑通  
- **周日**：休息 / 补卡  

### 第 7 周：Transformer 架构（Karpathy 视频上半）

- **周一（20m）**：[Karpathy - Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY) 0:00～25:00（数据 + bigram baseline），跟写代码  
- **周二（20m）**：25:00～50:00（self-attention），跟写  
- **周三（20m）**：50:00～75:00（multi-head attention），跟写  
- **周四（20m）**：复习代码，不懂的行标 `# ?` 并查清  
- **周五（20m）**：在注释里标全 multi-head attention 各张量 shape  
- **周六（60m）**：完整训练小数据集，看 loss；尝试改 `n_head`、`n_embd`  
- **周日**：休息 / 补卡  

### 第 8 周：Transformer 架构（Karpathy 视频下半）

- **周一（20m）**：75:00～100:00（feed-forward + residual），跟写  
- **周二（20m）**：100:00～125:00（layer norm + dropout），跟写  
- **周三（20m）**：125:00 至结束（scale up + 收尾）  
- **周四（20m）**：把 model 类抄到新文件，凭记忆补全，错了对照  
- **周五（20m）**：在训练好的 mini-GPT 上 `generate`，调 temperature / top-k  
- **周六（60m）**：写一篇约 500 字笔记「GPT 从 token 到 token 的全流程」，保存到 `~/notes/`  
- **周日**：休息 / 补卡  

### 第 9 周：训练范式

- **周一（20m）**：[HF: How is ChatGPT trained](https://huggingface.co/blog/rlhf) 前半（pre-training + SFT）  
- **周二（20m）**：同一篇文章后半（reward model + PPO）  
- **周三（20m）**：读一篇讲 DPO 的博客（例如 [Sebastian Raschka: RLHF and Alternatives](https://magazine.sebastianraschka.com/p/llm-training-rlhf-and-its-alternatives)）中的 DPO 部分  
- **周四（20m）**：对比同一模型的 base 与 instruct 版本，用同一 prompt 各调一次  
- **周五（20m）**：阅读 [InstructGPT 论文](https://arxiv.org/abs/2203.02155) 摘要与引言（约 5 页）  
- **周六（60m）**：用手画或 Mermaid 画出 base → SFT → RLHF/DPO 全流程图，放进笔记  
- **周日**：休息 / 补卡  

### 第 10 周：现代 LLM 关键概念（Milestone 2）

- **周一（20m）**：KV Cache（例如 [Joao Lages: KV Caching](https://medium.com/@joaolages/kv-caching-explained-276520203249) 或同类文章）  
- **周二（20m）**：Context Window 与 RoPE / ALiBi 扫盲  
- **周三（20m）**：MoE（例如 [HF: Mixture of Experts](https://huggingface.co/blog/moe)）  
- **周四（20m）**：量化 INT8/INT4 扫盲（[HF Quantization 概览](https://huggingface.co/docs/transformers/quantization/overview)）  
- **周五（20m）**：推理框架对比（vLLM / TGI / llama.cpp，扫盲即可）  
- **周六（60m）**：**Milestone 2**——向「假想同事」口头或书面解释一遍 GPT 全流程；写成博客式笔记  
- **周日**：休息 / 补卡  

---

## 阶段三：进阶应用（第 11～16 周，约 15 小时）

**阶段目标**：把玩具 RAG 升级到可用级别，并掌握 Agent。

### 第 11 周：高级 RAG（Hybrid Search + Reranking）

- **周一（20m）**：BM25 介绍（为何关键词检索仍有用）  
- **周二（20m）**：用 [rank_bm25](https://pypi.org/project/rank-bm25/) 加一路 BM25  
- **周三（20m）**：RRF（Reciprocal Rank Fusion），融合向量与 BM25  
- **周四（20m）**：Reranker（如 [Cohere Rerank](https://docs.cohere.com/docs/rerank) 或 [bge-reranker](https://huggingface.co/BAAI/bge-reranker-base)）  
- **周五（20m）**：在 RAG pipeline 末尾加 reranker  
- **周六（60m）**：用第 4 周建立的评测集对比「纯向量 vs Hybrid vs Hybrid+Rerank」  
- **周日**：休息 / 补卡  

### 第 12 周：评估

- **周一（20m）**：[RAGAs](https://docs.ragas.io/) Quickstart，理解 faithfulness / answer_relevancy  
- **周二（20m）**：安装 ragas，对你的 RAG 跑一次自动评估  
- **周三（20m）**：LLM-as-Judge，自己写 judge prompt  
- **周四（20m）**：评测集扩充到 30+ 题，覆盖边界 case  
- **周五（20m）**：评测写成 `pytest`，改代码后一键跑  
- **周六（60m）**：根据结果列出 top 3 待优化点，解决其中一个  
- **周日**：休息 / 补卡  

### 第 13 周：Agent 基础（ReAct）

- **周一（20m）**：[ReAct 论文](https://arxiv.org/abs/2210.03629) 摘要 + 1 个例子  
- **周二（20m）**：[Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)  
- **周三（20m）**：裸 SDK + Function Calling，写计算器 Agent loop  
- **周四（20m）**：第二个工具（如 [Tavily](https://tavily.com/) 搜索或读本地文件）  
- **周五（20m）**：多轮工具调用，能连续调用多个工具  
- **周六（60m）**：「研究助手」：搜索 → 读取 → 总结，三个工具串起来  
- **周日**：休息 / 补卡  

### 第 14 周：Agent 进阶（LangGraph）

- **周一（20m）**：[LangGraph Quickstart](https://langchain-ai.github.io/langgraph/)  
- **周二（20m）**：跟「ReAct from scratch」教程跑一遍  
- **周三（20m）**：把第 13 周研究助手用 LangGraph 重写  
- **周四（20m）**：条件分支 router  
- **周五（20m）**：human-in-the-loop（某步暂停等确认）  
- **周六（60m）**：多 Agent（如 Researcher + Writer）  
- **周日**：休息 / 补卡  

### 第 15 周：工程化

- **周一（20m）**：流式 SSE + [FastAPI](https://fastapi.tiangolo.com/) + 简单 HTML  
- **周二（20m）**：错误重试（[tenacity](https://tenacity.readthedocs.io/)），处理 rate limit  
- **周三（20m）**：token 计数与单次调用成本估算  
- **周四（20m）**：[LangSmith](https://www.langchain.com/langsmith) 或自建 SQLite 日志  
- **周五（20m）**：Prompt 模板版本化（独立文件 + 版本号）  
- **周六（60m）**：打通可观测性，模拟一次线上故障从日志定位  
- **周日**：休息 / 补卡  

### 第 16 周：综合项目（Milestone 3）

- **周一（20m）**：需求文档：一句话目标 + 3 个功能点  
- **周二（20m）**：项目骨架，整合 RAG / Agent / 评估 / 可观测性  
- **周三（20m）**：核心功能 1  
- **周四（20m）**：核心功能 2  
- **周五（20m）**：核心功能 3 + README  
- **周六（60m）**：**Milestone 3**——部署到 [fly.io](https://fly.io/) / Vercel / 本地 Docker，至少 1 位朋友试用  
- **周日**：休息 / 补卡  

---

## 阶段四（可选）：模型微调与开源生态（第 17～24 周，约 15 小时）

**说明**：建议完成 Milestone 3 后再继续。本阶段按周主题安排，每日约 20 分钟可自行分配。

### 第 17 周：Hugging Face transformers 入门

- **周一至周二**：读 [HF NLP Course](https://huggingface.co/learn/nlp-course) 第 1～2 章  
- **周三至周五**：跟第 3 章跑 pipeline / Auto-classes / 加载模型  
- **周六**：用 transformers 加载小模型（如 Qwen2.5-0.5B）做推理  

### 第 18 周：datasets + Tokenizer

- **周一至周三**：读 HF NLP Course 第 5～6 章  
- **周四至周五**：把你的数据整理成 HF datasets 格式  
- **周六**：自己训一个小 BPE tokenizer  

### 第 19 周：LoRA 概念

- **周一至周二**：读 [LoRA 论文](https://arxiv.org/abs/2106.09685) 摘要与引言  
- **周三至周五**：读 [Practical Tips for LoRA](https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms)  
- **周六**：在 Colab 跑 [Unsloth](https://github.com/unslothai/unsloth) 官方 Notebook  

### 第 20 周：第一次 LoRA 微调

- **周一至周三**：准备 200～500 条 instruction-response  
- **周四至周五**：Unsloth + Colab T4 跑一次微调  
- **周六**：前后对比；导出 GGUF，准备 Ollama 加载  

### 第 21 周：本地部署与量化

- **周一至周三**：安装 [Ollama](https://ollama.com/)，玩本地模型  
- **周四至周五**：GGUF 与量化等级（如 Q4_K_M）  
- **周六**：用第 20 周微调模型跑本地推理  

### 第 22 周：论文阅读 1

- **周一至周五**：每天读 [Attention Is All You Need](https://arxiv.org/abs/1706.03762) 1～2 节  
- **周六**：写读后笔记  

### 第 23 周：论文阅读 2

- **周一至周五**：每天读 [InstructGPT](https://arxiv.org/abs/2203.02155) 1～2 节  
- **周六**：对比与当今 ChatGPT / Claude，记录思考  

### 第 24 周：自由探索

- **整周**：选一个细分方向（多模态 / 工具学习 / RAG 优化 / 推理加速等），读 3～5 篇博文并做小实验  

---

## 关键资源（精选）

- **视频**：[Karpathy - Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html)  
- **课程**：[Hugging Face NLP Course](https://huggingface.co/learn/nlp-course)  
- **书**（补原理时）：Sebastian Raschka《Build a Large Language Model From Scratch》  
- **博客**：[Simon Willison](https://simonwillison.net/) · [Lilian Weng](https://lilianweng.github.io/)  

## 防坑提醒

- 不要先死磕 PyTorch 再做 LLM 应用：应用先行（第 1～4 周），原理在第 5～10 周顺带学  
- 不要被框架复杂度劝退：能用裸 SDK 写清楚就别套框架；遇到痛点再引入  
- 不要追着换新模型：底座仍是 Transformer、Attention、Tokenizer、RAG  
- 每个 Milestone 写笔记：写过才算掌握  
- 跳过比硬撑更重要：状态不好可周日补；仍不行就进入下一周  

## 打卡模板（可复制到日记）

在 `~/notes/nlp-journal.md` 中每天一条，示例：

```
## 2026-05-04（第1周·周一）
- 学了：安装 uv，跑通第一个 Python 命令
- 时长：22 min
- 收获/疑问：uv 比 pip+venv 省事；uv.lock 是否应提交 git？
```

---

*本文档由学习计划导出，便于 Notion 导入；学习计划仍以本地仓库内周 README 与代码练习为准。*
