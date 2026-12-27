#!/usr/bin/env python3
"""The Thread Did It — make.fun entry.

The picture (entry.png) was drawn with PIL ahead of time; this program
only copies it to the output path, using the standard library alone so
it runs in a bare python3 -P -s sandbox with no PIL installed.
"""
import os
import shutil
import sys


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH") or "/output/entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("entry.png missing next to main.py")
    dest = output_path()
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, dest)


if __name__ == "__main__":
    main()
