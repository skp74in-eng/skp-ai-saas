from sqlalchemy.orm import Session

from database.db import SessionLocal
from models.plugin_model import Plugin


DEFAULT_PLUGINS = [
    {
        "plugin_name": "AI Voice Assistant",
        "version": "1.0.0",
        "description": "Voice command processing plugin",
        "author": "SKP AI",
        "plugin_type": "voice",
    },
    {
        "plugin_name": "Smart Automation",
        "version": "1.0.0",
        "description": "Workflow automation engine",
        "author": "SKP AI",
        "plugin_type": "automation",
    },
    {
        "plugin_name": "AI Analytics",
        "version": "1.0.0",
        "description": "Real-time analytics plugin",
        "author": "SKP AI",
        "plugin_type": "analytics",
    },
    {
        "plugin_name": "Memory Engine",
        "version": "1.0.0",
        "description": "Persistent AI memory system",
        "author": "SKP AI",
        "plugin_type": "memory",
    },
    {
        "plugin_name": "Notification Service",
        "version": "1.0.0",
        "description": "Push notification system",
        "author": "SKP AI",
        "plugin_type": "notification",
    },
]


def create_plugin_if_not_exists(
    db: Session,
    plugin_data: dict,
):
    existing_plugin = (
        db.query(Plugin)
        .filter(
            Plugin.plugin_name
            == plugin_data["plugin_name"]
        )
        .first()
    )

    if existing_plugin:
        print(
            f"⚠️ Plugin already exists: "
            f"{plugin_data['plugin_name']}"
        )
        return

    plugin = Plugin(
        plugin_name=plugin_data["plugin_name"],
        version=plugin_data["version"],
        description=plugin_data["description"],
        author=plugin_data["author"],
        plugin_type=plugin_data["plugin_type"],
        is_enabled=True,
    )

    db.add(plugin)
    db.commit()

    print(
        f"✅ Plugin installed: "
        f"{plugin_data['plugin_name']}"
    )


def seed_plugins():
    db = SessionLocal()

    try:
        for plugin in DEFAULT_PLUGINS:
            create_plugin_if_not_exists(
                db,
                plugin,
            )

        print("🚀 Plugin seeding completed")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding plugins: {e}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_plugins()