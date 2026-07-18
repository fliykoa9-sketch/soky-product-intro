#!/usr/bin/env bash
#
# Soky Quickstart — cURL
#
# No SDK, no dependencies. Just curl + your API key.
#
# Setup:
#   export SOKY_API_KEY="sk-soky-..."   # from https://soky.ai/dashboard
#
# Run:
#   bash chat.sh

set -euo pipefail

: "${SOKY_API_KEY:?Set SOKY_API_KEY first — get one at https://soky.ai/dashboard}"

MODEL="${1:-claude-sonnet-4-6}"
PROMPT="${2:-Explain what an AI API gateway is, in one sentence.}"

echo "=== Model: $MODEL ==="
echo "=== Prompt: $PROMPT ==="
echo ""

# --- One-shot ---
curl -s https://api.soky.ai/v1/chat/completions \
  -H "Authorization: Bearer $SOKY_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$(jq -n \
    --arg model "$MODEL" \
    --arg prompt "$PROMPT" \
    '{model: $model, messages: [{role: "user", content: $prompt}]}')" \
  | jq -r '.choices[0].message.content'

echo ""
echo "=== Streaming ==="
# --- Streaming (SSE) ---
curl -sN https://api.soky.ai/v1/chat/completions \
  -H "Authorization: Bearer $SOKY_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$(jq -n \
    --arg model "$MODEL" \
    '{model: $model, stream: true, messages: [{role: "user", content: "Write a 3-line haiku about APIs."}]}')" \
  | while IFS= read -r line; do
      [[ "$line" == data:* ]] || continue
      [[ "$line" == "data: [DONE]" ]] && break
      echo "$line" | sed 's/^data: //' | jq -r '.choices[0].delta.content // empty'
    done
