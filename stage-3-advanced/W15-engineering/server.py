"""W15 周一：FastAPI + SSE 流式 LLM 服务。

跑：uv run uvicorn server:app --reload --port 8000
测：curl -N -X POST http://localhost:8000/chat \
        -H "content-type: application/json" \
        -d '{"message":"hi"}'
"""

from __future__ import annotations

import os
from typing import AsyncIterator

from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel
from sse_starlette.sse import EventSourceResponse

load_dotenv()
app = FastAPI()
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


class ChatRequest(BaseModel):
    message: str
    model: str = "gpt-4o-mini"


async def stream_completion(req: ChatRequest) -> AsyncIterator[dict]:
    # TODO 周一：调用 client.chat.completions.create(stream=True, ...)
    # 每个 chunk yield {"data": chunk_text}
    # 提示：openai SDK 的 stream 是同步迭代器，可以包成 async generator
    raise NotImplementedError("week-15 monday task")


@app.post("/chat")
async def chat(req: ChatRequest) -> EventSourceResponse:
    return EventSourceResponse(stream_completion(req))


@app.get("/")
async def root() -> dict:
    return {"status": "ok", "endpoints": ["/chat (POST)"]}
