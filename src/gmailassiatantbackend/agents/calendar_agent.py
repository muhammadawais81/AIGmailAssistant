from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import CalendarResponse
from ..config import get_settings

settings = get_settings()


def _extract_calendar_impl(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    date: str | None = None,
) -> str:
    user_content = f"""
Subject: {email_subject}
From: {from_email or 'Unknown'}
Date: {date or 'Unknown'}

Body:
{email_body}
""".strip()
    return call_openai_json(PromptManager.get_calendar_agent_prompt(), user_content, max_tokens=1500)


@function_tool
def extract_calendar_events_tool(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    date: str | None = None,
) -> str:
    """Extracts calendar events from an email."""
    return _extract_calendar_impl(email_subject, email_body, from_email, date)


calendar_agent = Agent(
    name="CalendarAgent",
    instructions="You are an expert calendar event extractor. Use the extract_calendar_events_tool to pull event info from emails.",
    tools=[extract_calendar_events_tool],
    model=settings.OPENAI_MODEL,
)


async def extract_calendar(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    date: str | None = None,
) -> CalendarResponse:
    raw = _extract_calendar_impl(email_subject, email_body, from_email, date)
    response_data = parse_llm_json(raw) or {
        "has_meeting": False,
        "events": [],
    }
    return CalendarResponse(**response_data)
