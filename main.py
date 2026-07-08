from dotenv import load_dotenv
load_dotenv()

from graph import travel_graph
from langchain_core.messages import HumanMessage


def main():
    state = {
        "messages": [],
        "destination": None,
        "dates": None,
        "budget": None,
        "travelers": None,
        "preferences": [],
        "itinerary_draft": None,
        "status": "planning"
    }
    
    print("Travel Planner Agent (type 'quit' to exit)\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            break
            
        state["messages"].append(HumanMessage(content=user_input))
        
        result = travel_graph.invoke(state)
        last_message = result["messages"][-1]
        
        print(f"Agent: {last_message.content}\n")
        
        # Update state
        state = result

if __name__ == "__main__":
    main()