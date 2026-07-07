from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import ClassifyResponse
from ..config import get_settings

settings = get_settings()


def _classify_email_impl(email_subject: str, email_body: str, from_email: str | None = None) -> str:
    user_content = f"""
Subject: {email_subject}
From: {from_email or 'Unknown'}

Body:
{email_body}
""".strip()
    return call_openai_json(PromptManager.get_classifier_prompt(), user_content, max_tokens=1000)


@function_tool
def classify_email_tool(email_subject: str, email_body: str, from_email: str | None = None) -> str:
    """Classifies an email into one of several categories."""
    return _classify_email_impl(email_subject, email_body, from_email)


classifier_agent = Agent(
    name="ClassifierAgent",
    instructions="You are an expert email classifier. Use the classify_email_tool to categorize emails.",
    tools=[classify_email_tool],
    model=settings.OPENAI_MODEL,
)


async def classify_email(email_subject: str, email_body: str, from_email: str | None = None) -> ClassifyResponse:
    raw = _classify_email_impl(email_subject, email_body, from_email)
    response_data = parse_llm_json(raw) or {
        "category": "work",
        "confidence": 0.5,
        "reasoning": "Could not classify email automatically.",
    }
    return ClassifyResponse(**response_data)
