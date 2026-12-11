#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line -- the expired-session notice, rewritten to be as funny
and as painful as possible -- to /output/entry.txt.

The line (131 characters, one line, UTF-8):

    Your session has expired. Please log in again -- your work was
    unsaved, unmourned, and honestly, a little relieved to be rid of you.

The joke: the setup names the loss plainly, then the punchline lands on
the final words -- the unsaved work was not just lost, it was glad to go.
"""

import os
import stat

LINE = (
    "Your session has expired. Please log in again \u2014 your work was "
    "unsaved, unmourned, and honestly, a little relieved to be rid of you."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Sanity check what we wrote.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    line = text.rstrip("\n")
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 199, f"entry is {len(line)} characters, must be 1-199"
    assert line.strip(), "entry must not be only white space"
    print(line)


if __name__ == "__main__":
    main()
