# W23：读《Training language models to follow instructions》(InstructGPT)

## 目标

读完 ChatGPT 时代之前最重要的 alignment 论文——它定义了今天对话模型的训练范式。

## 论文

[Training language models to follow instructions with human feedback (Ouyang et al., 2022)](https://arxiv.org/abs/2203.02155)

## 本周任务（每天 1-2 节）

### 周一：第 1-2 节（Introduction + Related Work）

带走：

- 问题：纯 pre-train 的 GPT 不"听话"（不按用户期望）
- 解决：用人类反馈训出 reward model，再 RL 微调

### 周二：第 3 节（Methods）3.1-3.3

- Step 1: SFT（用 13k 条 demonstration 数据）
- Step 2: Reward model（用 33k 条 comparison 数据）
- Step 3: RLHF（用 PPO + KL 惩罚）

### 周三：第 3 节剩余 + 第 4 节（Results）3.4-3.5 + 4.1

- prompt 数据集（labeler-written + API 真实流量）
- 评估指标（人类偏好 + 公开 benchmark）

### 周四：第 4 节剩余（Results 4.2-4.3）

- 主要结论：1.3B InstructGPT > 175B GPT-3 在人类偏好上
- 各种 ablation：SFT only vs SFT+PPO vs SFT+PPO+pretrain mix

### 周五：第 5-6 节（Discussion + Limitations）

带走：

- alignment tax：在传统 NLP benchmark 上略微下降，但人类用得舒服
- 局限：标注员 bias、安全性不够（这后来催生了 Constitutional AI、RLAIF）

### 周六（60m）：对比与思考

写一篇笔记 `~/notes/papers/instructgpt.md`，500-800 字：

- InstructGPT 的核心 pipeline 和今天 ChatGPT / Claude 还一样吗？哪里改了？
- DPO 之于 PPO 是什么关系？为什么 DPO 后来火了？
- 假设你是 OpenAI 当时的研究员，你会改进哪一步？

## 验收标准

- [ ] 读完整篇
- [ ] 笔记里至少回答上面 3 个问题
- [ ] 能向同事用 5 分钟讲清"为什么 ChatGPT 比 GPT-3 厉害"

## 常见坑

- **细节过载**：第 3 节的细节（如 reward model batch size）真的不重要，关注 idea
- **PPO 不必精通**：理解 "用 reward model 当 reward 训 LM" 即可
