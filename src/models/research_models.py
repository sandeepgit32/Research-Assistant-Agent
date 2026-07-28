"""
Research Assistant Data Models

This module defines the data structures used by the Research Assistant application.
It provides standardized models for search results, research reports, and other
data objects used throughout the research workflow.

Models:
- SearchResult: Structured search result data
- ResearchSection: Individual sections of a research report
- ResearchReport: Comprehensive research output format
- ResearchQuery: Input query validation and processing

"""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class SearchResult(BaseModel):
    """
    Structured representation of a search result from web search operations.

    This model standardizes search result data across different search engines
    and provides consistent data structure for research analysis workflows.

    Attributes:
        title (str): The title of the search result/webpage
        link (str): Direct URL to the search result
        snippet (str): Brief excerpt or description of the content
        source (Optional[str]): Source domain or publication name
        date (Optional[str]): Publication or last modified date if available
        rank (Optional[int]): Position in search results for relevance tracking
    """

    title: str = Field(
        ..., description="Title of the search result"
    )  # The ellipsis indicates that field is required. It has no default value.
    link: str = Field(..., description="URL of the search result")
    snippet: str = Field(..., description="Brief description or excerpt")
    source: Optional[str] = Field(None, description="Source publication or domain")
    date: Optional[str] = Field(
        None, description="Publication date in strictly YYYY-MM-DD format"
    )
    rank: Optional[int] = Field(None, description="Position in search results")

    # Additional fields for academic results
    citations: Optional[int] = Field(
        None, description="Number of citations (for academic papers)"
    )


class ResearchReport(BaseModel):
    """
    Comprehensive research report structure for Research Assistant output.

    This model defines the complete structure for research reports generated
    by the Research Assistant system. It provides organized, professional
    format suitable for business, academic, or personal research needs.

    Attributes:
        topic (str): Main research topic or query
        content (str): Detailed research content
        sources_used (List[str]): All sources referenced in research
        research_date (str): When the research was conducted
        research_depth (str): Level of research conducted ('Basic'/'Standard'/'Deep')
    """

    topic: str = Field(..., description="Research topic or query")
    content: str = Field(..., description="Detailed research content")
    sources_used: List[str] = Field(
        default_factory=list, description="All sources referenced in research"
    )
    research_date: str = Field(
        default_factory=datetime.now().strftime("%Y-%m-%d"),
        description="Research completion date in strictly YYYY-MM-DD format",
    )
    research_depth: str = Field(default="Standard", description="Research depth level")


# class ResearchQuery(BaseModel):
#     """
#     Structured input for research requests with validation and processing options.

#     Defines the parameters and options for research queries, ensuring consistent
#     input handling and validation across the Research Assistant system.

#     Attributes:
#         query (str): Main research question or topic
#         research_depth (str): Desired research depth (Basic/Standard/Deep)
#         focus_areas (List[str]): Specific areas to emphasize in research
#         max_results (int): Maximum number of search results per query
#         include_news (bool): Whether to include recent news in research
#         include_academic (bool): Whether to focus on academic sources
#         time_range (Optional[str]): Time range for search results e.g. "past year"
#     """

#     query: str = Field(..., description="Research question or topic")
#     research_depth: str = Field(
#         default="Standard",
#         description="Research depth level",
#         pattern="^(Basic|Standard|Deep)$",
#     )
#     focus_areas: List[str] = Field(
#         default_factory=list, description="Specific research focus areas"
#     )
#     max_results: int = Field(
#         default=15, ge=1, le=50, description="Maximum search results per query"
#     )
#     include_news: bool = Field(default=True, description="Include recent news sources")
#     include_academic: bool = Field(
#         default=False, description="Focus on academic sources"
#     )
#     time_range: Optional[str] = Field(None, description="Time range for search results")
