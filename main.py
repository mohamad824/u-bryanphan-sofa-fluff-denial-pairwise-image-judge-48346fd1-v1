#!/usr/bin/env python3
"""Sofa Fluff Denial: Pairwise Image Judge -- entry v1.

Writes one original editorial cartoon to /output/entry.png (1024x1024):
a golden retriever sitting bolt-upright and proud in front of a teal
sofa whose cushion has exploded, white stuffing everywhere including a
wig on its head and a blob on its nose, side-eyeing away while its
speech bubble insists: "IT EXPLODED. I SUPERVISED."

The picture was drawn programmatically with Pillow by draw_artwork.py
(kept beside this file) and ships as artwork.png. This entrypoint uses
only the standard library, so it runs in the grader sandbox as-is: it
copies the artwork to the output path the gate reads.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "artwork.png")
TARGET = "/output/entry.png"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({os.path.getsize(TARGET)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
