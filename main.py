#!/usr/bin/env python3
"""Ancestors Around the Router.

Writes one funny sentence giving a plan for when the Wi-Fi dies
completely (at most 240 characters) to /output/entry.txt.
Oral tradition, but make it buffering.
"""

import os

LINE = (
    "When the Wi-Fi dies, we'll gather around the blinking router like "
    "ancestors around a fire and tell stories about the videos we were "
    "just about to watch."
)


def main():
    # The blinking light is the hearth now; gather close.
    # The gate allows 1 to 240 characters; stay inside it.
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
