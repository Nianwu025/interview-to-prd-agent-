import json
import os
from typing import Type, TypeVar

from openai import OpenAI
from pydantic import BaseModel

from src.config import DEFAULT_MODEL, LLM_PROVIDERS

T = TypeVar("T", bound=BaseModel)


def _get_client() -> OpenAI:
    provider = os.getenv("LLM_PROVIDER", "openai").lower()
    cfg = LLM_PROVIDERS.get(provider, LLM_PROVIDERS["openai"])

    kwargs: dict = {"api_key": os.getenv("OPENAI_API_KEY")}
    if cfg["base_url"]:
        kwargs["base_url"] = cfg["base_url"]

    return OpenAI(**kwargs)


def call_llm(
    system_prompt: str,
    user_prompt: str,
    response_model: Type[T],
    model: str | None = None,
    temperature: float = 0.3,
) -> T:
    """Call LLM and parse the response into a Pydantic model."""
    client = _get_client()
    model = model or os.getenv("LLM_MODEL", DEFAULT_MODEL)

    schema_hint = json.dumps(
        response_model.model_json_schema(), indent=2, ensure_ascii=False
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {
            "role": "user",
            "content": user_prompt + f"\n\n## Required JSON Schema\n```json\n{schema_hint}\n```",
        },
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        response_format={"type": "json_object"},
    )

    raw = response.choices[0].message.content
    data = json.loads(raw)
    return response_model.model_validate(data)
