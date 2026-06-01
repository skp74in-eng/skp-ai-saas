from sqlalchemy.orm import Session

from database.db import SessionLocal
from database.models import SystemSetting


DEFAULT_SETTINGS = [
    {
        "key": "APP_NAME",
        "value": "SKP AI Enterprise",
    },
    {
        "key": "APP_VERSION",
        "value": "1.0.0",
    },
    {
        "key": "MAINTENANCE_MODE",
        "value": "false",
    },
    {
        "key": "AI_MODEL",
        "value": "gpt-5",
    },
    {
        "key": "MAX_UPLOAD_SIZE",
        "value": "100MB",
    },
    {
        "key": "ENABLE_ANALYTICS",
        "value": "true",
    },
    {
        "key": "ENABLE_NOTIFICATIONS",
        "value": "true",
    },
    {
        "key": "ENABLE_MEMORY_SYSTEM",
        "value": "true",
    },
    {
        "key": "DEFAULT_THEME",
        "value": "dark",
    },
    {
        "key": "AUTO_BACKUP",
        "value": "true",
    },
]


def create_setting_if_not_exists(
    db: Session,
    setting_data: dict,
):
    existing_setting = (
        db.query(SystemSetting)
        .filter(
            SystemSetting.key == setting_data["key"]
        )
        .first()
    )

    if existing_setting:
        print(
            f"⚠️ Setting already exists: "
            f"{setting_data['key']}"
        )
        return

    setting = SystemSetting(
        key=setting_data["key"],
        value=setting_data["value"],
    )

    db.add(setting)
    db.commit()

    print(f"✅ Setting added: {setting_data['key']}")


def seed_settings():
    db = SessionLocal()

    try:
        for setting in DEFAULT_SETTINGS:
            create_setting_if_not_exists(
                db,
                setting,
            )

        print("🚀 Settings seeding completed")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding settings: {e}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_settings()