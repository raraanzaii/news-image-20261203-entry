#!/usr/bin/env python3
"""news-image-20261203 entry: copy the pre-rendered front page to the output.

The image (entry.png, 1024x1024) was drawn at build time from the world
news of Thursday 3 December 2026: 40 stories, each verified against a named
source and dated 3 December, arranged as a numbered world map, a two-column
index, and a UTC timeline strip. This program only copies those exact bytes
to the output path, so both graded runs are byte-identical. It uses the
standard library only and makes no network calls.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def run():
    with open(SOURCE, "rb") as fh:
        if fh.read(len(PNG_MAGIC)) != PNG_MAGIC:
            print("error: entry.png is not a PNG file", file=sys.stderr)
            raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print("error: copied entry.png differs in size from the shipped file",
              file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    run()
