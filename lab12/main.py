"""Консольное приложение «План учебных занятий» (вариант 1)."""
import sys
from pathlib import Path
import logic
import storage
DATA_PATH = Path(__file__).resolve().with_name("data.json")
MENU = """
1. Показать записи
2. Добавить запись
3. Поиск по названию
4. Изменить статус
5. Удалить запись
6. Статистика
7. Сохранить
8. Выход"""
def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Поле не может быть пустым.")
def ask_amount(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Введите целое число.")
            continue
        if value < 0:
            print("Число не может быть отрицательным.")
            continue
        return value
def ask_id(prompt="ID: "):
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("ID должен быть целым числом.")
        return None
def show(records):
    if not records:
        print("Нет записей")
        return
    for r in sorted(records, key=lambda r: r["id"]):
        status = "выполнено" if r["completed"] else "не выполнено"
        print(f"{r['id']}. {r['title']} [{r['category']}] — {r['amount']} ч — {status}")
def save(records):
    try:
        storage.save_records(DATA_PATH, records)
    except OSError as e:
        print(f"Ошибка сохранения: {e}")
        return False
    print("Сохранено.")
    return True
def do_add(records):
    title = ask_text("Название: ")
    category = ask_text("Категория: ")
    amount = ask_amount("Часы: ")
    logic.add_record(records, title, category, amount)
    print("Запись добавлена.")
def do_search(records):
    found = logic.find_records(records, input("Запрос: "))
    if found is None:
        print("Запрос не может быть пустым.")
    elif not found:
        print("Ничего не найдено.")
    else:
        show(found)
def do_status(records):
    record_id = ask_id()
    if record_id is None:
        return
    while True:
        answer = input("Выполнено? (да/нет): ").strip().lower()
        if answer in ("да", "нет"):
            break
    if logic.set_status(records, record_id, answer == "да"):
        print("Статус изменён.")
    else:
        print("Запись с таким ID не найдена.")
def do_delete(records):
    record_id = ask_id()
    if record_id is None:
        return
    if all(r["id"] != record_id for r in records):
        print("Запись с таким ID не найдена.")
        return
    if input("Удалить? (да для подтверждения): ").strip().lower() == "да":
        logic.delete_record(records, record_id)
        print("Запись удалена.")
    else:
        print("Отменено.")
def do_stats(records):
    s = logic.statistics(records)
    print(f"Всего: {s['total']}, выполнено: {s['done']}, "
          f"не выполнено: {s['not_done']}, часов: {s['amount']}")
    for cat, total in s["by_category"].items():
        print(f"  {cat}: {total} ч")
def do_exit(records):
    """Возвращает True, если можно выходить."""
    while True:
        answer = input("Сохранить перед выходом? (да/нет): ").strip().lower()
        if answer == "да":
            return save(records)
        if answer == "нет":
            return True
def main():
    try:
        records = storage.load_records(DATA_PATH)
    except FileNotFoundError:
        print("Файл data.json не найден, начинаем с пустого списка.")
        records = []
    except storage.StorageError as e:
        print(f"Ошибка данных: {e}. Файл не изменён.")
        sys.exit(1)

    actions = {
        "1": show, "2": do_add, "3": do_search,
        "4": do_status, "5": do_delete, "6": do_stats,
        "7": save,
    }
    while True:
        print(MENU)
        choice = input("Выбор: ").strip()
        if choice == "8":
            if do_exit(records):
                break
        elif choice in actions:
            actions[choice](records)
        else:
            print("Неизвестный пункт меню.")


if __name__ == "__main__":
    main()
