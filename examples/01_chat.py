"""01 -- Basic chat completion.

The simplest possible request: send a message, print the reply.
Run it with:  python examples/01_chat.py
"""

from _client import DEFAULT_MODEL, client

completion = client.chat.completions.create(
    model=DEFAULT_MODEL,
    messages=[
        {"role": "system", "content": "You are a concise, helpful assistant."},
        {"role": "user", "content": "In one sentence, what is an API gateway?"},
    ],
)

print(completion.choices[0].message.content)

# Token usage comes back on every response, so you can track spend.
usage = completion.usage
if usage:
    print(
        f"\n[{DEFAULT_MODEL}] {usage.prompt_tokens} in + "
        f"{usage.completion_tokens} out = {usage.total_tokens} tokens"
    )
