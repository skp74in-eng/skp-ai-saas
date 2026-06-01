from typing import Dict
from fastapi import WebSocket
import logging


# =====================================================
# SAAS WEBSOCKET CONNECTION MANAGER (PRODUCTION READY)
# =====================================================

class ConnectionManager:

    def __init__(self):

        # user_id → websocket mapping
        self.active_connections: Dict[str, WebSocket] = {}

        # logger setup
        self.logger = logging.getLogger("websocket")

    # =====================================================
    # CONNECT USER
    # =====================================================

    async def connect(self, user_id: str, websocket: WebSocket):
        await websocket.accept()
        self.active_connections[user_id] = websocket

        self.logger.info(f"[WS CONNECTED] {user_id}")

    # =====================================================
    # DISCONNECT USER
    # =====================================================

    def disconnect(self, user_id: str):
        if user_id in self.active_connections:
            del self.active_connections[user_id]

        self.logger.info(f"[WS DISCONNECTED] {user_id}")

    # =====================================================
    # SEND MESSAGE TO ONE USER
    # =====================================================

    async def send_to_user(self, user_id: str, message: dict):

        websocket = self.active_connections.get(user_id)

        if not websocket:
            return

        try:
            await websocket.send_json(message)
        except Exception as e:
            self.logger.error(f"[WS SEND ERROR] {user_id}: {e}")
            self.disconnect(user_id)

    # =====================================================
    # SEND TEXT MESSAGE
    # =====================================================

    async def send_text(self, user_id: str, message: str):

        websocket = self.active_connections.get(user_id)

        if not websocket:
            return

        try:
            await websocket.send_text(message)
        except Exception as e:
            self.logger.error(f"[WS TEXT ERROR] {user_id}: {e}")
            self.disconnect(user_id)

    # =====================================================
    # BROADCAST TO ALL USERS
    # =====================================================

    async def broadcast(self, message: dict):

        for user_id, connection in list(self.active_connections.items()):
            try:
                await connection.send_json(message)
            except Exception as e:
                self.logger.error(f"[WS BROADCAST ERROR] {user_id}: {e}")
                self.disconnect(user_id)


# =====================================================
# GLOBAL SINGLETON INSTANCE (IMPORTANT FIX)
# =====================================================

manager = ConnectionManager()