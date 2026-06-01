from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Text,
)
from sqlalchemy.orm import relationship
from datetime import datetime

from database.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(255), nullable=False)
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)

    hashed_password = Column(String(500), nullable=False)

    profile_image = Column(String(500), nullable=True)
    bio = Column(Text, nullable=True)

    role = Column(String(50), default="user")

    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    is_superuser = Column(Boolean, default=False)

    last_login = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    chats = relationship(
        "Chat",
        back_populates="user",
        cascade="all, delete",
    )

    memories = relationship(
        "Memory",
        back_populates="user",
        cascade="all, delete",
    )

    tasks = relationship(
        "AITask",
        back_populates="user",
        cascade="all, delete",
    )

    notifications = relationship(
        "Notification",
        back_populates="user",
        cascade="all, delete",
    )

    logs = relationship(
        "SystemLog",
        back_populates="user",
        cascade="all, delete",
    )

    automations = relationship(
        "Automation",
        back_populates="user",
        cascade="all, delete",
    )

    analytics = relationship(
        "Analytics",
        back_populates="user",
        cascade="all, delete",
    )