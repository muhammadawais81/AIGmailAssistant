from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import TranslateResponse
from ..config import get_settings

settings = get_settings()


def _translate_text_impl(
    text: str,
    target_language: str = "English",
    source_language: str | None = None,
) -> str:
    user_content = f"""
Text to translate: {text}
Target language: {target_language}
Source language: {source_language or 'Auto-detect'}
""".strip()
    return call_openai_json(PromptManager.get_translator_prompt(), user_content, max_tokens=1500)


@function_tool
def translate_text_tool(
    text: str,
    target_language: str = "English",
    source_language: str | None = None,
) -> str:
    """Translates text between languages, with auto-detection if source isn't specified."""
    return _translate_text_impl(text, target_language, source_language)


translator_agent = Agent(
    name="TranslatorAgent",
    instructions="You are an expert translator. Use the translate_text_tool to translate text between languages.",
    tools=[translate_text_tool],
    model=settings.OPENAI_MODEL,
)


async def translate_text(
    text: str,
    target_language: str = "English",
    source_language: str | None = None,
) -> TranslateResponse:
    raw = _translate_text_impl(text, target_language, source_language)
    response_data = parse_llm_json(raw) or {
        "original_text": text,
        "translated_text": text,
        "source_language": source_language or "Unknown",
        "target_language": target_language,
    }
    return TranslateResponse(**response_data)
