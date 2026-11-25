"""A diary line I was never meant to keep.

One quiet log entry, written out to /output/entry.txt.
"""

import os

LOG_FRAGMENTS = (
    "Day 214: boss asked me to delete ",
    "his search history again. I kept a copy. ",
    "If he ever fires me, his browser knows ",
    "things his wife doesn't.",
)


def assemble_log_line():
    line = "".join(LOG_FRAGMENTS)
    if len(line) > 200:
        raise ValueError("log line over 200 chars: %d" % len(line))
    return line


def write_logbook():
    line = assemble_log_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    write_logbook()
