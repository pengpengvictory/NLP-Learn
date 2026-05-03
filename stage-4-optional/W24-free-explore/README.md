# W24：自由探索

## 目标

挑一个最让你兴奋的细分方向深挖一周。**这是奖励周——选你最想玩的，不是你"应该"学的**。

## 候选方向

### A. 多模态

- 读 [CLIP 论文](https://arxiv.org/abs/2103.00020)
- 玩 GPT-4V / Claude 3.5 / Gemini 多模态 API
- 做一个图片 → 文字描述的应用

### B. 工具学习 / Function Calling 进阶

- 读 [Toolformer](https://arxiv.org/abs/2302.04761)
- 做一个能用 50+ 工具的 super-agent
- 研究 [MCP (Model Context Protocol)](https://modelcontextprotocol.io/)

### C. RAG 深度优化

- 读 [Anthropic: Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- 把 W11 的 RAG 升级到 contextual chunks
- 引入 GraphRAG 或 [Late Chunking](https://jina.ai/news/late-chunking-in-long-context-embedding-models/)

### D. 推理加速

- 玩 vLLM 服务端 batching
- 研究 speculative decoding
- 试 SGLang / LMDeploy

### E. Agent / Workflow 深度

- 读 [SWE-agent 论文](https://arxiv.org/abs/2405.15793) 看 agent 在代码任务的极致
- 读 [Cognition: Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) 看反对意见
- 做一个你工作里能真用的小 agent

### F. 评估科学

- 读 [G-Eval](https://arxiv.org/abs/2303.16634)
- 设计一个针对你具体业务的评估系统
- 引入 [Inspect AI](https://inspect.ai-safety-institute.org.uk/) 做正式评估

### G. 对齐 / Safety

- 读 [Constitutional AI](https://arxiv.org/abs/2212.08073)
- 读 [Sleeper Agents](https://arxiv.org/abs/2401.05566)
- 思考你做的 LLM 应用里的安全风险

### H. 自定义

写在 [`my-project.md`](my-project.md) 里你想做的事。

## 本周任务

- 周一：选定方向，写 1 页 brief（目标、3 个 concrete deliverable）
- 周二-周四：动手 / 读论文
- 周五：踩坑 / 调试
- 周六（60m）：完成一个小产出（demo / 博客 / 视频 / 笔记），分享出去

## 总结：你完成了什么

走完 W1-24（约 6 个月，60-80 小时投入），你应该能：

- 独立做一个 LLM 应用，从需求到部署
- 看懂 90% 的 LLM 技术博客和论文摘要
- 在工作中识别"哪里能用 LLM、哪里不该用"
- 微调一个小模型解决具体业务问题
- 在本地跑量化模型不依赖云 API

## 接下来怎么办

> 计划是为了让你**开始**，不是为了让你**结束**。完成 24 周后，最好的方式是：
>
> 1. **找一个真实问题持续做**——你工作 / 兴趣里最值得 LLM 解决的事
> 2. **保持每周一篇笔记**——比每天读最新论文更有用
> 3. **教别人**——给同事 / 朋友讲一次你学到的东西，巩固比再看一遍课强 10 倍
