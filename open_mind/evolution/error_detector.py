"""
OPEN MIND SELF-EVOLUTION ENGINE
Error Detection Module
Version 0.1.0
"""


class ErrorDetector:

    def __init__(self):
        self.errors = []

    def detect(self, error):

        if error is None:
            return False

        error_record = {
            "type": type(error).__name__,
            "message": str(error)
        }

        self.errors.append(error_record)

        return True

    def get_errors(self):
        return self.errors.copy()

    def clear_errors(self):
        self.errors.clear()
