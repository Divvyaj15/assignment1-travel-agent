from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from state import TripState

def itinerary_agent(state: TripState):
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.5)
    
    system = SystemMessage(content=f"""
    You are an Itinerary Agent. Create a detailed, realistic 7-day itinerary.
    Focus on user's preferences: food and culture.
    Respect budget and duration.
    Current details: {state.get('destination')}, {state.get('dates')}, ${state.get('budget')} for {state.get('travelers')} people.
    """)
    
    response = llm.invoke([system] + state["messages"][-10:])
    return {"messages": [response], "itinerary_draft": {"status": "draft"}}