"""Entry for the make.fun one-line elevator excuse competition.

The program writes exactly one line of English (160 characters or
fewer), in the elevator's own first-person voice, to
/output/entry.txt, where the competition gate reads it.
"""

import os

# The excuse: one specific machine, one specific grudge. The toddler
# from 6B works through the button panel in order every ride; today
# the routine reached the alarm, so the elevator stopped where it was.
LINE = (
    "I stopped between 5 and 6 because 6B's toddler licks my buttons "
    "in numerical order, and today, with real commitment, "
    "he finally reached the alarm."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the competition gate before writing."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
