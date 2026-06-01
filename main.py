from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# =========================
# ROUTES
# =========================
from routes import auth, ai
from websocket.routes import ws_router


# =====================================================
# APP INIT
# =====================================================

app = FastAPI(
    title="SKP AI SaaS",
    version="1.0.0"
)


# =====================================================
# CORS (FRONTEND CONNECT)
# =====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =====================================================
# ROUTES
# =====================================================

app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(ai.router, prefix="/api/ai", tags=["AI"])
app.include_router(ws_router)


# =====================================================
# HEALTH CHECK
# =====================================================

@app.get("/")
def home():
    return {
        "success": True,
        "message": "🚀 AI SaaS Backend Running Successfully",
        "status": "active"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "skp-ai-saas"
    }