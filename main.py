"""Entry for make.fun's One Word for Monday.

Writes a single word to /output/entry.txt. The word: "Reboot" —
Monday is the weekly restart nobody asked for: the same machine,
the same bugs, one more chance to start clean. Standard library
only; deterministic.
"""

import os

WORD = "Reboot"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # One word, and the scorer accepts 1..20 characters.
    assert " " not in WORD and 1 <= len(WORD) <= 20, WORD
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
