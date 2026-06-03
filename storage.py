"""
storage.py – Storage layer: reads and writes notes to a JSON file.
"""

import json
import os

STORAGE_FILE = os.path.join(os.path.dirname(__file__), "notes.json")


def load_notes() -> list[dict]:
    """Load notes from the JSON file. Returns an empty list if file doesn't exist."""
    if not os.path.exists(STORAGE_FILE):
        return []
    try:
        with open(STORAGE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, OSError):
        return []


def save_notes(notes: list[dict]) -> None:
    """Persist the notes list to the JSON file."""
    try:
        with open(STORAGE_FILE, "w", encoding="utf-8") as f:
            json.dump(notes, f, indent=2, ensure_ascii=False)
    except OSError as e:
        print(f"  ✗ Failed to save notes: {e}")
