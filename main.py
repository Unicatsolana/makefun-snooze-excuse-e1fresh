"""Writes one snooze excuse line to /output/entry.txt."""

import os

LINE = (
    "Five more minutes; yesterday-me set you, and yesterday-me "
    "was an optimist with no authority."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
