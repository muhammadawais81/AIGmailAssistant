# Frontend API Reference

Complete API documentation for integrating the AI Gmail Assistant backend with your frontend!

**Base URL (local):** `http://localhost:8000`

---

## 🔐 Authentication Overview

Most routes require a JWT obtained from `POST /api/auth/google`. Send it on every protected request:

```http
Authorization: Bearer YOUR_JWT_TOKEN
```

### Public routes (no token required)

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Welcome / backend online check |
| `/api/auth/health` | GET | Auth service health check |
| `/api/auth/google` | POST | Exchange Google OAuth code for JWT |

### Protected routes (token required — returns `401` if missing or invalid)

| Route prefix | Purpose |
|--------------|---------|
| `/api/auth/me` | Current user profile |
| `/api/debug/*` | Debug / OAuth config (authenticated only) |
| `/api/gmail/*` | Gmail read, send, labels, attachments |
| `/api/ai/*` | All AI features (summarize, reply, analyze, etc.) |

**401 Unauthorized response (no or invalid token):**

```json
{
  "detail": "Not authenticated"
}
```

or

```json
{
  "detail": "Could not validate credentials"
}
```

### Google OAuth setup (frontend)

1. Set `NEXT_PUBLIC_GOOGLE_CLIENT_ID` in `.env` (and `.env.local` if you use one).
2. **Important:** In Next.js, `.env.local` overrides `.env`. Do not leave a placeholder like `your-google-client-id-here` in `.env.local`.
3. Redirect URI must match backend `GOOGLE_REDIRECT_URI` (default: `http://localhost:3000/callback`).
4. Add the same redirect URI in [Google Cloud Console](https://console.cloud.google.com/) → APIs & Services → Credentials → OAuth 2.0 Client → **Authorized redirect URIs**.

**Example frontend login URL:**

```
https://accounts.google.com/o/oauth2/v2/auth?client_id=YOUR_CLIENT_ID&redirect_uri=http%3A%2F%2Flocalhost%3A3000%2Fcallback&response_type=code&scope=openid%20email%20profile%20https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgmail.readonly%20https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgmail.send&access_type=offline&prompt=consent
```

After Google redirects with `?code=...`, send that code to `POST /api/auth/google` and store the returned JWT (e.g. in `localStorage`).

---

## 🌐API # 1: Welcome Route

**(Check if backend is online)**

📌route: /

👉method: get

👉Query Parameter: None

👉Query URL: /

👉api body: None

👉Api output:
_____________________________

{
  "message": "Welcome to AI Gmail Assistant Backend!"
}

_____________________________

---

## 🌐API # 2: Auth Health Check

**(Verify auth endpoints are working)**

📌route: /api/auth/health

👉method: get

👉Query Parameter: None

👉Query URL: /api/auth/health

👉api body: None

👉Api output:
_____________________________

{
  "status": "ok"
}

_____________________________

---

## 🌐API # 3: Google OAuth Login

**(Exchange Google OAuth authorization code for JWT and user profile)**

📌route: /api/auth/google

👉method: post

👉Query Parameter: None

👉Query URL: /api/auth/google

👉api body:
______________________

{
  "code": "4/0Ae... (Google OAuth authorization code)"
}

_____________________________

👉Api output:
_____________________________

{
  "success": true,
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9... (JWT token)",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe"
  }
}

_____________________________

---

## 🌐API # 4: Get Current User

**(Get authenticated user's profile using JWT)**

📌route: /api/auth/me

👉method: get

👉Query Parameter: None

👉Query URL: /api/auth/me

👉api body: None

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉Api output:
_____________________________

{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe"
}

_____________________________

---

## 🌐API # 5: Logout

**(Note: JWT remains valid until expiry; client should remove token from storage)**

📌route: /api/auth/logout

👉method: post

👉Query Parameter: None

👉Query URL: /api/auth/logout

👉api body: None

👉Api output:
_____________________________

{
  "success": true,
  "message": "Logged out successfully"
}

_____________________________

---

## 🌐API # 6: Get Debug Settings

**(Get OAuth config for authenticated users — not public)**

📌route: /api/debug/settings

👉method: get

👉Query Parameter: None

👉Query URL: /api/debug/settings

👉api body: None

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉Api output:
_____________________________

{
  "GOOGLE_CLIENT_ID": "your-client-id.apps.googleusercontent.com",
  "GOOGLE_REDIRECT_URI": "http://localhost:3000/callback",
  "FRONTEND_URL": "http://localhost:3000"
}

_____________________________

---

## 🌐API # 7: List Emails

**(Get a paginated list of emails from Gmail)**

📌route: /api/gmail/emails

👉method: get

👉Query Parameter:
- page_token (optional): Pagination token from previous response
- limit (optional, default=20): Number of emails per page
- label (optional): Filter by Gmail label (e.g., INBOX, SENT, STARRED)

👉Query URL: /api/gmail/emails?limit=20&label=INBOX

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "emails": [
    {
      "id": "1862a8c73d2e1f5a",
      "thread_id": "1862a8c73d2e1f5a",
      "subject": "Project Update",
      "from_email": "John Doe <john@example.com>",
      "to": ["user@example.com"],
      "cc": null,
      "bcc": null,
      "date": "2026-06-29T10:30:00Z",
      "snippet": "Hi team, here's the latest project update...",
      "body_plain": "Full plain text body here...",
      "body_html": "<p>Full HTML body here...</p>",
      "labels": ["INBOX", "UNREAD"],
      "has_attachments": false,
      "is_unread": true,
      "is_starred": false,
      "attachments": []
    }
  ],
  "next_page_token": "GkI0... (Pagination token for next page)",
  "result_size_estimate": 150
}

_____________________________

---

## 🌐API # 8: Get Single Email

**(Get detailed information about a specific email by ID)**

📌route: /api/gmail/emails/{email_id}

👉method: get

👉Query Parameter: None

👉Query URL: /api/gmail/emails/1862a8c73d2e1f5a

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "id": "1862a8c73d2e1f5a",
  "thread_id": "1862a8c73d2e1f5a",
  "subject": "Project Update",
  "from_email": "John Doe <john@example.com>",
  "to": ["user@example.com"],
  "cc": null,
  "bcc": null,
  "date": "2026-06-29T10:30:00Z",
  "snippet": "Hi team, here's the latest project update...",
  "body_plain": "Full plain text body here...",
  "body_html": "<p>Full HTML body here...</p>",
  "labels": ["INBOX", "UNREAD"],
  "has_attachments": false,
  "is_unread": true,
  "is_starred": false,
  "attachments": []
}

_____________________________

---

## 🌐API # 9: Search Emails

**(Search Gmail using Gmail search syntax or natural language processed by AI)**

📌route: /api/gmail/search

👉method: get

👉Query Parameter:
- q (required): Search query (use Gmail syntax or natural language)
- page_token (optional): Pagination token
- limit (optional, default=20): Number of results

👉Query URL: /api/gmail/search?q=from:john@example.com&limit=20

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "emails": [
    {
      "id": "1862a8c73d2e1f5a",
      "thread_id": "1862a8c73d2e1f5a",
      "subject": "Project Update",
      "from_email": "John Doe <john@example.com>",
      "to": ["user@example.com"],
      "cc": null,
      "bcc": null,
      "date": "2026-06-29T10:30:00Z",
      "snippet": "Hi team, here's the latest project update...",
      "body_plain": "Full plain text body here...",
      "body_html": "<p>Full HTML body here...</p>",
      "labels": ["INBOX", "UNREAD"],
      "has_attachments": false,
      "is_unread": true,
      "is_starred": false,
      "attachments": []
    }
  ],
  "next_page_token": "GkI0...",
  "result_size_estimate": 5
}

_____________________________

---

## 🌐API # 10: Send Email

**(Compose and send a new email via Gmail)**

📌route: /api/gmail/send

👉method: post

👉Query Parameter: None

👉Query URL: /api/gmail/send

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "to": ["recipient1@example.com", "recipient2@example.com"],
  "cc": ["cc@example.com"],
  "bcc": ["bcc@example.com"],
  "subject": "Hello from AI Gmail Assistant",
  "body": "This is a test email sent from the AI Gmail Assistant!"
}

_____________________________

👉Api output:
_____________________________

{
  "id": "1862a8c73d2e1f5a",
  "threadId": "1862a8c73d2e1f5a"
}

_____________________________

---

## 🌐API # 11: Save Draft

**(Save an email as a draft without sending)**

📌route: /api/gmail/draft

👉method: post

👉Query Parameter: None

👉Query URL: /api/gmail/draft

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "to": ["recipient@example.com"],
  "cc": null,
  "bcc": null,
  "subject": "Draft Subject",
  "body": "Draft email body here..."
}

_____________________________

👉Api output:
_____________________________

{
  "id": "r-1234567890",
  "messageId": "1862a8c73d2e1f5a"
}

_____________________________

---

## 🌐API # 12: Delete Email

**(Move an email to trash)**

📌route: /api/gmail/emails/{email_id}

👉method: delete

👉Query Parameter: None

👉Query URL: /api/gmail/emails/1862a8c73d2e1f5a

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "success": true
}

_____________________________

---

## 🌐API # 13: Archive Email

**(Remove email from INBOX label)**

📌route: /api/gmail/archive/{email_id}

👉method: post

👉Query Parameter: None

👉Query URL: /api/gmail/archive/1862a8c73d2e1f5a

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "success": true
}

_____________________________

---

## 🌐API # 14: Mark as Read

**(Mark an email as read by removing UNREAD label)**

📌route: /api/gmail/read/{email_id}

👉method: post

👉Query Parameter: None

👉Query URL: /api/gmail/read/1862a8c73d2e1f5a

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "success": true
}

_____________________________

---

## 🌐API # 15: Mark as Unread

**(Mark an email as unread by adding UNREAD label)**

📌route: /api/gmail/unread/{email_id}

👉method: post

👉Query Parameter: None

👉Query URL: /api/gmail/unread/1862a8c73d2e1f5a

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "success": true
}

_____________________________

---

## 🌐API # 16: Star Email

**(Add STARRED label to email)**

📌route: /api/gmail/star/{email_id}

👉method: post

👉Query Parameter: None

👉Query URL: /api/gmail/star/1862a8c73d2e1f5a

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "success": true
}

_____________________________

---

## 🌐API # 17: Unstar Email

**(Remove STARRED label from email)**

📌route: /api/gmail/unstar/{email_id}

👉method: post

👉Query Parameter: None

👉Query URL: /api/gmail/unstar/1862a8c73d2e1f5a

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

{
  "success": true
}

_____________________________

---

## 🌐API # 18: Get Gmail Labels

**(Get list of all labels available in user's Gmail account)**

📌route: /api/gmail/labels

👉method: get

👉Query Parameter: None

👉Query URL: /api/gmail/labels

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output:
_____________________________

[
  {
    "id": "INBOX",
    "name": "INBOX",
    "type": "system"
  },
  {
    "id": "SENT",
    "name": "SENT",
    "type": "system"
  },
  {
    "id": "Label_123",
    "name": "Work",
    "type": "user"
  }
]

_____________________________

---

## 🌐API # 19: Download Attachment

**(Download an attachment from an email)**

📌route: /api/gmail/attachments/{email_id}/{attachment_id}

👉method: get

👉Query Parameter: None

👉Query URL: /api/gmail/attachments/1862a8c73d2e1f5a/attachment_id_123

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body: None

👉Api output: File download (stream)

Headers:
- Content-Type: MIME type of attachment
- Content-Disposition: attachment; filename="filename.ext"

---

## 🌐API # 20: Summarize Email

**(AI-powered email summarization)**

📌route: /api/ai/summarize

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/summarize

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "Project Update Meeting",
  "email_body": "Hi team,\n\nJust a reminder that we have our weekly project update meeting tomorrow at 3 PM ET in Conference Room B.\n\nPlease come prepared with your weekly status reports.\n\nBest regards,\nSarah",
  "from_email": "Sarah Johnson <sarah@example.com>",
  "to_emails": ["team@example.com"],
  "date": "2026-06-29"
}

_____________________________

👉Api output:
_____________________________

{
  "summary": "Sarah reminds the team about a weekly project update meeting tomorrow at 3 PM ET in Conference Room B and asks everyone to come prepared with weekly status reports.",
  "key_points": [
    "Weekly project update meeting tomorrow at 3 PM ET",
    "Meeting in Conference Room B",
    "Come prepared with weekly status reports"
  ],
  "important_dates": ["Tomorrow (June 30, 2026)"],
  "action_items": ["Prepare weekly status report", "Attend project update meeting"]
}

_____________________________

---

## 🌐API # 21: Generate Reply

**(AI-generated email replies with customizable tone)**

📌route: /api/ai/reply

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/reply

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "Project Update Meeting",
  "email_body": "Hi team,\n\nJust a reminder that we have our weekly project update meeting tomorrow at 3 PM ET in Conference Room B.\n\nPlease come prepared with your weekly status reports.\n\nBest regards,\nSarah",
  "from_email": "Sarah Johnson <sarah@example.com>",
  "tone": "professional",
  "additional_instructions": "Confirm that you will attend and that your status report is ready"
}

_____________________________

👉Api output:
_____________________________

{
  "reply": "Hi Sarah,\n\nThank you for the reminder!\n\nI confirm that I will be attending tomorrow's 3 PM ET project update meeting in Conference Room B. My weekly status report is complete and ready to be shared.\n\nBest regards,\n[Your Name]"
}

_____________________________

Supported tones:
- professional
- friendly
- formal
- casual
- confident
- polite
- short
- detailed
- executive
- empathetic
- persuasive

---

## 🌐API # 22: Improve Grammar

**(AI-powered grammar, spelling, and professionalism check)**

📌route: /api/ai/grammar

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/grammar

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "text": "hi their, i wana ask u abt the meetin tommorow"
}

_____________________________

👉Api output:
_____________________________

{
  "original_text": "hi their, i wana ask u abt the meetin tommorow",
  "corrected_text": "Hi there, I want to ask you about the meeting tomorrow.",
  "changes": [
    "Capitalized 'hi' → 'Hi'",
    "Fixed 'their' → 'there'",
    "Fixed 'wana' → 'want to'",
    "Fixed 'u' → 'you'",
    "Fixed 'abt' → 'about'",
    "Fixed 'meetin' → 'meeting'",
    "Fixed 'tommorow' → 'tomorrow'",
    "Added proper punctuation"
  ]
}

_____________________________

---

## 🌐API # 23: Adjust Tone

**(AI-powered tone adjustment)**

📌route: /api/ai/tone

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/tone

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "text": "Hey, can u send me the files ASAP?",
  "target_tone": "professional"
}

_____________________________

👉Api output:
_____________________________

{
  "original_text": "Hey, can u send me the files ASAP?",
  "modified_text": "Could you please send me the files as soon as possible?"
}

_____________________________

---

## 🌐API # 24: Translate Text

**(AI-powered translation with auto-detection)**

📌route: /api/ai/translate

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/translate

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "text": "Hello, how are you doing today?",
  "target_language": "Spanish",
  "source_language": null
}

_____________________________

👉Api output:
_____________________________

{
  "original_text": "Hello, how are you doing today?",
  "translated_text": "Hola, ¿cómo estás hoy?",
  "source_language": "English (auto-detected)",
  "target_language": "Spanish"
}

_____________________________

---

## 🌐API # 25: Detect Priority

**(AI-powered email priority detection)**

📌route: /api/ai/priority

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/priority

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "URGENT: Production Server Down",
  "email_body": "The main production server is experiencing critical downtime. Please respond immediately.\n\n- DevOps Team",
  "from_email": "devops@company.com"
}

_____________________________

👉Api output:
_____________________________

{
  "priority": "urgent",
  "reason": "Email is marked as 'URGENT' and describes a critical production server downtime requiring immediate attention."
}

_____________________________

Priority levels: urgent, high, medium, low

---

## 🌐API # 26: Classify Email

**(AI-powered email classification into categories)**

📌route: /api/ai/classify

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/classify

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "Invoice #INV-2026-0629",
  "email_body": "Please find attached invoice #INV-2026-0629 for services rendered in June 2026.\n\nDue date: July 15, 2026\n\nBest regards,\nAccounts Payable",
  "from_email": "accounts@company.com"
}

_____________________________

👉Api output:
_____________________________

{
  "category": "invoices",
  "confidence": 0.99,
  "reasoning": "Email subject contains 'Invoice', body references an invoice number, due date, and is from Accounts Payable department."
}

_____________________________

Categories: work, personal, finance, shopping, travel, spam, marketing, invoices, education, support

---

## 🌐API # 27: Extract Tasks

**(AI-powered task, deadline, meeting, and contact extraction)**

📌route: /api/ai/tasks

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/tasks

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "Q3 Planning Meeting",
  "email_body": "Hi team,\n\nWe have a Q3 planning meeting on July 5, 2026 at 10 AM ET in the Main Conference Room.\n\nPlease prepare your departmental Q3 plans and send them to me by July 1, 2026.\n\nContact Jane Doe at jane.doe@company.com or (555) 123-4567 if you have any questions.\n\nBest regards,\nMike",
  "from_email": "Mike Smith <mike@company.com>",
  "date": "2026-06-29"
}

_____________________________

👉Api output:
_____________________________

{
  "tasks": [
    {
      "description": "Prepare departmental Q3 plans",
      "assignee": null,
      "status": "pending"
    },
    {
      "description": "Send Q3 plans to Mike Smith by July 1, 2026",
      "assignee": "team@company.com",
      "status": "pending"
    }
  ],
  "deadlines": [
    {
      "description": "Send Q3 plans to Mike Smith",
      "date": "2026-07-01",
      "time": null
    }
  ],
  "meetings": [
    {
      "title": "Q3 Planning Meeting",
      "date": "2026-07-05",
      "time": "10:00",
      "location": "Main Conference Room",
      "attendees": [],
      "agenda": "Q3 Planning"
    }
  ],
  "phone_numbers": ["(555) 123-4567"],
  "addresses": [],
  "urls": [],
  "people": ["Jane Doe", "Mike Smith"]
}

_____________________________

---

## 🌐API # 28: Detect Spam

**(AI-powered spam and phishing detection)**

📌route: /api/ai/spam

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/spam

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "CONGRATULATIONS! You've won $1,000,000!",
  "email_body": "Click here NOW to claim your $1,000,000 prize! Limited time offer!\n\nhttp://totallylegit-prize-claim.com/claim",
  "from_email": "prize@randomemail123.com"
}

_____________________________

👉Api output:
_____________________________

{
  "status": "spam",
  "risk_score": 0.98,
  "reason": "Email contains a suspicious prize claim, an unknown external link, and is sent from an untrusted random email address.",
  "recommendation": "Do NOT click on any links in this email. Delete it immediately and mark as spam."
}

_____________________________

Status options: safe, spam, phishing

---

## 🌐API # 29: Generate Search Query

**(Convert natural language to Gmail search syntax)**

📌route: /api/ai/search

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/search

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "query": "Find emails from Sarah about the project from last month"
}

_____________________________

👉Api output:
_____________________________

{
  "natural_query": "Find emails from Sarah about the project from last month",
  "gmail_search_query": "from:sarah subject:project newer_than:1m",
  "explanation": "Filters emails sent by Sarah containing 'project' in the subject from within the last month."
}

_____________________________

---

## 🌐API # 30: Extract Calendar Events

**(AI-powered calendar event extraction from emails)**

📌route: /api/ai/calendar

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/calendar

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "Team Meeting - Q3 Planning",
  "email_body": "Hi everyone,\n\nLet's schedule our Q3 planning meeting for July 5, 2026, at 10 AM ET in the Main Conference Room. We'll go over departmental goals for the quarter.\n\nThanks,\nMike",
  "from_email": "mike@company.com",
  "date": "2026-06-29"
}

_____________________________

👉Api output:
_____________________________

{
  "has_meeting": true,
  "events": [
    {
      "title": "Team Meeting - Q3 Planning",
      "description": "Q3 planning meeting to go over departmental goals",
      "start_date": "2026-07-05",
      "start_time": "10:00",
      "end_date": null,
      "end_time": null,
      "location": "Main Conference Room",
      "attendees": [],
      "reminders": []
    }
  ]
}

_____________________________

---

## 🌐API # 31: Analyze Email (Multi-Agent Workflow)

**(Run all AI agents on an email and get a complete analysis)**

📌route: /api/ai/analyze

👉method: post

👉Query Parameter: None

👉Query URL: /api/ai/analyze

👉Authentication Header: Authorization: Bearer YOUR_JWT_TOKEN

👉api body:
______________________

{
  "email_subject": "Q3 Planning Meeting",
  "email_body": "Hi team,\n\nWe have a Q3 planning meeting on July 5, 2026 at 10 AM ET in the Main Conference Room.\n\nPlease prepare your departmental Q3 plans and send them to me by July 1, 2026.\n\nBest regards,\nMike",
  "from_email": "Mike Smith <mike@company.com>",
  "to_emails": ["team@company.com"],
  "date": "2026-06-29"
}

_____________________________

👉Api output:
_____________________________

{
  "classification": {
    "category": "work",
    "confidence": 0.99,
    "reasoning": "Email discusses a work planning meeting and tasks."
  },
  "priority": {
    "priority": "medium",
    "reason": "Email discusses a planning meeting with a task deadline."
  },
  "summary": {
    "summary": "Mike informs the team about a Q3 planning meeting on July 5, 2026 at 10 AM ET in the Main Conference Room and asks for departmental Q3 plans by July 1, 2026.",
    "key_points": [
      "Q3 planning meeting on July 5, 2026 at 10 AM ET",
      "Meeting location: Main Conference Room",
      "Prepare and send Q3 departmental plans by July 1, 2026"
    ],
    "important_dates": ["July 1, 2026", "July 5, 2026"],
    "action_items": [
      "Prepare Q3 departmental plans",
      "Send Q3 plans to Mike Smith by July 1, 2026",
      "Attend Q3 planning meeting"
    ]
  },
  "tasks": {
    "tasks": [
      {
        "description": "Prepare departmental Q3 plans",
        "assignee": null,
        "status": "pending"
      },
      {
        "description": "Send Q3 plans to Mike Smith by July 1, 2026",
        "assignee": "team@company.com",
        "status": "pending"
      }
    ],
    "deadlines": [
      {
        "description": "Send Q3 plans to Mike Smith",
        "date": "2026-07-01",
        "time": null
      }
    ],
    "meetings": [
      {
        "title": "Q3 Planning Meeting",
        "date": "2026-07-05",
        "time": "10:00",
        "location": "Main Conference Room",
        "attendees": [],
        "agenda": "Q3 Planning"
      }
    ],
    "phone_numbers": [],
    "addresses": [],
    "urls": [],
    "people": ["Mike Smith"]
  },
  "calendar": {
    "has_meeting": true,
    "events": [
      {
        "title": "Q3 Planning Meeting",
        "description": null,
        "start_date": "2026-07-05",
        "start_time": "10:00",
        "end_date": null,
        "end_time": null,
        "location": "Main Conference Room",
        "attendees": [],
        "reminders": []
      }
    ]
  }
}

_____________________________

---

## 💡 Tips for Frontend Developers

1. **Always send the JWT on protected routes**: Include `Authorization: Bearer <token>` for `/api/gmail/*`, `/api/ai/*`, `/api/auth/me`, and `/api/debug/*`. Unauthenticated requests return `401`.
2. **Store the token after login**: Save the JWT from `POST /api/auth/google` (e.g. `localStorage.setItem('auth_token', token)`) and attach it to every protected API call.
3. **Redirect unauthenticated users**: If any protected call returns `401`, clear the stored token and send the user back to the login page.
4. **Keep OAuth env vars in sync**: Use the same Google Client ID in frontend `.env` / `.env.local` and backend `.env`. Prefer setting `NEXT_PUBLIC_GOOGLE_CLIENT_ID` in `.env.local` with the real value — not a placeholder.
5. **Check API health first**: Use `/` and `/api/auth/health` to verify the backend is online before login.
6. **Cache data**: Use TanStack Query (React Query) or SWR for Gmail and AI responses.
7. **Handle errors**: Always handle `401`, `400`, and `5xx` responses with user-friendly messages.
8. **Use the OpenAPI docs**: Visit `http://localhost:8000/docs` for interactive testing (authorize with your JWT via the Authorize button).

### Example: authenticated fetch helper

```typescript
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export async function apiFetch(path: string, options: RequestInit = {}) {
  const token = localStorage.getItem('auth_token');
  const headers = new Headers(options.headers);

  if (token) {
    headers.set('Authorization', `Bearer ${token}`);
  }
  if (!headers.has('Content-Type') && options.body) {
    headers.set('Content-Type', 'application/json');
  }

  const response = await fetch(`${API_BASE_URL}${path}`, { ...options, headers });

  if (response.status === 401) {
    localStorage.removeItem('auth_token');
    window.location.href = '/';
    throw new Error('Session expired. Please sign in again.');
  }

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `Request failed (${response.status})`);
  }

  return response.json();
}

// Usage
const emails = await apiFetch('/api/gmail/emails?limit=20');
const summary = await apiFetch('/api/ai/summarize', {
  method: 'POST',
  body: JSON.stringify({
    email_subject: 'Meeting',
    email_body: '...',
  }),
});
```
