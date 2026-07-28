"""
Research Assistant Web Application using Gradio.
"""

import logging

import gradio as gr
import nest_asyncio

from src.agents.research_assistant import conduct_research

# Enable nested event loops for Gradio compatibility. It allows an event loop
# to be started even if another event loop is already running.
nest_asyncio.apply()

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def format_research_report(report):
    """Format research report for display."""
    if not report:
        return "No research results available.", "No metadata available."

    main_content = f"""
# Research Report: {report.topic}

{report.content}
"""

    # Format sources list
    sources_list = "\n".join(
        [f"{i + 1}. {source}" for i, source in enumerate(report.sources_used)]
    )

    metadata = f"""
### 📊 Research Metadata

**Research Date:** {report.research_date}

**Research Depth:** {report.research_depth}

**Total Sources:** {len(report.sources_used)}

### 📚 Sources Used

{sources_list}
"""
    return main_content, metadata


async def run_research(query, research_depth, focus_areas_text):
    """Execute research request."""
    logger.info(f"Query: {query}")
    logger.info(f"Research Depth: {research_depth}")
    logger.info(f"Focus Areas Text: {focus_areas_text}")

    if not query or not query.strip():
        logger.warning("Empty query received")
        return "Please enter a research topic."

    try:
        focus_areas = None
        if focus_areas_text and focus_areas_text.strip():
            focus_areas = [
                area.strip() for area in focus_areas_text.split(",") if area.strip()
            ]
            logger.info(f"Parsed focus areas: {focus_areas}")

        logger.info("Calling conduct_research...")
        report = await conduct_research(
            query=query.strip(), research_depth=research_depth, focus_areas=focus_areas
        )

        logger.info(f"Research completed. Report type: {type(report)}")
        logger.info(f"Report topic: {report.topic}")
        logger.info(f"Report content: {report.content[:200]}...")  # Log first 200 chars

        formatted_output = format_research_report(report)
        logger.info(f"Formatted output: {formatted_output}")
        return formatted_output

    except Exception as e:
        error_msg = f"Research failed: {str(e)}"
        logger.error(f"Research error for query '{query}': {error_msg}")
        logger.error(f"Exception type: {type(e)}")
        logger.error(f"Exception details: {e}")
        import traceback

        logger.error(f"Traceback: {traceback.format_exc()}")
        return f"## Research Error\n\nUnable to complete research for: **{query}**\n\nError: {error_msg}"


def create_interface():
    """Create Gradio interface."""
    with gr.Blocks(title="AI Research Assistant", theme=gr.themes.Soft()) as interface:
        gr.HTML("""
        <div style="text-align: center; background: #667eea; color: white; padding: 20px; border-radius: 10px;">
            <h1>🔍 AI Research Assistant</h1>
            <p>Comprehensive research using specialized AI agents and multiple sources</p>
        </div>
        """)

        with gr.Row():
            with gr.Column(scale=2):
                query_input = gr.Textbox(
                    label="Research Topic",
                    placeholder="Enter your research topic...",
                    lines=3,
                )

                with gr.Row():
                    research_depth = gr.Radio(
                        choices=["Basic", "Standard", "Deep"],
                        value="Basic",
                        label="Research Depth",
                        interactive=True,
                        container=False,
                    )

                focus_areas = gr.Textbox(
                    label="Focus Areas (Optional)",
                    placeholder="Comma-separated areas to emphasize",
                    lines=2,
                    visible=False,  # Initially hidden
                )

                research_btn = gr.Button("🔍 Start Research", variant="primary")

            with gr.Column(scale=1):
                gr.Markdown("""
                ### Research Workflow
                
                **🌐 Basic Research**
                - Basic Research Agent → Proof Reader
                - Tools: Web search only
                - Quick, foundational research

                **📚 Standard Research**
                - Standard Research Agent → Proof Reader
                - Tools: Web search + News
                - Comprehensive analysis with current events
                            
                **📰 Deep Research**
                - Deep Research Agent → Proof Reader
                - Tools: Web search + News + Academic
                - Exhaustive multi-source research with scholarly sources
                
                ### Example
                
                **Topic:** "Latest developments in renewable energy"
                
                **Focus Areas:** "solar panels, wind power, battery storage"
                """)

        # Research Results Output
        gr.Markdown("### 📋 Research Results")
        with gr.Row():
            with gr.Column(scale=2):
                summary_output = gr.Markdown("Research results will appear here.")
            with gr.Column(scale=1):
                metadata_output = gr.Markdown("Metadata will appear here.")

        # Function to toggle focus areas visibility based on research depth
        def toggle_focus_areas(depth):
            return gr.update(visible=(depth == "Deep"))

        # Connect the research depth dropdown to the focus areas visibility
        research_depth.change(
            fn=toggle_focus_areas, inputs=[research_depth], outputs=[focus_areas]
        )

        research_btn.click(
            fn=run_research,
            inputs=[query_input, research_depth, focus_areas],
            outputs=[summary_output, metadata_output],
        )

    return interface


# Entry point moved to main.py in project root
