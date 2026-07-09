from config import config

from providers import gemini
from providers import groq
from providers import openrouter


def generate(prompt: str) -> str:

    providers = [
        p.strip().lower()
        for p in config.provider_priority.split(",")
    ]

    for provider in providers:

        try:

            if provider == "gemini":
                return gemini.generate(prompt)

            elif provider == "groq":
                return groq.generate(prompt)

            elif provider == "openrouter":
                return openrouter.generate(prompt)

        except Exception:

            continue

    raise RuntimeError("No LLM provider available.")
