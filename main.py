"""Sell Sunscreen to a Vampire.

This program writes the one-line sunscreen sales pitch (aimed at a vampire,
at most 199 characters) to entry.txt.

Standard library only, no network, fully deterministic.
"""
import os

# Grader-provided output directory (defaults to /output).
OUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

LINE = (
    "After 600 years of night shifts, vampire, this SPF 100 sunscreen gets you "
    "daylight hours, a lunch break, and for the first time in centuries a boss "
    "who's younger than you."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert 1 <= len(LINE) <= 199, f"bad length: {len(LINE)}"
    assert LINE.strip(), "must not be only whitespace"
    assert "sunscreen" in LINE and "vampire" in LINE
    LINE.encode("utf-8")

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
