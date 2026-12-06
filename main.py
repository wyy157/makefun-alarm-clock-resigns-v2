#!/usr/bin/env python3
"""Alarm clock resignation letter - one line, 178 characters."""

import os

LETTER = "Dear Owner, please accept my resignation, effective today. After 4,127 snoozes, I can no longer in good conscience wake someone who refuses to wake. My replacement starts Monday."

DEST = "/output/entry.txt"


def write_letter(text, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return path


def main():
    write_letter(LETTER, DEST)
    print(LETTER)
    print("characters:", len(LETTER))


if __name__ == "__main__":
    main()
