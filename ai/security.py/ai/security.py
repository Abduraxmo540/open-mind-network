"""
OPEN MIND AI - Security Module
Version 0.1.0
"""

MAX_MESSAGE_LENGTH = 4000


def validate_message(message):
    if not isinstance(message, str):
        return False, "Invalid message type."

    message = message.strip()

    if not message:
        return False, "Message cannot be empty."

    if len(message) > MAX_MESSAGE_LENGTH:
        return False, "Message is too long."

    return True, message


def check_permission(action):
    restricted_actions = [
        "delete_files",
        "execute_system_command",
        "access_private_keys"
    ]

    if action in restricted_actions:
        return False

    return True
    
