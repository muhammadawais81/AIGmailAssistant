from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import SearchResponse
from ..config import get_settings

settings = get_settings()


def _generate_search_query_impl(query: str) -> str:
    return call_openai_json(
        PromptManager.get_search_agent_prompt(),
        f"User query: {query}",
        max_tokens=500,
    )


@function_tool
def generate_search_query_tool(query: str) -> str:
    """Converts a natural language query into a Gmail search query."""
    return _generate_search_query_impl(query)


search_agent = Agent(
    name="SearchAgent",
    instructions="You are an expert Gmail search query generator. Use the generate_search_query_tool to convert natural language to Gmail queries.",
    tools=[generate_search_query_tool],
    model=settings.OPENAI_MODEL,
)


async def generate_search_query(query: str) -> SearchResponse:
    raw = _generate_search_query_impl(query)
    response_data = parse_llm_json(raw) or {
        "natural_query": query,
        "gmail_search_query": query,
        "explanation": "Could not generate Gmail search query.",
    }
    return SearchResponse(**response_data)
