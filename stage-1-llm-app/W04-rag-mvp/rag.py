"""W4 Milestone 1：完整 RAG MVP（基于 W3 simple_rag.py 扩展）。

功能：
- 多种 chunking 策略
- citations
- 多文件批量 ingest

用法：
    uv run python rag.py ingest <dir>          # 批量入库目录下所有 .pdf/.md
    uv run python rag.py ask "你的问题"
    uv run python rag.py eval                  # 跑 eval_set.json
"""

from __future__ import annotations

import json
import os
import re
import sys
from enum import Enum
from pathlib import Path

import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

DB_PATH = "./chroma_db"
COLLECTION_NAME = "w4_rag"


class ChunkStrategy(str, Enum):
    FIXED = "fixed"
    PARAGRAPH = "paragraph"
    SENTENCE = "sentence"


def get_collection() -> chromadb.Collection:
    db = chromadb.PersistentClient(path=DB_PATH)
    embed_fn = embedding_functions.OpenAIEmbeddingFunction(
        api_key=os.environ["OPENAI_API_KEY"],
        model_name="text-embedding-3-small",
    )
    return db.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embed_fn,
        metadata={"hnsw:space": "cosine"},
    )


def chunk_fixed(text: str, size: int = 500, overlap: int = 50) -> list[str]:
    # TODO 周二：复用 W3 的实现
    raise NotImplementedError


def chunk_paragraph(text: str) -> list[str]:
    # TODO 周二：按 \n\n 切，过滤空段
    raise NotImplementedError


def chunk_sentence(text: str) -> list[str]:
    # TODO 周二：用正则切句子
    raise NotImplementedError


def chunk_text(text: str, strategy: ChunkStrategy = ChunkStrategy.FIXED) -> list[str]:
    if strategy == ChunkStrategy.FIXED:
        return chunk_fixed(text)
    if strategy == ChunkStrategy.PARAGRAPH:
        return chunk_paragraph(text)
    if strategy == ChunkStrategy.SENTENCE:
        return chunk_sentence(text)
    raise ValueError(strategy)


def ingest_dir(root: Path, strategy: ChunkStrategy = ChunkStrategy.FIXED) -> None:
    # TODO 周一-周三：扫目录所有 .pdf/.md，每个文件 chunk 后入库
    # 提示：metadata 里存 source, page (PDF), chunk_idx
    raise NotImplementedError


def ask(question: str, k: int = 5) -> str:
    # TODO 周三：检索 + 拼 prompt + 调 LLM，要求模型用 [1][2] 引用 chunk
    # 末尾追加 "Sources:" 列表
    raise NotImplementedError


def evaluate() -> None:
    # TODO 周四：读 eval_set.json，每题跑 ask，检查 expected_keywords 是否在答案里
    eval_path = Path(__file__).parent / "eval_set.json"
    cases = json.loads(eval_path.read_text())
    passed = 0
    for i, case in enumerate(cases, 1):
        answer = ask(case["question"])
        ok = all(kw in answer for kw in case["expected_keywords"])
        passed += int(ok)
        print(f"[{i}] {'PASS' if ok else 'FAIL'} {case['question']}")
    print(f"\n{passed}/{len(cases)} passed")


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 1

    cmd = argv[1]
    if cmd == "ingest" and len(argv) == 3:
        ingest_dir(Path(argv[2]).expanduser().resolve())
        return 0
    if cmd == "ask" and len(argv) == 3:
        print(ask(argv[2]))
        return 0
    if cmd == "eval":
        evaluate()
        return 0

    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
