# === Stage 9: Поиск по нескольким словам ===
# Project: MathWorkbook
def parse_query(query):
    """Разбирает строку поиска на ключевые слова и исключения.

    Ключевые слова — токены без знаков препинания.
    Исключения — токены с префиксом «-» (например, «-алгебра»).
    Токены вида «-» без последующего слова игнорируются.
    """
    keywords = []
    exclusions = set()
    seen = set()

    for token in query.replace(",", " ").split():
        if token.startswith("-"):
            body = token[1:]
            if body:
                exclusions.add(body)
        else:
            if body not in seen:
                keywords.append(body)
                seen.add(body)
    return keywords, exclusions


def find_problem(problem, keywords, exclusions):
    """Определяет, соответствует ли задача поисковому запросу.

    Задача считается найденной, когда каждый ключевой термин встречается
    в условии или в теме, при этом ни один термин не должен совпадать
    с исключением.
    """
    fields = problem.get("condition", "") + " " + problem.get("topic", "")
    lowered = fields.lower()

    for keyword in keywords:
        if keyword.lower() not in lowered:
            return False

    for exclusion in exclusions:
        if exclusion.lower() in lowered:
            return False

    return True


def find_problems(problems, keywords, exclusions):
    """Возвращает подмножество задач, соответствующих запросу.

    Параметры problems — итерируемый объект задач.
    """
    return [problem for problem in problems if find_problem(problem, keywords, exclusions)]
