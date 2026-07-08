from langchain_tavily import TavilySearch
from langchain_core.tools import tool
from datetime import datetime

@tool
def get_current_date():
    """Returns today's date"""
    return datetime.now().strftime("%Y-%m-%d")

search_tool = TavilySearch(
    max_results=4,
    search_depth="basic",
    include_answer=True
)

@tool
def web_search(query: str) -> str:
    """Search the web for up-to-date information on flights, weather, attractions, destinations, etc."""
    return search_tool.invoke({"query": query})

tools = [web_search, get_current_date]