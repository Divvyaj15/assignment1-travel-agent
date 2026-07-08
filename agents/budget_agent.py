from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from tools.search import tools
from state import TripState

def budget_agent(state: TripState):
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0).bind_tools([tools[2]])  # budget calculator tool
    
    system = SystemMessage(content=f"""
    You are a Budget Agent. Validate and optimize the total budget.
    Current total budget: ${state.get('budget')} for {state.get('travelers')} people.
    Break down costs clearly.
    """)
    
    response = llm.invoke([system] + state["messages"][-6:])
    return {"messages": [response]}