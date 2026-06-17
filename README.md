# MCP Web Scrapper for Code Suggestions

![Architecture Diagram](diagram.png)

## Overview

**MCP Web Scrapper for Code Suggestions** is an intelligent web scraping tool that leverages the Model Context Protocol (MCP) to fetch and process documentation from popular Python libraries. It integrates with large language models (LLMs) to provide real-time, context-aware code suggestions based on the latest official documentation.

This project enables seamless integration between web scraping, documentation retrieval, and AI-powered code generation through a client-server architecture.

## Features

✨ **Key Features:**

- 🔍 **Web Scraping** - Fetches and processes HTML documentation from multiple sources
- 📚 **Multi-Library Support** - Built-in support for:
  - LangChain
  - LlamaIndex
  - OpenAI
  - UV Package Manager
- 🤖 **LLM Integration** - Powered by Groq's API for fast AI responses
- 🔗 **MCP Protocol** - Uses FastMCP for standardized tool communication
- 🧹 **HTML Cleaning** - Extracts clean, readable text from complex HTML documents
- ⚡ **Async Processing** - Fast, non-blocking web requests and processing
- 📖 **Source Attribution** - Maintains proper source links in all responses

## Project Structure

```
MCP-Web-Scrapper-for-code-suggestions/
├── mcp_server.py          # MCP server implementation with web scraping tools
├── client.py              # Client for interacting with MCP server
├── utils.py               # Utility functions (HTML cleaning, LLM integration)
├── pyproject.toml         # Project metadata and configuration
├── requirements.txt       # Python dependencies 
├── .gitignore             # Git ignore rules
├── .python-version        # Python version specification
├── uv.lock                # Dependency lock file
└── README.md              # This file
```

## How It Works

### Architecture Flow

1. **Web Search** - MCP Server searches the web using Serper API with site-specific queries
2. **URL Fetching** - Retrieves HTML content from matched documentation pages
3. **HTML Cleaning** - Converts HTML to clean, readable text using Trafilatura
4. **LLM Processing** - Sends cleaned content to Groq's LLM for context-aware responses
5. **Source Attribution** - Returns formatted answers with proper source links

### Components

#### `mcp_server.py`
- Implements the MCP server using FastMCP
- Provides the `get_docs` tool that searches documentation
- Handles async web requests with configurable timeouts
- Supports fallback searches when site-specific results aren't available

#### `client.py`
- Establishes connection to the MCP server via stdio
- Queries the server for documentation
- Integrates LLM responses for human-readable formatting
- Example usage: Querying "How to publish a package using uv?"

#### `utils.py`
- `clean_html_to_text()` - Extracts meaningful content from HTML
- `get_response_from_llm()` - Calls Groq API for LLM-powered responses

## Installation

### Prerequisites

- Python 3.11 or higher
- API Keys:
  - **Serper API** (for web search) - [Get API Key](https://serper.dev)
  - **Groq API** (for LLM) - [Get API Key](https://console.groq.com)

### Setup Steps

1. **Clone the Repository**
   ```bash
   git clone https://github.com/paras160500/MCP-Web-Scrapper-for-code-suggestions.git
   cd MCP-Web-Scrapper-for-code-suggestions
   ```

2. **Install Dependencies**
   ```bash
   # Using uv (recommended)
   uv sync

   # Or using pip with requirements.txt
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   
   Create a `.env` file in the root directory:
   ```
   SERPER_API_KEY=your_serper_api_key_here
   groq_api=your_groq_api_key_here
   ```

4. **Install UV (Optional but Recommended)**
   ```bash
   pip install uv
   ```

## Usage

### Running the Client

```bash
python client.py
```

### Example Query

The client includes a sample query:
```python
query = "How to publish a package using uv on gitlab?"
library = "uv"
```

Output will include:
- Documentation content from official sources
- LLM-formatted answer with proper context
- Source links for reference

### Supported Libraries

| Library | Support | Base URL |
|---------|---------|----------|
| LangChain | ✅ | python.langchain.com/docs |
| LlamaIndex | ✅ | docs.llamaindex.ai/en/stable |
| OpenAI | ✅ | platform.openai.com/docs |
| UV | ✅ | docs.astral.sh/uv |

## Adding New Libraries

To support additional libraries, update the `docs_urls` dictionary in `mcp_server.py`:

```python
docs_urls = {
    "your_library": "library_docs_url.com/docs",
    # ... existing entries
}
```

## API Requirements

### Environment Variables

| Variable | Description | Source |
|----------|-------------|--------|
| `SERPER_API_KEY` | API key for Serper web search | [Serper.dev](https://serper.dev) |
| `groq_api` | API key for Groq LLM | [Groq Console](https://console.groq.com) |

### External APIs Used

- **Serper API** - Web search functionality (2 results per search)
- **Groq API** - LLM processing (Model: openai/gpt-oss-20b)
- **HTTP Client** - Used for fetching documentation pages

## Dependencies

Key dependencies managed in `pyproject.toml` and `requirements.txt`:

- `fastmcp` - Model Context Protocol server implementation
- `httpx` - Async HTTP client
- `trafilatura` - HTML to text extraction
- `groq` - Groq LLM API client
- `python-dotenv` - Environment variable management

## Requirements.txt

Add the following dependencies to your `requirements.txt`:

```
fastmcp>=0.1.0
httpx>=0.24.0
trafilatura>=1.6.0
groq>=0.4.0
python-dotenv>=1.0.0
```

## Configuration

### Timeout Settings

Default timeout for HTTP requests: **30 seconds**

To modify, update the `timeout` parameter in `mcp_server.py`:
```python
response = await client.get(url, timeout=30.0)
```

### Search Results Limit

Currently returns **2 results** per web search. Modify in `mcp_server.py`:
```python
payload = json.dumps({"q" : query , "num" : 2})
```

## Error Handling

- **Unsupported Library** - Raises `ValueError` if library not in supported list
- **No Results Found** - Returns fallback message without site restriction
- **Network Errors** - Handled via `raise_for_status()` and timeouts
- **HTML Extraction Failure** - Caught and re-raised with error details

## Development

### Running in Development Mode

```bash
# Using uv
uv run client.py

# Standard Python
python client.py
```

### Testing the MCP Server Directly

```bash
uv run mcp_server.py
```

## Performance Considerations

- ⚡ **Async Processing** - All web requests are non-blocking
- 🔄 **Concurrent Requests** - Handles multiple queries efficiently
- 💾 **Fallback Mechanism** - Attempts broader search if site-specific results fail
- ⏱️ **Timeout Protection** - 30-second timeout prevents hanging requests

## Troubleshooting

### API Key Issues
- Ensure `.env` file is in the root directory
- Verify API keys are valid and have active quotas
- Check `SERPER_API_KEY` and `groq_api` variable names

### HTML Extraction Problems
- If `clean_html_to_text()` returns `None`, the page may have incompatible HTML
- The function falls back to returning `None` for unparseable content

### No Results Found
- Try broadening your search query
- Verify the library is supported in `docs_urls`
- Check if the documentation website is accessible

## Future Enhancements

- 🔐 Add caching for frequently accessed documentation
- 🌐 Support for more programming language documentation
- 📊 Add result ranking and relevance scoring
- 🧠 Implement RAG (Retrieval Augmented Generation) for better context
- 📱 Web UI for easier interaction
- 🔄 Streaming responses for real-time feedback

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## License

This project is open-source and available under the MIT License.

## Author

**Paras** - [@paras160500](https://github.com/paras160500)

## Acknowledgments

- [FastMCP](https://github.com/jlowin/fastmcp) - MCP Protocol implementation
- [Trafilatura](https://trafilatura.readthedocs.io/) - HTML extraction
- [Groq](https://groq.com) - LLM API provider
- [Serper](https://serper.dev) - Web search API

## Support

For issues, questions, or suggestions, please open an issue on [GitHub](https://github.com/paras160500/MCP-Web-Scrapper-for-code-suggestions/issues).

---

**⭐ If you find this project helpful, please consider giving it a star!**
