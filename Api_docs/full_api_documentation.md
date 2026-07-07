# AI Gmail Assistant Backend API Documentation

This documentation covers all available API endpoints for the AI Gmail Assistant backend service.

---

## 🌐 API # 1: Welcome Route
**(Root endpoint to check server status)**

📌 **route**: /
👉 **method**: GET

**Query Parameter**: None
**Query URL**: None
**api body**: None

**Api output**:
```json
{
  "message": "Welcome to AI Gmail Assistant Backend!"
}
```

---

## 🌐 API # 2: Auth Health Check
**(Check if auth service is healthy)**

📌 **route**: /api/auth/health
👉 **method**: GET

**Query Parameter**: None
**Query URL**: None
**api body**: None

**Api output**:
```json
{
  "status": "ok"
}
```

---

## 🌐 API # 3: Google OAuth Authentication
**(Exchange Google auth code for JWT and store user profile)**

📌 **route**: /api/auth/google
👉 **method**: POST

**Query Parameter**: None
**Query URL**: None
**api body**:
```json
{
  "code": "string"
}
```

**Api output**:
```json
{
  "success": true,
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

---

## 🌐 API # 4: Get Current User
**(Get authenticated user details using JWT)**

📌 **route**: /api/auth/me
👉 **method**: GET
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**: None
**api body**: None

**Api output**:
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe"
}
```

---

## 🌐 API # 5: Logout
**(Logout user - note: JWT remains valid until expiry)**

📌 **route**: /api/auth/logout
👉 **method**: POST

**Query Parameter**: None
**Query URL**: None
**api body**: None

**Api output**:
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

---

## 🌐 API # 6: Get Debug Settings
**(Get public debug settings for frontend integration)**

📌 **route**: /api/debug/settings
👉 **method**: GET

**Query Parameter**: None
**Query URL**: None
**api body**: None

**Api output**:
```json
{
  "GOOGLE_CLIENT_ID": "3536278377-s4najsj324phdob8p8akhebjt8c352fs.apps.googleusercontent.com",
  "GOOGLE_REDIRECT_URI": "http://localhost:3000/callback",
  "FRONTEND_URL": "http://localhost:3000"
}
```

---

## 🌐 API # 7: List Emails
**(Get list of emails from Gmail with pagination and label filtering)**

📌 **route**: /api/gmail/emails
👉 **method**: GET
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**:
- **page_token** (optional): Pagination token from previous response
- **limit** (optional, default 20): Number of emails to fetch (max 50)
- **label** (optional): Filter by Gmail label (e.g., INBOX, SENT, STARRED, UNREAD)

**Query URL**:
`/api/gmail/emails?page_token=token&limit=20&label=INBOX`

**api body**: None

**Api output**:
```json
{
  "emails": [
    {
      "id": "1862a8c73d2e1f5a",
      "thread_id": "1862a8c73d2e1f5a",
      "subject": "Hello from Gmail",
      "from_email": "sender@example.com <sender@example.com>",
      "to": ["user@example.com"],
      "cc": null,
      "bcc": null,
      "date": "2026-06-28T10:30:00Z",
      "snippet": "This is a sample email snippet...",
      "body_plain": "Full plain text body here",
      "body_html": "<p>Full HTML body here</p>",
      "labels": ["INBOX", "UNREAD"],
      "has_attachments": false,
      "is_unread": true,
      "is_starred": false,
      "attachments": []
    }
  ],
  "next_page_token": "GkI0...",
  "result_size_estimate": 100
}
```

---

## 🌐 API # 8: Get Single Email
**(Get detailed information about a specific email by ID)**

📌 **route**: /api/gmail/emails/{email_id}
👉 **method**: GET
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/emails/1862a8c73d2e1f5a`

**api body**: None

**Api output**:
```json
{
  "id": "1862a8c73d2e1f5a",
  "thread_id": "1862a8c73d2e1f5a",
  "subject": "Hello from Gmail",
  "from_email": "sender@example.com <sender@example.com>",
  "to": ["user@example.com"],
  "cc": null,
  "bcc": null,
  "date": "2026-06-28T10:30:00Z",
  "snippet": "This is a sample email snippet...",
  "body_plain": "Full plain text body here",
  "body_html": "<p>Full HTML body here</p>",
  "labels": ["INBOX", "UNREAD"],
  "has_attachments": false,
  "is_unread": true,
  "is_starred": false,
  "attachments": []
}
```

---

## 🌐 API # 9: Search Emails
**(Search emails using Gmail search queries)**

📌 **route**: /api/gmail/search
👉 **method**: GET
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**:
- **q** (required): Gmail search query string
- **page_token** (optional): Pagination token
- **limit** (optional, default 20): Number of results

**Query URL**:
`/api/gmail/search?q=from:sender@example.com&limit=20`

**api body**: None

**Api output**:
```json
{
  "emails": [
    {
      "id": "1862a8c73d2e1f5a",
      "thread_id": "1862a8c73d2e1f5a",
      "subject": "Hello from Gmail",
      "from_email": "sender@example.com <sender@example.com>",
      "to": ["user@example.com"],
      "cc": null,
      "bcc": null,
      "date": "2026-06-28T10:30:00Z",
      "snippet": "This is a sample email snippet...",
      "body_plain": "Full plain text body here",
      "body_html": "<p>Full HTML body here</p>",
      "labels": ["INBOX", "UNREAD"],
      "has_attachments": false,
      "is_unread": true,
      "is_starred": false,
      "attachments": []
    }
  ],
  "next_page_token": "GkI0...",
  "result_size_estimate": 10
}
```

---

## 🌐 API # 10: Send Email
**(Compose and send a new email)**

📌 **route**: /api/gmail/send
👉 **method**: POST
**Headers**:
- Authorization: Bearer {JWT_TOKEN}
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "to": ["recipient1@example.com", "recipient2@example.com"],
  "cc": ["cc@example.com"],
  "bcc": ["bcc@example.com"],
  "subject": "Email Subject Here",
  "body": "Your email message body goes here"
}
```

**Api output**:
```json
{
  "id": "1862a8c73d2e1f5a",
  "threadId": "1862a8c73d2e1f5a"
}
```

---

## 🌐 API # 11: Save Draft
**(Save a draft email without sending it)**

📌 **route**: /api/gmail/draft
👉 **method**: POST
**Headers**:
- Authorization: Bearer {JWT_TOKEN}
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "to": ["recipient@example.com"],
  "cc": null,
  "bcc": null,
  "subject": "Draft Subject",
  "body": "Draft email body here"
}
```

**Api output**:
```json
{
  "id": "r-1234567890",
  "messageId": "1862a8c73d2e1f5a"
}
```

---

## 🌐 API # 12: Delete Email
**(Move an email to trash)**

📌 **route**: /api/gmail/emails/{email_id}
👉 **method**: DELETE
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/emails/1862a8c73d2e1f5a`

**api body**: None

**Api output**:
```json
{
  "success": true
}
```

---

## 🌐 API # 13: Archive Email
**(Remove email from INBOX label)**

📌 **route**: /api/gmail/archive/{email_id}
👉 **method**: POST
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/archive/1862a8c73d2e1f5a`

**api body**: None

**Api output**:
```json
{
  "success": true
}
```

---

## 🌐 API # 14: Mark as Read
**(Mark an email as read by removing UNREAD label)**

📌 **route**: /api/gmail/read/{email_id}
👉 **method**: POST
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/read/1862a8c73d2e1f5a`

**api body**: None

**Api output**:
```json
{
  "success": true
}
```

---

## 🌐 API # 15: Mark as Unread
**(Mark an email as unread by adding UNREAD label)**

📌 **route**: /api/gmail/unread/{email_id}
👉 **method**: POST
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/unread/1862a8c73d2e1f5a`

**api body**: None

**Api output**:
```json
{
  "success": true
}
```

---

## 🌐 API # 16: Star Email
**(Add STARRED label to an email)**

📌 **route**: /api/gmail/star/{email_id}
👉 **method**: POST
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/star/1862a8c73d2e1f5a`

**api body**: None

**Api output**:
```json
{
  "success": true
}
```

---

## 🌐 API # 17: Unstar Email
**(Remove STARRED label from an email)**

📌 **route**: /api/gmail/unstar/{email_id}
👉 **method**: POST
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/unstar/1862a8c73d2e1f5a`

**api body**: None

**Api output**:
```json
{
  "success": true
}
```

---

## 🌐 API # 18: Get Gmail Labels
**(Get list of all Gmail labels available to user)**

📌 **route**: /api/gmail/labels
👉 **method**: GET
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**: None
**api body**: None

**Api output**:
```json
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
```

---

## 🌐 API # 19: Download Attachment
**(Download email attachment by ID)**

📌 **route**: /api/gmail/attachments/{email_id}/{attachment_id}
👉 **method**: GET
**Headers**:
- Authorization: Bearer {JWT_TOKEN}

**Query Parameter**: None
**Query URL**:
`/api/gmail/attachments/1862a8c73d2e1f5a/attachment_id_123`

**api body**: None

**Api output**: File download stream with headers:
- Content-Type: application/octet-stream or attachment mimetype
- Content-Disposition: attachment; filename="filename.ext"

---

## 🌐 API # 20: Summarize Email
**(Summarizes email and extracts key points)**

📌 **route**: /api/ai/summarize
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "Meeting Tomorrow",
  "email_body": "Hi there, we have a meeting tomorrow at 3 PM to discuss the project. Please bring your notes. - John",
  "from_email": "john@example.com",
  "to_emails": ["user@example.com"],
  "date": "2026-06-28"
}
```

**Api output**:
```json
{
  "summary": "John invites you to a meeting tomorrow at 3 PM to discuss the project, asking you to bring notes.",
  "key_points": ["Meeting tomorrow at 3 PM", "Discuss the project", "Bring notes"],
  "important_dates": ["Tomorrow"],
  "action_items": ["Prepare notes for the meeting"]
}
```

---

## 🌐 API # 21: Generate Reply
**(Generates smart email replies with specified tone)**

📌 **route**: /api/ai/reply
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "Meeting Tomorrow",
  "email_body": "Hi there, we have a meeting tomorrow at 3 PM to discuss the project. Please bring your notes. - John",
  "from_email": "john@example.com",
  "tone": "professional",
  "additional_instructions": "Confirm attendance"
}
```

**Api output**:
```json
{
  "reply": "Hi John,\n\nThank you for the invitation. I confirm my attendance at tomorrow's 3 PM meeting and will bring my notes.\n\nBest regards,"
}
```

---

## 🌐 API # 22: Improve Grammar
**(Improves grammar, spelling, and professionalism of text)**

📌 **route**: /api/ai/grammar
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "text": "hi their i wnt to ask abt the meetng"
}
```

**Api output**:
```json
{
  "original_text": "hi their i wnt to ask abt the meetng",
  "corrected_text": "Hi there, I want to ask about the meeting.",
  "changes": ["Capitalized 'Hi'", "Fixed 'their' to 'there'", "Fixed 'wnt' to 'want'", "Fixed 'abt' to 'about'", "Fixed 'meetng' to 'meeting'", "Added punctuation"]
}
```

---

## 🌐 API # 23: Adjust Tone
**(Adjusts text to match specified tone)**

📌 **route**: /api/ai/tone
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "text": "Hey, can you send me the files?",
  "target_tone": "professional"
}
```

**Api output**:
```json
{
  "original_text": "Hey, can you send me the files?",
  "modified_text": "Could you please send me the files?"
}
```

---

## 🌐 API # 24: Translate Text
**(Translates text between languages)**

📌 **route**: /api/ai/translate
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "text": "Hello, how are you?",
  "target_language": "Spanish",
  "source_language": "English"
}
```

**Api output**:
```json
{
  "original_text": "Hello, how are you?",
  "translated_text": "Hola, ¿cómo estás?",
  "source_language": "English",
  "target_language": "Spanish"
}
```

---

## 🌐 API # 25: Detect Priority
**(Determines email priority)**

📌 **route**: /api/ai/priority
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "URGENT: System Down",
  "email_body": "The main server is down and needs immediate attention.",
  "from_email": "admin@example.com"
}
```

**Api output**:
```json
{
  "priority": "urgent",
  "reason": "The email indicates a critical system outage requiring immediate attention."
}
```

---

## 🌐 API # 26: Classify Email
**(Classifies email into categories)**

📌 **route**: /api/ai/classify
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "Invoice #1234",
  "email_body": "Please find attached the invoice for services rendered.",
  "from_email": "billing@company.com"
}
```

**Api output**:
```json
{
  "category": "invoices",
  "confidence": 0.98,
  "reasoning": "The email subject mentions 'Invoice' and the body references billing."
}
```

---

## 🌐 API # 27: Extract Tasks
**(Extracts tasks, deadlines, meetings, and other info from email)**

📌 **route**: /api/ai/tasks
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "Project Tasks",
  "email_body": "Please complete the report by Friday and attend the meeting on Monday at 10 AM. - Sarah",
  "from_email": "sarah@example.com",
  "date": "2026-06-28"
}
```

**Api output**:
```json
{
  "tasks": [
    {
      "description": "Complete the report",
      "assignee": null,
      "status": "pending"
    }
  ],
  "deadlines": [
    {
      "description": "Complete report",
      "date": "2026-07-04",
      "time": null
    }
  ],
  "meetings": [
    {
      "title": "Meeting",
      "date": "2026-06-30",
      "time": "10:00",
      "location": null,
      "attendees": [],
      "agenda": null
    }
  ],
  "phone_numbers": [],
  "addresses": [],
  "urls": [],
  "people": ["Sarah"]
}
```

---

## 🌐 API # 28: Detect Spam
**(Detects spam and phishing emails)**

📌 **route**: /api/ai/spam
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "You won a prize!",
  "email_body": "Click here to claim your $1,000,000 prize!",
  "from_email": "scam@example.com"
}
```

**Api output**:
```json
{
  "status": "spam",
  "risk_score": 0.95,
  "reason": "The email contains suspicious prize claims and asks to click an unknown link.",
  "recommendation": "Do not click any links and mark as spam."
}
```

---

## 🌐 API # 29: Generate Search Query
**(Converts natural language to Gmail search queries)**

📌 **route**: /api/ai/search
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "query": "Find emails from John about the project"
}
```

**Api output**:
```json
{
  "natural_query": "Find emails from John about the project",
  "gmail_search_query": "from:john subject:project",
  "explanation": "Filters emails from John with 'project' in subject."
}
```

---

## 🌐 API # 30: Extract Calendar Events
**(Extracts calendar events from emails)**

📌 **route**: /api/ai/calendar
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "Team Meeting",
  "email_body": "Let's meet on July 1st at 2 PM in Conference Room A to discuss Q3 plans.",
  "from_email": "manager@example.com",
  "date": "2026-06-28"
}
```

**Api output**:
```json
{
  "has_meeting": true,
  "events": [
    {
      "title": "Team Meeting",
      "description": "Discuss Q3 plans",
      "start_date": "2026-07-01",
      "start_time": "14:00",
      "end_date": null,
      "end_time": null,
      "location": "Conference Room A",
      "attendees": [],
      "reminders": []
    }
  ]
}
```

---

## 🌐 API # 31: Analyze Email (Multi-Agent Workflow)
**(Runs all AI agents on email and returns combined results)**

📌 **route**: /api/ai/analyze
👉 **method**: POST
**Headers**:
- Content-Type: application/json

**Query Parameter**: None
**Query URL**: None

**api body**:
```json
{
  "email_subject": "Q3 Planning Meeting",
  "email_body": "Hi Team, we have a Q3 planning meeting on July 5th at 10 AM in the main conference room. Please prepare your department reports and send them by July 1st. Thanks, Alex",
  "from_email": "alex@example.com",
  "to_emails": ["team@example.com"],
  "date": "2026-06-28"
}
```

**Api output**:
```json
{
  "classification": {
    "category": "work",
    "confidence": 0.99,
    "reasoning": "Email discusses work planning and meetings."
  },
  "priority": {
    "priority": "high",
    "reason": "Email involves a planning meeting with a report deadline."
  },
  "summary": {
    "summary": "Alex invites the team to a Q3 planning meeting on July 5th at 10 AM, asking for department reports by July 1st.",
    "key_points": ["Q3 planning meeting July 5th at 10 AM", "Prepare department reports", "Send reports by July 1st"],
    "important_dates": ["July 1st", "July 5th"],
    "action_items": ["Prepare department reports", "Send reports by July 1st", "Attend Q3 planning meeting"]
  },
  "tasks": {
    "tasks": [
      {
        "description": "Prepare department reports",
        "assignee": null,
        "status": "pending"
      }
    ],
    "deadlines": [
      {
        "description": "Send reports",
        "date": "2026-07-01",
        "time": null
      }
    ],
    "meetings": [
      {
        "title": "Q3 Planning Meeting",
        "date": "2026-07-05",
        "time": "10:00",
        "location": "Main conference room",
        "attendees": [],
        "agenda": null
      }
    ],
    "phone_numbers": [],
    "addresses": [],
    "urls": [],
    "people": ["Alex"]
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
        "location": "Main conference room",
        "attendees": [],
        "reminders": []
      }
    ]
  }
}
```

---

## Next.js Integration Guide

To use these APIs in a Next.js frontend, you can use:

### 1. **Fetch API** or **Axios** for HTTP requests
### 2. **React Query / TanStack Query** for caching
### 3. **Zustand / Context API** for state management
### 4. **NextAuth.js** (optional) for authentication persistence

### Example Axios Setup:
```typescript
// lib/api.ts
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000',
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('auth_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;
```

### Example Google OAuth Flow in Next.js:
```typescript
// pages/callback.tsx or app/callback/page.tsx
import { useEffect } from 'react';
import { useRouter } from 'next/router'; // or useSearchParams for App Router
import api from '@/lib/api';

export default function GoogleCallback() {
  const router = useRouter();
  
  useEffect(() => {
    const { code } = router.query;
    
    if (code) {
      api.post('/api/auth/google', { code })
        .then((res) => {
          localStorage.setItem('auth_token', res.data.token);
          router.push('/dashboard');
        })
        .catch((err) => console.error('Auth failed:', err));
    }
  }, [router.query]);
  
  return <div>Authenticating...</div>;
}
```
