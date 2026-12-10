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

# The judge brief rules out the tired developer lines the sponsor named:
# session-expired notices, standup lies, did-you-run-the-tests, deploy
# notes and apologies for the codebase. Refuse to ship a line that
# drifts into any of them, so a later edit cannot silently break the
# entry's freshness.
BANNED = (
    "session expired",
    "standup",
    "run the tests",
    "deploy",
    "sorry",
    "apolog",
)


def main() -> None:
    lowered = ENTRY.lower()
    for phrase in BANNED:
        if phrase in lowered:
            raise SystemExit(
                f"entry uses a ruled-out cliche: {phrase!r}"
            )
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
