from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import List, Optional

from ..auth.dependencies import get_current_user
from ..database.base import get_db
from ..models.user import User
from ..services.gmail_service import (
    get_emails,
    get_email_by_id,
    search_emails,
    send_email,
    save_draft,
    delete_email,
    archive_email,
    mark_as_read,
    mark_as_unread,
    star_email,
    unstar_email,
    get_labels,
    download_attachment
)
from ..gmail.schemas import (
    EmailResponse,
    EmailListResponse,
    SendEmailRequest,
    LabelResponse,
    SearchEmailsResponse
)

router = APIRouter(
    prefix="/api/gmail",
    tags=["gmail"],
    dependencies=[Depends(get_current_user)],
)


@router.get("/emails", response_model=EmailListResponse)
def get_latest_emails(
    page_token: Optional[str] = None,
    limit: int = 20,
    label: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_emails(current_user, db, page_token, limit, label)


@router.get("/emails/{email_id}", response_model=EmailResponse)
def get_single_email(
    email_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    email = get_email_by_id(current_user, db, email_id)
    if not email:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Email not found")
    return email


@router.get("/search", response_model=SearchEmailsResponse)
def search_gmail_emails(
    q: str,
    page_token: Optional[str] = None,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return search_emails(current_user, db, q, page_token, limit)


@router.post("/send")
def send_gmail_email(
    request: SendEmailRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return send_email(
        current_user,
        db,
        request.to,
        request.cc or [],
        request.bcc or [],
        request.subject,
        request.body
    )


@router.post("/draft")
def save_gmail_draft(
    request: SendEmailRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return save_draft(
        current_user,
        db,
        request.to,
        request.cc or [],
        request.bcc or [],
        request.subject,
        request.body
    )


@router.delete("/emails/{email_id}")
def delete_gmail_email(
    email_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return delete_email(current_user, db, email_id)


@router.post("/archive/{email_id}")
def archive_gmail_email(
    email_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return archive_email(current_user, db, email_id)


@router.post("/read/{email_id}")
def mark_gmail_read(
    email_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return mark_as_read(current_user, db, email_id)


@router.post("/unread/{email_id}")
def mark_gmail_unread(
    email_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return mark_as_unread(current_user, db, email_id)


@router.post("/star/{email_id}")
def star_gmail_email(
    email_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return star_email(current_user, db, email_id)


@router.post("/unstar/{email_id}")
def unstar_gmail_email(
    email_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return unstar_email(current_user, db, email_id)


@router.get("/labels", response_model=List[LabelResponse])
def get_gmail_labels(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_labels(current_user, db)


@router.get("/attachments/{email_id}/{attachment_id}")
def download_gmail_attachment(
    email_id: str,
    attachment_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    data, filename, mime_type = download_attachment(current_user, db, email_id, attachment_id)
    
    def iterfile():
        yield data
    
    return StreamingResponse(
        iterfile(),
        media_type=mime_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
