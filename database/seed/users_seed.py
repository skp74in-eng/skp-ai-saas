from sqlalchemy.orm import Session

from database.db import SessionLocal
from models.user_model import User

from core.security import hash_password


DEFAULT_USERS = [
    {
        "full_name": "Super Admin",
        "username": "admin",
        "email": "admin@skpai.com",
        "password": "Admin@123",
        "role": "superadmin",
        "is_superuser": True,
        "is_verified": True,
    },
    {
        "full_name": "AI Manager",
        "username": "manager",
        "email": "manager@skpai.com",
        "password": "Manager@123",
        "role": "manager",
        "is_superuser": False,
        "is_verified": True,
    },
    {
        "full_name": "Demo User",
        "username": "demo",
        "email": "demo@skpai.com",
        "password": "Demo@123",
        "role": "user",
        "is_superuser": False,
        "is_verified": True,
    },
]


def create_user_if_not_exists(
    db: Session,
    user_data: dict,
):
    existing_user = (
        db.query(User)
        .filter(User.email == user_data["email"])
        .first()
    )

    if existing_user:
        print(f"⚠️ User already exists: {user_data['email']}")
        return

    new_user = User(
        full_name=user_data["full_name"],
        username=user_data["username"],
        email=user_data["email"],
        hashed_password=hash_password(
            user_data["password"]
        ),
        role=user_data["role"],
        is_active=True,
        is_verified=user_data["is_verified"],
        is_superuser=user_data["is_superuser"],
    )

    db.add(new_user)
    db.commit()

    print(f"✅ User created: {user_data['email']}")


def seed_users():
    db = SessionLocal()

    try:
        for user in DEFAULT_USERS:
            create_user_if_not_exists(db, user)

        print("🚀 User seeding completed")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding users: {e}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_users()