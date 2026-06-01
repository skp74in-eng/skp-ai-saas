from collections import defaultdict
from time import time

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


RATE_LIMIT = 100
TIME_WINDOW = 60

request_history = defaultdict(list)


class RateLimitMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        client_ip = request.client.host

        current_time = time()

        request_history[client_ip] = [
            timestamp
            for timestamp in request_history[client_ip]
            if current_time - timestamp < TIME_WINDOW
        ]

        if (
            len(request_history[client_ip])
            >= RATE_LIMIT
        ):
            return JSONResponse(
                status_code=429,
                content={
                    "success": False,
                    "message": "Too many requests",
                },
            )

        request_history[client_ip].append(current_time)

        response = await call_next(request)

        return response