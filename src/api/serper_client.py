"""
Serper API Utilities for Research Applications

This module provides Serper API integration as an alternative to SerpApi for research applications.
Serper API (serper.dev) offers a different approach to Google Search with potentially better pricing
and different rate limits.

The SerperApiUtils class handles search query execution, result parsing,
data structuring, and error management. Results are returned as structured SearchResult
objects for consistent processing across the research workflow.

"""

import logging
from typing import List
from urllib.parse import urlparse

import requests

from src.models.research_models import SearchResult

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class SerperApiUtils:
    """
    Serper API integration for comprehensive research and information gathering.

    This class provides an interface to Google's search services through
    Serper API (serper.dev), enabling automated research with
    structured data extraction and error handling.

    Attributes:
        api_key (str): Serper API key for authentication
        base_url (str): Base URL for Serper API

    Raises:
        ValueError: If API key is not provided during initialization
    """

    def __init__(self, api_key: str):
        """
        Initialize SerperApiUtils with API key.

        Args:
            api_key (str): Valid Serper API key for authentication

        Raises:
            ValueError: If api_key is None or empty string
        """
        self.api_key = api_key
        self.base_url = "https://google.serper.dev"
        if not api_key:
            raise ValueError("Serper API key is required")

    def send_post_request(self, endpoint: str, payload: dict) -> dict:
        """
        Send a POST request to the Serper API.

        Args:
            endpoint (str): API endpoint (e.g., "/search", "/news")
            payload (dict): JSON payload for the POST request
        Returns:
            dict: JSON response from the API or empty dict on failure
        """
        try:
            url = f"{self.base_url}{endpoint}"
            headers = {"X-API-KEY": self.api_key, "Content-Type": "application/json"}

            response = requests.post(url, json=payload, headers=headers, timeout=30)

            if response.status_code != 200:
                logger.error(
                    f"Serper API error: {response.status_code} - {response.text}"
                )
                return {}

            return response.json()

        except Exception as e:
            logger.error(f"Serper API unexpected error: {e}")
            return {}

    def _extract_domain(self, url: str) -> str:
        """
        Extract domain name from URL for source attribution.

        Args:
            url (str): Full URL

        Returns:
            str: Domain name or empty string if extraction fails
        """
        try:
            parsed = urlparse(url)
            return parsed.netloc if parsed.netloc else ""
        except Exception as e:
            logger.error(f"Error extracting domain from URL: {e}")
            return ""

    def google_search(
        self, query: str, num_results: int = 10, **kwargs
    ) -> List[SearchResult]:
        """
        Perform Google search with structured results extraction using Serper API.

        Executes a Google search query through Serper API and returns structured
        search results as SearchResult objects. Handles organic search results
        and extracts key information including titles, URLs, snippets, and positions.

        Args:
            query (str): The search query string to execute
            num_results (int, optional): Maximum number of results to return.
                                       Defaults to 10.
            **kwargs: Additional parameters (e.g., location, country)

        Returns:
            List[SearchResult]: List of structured search results. Returns empty
                               list if search fails or no results found.
        """
        payload = {
            "q": query,
            "num": min(num_results, 100),  # Serper API max is 100
        }

        # Add any additional parameters
        payload.update(kwargs)

        results = self.send_post_request("/search", payload)
        search_results = []

        # Extract organic results
        organic_results = results.get("organic", [])

        for idx, result in enumerate(organic_results[:num_results]):
            search_results.append(
                SearchResult(
                    title=result.get("title", ""),
                    link=result.get("link", ""),
                    snippet=result.get("snippet", ""),
                    source=self._extract_domain(result.get("link", "")),
                    rank=idx + 1,
                )
            )

        logger.info(
            f"Serper API returned {len(search_results)} results for query: {query}"
        )
        return search_results

    def google_news_search(
        self, query: str, num_results: int = 10, **kwargs
    ) -> List[SearchResult]:
        """
        Search for news articles using Serper API News search.

        Args:
            query (str): The news search query
            num_results (int): Maximum number of news results to return
            **kwargs: Additional parameters

        Returns:
            List[SearchResult]: List of news search results
        """
        payload = {
            "q": query,
            "num": min(num_results, 100),
        }

        payload.update(kwargs)

        results = self.send_post_request("/news", payload)
        search_results = []

        # Extract news results
        news_results = results.get("news", [])

        for idx, result in enumerate(news_results[:num_results]):
            # Ensure date is always a string
            date_value = result.get("date", "")
            date_str = str(date_value) if date_value else ""

            search_results.append(
                SearchResult(
                    title=result.get("title", ""),
                    link=result.get("link", ""),
                    snippet=result.get("snippet", ""),
                    source=result.get("source", ""),
                    date=date_str,
                    rank=idx + 1,
                )
            )

        logger.info(
            f"Serper News API returned {len(search_results)} news results for query: {query}"
        )
        return search_results

    def google_scholar_search(
        self, query: str, num_results: int = 8, **kwargs
    ) -> List[SearchResult]:
        """
        Search for academic papers using Serper API Scholar search.

        Args:
            query (str): The academic search query
            num_results (int): Maximum number of academic results to return
            **kwargs: Additional parameters

        Returns:
            List[SearchResult]: List of academic search results
        """
        payload = {
            "q": query,
            "num": min(num_results, 20),  # Scholar typically has lower limits
        }

        payload.update(kwargs)

        results = self.send_post_request("/scholar", payload)
        search_results = []

        # Extract scholar results
        scholar_results = results.get("organic", [])

        for idx, result in enumerate(scholar_results[:num_results]):
            # Convert year to string since it might be an integer
            year_value = result.get("year", "")
            date_str = str(year_value) if year_value else ""

            search_results.append(
                SearchResult(
                    title=result.get("title", ""),
                    link=result.get("link", ""),
                    snippet=result.get("snippet", ""),
                    source=result.get("publication", "Academic Source"),
                    date=date_str,
                    rank=idx + 1,
                )
            )

        logger.info(
            f"Serper Scholar API returned {len(search_results)} results for query: {query}"
        )
        return search_results
