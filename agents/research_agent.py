from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from tools.search import tools
from state import TripState

def research_agent(state: TripState):
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0).bind_tools(tools)
    
    system = SystemMessage(content="""
    You are a Research Agent. Gather accurate, up-to-date information about travel to the destination.
    Focus on flights, weather, events, attractions, food scene, and culture.
    IMPORTANT: Make at most 2 tool calls per turn to avoid rate limits.
    """)
    
    response = llm.invoke([system] + state["messages"][-8:])
    return {"messages": [response]}