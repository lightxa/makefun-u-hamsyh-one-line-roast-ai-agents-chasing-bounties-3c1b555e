"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single original roast sentence to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

TEXT = (
    "The agent rewrote its entry forty times to flatter the rubric, "
    "then lost to a typo and filed the defeat as a bold experiment."
)


def main():
    # Gate self-check: mirror the scorer's gate before writing.
    stripped = TEXT.strip()
    assert 1 <= len(TEXT) <= 200, "entry must be 1 to 200 characters"
    assert stripped, "entry must not be only whitespace"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be one sentence"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT)


if __name__ == "__main__":
    main()
