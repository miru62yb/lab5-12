"""Чтение matrix.txt, суммы и отчёт report.txt (лаб. 10)."""
from pathlib import Path

from files_lab import read_matrix, selected_sum
from table import column_sums, row_sums

BASE = Path(__file__).resolve().parent
MATRIX = BASE / "matrix.txt"
REPORT = BASE / "report.txt"


def read_positive_integer():
    """Спрашивает, пока не введено целое число больше нуля."""
    while True:
        text = input("Введите положительное целое число: ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Это не целое число.")
            continue
        if value > 0:
            return value
        print("Число должно быть больше нуля.")


def build_report(matrix):
    rows = " ".join(map(str, row_sums(matrix)))
    cols = " ".join(map(str, column_sums(matrix)))
    return (f"Суммы строк: {rows}\n"
            f"Суммы столбцов: {cols}\n"
            f"Результат варианта: {selected_sum(matrix)}\n")


def main():
    try:
        matrix = read_matrix(MATRIX)
        report = build_report(matrix)  # всё проверено до открытия отчёта
    except FileNotFoundError:
        print("Файл matrix.txt не найден.")
        return
    except UnicodeError:  # раньше ValueError: это его подкласс
        print("Ошибка кодировки: файл должен быть в UTF-8.")
        return
    except ValueError as e:
        print(f"Ошибка формата: {e}")
        return
    except OSError as e:
        print(f"Ошибка доступа к файлу: {e}")
        return

    try:
        with open(REPORT, "w", encoding="utf-8") as f:
            f.write(report)
    except OSError as e:
        print(f"Не удалось записать отчёт: {e}")
        return
    print(report, end="")
    print("Отчёт сохранён в report.txt")


if __name__ == "__main__":
    main()
