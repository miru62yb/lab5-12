from table import column_sums, diagonal_pattern, row_sums, transform

assert row_sums([[1, 2, 3], [4, 5, 6]]) == [6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]

assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]

assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0]]

control = [[-2, 0, 3], [4, -5, 6]]
assert transform(control) == [[0, 0, 3], [4, 0, 6]]

# исходная матрица не меняется, строки не общие
result = transform(control)
result[0][0] = 99
assert control == [[-2, 0, 3], [4, -5, 6]]
assert result[0] is not control[0]

print("Все тесты пройдены")
