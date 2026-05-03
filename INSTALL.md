# 安装指南

## 1. 装 uv（Python 包管理器）

```bash
# 推荐：官方安装脚本
curl -LsSf https://astral.sh/uv/install.sh | sh

# 备选：brew
brew install uv

# 验证
uv --version
```

如果你的 brew 之前是别的用户安装、当前用户没权限，先修一下：

```bash
sudo chown -R $(whoami) /opt/homebrew
```

## 2. 初始化本项目

在仓库根目录：

```bash
cd ~/Projects/nlp-learn
uv init --no-readme --bare    # 创建 pyproject.toml
uv python pin 3.12            # 锁定 Python 版本
uv sync                       # 创建 .venv（暂时空的）
```

## 3. 配置 API Key

```bash
cp .env.example .env
# 编辑 .env 填入至少一个 key（OpenAI / Anthropic 选一个开始即可）
```

加载方式（在 Python 里）：

```python
from dotenv import load_dotenv
load_dotenv()
import os
print(os.environ["OPENAI_API_KEY"][:8] + "...")
```

需要装：`uv add python-dotenv`

## 4. 装 Jupyter（W1 周五会用到）

```bash
uv add --dev jupyter ipykernel
```

VSCode 里打开 `.ipynb` 时选择本项目 `.venv` 的内核即可。

## 5. 渐进式安装依赖

不要一次装完所有库，按周进行：


| 周      | 命令                                                         |
| ------ | ---------------------------------------------------------- |
| W1     | `uv add --dev jupyter ipykernel`                           |
| W2     | `uv add openai anthropic python-dotenv`                    |
| W3     | `uv add chromadb pypdf tiktoken numpy`                     |
| W4     | `uv add llama-index` 或 `uv add langchain langchain-openai` |
| W5     | `uv add tiktoken` (可能已有)                                   |
| W6     | `uv add numpy matplotlib`                                  |
| W7-8   | `uv add torch`                                             |
| W11    | `uv add rank-bm25`                                         |
| W12    | `uv add ragas pytest`                                      |
| W13    | `uv add tavily-python`                                     |
| W14    | `uv add langgraph`                                         |
| W15    | `uv add fastapi uvicorn tenacity`                          |
| W17    | `uv add transformers datasets`                             |
| W19-20 | `uv add unsloth peft trl`（建议在 Colab 跑）                     |


## 故障排查

**Q: `uv add openai` 报 SSL 错误？**
A: 检查公司代理；或 `export UV_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple`（国内镜像）

**Q: VSCode 找不到 `.venv` 内核？**
A: Cmd+Shift+P → "Python: Select Interpreter" → 选 `./.venv/bin/python`

**Q: `import torch` 报错？**
A: macOS Apple Silicon 用 `uv add torch`（默认会装 mps 版本）；如果跑不动 Karpathy 的训练，可以把 `device = 'mps'` 改为 `'cpu'`，loss 一样能下降，只是慢一点