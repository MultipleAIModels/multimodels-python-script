"""02 -- Streaming chat completion.

Set ``stream=True`` and the reply arrives token by token, so you can print it
as it is generated instead of waiting for the whole answer.
Run it with:  python examples/02_chat_streaming.py
"""

from _client import DEFAULT_MODEL, client

stream = client.chat.completions.create(
    model=DEFAULT_MODEL,
    stream=True,
    messages=[{"role": "user", "content": "Write a haiku about fast APIs."}],
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
print()
