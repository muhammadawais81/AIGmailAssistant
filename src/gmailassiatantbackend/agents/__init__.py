from agents import Agent, function_tool
from .prompts import PromptManager
from .summarizer_agent import summarize_email, summarizer_agent
from .reply_agent import generate_reply, reply_agent
from .grammar_agent import improve_grammar, grammar_agent
from .tone_agent import adjust_tone, tone_agent
from .translator_agent import translate_text, translator_agent
from .priority_agent import detect_priority, priority_agent
from .classifier_agent import classify_email, classifier_agent
from .task_agent import extract_tasks, task_agent
from .search_agent import generate_search_query, search_agent
from .spam_agent import detect_spam, spam_agent
from .calendar_agent import extract_calendar, calendar_agent
from .workflow import EmailAnalysisWorkflow

__all__ = [
    "Agent",
    "function_tool",
    "PromptManager",
    "summarizer_agent",
    "reply_agent",
    "grammar_agent",
    "tone_agent",
    "translator_agent",
    "priority_agent",
    "classifier_agent",
    "task_agent",
    "search_agent",
    "spam_agent",
    "calendar_agent",
    "summarize_email",
    "generate_reply",
    "improve_grammar",
    "adjust_tone",
    "translate_text",
    "detect_priority",
    "classify_email",
    "extract_tasks",
    "generate_search_query",
    "detect_spam",
    "extract_calendar",
    "EmailAnalysisWorkflow"
]
