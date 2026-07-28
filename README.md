# 🔍 AI Research Assistant

## Overview

A research automation tool powered by AWS Bedrock and the Serper API that automates the research process on a given topic and generates a well-structured research report with citations. The user can enter a research question and select a research depth:

- **Basic**: Quick web search overview using authoritative sources
- **Standard**: Comprehensive analysis with web search and current events  
- **Deep**: Extensive multi-source research with web, news, and academic sources

## Technology Stack

- **AI Framework**: OpenAI Agents SDK with AWS Bedrock (Nova Pro)
- **Search API**: Serper API (Google Search, Scholar, News)
- **Web Interface**: Gradio 5.0+

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Research-Agent-Serper-API
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Environment Configuration

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` with your API key:

```env
SERPER_API_KEY=your-actual-serper-key-here
```

## Launch the Application

```bash
python main.py
```

The application will be available at: `http://localhost:7860`

## Project Structure

```
Research-Agent-Serper-API/
├── main.py                     # Main application entry point
├── README.md                   # Project documentation
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .env                       # Your API keys (create from example)
├── config/
│   └── config.yaml            # Application configuration
├── src/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── research_assistant.py    # Multi-agent research orchestration
│   ├── api/
│   │   ├── __init__.py
│   │   └── serper_client.py         # Serper API integration
│   ├── models/
│   │   ├── __init__.py
│   │   └── research_models.py       # Pydantic data models
│   ├── tools/
│   │   ├── __init__.py
│   │   └── research_tools.py        # Research function tools
│   └── ui/
│       ├── __init__.py
│       └── app.py                   # Gradio web interface
```

## Multi-Agent Architecture

Based on the selected research depth, the system routes the request to the appropriate AI agent. Each agent has access only to the tools required for its task, ensuring efficient and focused research. After the information is gathered, it is passed to the Proof Reader Agent, which reviews the content, improves clarity, and generates a well-structured research report with citations.

- **Basic Research Agent** – Searches the web only.
- **Standard Research Agent** – Searches the web and news sources.
- **Deep Research Agent** – Searches the web, news, and academic literature.
- **Proof Reader Agent** – Reviews the collected information, improves readability, and produces the final research report with citations.