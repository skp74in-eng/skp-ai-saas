from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text,
    ForeignKey,
    JSON,
)
from sqlalchemy.orm import relationship
from datetime import datetime

from database.base import Base


class Chat(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    role = Column(String(50), default="user")

    message = Column(Text, nullable=False)

    ai_response = Column(Text, nullable=True)

    metadata_json = Column(JSON, nullable=True)

    tokens_used = Column(Integer, default=0)

    model_name = Column(String(255), nullable=True)

    response_time = Column(String(50), nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship(
        "User",
        back_populates="chats",
    )