"""Shared, pre-configured OpenAI client pointed at the ablitmodels gateway.

ablitmodels is OpenAI-compatible: you use the official ``openai`` package exactly
as you normally would, and only change the ``base_url`` and the API key. Every
model -- GPT, Claude, Gemini, Grok, DeepSeek, GLM, Kimi -- is reached the same way.
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("ABLITMODELS_API_KEY")
BASE_URL = os.getenv("ABLITMODELS_BASE_URL", "https://ablitmodels.com/v1")
ANTHROPIC_BASE_URL = os.getenv("ABLITMODELS_ANTHROPIC_BASE_URL", "https://ablitmodels.com")

#: Default model for the examples; override with ABLITMODELS_MODEL in your .env.
DEFAULT_MODEL = os.getenv("ABLITMODELS_MODEL", "gpt-6-astra")

if not API_KEY or API_KEY == "sk-your-key-here":
    sys.exit(
        "\n  Missing API key.\n"
        "  1. Copy .env.example to .env\n"
        "  2. Put your ablitmodels key (sk-...) in ABLITMODELS_API_KEY\n"
        "  Get a key at https://ablitmodels.com\n"
    )

#: An OpenAI client that talks to ablitmodels instead of api.openai.com.
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
