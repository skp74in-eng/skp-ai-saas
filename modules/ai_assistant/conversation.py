import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ConversationManager:

    def __init__(self):

        self.conversations = []

    def start_conversation(
        self,
        user_id: str
    ):

        conversation = {
            "conversation_id": str(uuid.uuid4()),
            "user_id": user_id,
            "messages": [],
            "started_at": datetime.utcnow().isoformat()
        }

        self.conversations.append(conversation)

        logger.info(
            f"Conversation started for {user_id}"
        )

        return conversation

    def add_message(
        self,
        conversation_id: str,
        role: str,
        content: str
    ):

        for conversation in self.conversations:

            if (
                conversation["conversation_id"]
                == conversation_id
            ):

                conversation["messages"].append({
                    "role": role,
                    "content": content,
                    "timestamp": datetime.utcnow().isoformat()
                })

                return {
                    "success": True
                }

        return {
            "success": False,
            "error": "Conversation not found"
        }

    def get_conversations(self):

        return self.conversations