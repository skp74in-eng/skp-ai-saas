import time
import logging

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("skp_ai_logger")


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        start_time = time.time()

        logger.info(
            f"➡️ Request: {request.method} "
            f"{request.url.path}"
        )

        response = await call_next(request)

        process_time = round(
            time.time() - start_time,
            4,
        )

        logger.info(
            f"✅ Response: {response.status_code} "
            f"| Time: {process_time}s"
        )

        response.headers["X-Process-Time"] = str(
            process_time
        )

        return response