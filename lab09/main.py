"""Ввод таблицы, суммы, диагональный шаблон и преобразование (лаб. 9)."""
from table import column_sums, diagonal_pattern, row_sums, transform


def read_positive(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Введите целое число.")
            continue
        if value > 0:
            return value
        print("Число должно быть больше нуля.")


def read_row(columns):
    while True:
        try:
            row = [int(x) for x in input("Строка: ").split()]
        except ValueError:
            print("Нужны только целые числа.")
            continue
        if len(row) == columns:
            return row
        print(f"Нужно ровно {columns} чисел.")


def show(matrix):
    for row in matrix:
        print(*row)


def main():
    rows = read_positive("Число строк: ")
    columns = read_positive("Число столбцов: ")
    matrix = [read_row(columns) for _ in range(rows)]

    print("Суммы строк:", *row_sums(matrix))
    print("Суммы столбцов:", *column_sums(matrix))

    size = read_positive("Размер шаблона: ")
    print("Диагональный шаблон:")
    show(diagonal_pattern(size))

    print("Исходная таблица:")
    show(matrix)
    print("После преобразования:")
    show(transform(matrix))


if __name__ == "__main__":
    main()
