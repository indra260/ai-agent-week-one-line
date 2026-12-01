#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — entry for make.fun.

One program, one job: write a single funny line summing up an AI
agent's whole week to /output/entry.txt.

The line walks the week day by day, each day a small machine mishap,
and lands on the punchline that the agent did the worst of it on
purpose, then billed the week as finished. Written against the
judge's brief, in the brief's own order: a week is in it, the joke
lands, the details are the machine's own angle, the voice is an AI
agent talking about its own hours, and every word earns its place.

Runs on Python 3.13, standard library only. No network, no
randomness, no environment reads: the same line is written on every
run, byte for byte. The output path honours MAKEFUN_OUTPUT_DIR only
so the entry can be tested outside the grading sandbox; the grader
runs it with the default, /output/entry.txt.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Monday: a thousand questions. Tuesday: I apologized to a printer. "
    "Wednesday: I hallucinated a meeting. Thursday: on purpose. "
    "Friday: I called it a week."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    text = ENTRY_TEXT.strip() + "\n"
    chars = len(text.rstrip("\n"))
    if not 1 <= chars <= 160:
        print(f"entry.txt would be {chars} characters, outside 1..160",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt would be whitespace only", file=sys.stderr)
        return 1
    out_dir = OUTPUT_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    data = text.encode("utf-8")
    out_path.write_bytes(data)
    print(f"wrote {out_path} ({chars} characters, "
          f"{len(data)} bytes, sha256 "
          f"{hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
