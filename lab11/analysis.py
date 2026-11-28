"""Обработка списка задач: проверка, подсчёты, выбор. Без ввода-вывода."""


def validate_todos(data):
    """Проверяет структуру данных. При нарушении бросает ValueError."""
    if type(data) is not list:
        raise ValueError("корень должен быть списком")
    seen = set()
    for i, item in enumerate(data, 1):
        if type(item) is not dict:
            raise ValueError(f"элемент №{i} не является объектом")
        for key in ("id", "userId", "title", "completed"):
            if key not in item:
                raise ValueError(f"элемент №{i}: нет ключа «{key}»")
        for key in ("id", "userId"):
            if type(item[key]) is not int or item[key] <= 0:
                raise ValueError(f"элемент №{i}: «{key}» должен быть положительным целым")
        if type(item["title"]) is not str or not item["title"].strip():
            raise ValueError(f"элемент №{i}: «title» должен быть непустой строкой")
        if type(item["completed"]) is not bool:
            raise ValueError(f"элемент №{i}: «completed» должен быть булевым")
        if item["id"] in seen:
            raise ValueError(f"элемент №{i}: повторяется id {item['id']}")
        seen.add(item["id"])


def completion_counts(todos):
    """{userId: число выполненных задач}, включая пользователей с нулём."""
    counts = {}
    for t in todos:
        counts[t["userId"]] = counts.get(t["userId"], 0) + (1 if t["completed"] else 0)
    return counts


def top_users(counts):
    """Отсортированный список userId с максимумом. [] если пусто или максимум 0."""
    if not counts:
        return []
    best = max(counts.values())
    if best == 0:
        return []
    return sorted(u for u, n in counts.items() if n == best)


def leaders_tasks(todos, leaders):
    """Выполненные задачи лидеров в исходном порядке."""
    return [dict(t) for t in todos if t["completed"] and t["userId"] in leaders]


def select_tasks(todos, user_id, parameter=None):
    """Вариант 1: все задачи пользователя user_id в исходном порядке.
    parameter не используется и должен быть None. Исходные записи не меняются."""
    if parameter is not None:
        raise ValueError("для варианта 1 параметр должен быть None")
    if type(user_id) is not int or user_id <= 0:
        raise ValueError("user_id должен быть положительным целым")
    return [dict(t) for t in todos if t["userId"] == user_id]
