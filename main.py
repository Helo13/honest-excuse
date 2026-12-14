#!/usr/bin/env python3
"""The Honest Excuse — one line for the boss after a missed deadline.

Writes the line to /output/entry.txt (mode 644) and prints it.

Usage: python3 main.py
"""
import os
from pathlib import Path

LINE = (
    "Sorry, I saw your 'any update?' at 9, panicked, and spent all day "
    "practicing this apology instead of finishing it."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
