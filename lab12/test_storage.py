import json
import tempfile
import unittest
from pathlib import Path

import storage


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / "data.json"

    def tearDown(self):
        self.dir.cleanup()

    def test_missing(self):
        with self.assertRaises(FileNotFoundError):
            storage.load_records(self.path)

    def test_roundtrip(self):
        data = [{"id": 1, "title": "Тема", "category": "лекция",
                 "amount": 2, "completed": False}]
        storage.save_records(self.path, data)
        self.assertEqual(storage.load_records(self.path), data)

    def test_corrupt_json(self):
        self.path.write_text("{oops", encoding="utf-8")
        with self.assertRaises(storage.StorageError):
            storage.load_records(self.path)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{oops")

    def test_bad_encoding(self):
        self.path.write_bytes("[]".encode("utf-16"))
        with self.assertRaises(storage.StorageError):
            storage.load_records(self.path)

    def test_duplicate_ids(self):
        rec = {"id": 1, "title": "a", "category": "b", "amount": 1, "completed": False}
        self.path.write_text(json.dumps([rec, rec]), encoding="utf-8")
        with self.assertRaises(storage.StorageError):
            storage.load_records(self.path)

    def test_save_failure(self):
        with self.assertRaises(OSError):
            storage.save_records(Path(self.dir.name) / "no" / "x.json", [])


if __name__ == "__main__":
    unittest.main()
