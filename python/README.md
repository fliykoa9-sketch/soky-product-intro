# Soky × Python

Call Claude / GPT / Gemini through Soky using the official `openai` SDK.

## Setup

```bash
pip install -r requirements.txt
export SOKY_API_KEY="sk-soky-..."   # get it at https://soky.ai/dashboard
```

## Run

```bash
python chat.py
```

## The key part

```python
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["SOKY_API_KEY"],
    base_url="https://api.soky.ai/v1",   # ← only change vs OpenAI
)
```

After that, `client.chat.completions.create(...)` works exactly like OpenAI — just pass a model id like `claude-sonnet-4-6`, `gpt-5.5`, or `gemini-2.5-pro`.

See [`chat.py`](./chat.py) for one-shot and streaming examples.
