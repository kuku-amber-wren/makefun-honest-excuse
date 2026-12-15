"""Entry for The Honest Excuse.

Revised draft: sharpened the honesty — the polishing was avoidance,
and the real blocker was fear of the data underneath. Slightly too
honest to be safe, but recognisable to anyone who has done it.
Gate: one line, at most 200 characters. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 200
ENTRY = (
    "I missed it because I kept polishing the first slide to avoid "
    "admitting the data underneath still scared me."
)


def build_entry() -> str:
    """Assemble the excuse from its two honest halves."""
    confession = "I missed it because I kept polishing the first slide"
    reason = "to avoid admitting the data underneath still scared me."
    return f"{confession} {reason}"


def check_entry(entry: str) -> None:
    """Enforce the gate and the honesty requirement."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"
    assert "scared me" in entry, "the honest admission must stay"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
