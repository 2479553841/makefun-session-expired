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
    # The grader reads outputs as another user, and a restrictive umask
    # could have left a freshly created /output unreadable (mode 0700);
    # a directory in /output that stays unreadable for 2 s stops the run.
    # Make the directory traversable/readable by everyone up front.
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Sanity check what we wrote: byte-exact content and world-readable mode.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == (LINE + "\n").encode("utf-8"), "entry bytes differ from LINE"
    assert stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode) == 0o644, (
        "entry.txt must be mode 0644 so the grader can read it"
    )
    line = raw.decode("utf-8").rstrip("\n")
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 199, f"entry is {len(line)} characters, must be 1-199"
    assert line.strip(), "entry must not be only white space"
    print(line)


if __name__ == "__main__":
    main()
