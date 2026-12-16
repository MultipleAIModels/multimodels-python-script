# Ablitmodels-python

Runnable **Python** examples for the [ablitmodels](https://ablitmodels.com) API,
built on the official [`openai`](https://pypi.org/project/openai/) and
[`anthropic`](https://pypi.org/project/anthropic/) packages.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-%E2%89%A53.8-3776ab.svg)](https://www.python.org)

> **New to ablitmodels?** Start at the [overview](https://github.com/MultipleAIModels) —
> one API key for GPT, Claude, Gemini, Grok, DeepSeek, GLM and Kimi, including
> [uncensored models](https://ablitmodels.com/docs). Writing JavaScript? See
> **[ablitmodels-nodejs](https://github.com/MultipleAIModels/multimodels-nodejs-script)**.

ablitmodels is OpenAI-compatible, so you reuse the `openai` package and change
only two things — the base URL and the key:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["ABLITMODELS_API_KEY"],  # your sk-… key
    base_url="https://ablitmodels.com/v1",        # ← the only real change
)

res = client.chat.completions.create(
    model="gpt-6-astra",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(res.choices[0].message.content)
```

## Setup

Requires [Python](https://www.python.org) 3.8+ and an ablitmodels API key from
[ablitmodels.com](https://ablitmodels.com).

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env               # then edit .env: ABLITMODELS_API_KEY=sk-...
```

## Examples

```bash
python examples/01_chat.py              # basic chat completion + token usage
python examples/02_chat_streaming.py    # stream the reply token by token
python examples/03_list_models.py       # list every available model
python examples/04_conversation.py      # multi-turn chat that keeps context
python examples/05_tool_calling.py      # tool / function calling
python examples/06_anthropic_messages.py  # Anthropic Messages API via `anthropic`
```

Each is one short, commented file in [`examples/`](examples/). Configuration is
loaded from `.env` via [`examples/_client.py`](examples/_client.py).

## Using it in your own project

Because it's the standard `openai` client, it works anywhere Python does —
scripts, FastAPI/Django services, data pipelines, or a Jupyter notebook:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...", base_url="https://ablitmodels.com/v1")
```

Need concurrency? Use the async client the same way:

```python
from openai import AsyncOpenAI

client = AsyncOpenAI(api_key="sk-...", base_url="https://ablitmodels.com/v1")
# await client.chat.completions.create(...)
```

Switch model by changing the `model` string — run `python examples/03_list_models.py`
for the full list, or try `claude-opus-5-5`, `gemini-4-carbon`, or
`glm-5.3-flash-uncensored`.

## Two API formats

- **OpenAI** — base URL `https://ablitmodels.com/v1`, `Authorization: Bearer sk-…`.
- **Anthropic** — base URL `https://ablitmodels.com`, `x-api-key` + `anthropic-version`.

Any model id works with either. Full reference: [ablitmodels.com/docs](https://ablitmodels.com/docs).

## Uncensored models

ablitmodels also serves **abliterated** models: strong open models (GLM 5.3,
DeepSeek V4.1) with the built-in refusal behaviour removed from the weights, so
they answer requests standard models turn down — useful for fiction, role-play,
and security research / red-teaming. Same capability, same long context, same key
and API; you only change the model string.

| Model | Model id |
| --- | --- |
| GLM 5.3 Flash Uncensored | `glm-5.3-flash-uncensored` |
| GLM 5.3 Uncensored | `glm-5.3-uncensored` |
| GLM 5.3 Abliterated | `glm-5.3-abliterated` |
| DeepSeek V4.1 Flash Abliterated | `deepseek-v4.1-flash-1017-abliterated` |

```python
res = client.chat.completions.create(
    model="glm-5.3-flash-uncensored",
    messages=[{"role": "user", "content": "…"}],
)
```

Run `python examples/03_list_models.py` for the full, current list.

## Low, transparent pricing

Pay only for the tokens you use — no subscription, no minimums — and failed
requests are never charged. Cached input is billed at a large discount, and new
keys start with free trial credit.

Representative rates, in **USD per 1M tokens**:

| Model | Input | Output | Cached input |
| --- | --- | --- | --- |
| GLM 5.3 Flash Uncensored | $0.05 | $0.05 | $0.005 |
| DeepSeek V4.1 Flash Abliterated | $0.30 | $0.30 | $0.10 |
| Gemini 4 Argon | $0.60 | $0.60 | $0.10 |
| GPT-6 Astra | $1.30 | $1.30 | $0.12 |
| Claude Opus 5.5 | $1.40 | $1.40 | $0.14 |

See the full, current price list at [ablitmodels.com/pricing](https://ablitmodels.com/pricing).

## Use it in VS Code

ablitmodels works with coding extensions that let you bring your own API:

1. Install **Cline**, **Continue**, or **Roo Code** from the Extensions view.
2. Choose the **Anthropic** provider for Claude models, or **OpenAI Compatible**
   for any model.
3. Enter these values, then start a task:

   | Provider | Base URL | API key | Model |
   | --- | --- | --- | --- |
   | **Anthropic** | `https://ablitmodels.com` | `sk-…` | `claude-opus-5-5` |
   | **OpenAI Compatible** | `https://ablitmodels.com/v1` | `sk-…` | `gpt-6.1-sol` |

The same key also works with Claude Code, Codex, and OpenCode — see the
[docs](https://ablitmodels.com/docs).

## Notes

- Keep your key secret — `.env` is git-ignored; never commit a real `sk-…` key.
- Failed requests are not charged.

# AblitModels – Unified AI API for Multiple LLM Models

AblitModels is a unified AI API platform that gives developers access to multiple AI models through one API.

## Keywords

AI API, LLM API, Unified AI API, OpenAI Compatible API,
AI Inference API, LLM Gateway, Open Weight Models,
Abliterated Models, AI Model Provider, Multi Model API,
AI Developer Tools, Python AI API, JavaScript AI API,
Generative AI, AI Agents, Model Routing.

## License

[MIT](LICENSE)
