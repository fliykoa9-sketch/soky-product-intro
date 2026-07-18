# Soky × LangChain

Use Soky as the LLM backend for LangChain via `ChatOpenAI`. Any LangChain code that uses `ChatOpenAI` works — just point `base_url` at Soky.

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
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="claude-sonnet-4-6",
    api_key=os.environ["SOKY_API_KEY"],
    base_url="https://api.soky.ai/v1",   # ← only change vs OpenAI
)
```

Then `llm.invoke(...)`, `llm.stream(...)`, agents, chains, RAG — everything works as usual, routed through Soky to Claude / GPT / Gemini.

See [`chat.py`](./chat.py) for one-shot and streaming examples.
