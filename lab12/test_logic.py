import unittest
import logic
def sample():
    return [
        {"id": 1, "title": "A", "category": "лекция", "amount": 4, "completed": False},
        {"id": 2, "title": "B", "category": "практика", "amount": 2, "completed": True},
    ]
class LogicTests(unittest.TestCase):
    def test_validate_ok(self):
        self.assertIsNone(logic.validate_records(sample()))

    def test_validate_bad(self):
        for change in ({"amount": -1}, {"amount": True}, {"amount": "3"},
                       {"title": "  "}, {"completed": 1}, {"id": 0}):
            data = sample()
            data[0].update(change)
            self.assertIsNotNone(logic.validate_records(data), change)

    def test_duplicate_ids(self):
        data = sample()
        data[1]["id"] = 1
        self.assertIsNotNone(logic.validate_records(data))

    def test_add_strips_and_ids(self):
        data = sample()
        r = logic.add_record(data, "  Тема ", " лекция ", 1)
        self.assertEqual((r["id"], r["title"], r["category"], r["completed"]),
                         (3, "Тема", "лекция", False))
        self.assertIsNone(logic.add_record(data, "x", "y", -5))
        self.assertEqual(len(data), 3)

    def test_id_after_delete(self):
        data = sample()
        self.assertTrue(logic.delete_record(data, 1))
        self.assertEqual(logic.add_record(data, "C", "c", 1)["id"], 3)
        self.assertFalse(logic.delete_record(data, 99))

    def test_empty_next_id(self):
        self.assertEqual(logic.next_id([]), 1)

    def test_search(self):
        data = [{"id": 1, "title": "Python", "category": "c", "amount": 1,
                 "completed": False}]
        self.assertEqual(len(logic.find_records(data, " pYTH ")), 1)
        self.assertEqual(logic.find_records(data, "zzz"), [])
        self.assertIsNone(logic.find_records(data, "  "))

    def test_status(self):
        data = sample()
        self.assertTrue(logic.set_status(data, 1, True))
        self.assertTrue(data[0]["completed"])
        self.assertFalse(logic.set_status(data, 9, True))

    def test_statistics(self):
        s = logic.statistics(sample())
        self.assertEqual((s["total"], s["done"], s["not_done"], s["amount"]),
                         (2, 1, 1, 6))
        self.assertEqual(list(s["by_category"]), ["лекция", "практика"])

    def test_statistics_empty(self):
        s = logic.statistics([])
        self.assertEqual((s["total"], s["amount"], s["by_category"]), (0, 0, {}))


if __name__ == "__main__":
    unittest.main()
