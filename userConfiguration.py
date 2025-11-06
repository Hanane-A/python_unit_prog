def add_setting(settings: dict, pair: tuple):
    key, value = pair
    key_lower = key.lower()

    if key_lower in (k.lower() for k in settings.keys()):
        return f"Setting '{key_lower}' already exists! Cannot add a new setting with this name."

    settings[key_lower] = value.lower()
    return f"Setting '{key_lower}' added with value '{value.lower()}' successfully!"


def update_setting(settings: dict, pair: tuple):
    key, value = pair
    key_lower = key.lower()

    if key_lower not in (k.lower() for k in settings.keys()):
        return f"Setting '{key_lower}' does not exist! Cannot update a non-existing setting."

    settings[key_lower] = value.lower()
    return f"Setting '{key_lower}' updated to '{value.lower()}' successfully!"


def delete_setting(settings: dict, key: str):
    key_lower = key.lower()

    if key_lower not in (k.lower() for k in settings.keys()):
        return f"Setting not found!"

    del settings[key_lower]
    return f"Setting '{key_lower}' deleted successfully!"


def view_settings(settings: dict):
    if not settings:
        return "No settings available."

    lines = [f"{str(k.capitalize())}: {v}" for k, v in settings.items()]
    return f"Current User Settings:\n" + "\n".join(lines) + "\n"

test_settings = {
    'theme': 'dark',
    'notifications': 'enabled',
    'volume': 'high'
}

print(add_setting({'la': 'light'}, ('THEME', 'dark')))

print(view_settings(test_settings))
