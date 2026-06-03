# Market Research AI Agent - Startek

## Overview
A comprehensive AI-powered market research agent designed for **Startek**, a leading BPO (Business Process Outsourcing) company. This agent leverages advanced language models and specialized tools to conduct market research, competitive analysis, and provide strategic insights.

## Features

**Web Search** - Access real-time market data and trends
**Competitive Analysis** - Monitor competitors and market positioning
**Market Opportunity Analysis** - Identify growth opportunities
**Trend Identification** - Spot emerging market trends
**Report Generation** - Create professional Markdown and PDF market research reports
**Visual Statistics** - Add sourced bar charts and a research-process flowchart to PDF reports when numeric evidence is available
**Conversational Interface** - Natural language interaction
**Memory Management** - Context-aware conversations

## Project Structure

```
market_research_agent/
├── main.py                 # Main agent orchestration
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── example_usage.py      # Usage examples
├── README.md             # This file
├── tools/                # Tool modules
│   ├── __init__.py
│   ├── web_search.py     # Web search functionality
│   ├── data_analyzer.py  # Data analysis tools
│   └── reporter.py       # Report generation
├── reports/              # Generated reports directory
└── .venv/               # Virtual environment
```

## Installation

### 1. Prerequisites
- Python 3.9+
- Groq API key
- pip package manager

### 2. Setup Steps

```bash
# Navigate to project directory
cd market_research_agent

# The virtual environment should already be set up
# If not, create one:
# python -m venv .venv
# .venv\Scripts\activate (Windows)
# source .venv/bin/activate (Mac/Linux)

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
copy .env.example .env
# Edit .env and add your Groq API key
```

### 3. Configuration

Edit `.env` file:
```bash
GROQ_API_KEY=your-groq-api-key
GROQ_MODEL=llama-3.3-70b-versatile
MAX_TOKENS=8000
COMPANY_NAME=Startek
RESEARCH_FOCUS=BPO, Market Analysis, Industry Trends
LOG_LEVEL=INFO
```

## Usage

### Interactive Mode

```bash
# Run the agent in interactive CLI mode
python main.py

# Or run the web UI
python app.py

# Example queries:
# "What are the current trends in the BPO industry?"
# "Analyze our top 3 competitors"
# "What's the market size for customer service BPO?"
# "Create a detailed report on India's electric two-wheeler market with sourced statistics for bar charts, market growth, leading brands, pricing, incentives, and a 12-month entry strategy."
```

### Programmatic Usage

```python
from main import MarketResearchAgent

# Initialize agent
agent = MarketResearchAgent()

# Conduct research
result = agent.research("What are the growth opportunities in BPO?")
print(result)

# Get conversation history
history = agent.get_conversation_history()

# Reset memory for new conversation
agent.reset_memory()
```

### Running Examples

```bash
python example_usage.py
```

## Available Tools

### 1. **Web Search**
Search the web for market information
```python
agent.research("Find the latest BPO industry market size")
```

### 2. **Industry Trends Search**
Specialized search for industry trends
```python
agent.research("What are the latest trends in BPO?")
```

### 3. **Competitor Analysis**
Analyze specific competitors
```python
agent.research("Analyze our competitors in the BPO space")
```

### 4. **Market Size Research**
Research market sizes and forecasts
```python
agent.research("What's the projected market size for BPO in 2027?")
```

### 5. **Market Opportunity Analysis**
Analyze market opportunities
```python
agent.research("Identify growth opportunities in healthcare BPO")
```

### 6. **Competitive Landscape Analysis**
Compare multiple competitors
```python
agent.research("Compare market position of top BPO companies")
```

### 7. **Trend Identification**
Identify market trends
```python
agent.research("Identify emerging trends in BPO and customer service")
```

### 8. **Report Generation**
Generate comprehensive reports
```python
agent.research("Create a market research report on BPO industry")
```

## Example Queries

### Market Research
- "Conduct comprehensive market research on the BPO industry for 2026"
- "What's the current market size and growth rate of BPO?"
- "Identify the top 10 markets for BPO services"

### Competitive Analysis
- "Analyze our top competitors in customer service BPO"
- "Compare pricing strategies of major BPO providers"
- "What are the strengths and weaknesses of competitors?"

### Strategic Planning
- "What are the best opportunities for Startek to grow?"
- "Should we enter the healthcare BPO market?"
- "What new services should we develop?"

### Trend Analysis
- "What are the latest trends in BPO?"
- "How is AI impacting the BPO industry?"
- "What is the future of remote BPO services?"

## Reports

Generated reports are saved in the `reports/` directory as Markdown and PDF files with timestamps.
PDF reports include a research-process flowchart. When the live evidence contains reliable numeric datasets and the model returns valid chart data, the PDF also includes sourced bar charts.

Example report structure:
```
reports/
├── market_research_20260528_143022.md
├── market_research_20260528_143022.pdf
├── market_research_20260528_150045.md
├── market_research_20260528_150045.pdf
└── market_research_20260528_152100.md
```

## Configuration Options

Edit `config.py` to customize:

```python
GROQ_MODEL = "llama-3.3-70b-versatile"  # Groq model to use
TEMPERATURE = 0.2                 # Response creativity (0-1)
MAX_TOKENS = 8000                 # Max response length
SEARCH_RESULTS_LIMIT = 10         # Max search results
OUTPUT_DIRECTORY = "reports"     # Report output location
```

## Troubleshooting

### Issue: "Groq API key not found"
- **Solution**: Ensure `.env` file has `GROQ_API_KEY` set correctly

### Issue: "No results found"
- **Solution**: Try different search terms or be more specific with queries

### Issue: Agent timeout
- **Solution**: Simplify queries or reduce response length by lowering `MAX_TOKENS` in `config.py`

## API Requirements

- **Groq API**: For LLM functionality
- **Internet Connection**: For web search functionality
- **Memory**: Minimum 2GB RAM recommended

## Performance Tips

1. **Use specific queries** - More specific queries yield better results
2. **Break down complex requests** - Split large requests into smaller ones
3. **Review generated reports** - Validate findings before using them
4. **Update tools regularly** - Keep dependencies up to date

## Security Considerations

- ⚠️ **Never commit `.env` file** with API keys to version control
- ⚠️ **Use environment variables** for all sensitive data
- ⚠️ **Limit API key permissions** for Groq or other model providers
- ⚠️ **Monitor API usage** to prevent unexpected charges

## Future Enhancements

- [ ] Integration with industry databases
- [ ] Real-time market data feeds
- [ ] Advanced sentiment analysis
- [ ] Predictive market modeling
- [ ] Custom report templates
- [ ] Email report distribution
- [ ] Dashboard visualization
- [ ] Historical data tracking

## Support & Maintenance

For issues or feature requests:
1. Check existing issues in documentation
2. Review error logs in terminal output
3. Test with example queries first
4. Update dependencies: `pip install -r requirements.txt --upgrade`

## License

Proprietary - For Startek Internal Use Only

## Contact

For questions or support regarding this agent, contact the development team.

---

**Last Updated:** May 28, 2026
**Version:** 1.0
**Status:** Production Ready
