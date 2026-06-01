import logging

logger = logging.getLogger(__name__)


class DockerGenerator:

    @staticmethod
    def generate_fastapi_dockerfile():

        dockerfile = """
FROM python:3.11

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""

        logger.info("FastAPI Dockerfile generated")

        return dockerfile

    @staticmethod
    def generate_docker_compose():

        compose = """
version: '3.9'

services:

  backend:
    build: .
    ports:
      - "8000:8000"

  redis:
    image: redis:latest

  postgres:
    image: postgres:latest
"""

        logger.info("Docker Compose generated")

        return compose