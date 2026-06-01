import secrets

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


class CSRFMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        protected_methods = [
            "POST",
            "PUT",
            "DELETE",
            "PATCH",
        ]

        if request.method in protected_methods:

            csrf_token = request.headers.get(
                "X-CSRF-Token"
            )

            cookie_token = request.cookies.get(
                "csrf_token"
            )

            if (
                not csrf_token
                or not cookie_token
                or csrf_token != cookie_token
            ):
                return JSONResponse(
                    status_code=403,
                    content={
                        "success": False,
                        "message": "CSRF validation failed",
                    },
                )

        response = await call_next(request)

        if not request.cookies.get("csrf_token"):

            token = secrets.token_hex(32)

            response.set_cookie(
                key="csrf_token",
                value=token,
                httponly=True,
                secure=False,
                samesite="Lax",
            )

        return response