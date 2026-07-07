from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import TasksResponse
from ..config import get_settings

settings = get_settings()


def _extract_tasks_impl(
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
    return call_openai_json(PromptManager.get_task_extractor_prompt(), user_content, max_tokens=2000)


@function_tool
def extract_tasks_tool(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    date: str | None = None,
) -> str:
    """Extracts tasks, deadlines, meetings, and other actionable info from an email."""
    return _extract_tasks_impl(email_subject, email_body, from_email, date)


task_agent = Agent(
    name="TaskAgent",
    instructions="You are an expert task extractor. Use the extract_tasks_tool to pull actionable info from emails.",
    tools=[extract_tasks_tool],
    model=settings.OPENAI_MODEL,
)


async def extract_tasks(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    date: str | None = None,
) -> TasksResponse:
    raw = _extract_tasks_impl(email_subject, email_body, from_email, date)
    response_data = parse_llm_json(raw) or {
        "tasks": [],
        "deadlines": [],
        "meetings": [],
        "phone_numbers": [],
        "addresses": [],
        "urls": [],
        "people": [],
    }
    return TasksResponse(**response_data)
