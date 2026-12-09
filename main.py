#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off (round 2).

Writes one sentence to /output/entry.txt: the narrator is late because
Dave the barista finally listened, and stayed to answer him.
Standard library only. No trailing newline: the file holds exactly the
sentence, so the gate counts exactly its characters.
"""

import os

ENTRY = (
    "Sorry I'm late, Dave the barista finally listened, remade my latte "
    "three times, then asked why I always order the pathetic one, so I stayed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
