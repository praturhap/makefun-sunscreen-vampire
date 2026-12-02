"""Sell Sunscreen to a Vampire: writes one fixed line to /output/entry.txt.

Standard library only, no network, fully deterministic.
"""
import os

OUT_PATH = "/output/entry.txt"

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
