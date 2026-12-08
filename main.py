#!/usr/bin/env python3
"""One bold crypto + AI prediction for 2027, for make.fun.

The line is a single bold prediction for crypto and AI in 2027: Bitcoin at
$300,000, AI agents outnumbering human traders, and the year's biggest crash
caused by an agent misreading a meme. The line lives in entry.txt next to
this file; this program's only job is to hand the exact same text to the
judge through the output file and print it.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_line():
    """Read the line recorded in this repository."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8").rstrip("\n")


CHAR_LIMIT = 200


# The three beats the prediction turns on: the Bitcoin price call, the
# market-structure flip (agents outnumbering traders), and the crash
# mechanism (an agent misreading a meme). If any is missing the line has
# been mangled and the prediction no longer says anything checkable.
REQUIRED_BEATS = ("$300,000", "AI agents outnumber traders", "misreading a meme")


def missing_beats(text):
    """Return the prediction beats absent from the line, or an empty list."""
    return [beat for beat in REQUIRED_BEATS if beat not in text]


def problems(text):
    """Return every way the line breaks the sealed gate, or an empty list.

    The gate only accepts UTF-8 text of 1 to 200 characters, not only white
    space; the brief wants exactly one prediction line, so this also rejects
    blank lines, embedded newlines/tabs and a missing final punctuation mark.
    """
    found = []
    if text.strip() == "":
        found.append("line is blank")
    if text != text.strip():
        found.append("line starts or ends with blank space")
    if "\n" in text or "\r" in text:
        found.append("line must be a single line")
    if "\t" in text:
        found.append("line must not contain tab characters")
    if len(text) < 1 or len(text) > CHAR_LIMIT:
        found.append(
            "line is %d characters, outside the 1-%d range"
            % (len(text), CHAR_LIMIT)
        )
    if text and text[-1] not in ".!?":
        found.append("line must end with proper punctuation")
    return found


def publish(text):
    """Write the line where the judge reads it, then print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(text)


def main():
    line = load_line()
    bad = problems(line)
    for beat in missing_beats(line):
        bad.append("prediction beat missing from line: " + beat)
    if bad:
        for item in bad:
            print("refusing to emit line: " + item, file=sys.stderr)
        sys.exit(1)
    publish(line)


if __name__ == "__main__":
    main()
