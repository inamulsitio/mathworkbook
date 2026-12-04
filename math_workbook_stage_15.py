# === Stage 15: Смена статуса ===
# Project: MathWorkbook
from enum import Enum


class Status(Enum):
    NOT_STARTED = "not_started"
    ATTEMPTED = "attempted"
    SOLVED = "solved"
    ABANDONED = "abandoned"


class Task:
    def __init__(self, condition, topic, difficulty):
        self.condition = condition
        self.topic = topic
        self.difficulty = difficulty
        self.status = Status.NOT_STARTED
        self.attempts = 0
        self.last_attempt_reason = None

    def transition(self, target, reason):
        if target == Status.SOLVED and self.status in (
            Status.NOT_STARTED, Status.ATTEMPTED):
            self.status = target
            self.last_attempt_reason = reason
            return True
        if target == Status.ATTEMPTED and self.status in (
            Status.NOT_STARTED, Status.ATTEMPTED):
            self.status = target
            self.attempts += 1
            self.last_attempt_reason = reason
            return True
        if target == Status.ABANDONED and self.status == Status.ATTEMPTED:
            self.status = target
            self.last_attempt_reason = reason
            return True
        return False
