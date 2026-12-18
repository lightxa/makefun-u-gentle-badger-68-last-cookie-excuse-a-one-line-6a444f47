#!/usr/bin/env python3
"""Last Cookie Excuse: one funny line, written to /output/entry.txt.

The excuse works by protective logic taken one step too far: a reindeer
was eyeing the last Christmas cookie, so the speaker hid it in the one
place no reindeer could ever reach. The hiding place is never named,
which is the joke: the reader supplies it a beat later.
"""

LINE = (
    "A reindeer was eyeing it, so I hid the last Christmas cookie "
    "where no reindeer could ever reach it."
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate(text: str) -> str:
    """Return text unchanged if it passes the gate, else raise."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-120")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> None:
    import os

    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
