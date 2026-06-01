from jose import jwt, JWTError
from fastapi import WebSocket

from core.config import settings


async def websocket_auth(websocket: WebSocket):

    token = websocket.query_params.get("token")

    if not token:
        await websocket.close(code=1008)
        return None

    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )

        return payload

    except JWTError:
        await websocket.close(code=1008)
        return None