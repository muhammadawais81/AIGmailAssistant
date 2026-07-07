from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import GrammarResponse
from ..config import get_settings

settings = get_settings()


def _improve_grammar_impl(text: str) -> str:
    return call_openai_json(
        PromptManager.get_grammar_prompt(),
        f"Text to improve: {text}",
        max_tokens=1500,
    )


@function_tool
def improve_grammar_tool(text: str) -> str:
    """Improves grammar, spelling, sentence structure, and professionalism of text."""
    return _improve_grammar_impl(text)


grammar_agent = Agent(
    name="GrammarAgent",
    instructions="You are an expert English editor. Use the improve_grammar_tool to enhance text.",
    tools=[improve_grammar_tool],
    model=settings.OPENAI_MODEL,
)


async def improve_grammar(text: str) -> GrammarResponse:
    raw = _improve_grammar_impl(text)
    response_data = parse_llm_json(raw) or {
        "original_text": text,
        "corrected_text": text,
        "changes": [],
    }
    return GrammarResponse(**response_data)
