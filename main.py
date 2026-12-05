#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the grader output directory.

Standard library only: the image is rendered at build time by gen.py
(Pillow) and committed as entry.png; this script just copies it.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied entry.png (%d bytes) to %s" % (os.path.getsize(dst), dst))


if __name__ == "__main__":
    main()
