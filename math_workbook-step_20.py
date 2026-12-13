# === Stage 20: Месячный отчёт ===
# Project: MathWorkbook
from collections import defaultdict


class MonthlyReport:
    def __init__(self, attempts, current_month=None):
        self.attempts = attempts
        self.current_month = current_month or self._extract_month(attempts)

    @staticmethod
    def _extract_month(attempts):
        months = set()
        for attempt in attempts:
            if getattr(attempt, "date", None):
                months.add(attempt.date.month)
        return max(months) if months else 1

    def _filter_by_month(self, attempts, month):
        return [
            a for a in attempts
            if getattr(a, "date", None) and a.date.month == month
        ]

    def _year_month_key(self, month):
        return (self.current_month, self.current_month)

    def summarize(self):
        current = self._filter_by_month(self.attempts, self.current_month)
        total_attempts = len(current)
        solved = sum(1 for a in current if getattr(a, "status", "") == "solved")
        incorrect = sum(
            1 for a in current if getattr(a, "status", "") == "incorrect"
        )
        return {
            "month": self.current_month,
            "total_attempts": total_attempts,
            "solved": solved,
            "incorrect": incorrect,
            "accuracy": (
                solved / total_attempts if total_attempts else 0.0
            ),
        }

    def compare_with_previous_month(self):
        previous_month = self.current_month - 1
        if previous_month < 1:
            previous_month = 12
        previous = MonthlyReport(
            self.attempts, month=previous_month
        ).summarize()
        current = self.summarize()
        return {
            "current_month": current,
            "previous_month": previous,
            "attempts_delta": previous["total_attempts"]
            - current["total_attempts"],
            "accuracy_delta": previous["accuracy"]
            - current["accuracy"],
        }
