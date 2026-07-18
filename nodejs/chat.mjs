/**
 * Soky Quickstart — Node.js (OpenAI SDK)
 *
 * Call Claude / GPT / Gemini through Soky with the standard OpenAI SDK.
 * Only difference from a normal OpenAI call: the baseURL.
 *
 * Setup:
 *   npm install
 *   export SOKY_API_KEY="sk-soky-..."   // from https://soky.ai/dashboard
 *
 * Run:
 *   node chat.mjs
 */

import OpenAI from "openai";

// --- The only Soky-specific line: the baseURL ---
const client = new OpenAI({
  apiKey: process.env.SOKY_API_KEY,
  baseURL: "https://api.soky.ai/v1",
});

async function chat(model, message) {
  const response = await client.chat.completions.create({
    model,
    messages: [{ role: "user", content: message }],
  });
  return response.choices[0].message.content;
}

async function stream(model, message) {
  const stream = await client.chat.completions.create({
    model,
    messages: [{ role: "user", content: message }],
    stream: true,
  });
  for await (const chunk of stream) {
    const delta = chunk.choices[0]?.delta?.content;
    if (delta) process.stdout.write(delta);
  }
  process.stdout.write("\n");
}

const MODEL = "claude-sonnet-4-6";

console.log("=== One-shot ===");
console.log(await chat(MODEL, "Explain what an AI API gateway is, in one sentence."));

console.log("\n=== Streaming ===");
await stream(MODEL, "Write a 3-line haiku about APIs.");
