"""
OPEN MIND AI - Configuration
Version 0.1.0
"""

PROJECT_NAME = "OPEN MIND AI"
VERSION = "0.1.0"

DEFAULT_MODE = "offline"

SUPPORTED_MODES = [
    "online",
    "offline"
]

MAX_MESSAGE_LENGTH = 4000

FEATURES = {
    "chat": True,
    "developer_assistant": True,
    "conversation_history": True,
    "offline_mode": True,
    "online_mode": True
}
