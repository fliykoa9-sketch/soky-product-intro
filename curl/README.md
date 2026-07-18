# Soky × cURL

Call Claude / GPT / Gemini through Soky with zero dependencies (just `curl` + `jq`).

## Setup

```bash
export SOKY_API_KEY="sk-soky-..."   # get it at https://soky.ai/dashboard
```

## Run

```bash
# default model + prompt
bash chat.sh

# pick a model and prompt
bash chat.sh gpt-5.5 "What is 2 + 2?"
```

## The key part

```bash
curl https://api.soky.ai/v1/chat/completions \
  -H "Authorization: Bearer $SOKY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-4-6",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

Same request shape as the OpenAI API — only the host changes.

See [`chat.sh`](./chat.sh) for one-shot and streaming examples.
