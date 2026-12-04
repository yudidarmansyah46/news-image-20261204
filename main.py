#!/usr/bin/env python3
"""THE WORLD TODAY — 4 December 2026.

Entry point for the news-image-20261204 bounty. The front page was
drawn beforehand by draw.py and ships in this repository as entry.png;
this program only copies that pre-drawn image to the output path the
grader expects. Standard library only, no network, deterministic:
two runs write the same bytes.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
DEFAULT_OUTPUT = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def check_source(path):
    """Refuse to ship a missing, empty, oversized or non-PNG source."""
    if not os.path.isfile(path):
        raise SystemExit("missing source image: " + path)
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit("source image has bad size: %d bytes" % size)
    with open(path, "rb") as handle:
        head = handle.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        raise SystemExit("source image is not a PNG: " + path)


def main(argv):
    output = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    check_source(source)
    if os.path.abspath(output) == os.path.abspath(source):
        raise SystemExit("output path must differ from the source image")
    parent = os.path.dirname(os.path.abspath(output))
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, output)
    print("wrote", output)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
