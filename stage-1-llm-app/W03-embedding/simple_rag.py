"""W3 周五-周六：最简 RAG。

用法：
    uv run python simple_rag.py ingest <path_to_pdf>
    uv run python simple_rag.py ask "你的问题"
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

DB_PATH = "./chroma_db"
COLLECTION_NAME = "w3_simple_rag"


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


def chunk_text(text: str, size: int = 500, overlap: int = 50) -> list[str]:
    # TODO 周五：固定大小 + overlap 切块
    # 提示：i 从 0 走到 len(text)，每次取 text[i : i+size]，i 增量为 size - overlap
    raise NotImplementedError("week-3 friday task")


def add_document(text: str, source: str) -> None:
    # TODO 周五：切块 → 加入 Chroma collection
    # 提示：collection.add(ids=[...], documents=[...], metadatas=[{"source": source, "chunk": i}])
    # ids 必须唯一：可以 f"{source}-{i}"
    raise NotImplementedError("week-3 friday task")


def ingest_pdf(pdf_path: Path) -> None:
    from pypdf import PdfReader

    reader = PdfReader(str(pdf_path))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    add_document(text, source=pdf_path.name)
    print(f"ingested {pdf_path.name}: {len(text)} chars")


def ask(question: str, k: int = 3) -> str:
    # TODO 周六：检索 top-k → 拼 prompt → 调 LLM
    # 提示：
    # 1. col = get_collection(); results = col.query(query_texts=[question], n_results=k)
    # 2. context = "\n---\n".join(results["documents"][0])
    # 3. system: "Answer based ONLY on the provided context. Cite chunks like [1] [2]."
    # 4. user: f"Context:\n{context}\n\nQuestion: {question}"
    # 5. client = OpenAI(); 调用 chat.completions.create
    raise NotImplementedError("week-3 saturday task")


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 1

    cmd = argv[1]
    if cmd == "ingest" and len(argv) == 3:
        ingest_pdf(Path(argv[2]).expanduser().resolve())
        return 0
    if cmd == "ask" and len(argv) == 3:
        print(ask(argv[2]))
        return 0

    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
