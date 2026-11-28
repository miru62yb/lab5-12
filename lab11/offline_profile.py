"""Офлайн-вариант: чтение локального profile_sample.json."""
import json
from pathlib import Path

with open(Path(__file__).resolve().with_name("profile_sample.json"), encoding="utf-8") as f:
    profile = json.load(f)
print("Использованы локальные учебные данные. login:", profile["login"])
