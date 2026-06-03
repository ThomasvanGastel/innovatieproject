"""
models.py – Data model: defines the structure of a note.
"""

from datetime import datetime


def create_note(note_id: int, title: str, body: str) -> dict:
    """
    Build and return a note dictionary.

    Fields:
        id    (int)  – unique identifier
        title (str)  – short title
        body  (str)  – full note content
        date  (str)  – ISO-8601 creation timestamp
    """
    return {
        "id": note_id,
        "title": title,
        "body": body,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
