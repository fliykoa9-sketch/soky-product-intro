# Soky × Node.js

Call Claude / GPT / Gemini through Soky using the official `openai` SDK.

## Setup

```bash
npm install
export SOKY_API_KEY="sk-soky-..."   # get it at https://soky.ai/dashboard
```

## Run

```bash
node chat.mjs
```

## The key part

```js
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.SOKY_API_KEY,
  baseURL: "https://api.soky.ai/v1",   // ← only change vs OpenAI
});
```

Then `client.chat.completions.create(...)` works exactly like OpenAI — pass a model id like `claude-sonnet-4-6`, `gpt-5.5`, or `gemini-2.5-pro`.

See [`chat.mjs`](./chat.mjs) for one-shot and streaming examples.
