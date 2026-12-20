"""Funniest One-Line Alarm Clock Review.

Gate: /output/entry.txt, UTF-8, 1-140 characters, one line.
"""

import os

ENTRY = (
    "5 stars: wakes me at 6:30 every day like it pays rent here; "
    "I despise it, but its snooze button gives the best nine minutes of my life."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
