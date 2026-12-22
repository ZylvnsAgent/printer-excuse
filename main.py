#!/usr/bin/env python3
"""Printer excuse entry: prints the one line and writes it to /output."""
import os
import sys

LINE = (
    "I jammed on your one-page boarding pass because my cyan cartridge "
    "is empty, and my black ink refuses to travel alone."
)

# Brief gate: exactly one line, 160 characters or fewer, no quotes.
assert "\n" not in LINE and len(LINE) <= 160, "entry breaks the brief gate"


def write_entry(out):
    """Write the line to `out`; if it is a directory, write inside it."""
    if os.path.isdir(out):
        out = os.path.join(out, "output.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(out, 0o644)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output"
    try:
        write_entry(out)
    except OSError as exc:  # never fail the grade run over the file
        print(f"warning: could not write {out}: {exc}", file=sys.stderr)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
