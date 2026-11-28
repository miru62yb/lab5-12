"""Логика проекта «План учебных занятий». Без ввода-вывода."""
KEYS = ("id", "title", "category", "amount", "completed")
def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)
def validate_record(record):
    """Возвращает текст ошибки или None, если запись корректна."""
    if not isinstance(record, dict):
        return "запись не является словарём"
    for key in KEYS:
        if key not in record:
            return f"нет ключа «{key}»"
    if not _is_int(record["id"]) or record["id"] <= 0:
        return "id должен быть положительным целым"
    for key in ("title", "category"):
        if not isinstance(record[key], str) or not record[key].strip():
            return f"«{key}» должно быть непустой строкой"
    if not _is_int(record["amount"]) or record["amount"] < 0:
        return "amount должен быть целым числом >= 0"
    if not isinstance(record["completed"], bool):
        return "completed должно быть булевым"
    return None
def validate_records(data):
    """Проверяет весь список. Возвращает текст ошибки или None."""
    if not isinstance(data, list):
        return "корень файла должен быть списком"
    seen = set()
    for i, record in enumerate(data, 1):
        error = validate_record(record)
        if error:
            return f"запись №{i}: {error}"
        if record["id"] in seen:
            return f"повторяется id {record['id']}"
        seen.add(record["id"])
    return None
def next_id(records):
    """max(id) + 1, для пустого списка — 1."""
    return max((r["id"] for r in records), default=0) + 1
def add_record(records, title, category, amount):
    """Добавляет запись со статусом False. Возвращает новую запись
    или None, если данные некорректны."""
    record = {
        "id": next_id(records),
        "title": title.strip() if isinstance(title, str) else title,
        "category": category.strip() if isinstance(category, str) else category,
        "amount": amount,
        "completed": False,
    }
    if validate_record(record):
        return None
    records.append(record)
    return record
def find_records(records, query):
    """Поиск по подстроке в названии без учёта регистра.
    Пустой запрос -> None. Данные не меняются."""
    query = query.strip().lower()
    if not query:
        return None
    return [r for r in records if query in r["title"].lower()]
def set_status(records, record_id, completed):
    """Устанавливает статус. False, если id не найден."""
    for r in records:
        if r["id"] == record_id:
            r["completed"] = completed
            return True
    return False
def delete_record(records, record_id):
    """Удаляет запись по id. False, если id не найден."""
    for i, r in enumerate(records):
        if r["id"] == record_id:
            del records[i]
            return True
    return False
def statistics(records):
    """Словарь: total, done, not_done, amount, by_category (по алфавиту).
    Данные не меняются."""
    by_category = {}
    for r in records:
        cat = r["category"].strip()
        by_category[cat] = by_category.get(cat, 0) + r["amount"]
    done = sum(1 for r in records if r["completed"])
    return {
        "total": len(records),
        "done": done,
        "not_done": len(records) - done,
        "amount": sum(r["amount"] for r in records),
        "by_category": dict(sorted(by_category.items())),
    }
