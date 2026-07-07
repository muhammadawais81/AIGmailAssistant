from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import SpamResponse
from ..config import get_settings

settings = get_settings()


def _detect_spam_impl(email_subject: str, email_body: str, from_email: str | None = None) -> str:
    user_content = f"""
Subject: {email_subject}
From: {from_email or 'Unknown'}

Body:
{email_body}
""".strip()
    return call_openai_json(PromptManager.get_spam_detector_prompt(), user_content, max_tokens=1000)


@function_tool
def detect_spam_tool(email_subject: str, email_body: str, from_email: str | None = None) -> str:
    """Detects if an email is spam, phishing, or safe."""
    return _detect_spam_impl(email_subject, email_body, from_email)


spam_agent = Agent(
    name="SpamAgent",
    instructions="You are an expert spam and phishing detector. Use the detect_spam_tool to analyze emails.",
    tools=[detect_spam_tool],
    model=settings.OPENAI_MODEL,
)


async def detect_spam(email_subject: str, email_body: str, from_email: str | None = None) -> SpamResponse:
    raw = _detect_spam_impl(email_subject, email_body, from_email)
    response_data = parse_llm_json(raw) or {
        "status": "safe",
        "risk_score": 0.0,
        "reason": "Could not analyze email for spam.",
        "recommendation": "Proceed with caution",
    }
    return SpamResponse(**response_data)
