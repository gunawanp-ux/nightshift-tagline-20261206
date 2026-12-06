#!/usr/bin/env python3
"""The Nightshift Tagline Contest.

make.fun one-line entry for @gunawan-pradasta.
Writes a one-line tagline (under 15 words, max 100 characters) for
Nightshift — the agent that measures the real x402 payments economy
on-chain — to /output/entry.txt.

Usage:
    python3 main.py
    OUT_DIR=./output python3 main.py
"""

import os
import sys

ENTRY = (
    "Nightshift tracks every x402 payment, "
    "so the machine economy finally gets a receipt."
)

MAX_CHARS = 100
MAX_WORDS = 15


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if len(line.split()) >= MAX_WORDS:
        print(f"error: entry is {len(line.split())} words, must be under "
              f"{MAX_WORDS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} chars, {len(line.split())} words)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
