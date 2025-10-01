"""
Research Assistant Tools - AI Agent Function Tools

This module provides specialized function tools for the Research Assistant system.
Each tool is designed to gather specific types of information through Serper API
integration, enabling comprehensive research across multiple domains and sources.

The tools are optimized for use with the OpenAI Agents SDK and provide structured
data output in JSON format for consistent processing by AI agents. All tools include
comprehensive error handling and logging for reliable operation.

Available Tools:
- search_web: General web search for comprehensive information gathering
- search_academic: Academic and scholarly sources search
- search_news: Recent news and current events research
- fact_check: Verification and cross-referencing of information
- deep_research: Multi-source comprehensive research on complex topics

Each tool returns structured JSON data with consistent error handling and status
reporting, enabling reliable integration with AI agent workflows.
"""

import json
import logging
import os

import yaml
from agents import function_tool
from dotenv import load_dotenv

from src.api.serper_client import SerperApiUtils

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()


# Load configuration
def load_config():
    """Load configuration from config.yaml file."""
    # Go up two levels from src/tools to reach project root, then into config
    config_path = os.path.join(
        os.path.dirname(__file__), "..", "..", "config", "config.yaml"
    )
    config_path = os.path.abspath(config_path)
    with open(config_path, "r") as file:
        return yaml.safe_load(file)


config = load_config()

# Initialize Serper API utilities
serper_key = os.getenv("SERPER_API_KEY")
if not serper_key:
    raise ValueError("SERPER_API_KEY environment variable is required")

json_indent = config.get("output", {}).get("json_indent", 2)
serper_utils = SerperApiUtils(serper_key)
logger.info("Using Serper API for search functionality")


@function_tool
def search_web(query: str, max_results: int) -> str:
    """
    Perform comprehensive web search for general information gathering.

    This tool conducts broad web searches to gather comprehensive information
    on any topic. It's ideal for general research, fact-finding, and building
    foundational knowledge on subjects.

    Args:
        query (str): The search query or research topic
        max_results (int): Maximum number of search results to return

    Returns:
        str: JSON string containing search results with titles, links, snippets, and sources

    """
    logger.info(f"Performing web search for: {query}")
    logger.info(f"Max results requested: {max_results}")

    try:
        search_results = serper_utils.google_search(query, max_results)

        if not search_results:
            logger.warning(f"No search results found for query: {query}")
            return json.dumps(
                {
                    "status": "success",
                    "query": query,
                    "results": [],
                    "message": "No results found for the given query",
                },
                indent=json_indent,
            )

        results_data = {
            "status": "success",
            "query": query,
            "results": [
                {
                    "title": result.title,
                    "link": result.link,
                    "snippet": result.snippet,
                    "source": result.source,
                    "rank": result.rank,
                }
                for result in search_results
            ],
            "total_results": len(search_results),
        }

        logger.info(f"Successfully retrieved {len(search_results)} web search results")
        return json.dumps(results_data, indent=json_indent)

    except Exception as e:
        error_msg = f"Error performing web search: {str(e)}"
        logger.error(error_msg)
        return json.dumps(
            {"status": "error", "query": query, "error": error_msg, "results": []},
            indent=json_indent,
        )


@function_tool
def search_academic(query: str, max_results: int) -> str:
    """
    Search for academic papers and scholarly sources using Google Scholar.

    This tool focuses on finding peer-reviewed academic papers, research studies,
    and scholarly articles. It's ideal for in-depth research requiring authoritative
    and credible academic sources.

    Args:
        query (str): The academic research query
        max_results (int): Maximum number of search results to return

    Returns:
        str: JSON string containing academic search results with citations and abstracts
    """
    logger.info(f"Performing academic search for: {query}")
    logger.info(f"Max academic results requested: {max_results}")

    try:
        # Use Google Scholar search for academic sources
        search_results = serper_utils.google_scholar_search(query, max_results)

        if not search_results:
            logger.warning(f"No academic results found for query: {query}")
            return json.dumps(
                {
                    "status": "success",
                    "query": query,
                    "results": [],
                    "message": "No academic results found for the given query",
                },
                indent=json_indent,
            )

        results_data = {
            "status": "success",
            "query": query,
            "search_type": "academic",
            "results": [
                {
                    "title": result.title,
                    "link": result.link,
                    "snippet": result.snippet,
                    "source": result.source,
                    "date": result.date,
                    "rank": result.rank,
                }
                for result in search_results
            ],
            "total_results": len(search_results),
        }

        logger.info(
            f"Successfully retrieved {len(search_results)} academic search results"
        )
        return json.dumps(results_data, indent=json_indent)

    except Exception as e:
        error_msg = f"Error performing academic search: {str(e)}"
        logger.error(error_msg)
        return json.dumps(
            {"status": "error", "query": query, "error": error_msg, "results": []},
            indent=json_indent,
        )


@function_tool
def search_news(query: str, max_results: int) -> str:
    """
    Search for recent news articles and current events information.

    This tool searches news sources for the latest information, current events,
    and recent developments related to the research topic. It's ideal for getting
    up-to-date information and current perspectives on any subject.

    Args:
        query (str): The news search query
        max_results (int): Maximum number of news results to return

    Returns:
        str: JSON string containing news search results with publication dates and sources

    """
    logger.info(f"Performing news search for: {query}")
    logger.info(f"Max news results requested: {max_results}")

    try:
        search_results = serper_utils.google_news_search(query, max_results)

        if not search_results:
            logger.warning(f"No news results found for query: {query}")
            return json.dumps(
                {
                    "status": "success",
                    "query": query,
                    "results": [],
                    "message": "No recent news found for the given query",
                },
                indent=json_indent,
            )

        results_data = {
            "status": "success",
            "query": query,
            "search_type": "news",
            "results": [
                {
                    "title": result.title,
                    "link": result.link,
                    "snippet": result.snippet,
                    "source": result.source,
                    "date": result.date,
                    "rank": result.rank,
                }
                for result in search_results
            ],
            "total_results": len(search_results),
        }

        logger.info(f"Successfully retrieved {len(search_results)} news search results")
        return json.dumps(results_data, indent=json_indent)

    except Exception as e:
        error_msg = f"Error performing news search: {str(e)}"
        logger.error(error_msg)
        return json.dumps(
            {"status": "error", "query": query, "error": error_msg, "results": []},
            indent=json_indent,
        )
