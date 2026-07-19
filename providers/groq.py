from groq import Groq

from config import config

client = Groq(api_key=config.groq_api_key)


def generate(prompt: str) -> str:

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return {
    "provider": "Groq",
    "model": "llama-3.3-70b-versatile",
    "text": response.choices[0].message.content,
}
