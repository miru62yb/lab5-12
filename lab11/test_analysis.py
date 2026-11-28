import copy
import json
import tempfile
import unittest
from pathlib import Path

import analysis

TODOS = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]


def ids(tasks):
    return [t["id"] for t in tasks]


class AnalysisTests(unittest.TestCase):
    def test_valid(self):
        analysis.validate_todos(TODOS)

    def test_invalid(self):
        def bad(mutate):
            data = copy.deepcopy(TODOS)
            mutate(data)
            with self.assertRaises(ValueError):
                analysis.validate_todos(data)
        with self.assertRaises(ValueError):
            analysis.validate_todos({"id": 1})
        bad(lambda d: d[1].update(id=1))
        bad(lambda d: d[0].pop("userId"))
        bad(lambda d: d[0].update(completed="false"))
        bad(lambda d: d[0].update(id=True))
        bad(lambda d: d[0].update(title="  "))
        bad(lambda d: d.append(5))

    def test_counts_and_leaders(self):
        counts = analysis.completion_counts(TODOS)
        self.assertEqual(counts, {5: 2, 10: 2})
        leaders = analysis.top_users(counts)
        self.assertEqual(leaders, [5, 10])
        self.assertEqual(ids(analysis.leaders_tasks(TODOS, leaders)), [1, 3, 4, 5])

    def test_empty_and_all_false(self):
        self.assertEqual(analysis.top_users(analysis.completion_counts([])), [])
        data = [dict(t, completed=False) for t in TODOS]
        counts = analysis.completion_counts(data)
        self.assertEqual(counts, {5: 0, 10: 0})
        self.assertEqual(analysis.top_users(counts), [])
        self.assertEqual(analysis.leaders_tasks(data, []), [])

    def test_single_leader(self):
        self.assertEqual(analysis.top_users({1: 3, 2: 1}), [1])

    def test_select_variant1(self):
        self.assertEqual(ids(analysis.select_tasks(TODOS, 5)), [1, 2, 5])
        self.assertEqual(ids(analysis.select_tasks(TODOS, 10)), [3, 4])

    def test_select_unknown_user(self):
        self.assertEqual(analysis.select_tasks(TODOS, 99), [])

    def test_select_no_mutation(self):
        before = copy.deepcopy(TODOS)
        result = analysis.select_tasks(TODOS, 5)
        result[0]["title"] = "изменено"
        self.assertEqual(TODOS, before)

    def test_select_bad_args(self):
        with self.assertRaises(ValueError):
            analysis.select_tasks(TODOS, 5, 3)
        for bad in (0, -1, True, "5"):
            with self.assertRaises(ValueError):
                analysis.select_tasks(TODOS, bad)

    def test_json_roundtrip(self):
        selected = analysis.select_tasks(TODOS, 5)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "selected.json"
            path.write_text(json.dumps(selected, ensure_ascii=False), encoding="utf-8")
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), selected)


if __name__ == "__main__":
    unittest.main()
