#!/usr/bin/env python3
"""Entry for make.fun: Sum up 3 December's world news in one image.

Copies our illustrated front page, entry.png, to /output/entry.png.
Standard library only, fully deterministic: the output is a byte-for-byte
copy of the shipped image on every run.
"""

import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
