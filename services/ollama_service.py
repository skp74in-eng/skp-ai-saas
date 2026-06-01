from typing import Optional, Dict, Any

import httpx


# =====================================================
# OLLAMA SERVICE (LOCAL AI - PRODUCTION READY)
# =====================================================

class OllamaService:

    BASE_URL = "http://localhost:11434/api/generate"
    MODEL = "llama3"

    # =====================================================
    # MAIN GENERATE FUNCTION
    # =====================================================

    @staticmethod
    async def generate(
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:

        # =========================
        # SAFE PROMPT BUILDING
        # =========================
        if system_prompt:
            final_prompt = f"{system_prompt}\n\nUser: {prompt}"
        else:
            final_prompt = prompt

        payload = {
            "model": OllamaService.MODEL,
            "prompt": final_prompt,
            "stream": False
        }

        try:
            async with httpx.AsyncClient(timeout=120) as client:
                response = await client.post(
                    OllamaService.BASE_URL,
                    json=payload
                )

            response.raise_for_status()

            data = response.json()

            return {
                "success": True,
                "provider": "ollama",
                "response": data.get("response", "")
            }

        except httpx.TimeoutException:
            return {
                "success": False,
                "provider": "ollama",
                "error": "Ollama request timeout"
            }

        except httpx.HTTPStatusError as e:
            return {
                "success": False,
                "provider": "ollama",
                "error": f"Ollama API error: {str(e)}"
            }

        except Exception as e:
            return {
                "success": False,
                "provider": "ollama",
                "error": f"Unexpected error: {str(e)}"
            }