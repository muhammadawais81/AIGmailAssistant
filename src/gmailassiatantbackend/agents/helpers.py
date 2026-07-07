import json
import re
from typing import Any

from openai import OpenAI

from ..config import get_settings

settings = get_settings()


def parse_llm_json(raw: str | None) -> dict[str, Any] | None:
    """Parse JSON from an LLM response, including fenced or embedded objects."""
    if not raw:
        return None

    text = raw.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
    if fenced:
        try:
            return json.loads(fenced.group(1))
        except json.JSONDecodeError:
            pass

    embedded = re.search(r"\{[\s\S]*\}", text)
    if embedded:
        try:
            return json.loads(embedded.group(0))
        except json.JSONDecodeError:
            pass

    return None


def call_openai_json(
    system_prompt: str,
    user_content: str,
    max_tokens: int = 1500,
    temperature: float = 0.3,
) -> str:
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    response = client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
        response_format={"type": "json_object"},
    )
    return response.choices[0].message.content or ""
