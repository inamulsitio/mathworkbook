# === Stage 10: Группировка ===
# Project: MathWorkbook
def group_by_topic(tasks):
    groups = {}
    for task in tasks:
        topic = task["тема"]
        if topic not in groups:
            groups[topic] = []
        groups[topic].append(task)
    return groups


def count_by_topic(tasks):
    counts = {}
    for task in tasks:
        topic = task["тема"]
        counts[topic] = counts.get(topic, 0) + 1
    return counts


def summarize_by_topic(tasks):
    summary = {}
    for task in tasks:
        topic = task["тема"]
        entry = summary.setdefault(topic, {"задач": 0, "попытки": {}})
        entry["задач"] += 1
        entry["попытки"].setdefault(task["id"], 0)
    return summary


if __name__ == "__main__":
    sample = [
        {"условие": "x + 2 = 5", "тема": "Уравнения", "сложность": "easy", "статус": "done"},
        {"условие": "2 * 3", "тема": "Арифметика", "сложность": "easy", "статус": "todo"},
        {"условие": "x^2 - 4", "тема": "Уравнения", "сложность": "hard", "статус": "todo"},
        {"условие": "a + b", "тема": "Арифметика", "сложность": "easy", "статус": "done"},
    ]
    groups = group_by_topic(sample)
    counts = count_by_topic(sample)
    for topic, n in counts.items():
        print(f"{topic}: {n}")
