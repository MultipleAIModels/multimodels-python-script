"""06 -- Anthropic-compatible Messages API.

ablitmodels also speaks the Anthropic Messages format, so the official
``anthropic`` package works too -- point its base_url at ablitmodels and use your
same sk-... key. Handy if your code is already written against Claude's SDK.
Run it with:  python examples/06_anthropic_messages.py
"""

from anthropic import Anthropic

from _client import ANTHROPIC_BASE_URL, API_KEY

# The Anthropic SDK appends /v1/messages to this base.
anthropic = Anthropic(api_key=API_KEY, base_url=ANTHROPIC_BASE_URL)

message = anthropic.messages.create(
    model="claude-opus-5-5",
    max_tokens=256,
    messages=[
        {
            "role": "user",
            "content": "In one sentence: what makes the Messages API different from chat completions?",
        }
    ],
)

# Anthropic replies as a list of content blocks.
for block in message.content:
    if block.type == "text":
        print(block.text)

print(
    f"\n[{message.model}] {message.usage.input_tokens} in + "
    f"{message.usage.output_tokens} out tokens"
)
