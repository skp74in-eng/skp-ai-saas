from fastapi import APIRouter, HTTPException
from typing import Dict, Any, Optional

from services.ai_service import AIService


# =====================================================
# ROUTER SETUP
# =====================================================

router = APIRouter(
    prefix="/api/ai",
    tags=["AI"]
)


# =====================================================
# AI SYSTEM STATUS
# =====================================================

@router.get("/status")
def ai_status() -> Dict[str, Any]:
    """
    AI system health check
    """

    return {
        "success": True,
        "ai_engine": "active",
        "architecture": "enterprise_saas",
        "memory": "enabled",
        "automation": "enabled",
        "streaming": "ready",
        "version": "2.0"
    }


# =====================================================
# MAIN AI GENERATION ENDPOINT
# =====================================================

@router.post("/generate")
async def generate_ai_response(data: Dict[str, Any]):
    """
    Main AI response generator (SaaS ready)
    """

    try:
        prompt = data.get("prompt")
        provider = data.get("provider", "default")
        system_prompt = data.get("system_prompt")

        # =========================
        # VALIDATION
        # =========================
        if not prompt or prompt.strip() == "":
            raise HTTPException(
                status_code=400,
                detail="Prompt cannot be empty"
            )

        # =========================
        # CALL AI SERVICE LAYER
        # =========================
        result = await AIService.generate_response(
            provider=provider,
            prompt=prompt,
            system_prompt=system_prompt
        )

        return {
            "success": True,
            "data": result
        }

    except HTTPException as he:
        raise he

    except Exception as e:
        return {
            "success": False,
            "error": "AI generation failed",
            "details": str(e)
        }


# =====================================================
# SIMPLE CHAT ENDPOINT (FRONTEND FRIENDLY)
# =====================================================

@router.post("/chat")
async def chat(data: Dict[str, Any]):
    """
    Simplified chat endpoint for frontend
    """

    prompt = data.get("prompt")

    if not prompt:
        raise HTTPException(
            status_code=400,
            detail="Prompt required"
        )

    response = await AIService.chat(prompt)

    return {
        "success": True,
        "response": response
    }


# =====================================================
# HEALTH CHECK FOR AI ENGINE
# =====================================================

@router.get("/health")
def health_check():
    """
    AI system health status
    """

    return AIService.health_check()