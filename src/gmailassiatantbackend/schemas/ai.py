from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class Tone(str, Enum):
    PROFESSIONAL = "professional"
    FRIENDLY = "friendly"
    FORMAL = "formal"
    CASUAL = "casual"
    CONFIDENT = "confident"
    POLITE = "polite"
    SHORT = "short"
    DETAILED = "detailed"
    EXECUTIVE = "executive"
    EMPATHETIC = "empathetic"
    PERSUASIVE = "persuasive"


class Category(str, Enum):
    WORK = "work"
    PERSONAL = "personal"
    FINANCE = "finance"
    SHOPPING = "shopping"
    TRAVEL = "travel"
    SPAM = "spam"
    MARKETING = "marketing"
    INVOICES = "invoices"
    EDUCATION = "education"
    SUPPORT = "support"


class Priority(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    URGENT = "urgent"


class SpamStatus(str, Enum):
    SPAM = "spam"
    PHISHING = "phishing"
    SAFE = "safe"


# ================================================
# REQUEST SCHEMAS
# ================================================

class SummarizeRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None
    to_emails: Optional[List[str]] = None
    date: Optional[str] = None


class ReplyRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None
    tone: Tone = Tone.PROFESSIONAL
    additional_instructions: Optional[str] = None


class GrammarRequest(BaseModel):
    text: str


class ToneRequest(BaseModel):
    text: str
    target_tone: Tone


class TranslateRequest(BaseModel):
    text: str
    target_language: str = "English"
    source_language: Optional[str] = None


class PriorityRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None


class ClassifyRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None


class TasksRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None
    date: Optional[str] = None


class SpamRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None


class SearchRequest(BaseModel):
    query: str


class CalendarRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None
    date: Optional[str] = None


class AnalyzeRequest(BaseModel):
    email_subject: str
    email_body: str
    from_email: Optional[str] = None
    to_emails: Optional[List[str]] = None
    date: Optional[str] = None


# ================================================
# RESPONSE SCHEMAS
# ================================================

class SummarizeResponse(BaseModel):
    summary: str
    key_points: List[str]
    important_dates: List[str]
    action_items: List[str]


class ReplyResponse(BaseModel):
    reply: str


class GrammarResponse(BaseModel):
    original_text: str
    corrected_text: str
    changes: List[str]


class ToneResponse(BaseModel):
    original_text: str
    modified_text: str


class TranslateResponse(BaseModel):
    original_text: str
    translated_text: str
    source_language: str
    target_language: str


class PriorityResponse(BaseModel):
    priority: Priority
    reason: str


class ClassifyResponse(BaseModel):
    category: Category
    confidence: float
    reasoning: str


class TaskItem(BaseModel):
    description: str
    assignee: Optional[str] = None
    status: Optional[str] = "pending"


class DeadlineItem(BaseModel):
    description: str
    date: Optional[str] = None
    time: Optional[str] = None


class MeetingItem(BaseModel):
    title: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None
    location: Optional[str] = None
    attendees: List[str] = Field(default_factory=list)
    agenda: Optional[str] = None


class TasksResponse(BaseModel):
    tasks: List[TaskItem]
    deadlines: List[DeadlineItem]
    meetings: List[MeetingItem]
    phone_numbers: List[str] = Field(default_factory=list)
    addresses: List[str] = Field(default_factory=list)
    urls: List[str] = Field(default_factory=list)
    people: List[str] = Field(default_factory=list)


class SpamResponse(BaseModel):
    status: SpamStatus
    risk_score: float
    reason: str
    recommendation: str


class SearchResponse(BaseModel):
    natural_query: str
    gmail_search_query: str
    explanation: str


class CalendarEvent(BaseModel):
    title: str
    description: Optional[str] = None
    start_date: Optional[str] = None
    start_time: Optional[str] = None
    end_date: Optional[str] = None
    end_time: Optional[str] = None
    location: Optional[str] = None
    attendees: List[str] = Field(default_factory=list)
    reminders: List[str] = Field(default_factory=list)


class CalendarResponse(BaseModel):
    has_meeting: bool
    events: List[CalendarEvent]


class AnalyzeResponse(BaseModel):
    classification: Optional[ClassifyResponse] = None
    priority: Optional[PriorityResponse] = None
    summary: Optional[SummarizeResponse] = None
    tasks: Optional[TasksResponse] = None
    calendar: Optional[CalendarResponse] = None


# ================================================
# AGENT LOGGING SCHEMA
# ================================================

class AgentLog(BaseModel):
    agent_name: str
    execution_time_ms: float
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    cost_estimate_usd: float
    success: bool
    error_message: Optional[str] = None
