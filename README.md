# 🔍 AI Research Assistant

A comprehensive research automation tool powered by AWS Bedrock and Serper API. This intelligent system uses a hierarchical multi-agent approach with specialized tool access to conduct thorough research including web search, academic sources, news analysis, and fact-checking across any topic or domain.

## 🌟 Features

### Core Capabilities

- **🌐 Web Search**: Comprehensive information gathering from web sources
- **📚 Academic Research**: Access to scholarly articles and research papers  
- **📰 News Analysis**: Current events and recent developments tracking
- **✅ Fact Checking**: Information verification and cross-referencing
- **🤖 Multi-Agent System**: Specialized AI agents for different research domains
- **🌐 Web Interface**: Professional Gradio-based UI for easy interaction

### Research Depth Levels

- **Basic**: Quick overview with web search and fact-checking
- **Standard**: Comprehensive analysis with current events  
- **Deep**: Extensive multi-source research with academic sources

### Output Formats

- **Executive Summary**: Complete research findings and analysis
- **Key Insights**: Major discoveries and important points
- **Recommendations**: Actionable suggestions based on research

## 🛠️ Technology Stack

- **AI Framework**: OpenAI Agents SDK with AWS Bedrock (Nova Pro)
- **Search API**: Serper API (Google Search, Scholar, News)
- **Web Interface**: Gradio 5.0+
- **Data Validation**: Pydantic 2.0+
- **Environment Management**: python-dotenv
- **Async Processing**: asyncio, nest-asyncio

## 📋 Prerequisites

- Python 3.8+
- AWS Bedrock access (Nova Pro model)  
- Serper API key
- **Graphviz** (for visualization graph generation)
- Internet connection for real-time data

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Research-Agent-Serper-API
```

### 2. Create Virtual Environment

```bash
python -m venv llm_venv
source llm_venv/bin/activate  # On Windows: llm_venv\Scripts\activate
```

### 3. Install System Dependencies

**Install Graphviz** (required for agent visualization):

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install -y graphviz
```

**Linux (CentOS/RHEL/Fedora):**
```bash
sudo yum install graphviz  # CentOS/RHEL
# or
sudo dnf install graphviz  # Fedora
```

**macOS:**
```bash
brew install graphviz
```

**Windows:**
1. Download Graphviz from: https://graphviz.org/download/
2. Install the executable and add to PATH
3. Or use Chocolatey: `choco install graphviz`

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Environment Configuration

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` with your API keys:

```env
OPENAI_API_KEY=sk-your-actual-openai-key-here
SERPER_API_KEY=your-actual-serper-key-here
```

## 🎯 Usage

### Launch the Application

```bash
python main.py
```

The application will be available at: `http://localhost:7860`

### Using the Web Interface

1. **Enter Research Query**: Describe the topic you want to research  
   - Examples: "artificial intelligence ethics", "renewable energy developments", "quantum computing advances", "climate change impacts"

2. **Select Research Depth**:
   - **Basic**: Web search + fact-checking
   - **Standard**: Web search + fact-checking + news analysis
   - **Deep**: Full workflow including academic research

3. **Choose Focus Areas** (for Deep research):
   - Specific topics to emphasize across all research agents

4. **Review Results**: 
   - **Executive Summary**: Comprehensive report synthesized by Research Coordinator from all participating agents

### Programmatic Usage

```python
from src.agents.research_assistant import conduct_research
import asyncio

async def main():
    # Basic research
    result = await conduct_research(
        query="artificial intelligence ethics",
        research_depth="Basic"
    )
    
    # Deep research with focus areas
    result = await conduct_research(
        query="renewable energy developments",
        research_depth="Deep",
        focus_areas=["solar panels", "wind power", "battery storage"]
    )
    
    print(result.executive_summary)

asyncio.run(main())
```

## 📁 Project Structure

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

## 🏗️ Architecture Overview

### Hierarchical Multi-Agent Workflow

The system implements a sequential research workflow where each agent has specialized tool access:

#### Agent Tool Specialization

```
Research Coordinator    → Tools: [search_web]
Information Gatherer    → Tools: [fact_check, deep_research]  
News Analyst           → Tools: [search_news]
Academic Researcher    → Tools: [search_academic]
```

#### Research Workflows by Depth

**Basic Research Flow:**
```
1. Research Coordinator (search_web) 
   ↓ 
2. Information Gatherer (fact_check)
   ↓
3. Coordinator synthesizes final report
```

**Standard Research Flow:**
```
1. Research Coordinator (search_web)
   ↓
2. Information Gatherer (fact_check) 
   ↓
3. News Analyst (search_news)
   ↓
4. Coordinator synthesizes final report
```

**Deep Research Flow:**
```
1. Research Coordinator (search_web)
   ↓
2. Information Gatherer (fact_check + deep_research)
   ↓  
3. News Analyst (search_news)
   ↓
4. Academic Researcher (search_academic)
   ↓
5. Coordinator synthesizes final report
```

### Key Principles

- **Sequential Execution**: Agents work in defined order for optimal information building
- **Tool Specialization**: Each agent restricted to their domain-specific tools
- **Fresh Query Access**: All agents receive the original query independently  
- **Coordinator Synthesis**: Final results integrated by Research Coordinator

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for AI agents | ✅ Yes |
| `SERPER_API_KEY` | Serper API key for search functionality | ✅ Yes |

### Configuration File

The `config/config.yaml` file contains:

- **Search Limits**: Different limits for basic, standard, and deep research
- **Model Configuration**: AWS Bedrock model settings (default: `amazon.nova-pro-v1:0`)
- **Logging Configuration**: Adjustable logging levels
- **Output Formatting**: JSON formatting preferences

### Hierarchical Agent System

The system uses specialized agents with restricted tool access:

- **Research Coordinator**: 
  - **Tools**: `search_web` only
  - **Role**: Initiates research, orchestrates workflow, synthesizes final results

- **Information Gatherer**: 
  - **Tools**: `fact_check`, `deep_research` 
  - **Role**: Information verification and comprehensive analysis

- **News Analyst**: 
  - **Tools**: `search_news` only
  - **Role**: Current events and recent developments specialist

- **Academic Researcher**: 
  - **Tools**: `search_academic` only  
  - **Role**: Scholarly sources and research papers specialist

## 📊 API Integration

### Serper API Services Used

- **Google Search**: General web research and information gathering
- **Google Scholar**: Academic and research paper analysis
- **Google News**: Current events and recent developments

### Data Processing

- Real-time search result processing
- Structured data extraction and validation
- Multi-source information synthesis
- Comprehensive fact-checking and verification

## 🛡️ Security & Best Practices

- Environment variables for sensitive API keys
- Input validation using Pydantic models
- Error handling and logging throughout the application
- Rate limiting considerations for API calls
- Ethical research practices and guardrails

## 🐛 Troubleshooting

### Common Issues

1. **Missing API Keys**
   ```
   Error: OPENAI_API_KEY not found
   ```
   **Solution**: Ensure your `.env` file contains valid API keys

2. **Import Errors**
   ```
   ModuleNotFoundError: No module named 'agents'
   ```
   **Solution**: Install missing dependencies: `pip install openai-agents`

3. **Search Failures**
   ```
   Serper API search error
   ```
   **Solution**: Check Serper API key validity and quota limits

4. **Graphviz Visualization Error**
   ```
   Error: failed to execute PosixPath('dot'), make sure the Graphviz executables are on your systems' PATH
   ```
   **Solution**: 
   - **Linux**: `sudo apt install graphviz` (Ubuntu/Debian) or `sudo yum install graphviz` (CentOS/RHEL)
   - **macOS**: `brew install graphviz`
   - **Windows**: Download from https://graphviz.org/download/ and add to PATH
   - Verify installation: `dot -V`

### Debug Mode

Enable debug logging by setting:
```python
logging.basicConfig(level=logging.DEBUG)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔗 Resources

- [OpenAI Agents SDK Documentation](https://platform.openai.com/docs)
- [Serper API Documentation](https://serper.dev/docs)
- [Gradio Documentation](https://gradio.app/docs/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

## 💬 Support

For questions, issues, or contributions, please:
- Open an issue on GitHub
- Check the troubleshooting section
- Review the documentation

---

**Built with ❤️ for intelligent research automation**