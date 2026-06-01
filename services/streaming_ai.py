from typing import AsyncGenerator, Optional
import asyncio

from services.ai_router import AIRouter


# =====================================================
# STREAMING AI ENGINE (CHATGPT SAAS CORE)
# =====================================================

class StreamingAI:

    # =====================================================
    # MAIN STREAM FUNCTION
    # =====================================================

    @staticmethod
    async def stream_response(
        provider: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        chunk_size: int = 20
    ) -> AsyncGenerator[str, None]:

        try:
            # =========================
            # CALL AI ROUTER
            # =========================
            result = await AIRouter.route(
                provider=provider,
                prompt=prompt,
                system_prompt=system_prompt
            )

            # =========================
            # NORMALIZE RESPONSE (IMPORTANT FIX)
            # =========================
            if isinstance(result, dict):
                response_text = (
                    result.get("response")
                    or result.get("message")
                    or result.get("text")
                )
            else:
                response_text = str(result)

            # =========================
            # VALIDATION
            # =========================
            if not response_text:
                yield "⚠️ AI returned empty response"
                return

            # =========================
            # CHATGPT STYLE STREAMING
            # =========================
            buffer = ""

            for char in response_text:

                buffer += char

                # emit chunk when size reached
                if len(buffer) >= chunk_size:
                    yield buffer
                    buffer = ""

                    # simulate real-time typing effect
                    await asyncio.sleep(0.01)

            # send remaining text
            if buffer:
                yield buffer

        except Exception as e:
            yield f"❌ Streaming Error: {str(e)}"