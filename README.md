# Python LLM API Lab

A hands-on Python learning project for exploring multi-turn conversations with language models. It includes examples using the Anthropic Messages API and the Codex Python SDK.

## Requirements

- Python 3.12
- [`uv`](https://docs.astral.sh/uv/)
- A signed-in Codex account for `codex_request.py` and `study_buddy.py`
- An Anthropic API key with API billing enabled for `first_request.py` (Claude subscriptions and API billing are separate)

## Setup

Create the virtual environment and install the dependencies:

```bash
uv venv --python 3.12
uv pip install --python .venv/bin/python "anthropic<1" python-dotenv openai-codex
```

### Anthropic API key

Create a `.env` file in the project directory and add your key:

```env
ANTHROPIC_API_KEY=your-anthropic-api-key
```

Keep this key private. `.env`, `.venv`, and saved chat transcripts are excluded from Git.

## Exercises

### `first_request.py`

Sends a multi-turn conversation to Claude using the Anthropic Messages API. The program maintains the `messages` list itself and includes earlier user and assistant messages with each request. It also prints token usage.

Run it with:

```bash
.venv/bin/python first_request.py
```

### `codex_request.py`

Demonstrates a multi-turn Codex conversation using one thread, followed by an interactive prompt.

```bash
.venv/bin/python codex_request.py
```

### `study_buddy.py`

An interactive Codex study buddy. It supports ordinary chat, a three-question quiz, and saving the session history as a timestamped JSON file.

```bash
.venv/bin/python study_buddy.py
```

Commands in the study buddy:

- `/help` — show available commands
- `/quiz` — take a three-question quiz on a topic
- `/new` — save the current history and start a fresh conversation
- `/exit` — save the current history and quit

## Notes

The Anthropic API and Codex use different authentication and billing arrangements. The Anthropic example requires an Anthropic API key; the Codex examples use Codex account authentication through the installed SDK.
