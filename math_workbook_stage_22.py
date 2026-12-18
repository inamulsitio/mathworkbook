# === Stage 22: Серии по дням ===
# Project: MathWorkbook
from __future__ import annotations
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Iterable, List, Optional


@dataclass(frozen=True)
class DayAction:
    """Действие, привязанное к конкретному дню."""
    day: date
    action: str


@dataclass
class SeriesResult:
    """Результат расчёта серии дней подряд с действиями."""
    start: date
    end: date
    length: int
    actions: List[str]


def _iter_days(start: date, end: date) -> Iterable[date]:
    if start > end:
        start, end = end, start
    current = start
    while current <= end:
        yield current
        current += timedelta(days=1)


def collect_series(days: Iterable[date],
                   actions_by_day: dict[date, str]) -> List[SeriesResult]:
    """
    Находит максимальные серии подряд идущих дней, у которых есть
    действие в actions_by_day. Внутри серии действия собираются в порядке
    возрастания даты.

    Параметры
    ---------
    days : итерируемый объект с датами, которые могут участвовать в серии.
    actions_by_day : словарь, связывающий дату с описанием действия.

    Возвращает список серий (SeriesResult) в порядке возрастания даты начала.
    """
    days = list(_iter_days(*days) if len(days) == 2 else list(days))
    days = [d for d in days if d in actions_by_day]

    series: List[SeriesResult] = []
    if not days:
        return series

    current_start = days[0]
    current_actions: List[str] = []
    previous = days[0]

    def _flush(start: date, actions: List[str]) -> None:
        end = start + timedelta(days=len(actions) - 1)
        series.append(SeriesResult(start=start, end=end,
                                   length=len(actions), actions=actions))

    for current in days[1:]:
        if current == previous + timedelta(days=1):
            current_actions.append(actions_by_day[current])
        else:
            _flush(current_start, current_actions)
            current_start = current
            current_actions = [actions_by_day[current]]
        previous = current
    _flush(current_start, current_actions)
    return series


def series_of_days(days: Iterable[date],
                   actions_by_day: dict[date, str]) -> List[SeriesResult]:
    return collect_series(days, actions_by_day)
