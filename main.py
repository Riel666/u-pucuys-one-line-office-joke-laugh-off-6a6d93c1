#!/usr/bin/env python3
"""One line, at most 200 characters: an original joke about office life, with a meeting, a manager, a deadline, a cubicle or a commute at its centre — a fresh twist a practised reader of office jokes has not met before, built as one tight line where every word works.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "I finally got promoted: same desk, same pay, but now the emails I ignore are mine to send."


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
