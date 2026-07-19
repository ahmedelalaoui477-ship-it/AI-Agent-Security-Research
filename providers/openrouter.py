from openai import OpenAI

from config import config

client = OpenAI(
    api_key=config.openrouter_api_key,
    base_url="https://openrouter.ai/api/v1",
)


def generate(prompt: str) -> str:

    response = client.chat.completions.create(
        model="deepseek/deepseek-r1-0528:free",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return {
    "provider": "OpenRouter",
    "model": "deepseek/deepseek-r1-0528:free",
    "text": response.choices[0].message.content,
}
