from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from state import TripState
from agents.supervisor import supervisor_node
from agents.research_agent import research_agent
from agents.itinerary_agent import itinerary_agent
from tools.search import tools

def route_supervisor(state: TripState):
    return state.get("next", "research")

def build_multi_agent_graph():
    graph = StateGraph(TripState)
    
    graph.add_node("supervisor", supervisor_node)
    graph.add_node("research", research_agent)
    graph.add_node("itinerary", itinerary_agent)
    graph.add_node("tools", ToolNode(tools))
    
    graph.add_edge(START, "supervisor")
    
    graph.add_conditional_edges(
        "supervisor", 
        route_supervisor,
        {
            "research": "research",
            "itinerary": "itinerary",
            "FINISH": END
        }
    )
    
    graph.add_conditional_edges("research", tools_condition, {"tools": "tools", END: "supervisor"})
    graph.add_edge("tools", "research")
    graph.add_edge("itinerary", "supervisor")
    
    return graph.compile()

travel_graph = build_multi_agent_graph()    