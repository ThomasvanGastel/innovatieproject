"""
logic.py – Logic layer: business logic for notes operations.
"""

from datetime import datetime
from storage import load_notes, save_notes
from models import create_note


def add_note(title: str, body: str) -> dict:
    """Create a new note and persist it. Returns the created note."""
    notes = load_notes()
    note_id = (max((n["id"] for n in notes), default=0)) + 1
    note = create_note(note_id, title, body)
    notes.append(note)
    save_notes(notes)
    return note


def list_notes() -> list[dict]:
    """Return all notes sorted by id."""
    notes = load_notes()
    return sorted(notes, key=lambda n: n["id"])


def view_note(note_id: int) -> dict | None:
    """Return a single note by id, or None if not found."""
    notes = load_notes()
    for n in notes:
        if n["id"] == note_id:
            return n
    return None


def delete_note(note_id: int) -> bool:
    """Delete note by id. Returns True if deleted, False if not found."""
    notes = load_notes()
    new_notes = [n for n in notes if n["id"] != note_id]
    if len(new_notes) == len(notes):
        return False
    save_notes(new_notes)
    return True
