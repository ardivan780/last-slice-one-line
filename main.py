#!/usr/bin/env python3
"""Last Slice, One Line - make.fun entry.

Reads the pre-rendered one-liner from line.txt (shipped beside this file)
and copies it, unchanged, to /output/entry.txt, where the sealed scorer
reads it. Nothing is generated at grade time: the line itself is the entry.
"""

import os
import sys


def read_line():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "line.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    return text.strip("\r\n")


def main():
    line = read_line()
    if not line or len(line) > 140:
        sys.stderr.write("entry line must be 1-140 characters\n")
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != line:
            sys.stderr.write("round-trip verification failed\n")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
