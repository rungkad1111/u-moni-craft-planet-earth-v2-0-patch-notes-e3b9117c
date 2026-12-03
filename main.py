#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — writes a single one-line patch note.

The line is a fix that finally shipped: the Earth's rotation now lasts a full
24 hours. The previous build stopped at 23 hours 56 minutes (the true
sidereal rotation period) and called the difference a rounding error.
"""

import os
import sys

# The patch note. Exactly one line, 143 characters, plain ASCII.
LINE = (
    "Fixed: the Earth now rotates once every 24 hours; the previous build "
    "stopped at 23 hours 56 minutes and called the difference a rounding error."
)

# Gate from the competition kit (RULES.txt): /output/entry.txt must be UTF-8
# text of 1 to 180 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 180


def self_check(line: str) -> None:
    """Runtime gate self-check: the line must pass the kit gate on its own."""
    if not isinstance(line, str):
        raise ValueError("entry is not text")
    line.encode("utf-8")  # must be valid UTF-8
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> int:
    # Self-check before writing anything.
    self_check(LINE)

    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    # Verify what was written: read it back and re-run the gate on the
    # exact bytes (minus the single trailing newline the file carries).
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if not written.endswith("\n") or written.count("\n") != 1:
        raise ValueError("entry.txt must hold exactly one line plus newline")
    self_check(written[:-1])
    if written[:-1] != LINE:
        raise ValueError("entry.txt content does not match the patch note")
    return 0


if __name__ == "__main__":
    sys.exit(main())
