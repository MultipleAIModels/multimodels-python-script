"""05 -- Tool calling (function calling).

You describe functions the model may call; when it decides to use one, you run
it and send the result back. This is the standard OpenAI tool-calling flow and
works unchanged through ablitmodels.
Run it with:  python examples/05_tool_calling.py
"""

import json

from _client import DEFAULT_MODEL, client


# A fake "weather service" -- in a real app this would be an HTTP call.
def get_weather(city: str) -> str:
    fake = {"Lisbon": "19C, sunny", "Oslo": "2C, snow", "Cairo": "28C, clear"}
    return fake.get(city, "unknown")


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string", "description": "City name, e.g. Lisbon"}},
                "required": ["city"],
            },
        },
    }
]

messages = [{"role": "user", "content": "What's the weather in Lisbon right now?"}]

# 1. First call: the model decides whether to use a tool.
first = client.chat.completions.create(model=DEFAULT_MODEL, messages=messages, tools=tools)
wants = first.choices[0].message
messages.append(wants.model_dump(exclude_none=True))

# 2. Run any tools the model asked for, and append the results.
for call in wants.tool_calls or []:
    args = json.loads(call.function.arguments)
    result = get_weather(args["city"])
    print(f"[tool] get_weather({args['city']}) -> {result}")
    messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

# 3. Second call: the model turns the tool result into a final answer.
final = client.chat.completions.create(model=DEFAULT_MODEL, messages=messages, tools=tools)
print(f"\n{final.choices[0].message.content}")
