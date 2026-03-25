"""Shared LLM client using OpenRouter (free models with fallback)."""
import os
import time
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

# Free models on OpenRouter — ordered by preference
FALLBACK_CHAIN = [
    "meta-llama/llama-3.3-70b-instruct:free",
    "nousresearch/hermes-3-llama-3.1-405b:free",
    "nvidia/nemotron-3-super-120b-a12b:free",
    "google/gemma-3-27b-it:free",
    "mistralai/mistral-small-3.1-24b-instruct:free",
    "cognitivecomputations/dolphin-mistral-24b-venice-edition:free",
    "openai/gpt-oss-120b:free",
]

MODELS = {
    "fast": FALLBACK_CHAIN[0],
    "smart": FALLBACK_CHAIN[0],
    "default": FALLBACK_CHAIN[0],
}


def get_client() -> OpenAI:
    """Get OpenRouter client."""
    api_key = os.getenv("OPENROUTER_API_KEY", "")
    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


def chat(system: str, user: str, model: str = None, max_tokens: int = 4096) -> dict:
    """Call OpenRouter with automatic fallback on rate limits."""
    client = get_client()

    # Build model list: requested model first, then fallback chain
    models_to_try = []
    if model:
        models_to_try.append(model)
    models_to_try.extend([m for m in FALLBACK_CHAIN if m != model])

    last_error = None
    for m in models_to_try:
        try:
            response = client.chat.completions.create(
                model=m,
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
                "model_used": m,
            }
        except Exception as e:
            last_error = e
            error_str = str(e)
            if "429" in error_str or "rate" in error_str.lower() or "404" in error_str:
                print(f"  [{m.split('/')[1][:20]}] unavailable, trying next...")
                time.sleep(1)
                continue
            raise

    raise last_error
