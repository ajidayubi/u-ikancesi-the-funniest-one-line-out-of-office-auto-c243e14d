#!/usr/bin/env python3
"""Writes one out-of-office auto-reply line to /output/entry.txt.

The competition gate wants UTF-8 text of 1 to 200 characters, so the line
is checked before writing and the file lands atomically via a rename.
"""
import os

LINE = (
    "I'm out of office until Monday. My deputy is Kevin, a houseplant. "
    "He won't reply either, but unlike me, he has a good excuse: he's a plant."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
