APP_NAME = "SKP SIR AI"

APP_VERSION = "5.0.0"

SYSTEM_NAME = "SKP-AI ENTERPRISE"

SUPPORTED_AI_MODELS = [
    "groq",
    "openai",
    "gemini",
    "ollama"
]

SUPPORTED_VOICE_MODELS = [
    "vosk",
    "whisper"
]

DEFAULT_AI_PROVIDER = "groq"

MAX_FILE_SIZE = 100 * 1024 * 1024

MAX_REQUESTS_PER_MINUTE = 100

TOKEN_TYPE_ACCESS = "access_token"

TOKEN_TYPE_REFRESH = "refresh_token"

SYSTEM_STATUS = [
    "online",
    "offline",
    "maintenance"
]
