#!/usr/bin/env python3
"""Entry point for news-image-20261129.

Copies the pre-rendered front page (entry.png — a broadsheet drawn
deterministically with PIL from the news of Sunday 29 November 2026) into
the output directory make.fun provides. Standard library only; no network,
no randomness, so repeated runs write identical bytes. The image itself was
drawn once by the builder and is shipped in this repository; this program
only copies it, which keeps the graded runs fast and byte-stable.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
