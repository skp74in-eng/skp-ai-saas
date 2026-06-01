from sqlalchemy.orm import Session
from datetime import datetime

from database.models import ChatHistory


# =====================================================
# CHAT SERVICE (SAAS PERSISTENCE LAYER)
# =====================================================

class ChatService:

    # =====================================================
    # SAVE USER MESSAGE + AI RESPONSE
    # =====================================================

    @staticmethod
    def save_chat(
        db: Session,
        user_id: int,
        message: str,
        ai_response: str,
        provider: str = "groq",
        metadata: dict = None
    ):
        try:
            chat = ChatHistory(
                user_id=user_id,
                role="user",
                message=message,
                ai_response=ai_response,
                model=provider,
                metadata_json=metadata or {},
                created_at=datetime.utcnow()
            )

            db.add(chat)
            db.commit()
            db.refresh(chat)

            return chat

        except Exception as e:
            db.rollback()
            raise Exception(f"Chat save failed: {str(e)}")

    # =====================================================
    # GET USER CHAT HISTORY
    # =====================================================

    @staticmethod
    def get_user_chats(db: Session, user_id: int, limit: int = 50):
        try:
            return (
                db.query(ChatHistory)
                .filter(ChatHistory.user_id == user_id)
                .order_by(ChatHistory.created_at.desc())
                .limit(limit)
                .all()
            )

        except Exception as e:
            raise Exception(f"Chat fetch failed: {str(e)}")

    # =====================================================
    # DELETE CHAT HISTORY (OPTIONAL SaaS FEATURE)
    # =====================================================

    @staticmethod
    def delete_user_chats(db: Session, user_id: int):
        try:
            db.query(ChatHistory).filter(
                ChatHistory.user_id == user_id
            ).delete()

            db.commit()

            return True

        except Exception as e:
            db.rollback()
            raise Exception(f"Chat delete failed: {str(e)}")