# === Stage 17: Просмотр истории ===
# Project: MathWorkbook
def format_task_history(task, attempts):
    """Формирует компактное представление истории одной задачи.

    Собирает строку из полей задачи и списка попыток, используя только
    стандартную библиотеку. Не ссылается на несуществующий код.
    """
    status_map = {
        "new": "NEW",
        "in_progress": "IN_PROGRESS",
        "solved": "SOLVED",
        "abandoned": "ABANDONED",
    }
    status = status_map.get(task["status"], task["status"].upper())
    attempts_count = len(attempts)
    solved_count = sum(1 for a in attempts if a.get("solved", False))
    last_result = "OK" if attempts and attempts[-1].get("solved", False) else "FAIL"
    line = f"[{status}] {task['title']} (#{task['id']})"
    line += f" | тема: {task['topic']}"
    line += f" | сложность: {task['difficulty']}"
    line += f" | попыток: {attempts_count}, решено: {solved_count}"
    line += f" | последняя: {last_result}"
    return line
