from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.responses import JSONResponse
from jose import jwt, JWTError

from core.config import settings


# =====================================================
# AUTH MIDDLEWARE (PRODUCTION SAAS LEVEL)
# =====================================================

class AuthMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        # =========================
        # PUBLIC ROUTES (NO AUTH)
        # =========================
        public_routes = [
            "/",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/api/auth/login",
            "/api/auth/register",
            "/health"
        ]

        # Allow WebSocket separately (important)
        if request.url.path.startswith("/ws"):
            return await call_next(request)

        if request.url.path in public_routes:
            return await call_next(request)

        # =========================
        # TOKEN EXTRACTION
        # =========================
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return JSONResponse(
                status_code=401,
                content={
                    "success": False,
                    "message": "Authorization token missing"
                },
            )

        try:
            token = auth_header.replace("Bearer ", "").strip()

            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.ALGORITHM],
            )

            # Attach user to request
            request.state.user = payload

        except JWTError:
            return JSONResponse(
                status_code=401,
                content={
                    "success": False,
                    "message": "Invalid or expired token"
                },
            )

        # =========================
        # CONTINUE REQUEST FLOW
        # =========================
        response = await call_next(request)
        return response