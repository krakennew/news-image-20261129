#!/usr/bin/env python3
"""Entry for make.fun news-image-20261129: copy the front-page image.

The image (entry.png, drawn by draw_news.py) ships in this repository.
This program only copies it to the output directory, using the
standard library, so it runs with no network in the grader sandbox.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def png_size(path):
    """Width and height from a PNG IHDR chunk (stdlib only)."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, "entry.png")
    shutil.copyfile(SRC, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        print(f"entry.png is {size} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    dims = png_size(dst)
    if dims is None or dims[0] > 1024 or dims[1] > 1024:
        print(f"entry.png dimensions {dims} are not a PNG within "
              "1024x1024", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
