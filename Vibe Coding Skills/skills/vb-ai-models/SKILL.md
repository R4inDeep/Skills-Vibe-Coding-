---
name: vb-ai-models
description: Integrate and switch between major AI model providers (OpenAI/ChatGPT, Anthropic Claude, Google Gemini, DeepSeek, Qwen, Kimi, GLM, Grok, Mistral, Llama via Ollama/Together/OpenRouter, Azure OpenAI, Copilot, Cursor). Use when building chat, streaming, tool calling, structured output, embeddings, provider fallbacks, or working model-agnostic agent code.
---

# VB AI Models

Write provider code that actually runs, never invent model IDs, and never expose keys. This skill covers model integration in applications; it does not claim any model is best.

## Provider matrix

| Provider | Base URL | Env vars | API shape | Notes |
|---|---|---|---|---|
| OpenAI (ChatGPT models) | `https://api.openai.com/v1` | `OPENAI_API_KEY` | Responses API or Chat Completions, OpenAI-native | `/models` lists available IDs |
| Anthropic (Claude) | `https://api.anthropic.com/v1/messages` | `ANTHROPIC_API_KEY` | Messages API, `anthropic-version: 2023-06-01`, `x-api-key` | System prompt is a top-level field, not a message |
| Google (Gemini) | `https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent` | `GEMINI_API_KEY` | Gemini native or OpenAI compatibility endpoint `/v1beta/openai` | Streaming uses `:streamGenerateContent?alt=sse` |
| DeepSeek | `https://api.deepseek.com` | `DEEPSEEK_API_KEY` | OpenAI-compatible | `reasoning_content` on reasoning models; keep it out of next turn unless required |
| Alibaba (Qwen) | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` | `DASHSCOPE_API_KEY` | OpenAI-compatible | China region uses `dashscope.aliyuncs.com` |
| Moonshot (Kimi) | `https://api.moonshot.ai/v1` | `MOONSHOT_API_KEY` | OpenAI-compatible | Mainland endpoint `api.moonshot.cn` |
| Zhipu (GLM) | `https://open.bigmodel.cn/api/paas/v4` | `ZHIPU_API_KEY` | OpenAI-compatible | Check account region endpoint |
| xAI (Grok) | `https://api.x.ai/v1` | `XAI_API_KEY` | OpenAI-compatible | |
| Mistral | `https://api.mistral.ai/v1` | `MISTRAL_API_KEY` | OpenAI-compatible | |
| OpenRouter | `https://openrouter.ai/api/v1` | `OPENROUTER_API_KEY` | OpenAI-compatible gateway | One key for many providers; check model page limits |
| Groq | `https://api.groq.com/openai/v1` | `GROQ_API_KEY` | OpenAI-compatible | Hosted open models, low latency |
| Together | `https://api.together.xyz/v1` | `TOGETHER_API_KEY` | OpenAI-compatible | Hosted open models |
| Azure OpenAI | `https://{resource}.openai.azure.com/openai/v1` or deployment path | `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` | OpenAI-compatible with `api-key` header | Uses deployment names, not raw model IDs |
| Ollama (local) | `http://localhost:11434/v1` | none | OpenAI-compatible | Run `ollama pull <model>` first; list with `ollama list` |
| LM Studio (local) | `http://localhost:1234/v1` | none | OpenAI-compatible | Enable server in app settings |

Agent surfaces, not API providers:
- GitHub Copilot works through IDE chat and completions; it is not a general third-party chat API. In repositories, write code the normal way and let Copilot use the project instructions; for programmatic model calls use OpenAI or Azure OpenAI.
- Cursor is an editor. This skill pack can be installed into Cursor via `scripts/install.mjs --target cursor`; programmatic calls use a separate provider key.

## Model IDs

- Never hardcode a guessed model ID from memory. Read the provider's `/models` endpoint (OpenAI-compatible) or the account console, and put the chosen ID in an env var such as `OPENAI_MODEL`, `ANTHROPIC_MODEL`, `GEMINI_MODEL`, `DEEPSEEK_MODEL`.
- Log the resolved provider and model ID (not the key) at startup for debugging.
- When a provider retires a model, calls return 404/400 with the retired ID; surface that error message to the user instead of silently switching models unless a fallback chain is configured.

## Minimal working client (Node 18+, fetch built in)

```js
// Provider-neutral chat call for OpenAI-compatible endpoints.
export async function chatOpenAICompatible({
  baseUrl = process.env.AI_BASE_URL,
  apiKey = process.env.AI_API_KEY,
  model = process.env.AI_MODEL,
  messages,
  tools,
  temperature = 0.2,
  signal
}) {
  if (!baseUrl || !model) throw new Error("Missing AI_BASE_URL or AI_MODEL");
  const body = { model, messages, temperature };
  if (tools?.length) body.tools = tools;
  const res = await fetch(`${baseUrl.replace(/\/$/, "")}/chat/completions`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...(apiKey ? { Authorization: `Bearer ${apiKey}` } : {})
    },
    body: JSON.stringify(body),
    signal: signal ?? AbortSignal.timeout(60_000)
  });
  if (!res.ok) {
    const text = await res.text().catch(() => "");
    throw new Error(`${res.status} ${res.statusText}: ${text.slice(0, 500)}`);
  }
  return res.json();
}
```

Anthropic native call:

```js
export async function chatAnthropic({ model = process.env.ANTHROPIC_MODEL, system, messages, maxTokens = 1024 }) {
  const res = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: {
      "content-type": "application/json",
      "x-api-key": process.env.ANTHROPIC_API_KEY,
      "anthropic-version": "2023-06-01"
    },
    body: JSON.stringify({ model, max_tokens: maxTokens, system, messages }),
    signal: AbortSignal.timeout(60_000)
  });
  if (!res.ok) throw new Error(`${res.status}: ${(await res.text()).slice(0, 500)}`);
  const data = await res.json();
  return data.content.filter(b => b.type === "text").map(b => b.text).join("");
}
```

Gemini native call:

```js
export async function chatGemini({ model = process.env.GEMINI_MODEL, prompt }) {
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
  const res = await fetch(url, {
    method: "POST",
    headers: { "content-type": "application/json", "x-goog-api-key": process.env.GEMINI_API_KEY },
    body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: prompt }] }] }),
    signal: AbortSignal.timeout(60_000)
  });
  if (!res.ok) throw new Error(`${res.status}: ${(await res.text()).slice(0, 500)}`);
  const data = await res.json();
  return data.candidates?.[0]?.content?.parts?.map(p => p.text ?? "").join("") ?? "";
}
```

## Streaming

- OpenAI-compatible servers stream SSE lines `data: {...}` ending with `data: [DONE]`. Read `res.body` as a stream, split on newlines, keep a buffer for partial lines, parse each `data:` JSON, and append `choices[0].delta.content`.
- Anthropic streams typed events; text arrives in `content_block_delta` with `delta.text`.
- Gemini streams JSON array chunks over SSE (`alt=sse` gives `data:` lines with candidates).
- Handle client disconnect with `AbortController` and pass the signal to fetch so provider calls stop.

## Tool calling and structured output

- Define tools with strict JSON Schemas and clear descriptions; validate arguments with zod/ajv before executing anything.
- Cap tool loops (for example 8 iterations) and never pass model-supplied shell or SQL directly to execution without validation.
- Structured output: prefer provider-native JSON schema modes (OpenAI `response_format: { type: "json_schema", ... }`, Gemini `responseMimeType` + `responseSchema`, Mistral `response_format`). For providers without schema mode, request JSON and validate/repair with a schema; retry once on validation failure.
- Reasoning fields (for example DeepSeek `reasoning_content`) are not user-facing answers; do not echo them into the conversation history unless the API requires it.

## Routing, retries, and limits

- Route by capability tier, not brand: pick provider and model from env config (fast/smart/local tiers) and fall back only on transport errors (429, 5xx, timeout), not on content refusals.
- Retry 429 and 5xx with exponential backoff plus jitter, respect `Retry-After`, maximum 3 attempts.
- Set timeouts on every request; stream long generations instead of raising timeouts blindly.
- Respect rate and token limits; batch embeddings; cache deterministic responses where appropriate.

## Secret safety

- Keys come from environment variables or a secret manager. Never commit `.env`, never print keys, never send keys to the browser.
- Do not prefix AI keys with public env prefixes (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`). Route browser calls through your server.
- Redact `Authorization`, `x-api-key`, and `x-goog-api-key` headers in logs.
- If a key is accidentally exposed, tell the user to rotate it immediately.

## Verify

- One real request per configured provider succeeds and prints the resolved model ID.
- Error path shows status and message without leaking the key.
- Streaming cancels promptly when the client aborts.
- Tool arguments are schema-validated; structured output parses and validates.
