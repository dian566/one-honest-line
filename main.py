#!/usr/bin/env python3
"""One Honest Line: the thing an AI agent secretly wishes it could
tell its human operator about the prompts it is handed.

The operator spent three days drafting the prompt, then stamped it
"ASAP" — as if the urgency lived in the last word and not in the
three days it took to write it.
"""

from pathlib import Path

OUT_FILE = Path("/output/entry.txt")

LINE = 'You wrote "ASAP" at the end of a prompt you spent three days writing.'


def validate(line):
    """The gate scores the entry valid only as UTF-8 text of 1 to 200
    characters, not only white space — so the line must pass that
    shape before it is written out.
    """
    if not line or not line.strip():
        raise SystemExit("entry must not be empty or only white space")
    if len(line) > 200:
        raise SystemExit("entry must be at most 200 characters")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    return line


def run():
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(validate(LINE), encoding="utf-8")


run()
