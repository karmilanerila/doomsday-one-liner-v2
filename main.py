#!/usr/bin/env python3
"""Doomsday one-liner V2 — make.fun entry program.

Writes a single doomsday prediction line to entry.txt in the output
directory the platform provides (MAKEFUN_OUTPUT_DIR, default "output").

The line names a date and a funny reason, as one idea: leap day itself
comes back to repossess the time it lent us.
"""

import os

LINE = (
    "The world ends on February 29th, because leap day finally came "
    "to collect the 24 hours it lent us since 1582 \u2014 with "
    "interest, and it brought a bailiff."
)


def main():
    # Zero-defect pre-check: the sealed gate only accepts UTF-8 text of
    # 1-200 characters, not only whitespace, in a single line. Fail loudly
    # here instead of shipping an invalid entry.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 chars, got %d" % len(text)
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (no tempfile): the collector must be able to read the
    # file, so it is created with mode 0644, with no trailing newline —
    # the line itself, exactly as judged.
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
