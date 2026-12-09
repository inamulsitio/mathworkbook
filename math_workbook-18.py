# === Stage 18: Недельный отчёт ===
# Project: MathWorkbook
def format_weekly_report(tasks, attempts):
    """Формирует недельный отчёт по задачам и попыткам в виде текстовой таблицы."""
    from collections import defaultdict

    task_stats = defaultdict(lambda: {"attempts": 0, "solved": 0, "correct": 0})
    for task in tasks:
        key = (task["тема"], task["сложность"], task["условие"])
        task_stats[key]["attempts"] += 1
        if task["статус"] == "решена":
            task_stats[key]["solved"] += 1
            for attempt in attempts:
                if attempt["задача"] == task["условие"]:
                    task_stats[key]["correct"] += 1

    header = (f"{'Тема':<12} {'Сложность':<10} {'Условие':<20} "
              f"{'Попытки':<8} {'Решено':<8} {'Верно':<8}")
    rows = [header]
    for (theme, difficulty, condition), stats in task_stats.items():
        rows.append(f"{theme:<12} {difficulty:<10} {condition:<20} "
                    f"{stats['attempts']:<8} {stats['solved']:<8} {stats['correct']:<8}")

    lines = ["=" * len(header)]
    lines.append(header)
    lines.append("=" * len(header))
    for row in rows:
        lines.append(row)
    lines.append("=" * len(header))
    return "\n".join(lines)


if __name__ == "__main__":
    sample_tasks = [
        {"условие": "уравнение x+2=5", "тема": "Алгебра", "сложность": "Лёгкая", "статус": "решена"},
        {"условие": "площадь круга", "тема": "Геометрия", "сложность": "Средняя", "статус": "не решена"},
        {"условие": "уравнение x+2=5", "тема": "Алгебра", "сложность": "Лёгкая", "статус": "не решена"},
    ]
    sample_attempts = [
        {"задача": "уравнение x+2=5"},
        {"задача": "площадь круга"},
        {"задача": "уравнение x+2=5"},
    ]
    print(format_weekly_report(sample_tasks, sample_attempts))
