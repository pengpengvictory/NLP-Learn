"""W12 周五：用 pytest 跑 RAG 回归。

跑：uv run pytest test_rag.py -v
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

# from ..W04_rag_mvp.rag import ask  # 真实代码里改成 import 你的 ask 函数


EVAL_SET = Path(__file__).parent.parent.parent / "stage-1-llm-app/W04-rag-mvp/eval_set.json"


def load_cases() -> list[dict]:
    return json.loads(EVAL_SET.read_text())


@pytest.mark.parametrize("case", load_cases(), ids=lambda c: c["question"][:30])
def test_rag_keywords(case: dict) -> None:
    # TODO 周五：调你的 ask 函数，断言 expected_keywords 都在答案里
    # answer = ask(case["question"])
    # for kw in case["expected_keywords"]:
    #     assert kw in answer, f"keyword {kw!r} missing in answer: {answer}"
    pytest.skip("wire up to your ask() function")


def test_rag_refuses_unknown() -> None:
    # TODO: 用一个文档里没有的问题，断言 RAG 说"不知道"而不是瞎编
    # answer = ask("文档里完全没提到的事")
    # assert any(s in answer for s in ["不知道", "无法", "未提及", "I don't know"])
    pytest.skip("add an out-of-scope question first")
