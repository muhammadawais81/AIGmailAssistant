import base64
from datetime import datetime, timezone
from typing import List, Optional, Tuple
from email.utils import parsedate_to_datetime

from ..gmail.schemas import AttachmentResponse, EmailResponse


def parse_gmail_message(message: dict) -> EmailResponse:
    """Parse Gmail API message into EmailResponse."""
    payload = message.get('payload', {})
    headers = payload.get('headers', [])
    
    subject = ''
    from_email = ''
    to_list: List[str] = []
    cc_list: List[str] = []
    bcc_list: List[str] = []
    date_str = None
    
    for header in headers:
        name = header.get('name', '').lower()
        value = header.get('value', '')
        
        if name == 'subject':
            subject = value
        elif name == 'from':
            from_email = value
        elif name == 'to':
            to_list = [email.strip() for email in value.split(',') if email.strip()]
        elif name == 'cc':
            cc_list = [email.strip() for email in value.split(',') if email.strip()]
        elif name == 'bcc':
            bcc_list = [email.strip() for email in value.split(',') if email.strip()]
        elif name == 'date':
            date_str = value
    
    date = None
    if date_str:
        try:
            date = parsedate_to_datetime(date_str)
            if date.tzinfo is None:
                date = date.replace(tzinfo=timezone.utc)
        except Exception:
            pass
    
    labels = message.get('labelIds', [])
    is_unread = 'UNREAD' in labels
    is_starred = 'STARRED' in labels
    
    body_plain, body_html, attachments = parse_message_parts(payload)
    
    return EmailResponse(
        id=message['id'],
        thread_id=message['threadId'],
        subject=subject,
        from_email=from_email,
        to=to_list if to_list else None,
        cc=cc_list if cc_list else None,
        bcc=bcc_list if bcc_list else None,
        date=date,
        snippet=message.get('snippet', ''),
        body_plain=body_plain,
        body_html=body_html,
        labels=labels,
        has_attachments=len(attachments) > 0,
        is_unread=is_unread,
        is_starred=is_starred,
        attachments=attachments
    )


def parse_message_parts(payload: dict) -> Tuple[Optional[str], Optional[str], List[AttachmentResponse]]:
    """Recursively parse message parts to get body and attachments."""
    body_plain = None
    body_html = None
    attachments: List[AttachmentResponse] = []
    
    def extract_data(data_str: Optional[str]) -> Optional[str]:
        if data_str:
            try:
                return base64.urlsafe_b64decode(data_str).decode('utf-8')
            except Exception:
                pass
        return None
    
    def process_part(part: dict):
        nonlocal body_plain, body_html
        
        mime_type = part.get('mimeType', '')
        filename = part.get('filename', '')
        part_body = part.get('body', {})
        attachment_id = part_body.get('attachmentId')
        data = part_body.get('data')
        
        if filename or attachment_id:
            attachments.append(AttachmentResponse(
                id=attachment_id or '',
                filename=filename,
                mimetype=mime_type,
                size=part_body.get('size', 0)
            ))
        elif mime_type == 'text/plain':
            body_plain = extract_data(data)
        elif mime_type == 'text/html':
            body_html = extract_data(data)
        
        if 'parts' in part:
            for sub_part in part['parts']:
                process_part(sub_part)
    
    if 'parts' in payload:
        for part in payload['parts']:
            process_part(part)
    else:
        process_part(payload)
    
    return body_plain, body_html, attachments


def decode_attachment(data: str) -> bytes:
    return base64.urlsafe_b64decode(data)
