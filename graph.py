from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from state import TripState
from tools.search import tools
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from tools.state_utils import extract_trip_details

def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",   # fast + reliable
        temperature=0.5,
    )

def travel_agent(state: TripState):
    llm = get_llm().bind_tools(tools)
    
    # Better system prompt with strong guidelines
    system_prompt = SystemMessage(content=f"""
You are a highly accurate Travel Planner Agent for Japan trips.

**CURRENT TRIP PARAMETERS (VERY IMPORTANT):**
- Destination: {state.get('destination') or 'Tokyo'}
- Duration: 7 days
- Budget: **${state.get('budget')} USD TOTAL** for {state.get('travelers', 2)} people
- Preferences: Food and Culture
- Month: Mid-October

**STRICT RULES YOU MUST FOLLOW:**
1. Total budget must stay under ${state.get('budget')} for ALL people combined.
2. Never suggest unrealistic day trips (e.g. Kyoto from Tokyo).
3. Break down budget realistically: Accommodation, Food, Transport, Attractions.
4. Focus heavily on food and culture experiences.
5. Be precise with costs in USD.
6. Structure your response clearly with days and final budget summary.
""")
    
    recent_messages = state["messages"][-12:] if len(state["messages"]) > 12 else state["messages"]
    
    response = llm.invoke([system_prompt] + recent_messages)
    
    new_state = {"messages": [response]}
    
    # Extract and update trip details
    details = extract_trip_details({**state, "messages": state["messages"] + [response]})
    new_state.update(details)
    
    return new_state

def build_travel_graph():
    graph = StateGraph(TripState)
    
    graph.add_node("travel_agent", travel_agent)
    graph.add_node("tools", ToolNode(tools))
    
    graph.add_edge(START, "travel_agent")
    graph.add_conditional_edges("travel_agent", tools_condition)
    graph.add_edge("tools", "travel_agent")
    
    return graph.compile()

travel_graph = build_travel_graph()