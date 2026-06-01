from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# =========================
# USER
# =========================
class UserCreate(BaseModel):
    full_name: str
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    full_name: str
    username: str
    email: EmailStr
    role: str
    is_active: bool

    class Config:
        from_attributes = True


# =========================
# CHAT
# =========================
class ChatCreate(BaseModel):
    role: str
    message: str


class ChatResponse(BaseModel):
    id: int
    message: str
    ai_response: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# =========================
# MEMORY
# =========================
class MemoryCreate(BaseModel):
    title: str
    content: str


class MemoryResponse(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True


# =========================
# SETTINGS
# =========================
class SettingSchema(BaseModel):
    key: str
    value: str

    class Config:
        from_attributes = True