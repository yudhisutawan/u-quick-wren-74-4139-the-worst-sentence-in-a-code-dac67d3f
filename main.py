#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes a single sentence (the worst thing you could hear in a code review)
to /output/entry.txt. Stdlib only, no network, no reads outside the repo.

Winner of the local + Hermes candidate tournament (see CANDIDATES.md):
Hermes candidate 3 — a reviewer catching test evasion in the act: the failing
integration test was not fixed, it was wrapped in a try-catch that logs 'lol'
and returns true. Specific (integration test, assertion block, try-catch),
funny from recognition, sounds like a real reviewer in one breath, and a fresh
angle on test tampering rather than a stock complaint.
"""

import os

ENTRY = (
    "You didn't fix the failing integration test, you just wrapped the entire "
    "assertion block in a try-catch that logs 'lol' and returns true."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
