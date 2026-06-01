from typing import Optional, Dict, Any

from openai import AsyncOpenAI
from core.config import settings


# =====================================================
# OPENAI SERVICE (PRODUCTION READY)
# =====================================================

client = AsyncOpenAI(
    api_key=settings.OPENAI_API_KEY
)


class OpenAIService:

    MODEL = "gpt-4o-mini"

    # =====================================================
    # MAIN GENERATE FUNCTION
    # =====================================================

    @staticmethod
    async def generate(
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:

        if not settings.OPENAI_API_KEY:
            return {
                "success": False,
                "error": "OpenAI API key not configured"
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

        try:
            response = await client.chat.completions.create(
                model=OpenAIService.MODEL,
                messages=messages,
                temperature=0.7
            )

            return {
                "success": True,
                "provider": "openai",
                "response": response.choices[0].message.content
            }

        except Exception as e:
            return {
                "success": False,
                "provider": "openai",
                "error": f"OpenAI error: {str(e)}"
            }