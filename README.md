# LangChain v1.0 Chatbot with Groq and Streamlit

This is a modern chatbot application built with LangChain v1.0, Groq API, and Streamlit. It uses `uv` for fast package management.

## Features
- **LangChain v1.0**: Uses the latest LCEL (LangChain Expression Language) syntax.
- **Groq API**: Fast inference with models like `llama3-8b`, `llama3-70b`, and `mixtral-8x7b`.
- **Streamlit UI**: Clean chat interface with sidebar controls.
- **Memory**: Maintains conversation history per session.
- **uv**: Fast Python package installer and resolver.

## Prerequisites
- Python 3.10+
- [uv](https://github.com/astral-sh/uv) installed.
- A Groq API Key.

## Setup

1. **Initialize the project** (if not already done):
   ```bash
   # If you cloned this repo, just sync dependencies
   uv sync
   ```

2. **Environment Variables**:
   Copy `.env.example` to `.env` and add your Groq API Key:
   ```bash
   cp .env.example .env
   ```
   Edit `.env`:
   ```
   GROQ_API_KEY=gsk_...
   ```

## Running the App

Run the Streamlit app using `uv run`:

```bash
uv run python -m streamlit run app/main.py
```

## Project Structure

```
/app
  ├── main.py              # Streamlit UI entry point
  ├── chains.py            # LangChain pipeline definition
  ├── prompts.py           # Chat prompts
  ├── memory.py            # Memory management
  └── utils.py             # Helper functions
.env.example               # Environment variables template
pyproject.toml             # Project dependencies
uv.lock                    # Lock file
README.md                  # This file
```
