"""Чтение todos.json, анализ и сохранение результатов (лабораторная 11)."""
import json
from pathlib import Path

import analysis

BASE = Path(__file__).resolve().parent
TODOS = BASE / "todos.json"
LEADERS = BASE / "leaders.json"
SELECTED = BASE / "selected.json"


def load_todos(path):
    """Читает и проверяет файл. Ошибки: FileNotFoundError, ValueError,
    UnicodeDecodeError, OSError."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    analysis.validate_todos(data)
    return data


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def ask_user_id():
    while True:
        text = input("user_id (положительное целое): ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Введите целое число.")
            continue
        if value > 0:
            return value
        print("Число должно быть положительным.")


def main():
    try:
        todos = load_todos(TODOS)
    except FileNotFoundError:
        print("Файл todos.json не найден.")
        return
    except UnicodeDecodeError:
        print("Файл не в кодировке UTF-8.")
        return
    except json.JSONDecodeError as e:  
        print(f"Некорректный JSON: {e}")
        return
    except ValueError as e:
        print(f"Ошибка структуры данных: {e}")
        return
    except OSError as e:
        print(f"Ошибка доступа к файлу: {e}")
        return

    counts = analysis.completion_counts(todos)
    leaders = analysis.top_users(counts)
    done = analysis.leaders_tasks(todos, leaders)
    print("Выполнено задач:", {str(u): n for u, n in counts.items()})
    print("Лидеры:", [str(u) for u in leaders] or "нет")

    user_id = ask_user_id()
    selected = analysis.select_tasks(todos, user_id)
    print(f"Задач пользователя {user_id}: {len(selected)}")

    try:
        save_json(LEADERS, done)
        save_json(SELECTED, selected)
    except OSError as e:
        print(f"Ошибка записи: {e}")
        return
    print("Результаты сохранены в leaders.json и selected.json")


if __name__ == "__main__":
    main()
