from typing import Annotated, TypedDict, Literal
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class TripState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    
    # Core trip information
    destination: str | None
    dates: str | None
    budget: float | None
    travelers: int | None
    preferences: list[str]
    
    # Planning progress
    itinerary_draft: dict | None
    status: Literal["planning", "confirming", "booked", "cancelled"] | None