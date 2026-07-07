from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import ToneResponse, Tone
from ..config import get_settings

settings = get_settings()


def _adjust_tone_impl(text: str, target_tone: str) -> str:
    return call_openai_json(
        PromptManager.get_tone_prompt(target_tone),
        f"Text to rewrite: {text}",
        max_tokens=1500,
        temperature=0.7,
    )


@function_tool
def adjust_tone_tool(text: str, target_tone: str) -> str:
    """Adjusts text to match the specified tone."""
    return _adjust_tone_impl(text, target_tone)


tone_agent = Agent(
    name="ToneAgent",
    instructions="You are an expert tone adjuster. Use the adjust_tone_tool to rewrite text in the desired tone.",
    tools=[adjust_tone_tool],
    model=settings.OPENAI_MODEL,
)


async def adjust_tone(text: str, target_tone: Tone) -> ToneResponse:
    raw = _adjust_tone_impl(text, target_tone.value)
    response_data = parse_llm_json(raw) or {
        "original_text": text,
        "modified_text": text,
    }
    return ToneResponse(**response_data)
