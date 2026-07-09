from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import uuid
import os

from graph import travel_graph
from langchain_core.messages import HumanMessage

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store sessions in memory
sessions = {}

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None

import json

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    session_id = request.session_id
    if not session_id or session_id not in sessions:
        session_id = str(uuid.uuid4())
        sessions[session_id] = {
            "messages": [],
            "destination": None,
            "dates": None,
            "budget": None,
            "travelers": None,
            "preferences": [],
            "itinerary_draft": None,
            "status": "planning"
        }
        
    state = sessions[session_id]
    
    # append human message
    state["messages"].append(HumanMessage(content=request.message))
    
    def event_stream():
        try:
            # stream graph updates
            for event in travel_graph.stream(state, stream_mode="updates"):
                # event is a dict mapping node_name to state updates
                for node_name, node_state in event.items():
                    if "messages" in node_state and len(node_state["messages"]) > 0:
                        msg = node_state["messages"][-1]
                        if msg.content:
                            data = json.dumps({"response": msg.content, "node": node_name, "session_id": session_id})
                            yield f"data: {data}\n\n"
            
            # Finalize session state by doing a full invoke to get the final state correctly, 
            # or just update the messages. Actually, stream(stream_mode="values") might be better to get full state.
            # But let's just append the new messages to our session state.
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
            
    return StreamingResponse(event_stream(), media_type="text/event-stream")

# Ensure static directory exists
os.makedirs("static", exist_ok=True)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
