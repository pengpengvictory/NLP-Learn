"""W14 周三：用 LangGraph 重写 W13 的研究助手。

文档：https://langchain-ai.github.io/langgraph/
"""

from __future__ import annotations

from typing import Annotated, TypedDict

# from langgraph.graph import StateGraph, END
# from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    # messages: Annotated[list, add_messages]
    # 周四：可以加 router_decision: str
    pass


# def call_model(state: AgentState) -> AgentState: ...
# def call_tools(state: AgentState) -> AgentState: ...
# def should_continue(state: AgentState) -> str: ...


# 周四 router 节点：
# def route_question(state: AgentState) -> str:
#     last = state["messages"][-1].content
#     if any(c in last for c in "+-*/"):
#         return "math"
#     if "search" in last.lower():
#         return "web"
#     return "chat"


# 周六 multi-agent：
# researcher_node, writer_node 各自有自己的 system prompt 和工具


def build_graph():
    # graph = StateGraph(AgentState)
    # graph.add_node("model", call_model)
    # graph.add_node("tools", call_tools)
    # graph.add_edge("tools", "model")
    # graph.add_conditional_edges("model", should_continue, {"continue": "tools", "end": END})
    # graph.set_entry_point("model")
    # return graph.compile()
    raise NotImplementedError("week-14 task")


if __name__ == "__main__":
    app = build_graph()
    # for event in app.stream({"messages": [...]}, stream_mode="values"):
    #     event["messages"][-1].pretty_print()
