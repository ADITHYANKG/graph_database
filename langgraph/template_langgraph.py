# =========================
# 1. Imports
# =========================
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver

# Optional (LLM + tools)
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition

# =========================
# 2. Define State
# =========================
class State(TypedDict):
    messages: Annotated[list, add_messages]
    # Add more if needed:
    # user_data: dict
    # context: str

# =========================
# 3. Define Tools (Optional)
# =========================
@tool
def example_tool(x: int) -> int:
    return x * 2

tools = [example_tool]

# =========================
# 4. Initialize LLM
# =========================
llm = init_chat_model("gpt-4.1")
llm_with_tools = llm.bind_tools(tools)

# =========================
# 5. Define Nodes
# =========================
def chatbot_node(state: State):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

# Optional: custom logic node
def custom_node(state: State):
    # modify state here
    return state

# =========================
# 6. Build Graph
# =========================
builder = StateGraph(State)

# Add nodes
builder.add_node("chatbot", chatbot_node)
builder.add_node("tools", ToolNode(tools))

# Entry point
builder.add_edge(START, "chatbot")

# Conditional routing
builder.add_conditional_edges("chatbot", tools_condition)

# Loop back after tool use
builder.add_edge("tools", "chatbot")

# Exit
builder.add_edge("chatbot", END)

# =========================
# 7. Add Memory
# =========================
memory = MemorySaver()

# Compile graph
graph = builder.compile(checkpointer=memory)

# =========================
# 8. Run
# =========================
config = {"configurable": {"thread_id": "my_thread"}}

response = graph.invoke(
    {"messages": [{"role": "user", "content": "Hello!"}]},
    config=config
)

print(response["messages"][-1].content)