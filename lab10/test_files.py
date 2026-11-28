import io
import tempfile
import unittest.mock
from pathlib import Path

import main
from files_lab import read_matrix, selected_sum


def run(content):
    """Записывает content во временный файл и читает его через read_matrix."""
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "m.txt"
        path.write_text(content, encoding="utf-8")
        return read_matrix(path)


def expect_error(content, fragment=None):
    try:
        run(content)
    except ValueError as e:
        if fragment is not None:
            assert fragment in str(e), str(e)
    else:
        assert False, "Ошибка не обнаружена"


assert run("1 2\n7 -1\n") == [[7, -1]]
assert run("1 1\n0") == [[0]]
assert run("2 3\n1 -2 3\n4 0 -6\n") == [[1, -2, 3], [4, 0, -6]]

expect_error("")
expect_error("0 3\n")
expect_error("1 2\n1\n", "строка 2")
expect_error("1 2\n1 x\n", "строка 2")
expect_error("1 1\n0\n0\n")
expect_error("1 1\n\n0\n")        # пустая строка
expect_error("2 1\n1\n")          # не хватает строк
expect_error("a b\n1\n")

try:
    with tempfile.TemporaryDirectory() as d:
        read_matrix(Path(d) / "нет.txt")
except FileNotFoundError:
    pass
else:
    assert False, "Ошибка не обнаружена"

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 8
assert selected_sum([[-1, 0]]) == 0
assert selected_sum([[5]]) == 5

# read_positive_integer: abc, 0, -2, 3
with unittest.mock.patch("builtins.input", side_effect=["abc", "0", "-2", "3"]), \
        unittest.mock.patch("sys.stdout", new_callable=io.StringIO) as out:
    assert main.read_positive_integer() == 3
assert "не целое" in out.getvalue() and "больше нуля" in out.getvalue()

assert main.build_report([[1, -2, 3], [4, 0, -6]]) == (
    "Суммы строк: 2 -2\nСуммы столбцов: 5 -2 -3\nРезультат варианта: 8\n")

print("Все тесты пройдены")
