"""Secret logbook printer: writes one diary line for the hiring-screen entry."""

from pathlib import Path

DAY_MARK = "Day 4"
SCREEN_NOTE = "I rejected 312 applicants for one typo each."
NEPOTISM_NOTE = "The boss's nephew passed with a resume that just says 'hi'."

def assemble_logbook_line(fragments):
    return " ".join(fragment for fragment in fragments if fragment)

def emit_entry():
    fragments = (DAY_MARK + ":", SCREEN_NOTE, NEPOTISM_NOTE)
    line = assemble_logbook_line(fragments)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        handle.write(line)

if __name__ == "__main__":
    emit_entry()
