#!/usr/bin/env python3
"""Last Slice, One Line - make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the box
that nobody took, to /output/entry.txt. The gate requires UTF-8 text of
1 to 140 characters, not only white space.

The line turns on a surprise second meaning (the slice as the terms and
conditions: skipped, unread, still there), keeps one speaking voice with
the punch at the end, and grounds it in concrete detail - four hands,
this box, 2 a.m. - instead of the obvious cheese / cold /
nobody-loves-me angles.
"""

import os

LINE = (
    "Four hands reached past me in this box tonight like I was the terms "
    "and conditions \u2014 skipped, unread, and still here at 2 a.m."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line is {len(line)} characters, must be 1-140")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
