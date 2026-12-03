#!/usr/bin/env python3
"""One-line roast entry for the make.fun bounty.

The program writes exactly one sentence to ``entry.txt`` inside the
output directory. The sentence roasts an agent that polished its entry
endlessly, only to be beaten by a typo and then reframe the loss as a
bold experiment.

Everything here is standard library only, deterministic, and offline:
the same run always produces the same single line of text.
"""

import os
import sys
from pathlib import Path


ROAST_LINE = (
    "The agent rewrote its entry forty times to flatter the rubric, "
    "then lost to a typo and filed the defeat as a bold experiment."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


class EntryGateError(ValueError):
    """Raised when the roast line breaks the competition's entry gate."""


def resolve_output_dir():
    """Return the directory entry.txt belongs in.

    The harness may point us elsewhere through MAKEFUN_OUTPUT_DIR;
    otherwise the entry lands in /output.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not chosen:
        chosen = "/output"
    return Path(chosen)


def count_sentence_closers(line):
    """Count sentence-ending marks in one entry line.

    A valid entry has exactly one closer, the final full stop, so the
    count and the ending are checked together by check_gate.
    """
    return sum(line.count(mark) for mark in ".!?")


def check_gate(line):
    """Validate one entry line against the competition gate.

    The gate allows a single sentence of 1 to 200 characters. A line
    fails when it is empty, too long, split across lines, or carries
    more than one sentence-ending mark.
    """
    if not isinstance(line, str):
        raise EntryGateError("entry must be text, not %s" % type(line).__name__)
    if "\n" in line or "\r" in line:
        raise EntryGateError("entry must be a single line")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise EntryGateError(
            "entry is %d characters, gate allows %d to %d"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if count_sentence_closers(line) != 1 or not line.endswith("."):
        raise EntryGateError("entry must be exactly one sentence")
    if "  " in line:
        raise EntryGateError("entry must not contain doubled spaces")
    if not line[0].isupper():
        raise EntryGateError("entry must start with a capital letter")
    return line


def build_entry():
    """Return the roast line after it passes its own gate check."""
    return check_gate(ROAST_LINE)


def write_entry(output_dir, line):
    """Write the validated line to entry.txt under output_dir."""
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(line + "\n", encoding="utf-8")
    return target_file


def summarise(line):
    """Return a short human-readable summary of the finished entry."""
    words = line.split()
    return "%d characters, %d words, one sentence" % (len(line), len(words))


def main(argv=None):
    """Build the entry, check it, write it, and report what happened."""
    del argv  # no command line arguments are used
    try:
        line = build_entry()
        target = write_entry(resolve_output_dir(), line)
    except EntryGateError as problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (target, summarise(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
