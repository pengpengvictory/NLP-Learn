# nlp-learn

NLP/LLM 自学项目——按 [NLP 学习计划](~/.cursor/plans/nlp_学习计划_44fff957.plan.md) 推进，每周 2-3 小时，约 6 个月走完。

## 怎么用这个仓库

每天打开对应周的 `README.md`，按当天的打卡条目做，做完在 `~/notes/nlp-journal.md` 记一行。

```
nlp-learn/
├── stage-1-llm-app/        # W1-4：Python + LLM API + RAG MVP
│   ├── W01-env-python/
│   ├── W02-llm-api/
│   ├── W03-embedding/
│   └── W04-rag-mvp/        ← Milestone 1
├── stage-2-transformer/    # W5-10：NLP 原理 + Transformer
│   ├── W05-tokenization/
│   ├── W06-attention/
│   ├── W07-transformer-pt1/
│   ├── W08-transformer-pt2/
│   ├── W09-training-paradigm/
│   └── W10-modern-llm/     ← Milestone 2
├── stage-3-advanced/       # W11-16：高级 RAG + Agent + 上线
│   ├── W11-hybrid-rag/
│   ├── W12-evaluation/
│   ├── W13-agent-react/
│   ├── W14-agent-langgraph/
│   ├── W15-engineering/
│   └── W16-final-project/  ← Milestone 3
└── stage-4-optional/       # W17-24：HF + LoRA + 论文（可选）
    ├── W17-hf-transformers/
    ├── W18-hf-datasets/
    ├── W19-lora-concept/
    ├── W20-lora-finetune/
    ├── W21-local-deploy/
    ├── W22-paper-attention/
    ├── W23-paper-instructgpt/
    └── W24-free-explore/
```

## 第一次启动（W1-周一 打卡内容）

1. 装 [uv](https://docs.astral.sh/uv/)：`curl -LsSf https://astral.sh/uv/install.sh | sh`（或 `brew install uv`）
2. 在本仓库根目录跑：
  ```bash
   uv init --no-readme --bare
   uv python pin 3.12
  ```
3. 复制 `.env.example` 为 `.env`，填入你的 API key（建议先用 OpenAI 或 Anthropic 之一即可）
4. 打开 `stage-1-llm-app/W01-env-python/README.md`，开始周一任务

完整安装与故障排查见 [INSTALL.md](INSTALL.md)。

## 打卡节奏

- 周一-周五：每天 20 分钟
- 周六：60 分钟
- 周日：休息 / 弹性补卡

## 跳过原则

某天没时间就跳到周日补；周日也没时间就直接进入下一周。**节奏比进度重要**。

## 进度跟踪

每天在 `~/notes/nlp-journal.md` 写一行：

```markdown
## 2026-05-04 (W1-周一)
- 学了：装 uv，跑通第一个 Python 项目
- 时长：22 min
- 收获/疑问：uv 比 pip+venv 简洁多了
```

## Milestone 列表

- **Milestone 1**（W4 周六）：领域知识 RAG 助手
- **Milestone 2**（W10 周六）：能完整解释 GPT 全流程
- **Milestone 3**（W16 周六）：综合 LLM 应用部署上线

## 关键资源

- 视频：[Karpathy - Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html)
- 课程：[HuggingFace NLP Course](https://huggingface.co/learn/nlp-course)
- 博客：[Simon Willison](https://simonwillison.net/) | [Lilian Weng](https://lilianweng.github.io/) | [Sebastian Raschka](https://magazine.sebastianraschka.com/)

