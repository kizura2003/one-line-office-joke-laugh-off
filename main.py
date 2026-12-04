#!/usr/bin/env python3
"""Entry for make.fun's "One-Line Office Joke Laugh-Off".

The whole competition is one joke: entrants send a single joke about
office life, one line and no more than 200 characters. A judge model
reads the jokes two at a time and picks the funnier of each pair, until
the sharpest punchline sits at the top of the board. Recycled
printer-and-Monday material falls; jokes that earn real laughs on
office subjects rise.

Our joke:

    My job description said "fast-paced environment" — that's HR-speak
    for "we forgot to hire your replacement."

The punchline works on two levels at once. Everybody who has read a
job ad has seen the phrase "fast-paced environment" and felt the
flattery in it; the reveal turns that flattery into a confession —
the pace is not a perk, it is a staffing hole, and you are the patch.
It is specific to office life, it is one sentence, and it lands
without needing a setup, a prop, or a Monday. The em dash does the
timing: promise, pause, punch.

This program writes exactly that line (UTF-8, no trailing newline) to
``/output/entry.txt``, the file the sealed gate checks and the judge
reads. Standard library only; nothing is read from outside this repo.
"""

from __future__ import annotations

import os
import sys

# The joke. It is the entire entry: one line, 117 characters, well
# inside the gate's 1-200 character window.
JOKE = 'My job description said "fast-paced environment" — that\'s HR-speak for "we forgot to hire your replacement."'


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(JOKE)
    except OSError:
        # Local runs may not be able to create /output; the joke is
        # still the deliverable, so print it either way.
        pass
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
