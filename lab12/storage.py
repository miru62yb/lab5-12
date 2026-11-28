"""Чтение и запись JSON. Без диалогов с пользователем."""
import json
import logic
class StorageError(Exception):
    """Файл повреждён или содержит некорректные данные."""
def load_records(path):
    """Загружает и проверяет данные.
    FileNotFoundError — файла нет; StorageError — файл некорректен."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        raise
    except UnicodeDecodeError:
        raise StorageError("файл не в кодировке UTF-8")
    except json.JSONDecodeError as e:
        raise StorageError(f"повреждённый JSON ({e})")
    except OSError as e:
        raise StorageError(f"не удалось прочитать файл ({e})")
    error = logic.validate_records(data)
    if error:
        raise StorageError(error)
    return data
def save_records(path, records):
    """Сохраняет в UTF-8. При ошибке записи бросает OSError."""
    text = json.dumps(records, ensure_ascii=False, indent=2)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
