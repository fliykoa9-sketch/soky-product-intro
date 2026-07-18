"""
Soky Quickstart — Python (OpenAI SDK)

Call Claude / GPT / Gemini through Soky with the standard OpenAI SDK.
Only difference from a normal OpenAI call: the base URL.

Setup:
    pip install -r requirements.txt
    export SOKY_API_KEY="sk-soky-..."   # from https://soky.ai/dashboard

Run:
    python chat.py
"""

import os
from openai import OpenAI

# --- The only Soky-specific line: the base URL ---
client = OpenAI(
    api_key=os.environ["SOKY_API_KEY"],
    base_url="https://api.soky.ai/v1",
)


def chat(model: str, message: str) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": message}],
    )
    return response.choices[0].message.content


def stream(model: str, message: str) -> None:
    """Streaming response — prints tokens as they arrive."""
    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": message}],
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
    print()


if __name__ == "__main__":
    # Works with Claude, GPT, Gemini — all through the same endpoint.
    MODEL = "claude-sonnet-4-6"

    print("=== One-shot ===")
    print(chat(MODEL, "Explain what an AI API gateway is, in one sentence."))

    print("\n=== Streaming ===")
    stream(MODEL, "Write a 3-line haiku about APIs.")
