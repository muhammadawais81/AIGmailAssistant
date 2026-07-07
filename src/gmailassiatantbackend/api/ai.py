from fastapi import APIRouter, Depends
from ..auth.dependencies import get_current_user
from ..services.ai_service import AIService
from ..schemas.ai import (
    SummarizeRequest, SummarizeResponse,
    ReplyRequest, ReplyResponse,
    GrammarRequest, GrammarResponse,
    ToneRequest, ToneResponse,
    TranslateRequest, TranslateResponse,
    PriorityRequest, PriorityResponse,
    ClassifyRequest, ClassifyResponse,
    TasksRequest, TasksResponse,
    SpamRequest, SpamResponse,
    SearchRequest, SearchResponse,
    CalendarRequest, CalendarResponse,
    AnalyzeRequest, AnalyzeResponse
)

router = APIRouter(
    prefix="/api/ai",
    tags=["ai"],
    dependencies=[Depends(get_current_user)],
)


def get_ai_service() -> AIService:
    return AIService()


@router.post("/summarize", response_model=SummarizeResponse)
async def summarize_email(
    request: SummarizeRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.summarize_email(request)


@router.post("/reply", response_model=ReplyResponse)
async def generate_reply(
    request: ReplyRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.generate_reply(request)


@router.post("/grammar", response_model=GrammarResponse)
async def improve_grammar(
    request: GrammarRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.improve_grammar(request)


@router.post("/tone", response_model=ToneResponse)
async def adjust_tone(
    request: ToneRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.adjust_tone(request)


@router.post("/translate", response_model=TranslateResponse)
async def translate_text(
    request: TranslateRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.translate_text(request)


@router.post("/priority", response_model=PriorityResponse)
async def detect_priority(
    request: PriorityRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.detect_priority(request)


@router.post("/classify", response_model=ClassifyResponse)
async def classify_email(
    request: ClassifyRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.classify_email(request)


@router.post("/tasks", response_model=TasksResponse)
async def extract_tasks(
    request: TasksRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.extract_tasks(request)


@router.post("/spam", response_model=SpamResponse)
async def detect_spam(
    request: SpamRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.detect_spam(request)


@router.post("/search", response_model=SearchResponse)
async def generate_search_query(
    request: SearchRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.generate_search_query(request)


@router.post("/calendar", response_model=CalendarResponse)
async def extract_calendar(
    request: CalendarRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.extract_calendar(request)


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_email(
    request: AnalyzeRequest,
    service: AIService = Depends(get_ai_service)
):
    return await service.analyze_email(request)
