#!/usr/bin/env python3
"""Late-excuse entry: emit a single deadpan line.

The program is deliberately tiny and deterministic. It reads no
input, opens no socket, and rolls no dice; every invocation
produces exactly the same bytes at the destination.
"""

import os
from pathlib import Path

# Draft excuse, kept for the record: the snooze button took the
# blame. It was serviceable, but everybody reaches for that one,
# so it lost its seat to the confession below.
DRAFT_PARTS = (
    "Sorry I'm late, my alarm went off",
    "and I kept hitting snooze",
    "until it gave up.",
)

# The winning shape flips the culprit. Punctuality itself did the
# damage: ready absurdly early, he treated that head start as a
# prize and spent it asleep. Nobody confesses that out loud,
# which is precisely why it lands.
FINAL_PARTS = (
    "Sorry, I was ready",
    "an hour early,",
    "so I celebrated",
    "by going back to sleep.",
)

# Revision note: the draft blamed a gadget; the final version
# blames the man's own smug earliness instead. Shorter, more
# specific, and far harder to say with a straight face.
DESTINATION = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def render(parts):
    """Join the fragments with single spaces into one line."""
    return " ".join(parts)


def main():
    target = Path(DESTINATION)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(FINAL_PARTS), encoding="utf-8")


if __name__ == "__main__":
    main()
