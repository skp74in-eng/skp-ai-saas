from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from core.config import settings


# =====================================================
# PASSWORD HASHING (PRODUCTION SAFE)
# =====================================================

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str) -> str:
    """Hash plain password securely"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash"""
    return pwd_context.verify(plain_password, hashed_password)


# =====================================================
# TOKEN CREATION CORE
# =====================================================

def _create_token(
    data: Dict[str, Any],
    expires_delta: timedelta,
    token_type: str
) -> str:
    """
    Internal reusable token generator
    """

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + expires_delta

    to_encode.update({
        "exp": expire,
        "type": token_type,
        "iat": datetime.now(timezone.utc)
    })

    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return encoded_jwt


# =====================================================
# ACCESS TOKEN
# =====================================================

def create_access_token(
    data: dict,
    expires_delta: Optional[timedelta] = None
) -> str:

    expire_time = expires_delta or timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    return _create_token(
        data=data,
        expires_delta=expire_time,
        token_type="access_token"
    )


# =====================================================
# REFRESH TOKEN
# =====================================================

def create_refresh_token(
    data: dict
) -> str:

    return _create_token(
        data=data,
        expires_delta=timedelta(days=7),
        token_type="refresh_token"
    )


# =====================================================
# VERIFY TOKEN (GENERIC)
# =====================================================

def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Verify any JWT token (access or refresh)
    """

    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        return payload

    except JWTError:
        return None


# =====================================================
# VERIFY ACCESS TOKEN ONLY
# =====================================================

def verify_access_token(token: str) -> Optional[Dict[str, Any]]:
    payload = verify_token(token)

    if not payload:
        return None

    if payload.get("type") != "access_token":
        return None

    return payload


# =====================================================
# VERIFY REFRESH TOKEN ONLY
# =====================================================

def verify_refresh_token(token: str) -> Optional[Dict[str, Any]]:
    payload = verify_token(token)

    if not payload:
        return None

    if payload.get("type") != "refresh_token":
        return None

    return payload


# =====================================================
# EXTRACT USER ID FROM TOKEN (HELPER)
# =====================================================

def get_user_id_from_token(token: str) -> Optional[str]:
    payload = verify_access_token(token)

    if not payload:
        return None

    return payload.get("sub")