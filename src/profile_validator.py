user_with_notifications = {
    "id": 1,
    "username": "lameck",
    "settings": {
        "notifications": True,
    },
}

user_without_settings = {
    "id": 2,
    "username": "alex",
}

user_with_empty_settings = {
    "id": 3,
    "username": "laura",
    "settings": {},
}

user_explicit_false = {
    "id": 4,
    "username": "David",
    "settings": {
        "notifications": False,
    },
}


def is_notified(user: dict) -> bool:
    settings = user.get("settings")
    if not isinstance(settings, dict):
        return False
    # Converts the value to True or False: truthy values (like True or "enabled") become True and False, None, 0, or missing values become False.
    return bool(settings.get("notifications", False))


print("User 1 (notifications set):", is_notified(user_with_notifications))
print("User 2 (no settings):", is_notified(user_without_settings))
print("User 3 (empty settings):", is_notified(user_with_empty_settings))
print("User 4 (notifications explicitly false):", is_notified(user_explicit_false))