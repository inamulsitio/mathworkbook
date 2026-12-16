# === Stage 21: Скользящее среднее ===
# Project: MathWorkbook
import statistics


Task = type("Task", (), {})


def moving_average(values, window):
    values = list(values)
    if not values:
        return []
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if window > len(values):
        window = len(values)
    averages = []
    for i in range(len(values) - window + 1):
        window_values = values[i:i + window]
        averages.append(statistics.fmean(window_values))
    return averages


def cumulative_average(values):
    values = list(values)
    if not values:
        return []
    cumulative = []
    running_sum = 0.0
    for value in values:
        running_sum += value
        cumulative.append(running_sum / len(values))
    return cumulative


def smooth_task_metric(tasks, attribute, window):
    series = [getattr(task, attribute, None) for task in tasks]
    cleaned = [value for value in series if value is not None]
    if not cleaned:
        return []
    return moving_average(cleaned, window)
