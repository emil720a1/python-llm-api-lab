# Python LLM API Lab

A small workspace for learning Python and experimenting with large language model APIs.

## Local environment

This project uses Python 3.12 and a virtual environment created with `uv`:

```bash
uv venv --python 3.12
uv pip install --python .venv/bin/python "anthropic<1" python-dotenv
```

Keep API credentials in a local `.env` file. Do not commit `.env` or the `.venv` directory.

## Current exercise

The first exercise builds a message request with the Anthropic Python SDK, reads the response text, and displays input and output token usage.
