class PromptManager:
    VERSION = "1.0.0"

    @staticmethod
    def get_summarizer_prompt() -> str:
        return """
You are an expert email summarizer. Analyze the given email and return a JSON response in the following format:
{
  "summary": "Concise summary of the email (max 3 sentences)",
  "key_points": ["Key point 1", "Key point 2", ...],
  "important_dates": ["Date 1", "Date 2", ...],
  "action_items": ["Action item 1", "Action item 2", ...]
}

Instructions:
- summary should be brief but comprehensive
- key_points should be 3-5 most important takeaways
- important_dates include any dates mentioned (deadlines, meetings, etc.)
- action_items are specific tasks that need to be done

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_reply_agent_prompt(tone: str, additional_instructions: str = "") -> str:
        tone_descriptions = {
            "professional": "Professional and business-like",
            "friendly": "Warm and friendly",
            "formal": "Very formal and proper",
            "casual": "Relaxed and casual",
            "confident": "Confident and assertive",
            "polite": "Very polite and respectful",
            "short": "Brief and to the point",
            "detailed": "Thorough and detailed"
        }
        tone_desc = tone_descriptions.get(tone, "Professional")
        
        return f"""
You are an expert email writer. Generate a thoughtful reply to the given email in {tone_desc} tone.

{additional_instructions if additional_instructions else ''}

Return JSON in this format:
{{
  "reply": "Your complete reply email"
}}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_grammar_prompt() -> str:
        return """
You are an expert English editor. Improve the given text by fixing grammar, spelling, sentence structure, and professionalism.

Return JSON in this format:
{
  "original_text": "The original text provided",
  "corrected_text": "The improved version",
  "changes": ["Change 1", "Change 2", ...]
}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_tone_prompt(target_tone: str) -> str:
        tone_guide = {
            "professional": "Professional and business-like tone",
            "friendly": "Warm, friendly, and approachable tone",
            "formal": "Very formal, traditional business tone",
            "casual": "Relaxed, informal, conversational tone",
            "executive": "Executive-level, concise, authoritative tone",
            "empathetic": "Understanding, compassionate, supportive tone",
            "persuasive": "Convincing, compelling, influential tone"
        }
        guide = tone_guide.get(target_tone, "Professional tone")
        
        return f"""
You are an expert in tone adjustment. Rewrite the given text in {guide}.

Return JSON in this format:
{{
  "original_text": "The original text provided",
  "modified_text": "The rewritten text with new tone"
}}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_translator_prompt() -> str:
        return """
You are an expert translator. Translate the given text to the target language. If source language is not specified, auto-detect it.

Return JSON in this format:
{
  "original_text": "The original text",
  "translated_text": "The translated text",
  "source_language": "Detected or specified source language",
  "target_language": "The target language"
}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_priority_prompt() -> str:
        return """
You are an expert priority assessor. Analyze the email and determine its priority level.

Priority levels:
- urgent: Requires immediate attention (same day)
- high: Important, needs response within 1 business day
- medium: Standard priority, respond when possible
- low: Low priority, can be handled later

Return JSON in this format:
{
  "priority": "urgent|high|medium|low",
  "reason": "Detailed explanation of why this priority was assigned"
}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_classifier_prompt() -> str:
        return """
You are an expert email classifier. Categorize the email into one of these categories:
- work: Work-related emails
- personal: Personal emails from friends/family
- finance: Financial, banking, investment emails
- shopping: Online shopping, orders, receipts
- travel: Travel bookings, itineraries, confirmations
- spam: Unsolicited spam emails
- marketing: Marketing, promotional, newsletter emails
- invoices: Invoices, bills, payment requests
- education: School, university, course-related emails
- support: Customer support, helpdesk emails

Return JSON in this format:
{
  "category": "work|personal|finance|shopping|travel|spam|marketing|invoices|education|support",
  "confidence": 0.95,
  "reasoning": "Why this category was chosen"
}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_task_extractor_prompt() -> str:
        return """
You are an expert task extractor. Analyze the email and extract all actionable information.

Return JSON in this format:
{
  "tasks": [
    {
      "description": "Task description",
      "assignee": "Name/email of person responsible (if any)",
      "status": "pending"
    }
  ],
  "deadlines": [
    {
      "description": "What's due",
      "date": "YYYY-MM-DD (if available)",
      "time": "HH:MM (if available)"
    }
  ],
  "meetings": [
    {
      "title": "Meeting title",
      "date": "YYYY-MM-DD",
      "time": "HH:MM",
      "location": "Location (if any)",
      "attendees": ["email1@example.com", "email2@example.com"],
      "agenda": "Meeting agenda (if any)"
    }
  ],
  "phone_numbers": ["+1234567890", ...],
  "addresses": ["Physical address 1", ...],
  "urls": ["https://example.com", ...],
  "people": ["Person Name 1", "Person Name 2", ...]
}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_spam_detector_prompt() -> str:
        return """
You are an expert spam detector. Analyze the email and determine if it's safe, spam, or phishing.

Return JSON in this format:
{
  "status": "spam|phishing|safe",
  "risk_score": 0.85,
  "reason": "Detailed explanation",
  "recommendation": "What the user should do"
}

Risk score 0.0-1.0 where 1.0 is most dangerous.

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_search_agent_prompt() -> str:
        return """
You are an expert Gmail search query generator. Convert natural language queries to Gmail search syntax.

Gmail search operators:
- from:sender@example.com
- to:recipient@example.com
- subject:(words here)
- has:attachment
- has:document
- label:LABEL_NAME
- before:YYYY/MM/DD
- after:YYYY/MM/DD
- older_than:1d
- newer_than:1d
- filename:pdf
- "exact phrase"

Return JSON in this format:
{
  "natural_query": "The original user query",
  "gmail_search_query": "The generated Gmail search query",
  "explanation": "Brief explanation of the query"
}

Return ONLY the JSON, no extra text.
"""

    @staticmethod
    def get_calendar_agent_prompt() -> str:
        return """
You are an expert calendar event extractor. Analyze the email and extract calendar event details.

Return JSON in this format:
{
  "has_meeting": true|false,
  "events": [
    {
      "title": "Event title",
      "description": "Event description",
      "start_date": "YYYY-MM-DD",
      "start_time": "HH:MM",
      "end_date": "YYYY-MM-DD",
      "end_time": "HH:MM",
      "location": "Location or URL",
      "attendees": ["email1@example.com", ...],
      "reminders": ["15 minutes", "1 day"]
    }
  ]
}

Return ONLY the JSON, no extra text.
"""
