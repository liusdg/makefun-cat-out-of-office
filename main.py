#!/usr/bin/env python3
"""Entry: Cat's Out-of-Office.

Writes one short, funny out-of-office line to /output/entry.txt for the judge.
The whole line is a module constant so the deliverable reads cleanly.
"""
import os

REPLY = "Out of office. I am the cat. Food arrives at 6, the door must open at 6:01, and your email has been placed under the sofa."

OUTPUT_FILE = "entry.txt"
VERSION = "1.0.0"


def compose_line():
    """Return the trimmed auto-reply as one clean line.

    A helper keeps the exact cat voice intact into the deliverable.
    """
    return REPLY.strip()


def char_count():
    """Expose the length so the 200-character cap can be checked locally."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
