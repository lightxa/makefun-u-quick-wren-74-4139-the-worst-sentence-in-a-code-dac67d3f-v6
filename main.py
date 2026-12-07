"""Worst sentence in a code review: the entry generator.

Writes a single carefully chosen sentence to /output/entry.txt.

Why this sentence lands: it is the code review comment every
developer dreads receiving. The reviewer admits, in the open, that
the comments were written for a different pull request entirely,
then refuses to withdraw them and tells the author to fix those
comments anyway. It combines a careless mistake with total
confidence, and it wastes the author's time twice: first reading
feedback aimed at someone else's code, then guessing which of those
comments, if any, genuinely apply to this pull request. That blend
of wrongness, arrogance, and wasted effort is exactly what makes a
code review sentence the worst one.
"""

import os

ENTRY_LINE = (
    "I reviewed the wrong pull request by mistake, but most of my "
    "comments apply to yours too, so just fix those."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 280


def validate_entry(line):
    """Check the entry fits the gate: 1 to 280 chars, one line."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError("entry length out of range: %d chars" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    line = validate_entry(ENTRY_LINE.strip())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("Wrote entry (%d chars) to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
