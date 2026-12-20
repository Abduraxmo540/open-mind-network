
"""
OPEN MIND SELF-EVOLUTION ENGINE
Self-Repair Module
Version 0.1.0
"""


class SelfRepair:

    def __init__(self):
        self.repair_history = []

    def create_repair_plan(self, error):

        if error is None:
            return None

        plan = {
            "error_type": type(error).__name__,
            "error_message": str(error),
            "status": "repair_plan_created",
            "automatic_code_change": False
        }

        self.repair_history.append(plan)

        return plan

    def get_repair_history(self):
        return self.repair_history.copy()

    def clear_repair_history(self):
        self.repair_history.clear()
