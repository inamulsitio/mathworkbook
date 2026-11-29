# === Stage 13: Массовое обновление ===
# Project: MathWorkbook
data_tasks_preview_update.py

from typing import Any, Callable, Dict, List, Optional


def preview_condition_matches(
    condition: str,
    condition_filter: str,
) -> bool:
    """Проверяет, совпадает ли условие задачи с заданным фильтром.

    Поддерживает точное совпадение и частичное по подстроке (без учёта регистра).
    """
    if condition_filter is None:
        return True
    if condition == condition_filter:
        return True
    return condition_filter.lower() in condition.lower()


def preview_changes_for_task(
    task: Dict[str, Any],
    updates: Dict[str, Any],
) -> Dict[str, Any]:
    """Формирует предпросмотр изменений для одной задачи.

    Возвращает копию задачи с применёнными обновлениями и список полей,
    которые изменятся.
    """
    preview: Dict[str, Any] = dict(task)
    changed_fields: List[str] = []
    for field, value in updates.items():
        preview[field] = value
        if field not in changed_fields:
            changed_fields.append(field)
    preview["changed_fields"] = changed_fields
    return preview


def preview_bulk_update(
    tasks: List[Dict[str, Any]],
    condition_filter: Optional[str],
    updates: Dict[str, Any],
    status_filter: Optional[str] = None,
) -> Dict[str, Any]:
    """Формирует предпросмотр массового обновления задач по условию.

    Args:
        tasks: список задач для обработки.
        condition_filter: фильтр по полю condition (подстрока или точное совпадение).
        updates: словарь с изменениями, которые будут применены.
        status_filter: опциональный фильтр по полю status.

    Returns:
        Словарь с результатами предпросмотра:
        matched_count, updated_count, previews, matched_fields.
    """
    previews: List[Dict[str, Any]] = []
    for task in tasks:
        if not preview_condition_matches(task.get("condition", ""), condition_filter):
            continue
        if status_filter is not None and task.get("status") != status_filter:
            continue
        previews.append(preview_changes_for_task(task, updates))
    return {
        "matched_count": len(previews),
        "updated_count": len(previews),
        "previews": previews,
        "matched_fields": list(updates.keys()),
    }


def select_tasks_by_condition(
    tasks: List[Dict[str, Any]],
    condition_filter: Optional[str],
    status_filter: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Возвращает задачи, подходящие под заданные фильтры.

    Используется для формирования списка задач, которые будут обновлены.
    """
    selected: List[Dict[str, Any]] = []
    for task in tasks:
        if not preview_condition_matches(task.get("condition", ""), condition_filter):
            continue
        if status_filter is not None and task.get("status") != status_filter:
            continue
        selected
