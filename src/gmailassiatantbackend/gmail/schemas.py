from typing import List, Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime


class AttachmentResponse(BaseModel):
    id: str
    filename: str
    mimetype: str
    size: int


class EmailResponse(BaseModel):
    id: str
    thread_id: str
    subject: str
    from_email: Optional[str] = None
    to: Optional[List[str]] = None
    cc: Optional[List[str]] = None
    bcc: Optional[List[str]] = None
    date: Optional[datetime] = None
    snippet: Optional[str] = None
    body_plain: Optional[str] = None
    body_html: Optional[str] = None
    labels: List[str]
    has_attachments: bool
    is_unread: bool
    is_starred: bool
    attachments: List[AttachmentResponse] = []


class EmailListResponse(BaseModel):
    emails: List[EmailResponse]
    next_page_token: Optional[str] = None
    result_size_estimate: int


class SendEmailRequest(BaseModel):
    to: List[EmailStr]
    cc: Optional[List[EmailStr]] = None
    bcc: Optional[List[EmailStr]] = None
    subject: str
    body: str


class LabelResponse(BaseModel):
    id: str
    name: str
    type: str


class SearchEmailsResponse(BaseModel):
    emails: List[EmailResponse]
    next_page_token: Optional[str] = None
    result_size_estimate: int
