# === Stage 14: Статусы записей ===
# Project: MathWorkbook
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import Dict, List, Optional

TASK_STATUS = "task_status"


class TaskStatus(str, Enum):
    """Статусы жизненного цикла задачи."""

    DRAFT = "draft"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    SOLVED = "solved"
    ARCHIVED = "archived"
    BLOCKED = "blocked"


TRANSITIONS: Dict[TaskStatus, List[TaskStatus]] = {
    TaskStatus.DRAFT: [TaskStatus.ASSIGNED, TaskStatus.BLOCKED],
    TaskStatus.ASSIGNED: [TaskStatus.IN_PROGRESS, TaskStatus.BLOCKED, TaskStatus.ARCHIVED],
    TaskStatus.IN_PROGRESS: [TaskStatus.SOLVED, TaskStatus.BLOCKED, TaskStatus.ARCHIVED],
    TaskStatus.SOLVED: [TaskStatus.ARCHIVED],
    TaskStatus.ARCHIVED: [],
    TaskStatus.BLOCKED: [TaskStatus.IN_PROGRESS, TaskStatus.ARCHIVED],
}


@dataclass
class TaskStatusHistory:
    status: TaskStatus
    changed_at: date
    comment: str = ""


@dataclass
class Task:
    condition: str
    topic: str
    difficulty: str
    status: TaskStatus = TaskStatus.DRAFT
    history: List[TaskStatusHistory] = field(default_factory=list)
    attempts: List["Attempt"] = field(default_factory=list)

    @property
    def current_status(self) -> TaskStatus:
        return self.status

    def can_transition_to(self, target: TaskStatus) -> bool:
        return target in TRANSITIONS.get(self.status, [])

    def transition_to(self, target: TaskStatus, comment: str = "") -> None:
        if not self.can_transition_to(target):
            raise ValueError(
                f"Запрещённый переход из статуса {self.status.value} "
                f"в статус {target.value}"
            )
        self.status = target
        self.history.append(
            TaskStatusHistory(status=target, changed_at=date.today(), comment=comment)
        )
