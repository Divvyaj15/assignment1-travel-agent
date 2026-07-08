from langchain_core.messages import AIMessage
from state import TripState

def supervisor_node(state: TripState):
    if len(state["messages"]) < 3:
        next_step = "research"
        return {
            "messages": [AIMessage(content="Supervisor: Let's start by gathering information.")],
            "next": next_step
        }
    elif not state.get("itinerary_draft"):
        next_step = "itinerary"
        return {
            "messages": [AIMessage(content="Supervisor: Now creating the detailed itinerary.")],
            "next": next_step
        }
    else:
        return {"next": "FINISH"}