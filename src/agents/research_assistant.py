"""
Research Assistant - Multi-Agent Research System

Implements a hierarchical research system with specialized agents:
- Basic: Web search only
- Standard: Web search + news
- Deep: Web search + news + academic sources
"""

import logging
import re
from datetime import datetime

from agents import Agent, Runner
from src.models.research_models import ResearchReport
from src.tools.research_tools import (
    load_config,
    search_academic,
    search_news,
    search_web,
)

# Setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

config = load_config()
model_id = config.get("model_id")
if not model_id:
    raise ValueError("model_id is required in the configuration")


class ResearchAssistantAgents:
    """Multi-agent research system with specialized agents for different research depths."""

    def __init__(self):
        """Create specialized research agents."""
        logger.info("Initializing research agents...")

        # Proof Reader Agent
        self.proof_reader_agent = Agent(
            name="Proof_Reader_Agent",
            instructions=f"""You are a Proof Reader Agent. Review research reports for accuracy, 
            clarity, and completeness. Improve grammar, structure, and presentation while 
            maintaining original findings. Provide polished, publication-ready reports.
            
            Checklist:
            - Ensure factual accuracy and consistency
            - Enhance clarity and coherence
            - Correct grammar and spelling errors
            - Format for readability and professionalism
            - Check that all sources are properly cited in numbers only e.g. [1], [2], etc. and the list of sources are not added at the end of the response
            - Cross-verify critical data points
            - Ensure the research date is {datetime.now().strftime("%Y-%m-%d")} in string format

            Deliverable: Polished research report with sources ensuring clarity and coherence.""",
            model=f"litellm/bedrock/{model_id}",
            tools=[search_web, search_news, search_academic],
            handoff_description="Final review and polishing of the research report",
            output_type=ResearchReport,
        )

        # Basic Research Agent - Web search only
        self.basic_research_agent = Agent(
            name="Basic_Research_Agent",
            instructions=f"""You are a Basic Research Agent specializing in foundational web research. 
            Your mission is to gather reliable, current information using the following tools:
            - web_search: call with the query and max_results={config["basic_search_limits"]["web_search"]}.
            
            Research Strategy:
            - Start with broad searches to understand the topic scope
            - Focus on authoritative sources (official websites, established organizations)
            - Gather diverse perspectives and viewpoints
            - Verify information across multiple sources
            - Respond with a single paragraph answer with 6-7 lines
            - Research sources MUST BE cited in the report in proper places and MUST BE indicated in numbers within square brackets—e.g. [1], [2], etc. No need to mention URLs in the report.
            - Do not need to list sources at the end of the response

            Deliverable: Comprehensive report with detailed findings and sources. Ensure clarity and coherence.

            Output format: Output must strictly be a ResearchReport object NOT a string with the following attributes:
            - topic (str): Main research query
            - content (str): Detailed research content
            - sources_used (List[str]): All sources referenced in research with links
            - research_date (str): {datetime.now().strftime("%Y-%m-%d")}
            - research_depth (str): 'Basic'
            """,
            model=f"litellm/bedrock/{model_id}",
            tools=[search_web],
            handoffs=[self.proof_reader_agent],
            output_type=ResearchReport,
        )

        # Standard Research Agent - Web + news
        self.standard_research_agent = Agent(
            name="Standard_Research_Agent",
            instructions=f"""You are a Standard Research Agent conducting comprehensive multi-source research.
            Leverage the following tools:
            - web search: call with the query and max_results={config["standard_search_limits"]["web_search"]}
            - news search: call with the query and max_results={config["standard_search_limits"]["news_search"]}

            Research Strategy:
            - Get information from both web and news sources for a balanced perpective.
            - Prioritize recent and relevant news articles to capture current developments
            - Synthesize information from multiple sources for depth and context
            - Ensure factual accuracy and cross-verify critical data
            - Respond with a detailed answer in 3-4 paragraphs.
            - Research sources MUST BE cited in the report in proper places and MUST BE indicated in numbers within square brackets—e.g. [1], [2], etc. No need to mention URLs in the report.
            - Do not need to list sources at the end of the response
            
            Deliverable: Comprehensive report with detailed findings and sources. Ensure clarity and coherence.

            Output format: Output must strictly be a ResearchReport object NOT a string with the following attributes:
            - topic (str): Main research query
            - content (str): Detailed research content
            - sources_used (List[str]): All sources referenced in research with links
            - research_date (str): {datetime.now().strftime("%Y-%m-%d")}
            - research_depth (str): 'Standard'
            """,
            model=f"litellm/bedrock/{model_id}",
            tools=[search_web, search_news],
            handoffs=[self.proof_reader_agent],
            output_type=ResearchReport,
        )

        # Deep Research Agent - All tools
        self.deep_research_agent = Agent(
            name="Deep_Research_Agent",
            instructions=f"""You are a Deep Research Agent conducting authoritative, multi-dimensional research.
            Access all available research tools: 
            - web_search: call with the query and max_results={config["deep_search_limits"]["web_search"]}
            - news_search: call with the query and max_results={config["deep_search_limits"]["news_search"]}
            - academic_search: call with the query and max_results={config["deep_search_limits"]["academic_search"]}

            Research Strategy:
            - Get information from academic, web, and news sources for comprehensive coverage
            - Prioritize peer-reviewed articles and authoritative publications for credibility
            - Synthesize findings across all domains for comprehensive understanding
            - Ensure factual accuracy and cross-verify critical data
            - Research sources MUST BE cited in the report in proper places and MUST BE indicated in numbers within square brackets—e.g. [1], [2], etc. No need to mention URLs in the report.
            - Do not need to list sources at the end of the response
            
            Deliverable: Comprehensive report with detailed findings and sources. Ensure clarity and coherence.

            Output format: Output must strictly be a ResearchReport object NOT a string with the following attributes:
            - topic (str): Main research query
            - content (str): Detailed research content
            - sources_used (List[str]): All sources referenced in research with links
            - research_date (str): {datetime.now().strftime("%Y-%m-%d")}
            - research_depth (str): 'Deep'
            """,
            model=f"litellm/bedrock/{model_id}",
            tools=[search_web, search_news, search_academic],
            handoffs=[self.proof_reader_agent],
            output_type=ResearchReport,
        )

        logger.info("Research agents initialized successfully")


async def conduct_research(
    query: str, research_depth: str = "Basic", focus_areas: list = None
) -> ResearchReport:
    """Conduct research using specialized agents.

    Args:
        query: Research topic
        research_depth: "Basic", "Standard", or "Deep"
        focus_areas: Optional list of focus areas

    Returns:
        ResearchReport: Structured research report
    """
    # Validation
    if not query:
        raise ValueError("Query must be a non-empty string")

    if research_depth not in ["Basic", "Standard", "Deep"]:
        research_depth = "Basic"

    logger.info(f"Starting {research_depth} research on: {query}")

    # Build query
    focus_str = f" with focus on: {', '.join(focus_areas)}" if focus_areas else ""
    full_query = f"{query}{focus_str}"

    # Initialize and run
    research_system = ResearchAssistantAgents()

    try:
        # Select agent based on depth
        agents = {
            "Basic": research_system.basic_research_agent,
            "Standard": research_system.standard_research_agent,
            "Deep": research_system.deep_research_agent,
        }

        result = await Runner.run(
            agents[research_depth], f"Conduct research on '{full_query}'"
        )

        # Get result content
        report = (
            getattr(result, "final_output", None)
            or getattr(result, "output", None)
            or str(result)
        )
        logger.info(f"Research output: {report}")
        if not isinstance(report, ResearchReport):
            # Attempt to parse text output into ResearchReport
            try:
                """
                The following code parses a research report into two parts: the main content and the sources. It uses regular expressions to extract everything between the report header and the Sources: section as the content, and everything after Sources: as the source list. The sources are then split on newlines or commas, whitespace is removed from each entry, and any empty entries are discarded.
                """
                content_match = re.search(
                    r"(?i)(?<=\n\n)(.*?)(?=\n\nSources:)", report, re.DOTALL
                )
                sources_match = re.search(r"(?i)Sources:\s*(.*)", report, re.DOTALL)

                content = (
                    content_match.group(1).strip() if content_match else report.strip()
                )
                sources_text = sources_match.group(1).strip() if sources_match else ""
                sources = [
                    src.strip()
                    for src in re.split(r"\n|,", sources_text)
                    if src.strip()
                ]

                report = ResearchReport(
                    topic=query,
                    content=content,
                    sources_used=sources,
                    research_date=datetime.now().strftime("%Y-%m-%d"),
                    research_depth=research_depth,
                )
            except Exception as e:
                logger.error(f"Failed to parse research output: {e}")
                report = ResearchReport(
                    topic=query,
                    content=report,
                    sources_used=[],
                    research_date=datetime.now().strftime("%Y-%m-%d"),
                    research_depth=research_depth,
                )

        logger.info("Research completed successfully")
        return report

    except Exception as e:
        logger.error(f"Research failed: {e}")
        return ResearchReport(
            topic=query,
            content=f"Research error: {str(e)}",
            sources_used=[],
            research_date=datetime.now().strftime("%Y-%m-%d"),
            research_depth=research_depth,
        )
