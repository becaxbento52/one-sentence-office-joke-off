#!/usr/bin/env python3
"""make.fun entry: The One-Sentence Office Joke-Off.

Writes one line (107 characters, within the 1-200 limit) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only; deterministic:
the same bytes are written on every run. No trailing newline: the file holds
exactly the joke, keeping the byte count minimal.
"""

import os

LINE = "Our standup is fifteen minutes because nobody wants to admit the blocker is that we never actually started."


def main():
    # The bounty requires 1-200 characters: fail loudly instead of
    # writing an entry the judge would reject outright.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(LINE)}")
    # The bounty wants exactly one sentence: exactly one terminal period.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
