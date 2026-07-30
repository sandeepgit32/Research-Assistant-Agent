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

## Multi-Agent Architecture

![Architecture](research_agent.drawio.png)

Based on the selected research depth, the system routes the request to the appropriate AI agent. Each agent has access only to the tools required for its task, ensuring efficient and focused research. After the information is gathered, it is passed to the Proof Reader Agent, which reviews the content, improves clarity, and generates a well-structured research report with citations.

- **Basic Research Agent** – Searches the web only.
- **Standard Research Agent** – Searches the web and news sources.
- **Deep Research Agent** – Searches the web, news, and academic literature.
- **Proof Reader Agent** – Reviews the collected information, improves readability, and produces the final research report with citations.

## Screenshot

![Screenshot-1](Screenshot-1.png)

![Screenshot-2](Screenshot-2.png)

![Screenshot-3](Screenshot-3.png)