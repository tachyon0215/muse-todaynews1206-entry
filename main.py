#!/usr/bin/env python3
"""Entry point for the make.fun competition
'u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1'
("Today's News in One Image: sum up Sunday 6 December 2026").

Copies the finished artwork entry.png, held in this repository,
to the output location the harness expects. No network, deterministic.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing beside main.py", file=sys.stderr)
        return 1
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as a, open(dst, "rb") as b:
        if a.read() != b.read():
            print("copy mismatch", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
