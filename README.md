# AI Travel Planner (Multi-Agent System)

A powerful, autonomous travel planning application built with **LangGraph**, **LangChain**, and **Groq**. 

This system uses a multi-agent architecture to research destinations, fetch real-time data, and generate detailed, personalized day-by-day travel itineraries based on user preferences, budget, and travel dates.

## 🌟 Features

- **Multi-Agent Architecture**: Uses a Supervisor agent to orchestrate specialized sub-agents (Research Agent and Itinerary Agent).
- **Real-Time Web Search**: Integrated with Tavily Search to gather up-to-date information on flights, weather, events, and attractions.
- **Lightning Fast LLMs**: Powered by Groq's LPU inference engine running `llama-3.1-8b-instant` for near-instantaneous responses.
- **Stateful Graph Execution**: Maintains a robust state (messages, drafted plans, constraints) across agent transitions using LangGraph.
- **Rate Limit Optimized**: Safely handles free-tier API constraints with bounded tool calls and truncated search payloads.

## 🏗️ Architecture

The system is structured as a directed graph with the following nodes:

1. **Supervisor**: Routes tasks between agents based on the current state of the conversation and the gathered context.
2. **Research Agent**: Authorized to use web search tools. Gathers real-time constraints, seasonal weather, average costs, and popular attractions.
3. **Tools Node**: Executes the actual tool calls (e.g., Tavily web search, current date checking) and returns the data to the researcher.
4. **Itinerary Agent**: Consolidates the research data and the user's constraints to draft a comprehensive, customized day-by-day itinerary.

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- [uv](https://github.com/astral-sh/uv) (Extremely fast Python package installer and resolver)
- API Keys for [Groq](https://console.groq.com/) and [Tavily](https://tavily.com/)

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Divvyaj15/assignment1-travel-agent.git
   cd assignment1-travel-agent
   ```

2. Create a `.env` file in the root directory and add your API keys:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   LANGCHAIN_API_KEY=your_langsmith_api_key_here # Optional, for tracing
   LANGCHAIN_TRACING_V2=true                     # Optional, for tracing
   ```

3. Sync dependencies using `uv`:
   ```bash
   uv sync
   ```

### Usage

Start the interactive terminal application:

```bash
uv run main.py
```

**Example Prompt:**
> "Plan a 7-day trip to Tokyo in mid-October with budget around 1800 USD for 2 people. I like food and culture."

The system will start streaming logs of the agents coordinating, researching, and finally outputting a structured plan!

## 🛠️ Tech Stack

- **[LangGraph](https://python.langchain.com/v0.1/docs/langgraph/)**: Framework for building stateful, multi-actor applications with LLMs.
- **[LangChain](https://python.langchain.com/)**: Integration framework for tools and models.
- **[Groq](https://groq.com/)**: Extremely fast LLM inference.
- **[Tavily](https://tavily.com/)**: Search engine optimized for AI agents.
