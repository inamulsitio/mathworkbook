# === Stage 19: Генератор задач ===
# Project: MathWorkbook
import random

random.seed()


def generate_task(topic, difficulty, count=1):
    """Сгенерировать задачи по теме со случайными параметрами.

    Args:
        topic: строка с названием темы, например "линейные уравнения".
        difficulty: число от 1 до 5, описывающее сложность задачи.
        count: сколько задач сгенерировать.

    Returns:
        список задач, каждая — словарь с полями:
        условие, тема, сложность, статус.
    """
    tasks = []
    for _ in range(count):
        if topic == "линейные уравнения":
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            c = random.randint(1, 10)
            condition = f"Решите уравнение: {a}x + {b} = {c}"
        elif topic == "квадратные уравнения":
            a = random.randint(1, 10)
            b = random.randint(-10, 10)
            c = random.randint(-10, 10)
            condition = f"Решите уравнение: {a}x^2 + {b}x + {c} = 0"
        elif topic == "системы уравнений":
            a = random.randint(1, 5)
            b = random.randint(1, 5)
            c = random.randint(1, 10)
            d = random.randint(1, 5)
            e = random.randint(1, 10)
            condition = (
                f"Решите систему уравнений: "
                f"{a}x + {b}y = {c}, {d}x + {e}y = {e}"
            )
        elif topic == "геометрия":
            side = random.randint(1, 20)
            condition = f"Найдите площадь квадрата со стороной {side}"
        else:
            number = random.randint(1, 100)
            condition = f"Вычислите значение выражения: {number}"

        status = "не решена"

        tasks.append({
            "условие": condition,
            "тема": topic,
            "сложность": difficulty,
            "статус": status,
        })

    return tasks


if __name__ == "__main__":
    print(generate_task("линейные уравнения", 3, 2))
    print(generate_task("геометрия", 2))
