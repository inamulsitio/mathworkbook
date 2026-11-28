# === Stage 12: Слияние записей ===
# Project: MathWorkbook
def merge_records(records, key_fields):
    """Объединяет две задачи, выбирая победителя для каждого поля."""
    if len(records) != 2:
        raise ValueError("Метод ожидает ровно две задачи")

    first, second = records
    if first[key_fields[0]] != second[key_fields[0]]:
        raise ValueError("Задачи принадлежат разным темам")

    def pick(field):
        a = first.get(field)
        b = second.get(field)
        if a is None:
            return b
        if b is None:
            return a
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            return a if a >= b else b
        if isinstance(a, str) and isinstance(b, str):
            return a if a.lower() <= b.lower() else b
        return a

    merged = {
        "condition": pick("condition"),
        "topic": first["topic"],
        "difficulty": pick("difficulty"),
        "status": pick("status"),
    }
    return merged


if __name__ == "__main__":
    task_a = {
        "condition": "Реши уравнение x + 5 = 12",
        "topic": "Алгебра",
        "difficulty": 3,
        "status": "new",
    }
    task_b = {
        "condition": "Реши уравнение x - 3 = 4",
        "topic": "Алгебра",
        "difficulty": 2,
        "status": "solved",
    }

    result = merge_records([task_a, task_b], ["topic"])
    print(result)

    harder = {
        "condition": "Сложная задача",
        "topic": "Геометрия",
        "difficulty": 5,
        "status": "new",
    }
    easier = {
        "condition": "Простая задача",
        "topic": "Геометрия",
        "difficulty": 1,
        "status": "solved",
    }
    print(merge_records([harder, easier], ["topic"]))
