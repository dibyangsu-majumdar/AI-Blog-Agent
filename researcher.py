import os
from tavily import TavilyClient

def get_research(topic):
    """
    Fetches real-time, AI-optimized research data using Tavily.
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key or api_key == "your_tavily_api_key_here":
        return "Error: TAVILY_API_KEY is not set. Please add it to your .env file."

    try:
        tavily = TavilyClient(api_key=api_key)
        
        # Perform an advanced search for high-quality snippets
        response = tavily.search(query=topic, search_depth="advanced", max_results=5)
        
        # Extract and combine the context/snippets
        research_context = ""
        for i, result in enumerate(response['results']):
            title = result.get('title', 'Unknown Source')
            content = result.get('content', '')
            url = result.get('url', '#')
            research_context += f"Source {i+1} [{title}]({url}):\n{content}\n\n"
            
        if not research_context:
            return "No research results found for this topic via Tavily."
            
        return research_context

    except Exception as e:
        return f"Research error (Tavily): {e}"
