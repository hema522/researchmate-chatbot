from config.config import get_settings

def search_web(query, max_results=5):
    """Use Tavily if configured; otherwise use DuckDuckGo search."""
    settings = get_settings()
    if settings["tavily_api_key"]:
        try:
            from tavily import TavilyClient
            client = TavilyClient(api_key=settings["tavily_api_key"])
            response = client.search(query=query, max_results=max_results, search_depth="basic")
            return [
                {
                    "title": item.get("title", "Web result"),
                    "url": item.get("url", ""),
                    "snippet": item.get("content", ""),
                }
                for item in response.get("results", [])
                if item.get("url")
            ]
        except Exception:
            # Fall back to DuckDuckGo if Tavily is temporarily unavailable.
            pass
    try:
        from ddgs import DDGS
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return [
            {
                "title": item.get("title", "Web result"),
                "url": item.get("href", ""),
                "snippet": item.get("body", ""),
            }
            for item in results if item.get("href")
        ]
    except Exception:
        return []
