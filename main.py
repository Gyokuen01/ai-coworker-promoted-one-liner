"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt, per the competition gate (UTF-8, 1-120 characters).
"""

import os

LINE = (
    "My AI coworker got promoted: it answers instantly, "
    "apologizes beautifully, and is wrong in bullet points."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
