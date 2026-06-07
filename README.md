# BillBot

An AI-powered conversational assistant for understanding, analyzing, and comparing utility bills and invoices.

## Features

- **Load Bills** - Parse bills from .txt and .pdf files
- **Parse Bills** - Extract key information including charges, dates, provider details, and usage data
- **Compare Bills** - Analyze multiple bills side-by-side to understand changes and trends
- **Summarize Bills** - Get concise summaries of complex billing information
- **Conversational Interface** - Chat with an AI agent about your bills using natural language

## Prerequisites

- Python 3.12+
- OpenRouter API key (get one at https://openrouter.ai)

## Installation

1. Clone the repository or navigate to the project directory

2. Install dependencies using `uv`:
   ```bash
   uv sync
   ```

3. Create a `.env` file in the project root with your API key:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

Run the application:
```bash
python main.py
```

Then interact with BillBot in the terminal:
- Provide a file path to a bill: `/path/to/bill.txt`
- Ask questions about bills: "What's the total amount due?"
- Compare bills: "Show me the difference between my March and April bills"
- Type `quit` to exit

## Project Structure

```
billbot-py/
├── main.py              # Main entry point and conversational loop
├── pyproject.toml       # Project metadata and dependencies
├── README.md            # This file
├── sample_bills/        # Example bill files
│   ├── electric-march.txt
│   └── electric-april.txt
└── tools/               # AI agent tools
    ├── __init__.py
    ├── load_bill.py     # Load bills from files
    ├── parse_bill.py    # Extract structured data from bills
    ├── compare.py       # Compare multiple bills
    └── summarize.py     # Summarize bill information
```

## Dependencies

- **langchain** - LLM framework
- **langgraph** - Graph-based agent framework
- **langchain-openai** - OpenAI integration
- **pypdf** - PDF parsing
- **python-dotenv** - Environment variable management

## License

Add license information here
