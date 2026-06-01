from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.responses import JSONResponse


class AdminMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        admin_routes = [
            "/api/admin",
            "/api/system",
        ]

        if any(
            request.url.path.startswith(route)
            for route in admin_routes
        ):

            user = getattr(request.state, "user", None)

            if not user:
                return JSONResponse(
                    status_code=401,
                    content={
                        "success": False,
                        "message": "Unauthorized",
                    },
                )

            role = user.get("role")

            if role not in ["admin", "superadmin"]:
                return JSONResponse(
                    status_code=403,
                    content={
                        "success": False,
                        "message": "Admin access required",
                    },
                )

        response = await call_next(request)

        return response