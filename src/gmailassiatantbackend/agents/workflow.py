from .summarizer_agent import summarize_email
from .classifier_agent import classify_email
from .priority_agent import detect_priority
from .task_agent import extract_tasks
from .calendar_agent import extract_calendar
from ..schemas.ai import AnalyzeResponse


class EmailAnalysisWorkflow:
    async def execute(
        self,
        email_subject: str,
        email_body: str,
        from_email: str | None = None,
        to_emails: list[str] | None = None,
        date: str | None = None,
    ) -> AnalyzeResponse:
        classification = await classify_email(email_subject, email_body, from_email)
        priority = await detect_priority(email_subject, email_body, from_email)
        summary = await summarize_email(email_subject, email_body, from_email, to_emails, date)
        tasks = await extract_tasks(email_subject, email_body, from_email, date)
        calendar = await extract_calendar(email_subject, email_body, from_email, date)

        return AnalyzeResponse(
            classification=classification,
            priority=priority,
            summary=summary,
            tasks=tasks,
            calendar=calendar
        )
