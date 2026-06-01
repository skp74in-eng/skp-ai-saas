from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Dict, Any

from database.session import get_db
from database.schemas import UserCreate, UserLogin
from database.crud import create_user, get_user_by_email

from core.security import (
    verify_password,
    create_access_token,
    create_refresh_token
)


# =====================================================
# ROUTER CONFIG
# =====================================================

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


# =====================================================
# REGISTER USER
# =====================================================

@router.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:

    # =========================
    # CHECK EXISTING USER
    # =========================
    existing_user = get_user_by_email(db, user.email)

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # =========================
    # CREATE USER
    # =========================
    new_user = create_user(db, user)

    return {
        "success": True,
        "message": "User registered successfully",
        "user": {
            "id": new_user.id,
            "email": new_user.email,
            "role": getattr(new_user, "role", "user")
        }
    }


# =====================================================
# LOGIN USER
# =====================================================

@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:

    # =========================
    # FETCH USER
    # =========================
    db_user = get_user_by_email(db, user.email)

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    # =========================
    # VERIFY PASSWORD
    # =========================
    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    # =========================
    # CREATE TOKENS
    # =========================
    access_token = create_access_token(
        {
            "sub": db_user.email,
            "user_id": db_user.id,
            "role": getattr(db_user, "role", "user")
        }
    )

    refresh_token = create_refresh_token(
        {
            "sub": db_user.email,
            "user_id": db_user.id
        }
    )

    return {
        "success": True,
        "message": "Login successful",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "email": db_user.email,
            "role": getattr(db_user, "role", "user")
        }
    }


# =====================================================
# HEALTH CHECK
# =====================================================

@router.get("/health")
def auth_health():
    return {
        "status": "ok",
        "module": "auth",
        "jwt": "active"
    }