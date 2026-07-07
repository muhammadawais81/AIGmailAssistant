import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from ..config import get_settings


settings = get_settings()


def get_session_with_retries():
    session = requests.Session()
    retries = Retry(total=5, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session


def exchange_code_for_tokens(code: str):
    session = get_session_with_retries()
    token_url = "https://oauth2.googleapis.com/token"
    payload = {
        "code": code,
        "client_id": settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "grant_type": "authorization_code"
    }
    print("Sending token exchange request with payload:", payload)
    try:
        response = session.post(token_url, data=payload, timeout=30)
        print("Response status code:", response.status_code)
        print("Response content:", response.text)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise Exception(f"Token exchange failed: {str(e)}")


def get_user_info(access_token: str):
    session = get_session_with_retries()
    user_info_url = "https://www.googleapis.com/oauth2/v2/userinfo"
    headers = {"Authorization": f"Bearer {access_token}"}
    try:
        response = session.get(user_info_url, headers=headers, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise Exception(f"Get user info failed: {str(e)}")


def refresh_access_token(refresh_token: str):
    session = get_session_with_retries()
    token_url = "https://oauth2.googleapis.com/token"
    payload = {
        "refresh_token": refresh_token,
        "client_id": settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "grant_type": "refresh_token"
    }
    try:
        response = session.post(token_url, data=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise Exception(f"Refresh token failed: {str(e)}")
