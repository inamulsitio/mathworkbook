# === Stage 11: Быстрые фильтры ===
# Project: MathWorkbook
import datetime


def _parse_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
            try:
                return datetime.datetime.strptime(value, fmt).date()
            except ValueError:
                continue
    return None


def is_today(task, reference=None):
    date = _parse_date(task.get("date"))
    if date is None:
        return False
    ref = reference or datetime.date.today()
    return date == ref


def is_this_week(task, reference=None):
    date = _parse_date(task.get("date"))
    if date is None:
        return False
    ref = reference or datetime.date.today()
    start = ref - datetime.timedelta(days=ref.weekday())
    end = start + datetime.timedelta(days=6)
    return start <= date <= end


def is_overdue(task, reference=None):
    date = _parse_date(task.get("date"))
    if date is None:
        return False
    ref = reference or datetime.date.today()
    return date < ref


def apply_fast_filters(tasks, filter_name, reference=None):
    if filter_name == "today":
        return [t for t in tasks if is_today(t, reference)]
    if filter_name == "this_week":
        return [t for t in tasks if is_this_week(t, reference)]
    if filter_name == "overdue":
        return [t for t in tasks if is_overdue(t, reference)]
    return []
