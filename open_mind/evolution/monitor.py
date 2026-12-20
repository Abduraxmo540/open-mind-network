"""
OPEN MIND SELF-EVOLUTION ENGINE
Self-Monitoring Module
Version 0.1.0
"""

from datetime import datetime, timezone


class SelfMonitor:

    def __init__(self):
        self.events = []

    def record_event(self, event_type, message):

        event = {
            "type": event_type,
            "message": str(message),
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.events.append(event)

        return event

    def get_events(self):
        return self.events.copy()

    def clear_events(self):
        self.events.clear()
