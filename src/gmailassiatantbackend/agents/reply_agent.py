from agents import Agent, function_tool
from .prompts import PromptManager
from .helpers import call_openai_json, parse_llm_json
from ..schemas.ai import ReplyResponse, Tone
from ..config import get_settings

settings = get_settings()


def _generate_reply_impl(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    tone: str = "professional",
    additional_instructions: str | None = None,
) -> str:
    user_content = f"""
Subject: {email_subject}
From: {from_email or 'Unknown'}

Email to reply to:
{email_body}
""".strip()
    return call_openai_json(
        PromptManager.get_reply_agent_prompt(tone, additional_instructions or ""),
        user_content,
        max_tokens=1500,
        temperature=0.7,
    )


@function_tool
def generate_reply_tool(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    tone: str = "professional",
    additional_instructions: str | None = None,
) -> str:
    """Generates a smart email reply with the specified tone."""
    return _generate_reply_impl(email_subject, email_body, from_email, tone, additional_instructions)


reply_agent = Agent(
    name="ReplyAgent",
    instructions="You are an expert email writer. Use the generate_reply_tool to create email replies.",
    tools=[generate_reply_tool],
    model=settings.OPENAI_MODEL,
)


async def generate_reply(
    email_subject: str,
    email_body: str,
    from_email: str | None = None,
    tone: Tone = Tone.PROFESSIONAL,
    additional_instructions: str | None = None,
) -> ReplyResponse:
    raw = _generate_reply_impl(
        email_subject,
        email_body,
        from_email,
        tone.value,
        additional_instructions,
    )
    response_data = parse_llm_json(raw) or {"reply": "Could not generate a reply for this email."}
    return ReplyResponse(**response_data)
