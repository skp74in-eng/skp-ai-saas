from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import json
import logging

from websocket.manager import manager
from services.streaming_ai import StreamingAI

# =====================================================
# WEBSOCKET ROUTER (CHATGPT SAAS REALTIME ENGINE)
# =====================================================

ws_router = APIRouter()

logger = logging.getLogger("ws")


# =====================================================
# CHAT WEBSOCKET ENDPOINT
# =====================================================

@ws_router.websocket("/ws/chat/{user_id}")
async def chat_ws(websocket: WebSocket, user_id: str):

    await manager.connect(user_id, websocket)

    try:
        while True:

            # =========================
            # RECEIVE DATA SAFELY
            # =========================
            raw_data = await websocket.receive_text()

            try:
                data = json.loads(raw_data)
            except Exception:
                await manager.send_to_user(user_id, {
                    "type": "error",
                    "message": "Invalid JSON format"
                })
                continue

            message = data.get("message", "").strip()
            provider = data.get("provider", "groq")
            system_prompt = data.get("system_prompt")

            # =========================
            # VALIDATION
            # =========================
            if not message:
                await manager.send_to_user(user_id, {
                    "type": "error",
                    "message": "Message cannot be empty"
                })
                continue

            # =========================
            # START EVENT
            # =========================
            await manager.send_to_user(user_id, {
                "type": "start",
                "message": "AI is generating response..."
            })

            # =========================
            # STREAM AI RESPONSE
            # =========================
            try:
                async for chunk in StreamingAI.stream_response(
                    provider=provider,
                    prompt=message,
                    system_prompt=system_prompt
                ):
                    await manager.send_to_user(user_id, {
                        "type": "stream",
                        "content": chunk
                    })

            except Exception as ai_error:
                logger.error(f"AI ERROR [{user_id}]: {ai_error}")

                await manager.send_to_user(user_id, {
                    "type": "error",
                    "message": "AI service failed"
                })

                continue

            # =========================
            # DONE EVENT
            # =========================
            await manager.send_to_user(user_id, {
                "type": "done",
                "message": "Response complete"
            })

    except WebSocketDisconnect:
        manager.disconnect(user_id)
        logger.info(f"User disconnected: {user_id}")

    except Exception as e:
        manager.disconnect(user_id)
        logger.error(f"WebSocket crash [{user_id}]: {e}")