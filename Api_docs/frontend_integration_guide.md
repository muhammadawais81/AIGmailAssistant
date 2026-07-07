# Frontend Integration Guide

This guide will walk you through integrating the AI Gmail Assistant backend with your frontend application.


## 🔧 Prerequisites

- A running backend server (default: `http://localhost:8000`)
- A frontend project (React, Vue, Svelte, etc.)
- Node.js (if using a JavaScript/TypeScript frontend)


## 📡 Base Configuration

### Setting up Axios (Recommended)

First, install axios:
```bash
npm install axios
# or yarn
yarn add axios
# or pnpm
pnpm add axios
```

Then, create an `api.js` or `api.ts` file:
```typescript
// src/lib/api.ts
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add a request interceptor to include the auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('auth_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default api;
```


## 🔐 Authentication Flow

### Step 1: Redirect to Google OAuth
The backend debug endpoint can provide your Google OAuth URL:

```typescript
// First, get your client ID and redirect URI from debug endpoint
const getDebugSettings = async () => {
  const response = await api.get('/api/debug/settings');
  return response.data;
};
```

Then, construct your Google OAuth URL:
```typescript
// Example: Construct Google OAuth URL
const getGoogleAuthUrl = (debugSettings) => {
  const { GOOGLE_CLIENT_ID, GOOGLE_REDIRECT_URI } = debugSettings;
  const scope = encodeURIComponent(
    'https://www.googleapis.com/auth/gmail.readonly https://www.googleapis.com/auth/gmail.send https://www.googleapis.com/auth/gmail.modify'
  );
  return `https://accounts.google.com/o/oauth2/v2/auth?client_id=${GOOGLE_CLIENT_ID}&redirect_uri=${encodeURIComponent(GOOGLE_REDIRECT_URI)}&response_type=code&scope=${scope}&access_type=offline&prompt=consent`;
};
```

### Step 2: Handle Callback and Exchange Code for Token
```typescript
// Example in Next.js pages router (pages/callback.tsx)
import { useEffect, useRouter } from 'next/router';
import api from '@/lib/api';

const GoogleCallback = () => {
  const router = useRouter();

  useEffect(() => {
    const exchangeCode = async () => {
      const { code } = router.query;
      if (code) {
        try {
          const response = await api.post('/api/auth/google', { code });
          const { token, user } = response.data;
          
          localStorage.setItem('auth_token', token);
          localStorage.setItem('user', JSON.stringify(user));
          
          router.push('/dashboard');
        } catch (error) {
          console.error('Auth failed:', error);
          router.push('/login');
        }
      }
    };
    
    exchangeCode();
  }, [router.query]);

  return <div>Authenticating...</div>;
};

export default GoogleCallback;
```


## 📧 Gmail API Usage

### List Emails
```typescript
// Get a list of emails
const getEmails = async (pageToken = null, label = null) => {
  const params = new URLSearchParams();
  if (pageToken) params.append('page_token', pageToken);
  if (label) params.append('label', label);
  
  const response = await api.get(`/api/gmail/emails?${params.toString()}`);
  return response.data;
};
```

### Get Single Email
```typescript
const getEmail = async (emailId) => {
  const response = await api.get(`/api/gmail/emails/${emailId}`);
  return response.data;
};
```

### Send Email
```typescript
const sendEmail = async (to, subject, body, cc = [], bcc = []) => {
  const response = await api.post('/api/gmail/send', {
    to,
    subject,
    body,
    cc,
    bcc,
  });
  return response.data;
};
```


## 🤖 AI API Usage

### Summarize an Email
```typescript
const summarizeEmail = async (emailSubject, emailBody, fromEmail = null) => {
  const response = await api.post('/api/ai/summarize', {
    email_subject: emailSubject,
    email_body: emailBody,
    from_email: fromEmail,
  });
  return response.data;
};
```

### Generate a Reply
```typescript
const generateReply = async (
  emailSubject, 
  emailBody, 
  tone = 'professional', 
  additionalInstructions = null
) => {
  const response = await api.post('/api/ai/reply', {
    email_subject: emailSubject,
    email_body: emailBody,
    tone: tone,
    additional_instructions: additionalInstructions,
  });
  return response.data;
};
```

### Improve Grammar
```typescript
const improveGrammar = async (text) => {
  const response = await api.post('/api/ai/grammar', { text });
  return response.data;
};
```

### Adjust Tone
```typescript
const adjustTone = async (text, tone) => {
  const response = await api.post('/api/ai/tone', {
    text,
    target_tone: tone,
  });
  return response.data;
};
```

### Translate Text
```typescript
const translateText = async (text, targetLanguage, sourceLanguage = null) => {
  const response = await api.post('/api/ai/translate', {
    text,
    target_language: targetLanguage,
    source_language: sourceLanguage,
  });
  return response.data;
};
```

### Detect Priority
```typescript
const detectPriority = async (emailSubject, emailBody, fromEmail = null) => {
  const response = await api.post('/api/ai/priority', {
    email_subject: emailSubject,
    email_body: emailBody,
    from_email: fromEmail,
  });
  return response.data;
};
```

### Classify Email
```typescript
const classifyEmail = async (emailSubject, emailBody, fromEmail = null) => {
  const response = await api.post('/api/ai/classify', {
    email_subject: emailSubject,
    email_body: emailBody,
    from_email: fromEmail,
  });
  return response.data;
};
```

### Extract Tasks
```typescript
const extractTasks = async (emailSubject, emailBody, fromEmail = null, date = null) => {
  const response = await api.post('/api/ai/tasks', {
    email_subject: emailSubject,
    email_body: emailBody,
    from_email: fromEmail,
    date: date,
  });
  return response.data;
};
```

### Detect Spam
```typescript
const detectSpam = async (emailSubject, emailBody, fromEmail = null) => {
  const response = await api.post('/api/ai/spam', {
    email_subject: emailSubject,
    email_body: emailBody,
    from_email: fromEmail,
  });
  return response.data;
};
```

### Generate Search Query
```typescript
const generateSearchQuery = async (query) => {
  const response = await api.post('/api/ai/search', { query });
  return response.data;
};
```

### Extract Calendar Events
```typescript
const extractCalendar = async (emailSubject, emailBody, fromEmail = null, date = null) => {
  const response = await api.post('/api/ai/calendar', {
    email_subject: emailSubject,
    email_body: emailBody,
    from_email: fromEmail,
    date: date,
  });
  return response.data;
};
```

### Full Email Analysis
```typescript
const analyzeEmail = async (
  emailSubject, 
  emailBody, 
  fromEmail = null, 
  toEmails = null, 
  date = null
) => {
  const response = await api.post('/api/ai/analyze', {
    email_subject: emailSubject,
    email_body: emailBody,
    from_email: fromEmail,
    to_emails: toEmails,
    date: date,
  });
  return response.data;
};
```


## 📦 TanStack Query (React Query) Integration

For better caching and data management, use TanStack Query:

```bash
npm install @tanstack/react-query @tanstack/react-query-devtools
```

```typescript
// src/lib/queryClient.ts
import { QueryClient } from '@tanstack/react-query';

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 5 * 60 * 1000, // 5 minutes
      refetchOnWindowFocus: false,
    },
  },
});
```

```typescript
// src/hooks/useEmails.ts
import { useQuery, useMutation } from '@tanstack/react-query';
import api from '@/lib/api';
import { queryClient } from '@/lib/queryClient';

export const useEmails = (pageToken = null, label = null) => {
  return useQuery({
    queryKey: ['emails', pageToken, label],
    queryFn: () => getEmails(pageToken, label),
  });
};

export const useEmail = (emailId) => {
  return useQuery({
    queryKey: ['email', emailId],
    queryFn: () => getEmail(emailId),
  });
};

export const useSendEmail = () => {
  return useMutation({
    mutationFn: ({ to, subject, body, cc, bcc }) => 
      sendEmail(to, subject, body, cc, bcc),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['emails'] });
    },
  });
};
```


## 🎭 Example React Component

Here's an example of a component that uses the AI features:

```tsx
import { useState } from 'react';
import { useEmail } from '@/hooks/useEmails';
import api from '@/lib/api';

const EmailDetail = ({ emailId }) => {
  const { data: email, isLoading } = useEmail(emailId);
  const [summary, setSummary] = useState(null);
  const [reply, setReply] = useState(null);

  const handleSummarize = async () => {
    if (!email) return;
    try {
      const result = await api.post('/api/ai/summarize', {
        email_subject: email.subject,
        email_body: email.body_plain,
        from_email: email.from_email,
      });
      setSummary(result.data);
    } catch (error) {
      console.error('Summarize failed:', error);
    }
  };

  const handleGenerateReply = async () => {
    if (!email) return;
    try {
      const result = await api.post('/api/ai/reply', {
        email_subject: email.subject,
        email_body: email.body_plain,
        from_email: email.from_email,
        tone: 'professional',
      });
      setReply(result.data.reply);
    } catch (error) {
      console.error('Generate reply failed:', error);
    }
  };

  if (isLoading) return <div>Loading...</div>;
  if (!email) return <div>Email not found</div>;

  return (
    <div>
      <h1>{email.subject}</h1>
      <p>From: {email.from_email}</p>
      <div>{email.body_html || email.body_plain}</div>
      
      <div>
        <button onClick={handleSummarize}>Summarize</button>
        <button onClick={handleGenerateReply}>Generate Reply</button>
      </div>

      {summary && (
        <div>
          <h3>Summary</h3>
          <p>{summary.summary}</p>
          <h4>Key Points</h4>
          <ul>
            {summary.key_points.map((point, idx) => (
              <li key={idx}>{point}</li>
            ))}
          </ul>
        </div>
      )}

      {reply && (
        <div>
          <h3>Generated Reply</h3>
          <p>{reply}</p>
        </div>
      )}
    </div>
  );
};

export default EmailDetail;
```


## 🔒 Environment Variables

Don't forget to set your environment variables! For a Next.js app, create a `.env.local` file:

```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```


## 📚 Further Reading

- Open the full API documentation at `http://localhost:8000/docs` to see all endpoints!
- Check the `full_api_documentation.md` file for detailed endpoint information!
