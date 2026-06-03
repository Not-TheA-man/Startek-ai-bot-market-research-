"""
Web Search Tool for Market Research Agent
"""
import requests
from typing import List, Dict
import logging
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


class WebSearchTool:
    """Tool for searching the web and retrieving market data"""

    def __init__(self):
        self.timeout = 10
        self.user_agent = (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) "
            "Gecko/20100101 Firefox/124.0"
        )

    def _bing_search(self, query: str, max_results: int) -> List[Dict[str, str]]:
        url = "https://www.bing.com/search"
        headers = {
            "User-Agent": self.user_agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        }
        params = {"q": query, "count": max_results}

        response = requests.get(url, params=params, headers=headers, timeout=self.timeout)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "lxml")

        results = []
        for result in soup.select("li.b_algo")[:max_results]:
            title_link = result.find("h2")
            if not title_link:
                continue
            anchor = title_link.find("a")
            if not anchor or not anchor.get("href"):
                continue

            snippet_tag = result.find("p")
            snippet = snippet_tag.get_text(strip=True) if snippet_tag else ""
            results.append({
                "title": anchor.get_text(strip=True),
                "snippet": snippet,
                "url": anchor["href"],
            })

        return results

    def search(self, query: str, max_results: int = 5) -> str:
        """
        Search the web for market information
        
        Args:
            query: Search query
            max_results: Maximum number of results to return
            
        Returns:
            Formatted search results
        """
        try:
            results = self._bing_search(query, max_results)
            if results:
                formatted_results = f"\nSearch Results for '{query}':\n"
                for i, result in enumerate(results, 1):
                    formatted_results += f"\n{i}. {result['title']}\n"
                    formatted_results += f"   {result['snippet'][:200]}...\n"
                    formatted_results += f"   URL: {result['url']}\n"
                return formatted_results

            logger.warning("Bing search returned no results, falling back to DuckDuckGo API")
        except Exception as e:
            logger.warning("Bing search failed: %s", str(e))

        try:
            url = "https://api.duckduckgo.com/"
            params = {
                "q": query,
                "format": "json",
                "no_redirect": 1,
                "no_html": 1,
                "t": "market_research_agent"
            }
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()

            results = []
            if data.get("AbstractText"):
                results.append({
                    "title": data.get("Heading", "Search Result"),
                    "snippet": data.get("AbstractText"),
                    "url": data.get("AbstractURL", "")
                })

            for topic in data.get("RelatedTopics", [])[:max_results]:
                if "Text" in topic:
                    results.append({
                        "title": topic.get("FirstURL", "").split("/")[-1],
                        "snippet": topic.get("Text", ""),
                        "url": topic.get("FirstURL", "")
                    })

            if results:
                formatted_results = f"\nSearch Results for '{query}':\n"
                for i, result in enumerate(results[:max_results], 1):
                    formatted_results += f"\n{i}. {result['title']}\n"
                    formatted_results += f"   {result['snippet'][:200]}...\n"
                    if result['url']:
                        formatted_results += f"   URL: {result['url']}\n"
                return formatted_results

            return f"No results found for query: {query}"
        except Exception as e:
            logger.error(f"Error in web search: {str(e)}")
            return f"Error searching web for '{query}': {str(e)}"

    def search_industry_trends(self, industry: str) -> str:
        """Search for current industry trends"""
        query = f"{industry} market trends 2026"
        return self.search(query)

    def search_competitor_analysis(self, competitor: str) -> str:
        """Search for competitor information"""
        query = f"{competitor} company market position strategy"
        return self.search(query)

    def search_market_size(self, market: str) -> str:
        """Search for market size and growth"""
        query = f"{market} market size 2026 growth forecast"
        return self.search(query)


# Initialize the tool
web_search_tool = WebSearchTool()
