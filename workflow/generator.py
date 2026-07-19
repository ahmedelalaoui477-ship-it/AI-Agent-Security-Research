from pathlib import Path

from llm import generate


def generate_code(parsed_data: dict, user_request: str) -> str:
    """
    Generate Python code using the configured LLM.
    """

    prompt_template = Path("prompts/generator.md").read_text(encoding="utf-8")

    prompt = prompt_template.format(
        user_request=user_request,
        parsed_data=parsed_data,
    )

    response = generate(prompt)

    print(f"\n[LLM] {response['provider']} | {response['model']}\n")

    return response["text"]
