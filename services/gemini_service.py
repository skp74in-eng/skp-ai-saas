from typing import Optional, Dict, Any

from google import genai
from core.config import settings


# =====================================================
# GEMINI SERVICE (PRODUCTION READY)
# =====================================================

class GeminiService:

    MODEL = "gemini-1.5-pro"

    # =====================================================
    # MAIN GENERATE FUNCTION
    # =====================================================

    @staticmethod
    async def generate(
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:

        if not settings.GEMINI_API_KEY:
            return {
                "success": False,
                "error": "Gemini API key not configured"
            }

        try:
            client = genai.Client(api_key=settings.GEMINI_API_KEY)

            # =========================
            # BUILD INPUT CONTEXT
            # =========================
            if system_prompt:
                full_prompt = f"{system_prompt}\n\nUser: {prompt}"
            else:
                full_prompt = prompt

            # =========================
            # CALL GEMINI API
            # =========================
            response = client.models.generate_content(
                model=GeminiService.MODEL,
                contents=full_prompt
            )

            return {
                "success": True,
                "response": response.text,
                "provider": "gemini"
            }

        except Exception as e:
            return {
                "success": False,
                "error": f"Gemini error: {str(e)}",
                "provider": "gemini"
            }