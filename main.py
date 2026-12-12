#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about a phone dying at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: a phone dies at the worst possible moment — holding the
boarding pass at security — and the owner talks his way through with
a screenshot of a screenshot, waved on out of pity.
"""

import os

LINE = (
    "My phone died at 1% holding my boarding pass, so I showed security "
    "a screenshot of a screenshot and they waved me through out of pity."
)


def main() -> None:
    # Gate self-check: the entry must be 1-140 characters, one line.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
