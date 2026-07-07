from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import PriorityResponse
from ..config import get_settings

settings = get_settings()


def _detect_priority_impl(email_subject: str, email_body: str, from_email: str | None = None) -> str:
    user_content = f"""
Subject: {email_subject}
From: {from_email or 'Unknown'}

Body:
{email_body}
""".strip()
    return call_openai_json(PromptManager.get_priority_prompt(), user_content, max_tokens=1000)


@function_tool
def detect_priority_tool(email_subject: str, email_body: str, from_email: str | None = None) -> str:
    """Determines the priority level of an email."""
    return _detect_priority_impl(email_subject, email_body, from_email)


priority_agent = Agent(
    name="PriorityAgent",
    instructions="You are an expert priority assessor. Use the detect_priority_tool to determine email priority.",
    tools=[detect_priority_tool],
    model=settings.OPENAI_MODEL,
)


async def detect_priority(email_subject: str, email_body: str, from_email: str | None = None) -> PriorityResponse:
    raw = _detect_priority_impl(email_subject, email_body, from_email)
    response_data = parse_llm_json(raw) or {
        "priority": "medium",
        "reason": "Could not determine priority automatically.",
    }
    return PriorityResponse(**response_data)
