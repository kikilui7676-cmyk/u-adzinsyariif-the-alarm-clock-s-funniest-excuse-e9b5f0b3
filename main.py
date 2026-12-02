#!/usr/bin/env python3
"""Alarm clock excuse entry for make.fun bounty
u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.

The clock speaks for itself: it filed a noise complaint against its
owner, because the owner's snoring drowned the alarm. One line,
at most 100 characters, no trailing newline in the output file.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "I filed a noise complaint against you \u2014 "
    "your snoring drowned my alarm."
)

MIN_CHARS = 1
MAX_CHARS = 100
OUTPUT_NAME = "entry.txt"
# The gate counts characters, not bytes: the em dash is one character.


class EntryProblem(Exception):
    """Raised when the excuse breaks the bounty gate."""


def validate_excuse(text):
    """Check the excuse against the live gate before writing anything."""
    faults = []
    if not text:
        faults.append("excuse is empty")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        faults.append(
            "excuse is %d characters, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        faults.append("excuse has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        faults.append("excuse must be a single line")
    return faults


def output_directory():
    """Resolve the output directory from the environment, creating it."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        raise EntryProblem("MAKEFUN_OUTPUT_DIR is not set")
    directory = Path(raw)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def emit_excuse(text, directory):
    """Write the excuse and read it back to prove it landed intact."""
    target = directory / OUTPUT_NAME
    target.write_text(text, encoding="utf-8")
    with target.open("r", encoding="utf-8", newline="") as handle:
        reread = handle.read()
    if reread != text:
        raise EntryProblem("read-back mismatch in %s" % target)
    return target


def run():
    faults = validate_excuse(EXCUSE)
    if faults:
        for fault in faults:
            print("error: %s" % fault, file=sys.stderr)
        return 1
    target = emit_excuse(EXCUSE, output_directory())
    print("wrote %s (%d characters, gate %d-%d)"
          % (target, len(EXCUSE), MIN_CHARS, MAX_CHARS))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
