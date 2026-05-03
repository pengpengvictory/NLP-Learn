"""W1 周六练手：扫描目录里的 .md 文件，输出字数 Top10。

用法：
    uv run python wordcount.py ~/notes
"""

from __future__ import annotations

import sys
from pathlib import Path


def count_words(text: str) -> int:
    # TODO: 中文按字符算更合理；英文按空白分词
    # 提示：中文/英文混排时，先 split 再加每段非空白字符数
    raise NotImplementedError("week-1 saturday task")


def scan(root: Path) -> list[tuple[Path, int]]:
    # TODO: 用 root.rglob("*.md") 找所有 markdown
    # TODO: 读文件内容，调用 count_words，返回 [(path, count), ...]
    # 提示：list 推导式 + sorted(..., key=..., reverse=True)
    raise NotImplementedError("week-1 saturday task")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: wordcount.py <directory>", file=sys.stderr)
        return 1

    root = Path(argv[1]).expanduser().resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 1

    results = scan(root)
    print(f"scanned {len(results)} markdown files under {root}")
    print()
    print(f"{'count':>8}  path")
    print("-" * 60)
    for path, count in results[:10]:
        print(f"{count:>8}  {path.relative_to(root)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
