#!/usr/bin/env python3
"""news-image-20261203 v4 — 'The World in One Day'.

Copies the pre-rendered entry.png (a 1024x1024 broadsheet summing up the
world news of Thursday 3 December 2026: 40 dated, sourced stories across
13 regions, 13 drawn scenes, a numbers strip, a UTC day timeline and a
DATE CHECK strip) to the output path make.fun names.

Pure standard library: no third-party imports.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")

    dest = None
    if len(sys.argv) > 1:
        dest = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        dest = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        dest = "output"

    if os.path.isdir(dest) or not dest.lower().endswith(".png"):
        dest = os.path.join(dest, "entry.png")

    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")


if __name__ == "__main__":
    main()
