from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from state import TripState
from tools.search import tools
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",   # Much faster + higher limits
        temperature=0.6,
    )

def travel_agent(state: TripState):
    llm = get_llm().bind_tools(tools)
    
    system_prompt = SystemMessage(content="""
    You are an expert Travel Planner Agent.
    Be concise, professional, and helpful.
    Use tools when needed for real-time info.
    """)
    
    # Limit message history to last 10 messages to save tokens
    recent_messages = state["messages"][-10:] if len(state["messages"]) > 10 else state["messages"]
    
    response = llm.invoke([system_prompt] + recent_messages)
    return {"messages": [response]}

def build_travel_graph():
    graph = StateGraph(TripState)
    
    graph.add_node("travel_agent", travel_agent)
    graph.add_node("tools", ToolNode(tools))
    
    graph.add_edge(START, "travel_agent")
    
    # Conditional routing: if tool calls → tools, else END
    graph.add_conditional_edges(
        "travel_agent",
        tools_condition,
    )
    
    graph.add_edge("tools", "travel_agent")   # After tool use, go back to agent
    
    return graph.compile()

travel_graph = build_travel_graph()