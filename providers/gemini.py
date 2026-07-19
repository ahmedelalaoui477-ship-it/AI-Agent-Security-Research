from google import genai

from config import config

client = genai.Client(api_key=config.gemini_api_key)


def generate(prompt: str) -> str:

    response = client.models.generate_content(
        model=config.default_model,
        contents=prompt,
    )

    return {
    "provider": "Gemini",
    "model": config.default_model,
    "text": response.text,
}