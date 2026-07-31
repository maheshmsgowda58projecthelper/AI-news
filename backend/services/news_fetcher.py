"""
Fetch latest AI and Technology news using Tavily.
"""

from tavily import TavilyClient

from backend.config import (
    TAVILY_API_KEY,
    DEFAULT_NEWS_TOPIC,
    DEFAULT_MAX_RESULTS,
)
from backend.utilities.logger import (
    logger,
)

class NewsFetcher:
    """
    Handles fetching AI & Tech news.
    """

    def __init__(self):
        self.client = TavilyClient(api_key=TAVILY_API_KEY)

    def fetch_news(
        self,
        topic=DEFAULT_NEWS_TOPIC,
        max_results=DEFAULT_MAX_RESULTS,
    ):
        """
        Fetch latest news from Tavily.
        """
        try:
            
            logger.info(
                f"Fetching {max_results} '{topic}' news articles."
            )
            
            response = self.client.search(
                query=f"Latest {topic} News",
                topic="news",
                max_results=max_results,
                search_depth="advanced",
            )

            results = response.get(
                "results",
                [],
            )

            if not isinstance(
                results,
                list,
            ):

                logger.error(
                    "Invalid Tavily response."
                )

                return []
            
            valid_results = [
                article
                for article in results
                if isinstance(article, dict)
            ]
            
            logger.info(
                f"Fetched {len(valid_results)} news articles."
            )

            return valid_results
        except Exception:
            logger.exception(
                "Failed to fetch news."
            )
            return []