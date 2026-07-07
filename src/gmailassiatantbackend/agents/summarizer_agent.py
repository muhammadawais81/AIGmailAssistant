from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import SummarizeResponse
from ..config import get_settings

settings = get_settings()


def _summarize_email_impl(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    to_emails: list[str] | None = None,
    date: str | None = None,
) -> str:
    user_content = f"""
Subject: {email_subject}
From: {from_email or 'Unknown'}
To: {', '.join(to_emails) if to_emails else 'Unknown'}
Date: {date or 'Unknown'}

Body:
{email_body}
""".strip()
    return call_openai_json(PromptManager.get_summarizer_prompt(), user_content, max_tokens=1500)


@function_tool
def summarize_email_tool(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    to_emails: list[str] | None = None,
    date: str | None = None,
) -> str:
    """Summarizes an email and extracts key points, important dates, and action items."""
    return _summarize_email_impl(email_subject, email_body, from_email, to_emails, date)


summarizer_agent = Agent(
    name="SummarizerAgent",
    instructions="You are an expert email summarizer. Use the summarize_email_tool to summarize emails.",
    tools=[summarize_email_tool],
    model=settings.OPENAI_MODEL,
)


async def summarize_email(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    to_emails: list[str] | None = None,
    date: str | None = None,
) -> SummarizeResponse:
    raw = _summarize_email_impl(email_subject, email_body, from_email, to_emails, date)
    response_data = parse_llm_json(raw) or {
        "summary": email_body[:500] if email_body else "No email content available to summarize.",
        "key_points": [],
        "important_dates": [],
        "action_items": [],
    }
    return SummarizeResponse(**response_data)
