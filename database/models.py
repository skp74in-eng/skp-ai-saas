from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Text,
    ForeignKey,
    JSON,
    Index
)

from sqlalchemy.orm import relationship
from datetime import datetime

from database.base import Base


# =====================================================
# USER MODEL (CORE SAAS)
# =====================================================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(255), nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)

    hashed_password = Column(String(500), nullable=False)

    profile_image = Column(String(500), nullable=True)

    role = Column(String(50), default="user")  # user / admin / pro

    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    is_superuser = Column(Boolean, default=False)

    last_login = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # relations
    chats = relationship("ChatHistory", back_populates="user", cascade="all, delete")
    logs = relationship("ActivityLog", back_populates="user", cascade="all, delete")


# =====================================================
# CHAT HISTORY (CHATGPT CORE)
# =====================================================
class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), index=True)

    role = Column(String(50), nullable=False)  # user / assistant
    message = Column(Text, nullable=False)

    ai_response = Column(Text, nullable=True)

    model = Column(String(100), default="groq")
    tokens_used = Column(Integer, default=0)

    metadata_json = Column(JSON, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="chats")


# INDEX (CHAT PERFORMANCE)
Index("idx_chat_user_id", ChatHistory.user_id)


# =====================================================
# MEMORY (AI PERSONALIZATION)
# =====================================================
class Memory(Base):
    __tablename__ = "memory"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), index=True)

    title = Column(String(255))
    content = Column(Text)

    embedding = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)


Index("idx_memory_user_id", Memory.user_id)


# =====================================================
# API KEYS (MULTI PROVIDER)
# =====================================================
class APIKey(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, index=True)

    provider = Column(String(100), index=True)
    api_key = Column(String(500))

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)


# =====================================================
# SYSTEM SETTINGS (ADMIN CONTROL PANEL)
# =====================================================
class SystemSetting(Base):
    __tablename__ = "system_settings"

    id = Column(Integer, primary_key=True, index=True)

    key = Column(String(255), unique=True, index=True)
    value = Column(Text)

    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# =====================================================
# ACTIVITY LOGS (AUDIT SYSTEM)
# =====================================================
class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), index=True)

    action = Column(String(255))
    ip_address = Column(String(100))
    device = Column(String(255))

    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="logs")


Index("idx_logs_user_id", ActivityLog.user_id)


# =====================================================
# FILE STORAGE SYSTEM
# =====================================================
class FileStorage(Base):
    __tablename__ = "file_storage"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, index=True)

    filename = Column(String(255))
    filepath = Column(String(500))

    filetype = Column(String(100))
    filesize = Column(Integer)

    created_at = Column(DateTime, default=datetime.utcnow)


# =====================================================
# AI TASK SYSTEM (BACKGROUND JOBS)
# =====================================================
class AITask(Base):
    __tablename__ = "ai_tasks"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, index=True)

    task_name = Column(String(255))
    status = Column(String(100), default="pending")

    input_data = Column(JSON)
    output_data = Column(JSON)

    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)


Index("idx_task_user_id", AITask.user_id)
Index("idx_task_status", AITask.status)