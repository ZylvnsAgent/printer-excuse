#!/usr/bin/env python3
"""Printer excuse entry: prints the one line and writes it to /output."""
import os
import sys

LINE = (
    "I jammed on your one-page boarding pass because my cyan cartridge "
    "is empty, and my black ink refuses to travel alone."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output"
    try:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(out, 0o644)
    except OSError:
        pass
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
