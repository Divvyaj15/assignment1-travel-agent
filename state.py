from typing import Annotated, TypedDict, Literal
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class TripState(TypedDict):
    """Main state for our Travel Planner Agent"""
    
    messages: Annotated[list[BaseMessage], add_messages]
    
    # Trip details (persistent across the conversation)
    destination: str | None
    dates: str | None          # e.g., "2026-10-15 to 2026-10-20"
    budget: float | None
    travelers: int | None
    preferences: list[str]     # e.g., ["beach", "food", "hiking"]
    
    # Internal tracking
    itinerary_draft: dict | None
    status: Literal["planning", "confirming", "booked", "cancelled"] | None