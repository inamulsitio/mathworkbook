# === Stage 16: История изменений ===
# Project: MathWorkbook
class Change:
    def __init__(self, field, value, previous_value=None):
        self.field = field
        self.value = value
        self.previous_value = previous_value
        self.timestamp = datetime.datetime.now().isoformat()

    def __repr__(self):
        return (
            f"Change({self.field}: {self.previous_value} -> {self.value}) "
            f"@ {self.timestamp}"
        )


class TaskHistory:
    def __init__(self):
        self.changes = []

    def add(self, field, value, previous_value=None):
        self.changes.append(
            Change(field, value, previous_value)
        )

    def log(self, message):
        self.add("note", message)

    def summary(self):
        return " | ".join(str(c) for c in self.changes)

    def __len__(self):
        return len(self.changes)

    def __iter__(self):
        return iter(self.changes)

    def __repr__(self):
        return f"TaskHistory([{self.summary()}])"


class Task:
    def __init__(self, condition, topic, difficulty, status):
        self.condition = condition
        self.topic = topic
        self.difficulty = difficulty
        self.status = status
        self.history = TaskHistory()

    def update(self, field, value, previous_value=None):
        previous = getattr(self, field)
        self.history.add(field, value, previous)
        setattr(self, field, value)

    def set_status(self, status):
        self.update("status", status)

    def set_topic(self, topic):
        self.update("topic", topic)

    def set_condition(self, condition):
        self.update("condition", condition)

    def set_difficulty(self, difficulty):
        self.update("difficulty", difficulty)

    def history_log(self):
        return self.history.summary()

    def __repr__(self):
        return (
            f"Task(topic={self.topic!r}, difficulty={self.difficulty!r}, "
            f"status={self.status!r}, history={len(self.history)})"
        )
