"""Shared LLM client using OpenRouter (free models)."""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

# Free models on OpenRouter
MODELS = {
    "fast": "google/gemma-3-12b-it:free",
    "smart": "google/gemma-3-27b-it:free",
    "default": "google/gemma-3-27b-it:free",
}


def get_client() -> OpenAI:
    """Get OpenRouter client."""
    api_key = os.getenv("OPENROUTER_API_KEY", "")
    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


def chat(system: str, user: str, model: str = None, max_tokens: int = 4096) -> dict:
    """Call OpenRouter and return response text + usage."""
    client = get_client()
    model = model or MODELS["default"]

    response = client.chat.completions.create(
        model=model,
        max_tokens=max_tokens,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        extra_headers={
            "HTTP-Referer": "https://github.com/Priyanshu0106/agent-system",
            "X-Title": "SuperAgent",
        }
    )

    return {
        "text": response.choices[0].message.content,
        "tokens_in": response.usage.prompt_tokens if response.usage else 0,
        "tokens_out": response.usage.completion_tokens if response.usage else 0,
    }
