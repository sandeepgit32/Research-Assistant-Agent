# 🔍 AI Research Assistant

A comprehensive research automation tool powered by AWS Bedrock and Serper API. This intelligent system uses a hierarchical multi-agent approach with specialized tool access to conduct thorough research including web search, academic sources, and news analysis across any topic or domain.

## 🌟 Features

### Core Capabilities

- **🌐 Web Search**: Comprehensive information gathering from web sources
- **📚 Academic Research**: Access to scholarly articles and research papers  
- **📰 News Analysis**: Current events and recent developments tracking
- **🤖 Multi-Agent System**: Specialized AI agents for different research domains
- **🌐 Web Interface**: Professional Gradio-based UI for easy interaction

### Research Depth Levels

- **Basic**: Quick web search overview using authoritative sources
- **Standard**: Comprehensive analysis with web search and current events  
- **Deep**: Extensive multi-source research with web, news, and academic sources

### Output Formats

- **Research Report**: Complete research findings with structured analysis
- **Source Citations**: All sources properly referenced and numbered
- **Metadata**: Research date, depth level, and total sources used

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

Edit `.env` with your API key:

```env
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
   - **Basic**: Web search only
   - **Standard**: Web search + news analysis
   - **Deep**: Web search + news analysis + academic research

3. **Choose Focus Areas** (for Deep research):
   - Specific topics to emphasize across all research agents

4. **Review Results**: 
   - **Research Report**: Comprehensive analysis reviewed and polished by Proof Reader Agent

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
Basic Research Agent    → Tools: [search_web]
Standard Research Agent → Tools: [search_web, search_news]  
Deep Research Agent     → Tools: [search_web, search_news, search_academic]
Proof Reader Agent      → Tools: [search_web, search_news, search_academic]
```

#### Research Workflows by Depth

**Basic Research Flow:**
```
1. Basic Research Agent (search_web) 
   ↓ 
2. Proof Reader Agent (quality review)
   ↓
3. Final polished report
```

**Standard Research Flow:**
```
1. Standard Research Agent (search_web + search_news)
   ↓
2. Proof Reader Agent (quality review)
   ↓
3. Final polished report
```

**Deep Research Flow:**
```
1. Deep Research Agent (search_web + search_news + search_academic)
   ↓
2. Proof Reader Agent (quality review)
   ↓
3. Final polished report
```

### Key Principles

- **Depth-Based Tool Access**: Agents have access to different tool combinations based on research depth
- **Quality Assurance**: All reports reviewed by Proof Reader Agent for accuracy and clarity
- **Structured Output**: Consistent ResearchReport format with proper source citation
- **Multi-Source Integration**: Deep research combines web, news, and academic sources

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `SERPER_API_KEY` | Serper API key for search functionality | ✅ Yes |

### Configuration File

The `config/config.yaml` file contains:

- **Search Limits**: Different limits for basic, standard, and deep research
- **Model Configuration**: AWS Bedrock model settings (default: `amazon.nova-pro-v1:0`)
- **Logging Configuration**: Adjustable logging levels
- **Output Formatting**: JSON formatting preferences

## 📊 API Integration

### Serper API Services Used

- **Google Search**: General web research and information gathering
- **Google Scholar**: Academic and research paper analysis
- **Google News**: Current events and recent developments

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔗 Resources

- [OpenAI Agents SDK Documentation](https://platform.openai.com/docs)
- [Serper API Documentation](https://serper.dev/docs)
- [Gradio Documentation](https://gradio.app/docs/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

