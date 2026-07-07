from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime


class GoogleAuthRequest(BaseModel):
    code: str


class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    name: str


class AuthResponse(BaseModel):
    success: bool
    token: str
    user: UserResponse


class HealthResponse(BaseModel):
    status: str
