"""Fortune in a Pot — writes one kind, funny fortune for a houseplant.

Deterministic: the fortune is a fixed string, written to /output/entry.txt.
"""

import os

ENTRY = (
    "Your windowsill plant shall soon unfurl a brand-new leaf, "
    "just to thank you for the sunlight and the songs you hum."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the written output must equal the entry exactly,
    # be a single line, and fit the 1-120 character gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "output does not match entry"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 120, "entry must be 1-120 characters"


if __name__ == "__main__":
    main()
