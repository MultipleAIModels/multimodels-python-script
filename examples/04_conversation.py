"""04 -- Multi-turn conversation.

The API is stateless: to keep context, you send the whole message history back
each turn. Here we build up a short conversation and append the model's replies.
Run it with:  python examples/04_conversation.py
"""

from _client import DEFAULT_MODEL, client

messages = [
    {"role": "system", "content": "You are a travel guide. Keep answers to two sentences."},
]


def ask(question: str) -> None:
    messages.append({"role": "user", "content": question})
    res = client.chat.completions.create(model=DEFAULT_MODEL, messages=messages)
    reply = res.choices[0].message
    messages.append({"role": "assistant", "content": reply.content})  # remember it
    print(f"\n> {question}\n{reply.content}")


ask("I have one day in Lisbon. Where should I start?")
ask("How do I get there from the airport?")  # "there" only works if context is kept
ask("What should I eat near there?")
