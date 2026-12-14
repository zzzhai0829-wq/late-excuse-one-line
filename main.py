#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line: The Funniest Excuse for Being Late.

Writes ONE funny line - an excuse for being late - to /output/entry.txt
(or the path given by the OUTPUT_PATH environment variable).

Deterministic: no network, no randomness, no input. The same bytes on
every run.
"""

import os
from pathlib import Path

# Final line, after revision. The draft blamed the snooze button - the
# excuse everyone gives. The revision flips it: he was ready early, and
# that is exactly what ruined him. Deadpan, self-incriminating, and the
# kind of excuse nobody would dare say out loud: being on time was the
# cause of being late, celebrated with a nap.
LINE = "Sorry, I was ready an hour early, so I celebrated by going back to sleep."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
