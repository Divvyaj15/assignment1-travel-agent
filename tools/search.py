from langchain_tavily import TavilySearch
from langchain_core.tools import tool
from datetime import datetime

@tool
def get_current_date():
    """Returns today's date"""
    return datetime.now().strftime("%Y-%m-%d")

import json

search_tool = TavilySearch(
    max_results=3,
    search_depth="basic",
    include_answer=True
)

@tool
def web_search(query: str) -> str:
    """Search the web for up-to-date information on flights, weather, attractions, destinations, etc."""
    try:
        raw_result = search_tool.invoke({"query": query})
        
        if isinstance(raw_result, (list, dict)):
            data = raw_result
        elif isinstance(raw_result, str):
            try:
                data = json.loads(raw_result)
            except json.JSONDecodeError:
                return raw_result[:1000] + "\n[Truncated]"
        else:
            return str(raw_result)[:1000] + "\n[Truncated]"
            
        if isinstance(data, list):
            formatted_results = []
            for item in data:
                content = item.get("content", "")
                if len(content) > 300:
                    content = content[:300] + "..."
                url = item.get("url", "N/A")
                formatted_results.append(f"- {content} (Source: {url})")
            return "\n".join(formatted_results)[:1200]
            
        return str(data)[:1200] + "\n[Truncated]"
    except Exception as e:
        return f"Search failed: {str(e)}"

tools = [web_search, get_current_date]