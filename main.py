#!/usr/bin/env python3
"""Ancestors Around the Router.

Writes one line (at most 240 characters) to /output/entry.txt.
"""

import os

LINE = "When the Wi-Fi dies, we'll gather around the blinking router like ancestors around a fire and tell stories about the videos we were just about to watch."


def main():
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
