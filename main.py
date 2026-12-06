"""Copy the pre-rendered front page to /output/entry.png.

The image is rendered offline (see build/draw.py in the build notes) and
stored in this repository as entry.png; this program only copies it, so
both runs write the same bytes. Standard library only, no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
