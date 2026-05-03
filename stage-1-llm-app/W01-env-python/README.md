# W1：环境 + Python 速过

## 目标

跑通 Python 工具链（uv + Jupyter + VSCode），过一遍与你已知语言不同的 Python 特性。

## 每日打卡

### 周一（20m）— 装 uv，初始化项目

```bash
# 装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh
# 或：brew install uv

# 在仓库根目录初始化
cd ~/Projects/nlp-learn
uv init --no-readme --bare
uv python pin 3.14
uv run python -c "print('hi from python', __import__('sys').version)"
```

完成后 `git add . && git commit -m "W1-D1: init uv project"`。

### 周二（20m）— Python 数据结构

读 [Python Tutorial 3-4 章](https://docs.python.org/3/tutorial/introduction.html)。**只看与你已知语言不同的部分**：

- list 切片 `lst[1:5:2]` 与 numpy 切片同源
- dict / set / tuple 区别（重点 dict 是有序的）
- 列表/字典推导式：`[x*2 for x in xs if x > 0]`
- 解包 `a, *rest = [1, 2, 3, 4]`

写一个 `play.py` 用上以上每个特性各一次。

### 周三（20m）— 模块、异常

读 [Python Tutorial 5-8 章](https://docs.python.org/3/tutorial/modules.html) 重点是：

- `import` / `from x import y` / `as` 别名
- 包结构（`__init__.py`）
- `try/except/else/finally` + 自定义异常 `class MyError(Exception): pass`

### 周四（20m）— 类与继承

读 [Python Tutorial 9 章](https://docs.python.org/3/tutorial/classes.html)：

- `__init__`, `self`, 继承
- `@property` / `@classmethod` / `@staticmethod`
- dataclass 入门：`from dataclasses import dataclass`

写一个 `Animal` → `Dog` 的 dataclass 例子。

### 周五（20m）— Jupyter 配置

```bash
uv add --dev jupyter ipykernel
```

在 VSCode 里：

1. 新建 `play.ipynb`
2. 选内核 → 选 `.venv` 下的 Python
3. 跑一段：`import sys; print(sys.version); 1 + 1`

### 周六（60m）— 练手项目：md 字数统计

打开 `[wordcount.py](wordcount.py)`，按里面的 TODO 完成一个工具：

- 输入一个目录路径
- 递归扫描所有 `.md` 文件
- 输出字数 Top10

跑：`uv run python wordcount.py ~/notes`

完成后在 `~/notes/nlp-journal.md` 打卡。

### 周日 — 休息 / 补卡

## 验收标准

本周结束你应该能：

- 用 `uv add` 装包、`uv run` 跑脚本、不再用 `pip install` 和裸 venv
- 在 VSCode 里跑 Jupyter notebook
- 看到 Python 代码不会被 list 推导式、装饰器、`with`、`async` 这些语法卡住

## 跳过指南

- 你已经会 Python？周一-周五合并成一天扫一遍要点即可
- 完全没用过 Python？多花 1-2 天没关系，但**不要刷完整语法书**——遇到再查

