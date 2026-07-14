"""Thin wrapper around the Groq API.

Isolated in its own module so swapping providers later (OpenAI, Anthropic,
a local Ollama model) only requires changing this one file.
"""

import os
from groq import Groq

# Fast, capable, and available on Groq's free tier as of writing.
# Check https://console.groq.com/docs/models if this model is ever retired.
DEFAULT_MODEL = "llama-3.3-70b-versatile"


def get_client() -> Groq:
    """Create a Groq client using the API key from the environment.

    Raises:
        RuntimeError: If GROQ_API_KEY is not set.
    """
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Copy .env.example to .env and add your "
            "free key from https://console.groq.com"
        )
    return Groq(api_key=api_key)


def generate(system_prompt: str, user_prompt: str, model: str = DEFAULT_MODEL) -> str:
    """Send a system + user prompt to Groq and return the plain text response.

    Args:
        system_prompt: The system-level instruction.
        user_prompt: The user-turn content (CV + job description, etc).
        model: Which Groq-hosted model to use.

    Returns:
        The model's text response.
    """
    client = get_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
        max_tokens=2000,
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    # Quick manual test: python src/llm_client.py
    reply = generate(
        system_prompt="You are a helpful assistant.",
        user_prompt="Say hello in one sentence.",
    )
    print(reply)
