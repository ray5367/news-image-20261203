#!/usr/bin/env python3
"""Entry for make.fun news-image-20261203.

Copies the pre-drawn front-page image (entry.png, built at build time
by gen_image.py) to the output directory as entry.png.
Standard library only. No network, no timestamps, no randomness:
every run writes the same bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main():
    if not SOURCE.is_file():
        raise SystemExit(f"missing source image: {SOURCE}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # copyfile copies bytes verbatim: no re-encode, so every run
    # writes exactly the bytes committed in the repository.
    shutil.copyfile(SOURCE, out_dir / "entry.png")


if __name__ == "__main__":
    main()
