"""Функции для работы с таблицами (списками списков). Без ввода-вывода."""


def row_sums(matrix):
    """Суммы по строкам. [] -> []."""
    return [sum(row) for row in matrix]


def column_sums(matrix):
    """Суммы по столбцам. [] -> []. Матрица прямоугольная."""
    if not matrix:
        return []
    return [sum(row[j] for row in matrix) for j in range(len(matrix[0]))]


def diagonal_pattern(size):
    """Квадрат size x size: 0 на главной диагонали, 1 выше, 2 ниже."""
    return [[0 if r == c else 1 if r < c else 2 for c in range(size)]
            for r in range(size)]


def transform(matrix):
    """Вариант 1: каждый отрицательный элемент становится 0.
    Возвращает новую матрицу, исходная не меняется."""
    return [[0 if x < 0 else x for x in row] for row in matrix]
