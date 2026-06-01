import time
import logging
from typing import Optional, Dict, Any

from services.ai_router import AIRouter


# =====================================================
# LOGGING
# =====================================================

logger = logging.getLogger("ai_service")


# =====================================================
# AI SERVICE (PRODUCTION CORE ENGINE)
# =====================================================

class AIService:
    """
    Enterprise AI Service Layer
    Handles:
    - Provider routing
    - Fallback handling
    - Latency tracking
    - Safe response wrapper
    """

    # ---------------------------------------------
    # MAIN GENERATION METHOD
    # ---------------------------------------------

    @staticmethod
    async def generate_response(
        provider: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        user_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:

        start_time = time.time()

        try:
            # =========================
            # INPUT VALIDATION
            # =========================
            if not prompt or prompt.strip() == "":
                return {
                    "success": False,
                    "error": "Prompt cannot be empty"
                }

            # =========================
            # ROUTE TO AI ENGINE
            # =========================
            response = await AIRouter.route(
                provider=provider,
                prompt=prompt,
                system_prompt=system_prompt
            )

            # =========================
            # LATENCY CALCULATION
            # =========================
            latency = round(time.time() - start_time, 3)

            # =========================
            # SUCCESS RESPONSE WRAPPER
            # =========================
            return {
                "success": True,
                "provider": provider,
                "response": response,
                "latency": latency,
                "user_id": user_id,
                "metadata": metadata or {}
            }

        except Exception as e:
            logger.error(f"AI Service Error: {str(e)}")

            # =========================
            # FALLBACK RESPONSE
            # =========================
            return {
                "success": False,
                "error": "AI service temporarily unavailable",
                "details": str(e),
                "provider": provider
            }

    # ---------------------------------------------
    # SIMPLE WRAPPER (FOR ROUTES)
    # ---------------------------------------------

    @staticmethod
    async def chat(prompt: str, provider: str = "default"):
        """
        Simplified chat interface
        """

        return await AIService.generate_response(
            provider=provider,
            prompt=prompt
        )

    # ---------------------------------------------
    # HEALTH CHECK
    # ---------------------------------------------

    @staticmethod
    def health_check() -> Dict[str, Any]:
        """
        AI system health status
        """

        return {
            "status": "ok",
            "service": "AIService",
            "timestamp": time.time()
        }