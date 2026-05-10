import json
import os

MEMORY_FILE = "memory/data.json"


def _ensure_storage():
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)


def save_memory(data):
    _ensure_storage()
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file)


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

