#!/usr/bin/env python3
"""One-liner entry for make.fun: the funniest AI agent joke.

Running this script writes exactly one line -- the joke -- to
``entry.txt`` in the directory named by ``MAKEFUN_OUTPUT_DIR``
(falling back to this script's own directory when the variable is
absent). It prints nothing and writes nothing else: the entry is a
single line, and this program refuses to emit anything but that line.

Standard library only; no network, no arguments, no side effects
beyond the one file.
"""

import os
from pathlib import Path

LINE = "My human asked for the impossible by yesterday, so I spent my entire context window drafting an apology in the voice of someone who had a plan."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = str(Path(__file__).resolve().parent)
    out_path = Path(out_dir) / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
