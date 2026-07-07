# AI Gmail Assistant Backend - API Documentation

---

## Table of Contents
1. [Health Check](#1-health-check)
2. [Google OAuth Authentication](#2-google-oauth-authentication)
3. [Get Current User](#3-get-current-user)
4. [Logout](#4-logout)
5. [Root Endpoint](#5-root-endpoint)

---

---

__________________________________
🌐Api # 1: Health Check

📌route: /api/auth/health

👉methode: get

👉Query Parameter: None

👉Query URL: 
`http://localhost:8000/api/auth/health`

👉api body: ( Template )  
______________________

(No request body required)

_____________________________


👉Api output: ( Template ) 
_____________________________

```json
{
  "status": "ok"
}
```

_____________________________

---

---

__________________________________
🌐Api # 2: Google OAuth Authentication

📌route: /api/auth/google

👉methode: post

👉Query Parameter: None

👉Query URL: 
`http://localhost:8000/api/auth/google`

👉api body: ( Template )  
______________________

```json
{
  "code": "google_authorization_code"
}
```

**Body Parameters:**
- `code` (string, required): The Google OAuth 2.0 authorization code obtained from the Google OAuth consent screen.

_____________________________


👉Api output: ( Template ) 
_____________________________

**Success Response (200 OK):**
```json
{
  "success": true,
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

**Error Response (400 Bad Request):**
```json
{
  "detail": "Authentication failed: [error message here]"
}
```

**Response Fields:**
- `success` (boolean): Indicates whether authentication was successful
- `token` (string): JWT access token for authenticating subsequent requests
- `user` (object): User profile information
  - `id` (string, UUID): Unique user ID
  - `email` (string, email): User's email address
  - `name` (string): User's full name

---

---

__________________________________
🌐Api # 3: Get Current Authenticated User

📌route: /api/auth/me

👉methode: get

👉Query Parameter: None

👉Query URL: 
`http://localhost:8000/api/auth/me`

👉Authentication: Bearer Token

**Headers Required:**
```
Authorization: Bearer <jwt_token_here>
```

👉api body: ( Template )  
______________________

(No request body required)

_____________________________


👉Api output: ( Template ) 
_____________________________

**Success Response (200 OK):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "name": "John Doe"
}
```

**Error Response (401 Unauthorized):**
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

---

---

__________________________________
🌐Api # 4: Logout User

📌route: /api/auth/logout

👉methode: post

👉Query Parameter: None

👉Query URL: 
`http://localhost:8000/api/auth/logout`

👉Authentication: Bearer Token (Optional, currently not required but recommended)

**Headers (Optional):**
```
Authorization: Bearer <jwt_token_here>
```

👉api body: ( Template )  
______________________

(No request body required)

_____________________________


👉Api output: ( Template ) 
_____________________________

**Success Response (200 OK):**
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

---

---

__________________________________
🌐Api # 5: Root Endpoint

📌route: /

👉methode: get

👉Query Parameter: None

👉Query URL: 
`http://localhost:8000/`

👉api body: ( Template )  
______________________

(No request body required)

_____________________________


👉Api output: ( Template ) 
_____________________________

**Success Response (200 OK):**
```json
{
  "message": "Welcome to AI Gmail Assistant Backend!"
}
```

---

---

## Next.js Integration Tips

### Example: Using Google OAuth API in Next.js

## Important Setup Steps for Google Cloud Console:
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create/Select your project
3. Go to APIs & Services → Credentials
4. Find your OAuth 2.0 Client ID
5. Add this URL to "Authorized redirect URIs": `http://localhost:3000/auth/callback` (or your production URL)
6. Save your changes!

1. First, redirect user to Google's OAuth consent screen:
```javascript
// In your Next.js component (e.g., pages/login.js or app/login/page.js)
const googleOAuthUrl = `https://accounts.google.com/o/oauth2/v2/auth?client_id=${process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID}&redirect_uri=${encodeURIComponent(process.env.NEXT_PUBLIC_GOOGLE_REDIRECT_URI)}&response_type=code&scope=openid email profile https://www.googleapis.com/auth/gmail.readonly https://www.googleapis.com/auth/gmail.send&access_type=offline&prompt=consent`;

// Redirect to Google
window.location.href = googleOAuthUrl;
```

2. Create a Next.js callback page at `pages/auth/callback.js` (or `app/auth/callback/page.js`)
3. After Google redirects back to your app with the `code` query parameter, send it to the backend:
```javascript
// In your callback page component
import { useEffect } from 'react';
import { useRouter } from 'next/router';

export default function GoogleCallback() {
  const router = useRouter();
  const { code } = router.query;

  useEffect(() => {
    if (code) {
      authenticateWithGoogle(code);
    }
  }, [code]);

  const authenticateWithGoogle = async (authCode) => {
    try {
      const response = await fetch('http://localhost:8000/api/auth/google', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ code: authCode }),
      });

      const data = await response.json();
      
      if (data.success) {
        // Store JWT token in localStorage or cookies
        localStorage.setItem('auth_token', data.token);
        // Store user info
        localStorage.setItem('user', JSON.stringify(data.user));
        // Redirect to dashboard
        router.push('/dashboard');
      }
    } catch (error) {
      console.error('Authentication failed:', error);
    }
  };

  return <div>Authenticating...</div>;
}
```

3. Example: Using /api/auth/me endpoint to get current user:
```javascript
const getCurrentUser = async () => {
  const token = localStorage.getItem('auth_token');
  if (!token) return null;

  const response = await fetch('http://localhost:8000/api/auth/me', {
    headers: {
      'Authorization': `Bearer ${token}`,
    },
  });

  if (response.ok) {
    return await response.json();
  }
  return null;
};
```
