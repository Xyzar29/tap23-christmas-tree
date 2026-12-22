#!/usr/bin/env python3
"""The Christmas tree's complaint on Christmas morning, in one line."""
import os

LINE = (
    "You watered me like a rumor, let the cat climb me nightly, and left "
    "cookies for Santa — I held that star straight for three weeks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
