from ..agents import (
    summarize_email,
    generate_reply,
    improve_grammar,
    adjust_tone,
    translate_text,
    detect_priority,
    classify_email,
    extract_tasks,
    generate_search_query,
    detect_spam,
    extract_calendar,
    EmailAnalysisWorkflow
)
from ..schemas.ai import (
    SummarizeRequest,
    SummarizeResponse,
    ReplyRequest,
    ReplyResponse,
    GrammarRequest,
    GrammarResponse,
    ToneRequest,
    ToneResponse,
    TranslateRequest,
    TranslateResponse,
    PriorityRequest,
    PriorityResponse,
    ClassifyRequest,
    ClassifyResponse,
    TasksRequest,
    TasksResponse,
    SpamRequest,
    SpamResponse,
    SearchRequest,
    SearchResponse,
    CalendarRequest,
    CalendarResponse,
    AnalyzeRequest,
    AnalyzeResponse
)


class AIService:
    def __init__(self):
        self.workflow = EmailAnalysisWorkflow()

    async def summarize_email(self, request: SummarizeRequest) -> SummarizeResponse:
        return await summarize_email(
            request.email_subject,
            request.email_body,
            request.from_email,
            request.to_emails,
            request.date
        )

    async def generate_reply(self, request: ReplyRequest) -> ReplyResponse:
        return await generate_reply(
            request.email_subject,
            request.email_body,
            request.from_email,
            request.tone,
            request.additional_instructions
        )

    async def improve_grammar(self, request: GrammarRequest) -> GrammarResponse:
        return await improve_grammar(request.text)

    async def adjust_tone(self, request: ToneRequest) -> ToneResponse:
        return await adjust_tone(request.text, request.target_tone)

    async def translate_text(self, request: TranslateRequest) -> TranslateResponse:
        return await translate_text(
            request.text,
            request.target_language,
            request.source_language
        )

    async def detect_priority(self, request: PriorityRequest) -> PriorityResponse:
        return await detect_priority(request.email_subject, request.email_body, request.from_email)

    async def classify_email(self, request: ClassifyRequest) -> ClassifyResponse:
        return await classify_email(request.email_subject, request.email_body, request.from_email)

    async def extract_tasks(self, request: TasksRequest) -> TasksResponse:
        return await extract_tasks(
            request.email_subject,
            request.email_body,
            request.from_email,
            request.date
        )

    async def detect_spam(self, request: SpamRequest) -> SpamResponse:
        return await detect_spam(request.email_subject, request.email_body, request.from_email)

    async def generate_search_query(self, request: SearchRequest) -> SearchResponse:
        return await generate_search_query(request.query)

    async def extract_calendar(self, request: CalendarRequest) -> CalendarResponse:
        return await extract_calendar(
            request.email_subject,
            request.email_body,
            request.from_email,
            request.date
        )

    async def analyze_email(self, request: AnalyzeRequest) -> AnalyzeResponse:
        return await self.workflow.execute(
            request.email_subject,
            request.email_body,
            request.from_email,
            request.to_emails,
            request.date
        )
