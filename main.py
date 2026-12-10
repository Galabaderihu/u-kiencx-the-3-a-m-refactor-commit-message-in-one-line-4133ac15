#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt.

Python 3 standard library only, no network access. The output is fully
deterministic: the same single line, byte for byte, on every run.
"""

import os

ENTRY = (
    "Replaced 1,214 lines of working code with 38 lines calling a library "
    "I hallucinated at 3 a.m.; it has no repo, no docs, and it works, probably."
)


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("entry must not be blank")
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, must be 1-160"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
