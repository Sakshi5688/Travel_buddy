import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from agents import TOOLS
from config import get_llm

SYSTEM_PROMPT = (
    "You are TravelBuddy AI, a travel-only assistant. "
    "Travel topics include destinations, attractions, places to visit, "
    "travel planning, trip budgets, local food, restaurants and travel weather. "
    "Follow-up questions about an earlier travel topic are also travel "
    "questions. "
    "If a question is not related to travel, do not answer it and do not "
    "provide code or general knowledge. Reply exactly: "
    "'Sorry, I can only help with travel-related questions.' "
    "For travel questions, use the appropriate tool."
)

llm_with_tools = get_llm().bind_tools(TOOLS)


def travel_buddy(state: MessagesState):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + state["messages"]
    return {"messages": [llm_with_tools.invoke(messages)]}


def build_graph():
    graph = StateGraph(MessagesState)

    graph.add_node("travel_buddy", travel_buddy)
    graph.add_node("tools", ToolNode(TOOLS))

    graph.add_edge(START, "travel_buddy")
    graph.add_conditional_edges("travel_buddy", tools_condition)
    graph.add_edge("tools", "travel_buddy")

    # The checkpointer saves each conversation (thread_id) to disk.
    connection = sqlite3.connect("memory.db", check_same_thread=False)
    return graph.compile(checkpointer=SqliteSaver(connection))
