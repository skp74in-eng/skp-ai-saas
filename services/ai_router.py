from typing import Optional, Dict, Any

from services.groq_service import GroqService
from services.gemini_service import GeminiService
from services.openai_service import OpenAIService
from services.ollama_service import OllamaService


# =====================================================
# AI ROUTER (PRODUCTION SAAS LEVEL)
# =====================================================

class AIRouter:

    # 🔥 Priority fallback order (fast → slow)
    PROVIDER_PRIORITY = [
        "groq",
        "openai",
        "gemini",
        "ollama"
    ]

    PROVIDERS = {
        "groq": GroqService,
        "openai": OpenAIService,
        "gemini": GeminiService,
        "ollama": OllamaService
    }

    # =====================================================
    # MAIN ROUTE FUNCTION
    # =====================================================

    @staticmethod
    async def route(
        provider: str,
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:

        provider = (provider or "groq").lower()

        service = AIRouter.PROVIDERS.get(provider)

        if not service:
            return {
                "success": False,
                "error": f"Unsupported AI provider: {provider}"
            }

        # =========================
        # TRY SELECTED PROVIDER
        # =========================
        try:
            result = await service.generate(prompt, system_prompt)

            return {
                "success": True,
                "provider": provider,
                "response": result
            }

        except Exception as e:
            print(f"[AI ERROR] {provider}: {e}")

            # fallback system
            return await AIRouter._fallback(provider, prompt, system_prompt, str(e))

    # =====================================================
    # FALLBACK ENGINE (SMART RECOVERY SYSTEM)
    # =====================================================

    @staticmethod
    async def _fallback(
        failed_provider: str,
        prompt: str,
        system_prompt: Optional[str],
        error: str
    ) -> Dict[str, Any]:

        print(f"[FALLBACK TRIGGERED] Failed: {failed_provider}")

        # try other providers in order
        for provider in AIRouter.PROVIDER_PRIORITY:

            if provider == failed_provider:
                continue

            service = AIRouter.PROVIDERS.get(provider)

            if not service:
                continue

            try:
                result = await service.generate(prompt, system_prompt)

                return {
                    "success": True,
                    "provider": provider,
                    "fallback_used": True,
                    "original_failed_provider": failed_provider,
                    "response": result
                }

            except Exception as e:
                print(f"[FALLBACK ERROR] {provider}: {e}")
                continue

        # =========================
        # FINAL SAFE RESPONSE
        # =========================
        return {
            "success": False,
            "error": "All AI providers failed",
            "failed_provider": failed_provider,
            "message": "AI service temporarily unavailable. Please try again later."
        }