import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class TestGenerator:

    @staticmethod
    def generate_pytest(
        function_name: str
    ):

        test_code = f"""
import pytest


def test_{function_name}():

    result = {function_name}()

    assert result is not None
"""

        logger.info(
            f"Pytest generated for {function_name}"
        )

        return {
            "framework": "pytest",
            "generated_at": datetime.utcnow().isoformat(),
            "code": test_code
        }

    @staticmethod
    def generate_api_test(
        endpoint: str
    ):

        code = f"""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_api():

    response = client.get("{endpoint}")

    assert response.status_code == 200
"""

        return {
            "framework": "fastapi-testclient",
            "code": code
        }