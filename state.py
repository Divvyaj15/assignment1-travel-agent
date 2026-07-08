from typing import Annotated, TypedDict, Literal
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class TripState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    
    destination: str | None
    dates: str | None
    budget: float | None
    travelers: int | None
    preferences: list[str]
    
    itinerary_draft: dict | None
    status: Literal["planning", "researching", "itinerary_ready", "confirming", "done"] | None
    next: str | None