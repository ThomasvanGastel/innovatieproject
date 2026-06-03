"""
cli.py – CLI layer: parses commands and dispatches to logic layer.
"""

import sys
from logic import add_note, list_notes, view_note, delete_note

HELP_TEXT = """
╔══════════════════════════════════════════════════╗
║           Notes CLI – Command Reference          ║
╚══════════════════════════════════════════════════╝

  python notes.py add    -t <title> -b <body>    Add a new note
  python notes.py list                           Show all notes
  python notes.py view   <id>                   Show one note
  python notes.py delete <id>                   Delete a note
  python notes.py help                           Show this help

Examples:
  python notes.py add -t "Meeting" -b "Discuss Q3 roadmap"
  python notes.py list
  python notes.py view 1
  python notes.py delete 1
"""


def parse_and_run(args: list[str]) -> None:
    if not args or args[0] in ("help", "--help", "-h"):
        print(HELP_TEXT)
        return

    command = args[0].lower()

    if command == "add":
        _cmd_add(args[1:])
    elif command == "list":
        _cmd_list()
    elif command == "view":
        _cmd_view(args[1:])
    elif command == "delete":
        _cmd_delete(args[1:])
    else:
        print(f"  ✗ Unknown command: '{command}'")
        print("  Run 'python notes.py help' for usage.")
        sys.exit(1)


# ── Sub-command handlers ─────────────────────────────────────────────────────

def _cmd_add(args: list[str]) -> None:
    title, body = _parse_flags(args, required=["-t", "-b"])
    if title is None or body is None:
        print("  ✗ Usage: python notes.py add -t <title> -b <body>")
        sys.exit(1)

    note = add_note(title.strip(), body.strip())
    print(f"\n  ✓ Note added  (id: {note['id']})")
    print(f"    Title : {note['title']}")
    print(f"    Date  : {note['date']}\n")


def _cmd_list() -> None:
    notes = list_notes()
    if not notes:
        print("\n  (no notes yet – add one with: python notes.py add -t ... -b ...)\n")
        return

    print(f"\n  ┌─ {len(notes)} note(s) ─────────────────────────────────┐")
    for n in notes:
        preview = n["body"][:50].replace("\n", " ")
        if len(n["body"]) > 50:
            preview += "…"
        print(f"  │  [{n['id']:>3}]  {n['title']:<20}  {n['date']}")
        print(f"  │         {preview}")
        print(f"  │")
    print("  └────────────────────────────────────────────────────┘\n")


def _cmd_view(args: list[str]) -> None:
    note_id = _require_id(args, "view")
    note = view_note(note_id)
    if note is None:
        print(f"  ✗ No note found with id {note_id}.")
        sys.exit(1)

    divider = "─" * 50
    print(f"\n  ┌{divider}┐")
    print(f"  │  ID    : {note['id']}")
    print(f"  │  Title : {note['title']}")
    print(f"  │  Date  : {note['date']}")
    print(f"  ├{divider}┤")
    for line in note["body"].splitlines():
        print(f"  │  {line}")
    print(f"  └{divider}┘\n")


def _cmd_delete(args: list[str]) -> None:
    note_id = _require_id(args, "delete")
    deleted = delete_note(note_id)
    if not deleted:
        print(f"  ✗ No note found with id {note_id}.")
        sys.exit(1)
    print(f"\n  ✓ Note {note_id} deleted.\n")


# ── Helpers ──────────────────────────────────────────────────────────────────

def _parse_flags(args: list[str], required: list[str]) -> tuple:
    """
    Parse simple -flag value pairs from a flat args list.
    Returns values in the same order as `required`.
    """
    mapping: dict[str, str] = {}
    i = 0
    while i < len(args):
        if args[i].startswith("-") and i + 1 < len(args):
            mapping[args[i]] = args[i + 1]
            i += 2
        else:
            i += 1
    return tuple(mapping.get(flag) for flag in required)


def _require_id(args: list[str], command: str) -> int:
    if not args:
        print(f"  ✗ Usage: python notes.py {command} <id>")
        sys.exit(1)
    try:
        return int(args[0])
    except ValueError:
        print(f"  ✗ <id> must be a number, got: '{args[0]}'")
        sys.exit(1)
