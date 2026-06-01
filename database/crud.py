from sqlalchemy.orm import Session
from database import models
from core.security import hash_password


# =========================
# USER CRUD
# =========================
def create_user(db: Session, user):
    db_user = models.User(
        full_name=user.full_name,
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password),
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_user_by_email(db: Session, email: str):
    return (
        db.query(models.User)
        .filter(models.User.email == email)
        .first()
    )


def get_user_by_username(db: Session, username: str):
    return (
        db.query(models.User)
        .filter(models.User.username == username)
        .first()
    )


def get_user_by_id(db: Session, user_id: int):
    return (
        db.query(models.User)
        .filter(models.User.id == user_id)
        .first()
    )


# =========================
# CHAT CRUD
# =========================
def create_chat(
    db: Session,
    user_id: int,
    role: str,
    message: str,
    ai_response: str,
):
    chat = models.ChatHistory(
        user_id=user_id,
        role=role,
        message=message,
        ai_response=ai_response,
    )

    db.add(chat)
    db.commit()
    db.refresh(chat)

    return chat


def get_user_chats(db: Session, user_id: int):
    return (
        db.query(models.ChatHistory)
        .filter(models.ChatHistory.user_id == user_id)
        .order_by(models.ChatHistory.created_at.desc())
        .all()
    )


# =========================
# MEMORY CRUD
# =========================
def create_memory(db: Session, user_id: int, title: str, content: str):
    memory = models.Memory(
        user_id=user_id,
        title=title,
        content=content,
    )

    db.add(memory)
    db.commit()
    db.refresh(memory)

    return memory


def get_memories(db: Session, user_id: int):
    return (
        db.query(models.Memory)
        .filter(models.Memory.user_id == user_id)
        .all()
    )


# =========================
# SETTINGS CRUD
# =========================
def set_setting(db: Session, key: str, value: str):
    setting = (
        db.query(models.SystemSetting)
        .filter(models.SystemSetting.key == key)
        .first()
    )

    if setting:
        setting.value = value
    else:
        setting = models.SystemSetting(
            key=key,
            value=value,
        )
        db.add(setting)

    db.commit()
    return setting


def get_setting(db: Session, key: str):
    return (
        db.query(models.SystemSetting)
        .filter(models.SystemSetting.key == key)
        .first()
    )