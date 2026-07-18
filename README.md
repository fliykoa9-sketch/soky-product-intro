# Soky Quickstart

> Minimal, copy-paste examples to call **Claude, GPT, and Gemini** through [Soky](https://soky.ai) — a unified, OpenAI-compatible AI API gateway.
>
> One API key. One endpoint. Every major model. **20% off official pricing**, official resources, high TPM, no throttling under load.

---

## Why Soky

- **20% off official pricing** on every model (Claude 4.8 / 4.7 / 4.6, GPT 5.5 / 5.4, Gemini, and more)
- **100% official resources** — no resold or degraded endpoints, full model quality
- **High TPM under load** — built for production concurrency, no throttling when traffic spikes
- **99.99% uptime** — stable, production-grade reliability
- **OpenAI-compatible** — keep your existing SDK, change only the base URL
- **USDT / local payments** — useful where foreign credit cards get declined

---

## The one change you need to make

Soky is a drop-in replacement for the OpenAI API. Point your existing OpenAI SDK at Soky's endpoint:

```
Base URL: https://api.soky.ai/v1
API Key:  sk-soky-...   (create one at https://soky.ai/dashboard)
```

That's it. Your existing code works unchanged.

---

## Quickstart examples

| Language / Tool | Path | Run |
|---|---|---|
| Python (OpenAI SDK) | [`python/`](./python) | `python chat.py` |
| Node.js (OpenAI SDK) | [`nodejs/`](./nodejs) | `node chat.mjs` |
| cURL | [`curl/`](./curl) | `bash chat.sh` |
| LangChain | [`langchain/`](./langchain) | `python chat.py` |

Each folder has its own README with setup steps.

---

## Get an API key

1. Sign up at **https://soky.ai**
2. Open the dashboard → create an API key (starts with `sk-soky-`)
3. Set it as an environment variable:

```bash
export SOKY_API_KEY="sk-soky-..."
```

---

## Available models (examples)

| Model | ID |
|---|---|
| Claude Sonnet 4.6 | `claude-sonnet-4-6` |
| Claude Opus 4.8 | `claude-opus-4-8` |
| GPT 5.5 | `gpt-5.5` |
| GPT 5.4 | `gpt-5.4` |
| Gemini 2.5 Pro | `gemini-2.5-pro` |

Full list: https://soky.ai/pricing

---

## Links

- Website: https://soky.ai
- Pricing: https://soky.ai/pricing
- Dashboard: https://soky.ai/dashboard
- API Docs: https://soky.ai/en/docs

---

## License

MIT — see [LICENSE](./LICENSE). Use it, fork it, ship it.

---

*Not affiliated with Anthropic, OpenAI, or Google. Soky is an independent API gateway; all model names belong to their respective owners.*
