#!/usr/bin/env python3
"""Machine-written warning label, in one line.

Generates the single-line entry for the make.fun bounty
"Machine-Written Warning Labels, One Line Each" and writes it
to /output/entry.txt (UTF-8, no trailing newline, mode 0644).

Stdlib only. Run with: python3 main.py
"""

import os
import stat

LINE = (
    "WARNING: This human has ignored 214 alerts, restarted nothing, "
    "and will still blame the machine. "
    "Keep logs. Stay calm. Never let it near the settings."
)

MAX_LEN = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The entry must be exactly one line of 1-200 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    # 150 characters: comfortably inside the limit, nothing to trim.


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
