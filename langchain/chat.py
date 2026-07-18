"""
Soky Quickstart — LangChain

Use Soky as the LLM backend for LangChain. Works with any LangChain code that
takes a ChatOpenAI client — just point base_url at Soky.

Setup:
    pip install -r requirements.txt
    export SOKY_API_KEY="sk-soky-..."   # from https://soky.ai/dashboard

Run:
    python chat.py
"""

import os

from langchain_openai import ChatOpenAI

# --- The only Soky-specific line: base_url ---
llm = ChatOpenAI(
    model="claude-sonnet-4-6",
    api_key=os.environ["SOKY_API_KEY"],
    base_url="https://api.soky.ai/v1",
)


def main() -> None:
    # Simple invocation
    answer = llm.invoke("Explain what an AI API gateway is, in one sentence.")
    print("=== One-shot ===")
    print(answer.content)

    # Streaming
    print("\n=== Streaming ===")
    for chunk in llm.stream("Write a 3-line haiku about APIs."):
        print(chunk.content, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
