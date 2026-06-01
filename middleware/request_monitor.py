import psutil
import time

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class RequestMonitorMiddleware(
    BaseHTTPMiddleware
):

    async def dispatch(
        self,
        request: Request,
        call_next,
    ):

        start_time = time.time()

        cpu_before = psutil.cpu_percent()

        memory_before = psutil.virtual_memory().percent

        response = await call_next(request)

        cpu_after = psutil.cpu_percent()

        memory_after = psutil.virtual_memory().percent

        process_time = round(
            time.time() - start_time,
            4,
        )

        response.headers["X-CPU-Before"] = str(
            cpu_before
        )

        response.headers["X-CPU-After"] = str(
            cpu_after
        )

        response.headers["X-Memory-Before"] = str(
            memory_before
        )

        response.headers["X-Memory-After"] = str(
            memory_after
        )

        response.headers["X-Execution-Time"] = str(
            process_time
        )

        return response