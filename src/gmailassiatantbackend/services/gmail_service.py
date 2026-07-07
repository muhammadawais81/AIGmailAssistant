from datetime import datetime, timezone, timedelta
import logging
import ssl
from typing import List, Optional, Tuple

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from sqlalchemy.orm import Session
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_exponential

from ..models.user import User
from ..config import get_settings
from ..utils.security import decrypt_data, encrypt_data
from ..utils.email_parser import parse_gmail_message, decode_attachment
from ..gmail.schemas import (
    EmailResponse,
    EmailListResponse,
    AttachmentResponse,
    LabelResponse,
    SearchEmailsResponse
)

settings = get_settings()
logger = logging.getLogger(__name__)

RETRYABLE_HTTP_STATUS_CODES = {429, 500, 502, 503, 504}
RETRYABLE_EXCEPTIONS = (
    ConnectionResetError,
    ConnectionError,
    TimeoutError,
    OSError,
    ssl.SSLError,
)


class GmailPermissionError(PermissionError):
    """Raised when the stored OAuth token lacks required Gmail scopes."""


def _should_retry_gmail_request(exc: BaseException) -> bool:
    if isinstance(exc, RETRYABLE_EXCEPTIONS):
        return True
    if isinstance(exc, HttpError) and exc.resp.status in RETRYABLE_HTTP_STATUS_CODES:
        return True
    return False


@retry(
    retry=retry_if_exception(_should_retry_gmail_request),
    stop=stop_after_attempt(4),
    wait=wait_exponential(multiplier=1, min=1, max=8),
    reraise=True,
)
def _execute_gmail_request(request):
    try:
        return request.execute()
    except HttpError as error:
        if error.resp.status == 403:
            raise GmailPermissionError(
                "Gmail permission denied. Sign out and sign in again to grant modify access."
            ) from error
        raise


def get_gmail_service(user: User, db: Session):
    """Get authenticated Gmail service with automatic token refresh."""
    credentials = Credentials(
        token=decrypt_data(user.access_token),
        refresh_token=decrypt_data(user.refresh_token),
        token_uri="https://oauth2.googleapis.com/token",
        client_id=settings.GOOGLE_CLIENT_ID,
        client_secret=settings.GOOGLE_CLIENT_SECRET,
        scopes=[
            "https://www.googleapis.com/auth/gmail.readonly",
            "https://www.googleapis.com/auth/gmail.send",
            "https://www.googleapis.com/auth/gmail.modify",
            "https://www.googleapis.com/auth/gmail.compose"
        ]
    )

    now = datetime.now(timezone.utc)
    if user.token_expiry <= now + timedelta(minutes=5):
        credentials.refresh(Request())
        user.access_token = encrypt_data(credentials.token)
        if credentials.refresh_token:
            user.refresh_token = encrypt_data(credentials.refresh_token)
        user.token_expiry = credentials.expiry.replace(tzinfo=timezone.utc) if credentials.expiry else now + timedelta(hours=1)
        db.commit()
        db.refresh(user)

    return build("gmail", "v1", credentials=credentials, cache_discovery=False)


def _fetch_email_message(service, email_id: str, full: bool = False) -> Optional[EmailResponse]:
    try:
        if full:
            message = _execute_gmail_request(
                service.users().messages().get(
                    userId="me",
                    id=email_id,
                    format="full",
                )
            )
        else:
            message = _execute_gmail_request(
                service.users().messages().get(
                    userId="me",
                    id=email_id,
                    format="metadata",
                    metadataHeaders=["Subject", "From", "To", "Cc", "Bcc", "Date"],
                )
            )
        return parse_gmail_message(message)
    except HttpError as error:
        if error.resp.status == 404:
            return None
        raise


def _fetch_emails_for_messages(service, messages: list) -> List[EmailResponse]:
    emails: List[EmailResponse] = []
    for msg in messages:
        try:
            email = _fetch_email_message(service, msg["id"], full=False)
            if email:
                emails.append(email)
        except Exception as exc:
            logger.warning("Skipping email %s after Gmail fetch failure: %s", msg["id"], exc)
    return emails


def get_emails(user: User, db: Session, page_token: Optional[str] = None,
               max_results: int = 20, label_id: Optional[str] = None) -> EmailListResponse:
    service = get_gmail_service(user, db)

    list_kwargs = {
        "userId": "me",
        "pageToken": page_token,
        "maxResults": max_results,
    }
    if label_id:
        list_kwargs["labelIds"] = [label_id]

    results = _execute_gmail_request(service.users().messages().list(**list_kwargs))
    emails = _fetch_emails_for_messages(service, results.get("messages", []))

    return EmailListResponse(
        emails=emails,
        next_page_token=results.get("nextPageToken"),
        result_size_estimate=results.get("resultSizeEstimate", 0)
    )


def get_email_by_id(user: User, db: Session, email_id: str) -> Optional[EmailResponse]:
    service = get_gmail_service(user, db)
    return _fetch_email_message(service, email_id, full=True)


def search_emails(user: User, db: Session, query: str,
                  page_token: Optional[str] = None,
                  max_results: int = 20) -> SearchEmailsResponse:
    service = get_gmail_service(user, db)

    results = _execute_gmail_request(
        service.users().messages().list(
            userId="me",
            q=query,
            pageToken=page_token,
            maxResults=max_results,
        )
    )
    emails = _fetch_emails_for_messages(service, results.get("messages", []))

    return SearchEmailsResponse(
        emails=emails,
        next_page_token=results.get("nextPageToken"),
        result_size_estimate=results.get("resultSizeEstimate", 0)
    )


def send_email(user: User, db: Session, to: List[str], cc: List[str], 
               bcc: List[str], subject: str, body: str) -> dict:
    import base64
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    
    service = get_gmail_service(user, db)
    
    message = MIMEMultipart()
    message['to'] = ', '.join(to)
    if cc:
        message['cc'] = ', '.join(cc)
    if bcc:
        message['bcc'] = ', '.join(bcc)
    message['subject'] = subject
    
    message.attach(MIMEText(body, 'plain'))
    
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
    
    sent_msg = _execute_gmail_request(
        service.users().messages().send(
            userId="me",
            body={"raw": raw_message},
        )
    )
    
    return {'id': sent_msg['id'], 'threadId': sent_msg['threadId']}


def save_draft(user: User, db: Session, to: List[str], cc: List[str], 
               bcc: List[str], subject: str, body: str) -> dict:
    import base64
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    
    service = get_gmail_service(user, db)
    
    message = MIMEMultipart()
    message['to'] = ', '.join(to)
    if cc:
        message['cc'] = ', '.join(cc)
    if bcc:
        message['bcc'] = ', '.join(bcc)
    message['subject'] = subject
    message.attach(MIMEText(body, 'plain'))
    
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
    
    draft = _execute_gmail_request(
        service.users().drafts().create(
            userId="me",
            body={"message": {"raw": raw_message}},
        )
    )
    
    return {'id': draft['id'], 'messageId': draft['message']['id']}


def delete_email(user: User, db: Session, email_id: str):
    service = get_gmail_service(user, db)
    _execute_gmail_request(service.users().messages().trash(userId="me", id=email_id))
    return {"success": True}


def archive_email(user: User, db: Session, email_id: str):
    service = get_gmail_service(user, db)
    _execute_gmail_request(
        service.users().messages().modify(
            userId="me",
            id=email_id,
            body={"removeLabelIds": ["INBOX"]},
        )
    )
    return {"success": True}


def mark_as_read(user: User, db: Session, email_id: str):
    service = get_gmail_service(user, db)
    _execute_gmail_request(
        service.users().messages().modify(
            userId="me",
            id=email_id,
            body={"removeLabelIds": ["UNREAD"]},
        )
    )
    return {"success": True}


def mark_as_unread(user: User, db: Session, email_id: str):
    service = get_gmail_service(user, db)
    _execute_gmail_request(
        service.users().messages().modify(
            userId="me",
            id=email_id,
            body={"addLabelIds": ["UNREAD"]},
        )
    )
    return {"success": True}


def star_email(user: User, db: Session, email_id: str):
    service = get_gmail_service(user, db)
    _execute_gmail_request(
        service.users().messages().modify(
            userId="me",
            id=email_id,
            body={"addLabelIds": ["STARRED"]},
        )
    )
    return {"success": True}


def unstar_email(user: User, db: Session, email_id: str):
    service = get_gmail_service(user, db)
    _execute_gmail_request(
        service.users().messages().modify(
            userId="me",
            id=email_id,
            body={"removeLabelIds": ["STARRED"]},
        )
    )
    return {"success": True}


def get_labels(user: User, db: Session) -> List[LabelResponse]:
    service = get_gmail_service(user, db)
    results = _execute_gmail_request(service.users().labels().list(userId="me"))
    labels = results.get('labels', [])
    
    return [
        LabelResponse(id=label['id'], name=label['name'], type=label['type'])
        for label in labels
    ]


def download_attachment(user: User, db: Session, email_id: str, 
                        attachment_id: str) -> Tuple[bytes, str, str]:
    service = get_gmail_service(user, db)
    
    attachment = _execute_gmail_request(
        service.users().messages().attachments().get(
            userId="me",
            messageId=email_id,
            id=attachment_id,
        )
    )

    message = _execute_gmail_request(
        service.users().messages().get(
            userId="me",
            id=email_id,
            format="metadata",
            metadataHeaders=["filename"],
        )
    )
    
    filename = 'attachment'
    payload = message.get('payload', {})
    
    def find_filename(parts: list):
        for part in parts:
            if 'body' in part and part['body'].get('attachmentId') == attachment_id:
                return part.get('filename', filename)
            if 'parts' in part:
                found = find_filename(part['parts'])
                if found != filename:
                    return found
        return filename
    
    if 'parts' in payload:
        filename = find_filename(payload['parts'])
    
    data = attachment.get('data', '')
    decoded_data = decode_attachment(data)
    
    return decoded_data, filename, attachment.get('mimeType', 'application/octet-stream')
