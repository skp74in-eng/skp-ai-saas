ROLE_PERMISSIONS = {
    "admin": ["all"],
    "user": [
        "chat",
        "voice",
        "automation"
    ]
}


def has_permission(role: str, permission: str):
    permissions = ROLE_PERMISSIONS.get(role, [])

    return "all" in permissions or permission in permissions