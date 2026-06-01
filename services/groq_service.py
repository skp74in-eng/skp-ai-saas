import httpx
from typing import Optional, Dict, Any

from core.config import settings


# =====================================================
# GROQ SERVICE (FAST + PRODUCTION SAFE)
# =====================================================

class GroqService:

    BASE_URL = "https://api.groq.com/openai/v1/chat/completions"

    MODEL = "llama3-70b-8192"

    # =====================================================
    # MAIN GENERATE FUNCTION
    # =====================================================

    @staticmethod
    async def generate(
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:

        if not settings.GROQ_API_KEY_1:
            return {
                "success": False,
                "error": "Groq API key not configured"
            }

        headers = {
            "Authorization": f"Bearer {settings.GROQ_API_KEY_1}",
            "Content-Type": "application/json"
        }

        messages = []

        # system prompt
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt
            })

        # user prompt
        messages.append({
            "role": "user",
            "content": prompt
        })

        payload = {
            "model": GroqService.MODEL,
            "messages": messages,
            "temperature": 0.7
        }

        try:
            async with httpx.AsyncClient(timeout=60) as client:
                response = await client.post(
                    GroqService.BASE_URL,
                    headers=headers,
                    json=payload
                )

            response.raise_for_status()

            data = response.json()

            return data["choices"][0]["message"]["content"]

        except httpx.TimeoutException:
            return {
                "success": False,
                "error": "Groq API timeout"
            }

        except httpx.HTTPStatusError as e:
            return {
                "success": False,
                "error": f"Groq API error: {str(e)}"
            }

        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }