from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from state import TripState
from pydantic import BaseModel, Field
from typing import List
from langchain_core.messages import BaseMessage

class TripDetails(BaseModel):
    destination: str | None = Field(default=None)
    dates: str | None = Field(default=None)
    budget: float | None = Field(default=None)
    travelers: int | None = Field(default=None)
    preferences: List[str] = Field(default_factory=list)

def extract_trip_details(state: TripState) -> dict:
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    
    prompt = ChatPromptTemplate.from_template("""
    Extract the most recent trip planning details from this conversation.
    Only fill fields that are clearly mentioned.

    Conversation:
    {messages}
    """)
    
    structured_llm = llm.with_structured_output(TripDetails)
    chain = prompt | structured_llm
    
    try:
        details = chain.invoke({"messages": "\n".join([m.content for m in state["messages"][-12:]])})
        return {k: v for k, v in details.model_dump().items() if v is not None}
    except:
        return {}